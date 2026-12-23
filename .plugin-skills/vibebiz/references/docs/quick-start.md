# Bắt đầu nhanh với vibebiz

Bạn có ý tưởng kinh doanh hay vận hành, nhưng chưa chắc mình viết được thành một tài liệu chuyên nghiệp? vibebiz chính là dành cho bạn.

Hướng dẫn này giúp bạn làm quen với vibebiz trong vài phút: từ một câu ý tưởng ban đầu đến khi nhận bản trình bày hoàn chỉnh để trình ban lãnh đạo.

Quy trình tổng quan: từ ý tưởng ban đầu của giám đốc kinh doanh, hoặc một việc đang chạy cần tổng kết, vibebiz phỏng vấn qua các vòng ngắn có chọn lọc rồi tạo bản trình bày cho ban lãnh đạo để xin duyệt. Nếu bạn cần, vibebiz làm thêm tài liệu yêu cầu chi tiết cho người sẽ làm.

---

## 1. Chuẩn bị

Bạn chỉ cần:
- **Một ứng dụng có cài vibebiz.** Ứng dụng chính là **Claude Cowork** (trên máy tính, trên web hoặc điện thoại). vibebiz cũng chạy trong **Claude Code**, **Codex** và **Antigravity**. Cách cài cho từng ứng dụng nằm trong phần "Cài đặt" của tệp giới thiệu (README) trên trang GitHub của vibebiz:
  - Cowork: tải tệp `vibebiz.plugin` ở bản phát hành mới nhất, rồi vào Cài đặt › Plugin, chọn "Tải plugin lên".
  - Claude Code: gõ `claude plugin marketplace add finolabs/plugins` rồi `claude plugin install vibebiz@finolabs`. Nếu đang ở trong Claude Code và đã thêm danh mục plugin của FINOLABS, gõ `/plugin install vibebiz@finolabs` cũng được. Nếu danh mục chưa có vibebiz, lệnh cài sẽ báo không tìm thấy. Khi đó, hãy tải tệp `vibebiz.plugin` lên Claude như với Cowork; Claude Code sẽ tự nhận bản này với tên `vibebiz@synced`.
  - Codex: gõ `codex plugin marketplace add finolabs/plugins` rồi `codex plugin add vibebiz@finolabs`. Nếu danh mục chưa có vibebiz, lệnh cài sẽ báo không tìm thấy; hãy chờ đến khi vibebiz có trong danh mục.
  - Antigravity: gõ `agy plugin install https://github.com/finolabs/vibebiz`. Nếu cài từ địa chỉ web không được, hãy tải mã nguồn của bản phát hành mới nhất, giải nén, rồi cài thư mục vừa giải nén bằng lệnh `agy plugin install`, kèm đường dẫn tới thư mục đó.
