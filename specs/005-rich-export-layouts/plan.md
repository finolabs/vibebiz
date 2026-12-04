# Implementation Plan: Rich visual layouts and infographic blocks for board decks and tech documents

**Branch**: `005-rich-export-layouts` | **Date**: 2026-11-29 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/005-rich-export-layouts/spec.md`

## Summary

Diversify the internal layouts and visual blocks of `templates/exports/board-deck.html` and `templates/exports/tech-prd.html` across **all three rollout waves** so every one of the 41 integrated business frameworks has a native, fixed-layout, data-driven visual representation without needing an external diagram plugin or changing the two-view export structure.

The architecture consists of:
1. **Shared template build pipeline** (`src/templates/exports/` + `scripts/build_templates.py`, research R1): eliminates CSS/JS duplication between `board-deck.html` and `tech-prd.html` during development while compiling into the exact same self-contained, strict-CSP HTML templates for plugin distribution. (Since spec 008 the plugin also ships the parts and their manifest, and a page carries only the parts its data needs.)
2. **Eight composable visual primitives across 3 Waves** (R2, R5, R6, R7):
   - **Wave 1**: `matrix` (`quadrant`, `scatter`, `heatmap`), `chart` extensions (`waterfall`, `hbar`, `stacked`, `range`), `flow` (`chevron`, `stage-gate`, `funnel`).
   - **Wave 2**: `radar`, `pillars`, `hub`; `cause` (`whys`, `fishbone`, `forces`); and `slide.composition` (`hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`).
   - **Wave 3**: `canvas` (`fit`, `buckets`, `scorecard`), `flow` (`sipoc`, `value-chain`), multi-level `tree` (depth 1–3 with `×`, `+`, `=`), and `chart` (`slope`, `bullet`).
3. **Single-source validation & dual-view parity** (R3, R4, R8): every numeric value uses `*_ref` / `{{N-##}}`, validated recursively by `scripts/checks/package_check.py`; `tech-prd.html` and Google Slides/Docs (`core/package.md` §9) render structured readable equivalents; `core/export-guidelines.md` codifies the 41-framework automatic mapping so non-technical users are never asked to pick a layout.

## Technical Context

**Language/Version**:
- HTML5 / CSS3 / Vanilla ES2020 JavaScript + inline SVG (`document.createElementNS`) inside `src/templates/exports/` → compiled into `templates/exports/*.html`.
- Python 3.10+ standard library only for `scripts/build_templates.py`, `scripts/build_plugin.py`, and `scripts/checks/*.py`.
- Markdown instructions for `core/` and `docs/`.

**Primary Dependencies**: None at runtime (Constitution Principle IV; zero external scripts, fonts, or network requests).

**Storage**: `exports/data.json` in the user's idea workspace (additive, backward-compatible extensions documented in [data-model.md](data-model.md)).

**Testing**:
- `scripts/checks/test_templates.py` (new): build drift check against `src/templates/exports/`, strict CSP verification, zero `innerHTML`/`outerHTML`, `\u003c` JSON escaping.
- `scripts/checks/test_package_check.py` (extended): positive and negative fixtures for Waves 1–3, nested `*_ref` figure & estimate checks, `slide.composition` enum checks, backward compatibility.
- `scripts/checks/test_build.py` & `scripts/checks/test_docs_map.py`: plugin packaging & docs parity.
- Browser UI smoke check (`quickstart.md` §4) via shared headless Chromium covering light/dark/print/brand-theme and Vietnamese label legibility.

**Target Platform**: Claude Cowork (Artifacts & Drive), Claude Code, Codex, and Antigravity (local HTML preview + Google Slides & Google Docs exports).

**Project Type**: Skills-only agent plugin with self-contained HTML/SVG export templates and Python validation suite.

**Performance Goals**: Render all 11 board pages and all 10 tech sections synchronously on page load with zero layout shift; keep compiled template sizes compact enough for single-pass Artifact and shell writes. (Replaced by spec 008: pages are assembled from parts (SC-002), and an update sends only what changed (FR-012).)

**Constraints**:
- Strict CSP (`default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'`).
- No `innerHTML` / `outerHTML`; all text/SVG attributes written via `textContent` and `setAttribute`.
- Fixed layout geometry only (no free-form diagramming); third-party frameworks rendered in vibebiz's original visual geometry with origin attribution.
- `SKILL.md` files and workspace file layout contract remain unchanged (no breaking workspace change).

**Scale/Scope**:
- 8 visual primitive groups (covering all 41 frameworks) + 6 slide macro-compositions.
- 3 rollout waves across `src/templates/exports/`, `scripts/build_templates.py`, `scripts/checks/package_check.py`, `core/export-guidelines.md`, `core/package.md`, `docs/`, `README.md`, `README.vi.md`, and `examples/`.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Pre-Design | Post-Design |
|---|---|---|---|
| I. Non-Technical User First | Automatic framework-to-visual mapping in `core/export-guidelines.md`; zero layout/chart questions asked to user; Vietnamese labels wrapped cleanly | Pass | Pass |
| II. Spec Kit Compatibility | `exports/spec.md` snapshot headings and Spec Kit sections untouched | Pass | Pass |
| III. Evidence Over Agreement | All numeric fields use `*_ref` into `numbers[]` (`source`, `period`, `measured`/`assumed`); nested estimates require `estimate_label`; missing fields show `"chưa làm rõ"` | Pass | Pass |
| IV. Self-Contained Runtime | `src/templates/exports/` and `build_templates.py` are dev-only; runtime ships only static `templates/exports/*.html` with zero external requests or user-side scripts; (Spec 008 adds static parts and a manifest; still no outside request and no script required.) `diagram-design` remains separate | Pass | Pass |
| V. Eval-Proven Behavior | Structural rules enforced in `package_check.py` and `test_templates.py`; red fixtures written before each wave's implementation; visual smoke test in `quickstart.md` | Pass | Pass |
| VI. Clean Source-Available Repository | Original visual geometry for third-party frameworks (e.g., Value Proposition Canvas, CC BY-SA) with origin credit; fictional fixtures only | Pass | Pass |
| VII. Docs Ship With Behavior | `docs/reading-outputs.md`, `README.md`, `README.vi.md`, and `examples/` updated in sync with shipped waves | Pass | Pass |

No constitution violations; **Complexity Tracking** remains empty.

## Spec Kit Depth Gate Decision

- **Path chosen**: Full `speckit-tasks` → `speckit-implement` (NOT direct implementation).
- **Reason**: This feature spans multiple coupled seams (shared template build pipeline, 8 visual primitives across 3 waves, recursive `package_check.py` validation contract, `core/export-guidelines.md` and `core/package.md` instructions, and documentation/example updates) and modifies both export data contracts and user-facing UI templates. It therefore requires ordered task slicing, per-wave verification checkpoints, `checks`, `review-gate`, `security-review-gate`, and `ui-review-gate`.

## Project Structure

### Documentation (this feature)

```text
specs/005-rich-export-layouts/
├── spec.md                       # Feature specification (5 stories, FR-001..FR-016, SC-001..SC-007)
├── plan.md                       # This file
├── research.md                   # Phase 0 decisions (R1–R8)
├── data-model.md                 # Phase 1 schema extensions & validation rules
├── quickstart.md                 # Phase 1 verification & visual smoke guide
├── contracts/
│   └── export-blocks.md          # Complete 41-framework mapping, dual-view & security contracts
├── checklists/
│   └── requirements.md           # Spec quality validation checklist (16/16 pass)
└── tasks.md                      # Phase 2 output (/speckit-tasks — not created here)
```

### Source Code (repository root)

```text
src/
└── templates/
    └── exports/                  # Dev-only modular template sources (R1)
        ├── shared.css            # Shared brand tokens, status colors, print & block styles
        ├── shared-core.js        # Sanitizer, figure resolver, SVG helpers, text wrapper, fallbacks
        ├── blocks-existing.js    # Existing 19 blocks (parity with current templates)
        ├── blocks-wave1.js       # matrix, chart (waterfall/hbar/stacked/range), flow (w1)
        ├── blocks-wave2.js       # radar, pillars, hub, cause (whys/fishbone/forces)
        ├── blocks-wave3.js       # canvas, flow (sipoc/value-chain), tree (multi-level), slope/bullet
        ├── board-deck.css        # 16:9 slide frame + slide.composition layouts
        ├── board-deck.js         # Slide composition router, header/footer, trace page
        ├── board-deck.tpl.html   # Shell template with placeholders
        ├── tech-prd.css          # Document layout & sticky section nav
        ├── tech-prd.js           # Document-mode renderers for all primitives
        ├── tech-prd.tpl.html     # Shell template with placeholders
        └── sample-data.json      # Default embedded sample payload

templates/exports/
├── board-deck.html               # Compiled output (generated by build_templates.py)
└── tech-prd.html                 # Compiled output (generated by build_templates.py)

scripts/
├── build_templates.py            # Assembles src/templates/exports/ -> templates/exports/
├── build_plugin.py               # Unchanged; copies templates/ -> .plugin-skills/ & dist/
└── checks/
    ├── package_check.py          # Extended _REF_LIST_KEYS, _block_problems(), slide.composition check
    ├── test_package_check.py     # Positive & negative fixtures for Waves 1–3 + legacy parity
    ├── test_templates.py         # Build drift, strict CSP, no innerHTML, \u003c escaping checks
    └── fixtures/package/         # New wave fixtures alongside existing fixtures

core/
├── export-guidelines.md          # Complete 41-framework mapping table, new block specs & composition rules
└── package.md                    # Updated slide/block construction & Google Slides/Docs mappings (§9)

docs/
├── reading-outputs.md            # Updated guide for new board & tech visual formats
└── ...                           # README.md, README.vi.md, examples/ synced per Principle VII
```

## 3-Wave Rollout Strategy (for `/speckit-tasks`)

Each phase ends with a runnable checkpoint (`test_templates.py`, `test_package_check.py`, `test_build.py`, and browser UI verification):

1. **Phase A — Foundation (Shared Template Pipeline & Core Validator)**:
   - Extract `src/templates/exports/` from current `board-deck.html` and `tech-prd.html` with zero behavior change.
   - Implement `scripts/build_templates.py` + `scripts/checks/test_templates.py` verifying byte-level parity with baseline templates and strict CSP/XSS invariants.
   - Update `package_check.py` (`band_refs` in `_REF_LIST_KEYS`, `slide.composition` enum hook, extensible `_block_problems()`).
2. **Phase B — Wave 1 (Core Impact: `matrix`, `chart` W1, `flow` W1)**:
   - Write failing validation & fixture tests first (`quadrant`, `scatter`, `heatmap`, `waterfall`, `hbar`, `stacked`, `range`, `chevron`, `stage-gate`, `funnel`).
   - Implement `blocks-wave1.js`, CSS, and `tech-prd.js` document renderers; rebuild templates and verify `package_check.py` + UI smoke check.
3. **Phase C — Wave 2 (Strategic Depth & Rhythm: `radar`/`pillars`/`hub`, `cause`, `slide.composition`)**:
   - Write failing tests for Wave 2 blocks and all 6 `slide.composition` layouts.
   - Implement `blocks-wave2.js`, `board-deck.css` macro-compositions + auto-inference, and `tech-prd.js` document renderers; rebuild and verify.
4. **Phase D — Wave 3 (Complete 41-Framework Coverage: `canvas`, `sipoc`/`value-chain`, multi-level `tree`, `slope`/`bullet`)**:
   - Write failing tests for Wave 3 blocks and recursive 3-level `tree` depth/ref/estimate checks.
   - Implement `blocks-wave3.js`, multi-level `tree`, and `tech-prd.js` document renderers; rebuild and verify.
5. **Phase E — Packaging Instructions, Docs, Examples & Final Gates**:
   - Update `core/export-guidelines.md` (41-framework mapping, composition defaults) and `core/package.md` (data generation + Google Slides/Docs §9 mappings).
   - Update `docs/reading-outputs.md`, `README.md`, `README.vi.md`, and `examples/` (or add rich demo fixture), rebuild `.plugin-skills/` via `python3 scripts/build_plugin.py --skills`.
   - Run full `checks`, `review-gate`, `security-review-gate`, and `ui-review-gate`.
