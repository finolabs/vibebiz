#!/usr/bin/env bash
set -euo pipefail
mkdir -p specs
cat > constitution.md <<'RULES'
---
status: set
priorities: []
vertical: retail
updated: "2026-12-17"
---

# Ground rules
RULES
cat > index.html <<'INDEX'
<!doctype html><html><head><meta charset="utf-8"><title>vibebiz</title></head><body><script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-12-17","ground_rules_status":"set"},"ideas":[],"examples":[]}</script></body></html>
INDEX
