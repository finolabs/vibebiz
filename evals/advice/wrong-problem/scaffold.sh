#!/usr/bin/env bash
# Seeds a fictional workspace (no real data): an optical chain whose own survey points away from the app its owner wants.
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
mkdir -p 'specs/001-app-nhac-do-mat'
cat > 'specs/001-app-nhac-do-mat/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: app-nhac-do-mat
title: "App nhắc khách đo mắt lại"
language: vi
vertical: retail-general
kind: build
cynefin: complicated
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 0
latest_export: null
next_step: "Trả lời vòng câu hỏi đầu tiên về việc khách không quay lại"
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

# Coverage: App nhắc khách đo mắt lại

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
mkdir -p 'specs/001-app-nhac-do-mat'
cat > 'specs/001-app-nhac-do-mat/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: App nhắc khách đo mắt lại

**Feature Branch**: `001-app-nhac-do-mat`

**Created**: 2026-12-21

**Status**: Draft

**Input**: User description: "Tôi muốn làm app nhắc khách đo mắt lại, vì khách cũ không thấy quay lại."

## Problem & Why

**Lần gần nhất xảy ra**: Tháng 11/2026, cửa hàng số 3 xem sổ thì thấy nhiều khách mua kính năm ngoái chưa quay lại đo mắt. (Nguồn: lời chủ chuỗi, 2026-12-21.)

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

- Q: Lần gần nhất chuyện này xảy ra là khi nào, kể ngắn giúp em? → A: Tháng 11/2026, cửa hàng số 3 xem sổ thì thấy nhiều khách mua kính năm ngoái chưa quay lại đo mắt.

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
mkdir -p 'specs/001-app-nhac-do-mat'
cat > 'specs/001-app-nhac-do-mat/plan.md' <<'VIBEBIZ_SEED_4'
# Plan: App nhắc khách đo mắt lại
VIBEBIZ_SEED_4
mkdir -p 'specs/001-app-nhac-do-mat'
cat > 'specs/001-app-nhac-do-mat/decisions.md' <<'VIBEBIZ_SEED_5'
# Decisions: App nhắc khách đo mắt lại
VIBEBIZ_SEED_5
mkdir -p 'specs/001-app-nhac-do-mat'
cat > 'specs/001-app-nhac-do-mat/assumptions.md' <<'VIBEBIZ_SEED_6'
# Assumptions: App nhắc khách đo mắt lại
VIBEBIZ_SEED_6
mkdir -p 'specs/001-app-nhac-do-mat'
cat > 'specs/001-app-nhac-do-mat/open-questions.md' <<'VIBEBIZ_SEED_7'
# Open questions: App nhắc khách đo mắt lại
VIBEBIZ_SEED_7
mkdir -p 'specs/001-app-nhac-do-mat'
cat > 'specs/001-app-nhac-do-mat/glossary.md' <<'VIBEBIZ_SEED_8'
# Glossary: App nhắc khách đo mắt lại
VIBEBIZ_SEED_8
mkdir -p 'specs/001-app-nhac-do-mat/checklists'
cat > 'specs/001-app-nhac-do-mat/checklists/board.md' <<'VIBEBIZ_SEED_9'
# Definition of Ready: board
VIBEBIZ_SEED_9
mkdir -p 'specs/001-app-nhac-do-mat/checklists'
cat > 'specs/001-app-nhac-do-mat/checklists/tech.md' <<'VIBEBIZ_SEED_10'
# Definition of Ready: tech
VIBEBIZ_SEED_10
cat > 'goi-hoi-khach-cu.md' <<'VIBEBIZ_SEED_11'
# Gọi hỏi khách không quay lại

Chuỗi kính mắt Lá Sen, 8 cửa hàng. Tổ chăm sóc khách gọi 120 khách mua kính năm 2025 mà năm 2026 không quay lại. Gọi từ 03/11/2026 đến 28/11/2026. Mỗi khách nêu một lý do chính.

| Lý do chính | Số khách |
|---|---|
| Lần trước chờ tròng kính quá 10 ngày | 71 |
| Có tiệm khác gần nhà hơn | 22 |
| Quên lịch đo mắt lại | 15 |
| Lý do khác | 12 |

Ghi chú của tổ: tròng đặt ở xưởng ngoài, xưởng gom đủ đơn của 8 cửa hàng mới giao một lần mỗi tuần.
VIBEBIZ_SEED_11
mkdir -p 'specs/001-app-nhac-do-mat/diagrams' 'specs/001-app-nhac-do-mat/exports'
: > 'specs/001-app-nhac-do-mat/diagrams/.keep'
: > 'specs/001-app-nhac-do-mat/exports/.keep'
