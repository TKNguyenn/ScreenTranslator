import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

import httpx

from app.config import ProviderProfile, TranslationSection, provider_profile_from_dict
from app.models import RequestMode, TranslationRequest
from app.providers.openai_compatible_provider import OpenAICompatibleProvider, build_translation_payload
from app.services.cache import TranslationCache
from app.workers.translation_worker import TranslationWorker


class ThinkingEffortTests(unittest.TestCase):
    request = TranslationRequest("job", "hello", "en", "vi", "work", "fast", RequestMode.POPUP, None)

    def provider(self, handler, **settings):
        profile = ProviderProfile(model="test", base_url="https://example.test/v1",
                                  allow_no_api_key=True, **settings)
        provider = OpenAICompatibleProvider("test", profile, httpx.MockTransport(handler))
        self.addCleanup(provider.close)
        return provider

    def test_endpoint_shapes_and_independent_explain(self):
        levels = {"ultra_fast": "none", "fast": "low", "quality": "medium", "explain": "high"}
        for key, value in levels.items():
            req = (replace(self.request, mode=RequestMode.EXPLAIN) if key == "explain"
                   else replace(self.request, performance_mode=key))
            for streaming in (True, False):
                for mode in ("chat_completions", "responses"):
                    base = build_translation_payload(ProviderProfile(), "m", mode, req, "prompt", streaming)
                    self.assertNotIn("reasoning", base)
                    self.assertNotIn("reasoning_effort", base)
                    profile = ProviderProfile(thinking_effort=levels)
                    expected = ({"reasoning": {"effort": value}} if mode == "responses"
                                else {"reasoning_effort": value})
                    self.assertEqual(build_translation_payload(profile, "m", mode, req, "prompt", streaming),
                                     {**base, **expected})
        profile = ProviderProfile(thinking_effort={"fast": "high"})
        explain = replace(self.request, mode=RequestMode.EXPLAIN)
        self.assertNotIn("reasoning", build_translation_payload(profile, "m", "responses", explain, "p"))

    def test_validate_and_merge_without_changing_existing_extra_body(self):
        for bad in ("low", {"fast": "oops"}, {"other": "low"}, {"fast": []}):
            with self.assertRaises(ValueError):
                provider_profile_from_dict({"thinking_effort": bad})
        extra = {"reasoning": {"summary": "auto", "effort": "low"}}
        profile = ProviderProfile(extra_body=extra, thinking_effort={"fast": "xhigh"})
        data = build_translation_payload(profile, "m", "responses", self.request, "p")
        self.assertEqual(data["reasoning"], {"summary": "auto", "effort": "xhigh"})
        self.assertEqual(extra["reasoning"]["effort"], "low")

    def test_cache_isolated_by_selected_effort_only(self):
        calls, results = [], []
        def handler(req):
            calls.append(json.loads(req.content))
            return httpx.Response(200, json={"output_text": "ok"})
        with tempfile.TemporaryDirectory() as tmp:
            cache = TranslationCache(Path(tmp) / "cache.db")
            for levels in ({}, {"fast": "low"}, {"fast": "low", "explain": "high"}, {}):
                provider = self.provider(handler, thinking_effort=levels, endpoint_mode="responses")
                TranslationWorker(provider, cache, TranslationSection(), results.append)._translate(self.request)
            self.assertEqual([r.cached for r in results], [False, False, True, True])
            self.assertEqual(len(calls), 2)

    def test_rejection_and_legacy_do_not_retry_without_effort(self):
        calls = []
        def handler(req):
            calls.append(req)
            return httpx.Response(400, json={"error": "unsupported reasoning.effort with stream"})
        for endpoint in ("completions", "auto"):
            provider = self.provider(handler, thinking_effort={"fast": "minimal"}, endpoint_mode=endpoint)
            with self.assertRaisesRegex(ValueError, "Thinking Effort.*Default"):
                provider.translate_stream(self.request, "p", lambda _: None)
        self.assertEqual(len(calls), 1)

    def test_auto_uses_chat_after_unsupported_endpoint_and_hides_reasoning(self):
        calls = []
        def handler(req):
            calls.append(json.loads(req.content))
            if len(calls) == 1:
                return httpx.Response(404, json={"error": "unknown endpoint"})
            return httpx.Response(200, headers={"content-type": "text/event-stream"}, text=(
                'data: {"choices":[{"delta":{"reasoning_content":"hidden"}}]}\n\n'
                'data: {"choices":[{"delta":{"content":"answer"}}]}\n\n'))
        provider = self.provider(handler, thinking_effort={"explain": "high"},
                                 auto_order=("completions", "responses", "chat_completions"))
        chunks = []
        provider.translate_stream(replace(self.request, mode=RequestMode.EXPLAIN), "p", chunks.append)
        self.assertEqual(chunks, ["answer"])
        self.assertEqual(calls[0]["reasoning"]["effort"], "high")
        self.assertEqual(calls[1]["reasoning_effort"], "high")

    def test_responses_only_returns_answer(self):
        def handler(req):
            return httpx.Response(200, headers={"content-type": "text/event-stream"}, text=(
                'data: {"type":"response.reasoning_summary_text.delta","delta":"hidden"}\n\n'
                'data: {"type":"response.reasoning_text.delta","delta":"hidden"}\n\n'
                'data: {"type":"response.output_text.delta","delta":"answer"}\n\n'))
        provider = self.provider(handler, endpoint_mode="responses")
        chunks = []
        self.assertEqual(provider.translate_stream(self.request, "p", chunks.append), "answer")
        self.assertEqual(chunks, ["answer"])
        output = [{"type": "reasoning", "content": [{"text": "hidden"}]},
                  {"type": "message", "content": [{"text": "answer"}]}]
        self.assertEqual(provider._extract_responses_text({"output": output}), "answer")
