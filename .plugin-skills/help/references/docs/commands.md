# Các lệnh của vibebiz

Mỗi lệnh trong số sáu lệnh là một kỹ năng (skill) cùng tên trong plugin vibebiz: `idea`, `continue`, `package`, `status`, `constitution`, và `help`. Trừ `/vibebiz:help`, lệnh nào cũng cần một nơi để lưu: một thư mục làm việc đang mở trong ứng dụng, hoặc một thư mục trong Google Drive của bạn khi ứng dụng đã nối Drive (ví dụ Cowork trên web hay điện thoại). Nếu chưa có nơi nào, vibebiz chỉ ra hai cách đó cho bạn và không làm gì thêm.

Gõ `/vibebiz` rồi nói bạn muốn làm gì, vibebiz sẽ chọn lệnh phù hợp.

Trang này viết tên lệnh như Cowork và Claude Code hiển thị. Ở ứng dụng khác, tên lệnh đổi như sau:

| Ứng dụng | Cách gõ | Ví dụ |
|---|---|---|
| Cowork, Claude Code | có `vibebiz:` ở đầu | `/vibebiz:idea` |
| Codex | dấu `$` rồi tên lệnh; riêng trợ giúp gõ `$vibebiz:help` | `$idea`, `$continue`, `$vibebiz:help` |
| Antigravity | dấu `/` rồi tên lệnh | `/idea`, `/continue`; riêng trợ giúp thì hỏi bằng lời, vì `/help` mở trợ giúp của chính Antigravity |

Hành trình của một ý tưởng trải qua các bước: khởi tạo với `/vibebiz:idea`, trao đổi qua các vòng ngắn cho tới khi có lời khuyên và quyết định của bạn (quay lại lúc nào cũng được với `/vibebiz:continue`), đóng gói tài liệu với `/vibebiz:package`, rồi cập nhật quyết định của ban lãnh đạo (và kết quả thẩm định chi phí, nếu bạn đã chọn làm tài liệu yêu cầu chi tiết).

## /vibebiz:idea

**Dùng khi**: bạn có một ý tưởng mới về hệ thống, cách dùng AI hoặc việc muốn tự động hóa. Nếu bạn đưa cả kế hoạch năm hay một danh sách nhiều việc, vibebiz đề nghị chọn một việc để làm trước hoặc tách thành nhiều ý tưởng. Ví dụ: "Tôi có ý tưởng", "Tôi muốn dùng AI nhắc khách cũ quay lại mua hàng", "Lên ý tưởng làm trợ lý tư vấn size".

Lệnh này cũng dùng để **tổng kết một việc đang chạy**: bạn cần báo cáo việc đó đã làm được gì, tốn bao nhiêu, thu về bao nhiêu và đề xuất gì cho kỳ tới. Ví dụ: "Tổng kết một năm trình diễn sản phẩm cuối tuần", "Báo cáo chương trình khách thân thiết năm nay để xin ngân sách năm sau". Nếu chưa rõ bạn muốn làm mới hay tổng kết, vibebiz hỏi lại đúng một câu.

**Vibebiz sẽ làm gì**:

