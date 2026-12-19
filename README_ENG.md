<p align="center"><img src="app/assets/logo.png" width="88" alt="AI Screen Translator"></p>
<h1 align="center">AI Screen Translator</h1>
<p align="center">Select text to translate it, capture a region to read an image, or click 💡 for an explanation.</p>
<p align="center"><a href="README.md">Tiếng Việt</a> · <strong>English</strong></p>
<p align="center">
  <a href="https://github.com/TKNguyenn/ScreenTranslator/releases/tag/v0.6.2"><img src="https://img.shields.io/badge/version-0.6.2-0D9488" alt="v0.6.2"></a>
  <img src="https://img.shields.io/badge/Windows-10%20%2F%2011%20x64-0078D4" alt="Windows 10 / 11 x64">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB" alt="Python 3.11">
  <img src="https://img.shields.io/badge/UI-PySide6-087F70" alt="PySide6">
</p>
<p align="center"><strong><a href="https://github.com/TKNguyenn/ScreenTranslator/releases/download/v0.6.2/AI-Screen-Translator-0.6.2-Setup.exe">Download for Windows v0.6.2</a></strong> · <a href="https://github.com/TKNguyenn/ScreenTranslator/releases/latest">Latest release</a> · <a href="https://github.com/TKNguyenn/ScreenTranslator/issues">Report an issue</a></p>

![Dashboard showing the model, style, target language and shortcuts](docs/images/overview.png)

**AI Screen Translator** shows translations next to the text you’re reading. Start with **Google Translate Free** without an API key. Connect an AI model for control over tone or to explain terms, PLC code and error messages.

*Screenshots use sample data. The app interface is in Vietnamese. The steps below include the labels you’ll see on screen.*

## Your first translation

