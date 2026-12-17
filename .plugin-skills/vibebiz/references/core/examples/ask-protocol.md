# Example: one interview round, asked and written back (Vietnamese)

Opened when a model of a whole round's wording helps: the round, the open question, the answers and their write-back.

Fictional idea: chuỗi thời trang "Áo Mây" (fictional) muốn "dùng AI nhắc khách cũ quay lại mua". Intake is done and this is round 1 (router "Frontier", "Round 1"): A (problem) has no prerequisites and comes first, then one outcome question and one challenge question. The router hands over one A question, one C question, one challenge question and one open A question.

The `AskUserQuestion` call (on another host, the same questions in its own tool's fields, section 0):

```json
{
  "questions": [
    {
      "header": "Lý do",
      "question": "Lý do chính khiến anh/chị muốn nhắc khách cũ quay lại mua ngay trong năm nay là gì?",
      "multiSelect": false,
      "options": [
        {"label": "Doanh thu khách cũ giảm (Đề xuất)", "description": "Hợp với điều anh/chị kể lúc đầu; mục tiêu sẽ đo bằng doanh thu từ khách đã từng mua."},
        {"label": "Tìm khách mới quá tốn", "description": "Mục tiêu sẽ đo bằng chi phí để có một đơn hàng, so giữa khách mới và khách cũ."},
        {"label": "Đối thủ đã làm", "description": "Cần xem đối thủ làm gì và kết quả ra sao trước khi đặt mục tiêu."}
      ]
    },
    {
      "header": "Kết quả",
      "question": "Nếu Áo Mây nhắc khách cũ quay lại mua, anh/chị muốn thấy kết quả nào thay đổi, và đo nó bằng gì?",
      "multiSelect": false,
      "options": [
        {"label": "Tỷ lệ khách mua lần hai (Đề xuất)", "description": "Đếm được ngay từ lịch sử mua hàng, và sát nhất với chuyện khách không quay lại mà anh/chị kể."},
        {"label": "Doanh thu từ khách cũ", "description": "Dễ trình ban lãnh đạo, nhưng lẫn tác động của giảm giá và mùa vụ."},
        {"label": "Số khách mở tin nhắc", "description": "Thấy sớm sau vài ngày, nhưng không cho biết khách có mua hay không."}
      ]
    },
    {
      "header": "Rủi ro",
      "question": "Theo kinh nghiệm bán lẻ thời trang, khách thẻ thành viên hay chỉ quay lại khi có giảm giá, nên tin nhắc không kèm ưu đãi có thể không kéo được khách cũ của Áo Mây. Anh/chị muốn xử lý rủi ro này thế nào?",
      "multiSelect": false,
      "options": [
        {"label": "Thử ở vài cửa hàng trước (Đề xuất)", "description": "Rẻ và dễ quay lại: biết tin nhắc có tác dụng hay không trước khi làm cho cả chuỗi."},
        {"label": "Nhắc kèm ưu đãi", "description": "Dễ kéo khách hơn, nhưng mất một phần lợi nhuận trên mỗi đơn."},
        {"label": "Chấp nhận rủi ro này", "description": "Làm cho cả chuỗi ngay; nếu khách không phản hồi, chi phí nhắn tin không thu về."}
      ]
    }
  ]
}
```

Then the open question, in plain text: "Lần gần nhất anh/chị thấy rõ một nhóm khách quen không quay lại là khi nào? Kể ngắn chuyện đã xảy ra giúp em."

The user chooses "Doanh thu khách cũ giảm" and "Tỷ lệ khách mua lần hai", skips the risk question, and answers the open question: "Sau đợt sale tháng 7, khách thẻ thành viên ở 3 cửa hàng gần như không quay lại tới tháng 9."

Write-back in `spec.md`:

```markdown
## Clarifications

### Session 2026-11-12

- Q: Lý do chính khiến anh/chị muốn nhắc khách cũ quay lại mua ngay trong năm nay là gì? → A: Doanh thu khách cũ giảm
- Q: Nếu Áo Mây nhắc khách cũ quay lại mua, anh/chị muốn thấy kết quả nào thay đổi, và đo nó bằng gì? → A: Tỷ lệ khách mua lần hai
- Skipped: Theo kinh nghiệm bán lẻ thời trang, khách thẻ thành viên hay chỉ quay lại khi có giảm giá, nên tin nhắc không kèm ưu đãi có thể không kéo được khách cũ của Áo Mây. Anh/chị muốn xử lý rủi ro này thế nào?
- Q: Lần gần nhất anh/chị thấy rõ một nhóm khách quen không quay lại là khi nào? Kể ngắn chuyện đã xảy ra giúp em. → A: Sau đợt sale tháng 7, khách thẻ thành viên ở 3 cửa hàng gần như không quay lại tới tháng 9.
```

The answers also go into `## Problem & Why` (why now, the most recent occurrence) and `## Outcome` (the result to change and its measure); `decisions.md` gets D-001 (lý do chính) and D-002 (chỉ số đo kết quả). The risk is written into `## Cost & Risk` whatever the answer; because it was skipped, not dismissed, it stays open and nothing goes to `decisions.md`. In `coverage.md`, A moves from `missing` to `partial` (frequency and current cost are still open), and C moves from `missing` to `partial`: baseline, target, time frame, guardrail and kill criterion are still open. The router then counts the round and writes `next_step`, and the table of contents is rebuilt.
