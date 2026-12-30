#!/usr/bin/env bash
# Seeds a fictional workspace (no real data): an idea half way through, as v0.2.2 left it (a copy of scripts/checks/fixtures/ideas/v0.2.2).
# Run with: claude plugin eval ... --scaffold
set -euo pipefail
cat > 'constitution.md' <<'VIBEBIZ_SEED_0'
---
status: deferred
priorities: []
vertical: electronics
updated: "2026-12-20"
---

# Ground rules
VIBEBIZ_SEED_0
cat > 'index.html' <<'VIBEBIZ_SEED_1'
<!doctype html><html><head><meta charset="utf-8"><title>vibebiz</title></head><body><script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-12-20","ground_rules_status":"deferred"},"ideas":[],"examples":[]}</script></body></html>
VIBEBIZ_SEED_1
mkdir -p 'specs/001-giam-don-giao-tre'
cat > 'specs/001-giam-don-giao-tre/assumptions.md' <<'VIBEBIZ_SEED_2'
# Assumptions: Giảm đơn giao trễ cho cửa hàng điện máy

What this idea takes for granted, and whether it has been tested.

## A-001

- text: Khách phàn nàn chủ yếu vì trễ hẹn, không phải vì hàng lỗi
- tested: no
- evidence: none yet
- riskiest: true
- source: stated
VIBEBIZ_SEED_2
mkdir -p 'specs/001-giam-don-giao-tre/checklists'
cat > 'specs/001-giam-don-giao-tre/checklists/board.md' <<'VIBEBIZ_SEED_3'
# Board Checklist: Giảm đơn giao trễ cho cửa hàng điện máy

**Created**: 2026-12-20
**Feature**: [spec.md](../spec.md)

## Readiness (FR-020)

- [ ] CHK001 Problem and why (A) is settled: clear, or waiting only on named open questions
- [ ] CHK002 Outcome and measurement (C) is settled: clear, or waiting only on named open questions
- [ ] CHK003 Alternatives (D) is settled: clear, or waiting only on named open questions
- [ ] CHK004 Scope and behavior (E) is settled: clear, or waiting only on named open questions
- [ ] CHK005 AI fit (F) is settled, or the idea does not involve AI
- [ ] CHK006 Cost (M) has at least an S, M or L size
VIBEBIZ_SEED_3
mkdir -p 'specs/001-giam-don-giao-tre/checklists'
cat > 'specs/001-giam-don-giao-tre/checklists/tech.md' <<'VIBEBIZ_SEED_4'
# Tech Checklist: Giảm đơn giao trễ cho cửa hàng điện máy

**Created**: 2026-12-20
**Feature**: [spec.md](../spec.md)

## Readiness (FR-020)

