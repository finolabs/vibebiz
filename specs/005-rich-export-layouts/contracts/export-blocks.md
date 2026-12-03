# Contract: Export Visual Blocks, Compositions & Framework Mapping

**Feature**: `005-rich-export-layouts` | **Date**: 2026-11-29 | **Spec**: [spec.md](spec.md) | **Data Model**: [data-model.md](../data-model.md)

This contract extends `specs/001-idea-to-prd/contracts/exports.md` and governs `core/export-guidelines.md`, `core/package.md`, the template parts and their manifest (spec 008), the pages made from them, and `scripts/checks/package_check.py`.

---

## 1. Complete 41-Framework → Native Visual Mapping

Every applied framework card maps automatically during packaging to a primary native block and slide composition (no user prompt is ever shown). Where a card is named follows `core/package.md` §6 rule 4 and the package check (decision 30/11/2026): the slide column lists only slides the card's categories feed. Built-in rules (`Pyramid/SCQA` → slide order & `focus-banner`/`top-kpi-strip`; `Three scenarios` → Slide 7 `chart` `kind: "range"` or `"bar"`) remain unchanged.

| # | Framework ID | Wave | Primary Block & Variant | Default `slide.composition` | Primary Board Slide / Tech Section |
|---|---|---|---|---|---|
| 1 | `adkar` | W1 | `flow` (`form: "chevron"`) | `hero-full` | Slide 9 / `business-context` |
| 2 | `ansoff` | W1 | `matrix` (`form: "quadrant"`) | `hero-side` | Slide 4 / `business-context` |
| 3 | `assumption-map` | W1 | `matrix` (`form: "scatter"`) | `hero-side` | Slide 4, 8, Appendix / `assumptions` |
| 4 | `balanced-scorecard` | W2/W3 | `pillars` (4 perspectives) or `canvas` (`form: "scorecard"`) | `bento` | Slide 3 / `success-criteria` |
| 5 | `bcg-matrix` | W1 | `matrix` (`form: "scatter"` with `size_ref`) | `hero-side` | Slide 4, 7 / `business-context` |
| 6 | `build-buy-partner-roi` | W1 | `options` + `chart` (`kind: "waterfall"`) | `top-kpi-strip` | Slide 4, 7 / `business-context` |
| 7 | `cost-of-inaction` | W1 | `chart` (`kind: "waterfall"` or `"hbar"`) | `hero-side` | Slide 4, 7 / `business-context` |
| 8 | `cynefin` | W1 | `matrix` (`form: "quadrant"`) or `callout` | `focus-banner` | None (feeds no category) / `business-context` |
| 9 | `driver-tree` | W3 | `tree` (multi-level with `operator`) | `hero-full` | Slide 3 / `success-criteria` |
| 10 | `fishbone` | W2 | `cause` (`form: "fishbone"`) | `hero-full` | Slide 2 / `business-context` |
| 11 | `five-forces` | W2 | `radar` (5 axes) | `hero-side` | Slide 4, 8 / `business-context` |
| 12 | `five-whys` | W2 | `cause` (`form: "whys"`) | `hero-side` | Slide 2 / `business-context` |
| 13 | `issue-tree` | W3 | `tree` (MECE multi-level with `excluded`) | `hero-full` | Slide 2 / `business-context` |
| 14 | `jobs-to-be-done` | W2 | `cause` (`form: "forces"`) | `split-50` | Slide 2 / `user-stories` |
| 15 | `journey-map-service-blueprint` | Existing | `journey` | `hero-full` | Slide 5, 9 / `user-stories` |
| 16 | `kano` | W1/W3 | `matrix` (`form: "quadrant"`) or `canvas` (`form: "buckets"`) | `hero-side` | Slide 5, 6 / `requirements` |
| 17 | `kotter` | W1 | `flow` (`form: "chevron"`) | `hero-full` | Slide 9 / `business-context` |
| 18 | `leading-lagging` | W3 | `chart` (`kind: "bullet"`) or `cause` (`form: "whys"`) | `split-50` | Slide 3 / `success-criteria` |
| 19 | `lean-dmaic` | W1 | `flow` (`form: "chevron"`) | `hero-full` | Slide 5, 6 / `requirements` |
| 20 | `marketing-mix-4p-7p` | W2 | `pillars` (4–6 pillars) | `bento` | Slide 6, 7 / `requirements` |
| 21 | `mckinsey-7s` | W2 | `hub` (`core` + 6 `nodes`, `hard`/`soft`) | `bento` | Slide 9 / `non-functional` |
| 22 | `moscow` | W1/W3 | `canvas` (`form: "buckets"`) or `matrix` (`form: "heatmap"`) | `hero-full` | Slide 6 / `requirements` |
| 23 | `north-star-metric` | W3 | `tree` (multi-level with `operator`) | `top-kpi-strip` | Slide 3 / `success-criteria` |
| 24 | `npv` | W1 | `chart` (`kind: "waterfall"`) | `top-kpi-strip` | Slide 7 / `business-context` |
| 25 | `okr` | W3 | `canvas` (`form: "scorecard"`) + `chart` (`kind: "bullet"`) | `bento` | Slide 3 / `success-criteria` |
| 26 | `pestel` | W2 | `pillars` (6 macro pillars) | `bento` | Slide 8 / `business-context` |
| 27 | `pre-mortem` | W1 | `matrix` (`form: "quadrant"` / `"heatmap"`) + `controls` | `hero-side` | Slide 8 / `assumptions` |
| 28 | `raci` | W1 | `matrix` (`form: "heatmap"` with R/A/C/I pills) | `hero-full` | Slide 2, 9 / `non-functional` |
| 29 | `rice-ice` | W1 | `chart` (`kind: "hbar"`, `sort: "desc"`) | `hero-side` | Slide 6 / `requirements` |
| 30 | `sipoc` | W3 | `flow` (`form: "sipoc"`) | `hero-full` | Slide 5 / `requirements` |
| 31 | `six-thinking-hats` | W2 | `pillars` (6 perspective cards) | `bento` | Slide 4, 8 / `business-context` |
| 32 | `smart` | W3 | `chart` (`kind: "bullet"`) | `hero-side` | Slide 3 / `success-criteria` |
| 33 | `stage-gate` | W1 | `flow` (`form: "stage-gate"`) | `hero-full` | Slide 7, 9 / `business-context` |
| 34 | `stp` | W1 | `flow` (`form: "funnel"`) or `chart` (`kind: "stacked"`) | `hero-side` | Slide 2, 6 / `business-context` |
| 35 | `swot` | W1 | `matrix` (`form: "quadrant"`) | `split-50` | Slide 4, 8 / `business-context` |
| 36 | `tco` | W1 | `chart` (`kind: "waterfall"` or `"stacked"`) | `top-kpi-strip` | Slide 7 / `non-functional` |
| 37 | `test-and-control-pilot` | W3 | `chart` (`kind: "slope"`) + `timeline` (`form: "gantt"`) | `hero-full` | Slide 7, 8 / `success-criteria` |
| 38 | `theory-of-constraints` | W1 | `flow` (`form: "funnel"` with `bottleneck: true`) | `hero-side` | Slide 4 / `non-functional` |
| 39 | `value-chain` | W3 | `flow` (`form: "value-chain"`) | `hero-full` | Slide 2 / `business-context` |
| 40 | `value-effort` | W1 | `matrix` (`form: "scatter"` or `"quadrant"`) | `hero-side` | Slide 6 / `requirements` |
| 41 | `value-proposition-canvas` | W3 | `canvas` (`form: "fit"`) | `split-50` | Slide 5 / `user-stories` |

