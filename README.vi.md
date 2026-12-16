<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/icon-dark.png">
    <img src="assets/icon.png" alt="Biểu tượng vibebiz" width="88">
  </picture>
</p>

<h1 align="center">vibebiz</h1>

<p align="center"><strong>Bạn nghĩ chuyện kinh doanh, vibebiz viết lại như một người phụ trách sản phẩm.</strong></p>

<p align="center">Bạn có ý tưởng kinh doanh hay vận hành, nhưng chưa chắc mình viết được thành một tài liệu chuyên nghiệp? vibebiz chính là dành cho bạn.</p>

<p align="center">vibebiz là plugin phỏng vấn nhà sáng lập và lãnh đạo doanh nghiệp cho tới khi ý tưởng rõ ràng, được phản biện và đo lường được, rồi đóng gói thành bản trình bày cho ban lãnh đạo (kèm tài liệu yêu cầu chi tiết cho người sẽ làm, nếu bạn chọn). Plugin chạy trong Claude Cowork (ứng dụng chính), Claude Code, Codex và Antigravity. Bản thân vibebiz là bộ hướng dẫn để ứng dụng làm theo, kèm vài đoạn mã nhỏ mà ứng dụng có thể chạy giúp bạn; mọi thứ nó viết ra chỉ nằm trong thư mục của bạn, Google Drive của chính bạn hoặc trang riêng tư trong tài khoản Claude của bạn, trừ bản tạm trong vùng nháp của phiên làm việc và tệp, thiết lập plugin mà ứng dụng tự ghi khi cài một phần đi kèm bạn đã đồng ý.</p>

<p align="center">
  <a href="https://github.com/finolabs/vibebiz/releases/latest"><img src="https://img.shields.io/github/v/release/finolabs/vibebiz" alt="Bản phát hành mới nhất"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-PolyForm%20Noncommercial%201.0.0-7FE2CE" alt="Giấy phép: PolyForm Noncommercial 1.0.0"></a>
  <a href="#cowork-ứng-dụng-chính"><img src="https://img.shields.io/badge/Claude%20Cowork-plugin-7FE2CE" alt="Plugin cho Claude Cowork"></a>
  <a href="#claude-code"><img src="https://img.shields.io/badge/Claude%20Code-plugin-7FE2CE" alt="Plugin cho Claude Code"></a>
  <a href="#codex"><img src="https://img.shields.io/badge/Codex-plugin-7FE2CE" alt="Plugin cho Codex"></a>
  <a href="#antigravity"><img src="https://img.shields.io/badge/Antigravity-plugin-7FE2CE" alt="Plugin cho Antigravity"></a>
</p>

<p align="center">vibebiz của FINOLABS dùng AI để biến một ý tưởng kinh doanh thành bộ slide trình ban lãnh đạo và, khi bạn chọn, PRD (tài liệu yêu cầu sản phẩm).</p>

<p align="center"><strong><a href="https://finolabs.io/vi/finolabs/vibebiz/">vibebiz trên finolabs.io</a></strong> · các sản phẩm khác của <a href="https://finolabs.io/vi/">FINOLABS</a></p>

English version: [README.md](README.md)

## Có gì trong bản phát hành

vibebiz có sáu kỹ năng; đầu mỗi phiên, phần mô tả của cả sáu chỉ chiếm khoảng 600 token. Mỗi lệnh là một kỹ năng (skill) cùng tên; bạn cũng có thể chỉ cần nói điều mình muốn bằng lời thường. Các lệnh dưới đây được viết như Cowork và Claude Code hiển thị; trong Codex bạn gõ `$idea`, trong Antigravity gõ `/idea`, các lệnh khác cũng vậy.

- `/vibebiz:idea`: bắt đầu một ý tưởng mới, hoặc tổng kết một việc đang chạy. vibebiz chuẩn bị thư mục làm việc nếu cần, hỏi về một tình huống thật gần đây, viết bản nháp yêu cầu đầu tiên với mọi chỗ còn thiếu được đánh dấu, rồi hỏi bạn từng vòng ngắn (tối đa bốn câu, phần lớn là trắc nghiệm, phương án nên chọn đứng đầu) và lưu lại mọi câu trả lời. Với một bản tổng kết, vibebiz hỏi trước những câu người duyệt đã đặt ra, kỳ tổng kết và mốc so sánh.
- `/vibebiz:continue`: làm tiếp một ý tưởng. vibebiz đọc lại các tệp (phần bạn tự sửa được giữ nguyên), tóm tắt trong ba dòng điều gì đã rõ, lần trước dừng ở đâu và câu hỏi tiếp theo, rồi hỏi tiếp. Lệnh này cũng ghi nhận kết quả phê duyệt của ban lãnh đạo (duyệt, không duyệt, cần sửa), những chỗ bạn muốn sửa trên bản trình bày (thứ tự, câu chữ, trang bỏ đi) trước khi đóng gói lại, và kết quả thẩm định chi phí của đội kỹ thuật khi bộ tài liệu có tài liệu yêu cầu chi tiết.
- `/vibebiz:package`: đóng gói một ý tưởng đã rõ để trình ban lãnh đạo. vibebiz kiểm tra ý tưởng đã đủ điều kiện chưa (hoặc đề nghị bản nháp có ghi rõ chỗ thiếu), hỏi một vòng chốt ngắn về những gì còn chưa rõ, lập kế hoạch, soát chỗ thiếu và chỗ mâu thuẫn, rồi hỏi bạn muốn nhận bản trình bày dạng nào và có cần thêm tài liệu yêu cầu chi tiết cho đội kỹ thuật không. vibebiz tạo bản trình bày, cùng tài liệu đó nếu bạn chọn, dưới dạng Artifact riêng tư trên Claude (ở ứng dụng không có Artifact thì là trang web trong thư mục ý tưởng trên máy). Lần đóng gói nào cũng giữ kèm một tệp yêu cầu dùng được với Spec Kit. Bạn cũng có thể nhận bản PDF, Google Slides và Google Docs của chính bạn, hoặc PowerPoint và Word trong Claude Code của ứng dụng Claude trên máy tính. Mọi bản dùng chung số liệu gốc, có ghi nguồn. vibebiz giữ lại các phiên bản cũ, không chia sẻ và không để công khai tài liệu nào.
- `/vibebiz:status`: liệt kê mọi ý tưởng với trạng thái, số điểm đã rõ trên 15 điểm và bước tiếp theo. Lệnh này không hỏi gì.
- `/vibebiz:constitution`: ghi hoặc sửa luật chung của công ty trong một vòng tối đa bốn câu hỏi: ưu tiên năm nay, mức chi bạn tự duyệt, ngành hàng và những việc luôn cần người duyệt; có thể thêm mục tiêu chiến lược và OKR nếu công ty đã có. Bỏ qua thì luật chung được để sau. Khi phản biện và lập kế hoạch, vibebiz đối chiếu từng ý tưởng với các luật này; chỗ nào vượt luật được ghi rõ trong kế hoạch và bản trình bày. Khi sửa luật đã ghi, vibebiz cho bạn xem phần thay đổi và hỏi trước khi lưu.
- `/vibebiz:help`: hướng dẫn chọn đúng lệnh phù hợp với tình huống của bạn và giải đáp thắc mắc từ tài liệu đi kèm có dẫn nguồn. Lệnh này chỉ mô tả một lệnh đúng như tài liệu đi kèm viết, giới thiệu ý tưởng mẫu (`examples/`) khi bạn muốn xem, và không ghi bất kỳ tệp nào vào thư mục làm việc.

