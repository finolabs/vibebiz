#!/usr/bin/env bash
# Copies the fictional example (examples/000-giu-chan-khach-cu, packaged 2026-11-12) into the workspace
# as idea 001. Run by hand in an empty folder: bash <repo>/evals/package/<case>/scaffold.sh
set -euo pipefail
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
example="$repo/examples/000-giu-chan-khach-cu"
test -f "$example/exports/data.json"
mkdir -p specs
cp -R "$example" specs/001-giu-chan-khach-cu
sed -i.bak 's/^id: "000"/id: "001"/; s/^slug: .*/slug: giu-chan-khach-cu/' specs/001-giu-chan-khach-cu/coverage.md
rm specs/001-giu-chan-khach-cu/coverage.md.bak
cat > constitution.md <<'VB_SEED_C'
---
status: deferred
priorities: []
vertical: fashion
updated: "2026-11-12"
---

# Ground rules
VB_SEED_C
cat > index.html <<'VB_SEED_I'
<!doctype html><html><head><meta charset="utf-8"><title>vibebiz</title></head><body><script type="application/json" id="vibebiz-data">{"workspace": {"updated": "2026-11-12", "ground_rules_status": "deferred"}, "ideas": [{"id": "001", "title": "Nhắc khách quay lại cửa hàng qua ứng dụng chat", "status": "packaged", "estimate_status": "not-tech-reviewed", "coverage": {"clear": 15, "total": 15}, "next_step": "Gửi bản trình bày cho ban lãnh đạo và báo lại kết quả", "outputs": ["exports/board-deck.html", "exports/tech-prd.html"], "updated": "2026-11-12"}], "examples": []}</script></body></html>
VB_SEED_I
cat >> specs/001-giu-chan-khach-cu/decisions.md <<'VB_SEED_D'

## D-099 — Thêm nhóm khách mua online

- date: 2026-11-20
- type: answer
- text: Chạy thử cả với khách chỉ mua trên website, không riêng khách tại cửa hàng.
- reason: Một phần ba khách quen mua trên website.
VB_SEED_D