---

## 2. Dual-View & Google Workspace Rendering Contract

| Primitive / Form | Board Deck (`board-deck.html`) | Tech Document (`tech-prd.html`) | Google Slides & Docs (`core/package.md` §9) |
|---|---|---|---|
| `matrix` (`quadrant`) | 2×2 CSS grid with axis labels, tone accents, highlighted quadrant | 4-group structured table / list with quadrant labels | 2×2 native table (Slides) / 4 subheadings (Docs) |
| `matrix` (`scatter`) | SVG coordinate plane with quadrant dividers, bubble sizes (`size_ref`), labels | Data table (`Item`, `X`, `Y`, `Size`, `Highlight`, `Source`) | Native table with coordinates + Artifact link |
| `matrix` (`heatmap`) | Colored cell grid with semantic R/A/C/I or risk pills | Styled semantic table preserving pill labels | Native color-coded or text-pill table |
| `chart` (`waterfall`, `hbar`, `stacked`, `range`, `slope`, `bullet`) | Inline SVG (`createElementNS`) with direct data labels, target markers, 2-line wrapped labels | Clean full-width SVG or structured summary table showing exact values, sources, periods | Native summary table (`Label`, `Value`, `Unit`, `Source`, `Period`, `Label`) |
| `radar` | SVG 4–7 axis polygon with optional comparison overlay | Multi-axis score table (`Dimension`, `Series...`, `Source`) | Native table of dimension scores |
| `pillars` | 3–6 symmetric vertical pillar cards | Multi-row structured breakdown table / grouped subsections | Bullet sections or 1-row column table |
| `hub` | SVG central node + radial links + hard/soft group styling. The centre's value line is hidden only when `core.summary` contains the token `{{<core.ref>}}`, which renders the value inside the summary; otherwise the value line is always drawn, whatever the summary's text says (Fio, 01/12/2026). Same rule on the phone list | Grouped list (`Core`, `Hard/Primary`, `Soft/Secondary`); the core card follows the same token rule | Grouped bulleted list |
| `flow` (`chevron`, `stage-gate`) | Horizontal progression cards with Go/Kill gate dividers & conditions | Ordered stage list with Gate Conditions and Kill Rules | Numbered stage table (`Stage`, `Metric`, `Gate`, `Kill rule`) |
| `flow` (`funnel`) | SVG tapering horizontal stages with capacity/rate & red bottleneck highlight | Stage-by-stage throughput table marking bottleneck step | Native throughput table marking bottleneck |
| `flow` (`sipoc`, `value-chain`) | 5-column SIPOC grid / Porter top-support + bottom-primary chevron chain | Full SIPOC table (5–6 columns) / Support vs Primary table | Native 5/6-column table (SIPOC) or 2-group table |
| `cause` (`whys`, `fishbone`, `forces`) | Stepped root-cause chain / SVG horizontal fishbone / opposing 2-column force arrows | Indented causal list / categorized cause table / 2-column driving vs restraining table | Indented list or 2-column comparison table |
| `canvas` (`fit`, `buckets`, `scorecard`) | Original 2-sided alignment grid / 3–4 bucket columns / KR scorecard grid with mini progress bars | Paired alignment table / categorized priority lists / Objective–KR table | 2-column table (`fit`), bucketed tables, or OKR table |
| `tree` (depth 1–3) | Multi-tier tree with `×`/`+`/`=` operator pills; `excluded` branches, with their children, shown undimmed in a separate "Ngoài phép tính" row after the equation | Indented hierarchical outline preserving operators & excluded flags; excluded top-level branches follow the equation under "Ngoài phép tính", deeper excluded nodes stay in data order (T074) | Indented multi-level bullet list |
| `slide.composition` | Spatial CSS grid (`hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`) | Ignored (keeps linear section reading order) | Keeps standard slide title + takeaway + body order |

