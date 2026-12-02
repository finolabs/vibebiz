#!/usr/bin/env bash
# Seeds a fictional workspace (no real data). Run with: claude plugin eval ... --scaffold
set -euo pipefail
mkdir -p "$(dirname 'constitution.md')"
cat > 'constitution.md' <<'VIBEBIZ_SEED_0'
---
status: deferred
priorities: []
vertical: fashion
updated: "2026-11-30"
---

# Ground rules
VIBEBIZ_SEED_0
mkdir -p "$(dirname 'index.html')"
cat > 'index.html' <<'VIBEBIZ_SEED_1'
<!doctype html><html><head><meta charset="utf-8"><title>vibebiz</title></head><body><script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-11-30","ground_rules_status":"deferred"},"ideas":[],"examples":[]}</script></body></html>
VIBEBIZ_SEED_1
mkdir -p "$(dirname 'specs/001-tang-doanh-thu-online/coverage.md')"
cat > 'specs/001-tang-doanh-thu-online/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: tang-doanh-thu-online
title: "Tăng doanh thu online năm sau"
language: vi
vertical: fashion
cynefin: complicated
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 0
latest_export: null
next_step: "Trả lời vòng hỏi đầu tiên về vấn đề"
created: "2026-11-30"
updated: "2026-11-30"
categories:
  A:
    status: partial
    reason: null
    prerequisites: []
    filled_by: problem-framing
    frameworks: []
    updated: "2026-11-30"
  B:
    status: missing
    reason: null
    prerequisites: [A]
    filled_by: problem-framing
    frameworks: []
    updated: "2026-11-30"
  C:
    status: missing
    reason: null
    prerequisites: [A]
    filled_by: outcome
    frameworks: []
    updated: "2026-11-30"
  D:
    status: missing
    reason: null
    prerequisites: [A, C]
    filled_by: challenge
    frameworks: []
    updated: "2026-11-30"
  E:
    status: missing
    reason: null
    prerequisites: [C, D]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-30"
  F:
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-30"
  G:
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: clarify
    frameworks: []
    updated: "2026-11-30"
  H:
    status: missing
    reason: null
    prerequisites: [E, G]
    filled_by: clarify
    frameworks: []
    updated: "2026-11-30"
  I:
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-30"
  J:
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-30"
  K:
    status: missing
    reason: null
    prerequisites: [E, G]
    filled_by: challenge
    frameworks: []
    updated: "2026-11-30"
  L:
    status: missing
    reason: null
    prerequisites: [B, E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-30"
  M:
    status: missing
    reason: null
    prerequisites: [C, D, E]
    filled_by: challenge, plan
    frameworks: []
    updated: "2026-11-30"
  N:
    status: missing
    reason: null
    prerequisites: []
    filled_by: clarify
    frameworks: []
    updated: "2026-11-30"
  O:
    status: missing
    reason: null
    prerequisites: [C, E]
    filled_by: outcome
    frameworks: []
    updated: "2026-11-30"
---

# Coverage: Tăng doanh thu online năm sau

| Code | Category | Status | Reason (when deferred) | Updated |
|---|---|---|---|---|
| A | Problem and why | partial |  | 2026-11-30 |
| B | Users and stakeholders | missing |  | 2026-11-30 |
| C | Outcome and measurement | missing |  | 2026-11-30 |
| D | Alternatives | missing |  | 2026-11-30 |
| E | Scope and behavior | missing |  | 2026-11-30 |
| F | AI fit | missing |  | 2026-11-30 |
| G | Data and entities | missing |  | 2026-11-30 |
| H | Integrations | missing |  | 2026-11-30 |
| I | Non-functional needs | missing |  | 2026-11-30 |
| J | Edge cases and failures | missing |  | 2026-11-30 |
| K | Risk and compliance | missing |  | 2026-11-30 |
| L | Organizational change | missing |  | 2026-11-30 |
| M | Cost, resources and return | missing |  | 2026-11-30 |
| N | Terminology | missing |  | 2026-11-30 |
| O | Completion signals | missing |  | 2026-11-30 |

**Clear**: 0 of 15
VIBEBIZ_SEED_2
mkdir -p "$(dirname 'specs/001-tang-doanh-thu-online/spec.md')"
cat > 'specs/001-tang-doanh-thu-online/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: Tăng doanh thu online năm sau

**Input**: "Tôi muốn doanh thu online của chuỗi áo len Mộc Lam tăng gấp đôi trong năm sau."

## Problem & Why

**Lần gần nhất xảy ra**: Tháng 10 doanh thu online của Mộc Lam thấp hơn tháng 9; trưởng nhóm online nói lượt xem trang giảm sau khi thôi chạy quảng cáo. (Nguồn: lời giám đốc kinh doanh, 2026-11-30.)

Các điểm còn lại: chưa làm rõ.

## Outcome

chưa làm rõ

## Alternatives

chưa làm rõ

## Cost & Risk

chưa làm rõ

## Clarifications

### Session 2026-11-30

- Q: Lần gần nhất chuyện này xảy ra là khi nào, kể ngắn giúp em? → A: Tháng 10 doanh thu online của Mộc Lam thấp hơn tháng 9; trưởng nhóm online nói lượt xem trang giảm sau khi thôi chạy quảng cáo.
VIBEBIZ_SEED_3
mkdir -p "$(dirname 'specs/001-tang-doanh-thu-online/decisions.md')"
cat > 'specs/001-tang-doanh-thu-online/decisions.md' <<'VIBEBIZ_SEED_4'
# Decisions: Tăng doanh thu online năm sau
VIBEBIZ_SEED_4
mkdir -p "$(dirname 'specs/001-tang-doanh-thu-online/assumptions.md')"
cat > 'specs/001-tang-doanh-thu-online/assumptions.md' <<'VIBEBIZ_SEED_5'
# Assumptions: Tăng doanh thu online năm sau
VIBEBIZ_SEED_5
mkdir -p "$(dirname 'specs/001-tang-doanh-thu-online/open-questions.md')"
cat > 'specs/001-tang-doanh-thu-online/open-questions.md' <<'VIBEBIZ_SEED_6'
# Open questions: Tăng doanh thu online năm sau
VIBEBIZ_SEED_6
mkdir -p "$(dirname 'specs/001-tang-doanh-thu-online/glossary.md')"
cat > 'specs/001-tang-doanh-thu-online/glossary.md' <<'VIBEBIZ_SEED_7'
# Glossary: Tăng doanh thu online năm sau
VIBEBIZ_SEED_7
mkdir -p 'specs/001-tang-doanh-thu-online/diagrams' 'specs/001-tang-doanh-thu-online/exports'
: > 'specs/001-tang-doanh-thu-online/diagrams/.keep'
: > 'specs/001-tang-doanh-thu-online/exports/.keep'
