# Câu hỏi thường gặp (FAQ)

Trang này giải đáp các thắc mắc phổ biến nhất khi sử dụng vibebiz, giúp bạn tận dụng tối đa công cụ để biến các ý tưởng kinh doanh thành tài liệu chuẩn chỉnh.

---

### 1. Vibebiz là gì và khác gì so với việc trò chuyện thông thường với Claude?

Khi bạn trò chuyện thông thường với Claude, Claude thường có xu hướng đồng thuận và trả lời chung chung theo những gì bạn gợi ý. Ngược lại, **vibebiz đóng vai trò như một nhà chiến lược nội bộ**:
- Tìm xem câu hỏi bạn thật sự cần trả lời là gì, trước khi bàn giải pháp.
- Nói mình đang nghĩ gì và vì sao, rồi chỉ hỏi những điều có thể làm thay đổi lời khuyên.
- Khuyên một hướng, nêu rõ phải đánh đổi gì và rủi ro chính. Bạn là người quyết định.
- Tự soát lại trước khi đóng gói, để tìm những chỗ còn thiếu mà ban lãnh đạo có thể hỏi.
- Tự động lưu trữ câu trả lời vào các tệp có cấu trúc trên máy bạn sau mỗi vòng hỏi.
- Tự động xuất ra bản trình bày hoàn chỉnh cho ban lãnh đạo, viết cho người duyệt; nếu bạn chọn, làm thêm tài liệu yêu cầu chi tiết cho đội kỹ thuật. Lần nào cũng giữ kèm một tệp yêu cầu tương thích với chuẩn Spec Kit.
- Làm được cả ý tưởng mới lẫn bản tổng kết một việc đang chạy: đã làm được gì, tốn bao nhiêu, thu về bao nhiêu và đề xuất gì cho kỳ tới.

---

### 2. Tôi không có kiến thức kỹ thuật thì có dùng được vibebiz không?

**Hoàn toàn được**. Vibebiz được thiết kế dành riêng cho các giám đốc kinh doanh, bán hàng và vận hành:
- Bạn không cần biết lập trình, không bao giờ phải mở cửa sổ dòng lệnh (terminal).
- Phần lớn câu hỏi là trắc nghiệm bằng tiếng Việt thông thường, phương án gợi ý đứng đầu; thỉnh thoảng có một câu để bạn kể bằng lời của mình.
- Khi bạn cần, vibebiz chuyển các mong muốn kinh doanh của bạn thành tài liệu yêu cầu chi tiết mà người làm có thể hiểu ngay.

---

### 3. Dữ liệu kinh doanh của tôi có được bảo mật không?