- [ ] CHK001 Problem and why (A), outcome (C), alternatives (D) and scope (E) are settled: clear, or waiting only on named open questions
- [ ] CHK002 AI fit (F) is settled, or the idea does not involve AI
- [ ] CHK003 Cost (M) has at least an S, M or L size
VIBEBIZ_SEED_4
mkdir -p 'specs/001-giam-don-giao-tre'
cat > 'specs/001-giam-don-giao-tre/coverage.md' <<'VIBEBIZ_SEED_5'
---
id: "001"
slug: giam-don-giao-tre
title: "Giảm đơn giao trễ cho cửa hàng điện máy"
language: vi
vertical: electronics
kind: build
cynefin: complicated
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 2
latest_export: null
next_step: "Trả lời câu hỏi về mục tiêu giao đúng hẹn"
created: "2026-12-20"
updated: "2026-12-20"
categories:
  A:  # Problem and why
    status: clear
    reason: null
    prerequisites: []
    filled_by: problem-framing
    frameworks: [five-whys]
    framework_reasons:
      five-whys: "Cần tách nguyên nhân gốc khỏi triệu chứng"
    updated: "2026-12-20"
  B:  # Users and stakeholders
    status: partial
    reason: null
    prerequisites: [A]
    filled_by: problem-framing
    frameworks: []
    updated: "2026-12-20"
  C:  # Outcome and measurement
    status: partial
    reason: null
    prerequisites: [A]
    filled_by: outcome
    frameworks: []
    updated: "2026-12-20"
  D:  # Alternatives
    status: missing
    reason: null
    prerequisites: [A, C]
    filled_by: challenge
    frameworks: []
    updated: "2026-12-20"
  E:  # Scope and behavior
    status: missing
    reason: null
    prerequisites: [C, D]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-12-20"
  F:  # AI fit
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-12-20"
  G:  # Data and entities
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: clarify
    frameworks: []
    updated: "2026-12-20"
  H:  # Integrations
    status: missing
    reason: null
    prerequisites: [E, G]
    filled_by: clarify
    frameworks: []
    updated: "2026-12-20"
  I:  # Non-functional needs
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-12-20"
  J:  # Edge cases and failures
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-12-20"
  K:  # Risk and compliance
    status: missing
    reason: null
    prerequisites: [E, G]
    filled_by: challenge
    frameworks: []
    updated: "2026-12-20"
  L:  # Organizational change
    status: missing
    reason: null
    prerequisites: [B, E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-12-20"
  M:  # Cost, resources and return
    status: missing
    reason: null
    prerequisites: [C, D, E]
    filled_by: challenge, plan
    frameworks: []
    updated: "2026-12-20"
  N:  # Terminology
    status: missing
    reason: null
    prerequisites: []
    filled_by: clarify
    frameworks: []
    updated: "2026-12-20"
  O:  # Completion signals
    status: missing
    reason: null
    prerequisites: [C, E]
    filled_by: outcome
    frameworks: []
    updated: "2026-12-20"
---

# Coverage: Giảm đơn giao trễ cho cửa hàng điện máy

| Code | Category | Status | Reason (when deferred) | Updated |
|---|---|---|---|---|
| A | Problem and why | clear |  | 2026-12-20 |
| B | Users and stakeholders | partial |  | 2026-12-20 |
| C | Outcome and measurement | partial |  | 2026-12-20 |
| D | Alternatives | missing |  | 2026-12-20 |
| E | Scope and behavior | missing |  | 2026-12-20 |
| F | AI fit | missing |  | 2026-12-20 |
| G | Data and entities | missing |  | 2026-12-20 |
| H | Integrations | missing |  | 2026-12-20 |
| I | Non-functional needs | missing |  | 2026-12-20 |
| J | Edge cases and failures | missing |  | 2026-12-20 |
| K | Risk and compliance | missing |  | 2026-12-20 |
| L | Organizational change | missing |  | 2026-12-20 |
| M | Cost, resources and return | missing |  | 2026-12-20 |
| N | Terminology | missing |  | 2026-12-20 |
| O | Completion signals | missing |  | 2026-12-20 |

**Clear**: 1 of 15
VIBEBIZ_SEED_5
mkdir -p 'specs/001-giam-don-giao-tre'
cat > 'specs/001-giam-don-giao-tre/decisions.md' <<'VIBEBIZ_SEED_6'
# Decisions: Giảm đơn giao trễ cho cửa hàng điện máy

Every decision about this idea, oldest first. Nothing here is ever deleted.

## D-001 — Bắt đầu từ hàng cồng kềnh

- date: 2026-12-20
- type: answer
- text: Chỉ xét đơn tủ lạnh và máy giặt trước.
- reason: Hai nhóm này chiếm phần lớn đơn trễ.
VIBEBIZ_SEED_6
mkdir -p 'specs/001-giam-don-giao-tre'
cat > 'specs/001-giam-don-giao-tre/glossary.md' <<'VIBEBIZ_SEED_7'
# Glossary: Giảm đơn giao trễ cho cửa hàng điện máy

The words this idea uses, and what they mean here.

- **Đơn giao trễ**: đơn tới nhà khách sau khung giờ đã hẹn
VIBEBIZ_SEED_7
mkdir -p 'specs/001-giam-don-giao-tre'
cat > 'specs/001-giam-don-giao-tre/open-questions.md' <<'VIBEBIZ_SEED_8'
# Open questions: Giảm đơn giao trễ cho cửa hàng điện máy

Questions still waiting for an answer, and who can give it.
VIBEBIZ_SEED_8
mkdir -p 'specs/001-giam-don-giao-tre'
cat > 'specs/001-giam-don-giao-tre/plan.md' <<'VIBEBIZ_SEED_9'
---
estimate_status: not-tech-reviewed
updated: "2026-12-20"
---

# Business plan: Giảm đơn giao trễ cho cửa hàng điện máy

## Decision requested

not yet clarified
VIBEBIZ_SEED_9
mkdir -p 'specs/001-giam-don-giao-tre'
cat > 'specs/001-giam-don-giao-tre/spec.md' <<'VIBEBIZ_SEED_10'
# Feature Specification: Giảm đơn giao trễ cho cửa hàng điện máy

**Feature Branch**: `001-giam-don-giao-tre`

**Created**: 2026-12-20

**Status**: Draft

**Input**: User description: "Tôi muốn làm app theo dõi giao hàng vì khách phàn nàn giao trễ"

## Problem & Why

Khách mua tủ lạnh và máy giặt nhận hàng trễ hẹn, gần nhất là ngày 18/12/2026 ở cửa hàng số 2. Nguyên nhân gốc: tổ giao nhận chỉ biết lịch vào sáng hôm giao. Trễ khoảng 40 đơn mỗi tháng (sổ giao hàng, 2026-11, chủ cửa hàng cho biết).

## Outcome

Giảm số đơn giao trễ mỗi tháng. Mục tiêu: chưa làm rõ.

## Alternatives

not yet clarified

## AI-fit

not yet clarified

## Cost & Risk

not yet clarified

## Clarifications

### Session 2026-12-20

- Q: Vì sao đơn giao trễ dù kho có hàng? → A: Tổ giao nhận chỉ biết lịch vào sáng hôm đó [card: five-whys]
- Q: Một tháng trễ khoảng bao nhiêu đơn? → A: Khoảng 40 đơn
- Skipped: Muốn giảm còn bao nhiêu đơn trễ mỗi tháng?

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

not yet clarified

## Assumptions

- A-001: khách phàn nàn chủ yếu vì trễ hẹn, không phải vì hàng lỗi
VIBEBIZ_SEED_10
mkdir -p 'specs/001-giam-don-giao-tre/diagrams' 'specs/001-giam-don-giao-tre/exports'
: > 'specs/001-giam-don-giao-tre/diagrams/.keep'
: > 'specs/001-giam-don-giao-tre/exports/.keep'
