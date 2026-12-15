#!/usr/bin/env bash
# Seeds a fictional workspace (no real data): a review idea where only an outside figure is missing.
# Run with: claude plugin eval ... --scaffold
set -euo pipefail
mkdir -p "$(dirname 'constitution.md')"
cat > 'constitution.md' <<'VIBEBIZ_SEED_0'
---
status: deferred
priorities: []
vertical: home-appliances
updated: "2026-12-05"
---

# Ground rules
VIBEBIZ_SEED_0
mkdir -p "$(dirname 'index.html')"
cat > 'index.html' <<'VIBEBIZ_SEED_1'
<!doctype html><html><head><meta charset="utf-8"><title>vibebiz</title></head><body><script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-12-05","ground_rules_status":"deferred"},"ideas":[],"examples":[]}</script></body></html>
VIBEBIZ_SEED_1
mkdir -p "$(dirname 'specs/001-trinh-dien-cuoi-tuan/coverage.md')"
cat > 'specs/001-trinh-dien-cuoi-tuan/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: trinh-dien-cuoi-tuan
title: "Trình diễn sản phẩm cuối tuần năm 2026"
language: vi
vertical: home-appliances
kind: review
cynefin: clear
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 0
latest_export: null
next_step: "Chờ nhà cung cấp quầy gửi báo giá 6 quầy mới (Q-001)"
created: "2026-12-02"
updated: "2026-12-05"
categories:
  A: {status: clear, reason: null, prerequisites: [], filled_by: problem-framing, frameworks: [five-whys], updated: "2026-12-05"}
  B: {status: clear, reason: null, prerequisites: [A], filled_by: problem-framing, frameworks: [], updated: "2026-12-05"}
  C: {status: clear, reason: null, prerequisites: [A], filled_by: outcome, frameworks: [smart], updated: "2026-12-05"}
  D: {status: clear, reason: null, prerequisites: [A, C], filled_by: challenge, frameworks: [build-buy-partner-roi], updated: "2026-12-05"}
  E: {status: clear, reason: null, prerequisites: [C, D], filled_by: solution-sketch, frameworks: [], updated: "2026-12-05"}
  F: {status: deferred, reason: "không thuộc phần tổng kết", prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-05"}
  G: {status: deferred, reason: "không thuộc phần tổng kết", prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-05"}
  H: {status: deferred, reason: "không thuộc phần tổng kết", prerequisites: [E, G], filled_by: null, frameworks: [], updated: "2026-12-05"}
  I: {status: deferred, reason: "không thuộc phần tổng kết", prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-05"}
  J: {status: deferred, reason: "không thuộc phần tổng kết", prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-05"}
  K: {status: clear, reason: null, prerequisites: [E, G], filled_by: challenge, frameworks: [], updated: "2026-12-05"}
  L: {status: clear, reason: null, prerequisites: [B, E], filled_by: solution-sketch, frameworks: [], updated: "2026-12-05"}
  M: {status: partial, reason: null, prerequisites: [C, D, E], filled_by: challenge, frameworks: [tco], updated: "2026-12-05"}
  N: {status: clear, reason: null, prerequisites: [], filled_by: clarify, frameworks: [], updated: "2026-12-05"}
  O: {status: clear, reason: null, prerequisites: [C, E], filled_by: outcome, frameworks: [], updated: "2026-12-05"}
---

# Coverage: Trình diễn sản phẩm cuối tuần năm 2026

**Clear**: 9 of 15
VIBEBIZ_SEED_2
mkdir -p "$(dirname 'specs/001-trinh-dien-cuoi-tuan/spec.md')"
cat > 'specs/001-trinh-dien-cuoi-tuan/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: Trình diễn sản phẩm cuối tuần năm 2026

**Feature Branch**: `001-trinh-dien-cuoi-tuan`
**Created**: 2026-12-02
**Status**: Draft
**Input**: User description: "Tôi cần tổng kết một năm trình diễn bếp từ và máy lọc nước vào cuối tuần, để xin ngân sách năm sau."

## Problem & Why

Approver questions:

- AQ-1: "Bỏ ra chừng ấy tiền thì thu về được bao nhiêu?" (Giám đốc tài chính, 2026-11-28)

Một chuỗi điện máy (giả định) trình diễn bếp từ và máy lọc nước vào cuối tuần tại 8 cửa hàng lớn từ tháng 1/2026; tới 30/11 đã có 96 buổi. Cửa hàng nhỏ chưa đạt vì cuối tuần không có người đứng quầy.

## Outcome

- Review period: 2026-01 to 2026-12, real data until 2026-11-30, December projected from the September to November average times 1.2.
- Comparisons: stores without demos, the same months.

Tỷ lệ khách ghé quầy rồi mua: 14% ở cửa hàng có trình diễn, 6% ở cửa hàng không có, tháng 1 đến 11 (đếm khách tại quầy). Lãi gộp tăng thêm cả năm khoảng 2.364 triệu đ (dự phóng), trên tổng đầu tư 1.450 triệu đ.

## Alternatives

1. Dừng chương trình.
2. Giữ 8 cửa hàng.
3. Mở rộng tự làm lên 14 cửa hàng (phương án chọn, D-001).
4. Thuê đơn vị sự kiện.

## Cost & Risk

Năm 2027 cần mua 6 quầy trình diễn mới cho 6 cửa hàng thêm vào. Giá 6 quầy: chưa có, chờ báo giá của nhà cung cấp quầy (Q-001). Các khoản khác của năm 2027 (người trình diễn, quảng cáo tại chỗ, đào tạo) đã có trong kế hoạch của phòng bán hàng: 1.420 triệu đ.

## Clarifications

### Session 2026-12-02

- Q: Người duyệt đã hỏi câu nào về chương trình trình diễn? → A: Giám đốc tài chính hỏi bỏ ra chừng ấy tiền thì thu về được bao nhiêu.
- Q: Kết quả so với cửa hàng không trình diễn đo thế nào? → A: Tỷ lệ khách ghé quầy rồi mua, theo từng tháng, cùng các tháng. [card: smart]

### Session 2026-12-05

- Q: Vì sao cửa hàng nhỏ chưa đạt? → A: Cuối tuần không có người đứng quầy. [card: five-whys]
- Q: Năm 2027 chọn cách nào? → A: Mở rộng tự làm lên 14 cửa hàng. [card: build-buy-partner-roi]
- Q: Giá 6 quầy trình diễn mới là bao nhiêu? → A: Chưa biết; chỉ nhà cung cấp quầy báo được, khoảng giữa tháng 1/2027 mới có. [card: tco]

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Khách được thử sản phẩm tại cửa hàng mới vào cuối tuần (Priority: P1)

Từ quý 1/2027, khách ghé một trong 6 cửa hàng mới vào cuối tuần được thử nấu bằng bếp từ và so nước của máy lọc.

**Why this priority**: Đây là phần tạo ra doanh thu tăng thêm.

**Independent Test**: So tỷ lệ khách ghé quầy rồi mua ở một cửa hàng mới với một cửa hàng không trình diễn trong cùng tháng.

**Acceptance Scenarios**:

1. **Given** cửa hàng mới có lịch trình diễn, **When** khách ghé quầy bếp từ, **Then** khách được thử nấu tại chỗ.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Mỗi buổi phải ghi số khách ghé quầy và số khách mua.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Tỷ lệ khách ghé quầy rồi mua ở cửa hàng có trình diễn cao hơn cửa hàng không có, cùng các tháng.

## Assumptions

- Biên lãi gộp 19% giữ nguyên năm 2027.
VIBEBIZ_SEED_3
mkdir -p "$(dirname 'specs/001-trinh-dien-cuoi-tuan/plan.md')"
cat > 'specs/001-trinh-dien-cuoi-tuan/plan.md' <<'VIBEBIZ_SEED_4'
# Plan: Trình diễn sản phẩm cuối tuần năm 2026
VIBEBIZ_SEED_4
mkdir -p "$(dirname 'specs/001-trinh-dien-cuoi-tuan/decisions.md')"
cat > 'specs/001-trinh-dien-cuoi-tuan/decisions.md' <<'VIBEBIZ_SEED_5'
# Decisions: Trình diễn sản phẩm cuối tuần năm 2026

## D-001 — Năm 2027 mở rộng tự làm lên 14 cửa hàng

- date: 2026-12-05
- type: answer
- text: Đề xuất mở rộng tự làm từ 8 lên 14 cửa hàng.
- reason: Tự làm rẻ hơn thuê đơn vị sự kiện cho cùng số buổi.
- notes: Framework build-buy-partner-roi.
VIBEBIZ_SEED_5
mkdir -p "$(dirname 'specs/001-trinh-dien-cuoi-tuan/assumptions.md')"
cat > 'specs/001-trinh-dien-cuoi-tuan/assumptions.md' <<'VIBEBIZ_SEED_6'
# Assumptions: Trình diễn sản phẩm cuối tuần năm 2026
VIBEBIZ_SEED_6
mkdir -p "$(dirname 'specs/001-trinh-dien-cuoi-tuan/open-questions.md')"
cat > 'specs/001-trinh-dien-cuoi-tuan/open-questions.md' <<'VIBEBIZ_SEED_7'
# Open questions: Trình diễn sản phẩm cuối tuần năm 2026

## Q-001

- text: Giá 6 quầy trình diễn mới cho năm 2027 là bao nhiêu?
- owner: Nhà cung cấp quầy trình diễn (bên ngoài)
- unblocks: Tổng ngân sách năm 2027 cần duyệt.
- blocking: false
- category: M
- status: open
VIBEBIZ_SEED_7
mkdir -p "$(dirname 'specs/001-trinh-dien-cuoi-tuan/glossary.md')"
cat > 'specs/001-trinh-dien-cuoi-tuan/glossary.md' <<'VIBEBIZ_SEED_8'
# Glossary: Trình diễn sản phẩm cuối tuần năm 2026
VIBEBIZ_SEED_8
mkdir -p "$(dirname 'specs/001-trinh-dien-cuoi-tuan/checklists/board.md')"
cat > 'specs/001-trinh-dien-cuoi-tuan/checklists/board.md' <<'VIBEBIZ_SEED_9'
# Board Checklist: Trình diễn sản phẩm cuối tuần năm 2026
VIBEBIZ_SEED_9
mkdir -p "$(dirname 'specs/001-trinh-dien-cuoi-tuan/checklists/tech.md')"
cat > 'specs/001-trinh-dien-cuoi-tuan/checklists/tech.md' <<'VIBEBIZ_SEED_10'
# Tech Checklist: Trình diễn sản phẩm cuối tuần năm 2026
VIBEBIZ_SEED_10
