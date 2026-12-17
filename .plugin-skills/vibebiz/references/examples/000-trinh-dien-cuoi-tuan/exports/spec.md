# Feature Specification: Trình diễn sản phẩm cuối tuần năm 2026

**Feature Branch**: `000-trinh-dien-cuoi-tuan`
**Created**: 2026-12-02
**Status**: Draft
**Input**: User description: "Tôi cần tổng kết một năm trình diễn bếp từ và máy lọc nước vào cuối tuần, để xin ngân sách năm sau."

## Problem & Why

Approver questions:

- AQ-1: "Bỏ ra chừng ấy tiền thì thu về được bao nhiêu?" (Giám đốc tài chính, 2026-11-28)
- AQ-2: "Cửa hàng nhỏ ở tỉnh có làm được không?" (Tổng giám đốc, undated)

Từ tháng 1/2026, một chuỗi điện máy (hư cấu) trình diễn bếp từ, rồi thêm máy lọc nước từ tháng 7, vào cuối tuần tại các cửa hàng lớn: 4 cửa hàng từ tháng 1, thêm 4 cửa hàng từ tháng 4, tổng cộng {{N-14}}. Từ tháng 1 đến tháng 11 đã có {{N-13}}. Ban lãnh đạo cần biết chương trình có đáng tiền không trước khi duyệt ngân sách năm 2027.

Sự việc gần nhất: tháng 11, cửa hàng nhỏ duy nhất thử trình diễn phải hủy hai buổi vì không có người đứng quầy.

Điều được và chưa được (5 Whys): cửa hàng lớn đạt vì khách được thử nấu và so nước tại chỗ; cửa hàng nhỏ chưa đạt vì cuối tuần không có người đứng quầy, do nhân viên bán hàng đã kín ca và chưa có người trình diễn riêng. Tháng 5 thử thêm buổi tối ngày thường nhưng ít khách ghé, nên đã dừng.

Các bên liên quan: giám đốc bán hàng (người tổng kết, đề xuất); giám đốc tài chính và tổng giám đốc (người duyệt); quản lý 8 cửa hàng đang trình diễn và 6 cửa hàng sẽ thêm; nhân viên trình diễn cuối tuần.

## Outcome

- Review period: 2026-01 to 2026-12, real data until 2026-11-30, December projected from the September to November average times 1.2.
- Comparisons: stores without demos, the same months.

Kết quả so với cửa hàng không trình diễn, theo từng tháng (SMART): tỷ lệ khách ghé quầy bếp từ và máy lọc nước rồi mua là {{N-15}} ở cửa hàng có trình diễn, {{N-16}} ở cửa hàng không có, cùng tháng 1 đến tháng 11. Doanh thu tăng thêm nhờ trình diễn từ {{N-01}} trong tháng 1 lên {{N-11}} trong tháng 11; tháng 12 dự phóng {{N-12}}, cả năm {{N-26}}.

Khoản thu về: lãi gộp tăng thêm {{N-19}}, tính bằng doanh thu tăng thêm cả năm nhân biên lãi gộp {{N-27}}. Lời trên số vốn bỏ ra là {{N-20}}, tính bằng lãi gộp tăng thêm trừ tổng đầu tư {{N-17}}, rồi chia cho tổng đầu tư.

Dấu hiệu để xem lại năm 2027 (OKR): chưa đặt; ban lãnh đạo chưa cần mốc xem lại riêng (D-003).

## Alternatives

1. Dừng chương trình: không tốn thêm tiền, nhưng mất phần lãi gộp tăng thêm, năm 2026 là {{N-19}}.
2. Giữ 8 cửa hàng: ngân sách {{N-28}}, ít rủi ro nhưng doanh thu tăng thêm chỉ giữ ở mức năm 2026.
3. Mở rộng tự làm lên {{N-22}} (phương án chọn, D-002): ngân sách {{N-21}} cho {{N-25}}, chi phí mỗi buổi giảm từ {{N-23}} xuống {{N-24}}.
4. Thuê đơn vị sự kiện cho 14 cửa hàng: khoảng {{N-29}}, không phải tuyển người nhưng đắt hơn tự làm. Năm 2026, thuê ngoài cho cùng {{N-30}} đã tốn {{N-18}} theo báo giá.

## Cost & Risk

Tổng đầu tư năm 2026: {{N-17}}, gồm hàng mẫu và quầy trình diễn 520 triệu đ, nhân viên trình diễn cuối tuần 610 triệu đ, quảng cáo tại chỗ 210 triệu đ và đào tạo 110 triệu đ. Chi phí thật tới 30/11 là 1.330 triệu đ; 120 triệu đ tháng 12 theo hợp đồng đã ký.

Chi phí năm 2027: {{N-21}} cho {{N-25}}.

Rủi ro: cửa hàng nhỏ ở tỉnh có thể không đủ người đứng quầy cuối tuần (Q-001), nên quý 3/2027 chỉ thử 2 cửa hàng nhỏ. Biên lãi gộp có thể thấp hơn 19% nếu giá bếp từ giảm (A-001).

Thay đổi trong tổ chức: tuyển 6 nhân viên trình diễn cuối tuần cho 6 cửa hàng mới; quản lý cửa hàng xếp lịch trình diễn mỗi tháng.

## Clarifications

### Session 2026-12-02