**Rất an toàn**:
- Các tệp thông tin ý tưởng và mục lục nằm trong thư mục làm việc trên máy tính của bạn, hoặc trong Google Drive của bạn nếu bạn chọn lưu ở đó. Ở ứng dụng có Artifact, trang ý tưởng (từ sau những câu trả lời đầu tiên) và hai bản hoàn chỉnh còn là trang riêng tư trong tài khoản Claude của bạn.
- Vibebiz không gửi dữ liệu của bạn sang bất kỳ hệ thống phân tích bên thứ ba nào.
- Vibebiz không bao giờ tự ý gửi email, chia sẻ liên kết hay công khai tài liệu cho bất kỳ ai. Artifact chỉ mình bạn mở được cho tới khi bạn chủ động chia sẻ; tệp trong thư mục hay trong Google Drive thì ai mở được thư mục đó sẽ mở được.
- Điều này đúng ở mọi ứng dụng: Cowork, Claude Code, Codex và Antigravity. Cách vibebiz dùng Google trong Codex và Antigravity: xem [câu hỏi 15](#15-nối-google-trong-codex-hoặc-antigravity-dữ-liệu-của-tôi-đi-đâu).

---

### 4. Tôi có thể dùng vibebiz cho các ngành bán lẻ khác ngoài thời trang không?

**Có**. Cách làm việc của vibebiz không gắn với ngành nào: tìm đúng câu hỏi, dựa vào dữ kiện của bạn rồi khuyên một hướng. Riêng thời trang có thêm gói kiến thức với các chỉ số và tình huống đặc thù. Với các ngành bán lẻ khác (như điện máy, điện tử, đồ gia dụng, mỹ phẩm, mẹ và bé), vibebiz dựa nhiều hơn vào điều bạn kể và tài liệu bạn đưa.

---

### 5. Nếu tôi bận và phải dừng giữa chừng thì sao?

Dữ liệu của bạn **không bao giờ bị mất**. Sau mỗi vòng câu hỏi, vibebiz ghi nhận ngay các câu trả lời vào tệp của ý tưởng. Khi muốn quay lại, dù là sau vài tiếng hay vài tuần, bạn chỉ cần gõ:

```
/vibebiz:continue
```

Nếu phần mở đầu còn dang dở, vibebiz làm tiếp từ chỗ đã lưu. Sau phần này, bạn nhận ba dòng về nhận định hiện tại, chỗ dừng và việc tiếp theo.

---

### 6. Tại sao vibebiz không bao giờ khen ngợi ý tưởng của tôi?

Vibebiz tuân thủ nguyên tắc **Phản biện trung thực (Anti-sycophancy)**:
- Vibebiz ở đây để giúp bạn bảo vệ ý tưởng trước ban lãnh đạo, chứ không phải để làm vui lòng bạn bằng những lời khen sáo rỗng.
- Trong kinh doanh bán lẻ, một dự án triển khai vội vã có thể gây lãng phí hàng trăm triệu đồng ngân sách và làm rối loạn vận hành tại cửa hàng.
- Vì vậy, ngay từ vòng đầu tiên, vòng hỏi nào cũng chỉ ra ít nhất một lý do cụ thể vì sao ý tưởng có thể thất bại, buộc bạn phải suy nghĩ thấu đáo về rủi ro và các giải pháp thay thế.

---

### 7. Khi nào tôi nên chọn "không làm gì" hoặc "sửa quy trình" thay vì tự xây phần mềm?

Bốn phương án cân nhắc trước khi quyết định tự làm: không làm gì, sửa quy trình thủ công, mua phần mềm có sẵn, hoặc tự xây dựng hệ thống mới.

Vibebiz luôn đặt hai phương án "không làm gì" và "sửa quy trình" bên cạnh các phương án khác, và sẵn sàng khuyên chọn một trong hai nếu đó là cách tốt nhất:
- **Không làm gì (Do nothing)**: Phù hợp khi chi phí giải quyết vấn đề lớn hơn thiệt hại mà vấn đề gây ra, hoặc khi vấn đề chỉ mang tính mùa vụ nhất thời.
- **Sửa quy trình thủ công (Fix the process)**: Phù hợp khi nguyên nhân gốc là do thiếu quy định, phân công ca kíp chưa hợp lý hoặc nhân viên chưa được hướng dẫn rõ ràng. Sửa quy trình thường không tốn chi phí và thấy kết quả ngay.
- **Mua phần mềm có sẵn (Buy)**: Phù hợp khi trên thị trường đã có các giải pháp phần mềm chuyên dụng giải quyết tốt bài toán đó, giúp tiết kiệm thời gian và chi phí bảo trì.
- **Tự làm (Build)**: Chỉ nên chọn khi đây là năng lực cạnh tranh cốt lõi đặc thù của doanh nghiệp mà không có phần mềm thương mại nào đáp ứng được.

---

### 8. Nhãn "chưa qua kỹ thuật thẩm định" là gì và làm sao để gỡ bỏ?

Nhãn này chỉ có khi bạn chọn làm thêm tài liệu yêu cầu chi tiết cho đội kỹ thuật. Khi bạn đóng gói ý tưởng lần đầu, các con số về chi phí, nguồn lực và thời gian mới chỉ là con số ước tính từ góc nhìn kinh doanh. Vibebiz gắn nhãn **"chưa qua kỹ thuật thẩm định"** để ban lãnh đạo hiểu rõ đây là số liệu sơ bộ. Nếu bạn chỉ lấy bản trình bày, không có nhãn này: chân trang hoặc trang nguồn của bản trình bày nêu rõ các con số giả định và dự phóng.

Để gỡ bỏ nhãn này:
1. Bạn gửi tài liệu yêu cầu chi tiết cho đội ngũ kỹ sư hoặc trưởng nhóm IT để họ rà soát.
2. Khi họ xác nhận hoặc sửa lại các con số, bạn mở Claude Cowork (hoặc ứng dụng bạn đang dùng vibebiz), gõ `/vibebiz:continue` và nói: *"Đội kỹ thuật đã thẩm định xong chi phí"*.
3. Vibebiz ghi nhận các con số chính thức và sẽ tự động bỏ nhãn này trong lần đóng gói tiếp theo (`/vibebiz:package`).

---

### 9. Ban lãnh đạo yêu cầu sửa hoặc không phê duyệt thì tôi phải làm gì?

Bạn mở Claude Cowork (hoặc ứng dụng bạn đang dùng vibebiz), gõ `/vibebiz:continue` và báo lại bằng lời thường:
- *"Ban lãnh đạo yêu cầu sửa lại phần chi phí thử nghiệm"* hoặc
- *"Sếp chưa duyệt ý tưởng này vì lý do ngân sách"*.

Vibebiz sẽ:
- Lưu lại quyết định và ý kiến chỉ đạo của ban lãnh đạo vào hồ sơ lịch sử của phiên bản đó.
- Cập nhật trạng thái ý tưởng thành "Cần chỉnh sửa" hoặc "Không được duyệt".
- Nếu cần sửa, vibebiz sẽ đồng hành cùng bạn để giải quyết đúng những điểm ban lãnh đạo băn khoăn trước khi mời bạn đóng gói lại.

Nếu chỉ cần sửa bản trình bày (đổi thứ tự trang, sửa câu chữ, bỏ một trang), bạn cũng nói bằng lời thường. Vibebiz ghi chỗ sửa vào hồ sơ ý tưởng rồi đóng gói lại, không sửa tay trang đã làm xong, nên lần đóng gói sau không mất chỗ bạn đã sửa.

---

### 10. Làm sao để có các sơ đồ trực quan trong bản trình bày?

Hình trong bản trình bày và trong tài liệu yêu cầu chi tiết do chính vibebiz vẽ từ số liệu của bạn, như ma trận 2×2, bảng phân công, biểu đồ cầu chi phí, dải kịch bản, biểu đồ radar, lộ trình cần duyệt sau từng đợt, sơ đồ xương cá và cây chỉ số nhiều tầng. Vibebiz chọn hình theo điều mỗi trang cần chứng minh. Bạn không cần chọn hình hay cài thêm gì.

Nếu bạn cài plugin đi kèm miễn phí **`diagram-design`**, vibebiz giao các sơ đồ cho plugin này vẽ theo màu trong hồ sơ thương hiệu của nó (không kèm logo). Chưa cài thì vibebiz tự vẽ. Riêng bản Google Slides và Google Docs hiện bảng thay cho sơ đồ. Lần đầu đóng gói, vibebiz hỏi bạn có muốn cài không. Cách cài ở từng ứng dụng nằm ở câu hỏi 17.

---

### 11. Tôi có thể xem một ý tưởng mẫu hoàn chỉnh trông ra sao không?

**Có**. Trong thư mục `examples/` của plugin có sẵn hai ý tưởng mẫu hoàn chỉnh, đều là hư cấu:
- Một ý tưởng mới: chuỗi thời trang gửi tin nhắn kéo khách cũ quay lại, có cả bản trình bày và tài liệu yêu cầu chi tiết.
- Một bản tổng kết: một năm trình diễn sản phẩm cuối tuần ở một chuỗi điện máy, chỉ có bản trình bày, kết thúc bằng đề xuất cho năm sau.

Bạn có thể gõ `/vibebiz:help` và hỏi: *"Cho tôi xem ý tưởng mẫu"*, vibebiz sẽ giới thiệu ý tưởng mẫu để bạn hình dung kết quả đầu ra thực tế.

### 12. Tôi dùng được vibebiz trên Cowork bản web hoặc điện thoại không?

Được, từ bản 0.1.2, nếu bạn nối Google Drive. Các bản trước chỉ chạy trong ứng dụng Claude trên máy tính, với một thư mục đang mở. Phiên Cowork mở từ web hay điện thoại chạy trên máy chủ, nên không mở được thư mục trên máy tính của bạn. Khi đó vibebiz lưu ý tưởng vào một thư mục trong Google Drive của chính bạn, với cùng cấu trúc tệp như trên máy.

Cách nối: trong Cowork, mở phần kết nối (Connectors), chọn Google Drive và đăng nhập tài khoản Google của bạn. Lần đầu, vibebiz hỏi bạn muốn dùng thư mục Drive nào. Từ đó, trên web và điện thoại bạn đều làm việc với cùng thư mục ấy; trên máy tính cũng vậy, nếu bạn không mở thư mục nào trên máy.

Một vài điều cần biết:
- Bạn có thể bắt đầu một ý tưởng trên điện thoại rồi làm tiếp trên web, hoặc ngược lại: vibebiz tự tìm lại thư mục Drive của bạn, kể cả khi bạn đã đổi tên thư mục, và không hỏi lại. Chỉ khi Drive có từ hai thư mục ý tưởng trở lên, vibebiz mới hỏi bạn dùng thư mục nào.
- Trên máy tính, nếu bạn đã mở một thư mục thì vibebiz luôn lưu vào thư mục đó và không lưu gì vào Drive. Hai nơi không tự đồng bộ với nhau.
- Thư mục Drive chỉ mình bạn xem được, trừ khi chính bạn chia sẻ. Vibebiz không bao giờ chia sẻ hay đổi quyền xem của tệp nào; nếu thấy thư mục đang được chia sẻ, vibebiz báo cho bạn biết trước khi ghi.
- Bản trình bày cho ban lãnh đạo (và bản PRD, nếu bạn chọn làm) được đăng thành Artifact riêng tư, hoặc nếu bạn chọn, thành Google Slides và Docs riêng tư; hai bản xem dạng trang web (`board-deck.html`, `tech-prd.html`) không được lưu vào Drive.

Khi lưu trên Drive, mỗi lần vibebiz cập nhật một tệp, Cowork có thể hỏi bạn có cho phép "Trash file" (bỏ bản cũ vào thùng rác) không. Đây là cách vibebiz thay bản cũ bằng bản mới: bản mới được lưu trước, sau đó bản cũ mới bị bỏ vào thùng rác của Drive, và bạn vẫn lấy lại được bản cũ từ thùng rác. Mỗi vòng câu hỏi có thể kéo theo năm, sáu lần xin phép như vậy. Nên cho phép từng lần. Nếu bấm "Always allow", từ đó Cowork sẽ bỏ tệp vào thùng rác qua kết nối Google Drive mà không hỏi lại, kể cả tệp nằm ngoài thư mục ý tưởng. Vibebiz chỉ bỏ vào thùng rác những tệp nó vừa thay trong thư mục ý tưởng, nên nếu Cowork xin bỏ một tệp khác, bạn hãy từ chối.

Nếu chưa nối Drive và cũng chưa mở thư mục nào, vibebiz không ghi gì và chỉ cho bạn hai cách: nối Google Drive, hoặc mở ứng dụng Claude trên máy tính, vào Cowork và chọn một thư mục.

### 13. Tôi thấy mỗi lệnh vibebiz hiện hai lần trong Claude Code. Phải làm sao?

Đó là vì máy bạn đang có hai bản vibebiz. Bản thứ nhất là bản bạn (hoặc tổ chức của bạn) đã tải lên Claude: Claude Code tự đồng bộ bản này về và hiện với tên `vibebiz@synced`. Bản thứ hai là bản bạn cài từ danh mục plugin của FINOLABS, tên `vibebiz@finolabs`. Hai bản cùng trả lời một lệnh nên dễ lẫn, nhất là khi chúng khác phiên bản.

Hãy giữ bản `vibebiz@finolabs`, vì bản này được cập nhật theo từng phiên bản phát hành. Trong Claude Code, tắt bản đồng bộ bằng lệnh:

```bash
claude plugin disable vibebiz@synced
```

Lệnh này chỉ tắt bản đồng bộ trong Claude Code; Cowork vẫn dùng bản bạn đã tải lên. Kiểm tra lại bằng `claude plugin list`: chỉ còn `vibebiz@finolabs` được bật.

### 14. Tôi dùng vibebiz trong Claude Code, Codex hoặc Antigravity được không?

Được. Cowork là ứng dụng chính, nhưng vibebiz cũng chạy trong Claude Code, Codex và Antigravity với đủ sáu lệnh, cùng cách hỏi và cùng bộ tệp. Ý tưởng làm ở ứng dụng này có thể làm tiếp ở ứng dụng khác, miễn là cả hai cùng mở một thư mục hoặc cùng nối một thư mục Google Drive.

**Cách cài**

| Ứng dụng | Cách cài |
|---|---|
| Cowork | Tải tệp `vibebiz.plugin` ở bản phát hành mới nhất, rồi vào Cài đặt › Plugin, chọn "Tải plugin lên" |
| Claude Code | `claude plugin marketplace add finolabs/plugins` rồi `claude plugin install vibebiz@finolabs`; nếu đang ở trong Claude Code và đã thêm danh mục plugin của FINOLABS, gõ `/plugin install vibebiz@finolabs` |
| Codex | `codex plugin marketplace add finolabs/plugins` rồi `codex plugin add vibebiz@finolabs` |
| Antigravity | `agy plugin install https://github.com/finolabs/vibebiz` |

Nếu danh mục chưa có vibebiz, lệnh cài sẽ báo không tìm thấy. Khi đó, hãy tải tệp `vibebiz.plugin` lên Claude như với Cowork; Claude Code sẽ tự nhận bản này với tên `vibebiz@synced`. Ở Codex, hãy chờ đến khi vibebiz có trong danh mục. Ở Antigravity, nếu cài từ địa chỉ web không được, hãy tải mã nguồn của bản phát hành mới nhất, giải nén, rồi cài thư mục vừa giải nén bằng lệnh `agy plugin install`, kèm đường dẫn tới thư mục đó.

**ChatGPT**: ứng dụng ChatGPT trên máy tính chạy được plugin chính là ứng dụng Codex, nên mọi điều về Codex dưới đây cũng áp dụng; muốn hỏi trợ giúp của vibebiz thì gõ `$vibebiz:help`. ChatGPT dạng trò chuyện trên web hoặc điện thoại không tải được plugin nên không chạy được vibebiz; hãy dùng ứng dụng ChatGPT/Codex trên máy tính, Cowork, Claude Code hoặc Antigravity.

**Tệp đính kèm không mở được**: nếu vibebiz báo không đọc được một tệp bạn gửi (ví dụ bảng Excel tải lên ChatGPT nằm ngoài thư mục làm việc), hãy lưu tệp đó vào thư mục ý tưởng đang mở, hoặc dán bảng hay xuất ra CSV rồi gửi lại. Trong lúc chờ, các con số từ tệp đó được ghi là "chưa làm rõ"; vibebiz không phân tích như thể đã có số. Vibebiz cũng không tự mở ứng dụng, trang web hay tài khoản khác để lấy tài liệu: tài liệu nằm ở đâu khác thì bạn gửi hoặc lưu vào thư mục.

**Cách gõ lệnh**: Cowork và Claude Code dùng `/vibebiz:idea`; Codex dùng `$idea`; Antigravity dùng `/idea`. Các lệnh khác cũng đổi theo cách đó. Trong Antigravity, `/help` mở trợ giúp của chính Antigravity, nên muốn hỏi vibebiz thì bạn hỏi bằng lời, ví dụ *"Vibebiz dùng thế nào?"*. Ở ứng dụng nào bạn cũng có thể kể ý tưởng bằng lời thường thay cho gõ lệnh.

**Nơi lưu ý tưởng**: thư mục đang mở trong ứng dụng (thư mục làm việc của Cowork, thư mục dự án của Claude Code, Codex hay Antigravity). Nếu chưa mở thư mục nào, vibebiz lưu vào Google Drive khi ứng dụng đã nối Drive. Nối Google như sau:

| Ứng dụng | Cách nối Google |
|---|---|
| Cowork | Mở phần kết nối (Connectors) của Cowork, nối Google Drive, Google Slides và Google Docs |
| Claude Code | Nối Google Drive trong phần kết nối (Connectors) của ứng dụng Claude |
| Codex | Cài plugin Google Drive trong Codex rồi đăng nhập tài khoản Google; plugin này dùng được cho cả Docs và Slides |
| Antigravity | Cài plugin Google Drive chính thức của Antigravity rồi đăng nhập tài khoản Google; muốn đóng gói ra Slides và Docs thì cài thêm plugin Google Slides và Google Docs chính thức |

Nếu chưa mở thư mục nào và cũng chưa nối Drive, vibebiz không ghi gì và chỉ bạn hai cách: mở một thư mục làm việc trong ứng dụng, hoặc nối Google Drive theo bảng trên.

**Xem bản trình bày và PRD ở đâu**: trong Cowork, chúng là Artifact riêng tư (trang chỉ bạn mở được trong Claude). Claude Code cũng vậy nếu ứng dụng Claude có Artifact. Ở Codex, Antigravity, hoặc khi không có Artifact, hai bản này là trang web trong thư mục của ý tưởng trên máy, mở bằng trình duyệt. Nếu ứng dụng đã nối Google Slides và Google Docs, bạn còn có thể chọn nhận hai bản này trong Drive của mình. Khi ý tưởng chỉ nằm trong Google Drive mà ứng dụng không có Artifact, Google Slides và Google Docs đứng đầu; nếu cả hai cũng chưa nối và ứng dụng không in được PDF, vibebiz đưa trang web để bạn tự in khi ứng dụng gửi được tệp. Nếu cả cách này cũng không có, vibebiz chỉ lưu dữ liệu và tệp yêu cầu, chưa có bản nào để xem, rồi chỉ bạn mở ý tưởng trong ứng dụng Claude để lấy. PDF, PowerPoint và Word: xem câu hỏi 22.

**Câu hỏi hiện ra thế nào**: mỗi vòng vẫn tối đa bốn câu, mỗi câu trắc nghiệm có hai đến bốn phương án. Ứng dụng có nút chọn thì câu hỏi hiện bằng nút chọn; nếu nút chọn của ứng dụng nhận ít câu hơn (Codex nhận tối đa ba câu, mỗi câu ba phương án), vibebiz chia vòng thành vài lượt và không bỏ câu nào. Câu nào nút chọn không hiển thị được, chẳng hạn vì có nhiều phương án hơn mức ứng dụng nhận, thì vibebiz hỏi bằng tin nhắn và chờ bạn trả lời. Cách vibebiz dùng plugin Google Drive và nút chọn câu hỏi trên Codex dựa theo mô tả của OpenAI; vibebiz chưa được chạy thử ở đó với tài khoản Google thật. Không có nút chọn thì vibebiz hỏi bằng tin nhắn thường, các phương án được đánh số; bạn trả lời bằng số hoặc bằng lời của mình.

### 15. Nối Google trong Codex hoặc Antigravity, dữ liệu của tôi đi đâu?

Dữ liệu vẫn chỉ nằm trong thư mục làm việc của bạn hoặc trong Google Drive của chính bạn, như khi dùng Cowork.

- **Codex** vào Google qua plugin Google Drive của OpenAI; **Antigravity** vào Google qua các plugin Google Drive, Google Slides và Google Docs chính thức của Antigravity. Vibebiz không có kết nối riêng nào tới Google: nó chỉ dùng tích hợp mà bạn đã cài và đăng nhập trong ứng dụng.
- Vibebiz không bao giờ chia sẻ tệp, không đổi quyền xem của tệp và không để công khai tệp nào, kể cả hình ảnh cần chèn vào Slides hay Docs. Khi một hình không chèn được ở chế độ riêng tư, vibebiz đặt một bảng thay cho hình.
- Các plugin Google của Antigravity cần kết nối mạng và lần đầu sẽ tự tải một chương trình nhỏ đi kèm. Chương trình này thuộc về plugin Google; bản thân vibebiz không tải chương trình nào.
- Khi bạn dùng Codex hay Antigravity, nội dung trò chuyện và tệp được OpenAI hoặc Google xử lý theo điều khoản và chính sách riêng tư của họ; vibebiz không thay đổi điều đó. Hãy kiểm tra quy định của công ty bạn về loại thông tin được đưa vào các dịch vụ này.

### 16. Antigravity đã có sẵn một bản vibebiz cũ dù tôi chưa cài. Phải làm sao?

Nếu máy bạn có Claude Code, Antigravity có thể tự chép bản vibebiz của Claude Code sang. Vì vậy, Antigravity có thể đã có một bản vibebiz cũ dù bạn chưa từng cài, và bản cũ này dễ lẫn với bản mới.

Trước khi cài, hãy kiểm tra bằng lệnh:

```bash
agy plugin list
```

Nếu danh sách đã có vibebiz, gỡ bản đó rồi cài bản mới:

```bash
agy plugin uninstall vibebiz
agy plugin install https://github.com/finolabs/vibebiz
```

Nếu sau này bản cũ quay lại, bạn gỡ và cài lại theo đúng cách trên.

---

### 17. Vibebiz hỏi tôi có muốn cài thêm phần đi kèm. Đó là gì, và cài thế nào?

Vibebiz dùng được ngay, nhưng có bốn phần đi kèm giúp tài liệu tốt hơn:

- **Phần vẽ sơ đồ** (plugin `diagram-design`): một công cụ chuyên vẽ sơ đồ, theo màu trong hồ sơ thương hiệu của bạn. Không cài thì vibebiz vẫn tự vẽ.
- **Hướng dẫn thiết kế của Anthropic** (plugin `frontend-design`): vibebiz dùng thêm hướng dẫn này khi thiết kế bản trình bày và tài liệu yêu cầu chi tiết, để chúng có nét riêng hơn. Không cài thì vibebiz vẫn thiết kế theo hướng dẫn có sẵn. Hiện vibebiz đề xuất phần này ở Cowork, Claude Code và Codex.
- **Kết nối Google Slides và Google Docs**: bản trình bày (và tài liệu yêu cầu chi tiết, nếu bạn chọn) được tạo thành tệp Google trong Drive của bạn.
- **Công cụ PowerPoint và Word của Claude**: có sẵn trong ứng dụng Claude trên máy tính, bạn chỉ cần bật; vibebiz dùng được khi bạn mở Claude Code trong ứng dụng đó (câu hỏi 22).

**Có an toàn để cài không?** Có, khi cài từ nguồn chính thức. `frontend-design` do Anthropic, hãng làm ra Claude, phát hành và chỉ gồm hướng dẫn bằng chữ, không có chương trình nào. `diagram-design` là mã nguồn mở (giấy phép MIT), ai cũng xem được toàn bộ mã. Cả hai miễn phí và bạn gỡ được bất cứ lúc nào.

Khi đóng gói mà thiếu hướng dẫn thiết kế, thiếu phần vẽ cho một sơ đồ cần vẽ, hoặc thiếu công cụ cho định dạng bạn vừa xin (Google; PowerPoint và Word chỉ trong Claude Code của ứng dụng Claude trên máy tính), vibebiz hỏi bạn một lần, với ba lựa chọn:

- **Cài giúp tôi**: ở Claude Code, Codex và Antigravity, vibebiz tự chạy lệnh cài; ứng dụng có thể hỏi bạn cho phép. Ở Cowork, vibebiz chỉ bạn từng bước ngắn để tự bấm (lựa chọn khi đó tên là "Hướng dẫn tôi cài").
- **Để sau**: lần đóng gói sau vibebiz nhắc một dòng, không hỏi lại.
- **Không cần**: vibebiz không hỏi lại nữa, và vẫn tự thiết kế, tự vẽ sơ đồ.

Lựa chọn của bạn được ghi trong thư mục làm việc, nên các lần sau vibebiz không hỏi lại. Nếu lần cài trước chưa xong, lần đóng gói sau vibebiz nói rõ một lần là chưa xong và vì sao; vibebiz chỉ báo đã cài khi thật sự thấy phần đó. Dù chọn gì, lần đóng gói đó vẫn chạy xong, hoặc dùng cách xem còn lại. Phần vừa cài chỉ có tác dụng ở phiên mới (ở Cowork là một tác vụ mới): bạn mở phiên mới rồi đóng gói lại. Đổi ý lúc nào cũng được: khi đóng gói, bạn chỉ cần nói "cài phần vẽ sơ đồ giúp tôi".

Vibebiz chỉ cài đúng phần bạn đồng ý, chỉ từ nguồn chính thức (kho `cathrynlavery/diagram-design` và `anthropics/claude-plugins-official` trên GitHub, danh mục Google chính thức của từng ứng dụng), không cài thêm gì khác và không đổi cài đặt nào của ứng dụng. Nếu ứng dụng đã đăng ký một nguồn khác cùng tên, vibebiz không cài và cho bạn biết nguồn đó. Với Google, bạn luôn tự đăng nhập tài khoản của mình; vibebiz không bao giờ nhập mật khẩu hay mã xác minh.

**Cài phần vẽ sơ đồ theo từng ứng dụng**

| Ứng dụng | Cách cài |
|---|---|
| Cowork | Mở Customize ở thanh bên, chọn Plugins, chọn Add marketplace và nhập `cathrynlavery/diagram-design`, rồi tìm Diagram Design và bấm Install. Nếu tổ chức không cho thêm danh mục, hãy nhờ quản trị viên |
| Claude Code | `claude plugin marketplace add cathrynlavery/diagram-design` rồi `claude plugin install diagram-design@diagram-design` |
| Codex | `codex plugin marketplace add cathrynlavery/diagram-design` rồi `codex plugin add diagram-design@diagram-design` |
| Antigravity | `agy plugin install https://github.com/cathrynlavery/diagram-design` |

**Cài hướng dẫn thiết kế theo từng ứng dụng**

| Ứng dụng | Cách cài |
|---|---|
| Cowork | Mở Customize ở thanh bên, chọn Plugins, tìm Frontend Design của Anthropic rồi bấm Install. Nếu không thấy, chọn Add marketplace và nhập `anthropics/claude-plugins-official`. Nếu tổ chức không cho thêm danh mục, hãy nhờ quản trị viên |
| Claude Code | `claude plugin marketplace add anthropics/claude-plugins-official` rồi `claude plugin install frontend-design@claude-plugins-official` |
| Codex | `codex plugin marketplace add anthropics/claude-plugins-official` rồi `codex plugin add frontend-design@claude-plugins-official` |

Để bật PowerPoint và Word, bạn mở cài đặt của ứng dụng Claude, tìm phần kỹ năng (Skills) rồi bật PowerPoint (pptx) hoặc Word (docx). Nếu tổ chức tắt phần này, hãy nhờ quản trị viên.

Cách nối Google ở từng ứng dụng nằm ở câu hỏi 14. Ở Codex và Antigravity, vibebiz có thể cài giúp plugin Google, còn bước đăng nhập là của bạn.

Muốn biết phiên này đã có những phần nào, bạn hỏi vibebiz *"đã cài đủ chưa?"*.

---

### 18. Tôi muốn có bộ slide ngay, sao vibebiz vẫn hỏi trước?

Vibebiz chỉ làm tài liệu từ câu trả lời của chính bạn. Nếu dựng slide ngay từ một câu mô tả, slide sẽ toàn những điều vibebiz tự đoán, và ban lãnh đạo sẽ hỏi đúng những điều chưa ai trả lời. Vì vậy, dù bạn nói "làm luôn", xin slide ngay trong tin nhắn đầu tiên hay gõ `/vibebiz:package` khi chưa qua vòng hỏi đầu tiên, vibebiz vẫn giữ yêu cầu đó lại và:

- hỏi một câu về tình huống thật gần nhất khiến bạn nghĩ tới ý tưởng, hoặc dùng ngay tình huống thật gần đây bạn đã kể làm câu trả lời mở đầu;
- hỏi vòng đầu tiên, trong đó luôn có một câu về kết quả bạn muốn và cách đo kết quả đó, cùng một lý do cụ thể khiến mục tiêu hay giải pháp bạn chọn có thể không đạt;
- trước khi xuất bất kỳ tài liệu nào, kể cả bản nháp, hỏi một **vòng chốt** ngắn, tối đa ba câu: đo kết quả thế nào, lý do dễ khiến ý tưởng thất bại nhất, và có cách nào rẻ hơn không (không làm gì, sửa quy trình, mua phần mềm có sẵn). Điều nào đã rõ từ trước thì vibebiz không hỏi lại. Vòng chốt không tính vào giới hạn ba vòng mỗi buổi.

Câu nào cũng có phương án đề xuất đứng đầu, nên bạn chỉ cần bấm chọn. Nếu bạn bỏ qua cả vòng chốt, vibebiz tạm dừng và dùng một, hai câu nói rõ còn thiếu gì để đóng gói, thay vì làm ra một tài liệu rỗng. Khi sẵn sàng, bạn trả lời vài câu đó rồi đóng gói tiếp.

---

### 19. Nếu tôi không đồng ý với lời khuyên thì sao?

Bạn cứ nói. Quyết định là của bạn.

- **Bạn có thêm dữ kiện, giới hạn hay ưu tiên mới**: vibebiz xem lại và nói lời khuyên có đổi không, vì điều gì.
- **Bạn vẫn muốn hướng của mình, không có gì mới**: vibebiz giữ lời khuyên, giải thích lại một lần theo cách khác, rồi để bạn quyết. Nó không đổi ý chỉ để chiều bạn.
- **Bạn quyết định khác**: vibebiz nói trong một câu rằng nó vẫn chọn khác và vì sao, ghi lại quyết định của bạn, rồi làm tốt nhất cho quyết định đó. Vibebiz không hỏi lại điều bạn đã quyết. Nó chỉ hỏi lại khi có dữ kiện mới làm lời khuyên thay đổi, và nói rõ đó là dữ kiện nào.

Bản trình bày bảo vệ phương án bạn chọn, kèm rủi ro thật của phương án ấy. Bản trình bày không nói rằng vibebiz từng khuyên khác.

---

### 20. Vì sao mỗi bản trình bày một màu? Tôi muốn dùng màu công ty.

Khi chưa có màu của công ty, bản trình bày cho ban lãnh đạo lấy màu theo chủ đề của ý tưởng, và tài liệu yêu cầu chi tiết (nếu bạn chọn làm) dùng cùng bộ màu đó. Các nhãn "chưa làm rõ", "chưa qua kỹ thuật thẩm định" và rủi ro luôn được làm nổi lên để bạn nhận ra ngay.

Muốn dùng màu công ty, bạn gõ `/vibebiz:constitution` (hoặc nói "đổi màu công ty") rồi nói tên màu, gõ mã màu hoặc gửi ảnh logo. Vibebiz đọc màu chính, hỏi lại cho chắc rồi mới lưu. Từ lần đóng gói sau, các tài liệu dùng màu đó; vibebiz tự chỉnh màu đậm hơn hoặc nhạt hơn một chút nếu cần, để chữ luôn đủ rõ trên nền sáng, nền tối và khi in. Nếu bạn dùng plugin diagram-design có hồ sơ thương hiệu, màu và font trong hồ sơ đó được ưu tiên. Vibebiz không đưa logo vào tài liệu.

---

### 21. Trang ý tưởng vibebiz gửi trong lúc hỏi là gì?

Đó là một trang tóm tắt ý tưởng của bạn, lớn dần theo câu trả lời. Trang mở đầu bằng nhận định hiện tại và căn cứ; khi bạn đã quyết thì mở đầu bằng quyết định của bạn. Trang có ngay sau câu hỏi mở đầu (ý tưởng cũ chưa có trang thì có khi bạn làm tiếp hoặc đóng gói) và được cập nhật sau mỗi vòng, gồm: những điều đã chốt theo từng chủ đề, những chỗ còn "chưa làm rõ", các con số tới lúc này và bước tiếp theo. Dòng đầu trang có liên kết tới bước tiếp theo; trang có từ sáu mục trở lên thì liệt kê các mục ngay dưới phần mở đầu.

- **Trang nằm ở đâu, ai xem được**: trong Cowork và ứng dụng Claude, trang là một Artifact riêng tư, chỉ bạn mở được. Ở ứng dụng không có Artifact, trang là một tệp trong thư mục của ý tưởng, bạn mở bằng trình duyệt và tải lại để thấy phần mới; ai mở được thư mục đó thì mở được trang. Phiên nào không làm được cả hai, chẳng hạn chỉ có Google Drive mà không có Artifact, thì không có trang: vibebiz tóm tắt trong khung chat.
- **Có phải bản để trình không**: không. Đó là trang đang làm. Bản trình bày (và tài liệu yêu cầu chi tiết, nếu bạn chọn) được làm khi bạn đóng gói.
- **Muốn dừng**: bạn nói "đừng cập nhật trang nữa". Vibebiz ngừng cập nhật; trang đã có vẫn còn đó cho tới khi bạn tự xóa trong tài khoản Claude. Đổi ý thì nói "cập nhật lại trang ý tưởng".
- **Bạn chia sẻ trang cho người khác**: vibebiz tạm ngừng cập nhật để họ không thấy các câu trả lời mới của bạn, và chỉ làm tiếp khi bạn đồng ý.
- **Trang báo có phần chưa tải được**: bạn tải lại trang. Những phần còn lại vẫn đọc được, và câu trả lời của bạn vẫn nằm trong hồ sơ.
- **Trang không cập nhật được**: câu trả lời của bạn vẫn được lưu đủ. Vibebiz báo một dòng rồi hỏi tiếp.

---

### 22. Tôi muốn nhận PDF, PowerPoint hoặc Word được không?

Được, tùy ứng dụng bạn đang dùng. Bạn chọn lúc đóng gói, hoặc nói thẳng, ví dụ "đóng gói và cho tôi bản PDF". Trang web luôn được làm kèm, dù bạn chọn gì, trừ khi ý tưởng chỉ nằm trong Google Drive và ứng dụng không có Artifact: khi đó bạn xem bằng Google Slides và Google Docs nếu đã nối, hoặc bằng PDF nếu ứng dụng in được, hoặc bằng trang web vibebiz đưa để bạn tự in nếu ứng dụng gửi được tệp; không có cách nào trong số này thì vibebiz chỉ lưu dữ liệu và tệp yêu cầu.

| Định dạng | Có ở đâu | Ai làm ra tệp |
|---|---|---|
| PDF | Ý tưởng nằm trong thư mục trên máy: mọi ứng dụng. Nơi nào vibebiz không in được, bạn tự in từ trang web trong thư mục: mở trang, nhấn Ctrl+P (Mac: Command+P), chọn "Lưu dưới dạng PDF", bật in hình nền và tắt đầu trang, chân trang. Ý tưởng chỉ nằm trong Google Drive: khi vibebiz in được thì tệp được lưu vào Drive hoặc đưa ngay trong phiên; nếu không, vibebiz đưa trang web để bạn tự in khi ứng dụng gửi được tệp, hoặc bạn tải bản Google Slides, Google Docs xuống dạng PDF khi có bản đó | Vibebiz in từ trang web rồi xem lại từng trang |
| PowerPoint, Word | Claude Code trong ứng dụng Claude trên máy tính, khi ý tưởng nằm trong thư mục trên máy và công cụ PowerPoint, Word của Claude đang bật | Công cụ của Claude dàn trang từ nội dung vibebiz đưa; vibebiz kiểm tra đủ trang, đủ số liệu và nhãn |
| Google Slides, Google Docs | Ứng dụng đã nối Google (câu hỏi 14) | Vibebiz, trong Drive của bạn |

Ở Cowork và các ứng dụng khác, vibebiz chưa làm tệp PowerPoint hay Word, vì chưa có tệp nào được làm thử và kiểm tra ở đó. Nếu cần, bạn chọn Google Slides hoặc Google Docs rồi dùng mục tải xuống của Google để lấy tệp PowerPoint hoặc Word.

Tệp nào không qua được bước kiểm tra thì vibebiz không đưa cho bạn. Vibebiz nói rõ lý do, và bạn vẫn có trang web.

---

### 23. Tôi vừa cập nhật vibebiz mà cuộc trò chuyện cũ vẫn chạy như trước. Vì sao?

Trên Claude, cuộc trò chuyện đang mở có thể vẫn dùng bản vibebiz từ lúc bạn bắt đầu. Hãy mở cuộc trò chuyện mới, chọn lại thư mục đang làm việc rồi gõ `/vibebiz:continue`. Vibebiz sẽ đọc lại những gì đã lưu và làm tiếp từ đó.

---

### 24. Vibebiz có thể sai không?

Có. Vibebiz chỉ biết những gì bạn kể, tài liệu bạn đưa và kiến thức kinh doanh chung. Dữ kiện thiếu hoặc sai thì lời khuyên cũng có thể sai. Vì vậy, vibebiz luôn nói:

- nhận định dựa vào đâu, phần nào là số đo được, phần nào mới là giả định;
- chắc chắn tới đâu, và vì sao;
- điều gì sẽ làm nó đổi ý.

Khi có dữ kiện cho thấy trước đó nó sai, vibebiz nói thẳng và sửa lại hồ sơ. Nếu không ai biết trước được kết quả, vibebiz khuyên thử nhỏ và đặt mức phải dừng trước khi làm rộng. Với việc liên quan tới pháp luật, thuế hay khoản chi lớn, bạn nên hỏi thêm người có chuyên môn.

---

### 25. Ý tưởng tôi làm từ phiên bản trước thì sao?

Ý tưởng cũ vẫn mở được và làm tiếp được. Bạn gõ `/vibebiz:continue` như thường lệ. Lần đầu mở lại, vibebiz đọc hồ sơ, viết ra nhận định hiện tại của nó và không hỏi lại những điều bạn đã trả lời hay phương án bạn đã chọn. Câu trả lời, quyết định, trạng thái và các bản trình bày đã đóng gói vẫn giữ nguyên.

Khi đã làm tiếp một ý tưởng bằng phiên bản mới, bạn đừng quay về phiên bản cũ (v0.2.2 trở về trước) giữa chừng. Bản cũ không đọc nhận định và lời khuyên đã lưu, nên có thể hỏi lại theo cách cũ. Nếu nhiều người dùng chung một thư mục, mọi người nên cập nhật cùng lúc.

---

### 26. Lý lẽ của vibebiz được lưu ở đâu?

Trong tệp `advice.md`, nằm trong thư mục của từng ý tưởng. Tệp này ghi câu hỏi cần quyết, nhận định hiện tại, căn cứ, mức chắc chắn, điều có thể làm vibebiz đổi ý, lời khuyên và những lần lời khuyên thay đổi. Nếu bạn quyết định khác lời khuyên, lý do của vibebiz cũng chỉ nằm ở đây, không vào bản trình bày. Quyết định của bạn nằm trong `decisions.md`.

Ai mở được thư mục của ý tưởng thì đọc được các tệp này. Hãy nhớ điều đó trước khi bạn chia sẻ cả thư mục.

Trên Google Drive, vibebiz kiểm tra quyền truy cập ngay trước mỗi lần lưu và chỉ lưu tệp này khi thấy chắc rằng ngoài bạn ra không ai mở được thư mục. Nếu có người khác mở được, hoặc vibebiz không xem được hết quyền truy cập, nó nói với bạn một câu, giữ lý lẽ trong cuộc trò chuyện và mỗi lần mở lại thì dựng lại nhận định từ các tệp khác. Nếu bạn chia sẻ thư mục sau khi tệp đã có ở đó, vibebiz ngừng cập nhật tệp và báo cho bạn biết người xem được thư mục cũng đọc được nó; xóa hay giữ là tùy bạn.

Khi bạn hỏi cách chia sẻ trang ý tưởng đang nêu nhận định, vibebiz báo trước rằng người xem sẽ đọc được phần đó. Nếu bạn chọn bản chỉ tóm tắt ý tưởng, vibebiz giữ nguyên trang sau khi gửi bản đó để bạn chia sẻ. Khi bạn yêu cầu cập nhật tiếp, trang còn riêng tư có thể hiện lại nhận định nếu nhận định được lưu trong hồ sơ; trang đã chia sẻ vẫn chỉ tóm tắt ý tưởng.

Vibebiz ghi vào hồ sơ của ý tưởng (`coverage.md`) khi chính nó tạo tệp `advice.md`, và chỉ sửa tệp có ghi như vậy. Nếu trong thư mục đã có sẵn một tệp cùng tên mà hồ sơ không ghi, dù trông giống đến đâu, vibebiz để nguyên tệp đó và giữ lý lẽ của mình trong cuộc trò chuyện. Vibebiz cũng làm như vậy, và báo cho bạn một câu, khi bạn đã thay tệp của nó bằng một tệp có bố cục khác.
