# Decisions: Nhắc khách quay lại cửa hàng qua ứng dụng chat

Every decision about this idea, oldest first. Nothing here is ever deleted.

## D-001 — Chọn phương án mua giải pháp nhắn tin có sẵn

- date: 2026-11-10
- type: answer
- text: Chọn mua công cụ nhắn tin có sẵn thay vì tự xây hoặc sửa quy trình thủ công.
- reason: Thời gian triển khai chỉ 4 tuần (N-19), kịp chạy trước mùa mua sắm Tết; ngân sách thí điểm 180 triệu đ (N-03) nằm trong trần ngân sách 400 triệu đ năm đầu.
- notes: Framework build-buy-partner-roi áp dụng tại vòng hỏi 1.

## D-002 — Chọn điểm rơi gửi tin là ngày thứ 30 sau lần mua đầu

- date: 2026-11-11
- type: answer
- text: Gửi lời nhắc chăm sóc và gợi ý sản phẩm vào đúng ngày thứ 30 (N-24) sau lần mua đầu tiên của khách.
- reason: Phân tích hành trình khách hàng (journey-map-service-blueprint) cho thấy sau 30 ngày khách bắt đầu quên thương hiệu nhưng vẫn còn nhớ trải nghiệm mua sắm tích cực.
- notes: Framework journey-map-service-blueprint áp dụng tại vòng hỏi 2.

## D-003 — Đặt ngưỡng dừng thí điểm nếu tỷ lệ hủy nhận tin vượt 2%

- date: 2026-11-11
- type: answer
- text: Nếu tỷ lệ khách hủy nhận tin vượt ngưỡng 2% (N-10) mỗi tháng trong hai tháng liên tiếp, dừng chương trình ngay lập tức.
- reason: Kết quả phân tích Pre-mortem xác định rủi ro lớn nhất là làm phiền khách hàng; cần có van an toàn bảo vệ uy tín thương hiệu.
- notes: Framework pre-mortem áp dụng tại vòng hỏi 2.

## D-004 — Chấp nhận rủi ro nhân viên quầy ngại thêm thao tác giờ cao điểm

- date: 2026-11-12
- type: dismissed-risk
- text: Chấp nhận rủi ro nhân viên thu ngân có thể ngại thao tác quét mã giờ cao điểm cuối tuần.
- reason: Thao tác quét mã và xác nhận được thiết kế tối ưu dưới 10 giây; cử thêm nhân viên hỗ trợ giờ cao điểm trong 2 tuần đầu thí điểm.
- notes: Rủi ro được giám đốc bán hàng chấp thuận sau khi cân nhắc phương án tăng cường hỗ trợ.
