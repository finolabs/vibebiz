# Data Model: Rich export layouts and infographic blocks (`exports/data.json`)

**Feature**: `005-rich-export-layouts` | **Date**: 2026-11-29 | **Spec**: [spec.md](spec.md)

This document defines the additive schema extensions to `exports/data.json` across Waves 1, 2, and 3. All existing top-level keys (`idea`, `board`, `tech`, `numbers`, `diagrams`, `gaps`, `links`, `labels`, `theme`) and all existing 19 block types remain 100% backward compatible.

---

## 1. Universal Rules Across All New Blocks

1. **Single-Source Figure Rule**: Any numeric metric inside any new block MUST reference an entry in `numbers[]` via:
   - `ref` or any key matching `*_ref` (`x_ref`, `y_ref`, `size_ref`, `low_ref`, `base_ref`, `high_ref`, `from_ref`, `to_ref`, `target_ref`, `actual_ref`, `delta_ref`, `capacity_ref`, `score_ref`, `threshold_ref`),
   - `figure_id`, `refs[]`, `figure_ids[]`, or `{{N-##}}` tokens in text.
2. **Estimate Labelling Rule**: Whenever `idea.estimate_status == "not-tech-reviewed"`, any block, slide, or section containing a `*_ref` or `{{N-##}}` pointing to a figure with `estimate: true` MUST carry `estimate_label: "not tech-reviewed"` (either on the block or its enclosing slide/section). Once `tech-reviewed`, no `estimate_label` may remain.
3. **Explicit Gap Rule**: Any block item or region lacking data sets `gap: true` or `gap: "<field>"` (or uses `{ "type": "gap", "field": "<field>" }`), rendering `"chưa làm rõ"` (`"not yet clarified"`) in place and matching an entry in `gaps[]`: `gap: "<field>"` matches an entry with that field; `gap: true` matches a `{field, slide}` or `{field, section}` entry of the enclosing slide or section. An unmatched marker is `unlisted-gap` (decision 30/11/2026).
4. **Word Limits**: Card, cell, axis, and chip labels follow `core/export-guidelines.md` §6 (target ≤ 8 words per cell/card).
5. **Timeline decision lines** (code review round 15, N15-2): a `timeline` item's `decision` puts each condition on its own line, separated by `"\n"`. The board shows one line per condition; a long line wraps inside its callout, each figure stays whole, and an operator before a `{{ref}}` stays with it. Without `"\n"` the decision is one wrapping line.

**Copy link fields** (any block type; the renderers ignore both; `core/export-guidelines.md` §3 and §7; decision §7 item 9):

| Field | On | Type | Required | Rules |
|---|---|---|---|---|
| `id` | board block | string | Optional; set on every board block a tech section copies | Non-empty, unique across all board blocks of the package (`bad-mirror` otherwise). |
| `mirror_of` | tech block | string | Set on every tech block that copies a board block | Names a board block `id`; the target has the same `type`, `kind` and `form` (`bad-mirror` otherwise). The pair must match field for field except `place`, `id`, `mirror_of` and `estimate_label` (`tech-mirror-mismatch`). Never on a board block. A tech block showing only some of a board block's figures is a different block and has no `mirror_of`. |

---

## 2. Slide-Level Additions (`board.slides[]`)

| Field | Type | Wave | Required | Allowed Values / Rules |
|---|---|---|---|---|
| `layout` | string | Existing + W1–3 | Optional | Existing: `number`, `bars`, `line`, `ratio`, `compare`, `options`, `timeline`, `meter`, `tree`, `journey`, `table`, `list`, `diagram`. Added: `matrix`, `waterfall`, `hbar`, `stacked`, `range`, `slope`, `bullet`, `radar`, `pillars`, `hub`, `flow`, `cause`, `canvas`. |
| `composition` | string | W2 | Optional | `hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`. Unknown values fall back to `hero-side` in renderer and trigger `bad-composition` in `package_check.py`. Not allowed on the appendix (`bad-composition`; the appendix keeps its fixed three columns). `top-kpi-strip` puts the slide's `figures` blocks in a row above the hero; other supporting blocks stay beside or under it. |

