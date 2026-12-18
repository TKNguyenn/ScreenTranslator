from __future__ import annotations

import unittest

from app.prompts import build_translation_instructions


class PromptTests(unittest.TestCase):
    def test_address_rules_for_all_styles_and_speeds(self):
        for mode in ("ultra_fast", "fast", "quality"):
            for style in ("engineering", "chat", "email", "work"):
                for overrides in (None, {mode: {style: "Custom {target_language}"}}):
                    with self.subTest(mode=mode, style=style, custom=bool(overrides)):
                        prompt = build_translation_instructions(
                            "auto", "zh-Hant", style, mode, prompt_overrides=overrides)
                        self.assertEqual(prompt.count("forms of address"), 1)
                        self.assertIn("sentence-final", prompt)
                        self.assertIn("Never invent", prompt)
                        self.assertIn("honorifics", prompt)
                        self.assertIn("thưa sếp", prompt)

    def test_embedded_english_for_all_modes_and_styles(self):
        for mode in ("ultra_fast", "fast", "quality"):
            for style in ("engineering", "chat", "email", "work"):
                for overrides in (None, {mode: {style: "Custom {target_language}"}}):
                    with self.subTest(mode=mode, style=style, custom=bool(overrides)):
                        args = ("auto", "vi", style, mode)
                        base = build_translation_instructions(*args, prompt_overrides=overrides)
                        enabled = build_translation_instructions(
                            *args, prompt_overrides=overrides, preserve_embedded_english=True)
                        self.assertTrue(enabled.startswith(base))
                        self.assertNotIn("timeline", base)
                        self.assertEqual(enabled.count("timeline"), 1)
                        self.assertIn("entirely in English", enabled)

    def test_workplace_messages_keep_status_and_avoid_invented_titles(self):
        for mode in ("ultra_fast", "fast", "quality"):
            prompt = build_translation_instructions("vi", "zh-Hant", "work", mode)
            self.assertIn("workplace", prompt)
            self.assertIn("status", prompt)
            self.assertIn("titles", prompt)
            self.assertNotEqual(prompt, build_translation_instructions("vi", "zh-Hant", "email", mode))

    def test_work_distinguishes_milestones_from_sequence_in_written_updates(self):
        for mode in ("ultra_fast", "fast", "quality"):
            with self.subTest(mode=mode):
                prompt = build_translation_instructions("vi", "zh-Hant", "work", mode)
                self.assertIn("written", prompt)
                self.assertIn("milestones", prompt)
                self.assertIn("chronological order", prompt)
                self.assertIn("greetings", prompt)

    def test_engineering_prompt(self) -> None:
        prompt = build_translation_instructions("auto", "vi", "engineering", "quality")
        self.assertIn("industrial automation", prompt)
        self.assertIn("PLC", prompt)
        self.assertIn("Return only the translated text", prompt)

    def test_email_prompt(self) -> None:
        prompt = build_translation_instructions("vi", "en", "email", "quality")
        self.assertIn("professional", prompt)

    def test_chat_prompt(self) -> None:
        prompt = build_translation_instructions("auto", "vi", "chat", "quality")
        self.assertIn("conversational", prompt)


class PerformancePromptTests(unittest.TestCase):
    def test_ultra_fast_is_shorter_than_fast_and_quality(self) -> None:
        ultra = build_translation_instructions("auto", "vi", "engineering", "ultra_fast")
        fast = build_translation_instructions("auto", "vi", "engineering", "fast")
        quality = build_translation_instructions("auto", "vi", "engineering", "quality")
        self.assertLess(len(ultra), len(fast))
        self.assertLess(len(fast), len(quality))
        self.assertIn("Output translation only", ultra)

    def test_ultra_fast_context_changes_style(self) -> None:
        engineering = build_translation_instructions("auto", "vi", "engineering", "ultra_fast")
        email = build_translation_instructions("auto", "vi", "email", "ultra_fast")
        chat = build_translation_instructions("auto", "vi", "chat", "ultra_fast")
        self.assertIn("industrial automation", engineering)
        self.assertIn("professional email", email)
        self.assertIn("natural chat", chat)
