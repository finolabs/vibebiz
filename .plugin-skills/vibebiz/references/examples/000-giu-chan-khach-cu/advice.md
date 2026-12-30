# Advice: Nhắc khách quay lại cửa hàng qua ứng dụng chat

## Question

Làm cách nào để khách mua lần đầu ở Lụa Hạ quay lại trong 90 ngày, kịp trước đợt mua sắm Tết: giữ nguyên, để nhân viên tự nhắc, mua công cụ nhắn tin có sẵn hay tự xây?
- framed by: vibebiz, agreed by the owner 2026-11-10
- was: Tao muốn làm cái hệ thống tích điểm cho khách quen để họ mua lại nhiều hơn.

## View

Nên mua công cụ nhắn tin có sẵn và thử nhắc khách vào ngày thứ 30 ở một nhóm cửa hàng trước, chưa làm hệ thống tích điểm mới.
- state: recommended
- how sure: medium, because tỷ lệ khách quay lại là số đo được, nhưng chưa ai kiểm tra số điện thoại trên hóa đơn và chưa biết công cụ có nối được với phần mềm bán hàng không
- rests on:
  - Tỷ lệ khách quay lại trong 90 ngày mới ở mức N-01, dù cửa hàng đã có thẻ tích điểm bằng giấy: spec.md
  - Cửa hàng không có lịch nhắc khách sau lần mua đầu, theo câu trả lời ngày 2026-11-10: spec.md
  - Công cụ có sẵn chạy được trước Tết và nằm trong ngân sách năm đầu: D-001
  - Khách bắt đầu quên cửa hàng khoảng ngày thứ 30: D-002
- would change it:
  - Phần lớn số điện thoại trên hóa đơn bị sai, nên tin nhắc không tới khách (A-002)
  - Công cụ có sẵn không nối được với phần mềm bán hàng (Q-001)
  - Tỷ lệ khách hủy nhận tin vượt ngưỡng dừng (D-003)

## Find out next

- Công cụ nhắn tin có nối được với phần mềm bán hàng không (Q-001) | Nếu không, phải chọn công cụ khác hoặc nhập danh sách khách bằng tay trong đợt thử | Trưởng nhóm kỹ thuật
- Bao nhiêu số điện thoại trên hóa đơn là đúng (A-002) | Nếu thấp hơn nhiều so với N-25, cần sửa cách ghi số ở quầy trước khi gửi tin | Chưa có người phụ trách
- Chọn cửa hàng đối chứng theo tiêu chí nào | Nếu hai nhóm khác nhau nhiều, kết quả thử không đủ căn cứ để mở rộng | Chưa có người phụ trách

## Recommendation

Mua công cụ nhắn tin có sẵn, thử N-08 ở N-07 cửa hàng và so với N-23 cửa hàng đối chứng, rồi mới quyết định mở rộng.

Giữ nguyên thì không tốn tiền, nhưng nguyên nhân khách không quay lại vẫn còn đó. Để nhân viên ghi sổ và gọi điện thì làm được ngay, nhưng tốn giờ công và khó theo dõi. Tự xây thì vừa ý hơn, nhưng mất từ N-20 đến N-21, không kịp Tết. Hệ thống tích điểm mới không chữa được việc khách không được nhắc.

Phải đánh đổi: công cụ có sẵn ít tùy chỉnh hơn hệ thống tự xây, và phải chi N-03 trước khi biết kết quả.

Rủi ro chính: khách thấy bị làm phiền và hủy nhận tin, nên mỗi khách nhận tối đa một tin mỗi tháng và có ngưỡng dừng (D-003).
- owner's decision: D-001 follows

## History

- 2026-11-10: làm hệ thống tích điểm cho khách quen → nhắc khách mua lần đầu bằng công cụ nhắn tin có sẵn, because cửa hàng không có lịch nhắc khách sau lần mua đầu, theo Clarifications trong spec.md
