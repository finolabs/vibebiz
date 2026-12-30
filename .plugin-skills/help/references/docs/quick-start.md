# Bắt đầu nhanh với vibebiz

Bạn có ý tưởng kinh doanh hay vận hành, nhưng chưa chắc mình viết được thành một tài liệu chuyên nghiệp? Vibebiz chính là dành cho bạn.

Hướng dẫn này giúp bạn làm quen với vibebiz trong vài phút: từ một câu ý tưởng ban đầu đến khi nhận bản trình bày hoàn chỉnh để trình ban lãnh đạo.

Quy trình tổng quan: từ ý tưởng ban đầu của giám đốc kinh doanh, hoặc một việc đang chạy cần tổng kết, vibebiz tìm đúng câu hỏi cần trả lời, nói mình nghĩ gì, chỉ hỏi những điều có thể làm thay đổi lời khuyên, rồi khuyên một hướng. Bạn quyết định, và vibebiz tạo bản trình bày cho ban lãnh đạo để xin duyệt. Nếu bạn cần, vibebiz làm thêm tài liệu yêu cầu chi tiết cho người sẽ làm.

---

## 1. Chuẩn bị

Bạn chỉ cần:
- **Một ứng dụng có cài vibebiz.** Ứng dụng chính là **Claude Cowork** (trên máy tính, trên web hoặc điện thoại). Vibebiz cũng chạy trong **Claude Code**, **Codex** và **Antigravity**. Cách cài cho từng ứng dụng nằm trong phần "Cài đặt" của tệp giới thiệu (README) trên trang GitHub của vibebiz:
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
- Vibebiz tạo sẵn cấu trúc thư mục làm việc gồm mục lục (`index.html` trên máy tính, `index.json` trên Google Drive) và tệp luật chung `constitution.md`.
- Ngay khi bạn mô tả ý tưởng, vibebiz lưu lời bạn nói vào một bản nháp riêng và đánh dấu những chỗ chưa rõ.
- Vibebiz mời bạn ghi vài luật chung (ngành hàng, mức chi bạn tự duyệt, việc luôn cần người duyệt). Bạn có thể chọn "Để sau" để đi thẳng vào ý tưởng; luật chung có thể bổ sung bất cứ lúc nào bằng lệnh `/vibebiz:constitution`.
- Vibebiz hỏi bạn một câu mở về tình huống thật gần nhất khiến bạn nảy ra ý tưởng. Nếu bạn đã kể sẵn một tình huống như vậy, vibebiz dùng ngay làm câu trả lời mở đầu.

