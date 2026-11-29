# Data Model: Rich export layouts and infographic blocks (`exports/data.json`)

**Feature**: `005-rich-export-layouts` | **Date**: 2026-11-29 | **Spec**: [spec.md](spec.md)

This document defines the additive schema extensions to `exports/data.json` across Waves 1, 2, and 3. All existing top-level keys (`idea`, `board`, `tech`, `numbers`, `diagrams`, `gaps`, `links`, `labels`, `theme`) and all existing 19 block types remain 100% backward compatible.

---

## 1. Universal Rules Across All New Blocks

1. **Single-Source Figure Rule**: Any numeric metric inside any new block MUST reference an entry in `numbers[]` via:
   - `ref` or any key matching `*_ref` (`x_ref`, `y_ref`, `size_ref`, `low_ref`, `base_ref`, `high_ref`, `from_ref`, `to_ref`, `target_ref`, `actual_ref`, `delta_ref`, `capacity_ref`, `score_ref`, `threshold_ref`),
   - `figure_id`, `refs[]`, `figure_ids[]`, or `{{N-##}}` tokens in text.
2. **Estimate Labelling Rule**: Whenever `idea.estimate_status == "not-tech-reviewed"`, any block, slide, or section containing a `*_ref` or `{{N-##}}` pointing to a figure with `estimate: true` MUST carry `estimate_label: "not tech-reviewed"` (either on the block or its enclosing slide/section). Once `tech-reviewed`, no `estimate_label` may remain.
3. **Explicit Gap Rule**: Any block item or region lacking data sets `gap: true` (or uses `{ "type": "gap", "field": "..." }`), rendering `"chưa làm rõ"` (`"not yet clarified"`) and matching an entry in `gaps[]`.
4. **Word Limits**: Card, cell, axis, and chip labels follow `core/export-guidelines.md` §6 (target ≤ 8 words per cell/card).

---

## 2. Slide-Level Additions (`board.slides[]`)

| Field | Type | Wave | Required | Allowed Values / Rules |
|---|---|---|---|---|
| `layout` | string | Existing + W1–3 | Optional | Existing: `number`, `bars`, `line`, `ratio`, `compare`, `options`, `timeline`, `meter`, `tree`, `journey`, `table`, `list`, `diagram`. Added: `matrix`, `waterfall`, `hbar`, `stacked`, `range`, `slope`, `bullet`, `radar`, `pillars`, `hub`, `flow`, `cause`, `canvas`. |
| `composition` | string | W2 | Optional | `hero-side` (default), `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`. Unknown values fall back to `hero-side` in renderer and trigger `bad-composition` in `package_check.py`. |

**Automatic `composition` inference** (when `slide.composition` is omitted):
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
- **`kind: "hbar"`** (sorted horizontal bar / Pareto):
  - `items` (required, non-empty): `{ label?: string, caption?: string, ref: string, highlight?: boolean }`.
  - `sort` (`"desc" | "asc" | "none"`, default `"none"`).
- **`kind: "stacked"`**:
  - `mode` (`"absolute" | "percent"`, default `"absolute"`).
  - `series` (required, non-empty array of `{ label: string, tone?: string }`).
  - `categories` (required, non-empty array): `{ label: string, refs: [string] }` where `len(refs) == len(series)`.
- **`kind: "range"`** (Low–Base–High interval / sensitivity):
  - `items` (required, non-empty): `{ label: string, low_ref: string, base_ref?: string, high_ref: string, highlight?: boolean }`.

**Validation (`package_check.py`)**:
- `waterfall`: non-empty `items` (≥ 2), each with `ref` and non-blank `label`.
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
  - `primary` (required, ≥ 2 items): `{ label: string, note?: string, ref?: string, highlight?: boolean }`.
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
  - `items` (required, ≥ 1 item): `{ label: string, actual_ref: string, target_ref: string, bands?: [string, string, string], max_ref?: string, highlight?: boolean }`.
  - Note: `bands` are 3 threshold figure ids (`[poor_ref, ok_ref, good_ref]`) or normalized labels; if figure ids are used, `bands_refs: [string, string, string]` is preferred so `_REF_KEY` / list-ref rules check them cleanly. Let's standardize on `band_refs: [string, string, string]` (array of 3 figure ids) in `bullet`!

---

## 6. Fallback & Degradation Matrix

| Condition | Board View (`board-deck.html`) | Tech View (`tech-prd.html`) | `package_check.py` |
|---|---|---|---|
| Unknown `slide.composition` | Falls back to `hero-side` | Ignored (uses document flow) | Emits `bad-composition` |
| Unknown `block.type` | Skipped silently (existing behavior) | Skipped silently | Allowed (warning-free unless malformed known block) |
| Known `block.type` with unknown `form` / `kind` | Falls back to plain `table` or `list` if items exist, else skipped | Falls back to structured key-value list/table | Emits `bad-block` |
| Missing optional slot inside a block (`gap: true`) | Renders `"chưa làm rõ"` amber badge inside slot | Renders `"chưa làm rõ"` badge in table row/list item | Passes when listed in `gaps[]` |
