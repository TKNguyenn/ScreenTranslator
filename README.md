<p align="center"><img src="app/assets/logo.png" width="88" alt="AI Screen Translator"></p>
<h1 align="center">AI Screen Translator</h1>
<p align="center">Bôi đen để dịch, khoanh vùng để đọc chữ trong ảnh, bấm 💡 để hiểu thêm.</p>
<p align="center"><strong>Tiếng Việt</strong> · <a href="README_ENG.md">English</a></p>
<p align="center">
  <a href="https://github.com/TKNguyenn/ScreenTranslator/releases/tag/v0.6.2"><img src="https://img.shields.io/badge/version-0.6.2-0D9488" alt="v0.6.2"></a>
  <img src="https://img.shields.io/badge/Windows-10%20%2F%2011%20x64-0078D4" alt="Windows 10 / 11 x64">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB" alt="Python 3.11">
  <img src="https://img.shields.io/badge/UI-PySide6-087F70" alt="PySide6">
</p>
<p align="center"><strong><a href="https://github.com/TKNguyenn/ScreenTranslator/releases/download/v0.6.2/AI-Screen-Translator-0.6.2-Setup.exe">Tải bộ cài Windows v0.6.2</a></strong> · <a href="https://github.com/TKNguyenn/ScreenTranslator/releases/latest">Bản mới nhất</a> · <a href="https://github.com/TKNguyenn/ScreenTranslator/issues">Báo lỗi</a></p>

![Tổng quan với model, kiểu dịch, ngôn ngữ đích và phím tắt](docs/images/overview.png)

**AI Screen Translator** hiển thị bản dịch ngay cạnh nội dung bạn đang đọc. Bạn có thể bắt đầu với **Google Translate Free** mà không cần API key. Kết nối một model AI khi cần chỉnh giọng văn hoặc giải thích thuật ngữ, code PLC và thông báo lỗi.

*Ảnh chụp từ ứng dụng với dữ liệu mẫu. Bấm vào ảnh để xem kích thước đầy đủ.*

## Bắt đầu trong một phút