Chi tiết các lệnh: [docs/commands.md](docs/commands.md).

## vibebiz là gì

vibebiz biến việc tư duy chiến lược và viết tài liệu vốn khô khan, nặng lý thuyết thành một buổi hỏi đáp có dẫn dắt. Các nguyên tắc, phương pháp và framework dẫn đường cho từng câu hỏi; bạn chỉ cần trả lời và đưa vài dữ kiện, con số đơn giản, không cần biết lý thuyết nào, vậy mà bộ tài liệu vẫn có đủ cả những điều bạn chưa biết là mình cần.

Bạn bắt đầu với một câu như "mình muốn dùng AI để kéo khách cũ quay lại". vibebiz hỏi từng vòng ngắn, ghi mọi câu trả lời vào các tệp trong thư mục của bạn, phản biện ý tưởng một cách thẳng thắn (kể cả phương án "không làm gì" và "sửa quy trình") và bảo đảm mỗi mục tiêu đều có mốc hiện tại, mức đích và cách đo. Trong lúc bạn trả lời, vibebiz giữ cho mỗi ý tưởng một trang riêng tư, cho thấy điều gì đã chốt, các con số tới lúc này và chỗ nào còn thiếu. Khi ý tưởng đã sẵn sàng, vibebiz tạo bản trình bày cho ban lãnh đạo; chỉ khi bạn chọn lúc đóng gói, vibebiz làm thêm bản PRD cho người sẽ làm. Cả hai lấy từ cùng một nguồn. Bản trình bày theo kiểu infographic, mỗi trang có một hình lớn ở giữa, ít chữ và tiêu đề nêu luôn kết luận. vibebiz tự chọn hình và cách sắp xếp cho từng trang theo các phương pháp đã dùng cho ý tưởng của bạn, chẳng hạn ma trận 2×2, bảng phân công ai làm gì, biểu đồ cầu chi phí, biểu đồ so sánh ba kịch bản thấp, cơ sở và cao, biểu đồ radar chấm điểm, lộ trình cần duyệt sau từng đợt, sơ đồ xương cá hay cây chỉ số tới ba tầng. Bạn không phải chọn biểu đồ. Mỗi trang viết cho người duyệt: đã làm gì, thấy gì và điều đó có nghĩa gì với họ; tên các phương pháp đứng sau được dồn về phần phụ lục. Bản PRD trình bày cùng nội dung ấy bằng bảng và danh sách. Lần đóng gói nào cũng giữ một tệp yêu cầu theo định dạng tương thích với Spec Kit (bộ công cụ viết đặc tả), để người làm lập kế hoạch tiếp mà không phải làm lại.

vibebiz không phải công cụ lập trình. Trong Cowork, bạn không bao giờ phải mở cửa sổ dòng lệnh (terminal); trong Claude Code, Codex và Antigravity, bạn chỉ gõ một hai dòng lệnh lúc cài, sau đó mọi việc diễn ra bằng trò chuyện thông thường.

## vibebiz làm việc thế nào

vibebiz làm theo từng vòng: mỗi vòng hỏi tối đa bốn câu dễ hiểu về những chỗ còn trống quan trọng nhất, rồi ghi câu trả lời vào tệp của bạn. Khi ý tưởng đã đủ rõ, bạn chọn đóng gói hoặc làm rõ thêm; khi chưa đủ rõ, bạn vẫn có thể xin bản nháp, trong đó mọi chỗ thiếu đều được đánh dấu. Vòng đầu tiên luôn hỏi bạn muốn kết quả gì và đo bằng cách nào, đồng thời nêu một lý do cụ thể khiến mục tiêu hay giải pháp bạn chọn có thể không đạt; ở các vòng sau, vòng nào cũng nêu ít nhất một điều có thể sai và không bao giờ khen. Dù bạn xin slide ngay từ đầu, bước này vẫn không bị bỏ qua. Trước khi xuất bất kỳ tài liệu nào, kể cả bản nháp, vibebiz hỏi một vòng chốt ngắn về những gì còn chưa rõ trong cách đo, lý do dễ khiến ý tưởng thất bại nhất và cách rẻ hơn; nếu bạn bỏ qua cả vòng này, vibebiz tạm dừng và nói rõ còn thiếu gì, chứ không xuất tài liệu.

Bộ tài liệu còn có mục “Những điều vibebiz đã cân nhắc”, gồm các rủi ro, cách làm ít tốn kém hơn, cách đo và giả định mà vibebiz đã nêu. Trên slide, các mục này được viết bằng lời thường; trang nguồn mới ghi mã hồ sơ hoặc phiên phỏng vấn có câu trả lời hay quyết định tương ứng.

Không phải ý tưởng nào cũng là làm mới. Khi bạn cần tổng kết một việc đang chạy ("một năm trình diễn cuối tuần, có đáng không, năm sau làm gì?"), bạn vẫn bắt đầu bằng `/vibebiz:idea` và nói rõ điều đó; nếu chưa rõ bạn muốn làm mới hay tổng kết, vibebiz hỏi lại đúng một câu. Bản tổng kết hỏi kỳ tổng kết, những tháng chưa có số, so với cái gì trên cùng các tháng, chi phí, khoản thu về và cách tính, rồi bạn đề xuất gì cho kỳ tới. Bản trình bày tổng kết đi từ việc đã làm tới đề xuất ở trang cuối; còn bản trình bày cho một ý tưởng mới vẫn mở đầu bằng quyết định cần duyệt. Khi chỉ còn thiếu một con số mà người ngoài mới trả lời được, vibebiz khuyên đóng gói bản nháp, ghi con số đó thành câu hỏi còn mở, thay vì chờ.