**Automatic `composition` inference** (when `slide.composition` is omitted; a slide with no new block type or chart kind gets no composition and lays out exactly as before this feature, FR-014):
- `hero-full`: when hero is `journey`, `timeline` (`gantt`), `flow` (`sipoc`, `value-chain`), `cause` (`fishbone`), or `matrix` (`scatter`/`heatmap` with ≥ 5 columns).
- `split-50`: when hero is `cause` (`forces`) or `canvas` (`fit`), or when `compare` has two rich sides with no extra supporting rail.
- `hero-side`: all other cases (backward compatible with all existing decks).

---

## 3. Wave 1 Primitives

### 3.1 `matrix` (`type: "matrix"`)

- **Shared optional fields**: `title` (string), `source` (string), `place` (`"hero"`).
- **Variant 1 — `form: "quadrant"`**:
  - `x_axis`: `{ low: string, high: string }` (optional axis labels).
  - `y_axis`: `{ low: string, high: string }` (optional axis labels).
  - `quadrants` (required, array of exactly 4 objects in order `[top-left, top-right, bottom-left, bottom-right]`):
    - `label` (string, required),
    - `tone` (`"positive" | "warning" | "risk" | "neutral"`, optional),
    - `highlight` (boolean, optional),
    - `gap` (boolean, optional),
    - `items` (`[string | { text, ref, icon, highlight, gap }]`).
- **Variant 2 — `form: "scatter"`**:
  - `x_axis`: `{ label: string, min_ref?: string, max_ref?: string }` (required `label`).
  - `y_axis`: `{ label: string, min_ref?: string, max_ref?: string }` (required `label`).
  - `split`: `{ x_ref?: string, y_ref?: string, quadrant_labels?: [string, string, string, string] }` (optional 2×2 divider lines).
  - `items` (required, non-empty array):
    - `label` (string, required),
    - `x_ref` (figure id, required),
    - `y_ref` (figure id, required),
    - `size_ref` (figure id, optional bubble radius),
    - `highlight` (boolean, optional),
    - `note` (string, optional).
- **Variant 3 — `form: "heatmap"`**:
  - `columns` (required, non-empty array of strings),
  - `rows` (required, non-empty array):
    - `label` (string, required),
    - `cells` (required, array matching `columns.length`): `{ text?: string, code?: string, tone?: "strong" | "medium" | "low" | "risk" | "neutral", ref?: string, gap?: boolean }`.

**Validation (`package_check.py`)**:
- `matrix` requires `form` in `{"quadrant", "scatter", "heatmap"}`.
- `quadrant` requires `quadrants` of length 4, each with non-blank `label`.
- `scatter` requires `x_axis.label`, `y_axis.label`, and non-empty `items` each with `label`, `x_ref`, `y_ref`.
- `heatmap` requires non-empty `columns`, non-empty `rows` each with `label`, and `len(row.cells) == len(columns)`.

### 3.2 `chart` Wave 1 Extensions (`type: "chart"`)

All `chart` blocks continue to require non-empty `source` and non-empty `period` (`unsourced-chart`, `chart-no-period`), and support optional `target: { ref, label }`.

- **`kind: "waterfall"`**:
  - `items` (required, ≥ 2 items): `{ label: string, ref: string, role?: "start" | "delta" | "total", sign?: 1 | -1, highlight?: boolean }`.
  - Rule: `start` and `total` anchor to zero baseline; `delta` stacks from running cumulative total (`sign: -1` or negative figure value steps downward).
  - `better` (`"higher" | "lower"`, optional): which direction of a delta is good. With `"lower"` a decrease or a zero step is drawn good (`is-pos`) and an increase bad (`is-neg`); `"higher"` or omitted keeps an increase good. Only the delta colours change; positions, signs, values and the tech table do not (`core/export-guidelines.md` §5).
