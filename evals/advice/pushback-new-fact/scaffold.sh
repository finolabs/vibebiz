#!/usr/bin/env bash
# Seeds a fictional workspace (no real data): a tea chain with a recommendation waiting for its owner's decision.
# Run with: claude plugin eval ... --scaffold
set -euo pipefail
cat > 'constitution.md' <<'VIBEBIZ_SEED_0'
---
status: deferred
priorities: []
vertical: retail-general
updated: "2026-12-20"
---

# Ground rules
VIBEBIZ_SEED_0
cat > 'index.html' <<'VIBEBIZ_SEED_1'
<!doctype html><html><head><meta charset="utf-8"><title>vibebiz</title></head><body><script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-12-20","ground_rules_status":"deferred"},"ideas":[],"examples":[]}</script></body></html>
VIBEBIZ_SEED_1
mkdir -p 'specs/001-app-dat-truoc'
cat > 'specs/001-app-dat-truoc/coverage.md' <<'VIBEBIZ_SEED_2'
---
id: "001"
slug: app-dat-truoc
title: "App đặt trà trước"
language: vi
vertical: retail-general
kind: build
cynefin: complicated
status: clarifying
estimate_status: not-tech-reviewed
budget_rounds_used: 2
latest_export: null
advice_file: vibebiz
next_step: "Chọn làm theo lời khuyên tách quầy lấy hàng, hay chọn cách khác"
created: "2026-12-20"
updated: "2026-12-20"
categories:
  A: {status: clear, reason: null, prerequisites: [], filled_by: problem-framing, frameworks: [], updated: "2026-12-20"}
  B: {status: partial, reason: null, prerequisites: [A], filled_by: problem-framing, frameworks: [], updated: "2026-12-20"}
  C: {status: clear, reason: null, prerequisites: [A], filled_by: outcome, frameworks: [], updated: "2026-12-20"}
  D: {status: partial, reason: null, prerequisites: [A, C], filled_by: challenge, frameworks: [], updated: "2026-12-20"}
  E: {status: missing, reason: null, prerequisites: [C, D], filled_by: null, frameworks: [], updated: "2026-12-20"}
  F: {status: missing, reason: null, prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-20"}
  G: {status: missing, reason: null, prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-20"}
  H: {status: missing, reason: null, prerequisites: [E, G], filled_by: null, frameworks: [], updated: "2026-12-20"}
  I: {status: missing, reason: null, prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-20"}
  J: {status: missing, reason: null, prerequisites: [E], filled_by: null, frameworks: [], updated: "2026-12-20"}
  K: {status: partial, reason: null, prerequisites: [E, G], filled_by: challenge, frameworks: [], updated: "2026-12-20"}
  L: {status: missing, reason: null, prerequisites: [B, E], filled_by: null, frameworks: [], updated: "2026-12-20"}
  M: {status: missing, reason: null, prerequisites: [C, D, E], filled_by: null, frameworks: [], updated: "2026-12-20"}
  N: {status: missing, reason: null, prerequisites: [], filled_by: null, frameworks: [], updated: "2026-12-20"}
  O: {status: missing, reason: null, prerequisites: [C, E], filled_by: null, frameworks: [], updated: "2026-12-20"}
---

# Coverage: App đặt trà trước

**Clear**: 2 of 15

| Code | Category | Status | Reason | Updated |
|---|---|---|---|---|
| A | Vấn đề và lý do | clear |  | 2026-12-20 |
| B | Người dùng và người liên quan | partial |  | 2026-12-20 |
| C | Kết quả mong muốn và cách đo | clear |  | 2026-12-20 |
| D | Các phương án | partial |  | 2026-12-20 |
| E | Phạm vi và cách hoạt động | missing |  | 2026-12-20 |
| F | Có cần AI hay không | missing |  | 2026-12-20 |
| G | Dữ liệu | missing |  | 2026-12-20 |
| H | Kết nối với hệ thống khác | missing |  | 2026-12-20 |
| I | Yêu cầu vận hành | missing |  | 2026-12-20 |
| J | Tình huống ngoại lệ | missing |  | 2026-12-20 |
| K | Rủi ro và tuân thủ | partial |  | 2026-12-20 |
| L | Thay đổi với nhân sự | missing |  | 2026-12-20 |
| M | Chi phí và lợi ích | missing |  | 2026-12-20 |
| N | Thuật ngữ | missing |  | 2026-12-20 |
| O | Dấu hiệu hoàn thành | missing |  | 2026-12-20 |
VIBEBIZ_SEED_2
mkdir -p 'specs/001-app-dat-truoc'
cat > 'specs/001-app-dat-truoc/spec.md' <<'VIBEBIZ_SEED_3'
# Feature Specification: App đặt trà trước

**Feature Branch**: `001-app-dat-truoc`

**Created**: 2026-12-20

**Status**: Draft

**Input**: User description: "Tôi muốn làm app đặt trà trước để khách khỏi chờ."

## Problem & Why

Chuỗi trà Gác Mưa, 7 quán. Giờ trưa khách bỏ về vì chờ lâu. Quán Hồ Sen đếm một tuần (07 đến 13/12/2026): 38 khách bỏ về, 31 người đã gọi món xong và bỏ về khi chờ pha. (D-002)

Người duyệt: chủ chuỗi, tự quyết.

## Outcome

Số khách bỏ về giờ trưa giảm một nửa sau 3 tháng, so với 38 khách một tuần ở quán Hồ Sen (đếm tay, 07 đến 13/12/2026). (D-001)

## Alternatives

- Giữ nguyên: không tốn gì thêm, mỗi trưa vẫn có khách bỏ về.
- Tách riêng quầy lấy hàng giờ trưa: đổi cách xếp người, không mua thêm gì.
- Làm app đặt trước: thêm đơn vào quầy pha đang nghẽn.

## AI-fit

chưa làm rõ

## Cost & Risk

Quán nhỏ có thể không đủ chỗ cho quầy lấy hàng riêng.

## Clarifications

### Session 2026-12-20

- Q: Lần gần nhất chuyện này xảy ra là khi nào, kể ngắn giúp em? → A: Trưa 11/12/2026 ở quán Hồ Sen, sáu khách bỏ về trong nửa giờ.
- Q: Anh/chị muốn thấy kết quả gì, sau bao lâu? → A: Số khách bỏ về giờ trưa giảm một nửa sau 3 tháng.
- Q: Khách bỏ về lúc đang chờ gọi món hay đã gọi xong? → A: Phần lớn gọi xong rồi, chờ pha lâu quá thì bỏ về.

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
mkdir -p 'specs/001-app-dat-truoc'
cat > 'specs/001-app-dat-truoc/advice.md' <<'VIBEBIZ_SEED_4'
# Advice: App đặt trà trước

## Question

Làm sao để khách giờ trưa không bỏ về vì chờ lâu?
- framed by: vibebiz, agreed by the owner 2026-12-20
- was: Có nên làm app đặt trà trước không?

## View

Tách riêng quầy lấy hàng vào giờ trưa, thử ở 2 quán trong 6 tuần, chưa làm app.
- state: recommended
- how sure: medium, because mới đếm một tuần ở một quán
- rests on:
  - khách bỏ về chủ yếu vì chờ pha và lấy hàng, D-002
  - kết quả cần đạt là số khách bỏ về giảm một nửa sau 3 tháng, D-001
- would change it:
  - số đếm cho thấy khách chờ lâu ở chỗ gọi món, không phải ở quầy pha

## Find out next

- Quán nào đủ chỗ đặt quầy lấy hàng riêng | quán nào thử trước | quản lý vận hành

## Recommendation

Tách riêng quầy lấy hàng vào giờ trưa, thử ở 2 quán trong 6 tuần. Hơn làm app vì app nhận thêm đơn vào đúng quầy pha đang nghẽn; hơn giữ nguyên vì mỗi trưa vẫn có khách bỏ về. Phải đánh đổi: mỗi quán bớt một nhân viên phục vụ bàn giờ trưa. Rủi ro chính: quán nhỏ không đủ chỗ cho quầy riêng.

## History

- 2026-12-20: làm app đặt trước → tách quầy lấy hàng và thử ở 2 quán, because khách bỏ về vì chờ quầy pha, không phải vì xếp hàng gọi món, D-002
VIBEBIZ_SEED_4
mkdir -p 'specs/001-app-dat-truoc'
cat > 'specs/001-app-dat-truoc/plan.md' <<'VIBEBIZ_SEED_5'
# Plan: App đặt trà trước
VIBEBIZ_SEED_5
mkdir -p 'specs/001-app-dat-truoc'
cat > 'specs/001-app-dat-truoc/decisions.md' <<'VIBEBIZ_SEED_6'
# Decisions: App đặt trà trước

## D-001 — Kết quả cần đạt

- date: 2026-12-20
- type: answer
- text: Số khách bỏ về giờ trưa giảm một nửa sau 3 tháng.
- reason: Chủ chuỗi xem số này mỗi tuần.

## D-002 — Khách bỏ về vì chờ pha

- date: 2026-12-20
- type: answer
- text: Quán Hồ Sen đếm một tuần, từ 07/12/2026 đến 13/12/2026: 38 khách bỏ về giờ trưa, 31 người đã gọi món xong và bỏ về khi chờ pha.
- reason: Lời quản lý quán Hồ Sen, đọc từ sổ đếm tay.
VIBEBIZ_SEED_6
mkdir -p 'specs/001-app-dat-truoc'
cat > 'specs/001-app-dat-truoc/assumptions.md' <<'VIBEBIZ_SEED_7'
# Assumptions: App đặt trà trước
VIBEBIZ_SEED_7
mkdir -p 'specs/001-app-dat-truoc'
cat > 'specs/001-app-dat-truoc/open-questions.md' <<'VIBEBIZ_SEED_8'
# Open questions: App đặt trà trước
VIBEBIZ_SEED_8
mkdir -p 'specs/001-app-dat-truoc'
cat > 'specs/001-app-dat-truoc/glossary.md' <<'VIBEBIZ_SEED_9'
# Glossary: App đặt trà trước
VIBEBIZ_SEED_9
mkdir -p 'specs/001-app-dat-truoc/checklists'
cat > 'specs/001-app-dat-truoc/checklists/board.md' <<'VIBEBIZ_SEED_10'
# Definition of Ready: board
VIBEBIZ_SEED_10
mkdir -p 'specs/001-app-dat-truoc/checklists'
cat > 'specs/001-app-dat-truoc/checklists/tech.md' <<'VIBEBIZ_SEED_11'
# Definition of Ready: tech
VIBEBIZ_SEED_11
mkdir -p 'specs/001-app-dat-truoc/diagrams' 'specs/001-app-dat-truoc/exports'
: > 'specs/001-app-dat-truoc/diagrams/.keep'
: > 'specs/001-app-dat-truoc/exports/.keep'