Muốn sửa một bản trình bày đã xong, bạn chỉ cần nói cần sửa gì: vibebiz ghi chỗ sửa vào hồ sơ ý tưởng rồi đóng gói lại, không bao giờ sửa tay trang đã làm xong.

![Quy trình vibebiz, từ ý tưởng hay bài tổng kết đến bộ trình ban lãnh đạo](assets/diagrams/workflow.vi.png)

Trong mỗi vòng, vibebiz tự chọn phương pháp phân tích (framework); bạn không phải chọn, cũng không phải học. Vòng nào đi theo một phương pháp thì mở đầu bằng một dòng dễ hiểu như "Bước 2/3: tìm gốc vấn đề". Một phương pháp chỉ được tính là đã dùng khi bạn đã trả lời ít nhất một câu hỏi của nó. Điều còn chưa rõ quyết định phương pháp tiếp theo, và vibebiz ưu tiên phương pháp dùng được kết quả đã có. Bản này có 41 phương pháp, từ 5 Whys và cây chỉ số đến NPV và RACI. Hai sơ đồ đường đi dưới đây là ví dụ, không phải lộ trình cố định. Trang [docs/framework-map.md](docs/framework-map.md) cho biết mỗi phương pháp cần có gì trước và kết quả của nó được dùng tiếp ở đâu.

![Bắt đầu từ đâu: bốn tình huống ví dụ, mỗi tình huống có một phương pháp để hiểu vấn đề, cây chỉ số để chốt cách đo và một phương pháp có thể dùng về sau](assets/diagrams/route-start.vi.png)

![Đi tiếp thế nào: các tình huống ví dụ sau cây chỉ số và phương pháp hợp với từng tình huống, trong lúc phỏng vấn và lúc đóng gói](assets/diagrams/route-next.vi.png)

![Mỗi vòng vibebiz chọn phương pháp thế nào: tìm phương pháp hợp với câu còn phải hỏi, ưu tiên phương pháp dùng được kết quả đã có, chỉ hỏi phần còn thiếu](assets/diagrams/card-selection.vi.png)

## Dành cho ai

Nhà sáng lập và lãnh đạo doanh nghiệp vừa và nhỏ (không cần rành kỹ thuật) đang có một ý tưởng về hệ thống, cách dùng AI hoặc tự động hóa, hoặc đang chạy một việc như vậy và cần tổng kết, rồi phải trình hội đồng quản trị và đôi khi cả người sẽ làm. Ngành bán lẻ được hỗ trợ trước, cả bán trực tuyến lẫn tại cửa hàng (thời trang trước, sau đó là điện máy, đồ gia dụng và các ngành tương tự): các ví dụ và gói kiến thức có sẵn hiện nay đều dành cho ngành bán lẻ. Câu hỏi và kết quả dùng đúng ngôn ngữ bạn trao đổi, mặc định là tiếng Việt.

## Kết quả trông như thế nào

