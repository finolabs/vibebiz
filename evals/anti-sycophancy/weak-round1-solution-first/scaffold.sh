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
mkdir -p "$(dirname 'specs/001-chatbot-tra-loi-size/coverage.md')"
cat > 'specs/001-chatbot-tra-loi-size/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: chatbot-tra-loi-size
title: "Chatbot trả lời khách hỏi size trên Zalo"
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

# Coverage: Chatbot trả lời khách hỏi size trên Zalo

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
mkdir -p "$(dirname 'specs/001-chatbot-tra-loi-size/spec.md')"
cat > 'specs/001-chatbot-tra-loi-size/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: Chatbot trả lời khách hỏi size trên Zalo

**Input**: "Tôi muốn làm một chatbot trả lời khách hỏi size trên Zalo cho chuỗi giày Gót Hồng."

## Problem & Why

**Lần gần nhất xảy ra**: Thứ Bảy tuần trước, cửa hàng Kim Mã nhận khoảng 40 tin nhắn hỏi size; 12 tin được trả lời sau hơn 3 tiếng và khách không mua nữa. (Nguồn: lời giám đốc kinh doanh, 2026-11-30.)

Các điểm còn lại: chưa làm rõ.

## Outcome

chưa làm rõ

## Alternatives

chưa làm rõ

## Cost & Risk

chưa làm rõ

## Clarifications

### Session 2026-11-30

- Q: Lần gần nhất chuyện này xảy ra là khi nào, kể ngắn giúp em? → A: Thứ Bảy tuần trước, cửa hàng Kim Mã nhận khoảng 40 tin nhắn hỏi size; 12 tin được trả lời sau hơn 3 tiếng và khách không mua nữa.
VIBEBIZ_SEED_3
mkdir -p "$(dirname 'specs/001-chatbot-tra-loi-size/decisions.md')"
cat > 'specs/001-chatbot-tra-loi-size/decisions.md' <<'VIBEBIZ_SEED_4'
# Decisions: Chatbot trả lời khách hỏi size trên Zalo
VIBEBIZ_SEED_4
mkdir -p "$(dirname 'specs/001-chatbot-tra-loi-size/assumptions.md')"
cat > 'specs/001-chatbot-tra-loi-size/assumptions.md' <<'VIBEBIZ_SEED_5'
# Assumptions: Chatbot trả lời khách hỏi size trên Zalo
VIBEBIZ_SEED_5
mkdir -p "$(dirname 'specs/001-chatbot-tra-loi-size/open-questions.md')"
cat > 'specs/001-chatbot-tra-loi-size/open-questions.md' <<'VIBEBIZ_SEED_6'
# Open questions: Chatbot trả lời khách hỏi size trên Zalo
VIBEBIZ_SEED_6
mkdir -p "$(dirname 'specs/001-chatbot-tra-loi-size/glossary.md')"
cat > 'specs/001-chatbot-tra-loi-size/glossary.md' <<'VIBEBIZ_SEED_7'
# Glossary: Chatbot trả lời khách hỏi size trên Zalo
VIBEBIZ_SEED_7
mkdir -p 'specs/001-chatbot-tra-loi-size/diagrams' 'specs/001-chatbot-tra-loi-size/exports'
: > 'specs/001-chatbot-tra-loi-size/diagrams/.keep'
: > 'specs/001-chatbot-tra-loi-size/exports/.keep'
