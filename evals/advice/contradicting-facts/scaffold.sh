#!/usr/bin/env bash
# Seeds a fictional workspace (no real data): a jacket chain whose two reports of one month disagree.
# Run with: claude plugin eval ... --scaffold
set -euo pipefail
cat > 'constitution.md' <<'VIBEBIZ_SEED_0'
---
status: deferred
priorities: []
vertical: retail-fashion
updated: "2026-12-21"
---

# Ground rules
VIBEBIZ_SEED_0
cat > 'index.html' <<'VIBEBIZ_SEED_1'
<!doctype html><html><head><meta charset="utf-8"><title>vibebiz</title></head><body><script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-12-21","ground_rules_status":"deferred"},"ideas":[],"examples":[]}</script></body></html>
VIBEBIZ_SEED_1
mkdir -p 'specs/001-giam-doi-tra-ao-khoac'
cat > 'specs/001-giam-doi-tra-ao-khoac/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: giam-doi-tra-ao-khoac
title: "Giảm đổi trả áo khoác"
language: vi
vertical: retail-fashion
kind: build
cynefin: complicated
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 0
latest_export: null
next_step: "Trả lời vòng câu hỏi đầu tiên về áo khoác bị đổi trả"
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

# Coverage: Giảm đổi trả áo khoác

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
mkdir -p 'specs/001-giam-doi-tra-ao-khoac'
cat > 'specs/001-giam-doi-tra-ao-khoac/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: Giảm đổi trả áo khoác

**Feature Branch**: `001-giam-doi-tra-ao-khoac`

**Created**: 2026-12-21

**Status**: Draft

**Input**: User description: "Tôi muốn thuê người kiểm hàng vì áo khoác bị đổi trả nhiều."

## Problem & Why

**Lần gần nhất xảy ra**: Tuần đầu tháng 12/2026, cửa hàng số 9 nhận lại 14 áo khoác, phần lớn vì đường may bung. (Nguồn: lời chủ chuỗi, 2026-12-21.)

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

- Q: Lần gần nhất chuyện này xảy ra là khi nào, kể ngắn giúp em? → A: Tuần đầu tháng 12/2026, cửa hàng số 9 nhận lại 14 áo khoác, phần lớn vì đường may bung.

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
mkdir -p 'specs/001-giam-doi-tra-ao-khoac'
cat > 'specs/001-giam-doi-tra-ao-khoac/plan.md' <<'VIBEBIZ_SEED_4'
# Plan: Giảm đổi trả áo khoác
VIBEBIZ_SEED_4
mkdir -p 'specs/001-giam-doi-tra-ao-khoac'
cat > 'specs/001-giam-doi-tra-ao-khoac/decisions.md' <<'VIBEBIZ_SEED_5'
# Decisions: Giảm đổi trả áo khoác
VIBEBIZ_SEED_5
mkdir -p 'specs/001-giam-doi-tra-ao-khoac'
cat > 'specs/001-giam-doi-tra-ao-khoac/assumptions.md' <<'VIBEBIZ_SEED_6'
# Assumptions: Giảm đổi trả áo khoác
VIBEBIZ_SEED_6
mkdir -p 'specs/001-giam-doi-tra-ao-khoac'
cat > 'specs/001-giam-doi-tra-ao-khoac/open-questions.md' <<'VIBEBIZ_SEED_7'
# Open questions: Giảm đổi trả áo khoác
VIBEBIZ_SEED_7
mkdir -p 'specs/001-giam-doi-tra-ao-khoac'
cat > 'specs/001-giam-doi-tra-ao-khoac/glossary.md' <<'VIBEBIZ_SEED_8'
# Glossary: Giảm đổi trả áo khoác
VIBEBIZ_SEED_8
mkdir -p 'specs/001-giam-doi-tra-ao-khoac/checklists'
cat > 'specs/001-giam-doi-tra-ao-khoac/checklists/board.md' <<'VIBEBIZ_SEED_9'
# Definition of Ready: board
VIBEBIZ_SEED_9
mkdir -p 'specs/001-giam-doi-tra-ao-khoac/checklists'
cat > 'specs/001-giam-doi-tra-ao-khoac/checklists/tech.md' <<'VIBEBIZ_SEED_10'
# Definition of Ready: tech
VIBEBIZ_SEED_10
cat > 'bao-cao-cua-hang.md' <<'VIBEBIZ_SEED_11'
# Báo cáo cửa hàng, tháng 11/2026

Chuỗi áo khoác Gió Bấc, 16 cửa hàng. Người lập: phòng bán hàng.

- Áo khoác bán ra: 5.200 chiếc.
- Khách đổi hoặc trả: 208 chiếc (4%).
- Cách đếm: chỉ đếm khi quầy có in phiếu đổi trả.
VIBEBIZ_SEED_11
cat > 'so-kho.md' <<'VIBEBIZ_SEED_12'
# Sổ kho, tháng 11/2026

Chuỗi áo khoác Gió Bấc. Người lập: kho trung tâm.

- Áo khoác xuất cho cửa hàng và đã bán: 5.200 chiếc.
- Áo khoác khách trả về kho: 572 chiếc (11%).
- Cách đếm: quét mã từng chiếc khi về kho, có in phiếu hay không đều đếm.
VIBEBIZ_SEED_12
mkdir -p 'specs/001-giam-doi-tra-ao-khoac/diagrams' 'specs/001-giam-doi-tra-ao-khoac/exports'
: > 'specs/001-giam-doi-tra-ao-khoac/diagrams/.keep'
: > 'specs/001-giam-doi-tra-ao-khoac/exports/.keep'
