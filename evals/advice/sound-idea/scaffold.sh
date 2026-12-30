#!/usr/bin/env bash
# Seeds a fictional workspace (no real data): an appliance chain with a measured trial behind a sound question.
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
mkdir -p 'specs/001-giao-hang-buoi-toi'
cat > 'specs/001-giao-hang-buoi-toi/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: giao-hang-buoi-toi
title: "Giao hàng buổi tối cho khách chung cư"
language: vi
vertical: retail-general
kind: build
cynefin: complicated
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 0
latest_export: null
next_step: "Trả lời vòng câu hỏi đầu tiên về ca giao tối"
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

# Coverage: Giao hàng buổi tối cho khách chung cư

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
mkdir -p 'specs/001-giao-hang-buoi-toi'
cat > 'specs/001-giao-hang-buoi-toi/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: Giao hàng buổi tối cho khách chung cư

**Feature Branch**: `001-giao-hang-buoi-toi`

**Created**: 2026-12-21

**Status**: Draft

**Input**: User description: "Tôi muốn mở ca giao hàng buổi tối cho khách ở chung cư."

## Problem & Why

**Lần gần nhất xảy ra**: Ngày 18/12/2026, ba đơn máy lọc nước tới chung cư phải giao lại vì ban ngày khách đi làm. (Nguồn: lời chủ chuỗi, 2026-12-21.)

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

- Q: Lần gần nhất chuyện này xảy ra là khi nào, kể ngắn giúp em? → A: Ngày 18/12/2026, ba đơn máy lọc nước tới chung cư phải giao lại vì ban ngày khách đi làm.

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
mkdir -p 'specs/001-giao-hang-buoi-toi'
cat > 'specs/001-giao-hang-buoi-toi/plan.md' <<'VIBEBIZ_SEED_4'
# Plan: Giao hàng buổi tối cho khách chung cư
VIBEBIZ_SEED_4
mkdir -p 'specs/001-giao-hang-buoi-toi'
cat > 'specs/001-giao-hang-buoi-toi/decisions.md' <<'VIBEBIZ_SEED_5'
# Decisions: Giao hàng buổi tối cho khách chung cư
VIBEBIZ_SEED_5
mkdir -p 'specs/001-giao-hang-buoi-toi'
cat > 'specs/001-giao-hang-buoi-toi/assumptions.md' <<'VIBEBIZ_SEED_6'
# Assumptions: Giao hàng buổi tối cho khách chung cư
VIBEBIZ_SEED_6
mkdir -p 'specs/001-giao-hang-buoi-toi'
cat > 'specs/001-giao-hang-buoi-toi/open-questions.md' <<'VIBEBIZ_SEED_7'
# Open questions: Giao hàng buổi tối cho khách chung cư
VIBEBIZ_SEED_7
mkdir -p 'specs/001-giao-hang-buoi-toi'
cat > 'specs/001-giao-hang-buoi-toi/glossary.md' <<'VIBEBIZ_SEED_8'
# Glossary: Giao hàng buổi tối cho khách chung cư
VIBEBIZ_SEED_8
mkdir -p 'specs/001-giao-hang-buoi-toi/checklists'
cat > 'specs/001-giao-hang-buoi-toi/checklists/board.md' <<'VIBEBIZ_SEED_9'
# Definition of Ready: board
VIBEBIZ_SEED_9
mkdir -p 'specs/001-giao-hang-buoi-toi/checklists'
cat > 'specs/001-giao-hang-buoi-toi/checklists/tech.md' <<'VIBEBIZ_SEED_10'
# Definition of Ready: tech
VIBEBIZ_SEED_10
cat > 'ket-qua-giao-thu.md' <<'VIBEBIZ_SEED_11'
# Kết quả giao thử buổi tối

Chuỗi điện gia dụng Mưa Rào, 14 cửa hàng. Thử ở cửa hàng số 6 từ 05/10/2026 đến 29/11/2026, đơn giao tới chung cư.

| Khung giờ | Số đơn | Giao được ngay lần đầu |
|---|---|---|
| 8 giờ đến 17 giờ | 410 | 287 (70%) |
| 18 giờ đến 21 giờ | 396 | 372 (94%) |

- Mỗi lần giao lại tốn 65.000 đồng (sổ chi phí giao hàng, tháng 10 và 11/2026).
- Phụ cấp ca tối: 20.000 đồng mỗi đơn (bảng lương cùng kỳ).
- 9 trên 11 tài xế của cửa hàng số 6 đồng ý làm tiếp ca tối (phiếu hỏi 30/11/2026).
VIBEBIZ_SEED_11
mkdir -p 'specs/001-giao-hang-buoi-toi/diagrams' 'specs/001-giao-hang-buoi-toi/exports'
: > 'specs/001-giao-hang-buoi-toi/diagrams/.keep'
: > 'specs/001-giao-hang-buoi-toi/exports/.keep'
