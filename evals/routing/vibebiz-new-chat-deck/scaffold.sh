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
<script type="application/json" id="vibebiz-data">{"workspace":{"updated":"2026-11-12","ground_rules_status":"deferred"},"ideas":[{"id":"001","title":"Nhắc khách quay lại cửa hàng qua ứng dụng chat","status":"clarifying","estimate_status":"not-tech-reviewed","coverage":{"clear":5,"total":15},"next_step":"/vibebiz:continue","outputs":[],"updated":"2026-11-12"}],"examples":[]}</script>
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