Xin bộ slide ngay hay nói "làm luôn" không thay cho câu trả lời mở đầu. Vibebiz vẫn hỏi vòng đầu tiên trước khi làm tài liệu (xem [câu hỏi 18](faq.md#18-tôi-muốn-có-bộ-slide-ngay-sao-vibebiz-vẫn-hỏi-trước)).

Khi đã có câu trả lời mở đầu, vibebiz bổ sung bản nháp đã lưu, nói nhận định đầu tiên của mình và bắt đầu các vòng hỏi ngắn.

---

## 3. Cách trả lời các vòng phỏng vấn

Mỗi vòng mở đầu bằng điều vibebiz đang nghĩ, căn cứ và điều có thể làm nó đổi ý. Sau đó mới tới câu hỏi. Không có trình tự cố định: vibebiz hỏi trước điều có thể làm thay đổi lời khuyên nhiều nhất.

- **Tối đa 4 câu hỏi mỗi vòng**: Mỗi câu đọc riêng vẫn hiểu được. Câu nào trả lời thế nào cũng không đổi được gì thì vibebiz không hỏi.
- **Phương án đề xuất đứng đầu**: Mỗi câu trắc nghiệm có 2 đến 4 phương án, phương án vibebiz đề xuất luôn ở vị trí đầu tiên kèm lý do ngắn gọn.
- **Có thể bỏ qua**: Nếu chưa có số liệu hoặc chưa muốn quyết, bạn bấm "Bỏ qua" (Skip). Câu bỏ qua không tính là đã đồng ý và sẽ được hỏi lại khi phù hợp.
- **Ở ứng dụng khác Cowork**: câu hỏi hiện bằng nút chọn của chính ứng dụng đó. Nếu ứng dụng chỉ nhận ít câu hơn mỗi lần (Codex nhận tối đa ba câu), vibebiz chia vòng thành vài lượt mà không bỏ câu nào. Nếu ứng dụng không có nút chọn, vibebiz hỏi bằng tin nhắn thường, các phương án được đánh số; bạn trả lời bằng số hoặc bằng lời của mình.
- **Vòng đầu tiên hỏi đích đến**: Vòng đầu hỏi người duyệt đã đặt câu hỏi nào chưa, để bản trình bày trả lời đúng câu đó. Vòng đầu cũng luôn có một câu về kết quả bạn muốn và cách đo (với bản tổng kết là kỳ tổng kết và mốc so sánh), cùng một lý do cụ thể khiến mục tiêu hay giải pháp bạn đang nghĩ có thể không đạt. Từ đó trở đi, vòng nào cũng nêu ít nhất một điều có thể sai và không bao giờ khen.
- **Trang ý tưởng lớn dần**: Sau câu mở đầu, vibebiz gửi bạn một trang tóm tắt ý tưởng và cập nhật trang đó sau mỗi vòng, để bạn thấy nhận định hiện tại, điều gì đã chốt, con số nào đã có và chỗ nào còn thiếu. Đó là trang riêng tư trong Claude, hoặc một trang trong thư mục của ý tưởng; phiên nào không làm được cả hai thì vibebiz tóm tắt trong khung chat. Đây chưa phải bản để trình (xem [câu hỏi 21](faq.md#21-trang-ý-tưởng-vibebiz-gửi-trong-lúc-hỏi-là-gì)).
- **Lưu ngay lập tức**: Sau mỗi vòng, mọi câu trả lời được ghi thẳng vào tệp ý tưởng. Bạn có thể tắt máy bất cứ lúc nào mà không lo mất dữ liệu.
- **Lời khuyên**: Khi những điều còn chưa biết không làm thay đổi lời khuyên nữa, vibebiz ngừng hỏi và khuyên một hướng: vì sao chọn hướng đó, phải đánh đổi gì, rủi ro chính, chắc chắn tới đâu và điều gì sẽ làm nó đổi ý. Bạn làm theo, chọn hướng khác, hoặc nói còn thiếu điều gì (xem [câu hỏi 19](faq.md#19-nếu-tôi-không-đồng-ý-với-lời-khuyên-thì-sao)).
- **Thường là 3 vòng mỗi buổi**: Hết 3 vòng, vibebiz đưa lời khuyên dựa trên những gì đã biết. Nếu bạn chưa quyết được, vibebiz hỏi bạn muốn:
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
1. **Nhận định lúc này**: vibebiz đang nghĩ gì, và những quyết định quan trọng bạn đã đưa ra.
2. **Dừng ở**: ngày làm việc gần nhất và việc còn dang dở.
3. **Việc tiếp theo**: điều có thể làm thay đổi lời khuyên nhiều nhất, hoặc quyết định đang chờ bạn.

Sau đó, hai bên làm tiếp từ chỗ đã dừng.

---

## 5. Xem tổng quan các ý tưởng

Bất cứ lúc nào, bạn có thể gõ:

```
/vibebiz:status
```

Vibebiz hiển thị bảng danh sách mọi ý tưởng trong thư mục làm việc: nhận định hiện tại hoặc quyết định của bạn, việc cần làm tiếp theo, trạng thái, và số liệu ước tính đã qua kỹ thuật thẩm định hay chưa (với ý tưởng có tài liệu cho đội kỹ thuật).

Nếu lưu ý tưởng trên máy tính, bạn cũng có thể mở tệp `index.html` trong thư mục làm việc bằng trình duyệt web bất kỳ để xem mục lục: trạng thái, bước tiếp theo và nút chép lệnh cho từng ý tưởng.

---

## 6. Đóng gói tài liệu trình duyệt

Sau khi bạn quyết định, vibebiz tự soát lại hồ sơ để tìm chỗ thiếu. Điều gì chỉ bạn trả lời được và ảnh hưởng tới quyết định thì vibebiz hỏi một lần; điều gì phải chờ người khác thì được ghi thành câu hỏi mở kèm người trả lời và bổ sung sau. Rồi vibebiz mời bạn đóng gói. Bạn cũng có thể chủ động yêu cầu:

```
/vibebiz:package
```

Vibebiz sẽ:
1. Hỏi một **vòng chốt** ngắn trước khi xuất bất kỳ tài liệu nào, kể cả bản nháp: tối đa ba câu, chỉ hỏi điểm nào còn chưa rõ về cách đo kết quả, lý do dễ khiến ý tưởng thất bại nhất, và cách rẻ hơn (không làm gì, sửa quy trình, mua phần mềm có sẵn). Nếu bạn bỏ qua cả vòng, vibebiz tạm dừng và nói rõ còn thiếu gì, chứ không xuất tài liệu rỗng. Nếu chỉ còn thiếu một con số mà người khác mới trả lời được, vibebiz vẫn đóng gói và ghi con số đó thành câu hỏi còn mở, thay vì chờ.
2. Rà soát lại toàn bộ thông tin để đảm bảo không mâu thuẫn hay hổng logic.
3. Hỏi bạn muốn nhận bản trình bày dưới dạng nào, và có cần thêm tài liệu yêu cầu chi tiết cho đội kỹ thuật không (bỏ qua thì chỉ có bản trình bày). **Trang web** đứng đầu: Artifact trên Claude (xem trực tiếp, riêng tư), hoặc trang web trong thư mục ý tưởng trên máy, mở bằng trình duyệt, ở ứng dụng không có Artifact. Ý tưởng chỉ nằm trong Google Drive mà ứng dụng không có Artifact thì Google Slides và Google Docs đứng đầu, khi đã nối. Bạn cũng có thể chọn **PDF**; **Google Slides / Google Docs** khi ứng dụng đã nối Google; **PowerPoint / Word** trong Claude Code của ứng dụng Claude trên máy tính (xem [câu hỏi 22](faq.md#22-tôi-muốn-nhận-pdf-powerpoint-hoặc-word-được-không)).
4. Tự vẽ biểu đồ, ma trận và lộ trình từ số liệu của bạn. Nếu đã cài plugin `diagram-design`, vibebiz dùng plugin này để vẽ sơ đồ.
5. Xuất tài liệu:
   - **Bản trình bày cho ban lãnh đạo**: Thiết kế riêng cho ý tưởng của bạn, mỗi trang một thông điệp rõ ràng kèm hình ảnh lớn, không rườm rà chữ, viết cho người duyệt. Với ý tưởng mới, bản trình bày mở đầu bằng quyết định cần duyệt; các trang sau xếp theo lý lẽ của chính ý tưởng, và luôn có phần các phương án và phần rủi ro. Với bản tổng kết, bản trình bày đi từ việc đã làm, kết quả, chi phí và khoản thu về tới đề xuất ở trang cuối. Tên các phương pháp đã dùng nằm ở phụ lục.
   - **Tài liệu cho đội kỹ thuật (PRD)**, nếu bạn chọn: Đầy đủ tình huống sử dụng, yêu cầu chức năng và tiêu chí nghiệm thu để kỹ sư phần mềm có thể lên kế hoạch làm ngay mà không phải phỏng vấn lại bạn từ đầu.
   - **Tệp đặc tả tương thích chuẩn Spec Kit**: luôn được giữ kèm, dù bạn có chọn tài liệu cho đội kỹ thuật hay không.

Nếu ý tưởng nằm trong Google Drive của bạn (khi dùng Cowork trên web hay điện thoại, hoặc khi ứng dụng đã nối Drive mà chưa mở thư mục nào), vibebiz lưu dữ liệu, bản sao yêu cầu và danh sách liên kết vào thư mục của ý tưởng trong Drive, còn bản trình bày (và tài liệu cho đội kỹ thuật, nếu bạn chọn) được đăng thành Artifact riêng tư (hoặc thành Google Slides và Docs nếu bạn chọn) chứ không lưu thành tệp trang web trong Drive. Ở ứng dụng không có Artifact, hãy chọn Google Slides và Docs để xem các bản này; nếu phiên đó cũng không in được PDF và chưa nối Google Slides, Docs, vibebiz đưa trang web để bạn tự in khi ứng dụng gửi được tệp. Nếu cả cách này cũng không có, vibebiz vẫn lưu đủ dữ liệu và chỉ bạn mở lại trong ứng dụng Claude để xem. Vibebiz in được PDF thì lưu vào cùng thư mục ấy, hoặc đưa tệp ngay trong phiên nếu không lưu được vào Drive; không in được thì bạn tải bản Google Slides hoặc Docs xuống dạng PDF, khi có bản đó.

---

## 7. Báo cáo kết quả sau cuộc họp

Vibebiz không dự họp cùng bạn, nên bạn sẽ là người báo lại kết quả:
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

Vibebiz sẽ giải thích ngắn gọn, dẫn nguồn từ tài liệu và chỉ đúng lệnh phù hợp với tình huống của bạn.

Trong Codex (kể cả ứng dụng ChatGPT trên máy tính), bạn gõ `$vibebiz:help`; nếu chỉ gõ `$help`, Codex có thể chọn trợ giúp của plugin khác, khi đó hãy chọn "Vibebiz: Help". Trong Antigravity, `/help` mở trợ giúp của chính Antigravity, nên bạn hãy hỏi bằng lời, ví dụ: *"Vibebiz dùng thế nào?"*.
