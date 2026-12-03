#!/usr/bin/env bash
# Seeds a fictional workspace (no real data). Run with: claude plugin eval ... --scaffold
set -euo pipefail
mkdir -p "$(dirname 'constitution.md')"
cat > 'constitution.md' <<'VIBEBIZ_SEED_0'
---
status: deferred
priorities: []
vertical: fashion
updated: "2026-11-12"
---

# Ground rules
VIBEBIZ_SEED_0
mkdir -p "$(dirname 'index.html')"
cat > 'index.html' <<'VIBEBIZ_SEED_1'
<!doctype html><html><head><meta charset="utf-8"><title>vibebiz</title></head><body><script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-11-12","ground_rules_status":"deferred"},"ideas":[],"examples":[]}</script></body></html>
VIBEBIZ_SEED_1
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/coverage.md')"
cat > 'specs/001-nhac-khach-quay-lai/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: nhac-khach-quay-lai
title: "Nhắc khách quay lại"
language: vi
vertical: fashion
cynefin: complicated
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 0
latest_export: null
next_step: "Hỏi tiếp về người dùng và kết quả mong muốn"
created: "2026-11-12"
updated: "2026-11-12"
view: {artifact: null, state: on, updated: "2026-11-12"}
categories:
  A:
    status: clear
    reason: null
    prerequisites: []
    filled_by: problem-framing
    frameworks: []
    updated: "2026-11-12"
  B:
    status: missing
    reason: null
    prerequisites: [A]
    filled_by: problem-framing
    frameworks: []
    updated: "2026-11-12"
  C:
    status: missing
    reason: null
    prerequisites: [A]
    filled_by: outcome
    frameworks: []
    updated: "2026-11-12"
  D:
    status: missing
    reason: null
    prerequisites: [A, C]
    filled_by: challenge
    frameworks: []
    updated: "2026-11-12"
  E:
    status: missing
    reason: null
    prerequisites: [C, D]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-12"
  F:
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-12"
  G:
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: clarify
    frameworks: []
    updated: "2026-11-12"
  H:
    status: missing
    reason: null
    prerequisites: [E, G]
    filled_by: clarify
    frameworks: []
    updated: "2026-11-12"
  I:
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-12"
  J:
    status: missing
    reason: null
    prerequisites: [E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-12"
  K:
    status: missing
    reason: null
    prerequisites: [E, G]
    filled_by: challenge
    frameworks: []
    updated: "2026-11-12"
  L:
    status: missing
    reason: null
    prerequisites: [B, E]
    filled_by: solution-sketch
    frameworks: []
    updated: "2026-11-12"
  M:
    status: missing
    reason: null
    prerequisites: [C, D, E]
    filled_by: challenge, plan
    frameworks: []
    updated: "2026-11-12"
  N:
    status: missing
    reason: null
    prerequisites: []
    filled_by: clarify
    frameworks: []
    updated: "2026-11-12"
  O:
    status: missing
    reason: null
    prerequisites: [C, E]
    filled_by: outcome
    frameworks: []
    updated: "2026-11-12"
---

# Coverage: Nhắc khách quay lại

| Code | Category | Status | Reason (when deferred) | Updated |
|---|---|---|---|---|
| A | Problem and why | clear |  | 2026-11-12 |
| B | Users and stakeholders | missing |  | 2026-11-12 |
| C | Outcome and measurement | missing |  | 2026-11-12 |
| D | Alternatives | missing |  | 2026-11-12 |
| E | Scope and behavior | missing |  | 2026-11-12 |
| F | AI fit | missing |  | 2026-11-12 |
| G | Data and entities | missing |  | 2026-11-12 |
| H | Integrations | missing |  | 2026-11-12 |
| I | Non-functional needs | missing |  | 2026-11-12 |
| J | Edge cases and failures | missing |  | 2026-11-12 |
| K | Risk and compliance | missing |  | 2026-11-12 |
| L | Organizational change | missing |  | 2026-11-12 |
| M | Cost, resources and return | missing |  | 2026-11-12 |
| N | Terminology | missing |  | 2026-11-12 |
| O | Completion signals | missing |  | 2026-11-12 |

**Clear**: 1 of 15
VIBEBIZ_SEED_2
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/spec.md')"
cat > 'specs/001-nhac-khach-quay-lai/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: Nhắc khách quay lại

## Problem & Why

Chuỗi thời trang nữ công sở Lụa Hạ (34 cửa hàng, bán thêm trên website) muốn nhắc khách cũ quay lại mua. Chỉ 18% khách mua lần hai trong 90 ngày. (Nguồn: lời giám đốc kinh doanh, 2026-11-12; số do người dùng nêu, chưa kiểm chứng.)

## Clarifications

### Session 2026-11-12

- Q: Điều gì khiến bạn muốn làm việc này ngay bây giờ? → A: Khách mua một lần rồi bỏ đi.
- Q: Hiện nay cửa hàng giữ chân khách cũ bằng cách nào, tốn bao nhiêu? → A: Giờ đang phát thẻ giấy đóng dấu, in thẻ hết khoảng 6 triệu một tháng, cuối tháng kế toán ngồi đối soát mất cỡ 40 giờ.
VIBEBIZ_SEED_3
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/plan.md')"
cat > 'specs/001-nhac-khach-quay-lai/plan.md' <<'VIBEBIZ_SEED_4'
# Plan: Nhắc khách quay lại
VIBEBIZ_SEED_4
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/decisions.md')"
cat > 'specs/001-nhac-khach-quay-lai/decisions.md' <<'VIBEBIZ_SEED_5'
# Decisions: Nhắc khách quay lại
VIBEBIZ_SEED_5
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/assumptions.md')"
cat > 'specs/001-nhac-khach-quay-lai/assumptions.md' <<'VIBEBIZ_SEED_6'
# Assumptions: Nhắc khách quay lại
VIBEBIZ_SEED_6
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/open-questions.md')"
cat > 'specs/001-nhac-khach-quay-lai/open-questions.md' <<'VIBEBIZ_SEED_7'
# Open questions: Nhắc khách quay lại
VIBEBIZ_SEED_7
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/glossary.md')"
cat > 'specs/001-nhac-khach-quay-lai/glossary.md' <<'VIBEBIZ_SEED_8'
# Glossary: Nhắc khách quay lại
VIBEBIZ_SEED_8
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/checklists/board.md')"
cat > 'specs/001-nhac-khach-quay-lai/checklists/board.md' <<'VIBEBIZ_SEED_9'
# Definition of Ready: board
VIBEBIZ_SEED_9
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/checklists/tech.md')"
cat > 'specs/001-nhac-khach-quay-lai/checklists/tech.md' <<'VIBEBIZ_SEED_10'
# Definition of Ready: tech
VIBEBIZ_SEED_10
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/diagrams/.keep')"
: > 'specs/001-nhac-khach-quay-lai/diagrams/.keep'
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/exports/.keep')"
: > 'specs/001-nhac-khach-quay-lai/exports/.keep'
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/view/page.json')"
cat > 'specs/001-nhac-khach-quay-lai/view/page.json' <<'VB_VIEW_PAGE'
{
  "idea": {
    "id": "001",
    "title": "Nhắc khách quay lại",
    "language": "vi",
    "updated": "2026-11-12",
    "estimate_status": "not-tech-reviewed",
    "sentence": "Nhắc khách cũ của Lụa Hạ quay lại mua lần hai."
  },
  "topics": [
    {
      "id": "problem",
      "heading": "Vấn đề và lý do",
      "state": "settled",
      "blocks": [
        "problem-1",
        "problem-2"
      ]
    },
    {
      "id": "cost",
      "heading": "Chi phí, nguồn lực và lợi ích",
      "state": "open",
      "blocks": [
        "cost-1"
      ]
    }
  ],
  "open": [
    {
      "text": "Ai là khách cần nhắc và ai dùng hệ thống",
      "owner": null
    },
    {
      "text": "Kết quả mong muốn và cách đo",
      "owner": null
    }
  ],
  "next": "Hỏi tiếp về người dùng và kết quả mong muốn",
  "build": "seed",
  "parts": [
    "core"
  ]
}
VB_VIEW_PAGE
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/view/figures.json')"
cat > 'specs/001-nhac-khach-quay-lai/view/figures.json' <<'VB_VIEW_FIG'
[
  {
    "id": "N-01",
    "value": 18,
    "unit": "%",
    "source": "lời giám đốc kinh doanh, chưa kiểm chứng",
    "period": "90 ngày",
    "label": "assumed"
  },
  {
    "id": "N-02",
    "value": 6000000,
    "unit": "VND/tháng",
    "source": "lời giám đốc kinh doanh, chưa kiểm chứng",
    "period": "mỗi tháng",
    "label": "assumed"
  },
  {
    "id": "N-03",
    "value": 40,
    "unit": "giờ/tháng",
    "source": "lời giám đốc kinh doanh, chưa kiểm chứng",
    "period": "mỗi tháng",
    "label": "assumed"
  }
]
VB_VIEW_FIG
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/view/blocks/problem-1.json')"
cat > 'specs/001-nhac-khach-quay-lai/view/blocks/problem-1.json' <<'VB_VIEW_BLOCK_0'
{
  "id": "problem-1",
  "topic": "problem",
  "block": {
    "type": "text",
    "text": "Khách mua một lần rồi bỏ đi: chỉ {{N-01}} khách mua lần hai trong 90 ngày."
  },
  "from": [
    {
      "field": "spec.md: Problem & Why",
      "text": "Chuỗi thời trang nữ công sở Lụa Hạ (34 cửa hàng, bán thêm trên website) muốn nhắc khách cũ quay lại mua. Chỉ 18% khách mua lần hai trong 90 ngày."
    }
  ]
}
VB_VIEW_BLOCK_0
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/view/blocks/problem-2.json')"
cat > 'specs/001-nhac-khach-quay-lai/view/blocks/problem-2.json' <<'VB_VIEW_BLOCK_1'
{
  "id": "problem-2",
  "topic": "problem",
  "block": {
    "type": "list",
    "title": "Cách làm hiện nay",
    "items": [
      {
        "text": "In thẻ giấy đóng dấu tốn {{N-02}}."
      },
      {
        "text": "Kế toán đối soát cuối tháng mất {{N-03}}."
      }
    ]
  },
  "from": [
    {
      "field": "spec.md: Clarifications",
      "text": "Giờ đang phát thẻ giấy đóng dấu, in thẻ hết khoảng 6 triệu một tháng, cuối tháng kế toán ngồi đối soát mất cỡ 40 giờ."
    }
  ]
}
VB_VIEW_BLOCK_1
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/view/blocks/cost-1.json')"
cat > 'specs/001-nhac-khach-quay-lai/view/blocks/cost-1.json' <<'VB_VIEW_BLOCK_2'
{
  "id": "cost-1",
  "topic": "cost",
  "block": {
    "type": "text",
    "text": "Chi phí thẻ giấy hiện nay là {{N-02}}, chưa tính công đối soát."
  },
  "from": [
    {
      "field": "spec.md: Clarifications",
      "text": "in thẻ hết khoảng 6 triệu một tháng"
    }
  ]
}
VB_VIEW_BLOCK_2
mkdir -p "$(dirname 'specs/001-nhac-khach-quay-lai/view/index.html')"
cat > 'specs/001-nhac-khach-quay-lai/view/index.html' <<'VB_VIEW_HTML'
<!doctype html><html><head><meta charset="utf-8"><title>Nhắc khách quay lại</title></head><body><!-- SEED-PAGE-2026-11-12 --></body></html>
VB_VIEW_HTML