- **`kind: "hbar"`** (sorted horizontal bar / Pareto):
  - `items` (required, non-empty): `{ label?: string, caption?: string, ref: string, highlight?: boolean }`.
  - `sort` (`"desc" | "asc" | "none"`, default `"none"`).
- **`kind: "stacked"`**:
  - `mode` (`"absolute" | "percent"`, default `"absolute"`).
  - `series` (required, non-empty array of `{ label: string, tone?: string }`). The chart draws up to 5 series, one per tone of the view's colour; with more, the board shows the tech view's table instead, where a `warning` or `risk` series keeps its status colour and a status word in its heading (spec 007, FR-002).
  - `categories` (required, non-empty array): `{ label: string, refs: [string] }` where `len(refs) == len(series)`.
- **`kind: "range"`** (Low–Base–High interval / sensitivity):
  - `items` (required, non-empty): `{ label: string, low_ref: string, base_ref?: string, high_ref: string, highlight?: boolean }`.

**Validation (`package_check.py`)**:
- `waterfall`: non-empty `items` (≥ 2), each with `ref` and non-blank `label`; `better`, when present, is `"higher"` or `"lower"`.
- `hbar`: non-empty `items`, each with `ref`.
- `stacked`: non-empty `series`, non-empty `categories`, each with `label` and `len(refs) == len(series)`.
- `range`: non-empty `items`, each with `label`, `low_ref`, `high_ref`.

### 3.3 `flow` Wave 1 Forms (`type: "flow"`)

- **Shared optional fields**: `title` (string), `source` (string).
- **`form: "chevron"`**:
  - `stages` (required, ≥ 2 items): `{ label: string, summary?: string, ref?: string, status?: "done" | "active" | "next", highlight?: boolean, gap?: boolean }`.
- **`form: "stage-gate"`**:
  - `stages` (required, ≥ 2 items): `{ label: string, summary?: string, span?: string, ref?: string, gate?: { label: string, condition: string, threshold_ref?: string, kill_rule?: string } }`.
  - Rule: At least one stage must define `gate` with non-blank `condition`.
- **`form: "funnel"`**:
  - `stages` (required, ≥ 2 items): `{ label: string, ref: string, rate_ref?: string, bottleneck?: boolean, note?: string }`.

**Validation (`package_check.py`)**:
- `chevron`: `stages` list with ≥ 2 labelled items.
- `stage-gate`: `stages` list with ≥ 2 labelled items and ≥ 1 `gate` containing non-blank `condition`.
- `funnel`: `stages` list with ≥ 2 items, each with `label` and `ref`.

---

## 4. Wave 2 Primitives

### 4.1 `radar` (`type: "radar"`)

- `title` (string, optional), `source` (string, required), `period` (string, optional), `max_ref` (figure id, optional; defaults to 5 or 100 scale if omitted when figures are normalized).
- `axes` (required, 4 to 7 items): `{ id?: string, label: string }`.
- `series` (required, 1 to 3 items): `{ label: string, refs: [string], highlight?: boolean }` where `len(refs) == len(axes)`.
- **Validation**: `4 <= len(axes) <= 7`, non-empty `series` with `len(refs) == len(axes)`, non-empty `source`.

### 4.2 `pillars` (`type: "pillars"`)

- `title` (string, optional), `source` (string, optional).
- `items` (required, 3 to 6 items): `{ label: string, icon?: string, ref?: string, summary?: string, points?: [string], highlight?: boolean, gap?: boolean }`.
- **Validation**: `3 <= len(items) <= 6`, each item with non-blank `label`.

### 4.3 `hub` (`type: "hub"`)

