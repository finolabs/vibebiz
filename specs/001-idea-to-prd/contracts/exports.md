# Contract: Exports

## `exports/data.json`

The single source for every output format (research R4). Top-level keys:

- `idea`: `id`, `title`, `language`, `version` (export date folder), `draft` (boolean), `estimate_status`.
- `board`: ordered `slides[]`, each `{n, title (the takeaway), message, source_fields[], blocks[], diagram (brief id or null), frameworks[]}` following spec Appendix D slides 1–9 plus appendix.
- `tech`: ordered `sections[]`, each `{id, heading, source_fields[], content}`: business context, user stories, requirements, key entities, success criteria, AI fit, non-functional needs, glossary, open questions (one section holding blocking and non-blocking questions).
- `numbers[]`: every figure used anywhere, `{id, value, unit, source, period, label (measured | assumed)}`; slides and sections reference figures by `id` only, so both views show the same value.
- `gaps[]`: fields shown as "not yet clarified".
- `weighed[]` (optional): `{kind, text, ref}` items for what vibebiz weighed, shown as a `list` in the board appendix and tech `open-questions` section.
- `links`: `board_artifact`, `tech_artifact`, `slides` and `docs` URLs.

**Package check** (code, development and eval): every Appendix D slide and tech section present or listed in `gaps`; every figure referenced by id exists and carries source, period and label; slide titles non-empty and one message per slide; every chart block names a source and a period; `estimate_status` label present on estimate figures when `not-tech-reviewed`; `links.md` matches `links`; every card id applied in `coverage.md` is named in `frameworks[]` of a slide its category feeds, the appendix, or, for a category that feeds no slide, a tech section (spec 004 SC-004). The idea folder supplies the framework traces and weighed references described below.

### data.json conventions

What `scripts/checks/package_check.py` and the export templates (`board-deck.html`, `tech-prd.html`) both rely on. Change one side only together with the other.

- **Top keys**: `idea`, `board`, `tech`, `numbers`, `gaps`, `links`. `diagrams`, `labels`, `weighed` and `theme` are optional; `theme` follows `specs/007-brand-palette/contracts/theme.md`. New packages and re-exports write `framework_trace: true`. `idea` has `id`, `title`, `language`, `version`, `draft`, `estimate_status` (`not-tech-reviewed` | `tech-reviewed`).
- **Slide ids**: `board.slides[].n` is 1 to 9, then `"appendix"`. Each slide has `title`, `message` (one message, no line break), `source_fields[]`, `blocks[]`, `diagram`, `frameworks[]`.
- **Section ids**: `tech.sections[].id` is `business-context`, `user-stories`, `requirements`, `key-entities`, `success-criteria`, `ai-fit`, `non-functional`, `glossary`, `open-questions` (one section for blocking and non-blocking questions; each question carries `blocking`). `assumptions` is optional. Each section has `heading`, `source_fields[]`, and `content`: an array of blocks, or a plain string shown as one paragraph.
- **Block types** (slide `blocks[]` and section `content[]`): `text`, `list`, `figures`, `chart`, `table`, `stories`, `defs`, `questions`, `gap`, and `framework` (`name`). The templates show an unknown type as a readable fallback of its text, figures and gaps (spec 005, decision 30/11/2026).
- **Presentation blocks** (13/11/2026; drawn by the board deck as fixed-layout infographics, shown by the tech document as tables or lists). Required fields are checked as `bad-block`; the rest are optional.
  - `compare` `{form: "bars" | "cards", title, source, emphasis, sides: [{label, ref, caption, items: [text | {text, ref, icon}]}]}`: before and after; `bars` draws the two figures from zero, `cards` shows each item as a card under a count.
  - `options` `{measure, items: [{name, summary, pros, cons, chosen, ref, ref_high}]}`: `ref` (or `ref` to `ref_high`) is the option's figure for `measure`, drawn as a bar.
  - `timeline` `{form: "steps" | "gantt", source, items: [{when, what, decision, at}]}`; a `decision` puts each condition on its own line with "\n" (the board shows one line per condition, wraps a long line inside the callout and keeps each figure whole); `gantt` adds `axis_label`, `span_ref` and `lanes: [{label, ref, emphasis, bars: [{from, to, text, emphasis, gap}]}]`. Required for `gantt`: labelled lanes, bars with whole-number positions `from <= to` from 1, and `at` from 1 when given.
  - `meter` `{form: "gauge" | "donut", ref, max_ref, label, source}`; `gauge` adds `threshold_ref` (required), `below`, `above` (zone names) and `note`; `donut` requires `ref`.
  - `chart` adds `target: {ref, label}`, a reference line (a goal or a cost); `ref` is required when `target` is present.
  - `figures` items add `to_ref` (a range, "18→24%") and `highlight`; `figures` with `form: "all"` marks every item as a required condition, and the board shows them as one gate of equal figures joined by "và" with one estimate badge (spec 005, UI round 7); `list` adds `title` and `form: "chips"`.
  - `ratio` `{ref, max_ref, total, label}`: a pictogram ("1 of 5 people"); `ref` required, `total` a whole number from 2 to 10 (default 5).
  - `tree` `{title, root, children: [{label, ref, to_ref, text, highlight}]}`: a KPI tree; `root` and labelled `children` required.
  - `journey` `{steps: [text], highlight, lanes: [{label, emphasis, cells: [{text, icon, empty}]}]}`: lanes across ordered steps; named steps, labelled lanes and one cell per step required.
  - `callout` `{tone: "risk" | "note", label, text, icon}`: `text` required.
  - `controls` `{title, items: [{text, note, icon, stop}]}`: numbered control cards; every item needs `text`.
  - `deadline` `{date, label, note}`: `date` as `YYYY-MM-DD` and `label` required.
  - Optional fields (spec 009, PATCH; checked as `bad-block` when malformed, written by `core/package.md` §6 rule 9): a `canvas` `fit` item's `zone` (`products` | `gains` | `pains` on `value_side`, `jobs` | `gains` | `pains` on `customer_side`), which places it before its `group` words do; a `hub` node's or core's `seven_s` (`strategy`, `structure`, `systems` hard; `shared-values`, `style`, `staff`, `skills` soft; each once); `pillars` `total_ref` and `total_label` (≤ 40 characters, needs `total_ref`), one total line under the pillars; `compare` `relation` (`sequence`: the second group follows the first, drawn with an arrow; `contrast`: alternatives, no arrow); a `controls` stop item's `threshold_ref` (a `%` figure from 0 to 100, drawn as that many of 100 dots) and `months` (1 to 12 consecutive months, one sheet each); a `questions` item's `due` (`YYYY-MM-DD`; a lane's answer-by line is its earliest); a `list` item's `blocking` (boolean) and `owner` (its answerer).
  - Any block may carry `place: "hero"` (a slide layout hint, no facts).