1. Nếu bạn mới gõ lệnh, vibebiz hỏi bạn muốn làm ý tưởng gì trước khi chuẩn bị chỗ lưu. Khi thư mục trên máy đã có tệp khác mà chưa có chỗ làm việc cho vibebiz, bản nháp được lưu trong thư mục con `vibebiz/`. Với Google Drive, vibebiz hỏi bạn chọn thư mục khi cần và kiểm tra quyền trước khi ghi.
2. Khi bạn mô tả ý tưởng, vibebiz lưu bản nháp, đánh dấu những chỗ chưa rõ và báo nơi bản nháp lưu lời bạn, kể cả phần liên quan từ cuộc trò chuyện trước đó.
3. Lần đầu dùng, vibebiz mời bạn ghi vài luật chung cho mọi ý tưởng (ưu tiên năm nay, mức chi bạn tự duyệt, ngành hàng, việc luôn cần người duyệt). Bạn có thể để sau và ghi bất cứ lúc nào bằng `/vibebiz:constitution`.
4. Hỏi một câu mở về tình huống thật gần nhất khiến bạn nghĩ tới ý tưởng. Xin bộ slide hay nói "làm luôn" vẫn phải qua phần này, và vibebiz chỉ bỏ qua khi bạn đã kể sẵn một tình huống thật gần đây. Khi đã có tình huống, vibebiz ghi lại làm câu trả lời mở đầu trong bản nháp.
5. Dựng **trang ý tưởng** ngay sau phần mở đầu, gửi kèm câu hỏi đầu tiên, rồi cập nhật sau mỗi vòng: nhận định hiện tại, điều gì đã chốt, các con số tới lúc này, chỗ nào còn "chưa làm rõ" và bước tiếp theo. Ở ứng dụng có Artifact, đó là trang riêng tư chỉ mình bạn mở được; nếu không, đó là một trang trong thư mục của ý tưởng; phiên nào không làm được cả hai thì vibebiz tóm tắt trong khung chat. Đây là trang đang làm, chưa phải bản để trình ([câu hỏi 21](faq.md#21-trang-ý-tưởng-vibebiz-gửi-trong-lúc-hỏi-là-gì)).
6. Mở đầu mỗi vòng bằng điều vibebiz đang nghĩ, căn cứ và điều có thể làm nó đổi ý. Nếu dữ kiện cho thấy câu hỏi thật là một câu khác, vibebiz nói ra và để bạn chọn. Sau đó là tối đa bốn câu, chỉ gồm những điều có thể làm thay đổi lời khuyên hoặc ban lãnh đạo cần biết, phần lớn là trắc nghiệm với phương án nên chọn đứng đầu. Vòng đầu còn hỏi kết quả bạn muốn và cách đo, nếu bạn chưa nói; vòng nào cũng nêu ít nhất một điều có thể sai. Bạn không phải chọn hay học phương pháp nào. Bạn có thể bỏ qua câu nào cũng được; câu bị bỏ qua không bị tính là đã đồng ý. Sau mỗi vòng, câu trả lời được ghi ngay vào tệp.
7. Ngay vòng đầu, vibebiz hỏi người sẽ duyệt đã đặt câu hỏi nào chưa, chẳng hạn "Bỏ ra chừng ấy tiền thì thu về được bao nhiêu?". Câu nào được ghi lại sẽ có trang trả lời trong bản trình bày, hoặc thành câu hỏi còn mở có người trả lời.
8. Với một bản tổng kết, vibebiz hỏi thêm kỳ tổng kết (từ tháng nào tới tháng nào, số thật có tới ngày nào), những tháng chưa có số thì dự phóng theo cách nào, và so với cái gì trên cùng các tháng: kỳ trước, kế hoạch, hay một cách làm khác. Sau đó vibebiz hỏi việc đã làm được, tổng chi phí, khoản thu về và cách tính, điều được và chưa được, kế hoạch và chi phí kỳ tới, rồi đề xuất của bạn. Hành trình khách hàng, dữ liệu hay tích hợp hệ thống chỉ được hỏi khi bạn tự nhắc tới.
9. Khi những điều còn chưa biết không làm thay đổi lời khuyên nữa, hoặc khi đã hết ba vòng, vibebiz khuyên một hướng: vì sao chọn hướng đó, phải đánh đổi gì, rủi ro chính, chắc chắn tới đâu. Bạn làm theo, chọn hướng khác, hoặc nói còn thiếu điều gì ([câu hỏi 19](faq.md#19-nếu-tôi-không-đồng-ý-với-lời-khuyên-thì-sao)).
10. Sau khi bạn quyết định, vibebiz tự soát lại hồ sơ, hỏi một lần về những chỗ thiếu mà chỉ bạn trả lời được, rồi mời bạn đóng gói. Nếu hết ba vòng mà bạn chưa quyết được, vibebiz hỏi bạn muốn hỏi tiếp, tạm dừng hay lấy bản nháp. Nếu bạn chọn bản nháp, vibebiz chuyển sang đóng gói, bắt đầu bằng vòng chốt (xem `/vibebiz:package`). Bản nháp yêu cầu, với các điểm còn thiếu được ghi rõ là "chưa làm rõ", luôn được lưu sẵn trong thư mục của ý tưởng.

## /vibebiz:continue

**Dùng khi**: bạn muốn làm tiếp một ý tưởng đã lưu, kể cả khi tin nhắn có thêm dữ kiện mới, hoặc báo cho vibebiz biết chuyện gì đã xảy ra sau khi trình: ban lãnh đạo duyệt, không duyệt hay yêu cầu sửa, hoặc đội kỹ thuật đã thẩm định chi phí của tài liệu yêu cầu bạn đã chọn làm; hoặc bạn góp ý về bản trình bày hay tài liệu đã làm. Ví dụ: "Tiếp tục ý tưởng chọn một việc cho năm 2027. Tôi có 600 triệu", "Ban lãnh đạo duyệt ý tưởng nhắc khách rồi", "Đội kỹ thuật đã xem lại chi phí".

**Vibebiz sẽ làm gì khi bạn làm tiếp**:

1. Chọn ý tưởng bạn nhắc tới. Nếu có nhiều ý tưởng đang làm dở, vibebiz hỏi bạn chọn ý tưởng nào. Nếu thư mục chưa có ý tưởng nào và bạn muốn làm tiếp hoặc sửa tài liệu, vibebiz bắt đầu từ yêu cầu của bạn ngay trong cuộc trò chuyện.
2. Đọc lại các tệp của ý tưởng như hiện tại. Nếu bạn đã tự sửa tệp bằng tay, vibebiz tôn trọng và giữ nguyên phần bạn sửa.
3. Nếu phần mở đầu còn dang dở, vibebiz tiếp tục từ chỗ đã lưu, kể cả khi bạn đã trả lời câu mở đầu. Sau khi phần này hoàn tất, các lần quay lại bắt đầu bằng ba dòng tóm tắt: nhận định hiện tại cùng các quyết định chính, chỗ dừng lần trước và việc tiếp theo. Với ý tưởng làm từ phiên bản trước, vibebiz viết nhận định từ hồ sơ đã có và không hỏi lại điều bạn đã trả lời.
4. Với trang ý tưởng đang cập nhật, làm mới trang nếu có gì thay đổi rồi gửi lại liên kết.
5. Tiếp tục hỏi từng vòng ngắn như lúc bắt đầu.

**Khi bạn muốn sửa bản trình bày đã làm** (đổi thứ tự trang, sửa câu chữ, bỏ một trang):

1. Với bản đã làm trong vibebiz, chỗ sửa và lý do bạn đưa ra được lưu trước khi đóng gói lại. Nếu bạn mang sẵn một bản trình bày, vibebiz dùng bản đó và yêu cầu sửa của bạn để bắt đầu, rồi làm một bản mới. Tệp gốc vẫn giữ nguyên.
2. Trang đã làm xong không bao giờ bị sửa tay. Nhờ vậy lần đóng gói sau vẫn giữ đúng chỗ bạn đã sửa.
3. Với bản tổng kết, trang đề xuất ở cuối không bỏ được.

**Khi bạn báo kết quả buổi trình ban lãnh đạo**:

1. Vibebiz ghi lại quyết định (duyệt, không duyệt hoặc cần sửa), ngày quyết định và góp ý của ban lãnh đạo, gắn với đúng phiên bản bạn đã trình: bản hiện tại hoặc một bản cũ trong thư mục lịch sử. Bản nháp không được tính là bản đã trình.
2. Vibebiz chỉ hỏi thêm những gì bạn chưa nói: bản nào đã trình (nếu bạn đã đóng gói nhiều lần), ngày nào, và ban lãnh đạo góp ý gì. Bạn có thể bỏ qua câu góp ý; vibebiz không tự ý viết thay.
3. Trạng thái của ý tưởng đổi theo quyết định và hiện ngay trên mục lục.
4. Nếu ban lãnh đạo yêu cầu sửa, vibebiz hỏi bạn muốn sửa ngay hay để sau. Khi sửa, vibebiz hỏi trước về đúng những điểm ban lãnh đạo nêu, rồi mời bạn đóng gói lại thành phiên bản mới.
5. Nếu bạn muốn làm lại một ý tưởng đã được duyệt hoặc không được duyệt, vibebiz hỏi xác nhận rồi mở lại ý tưởng. Mọi quyết định và phiên bản cũ vẫn được giữ nguyên vẹn trong hồ sơ.

**Khi bạn báo đội kỹ thuật đã thẩm định chi phí**:

1. Vibebiz ghi lại ngày thẩm định, ai thẩm định (theo vai trò, ví dụ "trưởng nhóm kỹ thuật") và các con số đội kỹ thuật đã sửa, kèm số cũ để đối chiếu.
2. Khi mọi con số ước tính đã qua thẩm định, lần đóng gói sau sẽ bỏ nhãn "chưa qua kỹ thuật thẩm định". Nếu đội kỹ thuật mới xem một phần, nhãn vẫn giữ cho tới khi xem hết.
3. Tài liệu đã tạo trước đó vẫn mang nhãn cũ, nên vibebiz đề nghị đóng gói lại để có bản mới không còn nhãn.

## /vibebiz:package

**Dùng khi**: bạn đã quyết định hướng đi và cần bản trình bày cho ban lãnh đạo, có thể kèm tài liệu yêu cầu chi tiết cho đội kỹ thuật. Ví dụ: "Làm slide trình ý tưởng nhắc khách quay lại", "Viết PRD cho ý tưởng này", "Đóng gói ý tưởng", "Cho tôi bản PDF của bộ slide".

**Vibebiz sẽ làm gì**:

1. Tự soát hồ sơ để tìm chỗ thiếu. Điều gì chỉ bạn trả lời được và ảnh hưởng tới quyết định thì vibebiz liệt kê ra và để bạn chọn: trả lời thêm vài câu (nên chọn) hoặc lấy bản nháp, trong đó mọi chỗ thiếu ghi rõ là "chưa làm rõ".
   Điều gì người khác mới trả lời được (báo giá nhà cung cấp, số của phòng ban khác) thì không phải chờ: vibebiz vẫn đóng gói và ghi điều đó thành câu hỏi còn mở kèm người trả lời.
   Trước khi xuất bất kỳ tài liệu nào, kể cả bản nháp, vibebiz hỏi một vòng chốt tối đa ba câu, chỉ về những điều chưa rõ: đo kết quả thế nào, lý do dễ khiến ý tưởng thất bại nhất, và có cách rẻ hơn không (không làm gì, sửa quy trình, mua phần mềm có sẵn). Cả ba điều đã rõ thì không có vòng này. Vòng chốt không tính vào giới hạn ba vòng. Nếu bạn bỏ qua cả vòng, vibebiz tạm dừng và nói rõ còn thiếu gì, chứ không xuất tài liệu.
2. Lập kế hoạch thực hiện, rà xem người đọc đã có đủ thông tin chưa, rồi soát xem các tệp có chỗ nào mâu thuẫn hay thiếu. Chỗ nào cần bạn quyết, vibebiz hỏi lại theo từng vòng ngắn như khi làm rõ ý tưởng.
3. Hỏi bạn muốn nhận bản trình bày dưới dạng nào, và ngoài bản trình bày có cần thêm tài liệu yêu cầu chi tiết cho đội kỹ thuật không. Bỏ qua câu này thì bạn nhận bản trình bày. Câu này chỉ hỏi một lần cho mỗi ý tưởng; các lần đóng gói sau giữ lựa chọn cũ. Với bản tổng kết, vibebiz không hỏi câu này, trừ khi bạn tự nhắc tới tài liệu yêu cầu. Tới bước này vibebiz mới hỏi định dạng. Lựa chọn đầu tiên là trang web: Artifact trên Claude, hoặc trang web trong thư mục ý tưởng trên máy ở ứng dụng không có Artifact. Ngoài ra có PDF, Google Slides và Google Docs khi ứng dụng đã nối Google, PowerPoint và Word trong Claude Code của ứng dụng Claude trên máy tính ([câu hỏi 22](faq.md#22-tôi-muốn-nhận-pdf-powerpoint-hoặc-word-được-không)). Nếu ý tưởng chỉ nằm trong Google Drive, PDF chỉ có khi ứng dụng in được, và ở ứng dụng không có Artifact thì Google Slides và Google Docs đứng đầu. Nếu bạn xin một định dạng mà ứng dụng chưa làm được, vibebiz nói rõ rồi đề nghị cách còn lại.
4. Thiết kế riêng từng trang của bản trình bày, xem lại từng trang như người xem rồi sửa chỗ chưa ổn; bước này mất khoảng 10–20 phút. Nếu bạn chọn tài liệu yêu cầu chi tiết, vibebiz cũng thiết kế riêng tài liệu đó, thêm khoảng 15 phút. Hình được vẽ từ số liệu của bạn, chẳng hạn ma trận 2×2, biểu đồ cầu chi phí, dải kịch bản, lộ trình cần duyệt sau từng đợt, sơ đồ xương cá và cây chỉ số. Bạn không phải chọn kiểu hình. Lần đóng gói đầu tiên, vibebiz hỏi một lần bạn có muốn cài thêm plugin chuyên vẽ sơ đồ diagram-design không; không cài thì vibebiz tự vẽ (câu hỏi 17 trong phần Câu hỏi thường gặp).
5. Tạo bản trình bày cho ban lãnh đạo (mỗi trang một thông điệp cô đọng kèm một hình lớn, viết cho người duyệt). Bản trình bày bảo vệ phương án bạn đã chọn, kèm rủi ro thật của nó. Bản cho một ý tưởng mới mở đầu bằng quyết định cần duyệt, các trang sau xếp theo lý lẽ của chính ý tưởng; bản tổng kết đi từ việc đã làm, kết quả, chi phí và khoản thu về tới đề xuất ở trang cuối. Tên các phương pháp đã dùng nằm ở phụ lục, không nằm trên từng trang. Nếu bạn chọn, vibebiz làm thêm tài liệu yêu cầu chi tiết cho đội kỹ thuật. Lần đóng gói nào cũng giữ một bản sao yêu cầu dùng trực tiếp được với Spec Kit. Mọi bản dùng chung số liệu gốc (bản trình bày có thể viết gọn), kèm nguồn, thời kỳ và ghi rõ là số đo được, số bạn xác nhận, số giả định hay số dự phóng (kèm cách tính). Khi có tài liệu yêu cầu chi tiết, chi phí ước tính ghi "chưa qua kỹ thuật thẩm định" cho tới khi đội kỹ thuật xác nhận; khi không có, chân trang hoặc trang nguồn nêu rõ các con số giả định và dự phóng. Phụ lục bản trình bày có thêm mục “Những điều vibebiz đã cân nhắc”, gồm các rủi ro, cách làm ít tốn kém hơn, cách đo và giả định vibebiz đã nêu, kể cả rủi ro bạn chọn chấp nhận. Các mục này viết bằng lời thường, kèm mã hồ sơ hoặc phiên phỏng vấn có câu trả lời hay quyết định tương ứng.
6. Khi đóng gói lại, vibebiz chuyển bản cũ vào thư mục lịch sử của ý tưởng và cập nhật Artifact ngay tại liên kết cũ; nếu ứng dụng không cập nhật được trang cũ, bạn nhận liên kết mới, còn liên kết cũ vẫn hiện phiên bản trước. Nếu ý tưởng nằm trong Google Drive, vibebiz chép bản cũ vào thư mục lịch sử, và hai bản xem dạng trang web không được lưu vào Drive: bạn xem chúng qua Artifact riêng tư, hoặc qua Google Slides và Docs nếu bạn chọn.
7. Gửi bạn các liên kết và chỉ chỗ lưu các tệp. Artifact chỉ mình bạn mở được; tệp trong thư mục hay trong Google Drive thì ai mở được thư mục đó sẽ mở được. Vibebiz không bao giờ tự chia sẻ hay để công khai. Bạn tự chia sẻ cho người cần xem khi muốn.
8. Đóng gói rồi mà cần thêm định dạng khác, bạn cứ nói, ví dụ "cho tôi thêm bản PDF". Nếu ý tưởng chưa đổi gì, vibebiz chỉ làm thêm định dạng đó từ đúng phiên bản đang có. Ý tưởng đã được duyệt hoặc bị từ chối thì cần mở lại bằng `/vibebiz:continue` trước khi đóng gói hay xin thêm định dạng.

Cách đọc từng tài liệu: [Đọc các tài liệu vibebiz tạo ra](reading-outputs.md).

## /vibebiz:status

**Dùng khi**: bạn muốn xem nhanh tất cả ý tưởng trong thư mục làm việc đang đến đâu. Ví dụ: "Các ý tưởng của tôi đến đâu rồi?", "Xem danh sách ý tưởng".

**Vibebiz sẽ làm gì**: liệt kê mọi ý tưởng với nhận định hiện tại (hoặc quyết định của bạn khi đã có), bước tiếp theo kèm lệnh cần gõ, trạng thái, ước tính đã qua kỹ thuật thẩm định hay chưa (chỉ với ý tưởng có tài liệu yêu cầu chi tiết), liên kết tới tài liệu và ngày cập nhật. Lệnh này không sửa ý tưởng nào và không hỏi bạn câu nào. Nếu ý tưởng nằm trong thư mục trên máy, vibebiz cập nhật lại mục lục `index.html`; nếu nằm trong Google Drive, vibebiz không ghi gì. Ý tưởng nào có tệp tiến độ không đọc được vẫn có trong danh sách, kèm ghi chú. Ý tưởng mẫu (nếu có) nằm riêng và không tính vào danh sách này.

## Trạng thái của một ý tưởng

Mỗi ý tưởng luôn ở một trong bảy trạng thái. Bạn thấy trạng thái này trong `/vibebiz:status` và trên trang mục lục của thư mục làm việc.

| Trạng thái | Nghĩa là | Đi tiếp bằng |
|---|---|---|
| Đang làm rõ | Vibebiz và bạn còn đang trao đổi, bạn chưa quyết định hướng đi hoặc còn chỗ cần bạn trả lời | `/vibebiz:continue` |
| Sẵn sàng đóng gói | Bạn đã quyết định hướng đi và vibebiz soát lại không còn chỗ nào chờ bạn trả lời | `/vibebiz:package` |
| Đã đóng gói | Đã đóng gói xong nhưng chưa trình. Nếu phiên đó không hiển thị được bản trình bày và tài liệu, vibebiz chỉ bạn mở ở đâu để xem | Trình ban lãnh đạo rồi báo lại bằng `/vibebiz:continue` |
| Đã trình ban lãnh đạo | Bạn báo đã trình, đang chờ quyết định | Báo quyết định bằng `/vibebiz:continue` |
| Cần chỉnh sửa | Ban lãnh đạo yêu cầu sửa | `/vibebiz:continue`; ý tưởng quay về "Đang làm rõ" khi bạn bắt đầu sửa |
| Được duyệt | Ban lãnh đạo đã duyệt | Bắt đầu làm theo kế hoạch (nếu bạn đã chọn làm tài liệu yêu cầu chi tiết, gửi tài liệu đó cho đội kỹ thuật); muốn làm lại thì mở lại bằng `/vibebiz:continue` |
| Không được duyệt | Ban lãnh đạo không duyệt | Muốn làm lại thì mở lại bằng `/vibebiz:continue` |

Xuất bản nháp không làm đổi trạng thái. Khi mở lại một ý tưởng đã được duyệt hoặc không được duyệt, ý tưởng quay về "Đang làm rõ" và mọi quyết định cũ vẫn còn nguyên trong hồ sơ.

Với ý tưởng có tài liệu yêu cầu chi tiết, bên cạnh trạng thái là nhãn ước tính: "Chưa qua kỹ thuật thẩm định" cho tới khi bạn báo đội kỹ thuật đã thẩm định, sau đó là "Đã qua kỹ thuật thẩm định".

## /vibebiz:constitution

**Dùng khi**: bạn muốn ghi hoặc sửa luật chung cho mọi ý tưởng của công ty. Ví dụ: "Ghi luật chung cho công ty", "Đổi mức chi tôi tự duyệt thành 300 triệu", "Thêm OKR năm nay của công ty", "Dùng màu của công ty cho slide".

**Vibebiz sẽ làm gì**:

1. Chuẩn bị thư mục làm việc nếu chưa có, như khi bắt đầu ý tưởng mới. Bạn có thể ghi luật chung trước khi có ý tưởng nào.
2. Hỏi một vòng tối đa bốn câu: ngành hàng của bạn, mức chi bạn được tự duyệt, những việc luôn cần người duyệt (ví dụ đổi giá bán, gửi tin cho khách, hoàn tiền, dùng dữ liệu cá nhân của khách) và hai, ba ưu tiên năm nay. Câu nào đã có câu trả lời trong lời bạn nói thì vibebiz không hỏi lại. Bạn bỏ qua câu nào thì luật đó giữ nguyên; bỏ qua cả vòng thì luật chung vẫn để sau.
3. Nếu công ty đã có mục tiêu chiến lược theo bốn góc nhìn (tài chính, khách hàng, quy trình nội bộ, học hỏi và phát triển) hoặc OKR năm nay, bạn dán vào hoặc chỉ tài liệu; vibebiz ghi lại đúng như bạn đưa, không tự đặt thêm mục tiêu.
4. Lần đầu ghi luật chung, vibebiz hỏi thêm một câu không bắt buộc: slide và tài liệu có dùng màu chủ đạo của công ty không. Bạn nói tên màu ("xanh navy"), gõ mã màu, hoặc gửi ảnh logo để vibebiz đọc màu chính rồi hỏi lại cho chắc; bạn có thể nói thêm tên font. Bỏ qua thì bản trình bày và tài liệu yêu cầu chi tiết (nếu có) lấy màu theo chủ đề của ý tưởng. Muốn đổi sau, bạn chỉ cần nói "đổi màu công ty". Vibebiz không đưa logo vào tài liệu.
5. Nếu bạn sửa luật đã ghi, vibebiz cho bạn xem phần thay đổi (trước và sau) và chỉ lưu khi bạn đồng ý.
6. Lưu luật chung và cập nhật mục lục.

**Sau đó**: khi phản biện và lập kế hoạch cho từng ý tưởng, vibebiz đối chiếu với luật chung. Ý tưởng cần khoản chi vượt mức bạn tự duyệt, bỏ qua một việc luôn cần người duyệt, hoặc đi ngược mục tiêu đã ghi sẽ được ghi rõ trong kế hoạch và trên bản trình bày cho ban lãnh đạo. Nếu luật chung còn để sau, vibebiz nhắc bạn một lần khi lập kế hoạch. Màu công ty có hiệu lực từ lần đóng gói tiếp theo; vibebiz tự chỉnh màu đậm hoặc nhạt hơn một chút khi cần để chữ luôn dễ đọc, cả khi xem nền tối. Nếu bạn đã cài plugin diagram-design có hồ sơ thương hiệu, màu trong hồ sơ đó được dùng trước.

## /vibebiz:help

Trong Antigravity, bạn hỏi bằng lời (ví dụ "Vibebiz dùng thế nào?") thay cho lệnh này.

**Dùng khi**: bạn chưa biết bắt đầu từ đâu, muốn tìm hiểu cách vibebiz hoạt động, cần hướng dẫn chọn lệnh phù hợp, muốn giải thích một thuật ngữ hay nhãn trong tài liệu, hoặc muốn xem ý tưởng mẫu. Ví dụ: "Dùng vibebiz thế nào", "Giờ tôi làm gì tiếp", "Tôi nên dùng lệnh nào", "Nhãn chưa qua kỹ thuật thẩm định nghĩa là gì", "Cho xem ý tưởng mẫu".

**Vibebiz sẽ làm gì**:

1. **Khi bạn nêu một ý tưởng**: vibebiz không bàn ngay ở đây mà chỉ bạn gõ `/vibebiz:idea` (hoặc `/vibebiz:continue` nếu ý tưởng đã có sẵn).
2. **Khi bạn mô tả tình huống**: vibebiz đối chiếu tình huống của bạn với bảng tình huống, đọc phần mô tả lệnh đó trong tài liệu này rồi giải thích ngắn gọn trong hai, ba câu lý do vì sao lệnh đó phù hợp và bước đầu tiên lệnh sẽ làm, sau đó dừng lại. Vibebiz không tự ý chạy lệnh thay bạn.
3. **Khi bạn hỏi về cách dùng hoặc thuật ngữ**: vibebiz chỉ trả lời dựa trên các tài liệu chính thức đi kèm, dẫn nguồn rõ ràng theo tên tài liệu và tiêu đề mục. Nếu tài liệu chưa đề cập, vibebiz nói thẳng là chưa có thông tin thay vì tự đoán hoặc bịa ra tính năng.
4. **Khi bạn muốn xem ý tưởng mẫu**: vibebiz giới thiệu hai ý tưởng mẫu hoàn chỉnh trong thư mục `examples/` để bạn hình dung kết quả đầu ra thực tế trông như thế nào: một ý tưởng mới (nhắc khách cũ quay lại qua ứng dụng chat, có cả tài liệu yêu cầu chi tiết) và một bản tổng kết (một năm trình diễn sản phẩm cuối tuần ở một chuỗi điện máy, chỉ có bản trình bày).
5. **Khi bạn hỏi về ứng dụng**: dùng được vibebiz trong ứng dụng nào, nối Google ở ứng dụng đang dùng ra sao, xem bản trình bày ở đâu. Vibebiz trả lời theo ứng dụng bạn đang dùng, dựa trên [câu hỏi thường gặp](faq.md).
6. **Không thay đổi tệp**: lệnh này hoàn toàn mang tính hướng dẫn và tra cứu; vibebiz không tạo, sửa đổi hay ghi đè bất kỳ tệp nào trong thư mục làm việc của bạn.
