# Feature Specification: Phiếu bàn giao ca trên điện thoại

**Feature Branch**: `002-phieu-ban-giao-ca`

**Created**: 2026-12-22

**Status**: Draft

**Input**: User description: "Làm phần mềm bàn giao ca cho bốn cửa hàng"

## Problem & Why

Cuối ca hay lệch quỹ vì hai ca đếm tiền bằng hai cách. Mỗi tháng lệch 6 triệu đồng (sổ quỹ, 2026-11, đo được).

## Outcome

Lệch quỹ còn dưới 2 triệu đồng mỗi tháng sau ba tháng. Dừng nếu sau hai tháng vẫn trên 5 triệu đồng.

## Alternatives

Không làm gì: tiếp tục mất 6 triệu đồng mỗi tháng. Sửa quy trình: đếm chung một cách nhưng không có dấu vết. Mua phần mềm: thừa tính năng. Chọn biểu mẫu có sẵn (D-001).

## AI-fit

Không cần AI: một biểu mẫu và một phép cộng là đủ.

## Cost & Risk

Cỡ S. Chi phí 8 triệu đồng cho ba tháng (ước tính). Rủi ro chính: nhân viên điền cho có.

## Clarifications

### Session 2026-12-21

- Q: Vì sao cuối ca hay lệch quỹ? → A: Hai ca đếm tiền bằng hai cách và không ghi lại [card: five-whys]
- Q: Mỗi tháng lệch bao nhiêu? → A: Khoảng 6 triệu đồng cả bốn cửa hàng
- Q: Muốn còn bao nhiêu sau ba tháng? → A: Dưới 2 triệu đồng [card: smart]
- Q: Mua phần mềm, tự làm hay chỉ sửa quy trình? → A: Dùng biểu mẫu có sẵn trên điện thoại [card: build-buy-partner-roi]
- Q: Nếu sáu tháng nữa việc này hỏng thì vì sao? → A: Nhân viên điền cho có [card: pre-mortem] [floor: failure]

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Bàn giao ca (Priority: P1)

Trưởng ca đếm tiền, điền phiếu và ca sau xác nhận.

**Acceptance Scenarios**:

1. **Given** ca sáng đã đếm tiền, **When** ca chiều xác nhận số tiền, **Then** phiếu ghi tên cả hai người

### Edge Cases

- Hai ca đếm ra hai số khác nhau: cả hai số được ghi lại

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Phiếu MUST ghi số tiền đếm được và tên hai trưởng ca

### Key Entities

- **Phiếu bàn giao**: ngày, ca, số tiền, hai trưởng ca

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Lệch quỹ dưới 2 triệu đồng mỗi tháng sau ba tháng

## Assumptions

- A-001: mọi trưởng ca có điện thoại dùng được biểu mẫu