- **Figure tokens**: figures come only from `numbers[]`. Text writes a figure as `{{ID}}` (for example `{{N-01}}`); blocks name them in a `ref` field or a field ending in `_ref` (`to_ref`, `max_ref`, `threshold_ref`, `span_ref`, `ref_high`), in `figure_id`, or in a `refs` or `figure_ids` list. An entry with a `ref` may repeat `value` for the check to compare with `numbers[]` (the templates ignore it). Every figure has `id`, `value`, `source`, `period`, `label` (`measured` | `assumed`).
- **Estimates**: `numbers[].estimate: true` marks an estimate (`label: "assumed"` alone does not). While `estimate_status` is `not-tech-reviewed`, the templates show a "not tech-reviewed" badge on it, and the check requires `estimate_label: "not tech-reviewed"` on every slide, section or block that shows one (on the element or on its slide or section), so the Slides and Docs outputs carry the label too. Once `tech-reviewed`, no `estimate_label` may remain.
- **Charts**: a `chart` block needs a non-empty `source` and a non-empty `period` (the export guidelines require both).
- **Gaps**: `gaps[]` entries are a field name (string), `{field, slide}` or `{field, section}`. A required slide or section that is absent must appear in a `{field, slide}` or `{field, section}` entry; a gap never switches off the other checks on content that is present.
- **Frameworks.** `frameworks[]` entries are a non-empty name or `{id, name, result}`. For packages with `framework_trace: true`, every named framework traces to an answered line under `## Clarifications` in the idea's `spec.md` with a matching `[card: <id>]` tag. Packages without the marker keep legacy validation without the answered-tag requirement. In marked packages, use the shipped card name for that id. A name-only entry resolves by its shipped name. In legacy packages, localized names stay valid, but a shipped name paired with a different card id is an error.
- **Weighed.** Each item requires a `kind` of `risk`, `cheaper-option`, `measure` or `assumption`, a `text` sentence in the user's language drawn from the record, and a `ref` matching a full answer or skip line under `## Clarifications` or a record heading id in `decisions.md`, `assumptions.md` or `open-questions.md`. These references point to interview records.
- **Links keys**: `links` has exactly `board_artifact`, `tech_artifact`, `slides`, `docs`; each is an https URL or `null`. `links.md` lists the same URLs.
- **Labels**: `labels` is optional, `{ "<key>": "<text>" }`, and overrides the templates' built-in English text for non-Vietnamese ideas only; for Vietnamese ideas it is ignored.
- **Diagrams**: `diagrams[]` entries are `{id, message, type, svg, fallback}`. `id` is the brief id named by `slide.diagram` or `section.diagram`; `svg` is rendered SVG markup or `null`; `fallback` is `{columns[], rows[][]}`, shown with a "no diagram" note when `svg` is `null`.
- **Sharing**: no `public`, `shared` or similar flag, and no `visibility: public`, anywhere in the file.

Optional presentation fields are listed by the templates (the comment at the top of each template), not here.

## `board-deck.html` and `tech-prd.html`

Pages with fixed layouts, assembled from the template parts their data needs (spec 008), with one `<script type="application/json" id="vibebiz-data">` block holding `data.json` and an inline renderer. The same file is published as a private Artifact and updated at the same link on re-packaging. Diagrams are embedded SVG from the rendered briefs; without diagram-design, a table with a "no diagram" note. Template blocks are not diagrams: the renderer draws them from `data.json` in a fixed layout (charts, metric tiles, KPI tree, journey, Gantt, gauge, source matrix), whether or not diagram-design is installed; they never stand in for a diagram brief (Fio, 13/11/2026).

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