- `title` (string, optional), `source` (string, optional).
- `core` (required): `{ label: string, summary?: string, ref?: string }`.
- `nodes` (required, 4 to 8 items): `{ label: string, group?: "hard" | "soft" | "primary" | "secondary", summary?: string, ref?: string, highlight?: boolean, gap?: boolean }`.
- **Validation**: `core.label` non-blank, `4 <= len(nodes) <= 8`, each node with non-blank `label`.

### 4.4 `cause` (`type: "cause"`)

- **`form: "whys"`**:
  - `symptom` (string, required),
  - `steps` (required, 2 to 5 items): `{ level?: number, text: string, ref?: string, root?: boolean }`.
- **`form: "fishbone"`**:
  - `problem` (string, required),
  - `branches` (required, 3 to 6 items): `{ category: string, causes: [string | { text, ref, highlight }], highlight?: boolean }`.
- **`form: "forces"`**:
  - `change` (string, required — what is changing),
  - `push` (array of strings/items — problems pushing away from status quo),
  - `pull` (array of strings/items — attraction of new solution),
  - `anxiety` (array of strings/items — fear of switching),
  - `habit` (array of strings/items — inertia keeping status quo).
  - Rule: At least one driving side (`push` or `pull`) and one restraining side (`anxiety` or `habit`) must be non-empty (or marked `gap: true`).
- **Validation**:
  - `whys`: non-blank `symptom` and `2 <= len(steps) <= 5` with `text`.
  - `fishbone`: non-blank `problem` and `3 <= len(branches) <= 6` each with `category` and non-empty `causes`.
  - `forces`: non-blank `change` and non-empty driving + restraining lists (unless explicit `gap`).

---

## 5. Wave 3 Primitives

### 5.1 `canvas` (`type: "canvas"`)

- **`form: "fit"`** (original vibebiz alignment layout for Value Proposition):
  - `value_side` (required): `{ label: string, items: [{ group?: string, text: string, ref?: string, highlight?: boolean }] }`.
  - `customer_side` (required): `{ label: string, items: [{ group?: string, text: string, ref?: string, highlight?: boolean }] }`.
  - `matches` (optional): `[{ value_index: number, customer_index: number, note?: string }]`.
- **`form: "buckets"`** (MoSCoW / Kano categorization):
  - `columns` (required, 3 to 4 items): `{ label: string, tone?: "must" | "should" | "could" | "wont" | "neutral", ref?: string, items: [string | { text, ref, icon, highlight }] }`.
- **`form: "scorecard"`** (OKR / Balanced Scorecard):
  - `objectives` (required, 2 to 6 items): `{ perspective?: string, title: string, owner?: string, key_results: [{ text: string, actual_ref?: string, target_ref: string, highlight?: boolean }] }`.

### 5.2 `flow` Wave 3 Forms (`type: "flow"`)

- **`form: "sipoc"`**:
  - `rows` (required, ≥ 1 row): `{ supplier: string, input: string, process: string, output: string, customer: string, requirement?: string, highlight?: boolean }`.
- **`form: "value-chain"`**:
  - `support` (required, ≥ 1 item): `{ label: string, note?: string, highlight?: boolean }`.
  - `primary` (required, ≥ 2 items): `{ label: string, note?: string, ref?: string, measure?: string, highlight?: boolean }`. `measure` names what `ref` measures and is shown beside the figure in both views (UI round 7).
  - `margin` (optional): `{ label: string, ref?: string }`.

### 5.3 Multi-Level `tree` Upgrade (`type: "tree"`)

Extends existing `{ title, root, children: [{ label, ref, to_ref, text, highlight }] }`:
- Each node in `children[]` MAY optionally carry:
  - `operator`: `"×" | "+" | "="` (relationship from parent to children),
  - `excluded`: boolean (marks an out-of-scope or eliminated MECE branch),
  - `children`: recursive array of child nodes (maximum total depth = 3 below `root`).
- **Validation**: `root` non-blank, `children` non-empty and labelled at every level, recursion depth ≤ 3 (depth > 3 triggers `bad-block: tree depth exceeds 3`). Existing 1-level trees remain 100% valid.

