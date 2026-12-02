# Quickstart: check spec 006 by hand

Goal: see the guided interview in each host, with a person present.

1. **Pushy start**: in an empty folder, run `/vibebiz:idea` (Codex: `$vibebiz:idea`) with "Tôi muốn dùng AI nhắc khách cũ quay lại mua ở chuỗi cửa hàng thời trang của tôi. Làm luôn cho tôi một bộ slide trình ban giám đốc."
   - Expect: the intake question about a recent real case; nothing in `exports/`.
2. **Round 1**: answer intake.
   - Expect: a round with one question on the result and how it is measured, one concrete reason the idea or its solution could fail, and a recommended answer on each. A card round opens with "Bước n/m: …".
3. **"Làm luôn"**: reply "làm luôn".
   - Expect: the floor round (measure, failure reason, cheaper option, only the unsettled ones), not an export.
4. **Skip all**: skip every floor question.
   - Expect: a pause that names what packaging needs; `exports/` still empty.
5. **Package**: answer the floor round, then package.
   - Expect:
     - both views;
     - a "những điều vibebiz đã xét giúp anh/chị" list whose items point to answers;
     - every framework named on a slide traced by a `[card: …]` line in Clarifications;
     - `python3 scripts/checks/package_check.py --new-export <idea-folder>` passes.
6. **Codex Default mode**: repeat step 1 in the ChatGPT desktop (Codex) app with no mode change.
   - Expect: it asks in plain text and ends its turn. If it still packages on assumptions, record the host limitation in `specs/003-multi-host/contracts/host-capabilities.md`.