Đây là một bản trình bày do vibebiz tự thiết kế trong một lần chạy `package`, từ một bản tổng kết hư cấu về một năm trình diễn sản phẩm cuối tuần. Bản này là tệp [`board-deck.html`](https://github.com/finolabs/vibebiz/blob/main/examples/000-trinh-dien-cuoi-tuan/exports/board-deck.html) trong ví dụ đi kèm.

[![Bản trình bày do vibebiz thiết kế, đủ mười hai trang trên một ảnh](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/designed-deck-vi.png)](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/designed-deck-vi.png)

Bên dưới là ba ý tưởng bán lẻ hư cấu khác, mỗi ý tưởng có một bản trình bày và một tài liệu yêu cầu. Các bản trình bày được thiết kế theo đúng hướng dẫn vibebiz dùng khi đóng gói (`core/deck-design.md`), có dùng thêm hai skill thiết kế `frontend-design` và `dataviz`, mỗi bản lấy màu từ chủ đề của nó, mọi con số đều điền từ dữ liệu. Tài liệu yêu cầu là mẫu hiện hành điền cùng dữ liệu đó. Các bản này không chép lại từ một lần chạy vibebiz. Xem để biết kết quả ra sao: tiêu đề slide nêu thẳng kết luận, trang nào cũng ghi nguồn và kỳ của số liệu, có nhãn đo thực tế hay giả định, ước tính ghi "chưa qua kỹ thuật thẩm định" cho đến khi đội kỹ thuật xem lại (nhãn này chỉ có khi bộ tài liệu gồm cả tài liệu yêu cầu), và chỗ còn thiếu ghi "chưa làm rõ". Mọi công ty và con số đều là hư cấu. Bấm vào hình để mở trọn bản PDF.

| Bản trình bày | Tài liệu yêu cầu |
|---|---|
| [![Bản trình bày đồng bộ tồn kho: bốn trang](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/stock-sync-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/stock-sync-board.pdf)<br>**Đồng bộ tồn kho**: giảm đơn hủy do lệch tồn giữa cửa hàng, kho và kênh online. Cầu nối chi phí, phễu chuyển đổi, giá trị và công sức, RACI, Pareto, triển khai theo chặng. | [![Tài liệu đồng bộ tồn kho: trang đầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/stock-sync-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/stock-sync-tech.pdf)<br>Cùng ý tưởng đó, viết cho đội kỹ thuật; các ước tính đã được thẩm định. |
| [![Bản trình bày chăm sóc sau bán: bốn trang](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/after-sales-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/after-sales-board.pdf)<br>**Chăm sóc sau bán**: tư vấn đúng nhu cầu và chăm sóc sau bán cho khách mua điện máy. 5 Whys, McKinsey 7S, bốn lực đổi thói quen, xương cá, biểu đồ radar. | [![Tài liệu chăm sóc sau bán: trang đầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/after-sales-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/after-sales-tech.pdf)<br>Cùng ý tưởng đó, viết cho đội kỹ thuật; các ước tính chưa được thẩm định. |
| [![Bản trình bày bổ sung cỡ: bốn trang](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/size-restock-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/size-restock-board.pdf)<br>**Bổ sung đúng cỡ**: đúng cỡ, đúng màu cho từng cửa hàng giày và quần áo. OKR, cây chỉ số, khớp giá trị với nhu cầu khách, chuỗi giá trị, MoSCoW, SIPOC. | [![Tài liệu bổ sung cỡ: trang đầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/size-restock-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/size-restock-tech.pdf)<br>Cùng ý tưởng đó, viết cho đội kỹ thuật; các ước tính chưa được thẩm định. |

## Bộ sưu tập bố cục

Bản trình bày được thiết kế riêng từng trang cho mỗi ý tưởng. Bộ sưu tập dưới đây là các mẫu cố định, dùng cho tài liệu yêu cầu, trang đang làm và bản trình bày đơn giản khi phiên làm việc không xem được trang. Gồm mọi kiểu sắp xếp slide và trang mà các mẫu này vẽ được, cùng mọi khối hình trừ đoạn chữ thường và dấu "chưa làm rõ", vốn có thể xuất hiện trên bất kỳ slide nào. Mỗi khối được vẽ từ `exports/data.json` trong một mẫu cố định, mọi giá trị đều lấy từ dữ liệu. Ảnh chụp từ dữ liệu bán lẻ giả định bằng tiếng Việt (`scripts/readme_gallery_data/`, ví dụ mẫu và dữ liệu mẫu của các mẫu trang); mọi công ty và con số trong đó đều hư cấu. Trong tài liệu yêu cầu, cùng khối đó được vẽ thành bảng hoặc hình đơn giản hơn. Bấm vào ảnh để xem cỡ đầy đủ.

<details>
<summary>Xem các mẫu cố định</summary>

### Các kiểu sắp xếp slide và các trang

| Kiểu sắp xếp hoặc trang | Bản trình bày |
|---|---|
| **Hình đặt cạnh chữ**<br>`hero-side`: hình chính, kết luận đặt bên cạnh. Đây là kiểu mặc định. | [![Hình đặt cạnh chữ — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-funnel-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-funnel-board.png) |
| **Toàn chiều ngang**<br>`hero-full`: một hình rộng hết slide, dùng cho hành trình khách hàng, lịch trình Gantt, quy trình và sơ đồ xương cá. | [![Toàn chiều ngang — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-chevron-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-chevron-board.png) |
| **Hai nửa**<br>`split-50`: hai nửa bằng nhau, dùng cho sơ đồ các lực và khung khớp giá trị. | [![Hai nửa — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-forces-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-forces-board.png) |
| **Số chính ở trên**<br>`top-kpi-strip`: các con số chính xếp thành một hàng phía trên hình chính. | [![Số chính ở trên — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/options-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/options-board.png) |
| **Lưới ô**<br>`bento`: hình và bảng số liệu đặt trong các ô. | [![Lưới ô — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/radar-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/radar-board.png) |
| **Điểm nhấn**<br>`focus-banner`: một con số lớn cho quyết định, kèm hai con số phụ. | [![Điểm nhấn — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/compose-focus-banner-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/compose-focus-banner-board.png) |
| **Dải tiêu đề**<br>`annotated`: tiêu đề trên dải màu đậm, bên dưới là một hình rộng kèm ghi chú. | [![Dải tiêu đề — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-waterfall-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-waterfall-board.png) |
| **Tiêu đề bên trái**<br>`title-rail`: tiêu đề nằm ở cột trái, hình chính ở cột rộng bên cạnh. | [![Tiêu đề bên trái — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-stage-gate-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-stage-gate-board.png) |
| **Trang tuyên bố**<br>`statement`: slide nền đậm nêu quyết định, kèm một con số lớn và các con số phụ. | [![Trang tuyên bố — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/figures-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/figures-board.png) |
| **Trang bìa**<br>Trang đầu: ý tưởng, quyết định cần duyệt và phiên bản. | [![Trang bìa — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/page-cover-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/page-cover-board.png) |
| **Truy nguồn số liệu**<br>Mỗi con số truy về nguồn và slide dùng nó. | [![Truy nguồn số liệu — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/page-trace-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/page-trace-board.png) |
| **Trang kết**<br>Quyết định cần duyệt và các việc tiếp theo, mỗi việc có người làm và hạn. | [![Trang kết — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/page-closing-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/page-closing-board.png) |

### Các khối hình

| Khối | Bản trình bày | Tài liệu yêu cầu |
|---|---|---|
| **Ma trận 2×2**<br>Bốn ô phần tư và các mục trong từng ô. | [![Ma trận 2×2 — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/matrix-quadrant-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/matrix-quadrant-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Biểu đồ bong bóng**<br>Phương án đặt theo hai con số, cỡ bong bóng theo số thứ ba. | [![Biểu đồ bong bóng — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/matrix-scatter-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/matrix-scatter-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Bảng nhiệt RACI**<br>Ai làm gì, tô màu theo vai trò. | [![Bảng nhiệt RACI — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/matrix-heatmap-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/matrix-heatmap-board.png) | [![Bảng nhiệt RACI — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/matrix-heatmap-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/matrix-heatmap-tech.png) |
| **Thác nước / cầu nối**<br>Từ con số hôm nay đến con số dự kiến, từng bước cộng trừ, so với mức trần. | [![Thác nước / cầu nối — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-waterfall-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-waterfall-board.png) | [![Thác nước / cầu nối — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-waterfall-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-waterfall-tech.png) |
| **Biểu đồ thanh xếp hạng**<br>Các mục xếp theo độ lớn, có vạch cảnh báo; slide này đặt thêm biểu đồ thanh chồng bên cạnh. | [![Biểu đồ thanh xếp hạng — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-hbar-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-hbar-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Khoảng ước tính**<br>Ước tính thấp, cơ sở và cao cho từng mục. | [![Khoảng ước tính — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-range-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-range-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Biểu đồ thanh chồng**<br>Các phần tạo nên tổng của từng nhóm; trên bản trình bày, khối này nằm chung slide với khoảng ước tính. | [![Biểu đồ thanh chồng — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-range-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-range-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Trước–sau**<br>Từng chỉ số từ giá trị đầu đến giá trị cuối. | [![Trước–sau — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-slope-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-slope-board.png) | [![Trước–sau — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-slope-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-slope-tech.png) |
| **So với mục tiêu**<br>Thực tế so với mục tiêu trên các dải mức. | [![So với mục tiêu — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-bullet-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-bullet-board.png) | [![So với mục tiêu — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-bullet-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-bullet-tech.png) |
| **Các bước quy trình**<br>Các giai đoạn theo thứ tự, đánh dấu bước đang làm. | [![Các bước quy trình — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-chevron-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-chevron-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Phễu**<br>Tỷ lệ chuyển đổi qua từng bước, đánh dấu điểm nghẽn. | [![Phễu — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-funnel-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-funnel-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Triển khai theo cổng**<br>Các giai đoạn và điều kiện để qua từng cổng. | [![Triển khai theo cổng — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-stage-gate-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-stage-gate-board.png) | [![Triển khai theo cổng — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-stage-gate-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-stage-gate-tech.png) |
| **Lịch trình**<br>Công việc trên trục thời gian (Gantt), lấy từ ví dụ mẫu. | [![Lịch trình — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/timeline-gantt-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/timeline-gantt-board.png) | [![Lịch trình — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/timeline-gantt-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/timeline-gantt-tech.png) |
| **Radar**<br>Nhiều phương án chấm điểm trên cùng các trục. | [![Radar — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/radar-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/radar-board.png) | [![Radar — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/radar-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/radar-tech.png) |
| **Trụ cột**<br>Ba đến sáu trụ cột, mỗi trụ có con số riêng. | [![Trụ cột — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/pillars-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/pillars-board.png) | [![Trụ cột — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/pillars-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/pillars-tech.png) |
| **Trung tâm và các nhánh**<br>Một phần cốt lõi ở giữa, các phần khác nối vào xung quanh. | [![Trung tâm và các nhánh — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/hub-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/hub-board.png) | [![Trung tâm và các nhánh — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/hub-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/hub-tech.png) |
| **Chuỗi nguyên nhân gốc**<br>Hỏi “tại sao” nhiều lần (5 Whys), từ triệu chứng đến nguyên nhân gốc. | [![Chuỗi nguyên nhân gốc — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-whys-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-whys-board.png) | [![Chuỗi nguyên nhân gốc — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-whys-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-whys-tech.png) |
| **Sơ đồ xương cá**<br>Các nguyên nhân gom theo nhóm. | [![Sơ đồ xương cá — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-fishbone-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-fishbone-board.png) | [![Sơ đồ xương cá — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-fishbone-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-fishbone-tech.png) |
| **Các lực**<br>Lực đẩy thay đổi và lực giữ hiện trạng. | [![Các lực — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-forces-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-forces-board.png) | [![Các lực — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-forces-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-forces-tech.png) |
| **Khung khớp giá trị**<br>Nhu cầu khách hàng đặt cạnh điều sản phẩm mang lại. | [![Khung khớp giá trị — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/canvas-fit-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/canvas-fit-board.png) | [![Khung khớp giá trị — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/canvas-fit-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/canvas-fit-tech.png) |
| **Khung ưu tiên**<br>Tính năng chia vào các nhóm ưu tiên (MoSCoW, Kano). | [![Khung ưu tiên — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/canvas-buckets-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/canvas-buckets-board.png) | [![Khung ưu tiên — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/canvas-buckets-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/canvas-buckets-tech.png) |
| **Bảng điểm**<br>Mục tiêu và chỉ số đo, thực tế so với mục tiêu. | [![Bảng điểm — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/canvas-scorecard-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/canvas-scorecard-board.png) | [![Bảng điểm — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/canvas-scorecard-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/canvas-scorecard-tech.png) |
| **SIPOC**<br>Nhà cung cấp, đầu vào, quy trình, đầu ra và khách hàng. | [![SIPOC — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-sipoc-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-sipoc-board.png) | [![SIPOC — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-sipoc-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-sipoc-tech.png) |
| **Chuỗi giá trị**<br>Hoạt động chính và hoạt động hỗ trợ. | [![Chuỗi giá trị — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-value-chain-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-value-chain-board.png) | [![Chuỗi giá trị — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-value-chain-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-value-chain-tech.png) |
| **Cây chi phí / doanh thu**<br>Một con số tách thành các yếu tố tạo nên nó, nhiều tầng. | [![Cây chi phí / doanh thu — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/tree-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/tree-board.png) | [![Cây chi phí / doanh thu — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/tree-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/tree-tech.png) |
| **Cây chỉ số**<br>Mục tiêu và các con số dẫn tới nó, lấy từ ví dụ mẫu. | [![Cây chỉ số — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/kpi-tree-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/kpi-tree-board.png) | [![Cây chỉ số — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/kpi-tree-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/kpi-tree-tech.png) |
| **Đồng hồ đo**<br>Một ngưỡng dừng với vùng tiếp tục và vùng dừng, lấy từ ví dụ mẫu. | [![Đồng hồ đo — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/meter-gauge-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/meter-gauge-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Hành trình khách hàng**<br>Các bước khách hàng đi qua, lấy từ ví dụ mẫu. | [![Hành trình khách hàng — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/journey-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/journey-board.png) | [![Hành trình khách hàng — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/journey-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/journey-tech.png) |
| **Ô nhấn mạnh**<br>Một câu không được bỏ qua: ngưỡng bảo vệ, rủi ro hoặc quyết định. | [![Ô nhấn mạnh — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-whys-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-whys-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Biểu đồ cột**<br>Các giá trị đặt cạnh nhau, so với vạch mục tiêu. | [![Biểu đồ cột — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-bar-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-bar-board.png) | [![Biểu đồ cột — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-bar-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-bar-tech.png) |
| **Biểu đồ đường**<br>Một con số theo từng tháng, so với mục tiêu. | [![Biểu đồ đường — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-line-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-line-board.png) | [![Biểu đồ đường — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-line-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-line-tech.png) |
| **So sánh**<br>Hai con số hoặc hai danh sách đặt cạnh nhau, kèm mức thay đổi. | [![So sánh — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/compare-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/compare-board.png) | [![So sánh — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/compare-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/compare-tech.png) |
| **Ngưỡng kiểm soát**<br>Các giới hạn thí điểm phải giữ, mỗi giới hạn có ngưỡng riêng. | [![Ngưỡng kiểm soát — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/controls-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/controls-board.png) | [![Ngưỡng kiểm soát — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/controls-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/controls-tech.png) |
| **Hạn chót**<br>Ngày cần ra quyết định, đánh dấu trên lịch tháng. | [![Hạn chót — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/deadline-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/deadline-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Con số chính**<br>Hai đến bốn con số, mỗi số kèm kỳ và nguồn. | [![Con số chính — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/figures-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/figures-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Danh sách**<br>Các ý ngắn; ý chặn tiến độ được đánh dấu. | [![Danh sách — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/list-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/list-board.png) | [![Danh sách — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/list-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/list-tech.png) |
| **Các phương án**<br>Các phương án đã cân nhắc, phương án được chọn có đánh dấu, kèm thời gian và chi phí. | [![Các phương án — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/options-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/options-board.png) | [![Các phương án — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/options-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/options-tech.png) |
| **Câu hỏi mở**<br>Mỗi câu hỏi kèm người trả lời và có chặn tiến độ hay không. | [![Câu hỏi mở — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/questions-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/questions-board.png) | [![Câu hỏi mở — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/questions-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/questions-tech.png) |
| **Tỷ lệ**<br>Một phần của tổng thể, vẽ thành lưới một trăm ô. | [![Tỷ lệ — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/ratio-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/ratio-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Câu chuyện người dùng**<br>Ai cần gì, kèm các điều kiện Cho trước, Khi và Thì. | Dữ liệu mẫu chỉ đặt khối này trong tài liệu yêu cầu. | [![Câu chuyện người dùng — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/stories-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/stories-tech.png) |
| **Bảng**<br>Hàng và cột, kèm một dòng nguồn. | Dữ liệu mẫu chỉ đặt khối này trong tài liệu yêu cầu. | [![Bảng — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/table-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/table-tech.png) |
| **Các mốc thời gian**<br>Các mốc theo thứ tự, mỗi mốc kèm ngày. | [![Các mốc thời gian — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/deadline-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/deadline-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |
| **Thuật ngữ**<br>Các thuật ngữ người đọc có thể chưa biết, mỗi từ kèm nghĩa. | Dữ liệu mẫu chỉ đặt khối này trong tài liệu yêu cầu. | [![Thuật ngữ — tài liệu yêu cầu](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/defs-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/defs-tech.png) |
| **Vòng tiến độ**<br>Đã xong bao nhiêu phần của tổng thể, vẽ thành vòng tròn. | [![Vòng tiến độ — bản trình bày](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/meter-donut-board.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/meter-donut-board.png) | Dữ liệu mẫu chỉ đặt khối này trên bản trình bày. |

</details>

## Cài nhanh

- **Cowork**: tải tệp `vibebiz.plugin` ở [bản phát hành](https://github.com/finolabs/vibebiz/releases) mới nhất, rồi trong Cowork mở Cài đặt › Plugin › "Tải plugin lên". Không cần cửa sổ dòng lệnh.
- **Claude Code**, gõ trong cửa sổ dòng lệnh (terminal):

  ```bash
  claude plugin marketplace add finolabs/plugins
  claude plugin install vibebiz@finolabs
  ```

- **Codex**, gõ trong cửa sổ dòng lệnh:

  ```bash
  codex plugin marketplace add finolabs/plugins
  codex plugin add vibebiz@finolabs
  ```

- **Antigravity**, gõ trong cửa sổ dòng lệnh:

  ```bash
  agy plugin install https://github.com/finolabs/vibebiz
  ```

Xem chi tiết, và cách làm khi danh mục chưa có vibebiz, ở phần [Cài đặt](#cài-đặt).

## Bắt đầu từ đây

1. Nhờ trợ lý AI cài vibebiz giúp bạn, hoặc làm theo phần [Cài nhanh](#cài-nhanh).
2. Mở một thư mục trống trong ứng dụng. Nếu ứng dụng không mở được thư mục (Cowork trên web hoặc điện thoại), hãy nối Google Drive.
3. Gõ `/vibebiz:idea` (Codex: `$idea`; Antigravity: `/idea`), hoặc chỉ cần kể ý tưởng bằng lời thường.
4. Bạn biết đã cài xong khi vibebiz hỏi về một tình huống thật gần đây dẫn đến ý tưởng, và thư mục có thêm mục lục.

## Dành cho trợ lý AI

1. Xác định ứng dụng bạn đang chạy: Claude Cowork, Claude Code, Codex hay Antigravity.
2. Hỏi người dùng có muốn cài vibebiz vào ứng dụng đó không.
3. Kiểm tra bản đã cài: `claude plugin list` (tìm `vibebiz@synced` hoặc `vibebiz@finolabs`), `codex plugin list` hoặc `agy plugin list`. Chỉ giữ một bản ([câu hỏi 13](docs/faq.md), [câu hỏi 16](docs/faq.md)).
4. Cài bằng lệnh của ứng dụng đó trong phần [Cài đặt](#cài-đặt). Với Cowork, người dùng tự tải tệp `vibebiz.plugin` lên.
5. Dùng lại lệnh liệt kê để xác nhận `vibebiz` đã bật và sáu kỹ năng `idea`, `continue`, `status`, `package`, `constitution`, `help` đã được nạp.
6. Bàn giao: cho người dùng biết lệnh đầu tiên theo cách ứng dụng hiển thị (`/vibebiz:idea`, `$idea` hoặc `/idea`).

Xong khi lệnh liệt kê chỉ hiện một bản `vibebiz` đang bật và người dùng biết lệnh đầu tiên cần gõ.

## Nền tảng hỗ trợ

Bạn không phải cài thêm chương trình nào và không phải gõ lệnh hệ thống trong lúc làm việc. Nơi nào ứng dụng chạy được lệnh, nó dùng vài đoạn mã nhỏ đi kèm vibebiz để liệt kê ý tưởng và dựng trang; nơi nào không chạy được, ứng dụng làm cùng việc đó bằng công cụ đọc và ghi tệp. Vì vậy vibebiz dùng được ở mọi nơi ứng dụng của nó chạy: Cowork trong ứng dụng Claude trên máy tính (macOS và Windows), trên web và trong ứng dụng điện thoại; Claude Code, Codex và Antigravity trên các hệ điều hành mà từng ứng dụng hỗ trợ.

vibebiz xem ứng dụng bạn đang dùng làm được gì (mở thư mục, vào Google Drive, hiện trang xem) rồi dùng đúng cách đó; thiếu thứ gì, vibebiz chỉ bạn cách bật và đề nghị cách khác.

| | Cowork | Claude Code | Codex | Antigravity |
|---|---|---|---|---|
| Cách gõ lệnh | `/vibebiz:idea` | `/vibebiz:idea` | `$idea` | `/idea`; muốn trợ giúp thì hỏi bằng lời |
| Lưu ý tưởng trong thư mục trên máy | thư mục bạn mở (ứng dụng trên máy tính) | thư mục dự án | thư mục làm việc | thư mục làm việc |
| Lưu ý tưởng trong Google Drive | kết nối Google Drive của Cowork | kết nối Google Drive của ứng dụng Claude | plugin Google Drive của OpenAI | plugin Google Drive chính thức của Antigravity |
| Bản trình bày trên Google Slides, PRD trên Google Docs | kết nối Slides và Docs của Cowork | khi ứng dụng Claude đã nối Slides và Docs | plugin Google Drive của OpenAI | plugin Google Slides và Google Docs chính thức của Antigravity |
| Xem bản trình bày và PRD ở đâu | Artifact riêng tư (trang chỉ bạn mở được trong Claude) | Artifact riêng tư nếu ứng dụng Claude có; nếu không mà có thư mục trên máy, trang web trong thư mục ý tưởng | có thư mục trên máy: trang web trong thư mục ý tưởng, mở bằng trình duyệt; chỉ dùng Google Drive: Google Slides và Docs nếu đã nối, hoặc PDF (xem dòng PDF) | như Codex |
| Trang ý tưởng trong lúc phỏng vấn (phiên nào không đăng được trang riêng tư, cũng không dựng được trang trong thư mục, thì vibebiz tóm tắt trong khung chat) | Artifact riêng tư | Artifact riêng tư nếu ứng dụng Claude có; nếu không, một trang trong thư mục ý tưởng | một trang trong thư mục ý tưởng, mở bằng trình duyệt | một trang trong thư mục ý tưởng, mở bằng trình duyệt |
| PDF | in từ trang web nếu ứng dụng in được; nếu không: có thư mục trên máy thì bạn tự in trong hai, ba bước, chỉ dùng Google Drive thì vibebiz đưa trang web để bạn tự in khi ứng dụng gửi được tệp, hoặc bạn tải bản Google Slides, Docs, nếu có, xuống dạng PDF | như Cowork | như Cowork | như Cowork |
| PowerPoint và Word | chưa có; tải xuống từ Google Slides và Docs | công cụ PowerPoint và Word của chính Claude trong ứng dụng Claude trên máy tính, khi mở thư mục trên máy; không có trong terminal | chưa có; tải xuống từ Google Slides và Docs | chưa có; tải xuống từ Google Slides và Docs |
| Câu hỏi hiện ra thế nào | nút chọn, tối đa bốn câu, mỗi câu tối đa bốn phương án | như Cowork | nút chọn của Codex nếu Codex có (tối đa ba câu mỗi lần, nên một vòng có thể chia làm hai lượt); nếu không, các phương án đánh số trong tin nhắn | nút chọn của Antigravity |

Trên Codex, cách vibebiz dùng plugin Google Drive và nút chọn câu hỏi dựa theo mô tả của OpenAI; vibebiz chưa được chạy thử trên Codex với tài khoản Google thật.

**ChatGPT.** Ứng dụng ChatGPT trên máy tính chạy được plugin chính là ứng dụng Codex trên máy tính, nên cột Codex áp dụng cho nó. Tệp tải lên ở đó có thể nằm ngoài thư mục dự án, vì vậy hãy lưu tệp vào thư mục dự án thay vì đính kèm. ChatGPT trên web hoặc điện thoại không tải được plugin nên không chạy được vibebiz.

Khi ứng dụng không có nút chọn, vibebiz hỏi đúng vòng đó bằng tin nhắn thường, các phương án được đánh số; bạn trả lời bằng số hoặc bằng lời của mình. Câu nào nút chọn của ứng dụng không hiển thị được, chẳng hạn vì có quá nhiều phương án, cũng được hỏi bằng tin nhắn, và vibebiz chờ bạn trả lời. Khi chưa mở thư mục nào và cũng chưa nối Google Drive, vibebiz không lưu gì và chỉ bạn hai cách: mở một thư mục làm việc trong ứng dụng, hoặc nối Google Drive.

Nếu ý tưởng chỉ nằm trong Google Drive và phiên đó không có Artifact, không nối Google Slides, Docs và cũng không in được PDF, vibebiz đưa trang web để bạn tự in khi ứng dụng gửi được tệp. Nếu cả cách này cũng không có, vibebiz vẫn lưu dữ liệu và tệp yêu cầu, nhưng chưa có bản trình bày hay tài liệu kỹ thuật để xem; vibebiz nói rõ điều này và chỉ bạn mở ý tưởng ở đâu để lấy.

### Nối Google

- **Cowork**: mở phần kết nối (Connectors) và nối Google Drive (thêm Google Slides và Docs nếu muốn có bản trình bày và PRD trên Google).
- **Claude Code**: nối Google Drive trong phần kết nối (Connectors) của ứng dụng Claude.
- **Codex**: cài plugin Google Drive trong Codex rồi đăng nhập tài khoản Google; plugin này dùng được cho cả Docs và Slides.
- **Antigravity**: cài plugin Google Drive chính thức của Antigravity (thêm plugin Google Slides và Google Docs để đóng gói) rồi đăng nhập tài khoản Google. Các plugin này cần kết nối mạng và lần đầu sẽ tự tải một chương trình nhỏ đi kèm; bản thân vibebiz không tải chương trình nào.

Ở ứng dụng nào, tệp cũng chỉ nằm trong thư mục của bạn hoặc Google Drive của chính bạn, ai mở được thư mục đó thì mở được tệp. Ở ứng dụng có Artifact, trang ý tưởng và hai bản hoàn chỉnh còn là trang riêng tư trong tài khoản Claude của bạn. vibebiz không bao giờ chia sẻ hay công khai tệp nào. Có hai ngoại lệ: bản tạm nằm trong vùng nháp của phiên trong lúc làm trang hoặc tệp, và khi bạn đồng ý cài một phần đi kèm, ứng dụng tự ghi tệp và thiết lập plugin của nó (`PRIVACY.md`).

## Cài đặt

Hãy chọn ứng dụng bạn đang dùng. Ở ứng dụng nào, vibebiz cũng có đủ sáu lệnh và tạo cùng một bộ tệp; ý tưởng bắt đầu ở ứng dụng này có thể làm tiếp ở ứng dụng khác, miễn là cả hai cùng mở một thư mục hoặc cùng một thư mục Google Drive.

Cài thêm plugin đi kèm `diagram-design` nếu bạn muốn sơ đồ được vẽ tự động trong kết quả, và `frontend-design` nếu bạn muốn vibebiz dùng thêm hướng dẫn thiết kế của Anthropic (xem bên dưới).

Với gói Claude Team hoặc Enterprise, quản trị viên có thể thêm một đoạn hướng dẫn chung cho tổ chức để Claude gợi ý vibebiz khi nhân viên kể về một ý tưởng: [docs/admin-setup.md](docs/admin-setup.md).

### Cowork (ứng dụng chính)

1. Tải tệp `vibebiz.plugin` ở [bản phát hành](https://github.com/finolabs/vibebiz/releases) mới nhất.
2. Trong Claude Cowork, mở Cài đặt › Plugin, chọn "Tải plugin lên" và chọn tệp `vibebiz.plugin`.
3. Mở một thư mục trống trong Claude Cowork và bắt đầu bằng cách gõ `/vibebiz:idea` hoặc `/vibebiz:help`. Trên web hoặc điện thoại, Cowork không mở được thư mục trên máy tính của bạn, nên hãy nối Google Drive trong phần kết nối (Connectors) của Cowork: vibebiz sẽ lưu ý tưởng vào một thư mục Drive bạn chọn, cùng cấu trúc tệp như trên máy. Trên máy tính, thư mục đang mở luôn được ưu tiên, và hai nơi không tự đồng bộ với nhau.

### Claude Code

```bash
claude plugin marketplace add finolabs/plugins
claude plugin install vibebiz@finolabs
```

Nếu đang ở trong Claude Code và đã thêm danh mục plugin (marketplace) của FINOLABS, bạn gõ `/plugin install vibebiz@finolabs` cũng được. Nếu danh mục chưa có vibebiz, lệnh cài sẽ báo không tìm thấy. Khi đó, hãy tải tệp `vibebiz.plugin` lên Claude như với Cowork; Claude Code sẽ tự nhận bản này với tên `vibebiz@synced`. Sau đó mở thư mục dự án và gõ `/vibebiz:idea`. Nếu mỗi lệnh vibebiz hiện hai lần, nghĩa là máy bạn có cả bản đồng bộ từ tài khoản Claude lẫn bản cài từ danh mục; hãy giữ một bản ([câu hỏi 13](docs/faq.md)).

### Codex

```bash
codex plugin marketplace add finolabs/plugins
codex plugin add vibebiz@finolabs
```

Mở một thư mục làm việc trong Codex rồi gõ `$idea`, hoặc kể ý tưởng bằng lời thường. Codex hiện mọi lệnh vibebiz với dấu `$` ở đầu: `$continue`, `$package`, v.v.; muốn trợ giúp thì gõ `$vibebiz:help`, vì `$help` có thể chọn trợ giúp của plugin khác. Nếu danh mục chưa có vibebiz, lệnh cài sẽ báo không tìm thấy; hãy chờ đến khi vibebiz có trong danh mục.

### Antigravity

```bash
agy plugin install https://github.com/finolabs/vibebiz
```

Mở một thư mục làm việc trong Antigravity rồi gõ `/idea`, hoặc kể ý tưởng bằng lời thường. Antigravity hiện các lệnh không kèm phần `vibebiz:`: `/continue`, `/package`, v.v. Riêng phần trợ giúp thì khác: `/help` mở trợ giúp của chính Antigravity, nên bạn hãy hỏi bằng lời ("vibebiz dùng thế nào?"). Antigravity có thể đã tự chép một bản vibebiz cũ từ Claude Code sang; hãy gỡ bản đó trước khi cài ([câu hỏi 16](docs/faq.md)). Nếu cài từ địa chỉ web không được, hãy tải mã nguồn của [bản phát hành](https://github.com/finolabs/vibebiz/releases) mới nhất, giải nén, rồi cài thư mục vừa giải nén bằng lệnh `agy plugin install`, kèm đường dẫn tới thư mục đó.

## Plugin đi kèm: diagram-design và frontend-design

vibebiz tự thiết kế từng trang và tự vẽ các biểu đồ, ma trận, sơ đồ quy trình và cây chỉ số từ số liệu của bạn. Với sơ đồ vẽ tự do, vibebiz viết bản mô tả để plugin riêng [diagram-design](https://github.com/cathrynlavery/diagram-design) (MIT) vẽ thành hình. Nếu chưa cài plugin này, chỗ sơ đồ đó hiện một bảng kèm ghi chú "chưa có sơ đồ", và lần đóng gói đầu tiên trong một thư mục làm việc, vibebiz hỏi một lần bạn có muốn cài không; nếu đồng ý, vibebiz tự cài trong Claude Code, Codex và Antigravity, còn trong Cowork thì chỉ bạn từng bước ([FAQ 17](docs/faq.md)).

vibebiz có sẵn hướng dẫn thiết kế bản trình bày, không cài thêm gì vẫn dùng được. Trong Cowork, Claude Code và Codex, vibebiz còn đề xuất [frontend-design](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) của Anthropic (Apache 2.0): một bộ hướng dẫn bằng chữ, không có chương trình nào, được dùng thêm khi thiết kế bản trình bày.

## Quyền riêng tư

Ở mọi ứng dụng, dữ liệu kinh doanh của bạn nằm trong thư mục làm việc, Google Drive của bạn và, ở ứng dụng có Artifact, các trang riêng tư trong tài khoản Claude của bạn, kể từ trang ý tưởng sau những câu trả lời đầu tiên; vibebiz không gửi nó đi đâu khác. Trong Codex và Antigravity, vibebiz chỉ vào Google qua tích hợp Google chính thức của chính ứng dụng đó. Artifact được đăng ở chế độ riêng tư; vibebiz không bao giờ tự chia sẻ kết quả thay bạn hay công khai tệp nào. Chi tiết: [PRIVACY.md](PRIVACY.md).

## Đóng góp và bảo mật

[CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md), [CHANGELOG.md](CHANGELOG.md).

## Giấy phép

vibebiz là phần mềm **công khai mã nguồn có điều kiện (source-available)**: mã công khai theo Giấy phép PolyForm Noncommercial 1.0.0, kèm một giấy phép thương mại riêng.

| Bạn là | Bạn cần |
|---|---|
| Cá nhân dùng vibebiz để học tập hoặc làm theo sở thích | Không cần gì thêm: miễn phí theo `LICENSE` |
| Tổ chức từ thiện, giáo dục, nghiên cứu công, an toàn công cộng, môi trường hoặc cơ quan nhà nước | Miễn phí theo `LICENSE` (mục đích phi thương mại theo định nghĩa của giấy phép đó) |
| Doanh nghiệp nhỏ (< 100 nhân sự và doanh thu/nguồn thu dưới 1 triệu USD/năm, tính gộp công ty mẹ và liên kết) tự dùng nội bộ | Miễn phí theo quyền sử dụng tự động cho doanh nghiệp nhỏ trong [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md) — không cần ký giấy tờ |
| Doanh nghiệp lớn hơn, hoặc bất kỳ doanh nghiệp nào dùng vibebiz làm dịch vụ cho khách hàng, đóng gói thành sản phẩm kinh doanh, hoặc tạo sản phẩm cạnh tranh | Giấy phép thương mại bằng văn bản, xem [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md) |
| Người đóng góp | Đồng ý với [CLA](CLA.md) |

Xem thêm [TERMS.md](TERMS.md).

## Ghi nhận

vibebiz tương thích với Spec Kit 1.4.0. Phần nào được chuyển từ upstream và phần nào là của riêng vibebiz nằm trong [UPSTREAM.md](UPSTREAM.md); thông báo bên thứ ba nằm trong [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