1. Download [AI-Screen-Translator-0.6.2-Setup.exe](https://github.com/TKNguyenn/ScreenTranslator/releases/download/v0.6.2/AI-Screen-Translator-0.6.2-Setup.exe) and install it in a writable folder on Windows 10/11 x64. Python and OCR are bundled. No administrator access is required.

   > **Windows SmartScreen** may show “Windows protected your PC” because the installer is unsigned. This warning alone does not mean Windows has detected a virus. If you’ve verified that the installer came from the [official GitHub release](https://github.com/TKNguyenn/ScreenTranslator/releases/tag/v0.6.2) and trust the file, click **More info → Run anyway** to continue.

2. Open the app with an internet connection and select a sentence in your browser. Click **VI** for Vietnamese, **EN** for English or **繁** for Traditional Chinese.
3. If the toolbar doesn’t appear, press **Alt+T**. For text inside an image or drawing, press **Alt+S**, drag a box around the text and release.

<p align="center"><img src="docs/images/toolbar.png" width="355" alt="Quick Toolbar · VI · EN · 繁 · Explain"></p>

The default target is **Vietnamese**. Right-click the tray icon near the Windows clock to change the target (**Dịch sang**), style (**Kiểu dịch**), provider (**API / Model**) or speed (**Tốc độ dịch**).

<details>
<summary>See the selection and screen capture walkthroughs</summary>

The six-page guide opens on first launch. Reopen **Hướng dẫn sử dụng** from the sidebar or tray menu. The demos run locally. The Copy button puts sample text on your clipboard.

| Select text | Capture a region |
| --- | --- |
| ![Choose a toolbar language](docs/images/selection.png) | ![Read text in a drawing](docs/images/ocr.png) |

</details>

## Translate or explain?

> Please confirm the lead time before placing the order.

Choose **VI** for a Vietnamese sentence you can reuse. Click **💡** to understand when *lead time* starts and ends in this order.

| Translate · Review and replace | Explain · Understand the context |
| --- | --- |
| ![Translation alongside the original text](docs/images/translate.png) | ![Explanation of the term lead time](docs/images/explain.png) |
| Compare with the original, copy the result or replace selected text in an editable field. The app never sends your message. | Copy, pin or close. Explain leaves your selection intact and bypasses the translation cache. |

Drag the popup title bar to move it or an edge to resize it. **Explain** requires an AI model with Chat Completions or Responses. Set its language independently under **Quick UX → Ngôn ngữ Explain**. It defaults to Vietnamese.

## Default shortcuts

| Shortcut | Action |
| --- | --- |
| <kbd>Alt</kbd> + <kbd>T</kbd> | Translate the selection in a popup. |
| <kbd>Alt</kbd> + <kbd>Shift</kbd> + <kbd>T</kbd> | Translate and replace selected text in an editable field. |
| <kbd>Alt</kbd> + <kbd>S</kbd> | Capture a screen region for OCR and translation. |
| <kbd>Alt</kbd> + <kbd>1</kbd> / <kbd>2</kbd> / <kbd>3</kbd> | Switch to Vietnamese / English / Traditional Chinese respectively. |

Change shortcuts in **Cài đặt** (Settings), then click **Lưu & áp dụng hotkey**. Some apps don’t expose selections through Windows UI Automation. See [toolbar and shortcut troubleshooting](docs/QuickUX_Windows_Troubleshooting.md).

## Choose a provider

| Provider | What you need | Explain |
| --- | --- | --- |
| Google Translate Free | Ready to use without a key. The unofficial endpoint may rate-limit requests. | — |
| Google Cloud Translation | API key, enabled API and billing. | — |
| Microsoft Translator | Azure Translator key and resource region. | — |
| AI Trial | A key from the developer. Models are preset. | ✓ |
| OpenAI-compatible API | Base URL, API key and the provider’s model ID. | ✓ |

### Connect an AI model

1. Open **Provider & Model → + Thêm** (Add). Choose `openai_compatible`, enter the **Base URL** and **API key**, and leave **Endpoint** on `auto` if unsure.
2. Click **+ Thêm model** (Add model), enter the exact ID and select it under **Model đang dùng** (Current model).
3. Click **Test provider / model hiện tại** to test the connection. The request may incur a charge. Select **Provider đang áp dụng** (Active provider) and click **Lưu & áp dụng** (Save and apply).

### Thinking Effort in v0.6.2

Open **Provider & Model**, select an AI provider or Trial, then scroll to **Thinking Effort**. Set the effort for **Cực nhanh** (Ultra Fast), **Nhanh** (Fast), **Chuẩn** (Quality) and **Explain**, then click **Lưu & áp dụng** (Save and apply). All four translation styles share the setting for the selected speed. Explain keeps its own setting when you switch speeds.

<p align="center"><img src="docs/images/thinking-effort.png" width="570" alt="All four Thinking Effort controls set to Default"></p>

- **Default** is the initial setting for all four controls. The app adds no reasoning parameter to the request.
- **None** sends `none`. The other choices are **Minimal**, **Low**, **Medium**, **High** and **XHigh**.
- Use Chat Completions or Responses to set an explicit level. Support varies by model and gateway. If a request is rejected, try a different level or return to **Default**.

Higher levels may increase response time and cost. The translation cache separates results by effort level, so you can compare levels using the same sentence.

<details>
<summary>Trial, Microsoft and Google Cloud setup</summary>

- **Trial** — Click **+ Trial** if missing. Enter your key, choose a model and endpoint, and adjust streaming by speed. The local usage bar estimates successful translations and tests by model. It resets daily on Vietnam time. The gateway determines your actual quota.
- **Microsoft** — Click **+ Microsoft**, supply Key 1 or Key 2 and the matching Azure region, then click **Kiểm tra Microsoft Translator**, select the provider and save. Monthly totals combine local Microsoft profiles using `X-Metered-Usage` when available and estimates otherwise. Consult Azure for billing.
- **Google Cloud** — See the [Google provider guide](docs/Google_Providers_V0_4_1_5.md).

</details>

## Fine-tune AI translations

In the tray menu, choose **Engineer** for technical text, **Chat** for conversation, **Email** for correspondence or **Công việc chuyên nghiệp** (Work) for status updates and polite requests. **Prompt Editor** lets you customize each style at three speeds (Ultra Fast, Fast and Quality).

In **Prompt Editor**, enable **Giữ nguyên từ tiếng Anh xen kẽ** to keep English terms like `timeline` in Vietnamese sentences. The app saves this setting automatically. It applies to all 12 combinations and is off by default. Full English sentences still translate normally. Here’s an example using Work and Traditional Chinese.

> Tôi đã sắp xếp timeline theo mốc thời gian rồi thưa sếp.<br>
> 主管，我已依照各時間點排好 timeline。

Here the model keeps `timeline` and moves the form of address to the start. Results vary by model. Google and Microsoft translate directly without AI prompts.

## Data and privacy

- Selecting text to display the toolbar sends no translation request. When you translate or use Explain, the selected provider receives the text to process. OCR runs locally and the translation service receives only the recognized text from a capture.
- **Keep `providers.json` and exported provider files private.** They may contain plain-text API keys. The cache may contain both source text and translations.

<details>
<summary>Storage, updates and uninstalling</summary>

The default installation folder is `%LOCALAPPDATA%\Programs\AIScreenTranslator`.

| Path | Contents |
| --- | --- |
| `config.json` | Shortcuts, translation preferences and per-provider settings. |
| `providers.json` | Connection details, API keys and models. |
| `prompts.json` | Custom prompts. |
| `data/` | Cache, tray preferences, usage counters and logs. |

The app checks for stable releases on startup once per day on Vietnam time. Use **Check for updates** for a manual check, then **Update to…** to download and install. Updates retain settings and data. For source installs, use Git.

Run `Uninstall.exe` or use Windows Settings → Apps. You can keep just `providers.json` and `prompts.json` or remove all app data.

</details>

## Run from source

Install Git and Python 3.11 x64 with the Python Launcher on Windows, then run these commands in PowerShell.

```powershell
git clone https://github.com/TKNguyenn/ScreenTranslator.git
cd ScreenTranslator
.\run.bat
```

`run.bat` creates a virtual environment, installs dependencies and fills in missing configuration files from examples. After exiting the app, run the test suite with the following command.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

## Documentation and support

Live Screen Translate and direct PDF translation are unavailable in v0.6.2. Use **Alt+S** to read a region of an open PDF.

- [Windows installation and packaging](docs/Windows_Release.md) · [Third-party notices](packaging/licenses/THIRD-PARTY-NOTICES.txt)
- [Release history](https://github.com/TKNguyenn/ScreenTranslator/releases) · [Report a bug or request a feature](https://github.com/TKNguyenn/ScreenTranslator/issues)

Include your Windows version, the app you were translating in, the provider and steps to reproduce. Remove API keys and private text before sharing excerpts from `data/logs/app.log`.
