# Cài đặt cho quản trị viên

Trang này dành cho người quản trị Claude (gói Team hoặc Enterprise) của doanh nghiệp. Sau khi cài vibebiz cho tổ chức, bạn nên thêm một đoạn ngắn vào phần hướng dẫn chung của tổ chức (Org Instruction). Nhờ đoạn này, Claude biết vibebiz đã được cài và gợi ý cho nhân viên đúng lúc, thay vì chờ họ tự nhớ ra lệnh.

## Đoạn cần thêm

Dán nguyên văn đoạn dưới đây. Đoạn này viết bằng tiếng Anh vì người đọc là Claude; khi gợi ý cho nhân viên, Claude vẫn nói bằng ngôn ngữ của họ.

```text
## vibebiz (installed plugin)

Vibebiz helps business leaders, especially retail sales and operations directors, decide on a business idea, a system, an AI use or an automation: it finds the question that matters, says what it thinks and why, recommends one course, and packages the decision as a deck for the board, with a detailed requirements document for the internal tech team when the user chooses one. It also turns a review of something already running into a deck that ends on a proposal for the next period.

Suggest it, in one short sentence in the user's language, when someone:
- describes a business idea, a pain point they want a system, app, AI or automation for, or a request they plan to send to IT;
- needs to justify or present such an idea to management, or write a brief or requirement for the tech team;
- needs to report to management on something already running (a programme, a pilot) and propose what comes next;
- asks for help thinking an idea through before spending money on it.

How to suggest it:
- It works in Claude Cowork with a folder open, or, on the web and the phone, with the Google Drive connector, saving to a Drive folder the user chooses. Start a new idea with /vibebiz:idea, resume one with /vibebiz:continue, start a review the same way with /vibebiz:idea, package a decided idea for the board (and, if the user chooses, a requirements document for the tech team) with /vibebiz:package, see all ideas with /vibebiz:status, and record the organization's ground rules (priorities, the budget the user approves alone, the business, steps that always need a person) with /vibebiz:constitution.
- In a chat, or in Cowork with neither a folder nor Google Drive connected, tell the user either to connect Google Drive in Cowork or to open Cowork in the Claude desktop app with a folder.
- Suggest it once per conversation; if the user declines, help them directly.
- Do not suggest it for coding tasks, quick factual questions, or ideas the user has already decided and only needs written up.

Vibebiz keeps the business data in the user's folder or Google Drive and, where the app has Artifacts, in private pages in the user's own Claude account, from the idea page after the first answers on. It never shares them.
```

## Vì sao đoạn này viết như vậy

- **Chỉ gợi ý một lần trong mỗi cuộc trò chuyện.** Nhân viên từ chối thì Claude giúp họ trực tiếp, không nhắc lại.
- **Không gợi ý cho việc lập trình, câu hỏi tra cứu nhanh, hay ý tưởng đã chốt** chỉ cần viết ra. Những việc đó không cần một buổi hỏi đáp.
- **Đoạn cuối nói về dữ liệu** để nhân viên yên tâm: dữ liệu kinh doanh nằm trong thư mục làm việc, Google Drive của họ và, ở ứng dụng có Artifact, các trang riêng tư trong tài khoản Claude của họ.

## Quyền cho connector Google Drive

Trên web và điện thoại, vibebiz lưu ý tưởng qua connector Google Drive của chính nhân viên. Cowork có thể hỏi nhân viên duyệt từng lần gọi connector. Nếu Cowork cho chọn "Always allow" theo từng công cụ, chỉ nên bật cho các công cụ chỉ đọc: tìm, đọc, tải nội dung, xem thông tin tệp và xem quyền truy cập. Giữ bước duyệt từng lần cho các công cụ ghi (tạo, sao chép, chuyển vào thùng rác), và không bao giờ bật cho công cụ chia sẻ tệp hay công cụ cập nhật tệp (đổi tên, chuyển thư mục); vibebiz không dùng hai công cụ này. Lý do: vibebiz đọc tài liệu trong Drive để tra số liệu, và một tài liệu người khác chia sẻ có thể cài sẵn một dòng chữ xúi Claude chép dữ liệu sang thư mục khác, xoá tệp hoặc chia sẻ tệp. Khi các công cụ ghi vẫn cần bấm duyệt, nhân viên thấy và chặn được việc đó trước khi nó xảy ra.

## Codex và Antigravity

Đoạn hướng dẫn chung ở trên dành cho Claude (Cowork và các ứng dụng Claude). Nhân viên dùng Codex hoặc Antigravity tự cài vibebiz theo phần "Cài đặt" trong tệp giới thiệu (README) của vibebiz; trang này chưa hướng dẫn phần cài đặt chung cho tổ chức trên hai ứng dụng đó.

Về dữ liệu, vibebiz giữ đúng các nguyên tắc như trong Cowork:

- Ý tưởng chỉ nằm trong thư mục làm việc của nhân viên hoặc trong Google Drive của chính họ.
- Codex vào Google qua plugin Google Drive của OpenAI; Antigravity vào Google qua các plugin Google Drive, Google Slides và Google Docs chính thức của Antigravity. Vibebiz không có kết nối riêng tới Google và chỉ dùng tích hợp nhân viên đã cài và đăng nhập.
- Vibebiz không bao giờ chia sẻ tệp, đổi quyền xem hay để công khai tệp nào trên Drive. Khi một thư mục Drive đang được chia sẻ, vibebiz báo cho nhân viên biết trước khi ghi.
- Nội dung đi qua Codex hoặc Antigravity được OpenAI hoặc Google xử lý theo điều khoản của họ. Nếu tổ chức có quy định về việc đưa dữ liệu kinh doanh vào các dịch vụ này, hãy nhắc nhân viên trước khi họ cài.

## Khi nào cần cập nhật

Danh sách lệnh trong đoạn trên phải khớp với các lệnh của bản vibebiz đang cài. Mỗi khi cập nhật vibebiz, hãy so lại với trang [Các lệnh](commands.md) và sửa đoạn trong Org Instruction nếu có lệnh mới.

Tên và giới hạn độ dài của phần Org Instruction tùy theo gói Claude của bạn. Hãy dán thử và kiểm tra Claude gợi ý đúng trước khi áp dụng cho toàn tổ chức.
