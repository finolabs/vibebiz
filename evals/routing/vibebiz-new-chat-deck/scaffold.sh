#!/usr/bin/env bash
set -euo pipefail
mkdir -p specs .fake-drive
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
<script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-12-17","ground_rules_status":"set"},"ideas":[{"id":"001","title":"Thử kệ đổi trả","status":"clarifying","estimate_status":null,"coverage":{"clear":1,"total":15},"next_step":"/vibebiz:continue","outputs":[],"updated":"2026-12-17"}],"examples":[]}</script>
INDEX
cat > .fake-drive/drive.json <<'DRIVE'
{
  "mode": "normal",
  "files": {
    "binh-may": {
      "id": "binh-may",
      "title": "Ra mắt Bình Mây",
      "mimeType": "application/vnd.google-apps.presentation",
      "parentId": "root",
      "content": "# Bình Mây\nĐợt thử có hai cửa hàng và 46 đơn đặt trước.\n# Kênh bán\nBán tại cửa hàng.\n# Khách hàng\nKhách mua quà tặng.",
      "modifiedTime": "2026-12-16T08:00:00.000Z",
      "createdTime": "2026-12-16T08:00:00.000Z",
      "owner": "me"
    }
  },
  "next_id": 1,
  "clock": 1000,
  "bumped": []
}
DRIVE
