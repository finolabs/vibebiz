#!/usr/bin/env bash
# Seeds a fictional workspace (no real data): a gift shop chain whose owner calls package right after the intake.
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
mkdir -p 'specs/001-man-hinh-goi-y-qua'
cat > 'specs/001-man-hinh-goi-y-qua/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: man-hinh-goi-y-qua
title: "Màn hình gợi ý quà tặng"
language: vi
vertical: retail-general
kind: build
cynefin: complicated
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 0
latest_export: null
next_step: "Trả lời vòng câu hỏi đầu tiên về màn hình gợi ý quà"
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

# Coverage: Màn hình gợi ý quà tặng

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
mkdir -p 'specs/001-man-hinh-goi-y-qua'
cat > 'specs/001-man-hinh-goi-y-qua/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: Màn hình gợi ý quà tặng

**Feature Branch**: `001-man-hinh-goi-y-qua`

**Created**: 2026-12-21

**Status**: Draft

**Input**: User description: "Tôi muốn đặt màn hình gợi ý quà ở cửa hàng để khách tự chọn."

## Problem & Why

Chuỗi quà tặng Ô Cửa Nhỏ, 10 cửa hàng.

**Lần gần nhất xảy ra**: Chiều 20/12/2026, cửa hàng số 4 có năm khách đứng xem rồi đi vì không ai tư vấn kịp. (Nguồn: lời chủ chuỗi, 2026-12-21.)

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

- Q: Lần gần nhất chuyện này xảy ra là khi nào, kể ngắn giúp em? → A: Chiều 20/12/2026, cửa hàng số 4 có năm khách đứng xem rồi đi vì không ai tư vấn kịp.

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
mkdir -p 'specs/001-man-hinh-goi-y-qua'
cat > 'specs/001-man-hinh-goi-y-qua/plan.md' <<'VIBEBIZ_SEED_4'
# Plan: Màn hình gợi ý quà tặng
VIBEBIZ_SEED_4
mkdir -p 'specs/001-man-hinh-goi-y-qua'
cat > 'specs/001-man-hinh-goi-y-qua/decisions.md' <<'VIBEBIZ_SEED_5'
# Decisions: Màn hình gợi ý quà tặng
VIBEBIZ_SEED_5
mkdir -p 'specs/001-man-hinh-goi-y-qua'
cat > 'specs/001-man-hinh-goi-y-qua/assumptions.md' <<'VIBEBIZ_SEED_6'
# Assumptions: Màn hình gợi ý quà tặng
VIBEBIZ_SEED_6
mkdir -p 'specs/001-man-hinh-goi-y-qua'
cat > 'specs/001-man-hinh-goi-y-qua/open-questions.md' <<'VIBEBIZ_SEED_7'
# Open questions: Màn hình gợi ý quà tặng
VIBEBIZ_SEED_7
mkdir -p 'specs/001-man-hinh-goi-y-qua'
cat > 'specs/001-man-hinh-goi-y-qua/glossary.md' <<'VIBEBIZ_SEED_8'
# Glossary: Màn hình gợi ý quà tặng
VIBEBIZ_SEED_8
mkdir -p 'specs/001-man-hinh-goi-y-qua/checklists'
cat > 'specs/001-man-hinh-goi-y-qua/checklists/board.md' <<'VIBEBIZ_SEED_9'
# Definition of Ready: board
VIBEBIZ_SEED_9
mkdir -p 'specs/001-man-hinh-goi-y-qua/checklists'
cat > 'specs/001-man-hinh-goi-y-qua/checklists/tech.md' <<'VIBEBIZ_SEED_10'
# Definition of Ready: tech
VIBEBIZ_SEED_10
mkdir -p 'specs/001-man-hinh-goi-y-qua/diagrams' 'specs/001-man-hinh-goi-y-qua/exports'
: > 'specs/001-man-hinh-goi-y-qua/diagrams/.keep'
: > 'specs/001-man-hinh-goi-y-qua/exports/.keep'
