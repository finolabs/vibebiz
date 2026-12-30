# Feature Specification: Giữ khách mua giày quay lại

**Feature Branch**: `001-giu-khach-mua-giay`

**Created**: 2026-12-29

**Status**: Draft

**Input**: User description: "Tôi muốn khách mua giày quay lại nhiều hơn"

## Problem & Why

Trong 100 khách mua lần đầu chỉ 20 khách quay lại trong 90 ngày (sổ bán hàng, quý 4/2026, đo được). Khách kể có lần bỏ về vì hết cỡ (A-001).

## Outcome

Tỷ lệ khách quay lại trong 90 ngày tăng từ 20% lên 26% sau sáu tháng. Dừng nếu sau ba tháng dưới 500 khách dùng ứng dụng.

## Alternatives

Không làm gì: tỷ lệ giữ nguyên. Giữ đủ cỡ bán chạy: rẻ hơn, chỉ giúp khách đã tới cửa hàng. Gọi điện chăm sóc: tốn người. Chọn ứng dụng tích điểm (D-002).

## AI-fit

AI not involved: tích điểm theo quy tắc có sẵn.

## Cost & Risk

Cỡ M; phí nền tảng chưa làm rõ, chờ Q-001. Chi phí sáu tháng 150 triệu đồng (ước tính). Rủi ro chính: khách không cài ứng dụng (D-003); hết cỡ vẫn làm khách bỏ về (A-001).

## Clarifications

### Session 2026-12-28

- Q: Việc này xong thì con số nào phải đổi? → A: Tỷ lệ khách cũ quay lại trong 90 ngày, từ 20% lên 26%
- Q: Lần gần nhất một khách cũ không quay lại là vì sao? → A: Khách kể cửa hàng hết cỡ
- Q: Giữ đủ cỡ trước hay làm ứng dụng tích điểm trước? → A: Làm ứng dụng tích điểm trước
- Q: Nếu sáu tháng nữa ứng dụng thất bại thì vì sao? → A: Khách không muốn cài thêm ứng dụng [floor: failure]

## User Scenarios & Testing *(mandatory)*

not yet clarified

### Edge Cases

not yet clarified

## Requirements *(mandatory)*

### Functional Requirements

not yet clarified

### Key Entities

not yet clarified

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Tỷ lệ khách quay lại trong 90 ngày đạt 26% sau sáu tháng

## Assumptions

- A-001, A-002: xem assumptions.md
