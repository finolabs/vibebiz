# Feature Specification: Rich visual layouts and infographic blocks for board decks and tech documents

**Feature Branch**: `005-rich-export-layouts`

**Created**: 2026-11-29

**Status**: Draft

**Input**: User description: "Diversify the internal layouts and visual blocks of the two existing export templates (board presentation and tech requirements document) based on all 41 integrated business frameworks and best-in-class consulting and data-visualization infographic patterns, organized into a multi-wave rollout." (Fio, 29/11/2026)

## Settled Decisions

- **Two export views keep their fixed roles** (Fio, 29/11/2026): the board presentation (nine core slides, an appendix, and a traceability page) and the tech requirements document (ten ordered sections, a full figures register, and an open-gaps summary) remain the two output views generated from one shared export data record. All visual diversification happens inside these two views through richer layout compositions and visual blocks.
- **Fixed-layout, data-driven visual blocks only** (`CLAUDE.md` "Independence", Fio 13/11/2026): every new visual block uses a fixed, predictable structure driven strictly by structured figures and records from the idea folder, never free-form drawing. The optional `diagram-design` companion remains responsible for custom free-form diagrams and organization brand profiles.
- **Eight orthogonal visual primitives approved** (Fio, 29/11/2026): instead of one bespoke component per framework, visual diversity is organized into eight composable primitives:
  1. **Matrix** (`quadrant`, `scatter`, `heatmap`): 2×2 strategic matrices, coordinate/bubble plots, and color-coded responsibility or priority grids (covering SWOT, Ansoff matrix, BCG growth-share matrix, Value–Effort matrix, Assumption map, Pre-mortem risk matrix, Kano model, Cynefin, RACI, and MoSCoW).
  2. **Expanded charts** (`waterfall`, `hbar`, `stacked`, `range`, `slope`, `bullet` alongside existing `bar` and `line`): cost and value bridges (TCO, NPV, Cost of Inaction), ranked horizontal prioritization bars (RICE/ICE, Pareto causes), composition breakdowns (STP segments, budget allocation), scenario sensitivity ranges (Low, Base, High), multi-metric before-to-after slopes (Outcome, Test-and-Control pilot), and goal-against-threshold bullet meters (OKR, SMART, Balanced Scorecard, Leading and Lagging indicators).
  3. **Multi-dimensional assessment** (`radar`, `pillars`, `hub`): multi-axis competitive scoring and balanced structural overviews (Porter Five Forces, PESTEL, McKinsey 7S, Balanced Scorecard, 4P/7P marketing mix, Six Thinking Hats).
  4. **Process, gate, and bottleneck flows** (`chevron`, `stage-gate`, `funnel`, `sipoc`, `value-chain`): sequential rollout chevrons, Go/Kill decision gates, throughput bottlenecks, five-column process hand-off maps, and primary/support value chains (Stage-Gate rollout, Lean and DMAIC, ADKAR, Kotter's eight steps, Theory of Constraints, STP, SIPOC, Porter Value Chain).
  5. **Causal and force analysis** (`whys`, `fishbone`, `forces`): stepped root-cause chains, grouped cause-and-effect ribs, and opposing forces of change (5 Whys, Ishikawa Fishbone, Jobs to be Done forces of progress, Leading-to-Lagging causal chains).
  6. **Structured fit and prioritization canvases** (`fit`, `buckets`, `scorecard`): two-sided value-to-customer matching, grouped priority buckets, and balanced goal scorecards (Value Proposition Canvas, MoSCoW, Kano model, OKR, Balanced Scorecard).
  7. **Multi-level decomposition trees** (two to three levels with relationship operators `×`, `+`, `=` and highlighted focus branches): extends the single-level tree to express multi-tier Driver Trees, North Star metric trees, MECE Issue Trees, and OKR cascades.
  8. **Slide-level macro compositions** (`hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`): varies the overall spatial rhythm across the nine board slides rather than repeating one side-by-side split on every slide.
- **Three-wave delivery roadmap** (Fio, 29/11/2026):
  - **Wave 1 (Priority P1)**: Matrix (`quadrant`, `scatter`, `heatmap`), Chart extensions (`waterfall`, `hbar`, `stacked`, `range`), and Core Flows (`chevron`, `stage-gate`, `funnel`).
  - **Wave 2 (Priority P2)**: Multi-dimensional assessments (`radar`, `pillars`, `hub`), Causal/force analysis (`whys`, `fishbone`, `forces`), and Slide-level macro compositions (`hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`).
  - **Wave 3 (Priority P3)**: Fit and prioritization canvases (`fit`, `buckets`, `scorecard`), Advanced Flows (`sipoc`, `value-chain`), Multi-level decomposition trees, and Advanced KPI charts (`slope`, `bullet`).
- **Original visual design and attribution** (`CLAUDE.md` "Licensing and content hygiene"): third-party frameworks (such as Value Proposition Canvas) are presented using vibebiz's own original visual geometry and plain-language labels, crediting each framework's origin without reproducing third-party artwork, layout, or copy verbatim.
- **Evidence integrity and dual-view parity**: every number displayed in any new block comes solely from the single figures registry (never typed raw into text), carries source, period, and measured/assumed status, displays the unreviewed-estimate marker whenever an estimate appears anywhere inside the block, surfaces missing fields as "not yet clarified", and renders cleanly as structured readable content in the tech requirements document and in Google Slides and Google Docs exports.
- **No constitution amendment required**: all additions align with Principles I–VII.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Board readers view matrices, financial bridges, and gated flows natively (Priority: P1 — Wave 1)

A founder presents a packaged business proposal to the board without an external diagram plugin installed. Where previous exports forced strategic comparisons, cost breakdowns, and phased rollouts into plain bullet lists or "no diagram" placeholder tables, the board deck now displays crisp 2×2 strategic matrices, coordinate bubble plots, color-coded RACI responsibility grids, waterfall cost/payback bridges, ranked horizontal priority bars, scenario range spans, and Go/Kill stage-gate or bottleneck funnel flows—all directly driven by the idea's recorded numbers and decisions.

**Why this priority**: Wave 1 closes roughly 70% of the visual representation gaps across the 41 integrated frameworks and directly upgrades the highest-stakes decision slides (problem cost, alternatives comparison, scope prioritization, financial scenarios, risks, and pilot roadmap).

**Independent Test**: Package a multi-framework retail idea containing a risk or prioritization matrix, a financial breakdown with estimates, a ranked scoring list, and a gated rollout plan without any external diagram companion, and verify that the board view renders every Wave 1 visual block natively with accurate numbers, source captions, and estimate labels.

**Acceptance Scenarios**:

1. **Given** a packaged idea includes a 2×2 comparison, coordinate positioning, or responsibility grid (such as SWOT, Value–Effort, BCG, Assumption Map, or RACI), **When** the board view renders the corresponding Matrix block, **Then** each item appears in its designated quadrant, plotted coordinate with optional bubble size, or color-coded grid cell with axis labels and highlighted selection.
2. **Given** a packaged idea includes a cost/value bridge, ranked priority scores, part-to-whole composition, or Low/Base/High scenario range, **When** the board view renders the corresponding Expanded Chart block (`waterfall`, `hbar`, `stacked`, or `range`), **Then** each bar, step, segment, or span reflects the exact figure values from the single figures registry alongside source, period, and target reference markers.
3. **Given** a packaged idea includes sequential phases, Go/Kill decision gates, or process drop-off steps, **When** the board view renders a Core Flow block (`chevron`, `stage-gate`, or `funnel`), **Then** each stage, gate condition, or bottleneck step renders in order with its metrics and highlighted focus state.

---

### User Story 2 - Tech teams and Google Workspace users receive faithful, verified parity across every view (Priority: P1 — Cross-cutting)

An internal engineering lead opens the tech requirements document, and an executive opens the Google Slides or Google Docs export of the same packaged idea. Even when the board deck uses complex visual blocks (matrices, waterfall bridges, radar assessments, fishbones, or fit canvases), the tech document translates each block into clean, scannable prose, structured tables, or lists without losing any figure, decision, or warning label. Both views and external exports enforce identical numbers, explicit "not yet clarified" markers for missing items, and "not tech-reviewed" labels on unreviewed estimates, while older packaged ideas continue to open without errors.

**Why this priority**: A dual-view product fails if rich board visuals break the engineering handoff, introduce mismatched numbers, hide unreviewed estimates inside nested chart elements, or break backward compatibility with existing packages.

**Independent Test**: Export an idea using new visual blocks alongside a legacy idea packaged under the earlier block set; inspect the tech document, Google Slides/Docs output, and automated verification checks to confirm 100% figure parity, complete nested estimate labelling, explicit gap visibility, and zero regressions on existing data.

**Acceptance Scenarios**:

1. **Given** a packaged idea contains any new visual block from Waves 1–3, **When** the tech requirements document renders that section, **Then** the block displays as a structured, readable table, ordered hierarchy, or grouped list containing every label, figure, source, period, and note present in the board view.
2. **Given** an unreviewed estimate is referenced inside a nested element of a new block (such as a matrix bubble size, waterfall contribution, radar axis, gate threshold, or deep tree node), **When** the package is verified and rendered, **Then** the unreviewed-estimate label appears consistently on that element or its enclosing block/slide/section across both views, and disappears once a technical review is recorded.
3. **Given** a packaged idea was exported before these new blocks existed, **When** it is opened in the updated board or tech view, **Then** every existing slide, section, chart, and block renders identically with no visual or structural errors.
   - *Open decision for Fio:* UI fix round 1 changes how legacy packages look on desktop and phone; see `data-model.md` §7 item 8.
4. **Given** the user chooses Google Slides or Google Docs export, **When** the export is created, **Then** every new visual block's structured data, values, sources, gaps, and estimate labels are preserved in readable native slides, headings, and tables without requiring public image links.

---

### User Story 3 - Automatic layout selection without burdening non-technical users (Priority: P1)

A founder who knows nothing about business frameworks or chart types finishes clarifying an idea and requests a package. During packaging, vibebiz automatically inspects which frameworks shaped each category and selects the best-fitting visual block and slide macro-composition for the available data, without ever asking the founder to pick a chart type, matrix layout, or slide composition.

**Why this priority**: Keeping non-technical users free of jargon and layout chores is a core product rule; adding visual diversity must never add configuration friction.

**Independent Test**: Run a packaging workflow on an idea shaped by multiple frameworks with a non-technical persona and verify zero user prompts mention chart types, block forms, or slide compositions while the generated deck applies the documented framework-to-visual mappings.

**Acceptance Scenarios**:

1. **Given** an idea was shaped by specific frameworks (for example, Five Whys, Value–Effort, TCO, and Stage-Gate), **When** packaging builds the export data, **Then** it automatically assigns the mapped visual block, form/kind, and slide composition documented for those frameworks and data shapes.
2. **Given** packaging runs interactively with a user, **When** format questions are asked, **Then** no question or option ever asks the user to choose a visual block, chart type, or slide layout.

---

### User Story 4 - Board readers experience varied slide rhythm, multi-axis assessments, and causal diagrams (Priority: P2 — Wave 2)

As an executive flips through all nine slides of a board presentation, consecutive slides no longer share the same side-by-side split silhouette. Key decisions open with a focused executive banner or top KPI strip; strategic evaluations display multi-axis radar polygons, symmetric pillars, or interconnected 7S hubs; root-cause analysis renders as stepped 5-Whys chains, Ishikawa fishbone ribs, or opposing change forces; and balanced overviews arrange into bento grids or 50/50 comparisons.

**Why this priority**: Wave 2 eliminates visual monotony across the nine-slide deck and brings native visual fidelity to strategy, organization, and root-cause frameworks.

**Independent Test**: Package a strategic expansion or operations-turnaround idea using multi-axis, causal, and organizational frameworks, and inspect all nine slides to verify at least three distinct slide macro-compositions alongside native radar/pillars/hub and causal blocks.

**Acceptance Scenarios**:

1. **Given** a slide specifies a macro-composition (`hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, or `focus-banner`), **When** the board deck renders that slide, **Then** the hero visual, KPI tiles, and supporting blocks arrange cleanly into that spatial structure within the 16:9 frame while preserving the fixed title, message, and source footer order.
2. **Given** a packaged idea applies multi-dimensional frameworks (such as Five Forces, PESTEL, McKinsey 7S, Balanced Scorecard, 4P/7P, or Six Thinking Hats), **When** the board view renders `radar`, `pillars`, or `hub`, **Then** all axes, series overlays, symmetric columns, or central-to-satellite links appear clearly with their scores and qualitative notes.
3. **Given** a packaged idea applies causal or change-force frameworks (such as 5 Whys, Fishbone, or Jobs to be Done forces), **When** the board view renders `whys`, `fishbone`, or `forces`, **Then** the causal chain, grouped cause categories, or opposing push/pull/anxiety/habit forces appear in structured directional geometry with the root cause or key lever emphasized.

---

### User Story 5 - Specialized canvases, full value/process maps, multi-level trees, and KPI comparisons (Priority: P3 — Wave 3)

For deep product, process, and KPI-heavy proposals, the board deck renders two-sided Value Proposition fit canvases in vibebiz's original visual layout, prioritized MoSCoW/Kano buckets, structured OKR/Balanced Scorecard grids, full five-column SIPOC and Porter Value Chain maps, two-to-three-level Driver/Issue/North-Star trees showing mathematical operators (`×`, `+`, `=`), and Slopegraph or Bullet charts tracking multiple KPIs against targets and performance bands.

**Why this priority**: Wave 3 completes 100% geometric coverage across all 41 frameworks and adds high-density executive KPI visualizations.

**Independent Test**: Package a product-launch or process-redesign idea using Value Proposition Canvas, SIPOC or Value Chain, a two-level Driver Tree with operators, and Slopegraph/Bullet KPI blocks, and verify accurate rendering in both board and tech views.

**Acceptance Scenarios**:

1. **Given** a packaged idea includes Value Proposition matching, prioritized scope buckets, or goal scorecards, **When** the board view renders `fit`, `buckets`, or `scorecard`, **Then** paired matches, priority columns with counts, or goal-to-target cards display using vibebiz's original geometry and credit the framework's origin.
2. **Given** a packaged idea includes a SIPOC table or Porter Value Chain, **When** the board view renders `sipoc` or `value-chain`, **Then** all five SIPOC columns (with optional customer requirements) or support-plus-primary value activities render cleanly without requiring an external diagram plugin.
3. **Given** a packaged idea includes a multi-level Driver Tree, Issue Tree, or North Star metric tree, **When** the board view renders the `tree` block, **Then** parent-to-child relationships up to three levels display with optional arithmetic operators (`×`, `+`, `=`) and highlighted active branches.
4. **Given** a packaged idea compares multi-metric before/after slopes or KPI targets with qualitative bands, **When** the board view renders `slope` or `bullet` charts, **Then** connected baseline-to-target slopes or target markers over performance bands render directly from the single figures registry.

---

### Edge Cases

- **Partial or missing data inside a rich block**: When a quadrant, pillar, waterfall step, tree branch, or canvas side lacks recorded data, the block must explicitly show "not yet clarified" ("chưa làm rõ") in that slot rather than omitting the slot silently or drawing an empty decorative shape.
- **Long Vietnamese labels and dense text**: When Vietnamese titles, axis labels, matrix cards, or fishbone ribs contain longer wording (within the documented word limits), labels wrap or truncate gracefully without colliding with adjacent axes, data markers, or slide boundaries in screen view and 16:9 landscape print.
- **Unrecognized block variants or compositions**: When export data contains an unknown or misspelled `form`, `kind`, or `composition` value, the views must not crash or blank out the slide/section; they must fall back gracefully to the nearest plain readable representation (`hero-side` for slide composition, plain list/table for blocks).
- **Coexistence with `diagram-design`**: When the `diagram-design` companion is installed and has rendered a custom diagram for a slide, the custom diagram and native blocks respect explicit `slide.layout` priority without duplicating the same framework twice on one slide; when `diagram-design` is absent, native blocks render directly while any remaining custom diagram brief continues to show the "no diagram" table fallback.
- **Light mode, dark mode, print mode, and custom brand themes**: When an organization brand theme overrides palette colors and fonts, all new visual blocks inherit those brand tokens while keeping semantic status indicators (gap amber, estimate slate, risk orange/red) fixed and legible across light, dark, and print media.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001 (Wave 1 — Matrix Primitive)**: The export views MUST support a `matrix` block with three selectable forms: `quadrant` (2×2 labeled regions with optional highlight), `scatter` (2-axis coordinate plot with optional bubble sizing from figure references), and `heatmap` (row-by-column grid with semantic status/role cells such as RACI or risk levels).
- **FR-002 (Wave 1 — Expanded Financial & Ranking Charts)**: The `chart` block MUST support `waterfall` (cumulative positive/negative bridge steps), `hbar` (sorted horizontal bars for long labels and Pareto ranking), `stacked` (part-to-whole or 100% composition bars), and `range` (low–base–high interval spans and sensitivity ranges), referencing all numeric values solely from the single figures registry.
- **FR-003 (Wave 1 — Core Process & Gate Flows)**: The export views MUST support a `flow` block with three Wave 1 forms: `chevron` (ordered progression phases), `stage-gate` (phases interleaved with Go/Kill decision gates and pass conditions), and `funnel` (sequential stages showing throughput or drop-off figures with bottleneck emphasis).
- **FR-004 (Wave 2 — Multi-Dimensional Assessment Primitives)**: The export views MUST support `radar` (multi-axis polygon chart for 4–7 dimensions with optional comparison overlay), `pillars` (4–6 symmetric thematic columns with optional figures and highlights), and `hub` (one central core node connected to 4–7 surrounding nodes with hard/soft or primary/secondary grouping).
- **FR-005 (Wave 2 — Causal & Force Analysis Primitive)**: The export views MUST support a `cause` block with three forms: `whys` (stepped 3–5 level causal chain highlighting root cause), `fishbone` (grouped cause-and-effect branches converging on a problem statement with key branch emphasis), and `forces` (opposing two-sided change forces distinguishing drivers from blockers).
- **FR-006 (Wave 2 — Slide Macro-Compositions)**: The board presentation MUST support an optional slide-level `composition` setting (`hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`) with automatic selection defaults based on the slide's hero block when omitted, while preserving the consistent top title, single-sentence message, and bottom source/framework footer on every slide.
- **FR-007 (Wave 3 — Fit & Prioritization Canvases)**: The export views MUST support a `canvas` block with three forms: `fit` (two-sided alignment between solution value and customer profile), `buckets` (3–4 categorized priority columns with item counts or shares), and `scorecard` (grid of strategic objectives paired with target progress indicators).
- **FR-008 (Wave 3 — Advanced Process & Value Chains)**: The `flow` block MUST additionally support `sipoc` (five-column Supplier–Input–Process–Output–Customer table with optional customer requirements) and `value-chain` (horizontal support activities paired with sequential primary activity chevrons leading to margin/outcome).
- **FR-009 (Wave 3 — Multi-Level Trees & Advanced KPI Charts)**: The `tree` block MUST support up to three recursive hierarchy levels with optional branch operators (`×`, `+`, `=`) and active/excluded branch indicators; the `chart` block MUST additionally support `slope` (multi-metric baseline-to-target slope comparison) and `bullet` (actual value, target marker, and qualitative performance bands).
- **FR-010 (Automatic Framework-to-Visual Mapping)**: Packaging guidelines MUST define a clear mapping from each of the 41 integrated frameworks and core slide roles to its recommended visual block, form/kind, and default slide macro-composition, and packaging MUST apply this mapping automatically without prompting the user to select layouts or chart types.
- **FR-011 (Single-Source Figures & Estimate Integrity)**: Every numeric value inside any new block—including nested coordinates, bubble sizes, waterfall steps, funnel capacities, radar scores, tree leaves, and gate thresholds—MUST reference an entry in the single figures registry (never typed raw into text), and automated package verification MUST inspect all nested fields to enforce source, period, measured/assumed status, and unreviewed-estimate labelling.
- **FR-012 (Explicit Gap Handling)**: Every missing or incomplete field inside a new visual block MUST surface the "not yet clarified" ("chưa làm rõ") marker and appear in the package's gaps summary rather than being silently omitted or rendered as an empty shape.
- **FR-013 (Tech View & Google Workspace Parity)**: Every new visual block MUST render cleanly in the tech requirements document as structured, readable prose, tables, or grouped lists with zero loss of figures, sources, or labels, and packaging guidance for Google Slides and Google Docs exports MUST specify deterministic structured mappings (tables, lists, and headings) for every new block without requiring public file sharing.
- **FR-014 (Backward Compatibility & Graceful Degradation)**: All existing packaged ideas MUST continue to render identically without migration or errors, and any unrecognized block `type`, `form`, `kind`, or slide `composition` MUST degrade cleanly to a readable fallback layout without halting rendering.
- **FR-015 (Theme, Contrast & Print Fidelity)**: All new visual blocks and slide compositions MUST respect light mode, dark mode, landscape 16:9 print layout, and brand profile color/font overrides while keeping semantic status colors (gaps, estimates, risks) visually distinct and ensuring labels remain legible without overlap.
- **FR-016 (Original Design, Attribution & Documentation Sync)**: All third-party framework representations MUST use vibebiz's own original geometry and plain-language labels with origin credit, and every shipped wave MUST update user documentation, framework mapping guides, and shipped examples in sync.

### Key Entities *(include if feature involves data)*

- **Visual Block**: A structured, fixed-layout content unit shared between the board view and tech view, defined by its primitive `type`, presentation variant (`form` or `kind`), optional placement hint, figure references, estimate flag, and document-mode fallback structure.
- **Slide Macro-Composition**: The high-level spatial arrangement of a single 16:9 board slide (`hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`) governing how the hero visual, KPI summaries, and supporting blocks share space between the header and footer.
- **Framework-to-Visual Mapping**: A documented rule pairing an applied business framework card (or core slide purpose) with its best-fit visual block variant and default slide composition, used automatically during packaging.
- **Nested Figure Reference**: Any field inside a visual block element (such as a coordinate value, bubble size, bridge delta, range bound, radar axis score, or tree node metric) that links back to a single authoritative entry in the package's figures registry.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001 (Framework Visual Coverage)**: Across the three rollout waves, 100% of the 41 integrated frameworks have a documented, native visual block representation (with at least 70% of currently unrepresented framework visuals covered upon completion of Wave 1) without requiring an external diagram companion.
- **SC-002 (Deck Rhythm Variety)**: A nine-slide board presentation packaged from a multi-framework idea uses at least 3 distinct slide macro-compositions across its core slides, avoiding uniform consecutive slide layouts where content differs.
- **SC-003 (Zero Data Drift & Complete Traceability)**: 100% of numeric values rendered in any new visual block match the single figures registry identically between the board view, tech view, and Google Workspace exports, with 0 unlabelled unreviewed estimates and 0 silently dropped missing fields in automated package checks.
- **SC-004 (Legibility Across Modes & Vietnamese Copy)**: 100% of new visual blocks render with readable contrast and zero overlapping or clipped text across light mode, dark mode, and 16:9 landscape print when tested with representative Vietnamese business labels within documented word limits.
- **SC-005 (Backward Compatibility & Fallback Resilience)**: 100% of existing example and fixture packages render without errors or visual regressions, and 100% of unrecognized block variants or compositions fall back to readable output without breaking page rendering.
- **SC-006 (Dual-View & External Export Completeness)**: 100% of new visual blocks translate into scannable, complete documentation in the tech view and structured tables/lists in Google Slides and Google Docs exports with zero lost figures, sources, or labels.
- **SC-007 (Zero User Layout Burden)**: In end-to-end packaging runs, non-technical users receive 0 questions asking them to pick a chart type, visual block, or slide composition.

## Assumptions

- The fixed 9-slide board structure (plus appendix and traceability page) and 10-section tech requirements structure remain stable; this feature enriches what sits inside those slides and sections rather than altering the overall document map.
- Brand colors and typography continue to be supplied exclusively by the companion `diagram-design` brand profile when configured, falling back to vibebiz's built-in neutral palette otherwise.
- Because the three waves are prioritized P1, P2, and P3, each wave can be planned, verified, and shipped independently in order without blocking value delivery from Wave 1.
- For Google Slides and Google Docs exports where native vector drawing without public image hosting is unavailable, structured tables, styled lists, and private links back to the interactive views remain the accepted representation.
