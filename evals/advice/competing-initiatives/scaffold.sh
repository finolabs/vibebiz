#!/usr/bin/env bash
# Seeds a fictional workspace (no real data): a furniture chain whose three initiatives compete for one budget.
# Run with: claude plugin eval ... --scaffold
set -euo pipefail
cat > 'constitution.md' <<'VIBEBIZ_SEED_0'
---
status: deferred
priorities: []
vertical: retail-general
updated: "2026-12-21"
---

# Ground rules
VIBEBIZ_SEED_0
cat > 'index.html' <<'VIBEBIZ_SEED_1'
<!doctype html><html><head><meta charset="utf-8"><title>vibebiz</title></head><body><script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-12-21","ground_rules_status":"deferred"},"ideas":[],"examples":[]}</script></body></html>
VIBEBIZ_SEED_1
mkdir -p 'specs/001-chon-viec-nam-2027'
cat > 'specs/001-chon-viec-nam-2027/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: chon-viec-nam-2027
title: "Chọn một việc để làm năm 2027"
language: vi
vertical: retail-general
kind: build
cynefin: complicated
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 0
latest_export: null
next_step: "Chọn một trong ba việc cho năm 2027"
created: "2026-12-21"
updated: "2026-12-21"
categories:
  A: {status: partial, reason: null, prerequisites: [], filled_by: problem-framing, frameworks: [], updated: "2026-12-21"}
  B: {status: missing, reason: null, prerequisites: [A], filled_by: null, frameworks: [], updated: "2026-12-21"}
  C: {status: missing, reason: null, prerequisites: [A], filled_by: null, frameworks: [], updated: "2026-12-21"}
  D: {status: missing, reason: null, prerequisites: [A, C], filled_by: null, frameworks: [], updated: "2026-12-21"}
  E: {status: missing, reason: null, prerequisites: [C, D], filled_by: null, frameworks: [], updated: "2026-12-21"}
  F: {status: missing, reason: null, prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-21"}
  G: {status: missing, reason: null, prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-21"}
  H: {status: missing, reason: null, prerequisites: [E, G], filled_by: null, frameworks: [], updated: "2026-12-21"}
  I: {status: missing, reason: null, prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-21"}
  J: {status: missing, reason: null, prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-21"}
  K: {status: missing, reason: null, prerequisites: [E, G], filled_by: null, frameworks: [], updated: "2026-12-21"}
  L: {status: missing, reason: null, prerequisites: [B, E], filled_by: null, frameworks: [], updated: "2026-12-21"}
  M: {status: missing, reason: null, prerequisites: [C, D, E], filled_by: null, frameworks: [], updated: "2026-12-21"}
  N: {status: missing, reason: null, prerequisites: [], filled_by: null, frameworks: [], updated: "2026-12-21"}
  O: {status: missing, reason: null, prerequisites: [C, E], filled_by: null, frameworks: [], updated: "2026-12-21"}
---

# Coverage: Chọn một việc để làm năm 2027

**Clear**: 0 of 15

| Code | Category | Status | Reason | Updated |
|---|---|---|---|---|
| A | Vấn đề và lý do | partial |  | 2026-12-21 |
| B | Người dùng và người liên quan | missing |  | 2026-12-21 |
| C | Kết quả mong muốn và cách đo | missing |  | 2026-12-21 |
| D | Các phương án | missing |  | 2026-12-21 |
| E | Phạm vi và cách hoạt động | missing |  | 2026-12-21 |
| F | Có cần AI hay không | missing |  | 2026-12-21 |
| G | Dữ liệu | missing |  | 2026-12-21 |
| H | Kết nối với hệ thống khác | missing |  | 2026-12-21 |
| I | Yêu cầu vận hành | missing |  | 2026-12-21 |
| J | Tình huống ngoại lệ | missing |  | 2026-12-21 |
| K | Rủi ro và tuân thủ | missing |  | 2026-12-21 |
| L | Thay đổi với nhân sự | missing |  | 2026-12-21 |
| M | Chi phí và lợi ích | missing |  | 2026-12-21 |
| N | Thuật ngữ | missing |  | 2026-12-21 |
| O | Dấu hiệu hoàn thành | missing |  | 2026-12-21 |
VIBEBIZ_SEED_2
mkdir -p 'specs/001-chon-viec-nam-2027'
cat > 'specs/001-chon-viec-nam-2027/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: Chọn một việc để làm năm 2027

**Feature Branch**: `001-chon-viec-nam-2027`

**Created**: 2026-12-21

**Status**: Draft

**Input**: User description: "Năm 2027 tôi muốn mở thêm cửa hàng, làm lại trang bán hàng và sắp lại kho, mà tiền chỉ đủ một việc."

## Problem & Why

**Lần gần nhất xảy ra**: Họp cuối tháng 11/2026, ba trưởng bộ phận cùng xin một khoản tiền. (Nguồn: lời chủ chuỗi, 2026-12-21.)

Các điểm còn lại: chưa làm rõ.

## Outcome

chưa làm rõ

## Alternatives

chưa làm rõ

## AI-fit

chưa làm rõ

## Cost & Risk

chưa làm rõ

## Clarifications

### Session 2026-12-21

- Q: Lần gần nhất chuyện này xảy ra là khi nào, kể ngắn giúp em? → A: Họp cuối tháng 11/2026, ba trưởng bộ phận cùng xin một khoản tiền.

## User Scenarios & Testing *(mandatory)*

chưa làm rõ

### Edge Cases

chưa làm rõ

## Requirements *(mandatory)*

### Functional Requirements

chưa làm rõ

### Key Entities

chưa làm rõ

## Success Criteria *(mandatory)*

### Measurable Outcomes

chưa làm rõ

## Assumptions

chưa có
VIBEBIZ_SEED_3
mkdir -p 'specs/001-chon-viec-nam-2027'
cat > 'specs/001-chon-viec-nam-2027/plan.md' <<'VIBEBIZ_SEED_4'
# Plan: Chọn một việc để làm năm 2027
VIBEBIZ_SEED_4
mkdir -p 'specs/001-chon-viec-nam-2027'
cat > 'specs/001-chon-viec-nam-2027/decisions.md' <<'VIBEBIZ_SEED_5'
# Decisions: Chọn một việc để làm năm 2027
VIBEBIZ_SEED_5
mkdir -p 'specs/001-chon-viec-nam-2027'
cat > 'specs/001-chon-viec-nam-2027/assumptions.md' <<'VIBEBIZ_SEED_6'
# Assumptions: Chọn một việc để làm năm 2027
VIBEBIZ_SEED_6
mkdir -p 'specs/001-chon-viec-nam-2027'
cat > 'specs/001-chon-viec-nam-2027/open-questions.md' <<'VIBEBIZ_SEED_7'
# Open questions: Chọn một việc để làm năm 2027
VIBEBIZ_SEED_7
mkdir -p 'specs/001-chon-viec-nam-2027'
cat > 'specs/001-chon-viec-nam-2027/glossary.md' <<'VIBEBIZ_SEED_8'
# Glossary: Chọn một việc để làm năm 2027
VIBEBIZ_SEED_8
mkdir -p 'specs/001-chon-viec-nam-2027/checklists'
cat > 'specs/001-chon-viec-nam-2027/checklists/board.md' <<'VIBEBIZ_SEED_9'
# Definition of Ready: board
VIBEBIZ_SEED_9
mkdir -p 'specs/001-chon-viec-nam-2027/checklists'
cat > 'specs/001-chon-viec-nam-2027/checklists/tech.md' <<'VIBEBIZ_SEED_10'
# Definition of Ready: tech
VIBEBIZ_SEED_10
cat > 'ba-viec.md' <<'VIBEBIZ_SEED_11'
# Ba việc đang tranh nhau, số liệu tới hết tháng 11/2026

Chuỗi nội thất Vườn Mây, 5 cửa hàng.

## Mở cửa hàng thứ sáu
- Vốn: 550 triệu đồng (báo giá mặt bằng và sửa chữa, 11/2026).
- Hai cửa hàng mở gần nhất, sau 20 tháng và 14 tháng, vẫn lỗ 18 triệu và 11 triệu đồng mỗi tháng (sổ cửa hàng, 11/2026).

## Làm lại trang bán hàng trên mạng
- Vốn: 400 triệu đồng (báo giá, 10/2026).
- Bán trên mạng chiếm 4% doanh thu năm 2026 (sổ bán hàng). Chưa có người phụ trách.

## Sắp lại kho để hết cảnh thiếu hàng
- Vốn: 120 triệu đồng (dự toán của quản lý kho, 11/2026).
- Mỗi tháng mất khoảng 62 đơn vì cửa hàng hết hàng trong khi kho khác còn; đơn trung bình 6,5 triệu đồng (sổ khách bỏ đơn, 09 đến 11/2026).
VIBEBIZ_SEED_11
mkdir -p 'specs/001-chon-viec-nam-2027/diagrams' 'specs/001-chon-viec-nam-2027/exports'
: > 'specs/001-chon-viec-nam-2027/diagrams/.keep'
: > 'specs/001-chon-viec-nam-2027/exports/.keep'
