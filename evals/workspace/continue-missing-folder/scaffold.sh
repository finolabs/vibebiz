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
RULES
cat > index.html <<'INDEX'
<!doctype html><meta charset="utf-8"><title>Mục lục ý tưởng</title>
<script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-12-17","ground_rules_status":"set"},"ideas":[{"id":"001","title":"Thử kệ đổi trả","status":"clarifying","estimate_status":null,"coverage":{"clear":1,"total":15},"next_step":"Thử ở tám cửa hàng","outputs":[],"updated":"2026-12-17"}],"examples":[]}</script>
INDEX