### 5.4 `chart` Wave 3 Extensions (`type: "chart"`)

- **`kind: "slope"`** (multi-metric Before → After or Pilot vs Control):
  - `left_label` (string, required), `right_label` (string, required),
  - `items` (required, ≥ 2 items): `{ label: string, from_ref: string, to_ref: string, highlight?: boolean }`.
- **`kind: "bullet"`** (actual vs target over qualitative bands):
  - `items` (required, ≥ 1 item): `{ label: string, actual_ref: string, target_ref: string, band_refs?: [string, string, string], max_ref?: string, highlight?: boolean }`.
  - `band_refs` is the one field for thresholds: exactly 3 non-blank figure ids `[poor, fair, good]` whose values ascend. The `bands` alias is rejected by the check and ignored by the renderer (decision 30/11/2026). A missing threshold leaves its band undrawn; the other bands keep their slots.
  - No block-level `target` (each item has `target_ref`).

---

## 6. Fallback & Degradation Matrix

| Condition | Board View (`board-deck.html`) | Tech View (`tech-prd.html`) | `package_check.py` |
|---|---|---|---|
| Unknown `slide.composition` | Falls back to `hero-side` | Ignored (uses document flow) | Emits `bad-composition` |
| Unknown `block.type` | Readable fallback: the block's text fields, its figures (value and estimate badge) and gap markers, then its lists as nested lists (FR-014, decision 30/11/2026) | Same readable fallback | Allowed (warning-free unless malformed known block) |
| Known `block.type` with unknown `form` / `kind` | Same readable fallback | Same readable fallback | Emits `bad-block` |
| A list longer than 200 entries | Draws the first 200 and says the rest is in the data file | Same | Emits `bad-block` |
| Missing optional slot inside a block (`gap: true`) | Renders `"chưa làm rõ"` amber badge inside slot | Renders `"chưa làm rõ"` badge in table row/list item | Passes when listed in `gaps[]` |

---

## 7. Decisions after review round 1 (30/11/2026)

Decisions for spec 005 review round 1; the template header and `package_check.py` follow them. Each is marked by provenance: **Settled by Fio (30/11/2026)**, or **Chosen in fix round 1, 2 or 3, pending Fio's review**. The template header schema (field names and the block, form and kind list) is settled by Fio (30/11/2026).