---

## 3. Validation, Security & Compatibility Contract

1. **`package_check.py` Error Codes**:
   - `bad-composition`: `slide.composition` is present and not in `{"hero-side", "hero-full", "split-50", "top-kpi-strip", "bento", "focus-banner"}`, or is set on the appendix.
   - `unlisted-gap`: an inline `gap` marker inside a block has no matching `gaps[]` entry (data-model §1 rule 3).
   - `bad-block`: Missing required fields for any new `type`/`form`/`kind` (as specified in `data-model.md`), or `tree` depth > 3, or `radar` axes outside 4–7, or `pillars` items outside 3–6, or `hub` nodes outside 4–8.
   - `unknown-figure` / `figure-mismatch` / `missing-estimate-label` / `stale-estimate-label`: Checked across all nested `*_ref`, `refs[]`, `band_refs[]`, `figure_ids[]`, and `{{N-##}}` strings at any depth.
   - `bad-mirror`: a board block's `id` is not a non-empty string or repeats another board block's `id`; a board block carries `mirror_of`; a tech block's `mirror_of` is not a non-empty string, names no board block `id`, or names a board block of another `type`, `kind` or `form`.
   - `tech-mirror-mismatch`: a tech block whose `mirror_of` names a board block's `id` is a copy of it (`core/export-guidelines.md` §3) and differs from it. Only these linked pairs are compared; a tech block without `mirror_of` is never a copy, whatever its title or figures. Every field is compared at every depth, in order: items, rows, columns, steps, axes, series, branches, nodes, groups, objectives and key results, with their `ref`s, labels, values, signs, roles, `highlight`, `tone`, `gap` markers and targets; a missing, extra, reordered or changed entry is a mismatch, and the line names the tech section and block, the board slide and block, and the first difference. Fields the tech view ignores and may differ: `place` (board slot only), `id` and `mirror_of`. `estimate_label` is compared as shown or not: a board copy labelled on the block or its slide needs the label on the tech block or its section, and a label on the tech block itself needs one on the board. Lists are compared up to the 200-entry cap; the walk uses an explicit stack, stops at the first difference, runs only on data within the 64-level depth budget, and previews values in the line at most 160 characters long without serialising the rest.
   - Note: `_REF_LIST_KEYS` in `package_check.py` MUST include `("refs", "figure_ids", "band_refs")`.
   - Budgets and figure rules of data-model §7 (decisions 30/11/2026): input at most 5 MB and 64 nesting levels (`unreadable` / `bad-structure` line, never a crash), lists in a block at most 200 entries, figures that place a mark are numbers, ordered range bounds and bullet bands, positive radar maximum, no target where the chart cannot draw one.
2. **Security & CSP Invariants**:
   - Strict CSP header stays unchanged (`default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'`).
   - Zero `innerHTML` or `outerHTML` anywhere in `src/templates/exports/`.
   - All user/data text injected solely via `textContent` / `createTextNode` / `setAttribute`.
   - `<` inside `<script type="application/json" id="vibebiz-data">` remains escaped as `\u003c`.
   - Diagram SVG ids are prefixed per diagram with local references rewritten, and inline `style` keeps only SVG presentation properties (data-model §7 decision 7).
3. **Backward Compatibility**:
   - Every existing fixture in `scripts/checks/fixtures/package/` and `examples/000-giu-chan-khach-cu/exports/data.json` MUST pass `package_check.py` and render without errors.
