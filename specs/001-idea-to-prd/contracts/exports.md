# Contract: Exports

## `exports/data.json`

The single source for every output format (research R4). Top-level keys:

- `idea`: `id`, `title`, `language`, `version` (export date folder), `draft` (boolean), `estimate_status`.
- `board`: ordered `slides[]`, each `{n, title (the takeaway), message, source_fields[], blocks[], diagram (brief id or null), frameworks[]}` following spec Appendix D slides 1–9 plus appendix; optional `section` per slide and an optional `board.closing` (spec 009, below).
- `tech`: ordered `sections[]`, each `{id, heading, source_fields[], content}`: business context, user stories, requirements, key entities, success criteria, AI fit, non-functional needs, glossary, open questions (one section holding blocking and non-blocking questions).
- `numbers[]`: every figure used anywhere, `{id, value, unit, source, period, label (measured | assumed)}`, with optional `name`, `publication` and `locator` (spec 009, below); slides and sections reference figures by `id` only, so both views show the same value.
- `gaps[]`: fields shown as "not yet clarified".
- `weighed[]` (optional): `{kind, text, ref}` items for what vibebiz weighed, shown as a `list` in the board appendix and tech `open-questions` section. The `ref` stays in the data and the document; a designed deck, its appendix included, shows each item's sentence alone (`core/export-guidelines.md` §2).
- `links`: `board_artifact`, `tech_artifact`, `slides` and `docs` URLs.

**Package check** (code, development and eval): every Appendix D slide and tech section present or listed in `gaps`; every figure referenced by id exists and carries source, period and label; slide titles non-empty and one message per slide; every chart block names a source and a period; `estimate_status` label present on estimate figures when `not-tech-reviewed`; `links.md` matches `links`; every card id applied in `coverage.md` is named in `frameworks[]` of a slide its category feeds, the appendix, or, for a category that feeds no slide, a tech section (spec 004 SC-004). The idea folder supplies the framework traces and weighed references described below.

### data.json conventions

What `scripts/checks/package_check.py` and the pack command both rely on. Change one side only together with the other.