1. Tải [AI-Screen-Translator-0.6.2-Setup.exe](https://github.com/TKNguyenn/ScreenTranslator/releases/download/v0.6.2/AI-Screen-Translator-0.6.2-Setup.exe) và cài vào thư mục bạn có quyền ghi trên Windows 10/11 x64. Bộ cài đã kèm Python và OCR, không cần quyền quản trị.

   > **Windows SmartScreen** có thể hiện “Windows protected your PC” vì bộ cài chưa có chữ ký số. Cảnh báo này tự nó không có nghĩa là Windows đã phát hiện virus. Nếu bạn đã xác minh bộ cài đến từ [GitHub Releases chính thức](https://github.com/TKNguyenn/ScreenTranslator/releases/tag/v0.6.2) và tin tưởng tệp, bấm **More info → Run anyway** để tiếp tục.

2. Mở app, kết nối Internet rồi bôi đen một câu trong trình duyệt. Chọn **VI** để dịch sang tiếng Việt, **EN** sang tiếng Anh hoặc **繁** sang tiếng Trung phồn thể.
3. Nếu thanh công cụ không hiện, nhấn **Alt+T**. Nếu chữ nằm trong ảnh hoặc bản vẽ, nhấn **Alt+S**, kéo khung quanh chữ rồi thả chuột.

<p align="center"><img src="docs/images/toolbar.png" width="355" alt="Quick Toolbar · VI · EN · 繁 · Explain"></p>

Bản cài mới mặc định dịch sang **tiếng Việt**. Nhấp phải biểu tượng cạnh đồng hồ Windows để đổi **Dịch sang**, **Kiểu dịch**, **API / Model** hoặc **Tốc độ dịch**.

<details>
<summary>Xem hướng dẫn bôi đen và dịch chữ trong ảnh</summary>

Cửa sổ **Hướng dẫn sử dụng** có sáu trang tương tác và tự mở lần đầu. Mở lại từ thanh bên hoặc menu khay hệ thống. Các ví dụ chạy tại máy, nút Sao chép sẽ ghi văn bản mẫu vào clipboard.

| Bôi đen văn bản | Khoanh vùng OCR |
| --- | --- |
| ![Chọn ngôn ngữ trên thanh công cụ](docs/images/selection.png) | ![Nhận diện chữ trong bản vẽ](docs/images/ocr.png) |

</details>

## Dịch hay giải thích?

> Please confirm the lead time before placing the order.

Chọn **VI** để lấy câu tiếng Việt dùng ngay. Bấm **💡** nếu bạn muốn hiểu *lead time* được tính từ lúc nào đến lúc nào trong đơn hàng này.

| Dịch · Xem và thay thế | Explain · Hiểu theo ngữ cảnh |
| --- | --- |
| ![Bản dịch và câu gốc](docs/images/translate.png) | ![Giải thích thuật ngữ lead time](docs/images/explain.png) |
| Xem lại câu gốc, sao chép hoặc thay thế vùng chọn trong ô nhập. App không tự gửi tin nhắn. | Chỉ có Sao chép, Ghim và Đóng. Không thay văn bản gốc và không dùng cache dịch. |

Kéo thanh tiêu đề để di chuyển popup, kéo cạnh hoặc góc để đổi kích thước. **Explain** cần model AI hỗ trợ Chat Completions hoặc Responses. Đổi ngôn ngữ trả lời riêng tại **Quick UX → Ngôn ngữ Explain**. Mặc định là tiếng Việt.

## Phím tắt mặc định

| Phím tắt | Thao tác |
| --- | --- |
| <kbd>Alt</kbd> + <kbd>T</kbd> | Dịch vùng chọn và mở popup. |
| <kbd>Alt</kbd> + <kbd>Shift</kbd> + <kbd>T</kbd> | Dịch và thay thế trực tiếp trong ô nhập. |
| <kbd>Alt</kbd> + <kbd>S</kbd> | Khoanh vùng màn hình để nhận diện chữ và dịch. |
| <kbd>Alt</kbd> + <kbd>1</kbd> / <kbd>2</kbd> / <kbd>3</kbd> | Đổi đích sang tiếng Việt / tiếng Anh / tiếng Trung phồn thể. |

Đổi tổ hợp trong **Cài đặt** rồi bấm **Lưu & áp dụng hotkey**. Một số ứng dụng không cung cấp vùng chọn qua Windows UI Automation. Xem [cách xử lý lỗi toolbar và phím tắt](docs/QuickUX_Windows_Troubleshooting.md).

## Chọn dịch vụ dịch

| Dịch vụ | Cần chuẩn bị | Explain |
| --- | --- | --- |
| Google Translate Free | Dùng ngay, không cần key. Endpoint không chính thức có thể giới hạn lượt dịch. | — |
| Google Cloud Translation | API key, dịch vụ đã bật và tài khoản thanh toán. | — |
| Microsoft Translator | Key và Region của tài nguyên Azure Translator. | — |
| AI Trial | Key riêng do nhà phát triển cấp, model có sẵn. | ✓ |
| API tương thích OpenAI | Base URL, API key và mã model do provider cung cấp. | ✓ |

### Kết nối model AI

1. Vào **Provider & Model → + Thêm**. Chọn `openai_compatible`, nhập **Base URL** và **API key**. Để **Endpoint** ở `auto` nếu chưa biết chọn gì.
2. Bấm **+ Thêm model**, nhập đúng mã model rồi chọn trong **Model đang dùng**.
3. Bấm **Test provider / model hiện tại**. Lượt thử có thể tính phí. Chọn **Provider đang áp dụng** rồi bấm **Lưu & áp dụng**.

### Thinking Effort trong v0.6.2

Vào **Provider & Model**, chọn provider AI hoặc Trial rồi cuộn xuống **Thinking Effort**. Đặt mức suy luận riêng cho **Cực nhanh**, **Nhanh**, **Chuẩn** và **Explain**, sau đó bấm **Lưu & áp dụng**. Bốn kiểu dịch dùng chung mức của tốc độ đang chọn. Đổi tốc độ dịch không ảnh hưởng đến mức của Explain.

<p align="center"><img src="docs/images/thinking-effort.png" width="570" alt="Bốn lựa chọn Thinking Effort đều ở mức Default"></p>

- **Default** là thiết lập ban đầu cho cả bốn ô. App không thêm tham số suy luận vào yêu cầu.
- **None** gửi giá trị `none`. Các mức còn lại gồm **Minimal**, **Low**, **Medium**, **High** và **XHigh**.
- Dùng Chat Completions hoặc Responses để đặt mức riêng. Mức hỗ trợ tùy model và gateway. Nếu bị từ chối, thử mức khác hoặc chọn **Default**.

Mức cao hơn có thể tăng thời gian phản hồi và chi phí. App lưu cache bản dịch riêng theo mức suy luận, nên bạn có thể đổi mức và thử lại cùng một câu.

<details>
<summary>Thiết lập Trial, Microsoft và Google Cloud</summary>

- **Trial** — Bấm **+ Trial** nếu danh sách cũ chưa có Trial. Nhập key, chọn model và endpoint. Có thể chỉnh streaming theo từng tốc độ. Thanh hạn mức ước tính theo model và các lượt dịch hoặc kiểm tra thành công trên máy, đặt lại theo ngày giờ Việt Nam. Hạn mức thực tế do gateway quản lý.
- **Microsoft** — Bấm **+ Microsoft**, nhập Key 1 hoặc Key 2 và Region khớp với Azure. Bấm **Kiểm tra Microsoft Translator**, chọn provider rồi lưu. Thống kê tháng cộng các profile Microsoft trên máy, dùng `X-Metered-Usage` nếu có và ước lượng khi thiếu. Kiểm tra số liệu tính phí trong Azure.
- **Google Cloud** — Xem [hướng dẫn cấu hình Google](docs/Google_Providers_V0_4_1_5.md).

</details>

## Chỉnh giọng văn với AI

Trong menu khay hệ thống, chọn **Engineer** cho tài liệu kỹ thuật, **Chat** cho hội thoại, **Email** cho thư từ hoặc **Công việc chuyên nghiệp** cho báo cáo tiến độ và yêu cầu lịch sự. **Prompt Editor** cho phép chỉnh riêng từng kiểu ở ba tốc độ Cực nhanh, Nhanh và Chuẩn.

Trong **Prompt Editor**, bật **Giữ nguyên từ tiếng Anh xen kẽ** để giữ những từ như `timeline` trong câu tiếng Việt. Tùy chọn mặc định tắt, tự lưu và áp dụng cho cả 12 tổ hợp. Câu hoàn toàn bằng tiếng Anh vẫn được dịch bình thường. Dưới đây là một ví dụ khi dùng kiểu Công việc chuyên nghiệp để dịch sang tiếng Trung phồn thể.

> Tôi đã sắp xếp timeline theo mốc thời gian rồi thưa sếp.<br>
> 主管，我已依照各時間點排好 timeline。

Trong ví dụ này, AI giữ `timeline` và chuyển lời thưa gửi lên đầu câu. Kết quả tùy model. Google và Microsoft dịch trực tiếp, không dùng prompt AI.

## Dữ liệu và quyền riêng tư

- Bôi đen để hiện toolbar chưa gửi nội dung đi. Khi bạn yêu cầu dịch hoặc Explain, app gửi văn bản cần xử lý tới dịch vụ đã chọn. OCR chạy trên máy, ảnh chụp màn hình không được gửi cho dịch vụ dịch.
- **Giữ riêng `providers.json` và bản xuất provider.** Các file này có thể chứa API key dạng văn bản. Cache có thể chứa cả câu gốc và bản dịch.

<details>
<summary>Vị trí lưu, cập nhật và gỡ cài đặt</summary>

Thư mục cài đặt mặc định là `%LOCALAPPDATA%\Programs\AIScreenTranslator`.

| Đường dẫn | Nội dung |
| --- | --- |
| `config.json` | Phím tắt, tùy chọn dịch và cấu hình riêng từng provider. |
| `providers.json` | Thông tin kết nối, API key và model. |
| `prompts.json` | Prompt tùy chỉnh. |
| `data/` | Cache, lựa chọn trong khay hệ thống, thống kê sử dụng và log. |

App kiểm tra bản ổn định khi khởi động tối đa một lần mỗi ngày theo giờ Việt Nam. Bấm **Check for updates** để kiểm tra thủ công, sau đó **Update to…** để tải và cài. Cập nhật giữ lại cấu hình và dữ liệu. Khi chạy từ source, cập nhật bằng Git.

Chạy `Uninstall.exe` hoặc gỡ từ Windows Settings → Apps. Bạn có thể giữ lại riêng `providers.json` và `prompts.json` hoặc xóa toàn bộ dữ liệu ứng dụng.

</details>

## Chạy từ mã nguồn

Trên Windows, cài Git và Python 3.11 x64 kèm Python Launcher, rồi chạy trong PowerShell.

```powershell
git clone https://github.com/TKNguyenn/ScreenTranslator.git
cd ScreenTranslator
.\run.bat
```

`run.bat` tạo môi trường ảo, cài thư viện và tạo cấu hình từ mẫu nếu thiếu. Sau khi thoát ứng dụng, chạy bộ kiểm thử bằng lệnh sau.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

## Tài liệu và hỗ trợ

Live Screen Translate và dịch trực tiếp file PDF chưa có trong v0.6.2. Dùng **Alt+S** để đọc một vùng trên trang PDF đang mở.

- [Cài đặt và đóng gói Windows](docs/Windows_Release.md) · [Thư viện bên thứ ba](packaging/licenses/THIRD-PARTY-NOTICES.txt)
- [Lịch sử phát hành](https://github.com/TKNguyenn/ScreenTranslator/releases) · [Báo lỗi hoặc góp ý](https://github.com/TKNguyenn/ScreenTranslator/issues)

Khi báo lỗi, ghi phiên bản Windows, ứng dụng đang dùng, provider và các bước tái hiện. Xóa API key và nội dung riêng tư trước khi gửi trích đoạn từ `data/logs/app.log`.
