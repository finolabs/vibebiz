# Quickstart Validation Guide: Rich export layouts and infographic blocks

**Feature**: `005-rich-export-layouts` | **Date**: 2026-11-29 | **Plan**: [plan.md](plan.md)

Use this guide after each implementation wave (Wave 1, Wave 2, Wave 3) to verify template build integrity, schema validation, backward compatibility, visual legibility, and plugin packaging.

---

## 1. Template Assembly & Drift Check

Rebuild `templates/exports/board-deck.html` and `templates/exports/tech-prd.html` from `src/templates/exports/`, then verify zero drift:

```bash
python3 scripts/build_templates.py
python3 -m unittest discover -s scripts/checks -p 'test_templates.py' -v
```

**Expected outcome**: Both commands exit `0`; `test_templates.py` confirms compiled HTML files match `src/templates/exports/` byte-for-byte, retain exact CSP headers, contain zero `innerHTML`/`outerHTML`, and keep `vibebiz-data` JSON blocks `\u003c`-escaped.

---

## 2. Structural & Regression Checks (`package_check.py`)

Run the package validator unit suite and validate the shipped example:

```bash
python3 -m unittest discover -s scripts/checks -p 'test_package_check.py' -v
python3 scripts/checks/package_check.py examples/000-giu-chan-khach-cu
```

**Expected outcome**:
- Every existing fixture passes with zero regressions.
- New positive fixtures for Wave 1 (`matrix`, `waterfall`/`hbar`/`stacked`/`range`, `chevron`/`stage-gate`/`funnel`), Wave 2 (`radar`/`pillars`/`hub`, `whys`/`fishbone`/`forces`, `slide.composition`), and Wave 3 (`fit`/`buckets`/`scorecard`, `sipoc`/`value-chain`, multi-level `tree`, `slope`/`bullet`) exit `0`.
- Seeded negative fixtures fail with expected codes (`bad-block`, `bad-composition`, `missing-estimate-label` on nested `*_ref`, `unknown-figure`, `unsourced-chart`, `chart-no-period`).

---

## 3. Plugin Build & Docs Consistency

Rebuild `.plugin-skills/` and verify plugin packaging and docs checks:

```bash
python3 scripts/build_plugin.py --skills
python3 -m unittest discover -s scripts/checks -p 'test_build.py' -v
python3 -m unittest discover -s scripts/checks -p 'test_docs_map.py' -v
```

**Expected outcome**: `.plugin-skills/` carries the updated `templates/exports/`, `core/export-guidelines.md`, and `core/package.md`, with zero build drift or broken doc references.

---

## 4. Visual & UI Gate Smoke Check (Browser / Headless Chromium)

Embed representative Wave 1–3 fixture data into temporary copies of `board-deck.html` and `tech-prd.html` and inspect using the shared headless Chromium / browser (`ui-review-gate`):

1. **Board Deck (16:9)**:
   - Verify all 9 slides + appendix + trace page render with zero console/CSP errors.
   - Confirm consecutive slides use varied `slide.composition` layouts (`top-kpi-strip`, `hero-side`, `hero-full`, `split-50`, `bento`, `focus-banner`).
   - Check light mode, dark mode (`prefers-color-scheme: dark`), custom `--brand-*` theme override, and 16:9 landscape print preview for overlapping Vietnamese labels or clipped SVG text.
   - Verify unreviewed estimates show `"chưa qua kỹ thuật thẩm định"` and missing slots show `"chưa làm rõ"`.
2. **Tech Document**:
   - Confirm every new visual block renders as scannable tables/lists with sticky section navigation intact and exact figure parity against `numbers[]`.
3. **Fallback Resilience**:
   - Load a fixture containing an unknown `slide.composition` and an unknown `block.form` / `kind` and verify clean fallback rendering with zero uncaught exceptions.