- **Top keys**: `idea`, `board`, `tech`, `numbers`, `gaps`, `links`. `diagrams`, `labels`, `weighed` and `theme` are optional; `theme` follows `specs/007-brand-palette/contracts/theme.md`. New packages and re-exports write `framework_trace: true`. `idea` has `id`, `title`, `language`, `version`, `draft`, `estimate_status` (`not-tech-reviewed` | `tech-reviewed`).
- **Slide ids**: `board.slides[].n` is 1 to 9, then `"appendix"`. Each slide has `title`, `message` (one message, no line break), `source_fields[]`, `blocks[]`, `diagram`, `frameworks[]`.
- **Section ids**: `tech.sections[].id` is `business-context`, `user-stories`, `requirements`, `key-entities`, `success-criteria`, `ai-fit`, `non-functional`, `glossary`, `open-questions` (one section for blocking and non-blocking questions; each question carries `blocking`). `assumptions` is optional. Each section has `heading`, `source_fields[]`, and `content`: an array of blocks, or a plain string shown as one paragraph.
- **Block types** (slide `blocks[]` and section `content[]`): `text`, `list`, `figures`, `chart`, `table`, `stories`, `defs`, `questions`, `gap`, and `framework` (`name`). The templates show an unknown type as a readable fallback of its text, figures and gaps (spec 005, decision 30/11/2026).
- **Presentation blocks** (13/11/2026; the shape of a view's content; since spec 013 the designed deck and document draw it in their own way, and only the working page draws some of them from template parts): `compare`, `options`, `timeline`, `meter`, `ratio`, `tree`, `journey`, `callout`, `controls`, `deadline`, the chart kinds and the spec 009 families (`matrix`, `flow`, `cause`, `canvas`, `radar`, `pillars`, `hub`). Each block's fields, required fields (checked as `bad-block`), optional fields (spec 009, PATCH; written by `core/package.md` §6 rule 9) and fallback are in its part guide, `src/templates/exports/parts/<part>/guide.md`, the single source for its shape. Any block may carry `framework` (the shipped name of the card it draws, from which the pack command fills a left-out `type` and form).
- **Figure tokens**: figures come only from `numbers[]`. Text writes a figure as `{{ID}}` (for example `{{N-01}}`), which prints the value with its unit, so the text never writes the unit again (the templates drop a certain repeat right after the token; the new-export check reports it); blocks name them in a `ref` field or a field ending in `_ref` (`to_ref`, `max_ref`, `threshold_ref`, `span_ref`, `ref_high`), in `figure_id`, or in a `refs` or `figure_ids` list. An entry with a `ref` may repeat `value` for the check to compare with `numbers[]` (the templates ignore it). Every figure has `id`, `value`, `source`, `period`, `label` (`measured` | `assumed`).
- **Estimates**: `numbers[].estimate: true` marks an estimate (`label: "assumed"` alone does not). While `estimate_status` is `not-tech-reviewed`, the templates show a "not tech-reviewed" badge on it, and the check requires `estimate_label: "not tech-reviewed"` on every slide, section or block that shows one (on the element or on its slide or section), so the Slides and Docs outputs carry the label too. Once `tech-reviewed`, no `estimate_label` may remain.
- **Charts**: a `chart` block needs a non-empty `source` and a non-empty `period` (the export guidelines require both).
- **Optional fields (spec 009, decision D8; PATCH).** Each is optional, a part hides what is absent, and a workspace written before them renders unchanged:
  - `board.slides[].section`: a string of at most 24 characters, the part of the story the slide opens, shown as a label above the title.
  - `layout`, `place` and `board.slides[].composition` named a fixed layout until spec 013. Data written before it may still carry them: they are read without an error and ignored, and nothing writes them any more.
  - `board.closing`: `{decision, actions: [{what, owner, when}]}`, written once the record holds the board's decision; it adds the closing page, and without it there is none. `actions` may be empty only when `decision` says no action follows.
  - `numbers[].name`: a plain name of at most 40 characters; the tech view's figures ledger groups and labels figures by it.
  - `numbers[].publication` and `numbers[].locator`: the named publication or report a figure comes from and the page, table or section inside it; footers group sources by publication. A `locator` without a `publication` is reported.
- **Gaps**: `gaps[]` entries are a field name (string), `{field, slide}` or `{field, section}`. A required slide or section that is absent must appear in a `{field, slide}` or `{field, section}` entry; a gap never switches off the other checks on content that is present.
- **Frameworks.** `frameworks[]` entries are a non-empty name or `{id, name, result}`. For packages with `framework_trace: true`, every named framework rests on the record (spec 014 FR-017), in one of two forms: `framework_reasons[<id>]` in `coverage.md` names at least one record the idea's files define (`D-`, `A-`, `Q-`, `SC-`, `FR-` or `AQ-`; an example inside a comment defines nothing), or, from an earlier version, an answered line under `## Clarifications` in `spec.md` carries a matching `[card: <id>]` tag. Packages without the marker keep legacy validation without this requirement. In marked packages, use the shipped card name for that id. A name-only entry resolves by its shipped name. In legacy packages, localized names stay valid, but a shipped name paired with a different card id is an error.
- **Weighed.** Each item requires a `kind` of `risk`, `cheaper-option`, `measure` or `assumption`, a `text` sentence in the user's language drawn from the record, and a `ref` matching a full answer or skip line under `## Clarifications` or a record heading id in `decisions.md`, `assumptions.md` or `open-questions.md`. These references point to interview records.
- **Links keys**: `links` has exactly `board_artifact`, `tech_artifact`, `slides`, `docs`; each is an https URL or `null`. `links.md` lists the same URLs.
- **Labels**: `labels` is optional, `{ "<key>": "<text>" }`, and overrides the templates' built-in English text for non-Vietnamese ideas only; for Vietnamese ideas it is ignored.
- **Diagrams**: `diagrams[]` entries are `{id, message, type, svg, fallback}`. `id` is the brief id named by `slide.diagram` or `section.diagram`; `svg` is rendered SVG markup or `null`; `fallback` is `{columns[], rows[][]}`, shown with a "no diagram" note in a Google version when `svg` is `null`; a designed deck or document draws the diagrams its content needs (spec 013).
- **Sharing**: no `public`, `shared` or similar flag, and no `visibility: public`, anywhere in the file.

Optional presentation fields are listed by the part guides and the comment at the top of each template, not here.

### Spec 011 amendments (PATCH, every field optional)

The fields, their rules and the checks are in `specs/011-review-decks/data-model.md` and its contracts; this list only points to them.

- `tech` is absent when the user did not choose the tech document; `idea.estimate_status` is then `not-applicable`, no element carries `estimate_label`, and the sources page lists every assumed or projected figure (`contracts/package-forms.md`).
- `idea.kind` (`build` | `review`, missing reads as `build`), `board.questions` and, for a review, `idea.period`; a review's slides 1 to 9 are the roles of `contracts/review-deck.md`.
- `board.order` and `board.left_out`, for every kind since spec 014 (`specs/014-strategy-consultant/data-model.md` "`data.json`" has the rules): `order` lists the parts shown, then `"appendix"`; `left_out` lists every other part as `{n, reason}` and needs an `order`. Without `order` the deck shows 1 to 9, then the appendix.
- `numbers[].label` adds `confirmed` and `projected`; `projected` requires `basis`.
- `board.frameworks` holds the frameworks shown in the appendix; `slides[].frameworks` stays as the trace and is no longer drawn on slides 1 to 9, which also never show a record id (`record-id-on-slide`).
- `pack.py --verify` reports `page-edited` when a committed page differs from what its data makes.

## `board-deck.html` and `tech-prd.html`

Each page is designed for its own idea (specs 012 and 013): `exports/deck.src.html` and `exports/doc.src.html` hold the design, written by `core/deck-design.md` and `core/document-design.md`, and the pack command fills every figure from `data.json` (source format and command lines: `specs/013-designed-documents/contracts/design-sources.md`). There is no fixed layout to fall back to: without its source a page is not made, and the command says so. Without a shell the agent writes the same designed page with file tools. The page is published as a private Artifact and updated at the same link on re-packaging. Diagrams are embedded SVG from the rendered briefs when diagram-design is installed; without it the design draws the diagrams its content needs.

## Google Slides and Docs

Written through Cowork's connectors from the same `data.json`: one slide per `board.slides[]`, one heading per `tech.sections[]`. Images only when insertable without a public URL; otherwise a table plus the Artifact link. Created in the user's Drive; never shared by vibebiz.

## Snapshot (`exports/spec.md`)

A copy of the idea's `spec.md` at packaging time. Structure:

```
# Feature Specification: <title>
**Feature Branch** / **Created** / **Status** / **Input** lines
## Problem & Why            (vibebiz)
## Outcome                  (vibebiz)
## Alternatives             (vibebiz)
## AI-fit                   (vibebiz, when AI is involved)
## Cost & Risk              (vibebiz)
## Clarifications           (Spec Kit clarify format)
## User Scenarios & Testing *(mandatory)*     (Spec Kit 1.4.0, heading unchanged)
## Requirements *(mandatory)*                 (Spec Kit 1.4.0, heading unchanged)
## Success Criteria *(mandatory)*             (Spec Kit 1.4.0, heading unchanged)
## Assumptions                                (Spec Kit 1.4.0, heading unchanged)
```

Subheadings of the Spec Kit sections (`### User Story N - … (Priority: Pn)`, `### Functional Requirements`, `### Key Entities`, `### Measurable Outcomes`, `### Edge Cases`) and the `FR-###` / `SC-###` id formats match the pinned template. Content may be in any language; headings stay as above.