- Một nơi để vibebiz lưu các tệp ý tưởng, chọn một trong hai:
  - **Trên máy tính:** mở sẵn một thư mục trong ứng dụng (trong Cowork là thư mục làm việc; trong Claude Code, Codex hay Antigravity là thư mục dự án bạn đang mở). Đây là cách nên dùng nếu bạn làm việc chủ yếu trên máy.
  - **Trong Google Drive:** nối Google Drive cho ứng dụng bạn đang dùng. Cowork: vào phần kết nối (Connectors) của Cowork. Claude Code: vào phần kết nối của ứng dụng Claude. Codex: cài plugin Google Drive trong Codex rồi đăng nhập tài khoản Google. Antigravity: cài plugin Google Drive chính thức của Antigravity rồi đăng nhập tài khoản Google. Lần đầu, vibebiz hỏi bạn chọn thư mục Drive nào; sau đó mọi thiết bị và mọi ứng dụng đã nối Drive đều dùng chung thư mục ấy. Xem thêm [câu hỏi 12](faq.md#12-tôi-dùng-được-vibebiz-trên-cowork-bản-web-hoặc-điện-thoại-không) và [câu hỏi 14](faq.md#14-tôi-dùng-vibebiz-trong-claude-code-codex-hoặc-antigravity-được-không).
- Không cần biết lập trình. Trong Cowork, bạn không phải mở cửa sổ dòng lệnh (terminal); ở các ứng dụng còn lại, bạn chỉ gõ dòng lệnh lúc cài.

---

## 2. Bắt đầu ý tưởng đầu tiên

Trong cuộc trò chuyện ở Claude Cowork, bạn gõ:

```
/vibebiz:idea
```

Claude Code cũng dùng đúng lệnh này. Trong Codex bạn gõ `$idea`, trong Antigravity gõ `/idea`; các lệnh khác trong hướng dẫn này cũng đổi theo cách đó (ví dụ `$continue` trong Codex, `/continue` trong Antigravity).

Nếu không nhớ tên lệnh, bạn gõ `/vibebiz` rồi kể ý tưởng, vibebiz sẽ chọn lệnh phù hợp.

Bạn cũng có thể nói bằng lời thường: *"Tôi có ý tưởng dùng AI nhắc khách cũ quay lại mua hàng"* hay *"Tôi muốn làm ứng dụng quản lý hàng tồn cho các cửa hàng"*.

Muốn tổng kết một việc đang chạy, bạn cũng gõ lệnh này, ví dụ *"Tổng kết một năm trình diễn sản phẩm cuối tuần để xin ngân sách năm sau"*. Nếu chưa rõ bạn muốn làm mới hay tổng kết, vibebiz hỏi lại đúng một câu.

**Lần đầu sử dụng**:
- vibebiz tạo sẵn cấu trúc thư mục làm việc gồm mục lục (`index.html` trên máy tính, `index.json` trên Google Drive) và tệp luật chung `constitution.md`.
- Ngay khi bạn mô tả ý tưởng, vibebiz lưu lời bạn nói vào một bản nháp riêng và đánh dấu những chỗ chưa rõ.
- vibebiz mời bạn ghi vài luật chung (ngành hàng, mức chi bạn tự duyệt, việc luôn cần người duyệt). Bạn có thể chọn "Để sau" để đi thẳng vào ý tưởng; luật chung có thể bổ sung bất cứ lúc nào bằng lệnh `/vibebiz:constitution`.
- vibebiz hỏi bạn một câu mở về tình huống thật gần nhất khiến bạn nảy ra ý tưởng. Nếu bạn đã kể sẵn một tình huống như vậy, vibebiz dùng ngay làm câu trả lời mở đầu.

Xin bộ slide ngay hay nói "làm luôn" không thay cho câu trả lời mở đầu. vibebiz vẫn hỏi vòng đầu tiên trước khi làm tài liệu (xem [câu hỏi 18](faq.md#18-tôi-muốn-có-bộ-slide-ngay-sao-vibebiz-vẫn-hỏi-trước)).

Khi đã có câu trả lời mở đầu, vibebiz bổ sung bản nháp đã lưu và bắt đầu các vòng phỏng vấn ngắn.

---

## 3. Cách trả lời các vòng phỏng vấn

vibebiz không hỏi lan man. Thay vào đó, vibebiz chia việc làm rõ ý tưởng thành từng vòng ngắn gọn:

Mỗi vòng gồm tối đa bốn câu có ngữ cảnh độc lập, phần lớn là trắc nghiệm với phương án gợi ý đứng đầu, không có lựa chọn thừa, và câu trả lời được lưu ngay vào hồ sơ ý tưởng.

- **Tối đa 4 câu hỏi mỗi vòng**: Mỗi câu đều có ngữ cảnh độc lập, giải thích rõ vì sao cần hỏi.
- **Phương án đề xuất đứng đầu**: Mỗi câu trắc nghiệm có 2 đến 4 phương án, phương án vibebiz đề xuất luôn ở vị trí đầu tiên kèm lý do ngắn gọn.
- **Có thể bỏ qua**: Nếu chưa có số liệu hoặc chưa muốn quyết, bạn bấm "Bỏ qua" (Skip). Câu bỏ qua không tính là đã đồng ý và sẽ được hỏi lại khi phù hợp.
- **Ở ứng dụng khác Cowork**: câu hỏi hiện bằng nút chọn của chính ứng dụng đó. Nếu ứng dụng chỉ nhận ít câu hơn mỗi lần (Codex nhận tối đa ba câu), vibebiz chia vòng thành vài lượt mà không bỏ câu nào. Nếu ứng dụng không có nút chọn, vibebiz hỏi bằng tin nhắn thường, các phương án được đánh số; bạn trả lời bằng số hoặc bằng lời của mình.
- **Vòng đầu tiên hỏi đích đến**: Vòng đầu hỏi người duyệt đã đặt câu hỏi nào chưa, để bản trình bày trả lời đúng câu đó. Vòng đầu cũng luôn có một câu về kết quả bạn muốn và cách đo (với bản tổng kết là kỳ tổng kết và mốc so sánh), cùng một lý do cụ thể khiến mục tiêu hay giải pháp bạn đang nghĩ có thể không đạt. Từ đó trở đi, vòng nào cũng nêu ít nhất một điều có thể sai và không bao giờ khen.
- **Dòng "Bước n/m"**: Khi một vòng đi theo một phương pháp phân tích, dòng đầu cho biết bạn đang ở câu thứ mấy và bước đó để tìm ra điều gì, ví dụ "Bước 2/3: tìm gốc vấn đề". Bạn chỉ cần trả lời, không cần biết đó là phương pháp gì (xem [câu hỏi 19](faq.md#19-dòng-bước-23--ở-đầu-một-vòng-hỏi-nghĩa-là-gì)).
- **Trang ý tưởng lớn dần**: Sau câu mở đầu, vibebiz gửi bạn một trang tóm tắt ý tưởng và cập nhật trang đó sau mỗi vòng, để bạn thấy điều gì đã chốt, con số nào đã có và chỗ nào còn thiếu. Đó là trang riêng tư trong Claude, hoặc một trang trong thư mục của ý tưởng; phiên nào không làm được cả hai thì vibebiz tóm tắt trong khung chat. Đây chưa phải bản để trình (xem [câu hỏi 21](faq.md#21-trang-ý-tưởng-vibebiz-gửi-trong-lúc-hỏi-là-gì)).
- **Lưu ngay lập tức**: Sau mỗi vòng, mọi câu trả lời được ghi thẳng vào tệp ý tưởng. Bạn có thể tắt máy bất cứ lúc nào mà không lo mất dữ liệu.
- **Thường là 3 vòng mỗi buổi**: Sau 3 vòng, hoặc sớm hơn nếu phần còn lại phải chờ người khác trả lời, vibebiz dừng lại và hỏi bạn muốn:
  1. *Hỏi tiếp*: nếu bạn còn thời gian và muốn làm rõ thêm.
  2. *Tạm dừng*: để nghỉ ngơi hoặc thu thập thêm số liệu, hôm sau làm tiếp.
  3. *Lấy bản nháp*: xuất tài liệu, các điểm chưa trả lời sẽ được ghi rõ là "chưa làm rõ". Trước khi xuất, vibebiz hỏi một vòng chốt ngắn (xem mục 6).

---

## 4. Tạm dừng và làm tiếp

Khi quay lại sau vài giờ hoặc vài ngày, bạn không cần nhớ lần trước đã trao đổi những gì. Chỉ cần gõ:

```
/vibebiz:continue
```

hoặc nói: *"Làm tiếp ý tưởng nhắc khách quay lại"*.

Vibebiz đọc lại toàn bộ tệp và giữ nguyên các phần bạn đã tự sửa. Nếu phần mở đầu còn dang dở, vibebiz tiếp tục từ chỗ đã lưu. Nếu thư mục chưa có ý tưởng nào, vibebiz báo tên thư mục rồi bắt đầu từ yêu cầu của bạn. Khi phần mở đầu đã hoàn tất, vibebiz gửi **bản tóm tắt đúng 3 dòng**:
1. **Đã rõ**: các điểm quan trọng đã thống nhất.
2. **Dừng ở**: ngày làm việc gần nhất và việc còn dang dở.
3. **Câu hỏi tiếp theo**: chủ đề vibebiz sẽ hỏi tiếp.

Sau đó, vòng phỏng vấn tiếp tục bình thường.

---

## 5. Xem tổng quan các ý tưởng

Bất cứ lúc nào, bạn có thể gõ:

```
/vibebiz:status
```

vibebiz hiển thị bảng danh sách mọi ý tưởng trong thư mục làm việc: trạng thái hiện tại, mức độ hoàn thành (ví dụ: `9/15 điểm đã rõ`), số liệu ước tính đã qua kỹ thuật thẩm định hay chưa (với ý tưởng có tài liệu cho đội kỹ thuật), và việc cần làm tiếp theo.

Nếu lưu ý tưởng trên máy tính, bạn cũng có thể mở tệp `index.html` trong thư mục làm việc bằng trình duyệt web bất kỳ để xem bảng mục lục trực quan kèm nút sao chép lệnh tiện lợi.

---

## 6. Đóng gói tài liệu trình duyệt

Khi ý tưởng đã sẵn sàng (rõ bài toán, mục tiêu định lượng, phương án lựa chọn và phạm vi bản đầu tiên; điều gì còn phải chờ người khác trả lời thì được ghi thành câu hỏi mở kèm người trả lời và bổ sung sau), vibebiz sẽ gợi ý bạn đóng gói. Bạn cũng có thể chủ động yêu cầu bất cứ lúc nào:

```
/vibebiz:package
```

vibebiz sẽ:
1. Hỏi một **vòng chốt** ngắn trước khi xuất bất kỳ tài liệu nào, kể cả bản nháp: tối đa ba câu, chỉ hỏi điểm nào còn chưa rõ về cách đo kết quả, lý do dễ khiến ý tưởng thất bại nhất, và cách rẻ hơn (không làm gì, sửa quy trình, mua phần mềm có sẵn). Nếu bạn bỏ qua cả vòng, vibebiz tạm dừng và nói rõ còn thiếu gì, chứ không xuất tài liệu rỗng. Nếu chỉ còn thiếu một con số mà người ngoài mới trả lời được, vibebiz khuyên đóng gói bản nháp, ghi con số đó thành câu hỏi còn mở, thay vì chờ.
2. Rà soát lại toàn bộ thông tin để đảm bảo không mâu thuẫn hay hổng logic.
3. Hỏi bạn muốn nhận bản trình bày dưới dạng nào, và có cần thêm tài liệu yêu cầu chi tiết cho đội kỹ thuật không (bỏ qua thì chỉ có bản trình bày). **Trang web** đứng đầu: Artifact trên Claude (xem trực tiếp, riêng tư), hoặc trang web trong thư mục ý tưởng trên máy, mở bằng trình duyệt, ở ứng dụng không có Artifact. Ý tưởng chỉ nằm trong Google Drive mà ứng dụng không có Artifact thì Google Slides và Google Docs đứng đầu, khi đã nối. Bạn cũng có thể chọn **PDF**; **Google Slides / Google Docs** khi ứng dụng đã nối Google; **PowerPoint / Word** trong Claude Code của ứng dụng Claude trên máy tính (xem [câu hỏi 22](faq.md#22-tôi-muốn-nhận-pdf-powerpoint-hoặc-word-được-không)).
4. Tự vẽ biểu đồ, ma trận và lộ trình từ số liệu của bạn. Nếu đã cài plugin `diagram-design`, vibebiz dùng plugin này để vẽ sơ đồ.
5. Xuất tài liệu:
   - **Bản trình bày cho ban lãnh đạo**: Thiết kế riêng cho ý tưởng của bạn, mỗi trang một thông điệp rõ ràng kèm hình ảnh lớn, không rườm rà chữ, viết cho người duyệt. Với ý tưởng mới, bản trình bày mở đầu bằng quyết định cần duyệt rồi nêu bài toán, kết quả kỳ vọng, chi phí, rủi ro và lộ trình thử nghiệm. Với bản tổng kết, bản trình bày đi từ việc đã làm, kết quả, chi phí và khoản thu về tới đề xuất ở trang cuối. Tên các phương pháp đã dùng nằm ở phụ lục.
   - **Tài liệu cho đội kỹ thuật (PRD)**, nếu bạn chọn: Đầy đủ tình huống sử dụng, yêu cầu chức năng và tiêu chí nghiệm thu để kỹ sư phần mềm có thể lên kế hoạch làm ngay mà không phải phỏng vấn lại bạn từ đầu.
   - **Tệp đặc tả tương thích chuẩn Spec Kit**: luôn được giữ kèm, dù bạn có chọn tài liệu cho đội kỹ thuật hay không.

Nếu ý tưởng nằm trong Google Drive của bạn (khi dùng Cowork trên web hay điện thoại, hoặc khi ứng dụng đã nối Drive mà chưa mở thư mục nào), vibebiz lưu dữ liệu, bản sao yêu cầu và danh sách liên kết vào thư mục của ý tưởng trong Drive, còn bản trình bày (và tài liệu cho đội kỹ thuật, nếu bạn chọn) được đăng thành Artifact riêng tư (hoặc thành Google Slides và Docs nếu bạn chọn) chứ không lưu thành tệp trang web trong Drive. Ở ứng dụng không có Artifact, hãy chọn Google Slides và Docs để xem các bản này; nếu phiên đó cũng không in được PDF và chưa nối Google Slides, Docs, vibebiz đưa trang web để bạn tự in khi ứng dụng gửi được tệp. Nếu cả cách này cũng không có, vibebiz vẫn lưu đủ dữ liệu và chỉ bạn mở lại trong ứng dụng Claude để xem. vibebiz in được PDF thì lưu vào cùng thư mục ấy, hoặc đưa tệp ngay trong phiên nếu không lưu được vào Drive; không in được thì bạn tải bản Google Slides hoặc Docs xuống dạng PDF, khi có bản đó.

---

## 7. Báo cáo kết quả sau cuộc họp

vibebiz không dự họp cùng bạn, nên bạn sẽ là người báo lại kết quả:
- Nếu ban lãnh đạo duyệt: gõ `/vibebiz:continue` và nói *"Ban lãnh đạo đã duyệt ý tưởng"*.
- Nếu ban lãnh đạo yêu cầu sửa: nói *"Sếp bảo giảm chi phí thử nghiệm"*, vibebiz sẽ ghi nhận ý kiến và hướng dẫn bạn sửa đúng các điểm đó để đóng gói lại.
- Nếu muốn sửa bản trình bày (đổi thứ tự, sửa câu chữ, bỏ một trang): nói chỗ cần sửa, vibebiz ghi vào hồ sơ ý tưởng rồi đóng gói lại, không sửa tay trang đã làm xong.
- Nếu bạn đã chọn làm tài liệu cho đội kỹ thuật và đội kỹ thuật rà soát số liệu: nói *"Đội kỹ thuật đã thẩm định chi phí"*, vibebiz sẽ cập nhật số liệu chuẩn và gỡ nhãn *"chưa qua kỹ thuật thẩm định"* ở những lần xuất tài liệu sau.

---

## 8. Khi cần trợ giúp

Nếu chưa rõ nên gõ lệnh nào, muốn tìm hiểu một thuật ngữ hoặc xem ý tưởng mẫu hoàn chỉnh trông ra sao, bạn chỉ cần gõ:

```
/vibebiz:help
```

vibebiz sẽ giải thích ngắn gọn, dẫn nguồn từ tài liệu và chỉ đúng lệnh phù hợp với tình huống của bạn.

Trong Codex (kể cả ứng dụng ChatGPT trên máy tính), bạn gõ `$vibebiz:help`; nếu chỉ gõ `$help`, Codex có thể chọn trợ giúp của plugin khác, khi đó hãy chọn "Vibebiz: Help". Trong Antigravity, `/help` mở trợ giúp của chính Antigravity, nên bạn hãy hỏi bằng lời, ví dụ: *"vibebiz dùng thế nào?"*.