- Q: Người duyệt đã hỏi câu nào về chương trình trình diễn? → A: Giám đốc tài chính hỏi bỏ ra chừng ấy tiền thì thu về được bao nhiêu; tổng giám đốc hỏi cửa hàng nhỏ ở tỉnh có làm được không.
- Q: Bản tổng kết tính từ tháng nào tới tháng nào, số thật có tới ngày nào? → A: Tháng 1 đến tháng 12/2026, số thật tới 30/11; tháng 12 lấy trung bình tháng 9 đến 11 nhân 1,2 theo mức tăng cuối năm 2025.
- Q: Kết quả so với cửa hàng không trình diễn đo thế nào? → A: Tỷ lệ khách ghé quầy rồi mua và doanh thu tăng thêm, theo từng tháng, cùng các tháng. [card: smart]

### Session 2026-12-05

- Q: Tự làm so với thuê đơn vị sự kiện tốn bao nhiêu cho cùng số buổi? → A: Tự làm 1.450 triệu đ cả năm; thuê ngoài 2.100 triệu đ theo báo giá của hai đơn vị. [card: tco]
- Q: Khoản thu về tính thế nào? → A: Doanh thu tăng thêm nhân biên lãi gộp 19% của phòng tài chính, trừ tổng đầu tư, rồi chia cho tổng đầu tư.
- Q: Vì sao cửa hàng nhỏ chưa đạt? → A: Cuối tuần không có người đứng quầy, vì nhân viên bán hàng đã kín ca. [card: five-whys]
- Q: Năm 2027 chọn cách nào: dừng, giữ 8 cửa hàng, mở rộng tự làm hay thuê ngoài? → A: Mở rộng tự làm lên 14 cửa hàng, cửa hàng lớn trước. [card: build-buy-partner-roi]
- Q: Năm 2027 xem lại chương trình theo mốc nào? → A: Chưa đặt; ban lãnh đạo chưa cần mốc riêng. [card: okr]
- Q: Bản trình bày xếp trang thế nào? → A: Đưa trang kết quả lên đầu, bỏ trang dấu hiệu xem lại vì chương trình chạy đều.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Khách được thử sản phẩm tại cửa hàng mới vào cuối tuần (Priority: P1)

Từ quý 1/2027, khách ghé một trong 6 cửa hàng mới vào cuối tuần được xem nấu bằng bếp từ và so nước trước và sau máy lọc, rồi được tư vấn mua tại chỗ.

**Why this priority**: Đây là phần tạo ra doanh thu tăng thêm, lý do chính để mở rộng.

**Independent Test**: Chạy lịch trình diễn ở một cửa hàng mới trong một tháng và so tỷ lệ khách ghé quầy rồi mua với một cửa hàng không trình diễn cùng tháng.

**Acceptance Scenarios**:

1. **Given** cửa hàng mới có lịch trình diễn cuối tuần, **When** khách ghé quầy bếp từ, **Then** khách được thử nấu và nhận tư vấn tại chỗ.
2. **Given** buổi trình diễn bị hủy, **When** quản lý cửa hàng ghi lại lý do, **Then** buổi đó không tính vào số buổi đã làm.

---

### User Story 2 - Thử ở cửa hàng nhỏ trước khi mở rộng (Priority: P2)

Quý 3/2027, 2 cửa hàng nhỏ ở tỉnh thử trình diễn với người đứng quầy riêng; quý 4 ban lãnh đạo xem kết quả rồi mới quyết định thêm.

**Why this priority**: Trả lời câu hỏi của tổng giám đốc trước khi bỏ thêm tiền cho cửa hàng nhỏ.

**Independent Test**: So tỷ lệ khách ghé quầy rồi mua ở 2 cửa hàng nhỏ thử với cửa hàng nhỏ không trình diễn trong cùng quý.

**Acceptance Scenarios**:

1. **Given** cửa hàng nhỏ có người đứng quầy riêng, **When** hết quý 3/2027, **Then** có bảng so sánh với cửa hàng nhỏ không trình diễn.

---

### Edge Cases

- Người trình diễn nghỉ đột xuất: quản lý cửa hàng dời buổi sang tuần sau và ghi lại lý do.
- Hàng mẫu hỏng: dùng hàng trưng bày, không dùng hàng bán cho khách.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Mỗi cửa hàng có trình diễn phải có lịch trình diễn từng tháng.
- **FR-002**: Mỗi buổi phải ghi số khách ghé quầy và số khách mua.
- **FR-003**: Chi phí mỗi buổi phải được ghi theo khoản để tính chi phí mỗi buổi.

### Key Entities *(include if feature involves data)*

- **Buổi trình diễn**: ngày, cửa hàng, sản phẩm, người đứng quầy, số khách ghé, số khách mua.
- **Cửa hàng**: lớn hay nhỏ, có hay không có trình diễn.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Năm 2027 có {{N-25}} ở {{N-22}}, trong ngân sách {{N-21}}.
- **SC-002**: Chi phí mỗi buổi năm 2027 không quá {{N-24}}.
- **SC-003**: Tỷ lệ khách ghé quầy rồi mua ở cửa hàng có trình diễn cao hơn cửa hàng không có, cùng các tháng.

## Assumptions

- Biên lãi gộp 19% của bếp từ và máy lọc nước giữ nguyên năm 2027 (A-001).
- Báo giá thuê ngoài năm 2027 giữ mức mỗi buổi như năm 2026 (A-002).
- Doanh thu tăng thêm nhờ trình diễn là phần chênh so với cửa hàng không trình diễn cùng tháng.
