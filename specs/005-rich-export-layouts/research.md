# Research: Rich visual layouts and infographic blocks for board decks and tech documents

**Feature**: `005-rich-export-layouts` | **Date**: 2026-11-29 | **Spec**: [spec.md](spec.md)

This phase resolves all technical design, rendering, validation, and security decisions needed to deliver all three rollout waves cleanly within `vibebiz`'s self-contained, zero-runtime-dependency architecture.

## R1. Shared Template Source & Deterministic Build Assembly

- **Decision**: Extract the duplicated shared styles (`/* ---- Shared styles ---- */`, currently 328 identical lines in both `board-deck.html` and `tech-prd.html`) and shared JavaScript data/formatting/SVG/block rendering primitives into modular development-only source files under `src/templates/exports/`, assembled deterministically into `templates/exports/board-deck.html` and `templates/exports/tech-prd.html` via `scripts/build_templates.py` (Python 3.10+ standard library only). Add a drift check in `scripts/checks/test_templates.py` mirroring `skills_drift` in `scripts/checks/test_build.py`.
- **Rationale**:
  - `board-deck.html` (4,332 lines) and `tech-prd.html` (3,703 lines) already duplicate hundreds of lines of CSS, SVG sanitization, figure formatting, and block rendering utilities. Adding 8 new primitive families across 3 waves without a shared source would double maintenance risk and guarantee drift between views.
  - `src/templates/exports/` and `scripts/build_templates.py` remain purely development-time tools. `scripts/build_plugin.py` continues copying the compiled self-contained `templates/exports/*.html` into `.plugin-skills/*/references/templates/exports/` and `dist/vibebiz.plugin`, preserving Constitution Principle IV (zero runtime scripts or build steps on the user's machine).
- **Alternatives considered**:
  - *Edit both HTML files manually in parallel*: Rejected; high risk of CSS token drift, XSS sanitizer divergence, or missing block handlers in one view.
  - *Load external CSS/JS files at runtime*: Rejected; violates strict CSP (`default-src 'none'`), breaks single-file Claude Artifacts, and breaks local double-click opening in `exports/`. (Partly replaced by spec 008. On 03/12/2026 a private Claude Artifact made of several files was published, rendered and updated in part, so pages hosted that way may load their own files. Pages opened from disk stay one file, for the reason given here.)

## R2. Pure DOM & SVG Rendering Under Strict CSP

- **Decision**: Render all vector charts and connected diagrams (`scatter`, `waterfall`, `hbar`, `stacked`, `range`, `slope`, `bullet`, `radar`, `hub`, `funnel`, `fishbone`, multi-level `tree` connectors) exclusively with `document.createElementNS("http://www.w3.org/2000/svg", ...)` and `textContent` / `setAttribute`. Render structured grid/card primitives (`quadrant`, `heatmap`, `pillars`, `chevron`, `stage-gate`, `whys`, `forces`, `fit`, `buckets`, `scorecard`, `sipoc`, `value-chain`) using semantic HTML elements (`section`, `ul`, `table`, `div`) built via `document.createElement` + `textContent` and styled with CSS Grid/Flexbox. Never use `innerHTML` or `insertAdjacentHTML`.
- **Rationale**:
  - Preserves the existing strict Content Security Policy: `default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'`.
  - Prevents any HTML/script injection from user workspace text or untrusted `data.json` strings, while keeping `\u003c` escaping intact in `<script type="application/json" id="vibebiz-data">`.
- **Alternatives considered**:
  - *Bundle a charting library (Chart.js / D3 / ECharts)*: Rejected; inflates template size beyond practical copy/Artifact limits, adds third-party license/audit surface, and complicates CSP and print sizing.
  - *Use `<canvas>` for charts*: Rejected; bitmap canvas blurs when zoomed or printed to PDF, does not respect CSS custom properties (`--accent`, `--ink`) dynamically across light/dark/print media, and is harder to inspect textually.

## R3. Single-Source Figure & Nested Estimate Validation via `*_ref` Convention

- **Decision**: Require every numeric value inside all 8 new primitives (at any nesting depth) to reference `numbers[]` through `ref`, `figure_id`, `refs`, `figure_ids`, `{{N-##}}` text tokens, or keys matching `_REF_KEY` (`^(?:ref|figure_id|ref_high|[a-z]+(?:_[a-z]+)*_ref)$`), specifically using explicit names such as `x_ref`, `y_ref`, `size_ref`, `low_ref`, `base_ref`, `high_ref`, `from_ref`, `to_ref`, `target_ref`, `actual_ref`, `delta_ref`, `capacity_ref`, `score_ref`, and `threshold_ref`. Extend `_block_problems()` in `scripts/checks/package_check.py` to validate required structural fields for every new `type`/`form`/`kind` and validate `slide.composition` against the allowed enum.
- **Rationale**:
  - Inspection of `scripts/checks/package_check.py` confirms `_refs_in()` already walks arbitrary nested dictionaries and lists recursively, catching unknown figures, mismatched repeated values, and unlabelled `estimate: true` figures inside nested blocks. Standardizing all new numeric links on `*_ref` guarantees 100% validation coverage automatically with zero blind spots.
  - Extending `_block_problems()` ensures malformed blocks (e.g., `waterfall` missing `source`/`period` or `items`, `quadrant` missing `quadrants`, `stage-gate` missing gates, `tree` exceeding depth 3) fail early with deterministic `bad-block:` codes.
- **Alternatives considered**:
  - *Allow raw numbers inside `scatter` coordinates or `radar` scores*: Rejected; violates Constitution Principle III ("Every number... must carry its source, period and measured/assumed label") and invites board-vs-tech number drift.

## R4. Dual-View Parity (`tech-prd.html`) & Google Workspace Export Mapping

- **Decision**:
  - In `tech-prd.html`, add dedicated document-mode renderers for every new primitive so visual diagrams translate into scannable engineering documentation (structured tables with semantic status pills, ordered hierarchical lists, two-column comparison tables, and compact scorecards) rather than cramped 16:9 graphics.
  - In `core/package.md` §9 (Google Slides and Docs), document explicit deterministic mappings for every new block into native Google Slides tables/cards and Google Docs headings/tables/bulleted lists, preserving all `numbers[]` values, units, sources, periods, `chưa làm rõ` gaps, and `chưa qua kỹ thuật thẩm định` labels without needing public image hosting.
- **Rationale**:
  - Engineers reading `tech-prd.html` need full-precision numbers, requirements traceability, and copy-pasteable lists/tables; board members in Google Slides need crisp tables/cards that work privately inside Drive.
- **Alternatives considered**:
  - *Render identical 16:9 SVG charts inside `tech-prd.html`*: Rejected for diagram-heavy shapes (`fishbone`, `radar`, `hub`, `value-chain`) where narrow mobile/split viewports or printed A4 pages benefit more from structured tables alongside key KPI summaries. Simple charts (`hbar`, `waterfall`, `stacked`, `range`, `slope`, `bullet`) still render cleanly in Docs at full column width or alongside a summary table.

## R5. Slide Macro-Compositions (`slide.composition`) & Automatic Inference

- **Decision**: Add optional `slide.composition` on each `board.slides[]` entry supporting six layouts: `hero-side` (default), `hero-full`, `split-50`, `top-kpi-strip`, `bento`, and `focus-banner`. When omitted, `board-deck.html` automatically selects a default composition based on the slide's hero block (`hero-full` for `journey`, `gantt`, `sipoc`, `value-chain`, `fishbone`; `split-50` for `forces`, `fit`; `hero-side` for standard hero+supporting blocks), and falls back to `hero-side` for any unrecognized string.
- **Rationale**:
  - Breaks the visual monotony of 9 consecutive identical slide frames while staying 100% backward compatible with existing `data.json` files that omit `composition`.
  - Preserves the invariant top header (kicker, takeaway `title`, 1-sentence `message`) and bottom footer (`source_fields`, figure sources, `frameworks[]`, overflow notes) on every slide so executive readers never lose orientation.
- **Alternatives considered**:
  - *Require `composition` on every slide*: Rejected; breaks backward compatibility with existing packaged decks and `package_check.py` fixtures.

## R6. Licensing-Safe Original Visual Geometry & Origin Attribution

- **Decision**: Render every third-party framework (particularly Strategyzer's Value Proposition Canvas, which is CC BY-SA) using vibebiz's own original rectangular/card-based two-sided alignment geometry (`canvas` with `form: "fit"`) and plain Vietnamese/English labels, crediting the framework's origin in `frameworks[]` as specified by its card.
- **Rationale**:
  - Complies strictly with `CLAUDE.md` ("Licensing and content hygiene"): describes and visualizes concepts in vibebiz's own words and original layout without copying third-party artwork, circular/square canvas icons, or verbatim copy.
- **Alternatives considered**:
  - *Replicate Strategyzer's trademarked square-and-circle Value Proposition Canvas graphic*: Rejected due to licensing hygiene and readability constraints inside 16:9 slides.

## R7. Vietnamese Typography, Label Wrapping & 16:9 Print Legibility

- **Decision**:
  - Implement a shared SVG multi-line text-wrapping helper in `src/templates/exports/` (splitting on spaces/boundaries to at most 2 lines per axis/node label, adjusting SVG viewBox margins dynamically, and applying clean ellipsis only past hard bounds) alongside CSS `overflow-wrap: anywhere` for HTML cards/cells.
  - Keep all semantic status colors (`--gap-ink`, `--gap-line`, `--est-ink`, `--est-line`, `--bad-ink`, `--risk-ink`, `--risk-soft`, `--risk-line`) fixed outside `--brand-*` theme overrides so warnings remain unmistakable in light mode, dark mode, custom brand themes, and `@media print` 16:9 landscape output.
- **Rationale**:
  - Vietnamese phrases use multi-syllable words with diacritics that frequently collide on rotated bar labels or tight radar/quadrant corners if left un-wrapped.
- **Alternatives considered**:
  - *Rotate axis labels 45° or truncate aggressively*: Rejected; `hbar` eliminates rotated X-axis labels altogether, and a 2-line SVG wrapper preserves full Vietnamese readability.

## R8. Precedence & Coexistence with `diagram-design`

- **Decision**: Preserve `slide.layout` precedence rules:
  - When `slide.diagram` resolves to a rendered SVG from `diagram-design` AND `slide.layout` is `"diagram"` or omitted, the rendered custom SVG takes the hero slot.
  - When `slide.layout` explicitly names a native primitive (`matrix`, `chart`, `flow`, `radar`, `pillars`, `hub`, `cause`, `canvas`, `tree`, etc.), that native block takes the hero slot; if a companion diagram also exists, it moves to supporting/appendix rather than duplicating the same framework.
  - When `diagram-design` is absent (`svg: null`), native framework blocks render directly as the slide hero, while any separate custom diagram brief continues to show the "chưa có sơ đồ" ("no diagram") fallback table per Constitution Principle IV.
- **Rationale**:
  - Resolves the boundary cleanly: native blocks cover structured framework visualizations natively out of the box, while `diagram-design` enhances bespoke diagrams and supplies organization brand tokens without conflict.
- **Alternatives considered**:
  - *Hide native blocks whenever a diagram brief exists*: Rejected; when `diagram-design` is absent (`svg: null`), hiding native blocks would regress back to showing placeholder tables instead of rich visuals.