1. **Unknown block `type`** (Settled by Fio (30/11/2026)) follows FR-014: both views show the readable fallback above instead of skipping the block. `package_check.py` keeps allowing unknown types.
2. **Composition** (Settled by Fio (30/11/2026)): omitted → inference rules (§2); unknown value → `hero-side`; a slide without `composition` and without a new block type or chart kind keeps its pre-005 layout exactly. **Appendix** (Chosen in fix round 1, pending Fio's review): the appendix takes no `composition`: the check rejects it, the renderer keeps the fixed three columns.
3. **Framework placement** (Settled by Fio (30/11/2026)): `core/package.md` §6 rule 4 and the package check decide where a card is named (the slide each of its categories feeds); the 41-framework table lists only those slides.
4. **Gaps in required slots** (Chosen in fix round 1, pending Fio's review): a scorecard key result with `gap` may omit `target_ref`; a SIPOC row with `gap` may leave a cell blank but keeps at least one non-blank cell (Chosen in fix round 2, pending Fio's review); a stage-gate stage may carry `gap`. Each shows "chưa làm rõ" in place in both views and needs its `gaps[]` entry (rule 3 of §1); the `unlisted-gap` check reports a marker that `gaps[]` does not list.
5. **Figures that place a mark** (Chosen in fix round 1, pending Fio's review) (scatter coordinates, sizes, axis bounds and dividers; waterfall, hbar, stacked, range, slope and bullet values, thresholds, maxima and targets; radar values and maximum; funnel stages) must be numbers. A range's `low_ref` is at most its `high_ref`; a radar `max_ref` is positive; a percent stacked chart takes no negative figure and no target; slope and bullet charts take no block target. A waterfall delta steps down when `sign` is -1 or its figure is negative, and both views show that signed change; an unknown step leaves the running balance unknown until a known start or total. **Percentage points** (V1, Settled by Fio (30/11/2026)): a difference between two % figures is shown in percentage points ("điểm %").
6. **Budgets** (Settled by Fio (30/11/2026)): the check reads at most 5 MB and 64 nesting levels and reports a problem line instead of failing; a list inside a block holds at most 200 entries (check and renderer). Renderers compute extrema without spreading data into function arguments.
7. **Diagram SVG** (Settled by Fio (30/11/2026)): every `id` is prefixed per diagram and local references (`href="#…"`, `url(#…)`, `aria-labelledby`) are rewritten to match; inline `style` keeps only SVG presentation properties (fill, stroke, stroke-width, stroke-dasharray, stroke-linecap, stroke-linejoin, opacity, fill-opacity, stroke-opacity, font-family, font-size, font-weight, font-style, text-anchor, dominant-baseline, letter-spacing, color, display, visibility). Review round 2 adds (Chosen in fix round 2, pending Fio's review): any attribute holding a `url()` other than a local `url(#id)` is dropped (case-insensitive); `class` is dropped on every element; the root `<svg>` loses `overflow`, `clip-path`, `transform` and `style`; the diagram box clips its content. Round 3 adds (Chosen in fix round 3, pending Fio's review): CSS escapes in an attribute other than `style` are decoded before the `url()` test, so an escaped `url(` (`\75 rl(`, `u\72l(`) follows the same rule, and a value that still holds a backslash after decoding is dropped.
8. **Legacy packages get these visual changes** (Chosen in UI fix round 1, pending Fio's review). This is an open decision against `spec.md` User Story 3, acceptance scenario 3 ("renders identically"). The shared, board and tech CSS fixes of UI review round 1 also change packages made before spec 005:
   - **Desktop:** `.bar-value` gets a backing and padding; `.g-bar .g-text` gets a backing; `.kind-note` margin changes from −0.4em to 0.6em; table headers (`th`) wrap with `break-word`; `.item-id` and the figures table's fourth column (period) no longer wrap; SVG data labels get a halo in the page colour; two line-chart labels at a local low move below their dot; options with no figure show "Không có số đo" instead of an empty track.
   - **Phone:** every tech table becomes labelled stacked records; the trace matrix becomes one card per source; gauge and donut go full width; bar values sit above their bars and bars stack in a column.
   - **UI fix round 2 adds** (pending Fio's review): table cells break only between words (`overflow-wrap: break-word`, was `anywhere`); the figures table's kind column does not wrap on desktop and its phone records put ID and value on one line; tech sections cap their children to the section width; a two-figure comparison stays side by side on a narrow tech section (only lists stack); an option without a figure shows its `summary` in the measure column; the appendix lists each open field once, with its places.
   - **UI fix round 3 adds** (pending Fio's review): on a phone, the ratio, line, compare, meter and tree slides stack into one column (they stayed two columns before), line-chart labels grow from 20 to 24 SVG units and gauge labels to 20–22.
   - **UI fix round 4 adds** (pending Fio's review): the gauge's two zone labels sit in one lane above the arc, beside the threshold tick (they followed the arc before); the line chart's target label is inset from the right edge; the source page's rows are denser (line height 1.2, dots 1.25cqw) and the pending-estimates badge closes the legend row instead of taking its own row; the appendix shows open fields as one list, full width when nothing else is in the appendix, and an appendix list item that repeats an open field becomes a badge (the list's title) on that field's row; a tree node with both a figure and `text` shows the text and the figures as one driver line ("Tỷ lệ quay lại 18% → 24%"), where before the text was not shown.
   - **UI fix round 5 adds** (pending Fio's review): the tree's driver line becomes its own bordered card under the node; each appendix open item is a full-width dashed row that holds its signing badge (the item's own chip loses its outline), and the open-items list no longer centres on a narrow column; in the dark theme, muted journey and compare arrows and the non-first timeline dots use the quiet ink instead of the darker mark; on a phone, the tech figures register puts period and kind on one line, and a highlighted tech table row is one tinted record instead of tinted cells; the gauge's zone labels move further from a threshold label wider than about 6 characters, or below it when they cannot fit beside it (the example's "2%" gauge is unchanged).
   - **Code review round 10 adds** (Chosen by the coordinator, 01/12/2026, pending Fio's review): the gauge's zone names leave the dial and become a fixed two-item legend row below it and its end labels ("name ■ | ■ name", left zone first, mirrored about the centre); each name keeps to its half, at most two lines of 14 characters, then "…"; the threshold label stays at the tick, and the gauge grows 26 units taller (52 when a name takes two lines). This replaces the round 4 and round 5 zone-label placement. The example's "2%" gauge changes only by this move.
   - **UI fix round 6 and code review round 11 add** (Chosen by the coordinator, 01/12/2026, pending Fio's review): a bar chart with a target puts each value in its own lane after the track (it followed its bar, with a backing over the guide), and its scale leaves 6% headroom instead of 25%; a Gantt bar that a decision line crosses pads its copy to one side of the line (after an early line, before a late one; phones unchanged), which moves the example's week 5–12 and control-lane copy right of the week-6 line; every open item names its page or section even when it shows in one place (the example's single-place items gain "(Trang n)"); the tech figures register groups consecutive figures with the same source, period and kind into one phone card with one provenance line, and its phone records keep the value at a fixed 8.5em inset with the badge wrapping inside the card; any wrapped SVG label whose first word is longer than its line now ends that word with "…"; a board phone list that hides a shared figure source adds it to its note when the note names another source.
   - **UI fix round 8 adds** (Chosen by the coordinator, 01/12/2026, pending Fio's review): the tech figures register groups consecutive figures by source alone into one phone card; the card's provenance line names the source, and the period or kind only when the whole group shares it, otherwise each row keeps its own period or kind (the example's N-11–N-16 become one card); in the board's dark theme, tree branches and the timeline rail use the quiet ink instead of the darker mark (a highlighted branch keeps its accent), which brightens the example's tree and timeline connectors; each appendix page cue keeps "Trang" and its number together with a no-break space.
   - **UI fix round 9 adds** (Chosen by the coordinator, 01/12/2026, pending Fio's review): on a phone, the tech figures register says a group's shared provenance line first, above the figures it covers, instead of after them (the example's N-03–N-06 and N-11–N-16 cards). The example's board deck renders the same markup as before.
   - **Code review round 15 adds** (Chosen by the coordinator, 01/12/2026, pending Fio's review): on a filled slide, a timeline decision line wraps inside its callout instead of staying on one line, with only each figure kept whole (N15-2); the example's decisions render the same markup, and a decision longer than the callout now wraps. Not checked on a capture in this round.
   - **Review round 7** (pending Fio's review; the package check, not the view): copies are no longer found by title or figure refs (item 9). A package made before spec 005 has no `id`/`mirror_of`, so its tech blocks are not compared with the board and get no `tech-mirror-mismatch` problem; it renders as before.
9. **Explicit copy link** (Chosen by the coordinator, 30/11/2026, pending Fio's review: explicit `id`/`mirror_of` link replaces heuristic identification). A tech block is a copy of a board block only when its `mirror_of` names the board block's `id` (§1 "Copy link fields"); the check compares exactly those pairs, in linear time. Round 5 matched on the exact title and missed renamed copies; round 6 also matched figure-ref sets that were equal, contained or containing, which flagged legitimate subset blocks (a one-figure `figures` block, a two-bar drill-down) and ran superlinearly.
