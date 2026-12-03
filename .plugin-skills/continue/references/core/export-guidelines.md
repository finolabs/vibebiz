# Module: export guidelines

The rules every output follows: the board view, the tech view and their Google Slides and Docs versions. The package module reads this file before it builds `exports/data.json`, fills the templates or writes through a connector. This module holds rules only; it reads and writes no file.

- **Used by**: package.
- **Reads**: nothing.
- **Writes**: nothing.
- **Fills**: the output rules and the look of the outputs.

Write everything the reader sees by `references/core/writing-rules.md`, in the idea's `language` (Vietnamese by default). Field names, ids and the fixed English label values in `data.json` stay as written below in every language; the templates translate the labels for display.

## 1. One source, no new facts

1. **The idea folder is the only source.** Every slide and section is built from fields in the idea's files (`spec.md`, `plan.md`, `decisions.md`, `assumptions.md`, `open-questions.md`, `glossary.md`, the diagram briefs). List them in the slide's or section's `source_fields` by section heading or record id (`Outcome`, `Cost & Risk`, `FR-003`, `D-007`). A slide or section with nothing on file is a gap (rule 3) and still names where it would be filled from (`references/core/package.md` section 6, rule 6).
2. **Add no facts.** Packaging rephrases and shortens; it never adds a number, a claim, a name, a date or a benefit the files do not hold, not even an obvious one. When a slide reads thin, it stays thin.
3. **Show every gap.** An empty field is never dropped and never papered over. It appears as "not yet clarified" (in Vietnamese "chưa làm rõ"). A whole slide or section with nothing on file is listed in `gaps` as `{field, slide}` or `{field, section}` and the template shows it with the label; a single empty field inside a slide is a `gap` block naming the field.
4. **One value per figure.** Every number lives once in `numbers[]` as `{id, value, unit, source, period, label}`, with `label` either `measured` or `assumed`. Slides and sections refer to it only by id: through `figure_id`, `figure_ids`, a block's `ref` field or a field ending in `_ref` (`to_ref`, `max_ref`, `threshold_ref`, `span_ref`, `ref_high`), or a `{{<id>}}` token inside text. Never type a figure's value into text, so the board and tech views can never show two values. A figure without source or period on file is a gap, not a figure.
5. **Label estimates until the tech team reviews them.** A cost, effort, resource, return or other estimate is a figure labelled `assumed`, or marked `estimate: true`. While `idea.estimate_status` is `not-tech-reviewed`, every slide, section or block that shows one carries `estimate_label: "not tech-reviewed"` (shown in Vietnamese as "chưa qua kỹ thuật thẩm định"). After a recorded tech review sets it to `tech-reviewed`, remove the label everywhere in the next export.
6. **Draft means draft.** A package below readiness sets `idea.draft` to `true`; every gap is labelled and every page shows that it is a draft.
7. **Private only.** Nothing in `data.json` or any output is marked public or shared. Artifacts are published private; vibebiz never shares an output and never makes an image or file public to place it in Slides or Docs. When an image cannot be inserted privately, use a table plus the link to the diagram in the Artifact.

## 2. Board view: answer first

The board decides; it does not read a story. Lead with the answer and support it after (the pyramid principle / SCQA): the deck opens with the decision requested, and each slide states its point before its evidence (situation, complication, question and answer in that order inside a slide only when the slide needs the background). This is a writing rule, not a framework card: never list it in `frameworks[]`.

- **One message per slide.** `message` is one sentence, with no line break and no second point. If a slide needs two messages, one of them belongs on another slide or in the appendix.
- **The title states the takeaway.** `title` is the conclusion the board should remember, as a full sentence with its key figure where one exists ("Mỗi tháng mất {{N-02}} đơn vì khách chờ trả lời quá lâu"), never a topic label ("Vấn đề", "Chi phí").
- **Everything on the slide supports the title.** Blocks that do not support the title move to the appendix.

### Slide map

The deck has these nine slides plus an appendix, in this order, with `n` 1 to 9 and then `"appendix"`. Each slide draws on the sources named; the categories column says which coverage categories feed it, which decides where a framework's result appears.

| n | Slide | Draws on | Categories |
|---|---|---|---|
| 1 | Decision requested: what is to be approved, how much, by when | `plan.md` Decision requested, Cost & Risk | M |
| 2 | The problem and what it costs today, in numbers | Problem & Why | A, B |
| 3 | The outcome: what drives it, baseline to target, guardrails | Outcome, Success Criteria | C, O |
| 4 | Alternatives considered: do nothing, fix the process, buy, build | Alternatives | D |
| 5 | Proposed solution: the journey before and after | Alternatives (chosen), User Story 1, AI-fit | E, F |
| 6 | First-release scope and what comes later | User Scenarios & Testing, Requirements (out of scope) | E |
| 7 | Cost, resources and return in low, base and high scenarios | `plan.md` Size and scenarios, Cost & Risk | M |
| 8 | Risks, how the idea could fail, kill criteria | Cost & Risk, Outcome (kill criteria), decisions on dismissed risks | K, M |
| 9 | Pilot roadmap and decision points | `plan.md` Pilot roadmap and Organizational change | L |
| appendix | Assumptions and open questions | `assumptions.md`, `open-questions.md` | all |

- When the challenge concluded that the right answer is not to build (fix the process, buy or do nothing), the deck keeps the same map and presents that recommendation: slide 1 asks for that decision and slide 5 shows the process or purchase instead of a new system.
- **Frameworks**: name every framework applied to the idea (the card ids in each category's `frameworks` in `coverage.md`, and the planning cards the plan applied) in `frameworks[]` of the slide its category feeds, with its result on that slide, and credit its origin as the card states it. A framework whose categories feed no slide (data, integrations, non-functional needs, edge cases, terminology) is named in the tech section it feeds instead. When a framework's result does not fit the fixed layout of the slide its category feeds, name the framework on that slide with a one-line result and put the full result in the appendix; never bend the slide's hero to hold it.
- **The appendix** lists every assumption with whether it was tested and every open question with its owner and whether it blocks, so the board sees what is still uncertain.

### Slide blocks

Each slide is one infographic: an answer-first title, one hero visual, and at most two or three supporting blocks. Build each slide from the blocks below, in this order, and set the slide's `layout` to the hero named. Use only the fields the board deck template documents in its header comment, and fill a block only from figures and fields on file: when a block's content is missing, leave the block out and show the gap instead of drawing an empty shape.

| n | Hero (`layout`) | Supporting blocks |
|---|---|---|
| 1 | `figures` (`number`): the amount to approve as the first item, then two to four metric tiles with an icon (scope, length, the outcome as a range with `to_ref` and `highlight`) | a `deadline` with the decision date, a `timeline` with `form: "steps"` for the next decision points |
| 2 | `ratio` (`ratio`): the problem as "N of M people" from a % figure | one `figures` tile and a `callout` with `tone: "risk"` for the root cause, both with `place: "hero"`; a line `chart` with `target` set to the goal figure; a `list` with `form: "chips"` for the causes |
| 3 | `compare` with `form: "bars"` (`compare`): baseline and target | a `tree` (the driver tree, the driver the idea moves marked `highlight`), a `callout` for the guardrail |
| 4 | `options` (`options`): one row per alternative with `pros`, `cons` and `chosen`; when a time or cost figure exists for each, add `measure` and `ref` (or `ref` to `ref_high` for a range) | none |
| 5 | `journey` (`journey`): ordered `steps`, a "before" lane and an "after" lane with `emphasis`, one cell per step, `highlight` on the step that changes | none |
| 6 | `compare` with `form: "cards"` and `emphasis: 0` (`compare`): what is in the first release, then what comes later, each item with an icon | none |
| 7 | bar `chart` (`bars`): the low, base and high scenarios, the base marked `highlight`, with `target` set to the cost figure | a `list` with `form: "chips"` for the project size |
| 8 | `meter` with `form: "gauge"` (`meter`): `threshold_ref` set to the kill threshold, `below` and `above` naming the zones ("Tiếp tục", "Dừng") | `controls`: the controls in order, the stop rule marked `stop` |
| 9 | `timeline` with `form: "gantt"` (`timeline`): one lane per group (pilot, control) with its figure in `ref`, bars by week, decision points with `at` and `decision` (each condition on its own line, split with "\n"; a long line wraps in its callout), `span_ref` set to the pilot length | none; a gap about one lane goes in that bar's `gap` |
| appendix | the assumptions as a `list` with `title`, the open questions as `questions`, and a `meter` with `form: "donut"` for how much is clarified | the weighed-for-you list when `weighed[]` has items; the template adds the items not yet clarified |

Render `weighed[]` as a `list` block titled “What vibebiz weighed for you” in the user's language. Put the list on the board appendix slide and in the tech `open-questions` section, with the same items and source references in both. Write each displayed item as `<text> (<short reference>)`. Use the record id as the short reference. For a Clarifications answer or skip, use `Clarifications YYYY-MM-DD` from its `Session` heading (the last occurrence if the line repeats). Keep the complete reference in `weighed[].ref`; the displayed item contains only the summary and short reference.

The template adds a trace page after the appendix (figures by kind, which slide uses which source, the fields each slide came from); it needs no blocks. Use the plain blocks (`text`, `list`, `figures`, `table`) when a slide's content does not fit its row, and choose the closest hero by `layout`; never force content into a shape it does not have. Write labels in the cells and cards short (two to eight words); the card count, axis positions and the trace counts are drawn by the template, never typed.

### Slide macro-compositions & 41-framework visual mapping

Keep the fixed 9-slide + appendix map, top title/message order, and bottom source/framework footer intact. Vary spatial rhythm across slides using `slide.composition` and native visual primitives rather than repeating one side-by-side split on every slide.

#### 1. `slide.composition` values & automatic inference

`slide.composition` is optional on every board slide (ignored in the tech view, which keeps linear section reading order). Allowed values:

- `hero-side` (default): primary hero visual on the left/main column with supporting blocks in the side rail.
- `hero-full`: full-width hero canvas for wide timelines, journeys, maps, trees, or dense tables.
- `split-50`: balanced 50/50 two-column comparison (opposing forces, fit canvases, rich before/after or pros/cons).
- `top-kpi-strip`: 2–4 summary KPI tiles across the top band above a primary visual (financial bridges, North Star, ROI/NPV/TCO).
- `bento`: symmetric multi-card grid (3–6 pillars, scorecards, balanced perspectives, 7S hub).
- `focus-banner`: high-contrast executive decision or context callout banner paired with supporting evidence.

When `slide.composition` is omitted, the board template infers it automatically:
- `hero-full`: when the hero block is `journey`, `timeline` (`form: "gantt"`), `flow` (`form: "sipoc"` or `"value-chain"`), `cause` (`form: "fishbone"`), or `matrix` (`form: "scatter"` or `"heatmap"` with ≥ 5 columns).
- `split-50`: when the hero block is `cause` (`form: "forces"`) or `canvas` (`form: "fit"`), or when `compare` has two rich sides with no extra supporting rail.
- `hero-side`: all other cases (preserves backward compatibility with earlier decks).

#### 2. Visual primitive groups & variants

Eight orthogonal primitive groups cover every framework without inventing bespoke layouts per card. Every nested `*_ref` field (`x_ref`, `y_ref`, `size_ref`, `low_ref`, `base_ref`, `high_ref`, `from_ref`, `to_ref`, `actual_ref`, `target_ref`, `rate_ref`, `threshold_ref`, `max_ref`), `refs[]`, and `band_refs[]` obeys Section 1 rules 3–5 (single `numbers[]` source, `estimate_label` when unreviewed, explicit `gap` → `"chưa làm rõ"`).

| Primitive group | Block `type` & `form` / `kind` variants | Structural rules & required slots |
|---|---|---|
| **1. Matrix** | `matrix`: `form: "quadrant" \| "scatter" \| "heatmap"` | `quadrant`: 4 labeled quadrants (`[top-left, top-right, bottom-left, bottom-right]`), optional `x_axis`/`y_axis`. `scatter`: `x_axis.label`, `y_axis.label`, `items[]` with `x_ref`, `y_ref`, optional `size_ref`, optional `split`. `heatmap`: `columns[]` + `rows[]` with matching `cells[]` (`text`/`code`/`tone`/`ref`/`gap`). |
| **2. Expanded charts** | `chart`: `kind: "waterfall" \| "hbar" \| "stacked" \| "range" \| "slope" \| "bullet"` (plus `"bar" \| "line"`) | Requires non-empty `source` and `period`; optional `target`. See Section 5 for when to use each `kind` and its required fields. |
| **3. Multi-dimensional assessment** | `radar`, `pillars`, `hub` | `radar`: non-empty `source`, 4–7 `axes[]`, 1–3 `series[]` (`len(refs) == len(axes)`). `pillars`: 3–6 labeled `items[]` with optional `ref`, `summary`, `points[]`. `hub`: `core` + 4–8 `nodes[]` (`group: "hard" \| "soft" \| "primary" \| "secondary"`). |
| **4. Process, gate & bottleneck flows** | `flow`: `form: "chevron" \| "stage-gate" \| "funnel" \| "sipoc" \| "value-chain"` | `chevron`: ≥ 2 `stages[]`. `stage-gate`: ≥ 2 `stages[]` with ≥ 1 `gate` containing `condition` (and optional `threshold_ref`, `kill_rule`). `funnel`: ≥ 2 `stages[]` with `ref`, optional `rate_ref`, `bottleneck: true`. `sipoc`: ≥ 1 row (`supplier`, `input`, `process`, `output`, `customer`, optional `requirement`). `value-chain`: ≥ 1 `support[]`, ≥ 2 `primary[]`, optional `margin`. |
| **5. Causal & force analysis** | `cause`: `form: "whys" \| "fishbone" \| "forces"` | `whys`: `symptom` + 2–5 `steps[]` (`root: true` on root cause). `fishbone`: `problem` + 3–6 `branches[]` (`category`, `causes[]`). `forces`: `change` + at least one driving (`push`/`pull`) and one restraining (`anxiety`/`habit`) side (or `gap: true`). |
| **6. Fit & prioritization canvases** | `canvas`: `form: "fit" \| "buckets" \| "scorecard"` | `fit`: `value_side` + `customer_side` + optional `matches[]`. `buckets`: 3–4 `columns[]` (`must`/`should`/`could`/`wont`/`neutral`). `scorecard`: 2–6 `objectives[]` with `key_results[]` (`target_ref`, optional `actual_ref`; `gap` instead of `target_ref` while the target is unknown). |
| **7. Multi-level decomposition trees** | `tree` (depth 1–3) | Extends `tree` (`root` + `children[]`) up to depth 3 below `root`; nodes may add `operator` (`"×" \| "+" \| "="`), `excluded: true`, and nested `children[]`. |
| **8. Slide macro-compositions** | `slide.composition` | `hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner` (plus `slide.layout` naming the hero `type` or chart `kind`). |

- **Licensing & attribution hygiene**: Present third-party frameworks (such as Value Proposition Canvas via `canvas` `form: "fit"`) in vibebiz's own original geometry and plain words, never copying third-party artwork or verbatim diagrams, and credit each card's origin in `frameworks[]`.

#### 3. `diagram-design` precedence (coexistence rule)

1. When a rendered `diagram-design` SVG exists for a slide and `slide.layout` is `"diagram"` or omitted, the rendered SVG takes the hero slot.
2. When `slide.layout` explicitly names a native block (for example `matrix`, `waterfall`, `radar`, `flow`, `cause`, `canvas`), the native block takes the hero slot; do not duplicate the same framework as both a rendered SVG and a native block on that slide.
3. When `diagram-design` is absent, native framework blocks render directly on their slides; any separate custom diagram brief (whose content is not already rendered by a native block) keeps its `"chưa có sơ đồ"` / `"no diagram"` fallback table.

#### 4. Complete 41-framework → visual mapping

During packaging, map every applied framework card in `coverage.md` automatically using this table (never prompt the user to pick a chart type, block form, or slide composition). Where a card is named follows `core/package.md` §6 rule 4 (the slide each of its categories feeds, which the package check enforces); the slide column below lists only those slides. Built-in writing rules (`Pyramid/SCQA` → slide order & `focus-banner`/`top-kpi-strip`; `Three scenarios` → Slide 7 `chart` `kind: "range"` or `"bar"`) still apply automatically without entering `frameworks[]`.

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

## 3. Tech view

The tech view is for the internal tech team and keeps the requirement's structure so they can start planning from it. Its sections, in this order:

1. **Business context**: a short summary of the problem, the outcome and the chosen alternative, so a developer knows why before what.
2. **User stories**: every story in priority order with its Given, When, Then scenarios, and the edge cases.
3. **Requirements**: the functional requirements with their `FR-###` ids, and what is out of scope.
4. **Key entities**: the things the idea keeps or uses and their facts, in business words.
5. **Success criteria**: with their `SC-###` ids and figures.
6. **Assumptions**: from the requirement, when it has any.
7. **AI fit**: rule, automation or AI; the data available; the cost of a wrong answer; where a person approves. When the idea uses no AI, say so in one line.
8. **Non-functional needs in plain words**: number of users, peak hours, store connectivity, devices, how fresh data must be.
9. **Glossary**: every term with its plain meaning.
10. **Open questions**, split into blocking and non-blocking, each with its owner and what it unblocks. Show an owner written `user` (a no-answer run's confirmation) as the idea's owner in the idea's language, "chủ ý tưởng" in Vietnamese, never the bare field value.

A tech section that shows a block from a board slide carries a whole copy of it: every item, row, column, step, axis, branch, node, key result, threshold, gap and estimate label, in the order of the board block's data, never a shortened version. Link every copy explicitly: give the board block an `id` that no other board block uses (for example `s2-line`), and set the tech block's `mirror_of` to that id; the copy keeps the board block's `type`, `kind` and `form`. A tech block that shows only some of a board block's figures, or adds others, is a different block: give it no `mirror_of`. The package check compares only linked pairs and requires every field to match, the title included, except `place`, `id` and `mirror_of`, and the board's estimate label to stay on the copy or its section when the board block shows an estimate. The tech template lays the copy out as tables and lists.

Use the section ids that the tech requirements template defines for these sections, so the package check can find them. Keep the requirement's ids (`FR-###`, `SC-###`, `D-###`, `A-###`, `Q-###`) unchanged; never renumber. The requirement snapshot (`exports/spec.md`) ships alongside, as an exact copy of the idea's `spec.md`: its Spec Kit headings stay in English in every language.

## 4. Look and layout

- **Brand order.** Colors and fonts come from the first of: the brand profile of the companion diagram-design plugin; the company colour (and font) recorded in the workspace's ground rules; otherwise the templates' default, the Finolabs palette, violet in the board view and mint in the tech view. `references/core/package.md` §6 writes the chosen values to `theme`; the template derives the missing shades and keeps every colour readable. No logo appears in the views, diagrams included: diagram-design is asked to draw without the logo or wordmark. Never invent a palette or apply an organization's brand from memory.
- **Diagrams** come from the diagram briefs, rendered by diagram-design as SVG and embedded. Without diagram-design, the slot shows a table with a "no diagram" note (in Vietnamese "chưa có sơ đồ"), and `references/core/companions.md` decides whether the user is offered the setup; never draw a substitute.
- **Calm and readable**: generous white space, one idea per slide, a consistent order of title, message, evidence, source line. No decorative images, clip art or stock photos. Both templates support light and dark mode; do not override it.
- **Natural wording.** Edit Vietnamese for natural reading before delivery (the writing rules' style section): no word-for-word translation, no stacked nouns, no English where a common Vietnamese word exists.

## 5. Charts

1. **Choose the chart for the question**: change over time as `line` or `bar` in time order; comparison between options or scenarios as `bar` or `range`; part of a whole as `stacked` (or a pie only with five parts or fewer); ranking as sorted horizontal bars (`hbar`); cost/value bridges as `waterfall`; multi-metric before/after or pilot/control deltas as `slope`; KPI target tracking against bands as `bullet`; baseline to target as two bars, `slope`, or a line with `target` marked. Mark a goal or a cost the bars must clear with the chart's `target`, which names a figure. When a table answers the question more plainly, use the table.

   | Chart `kind` | Use when | Key fields (all figures via `numbers[]`) |
   |---|---|---|
   | `waterfall` | Cumulative bridges: TCO build-up, NPV cashflow, Cost of Inaction, Build/Buy/Partner ROI | `items[]` (≥ 2): `{label, ref, role?: "start" \| "delta" \| "total", sign?: 1 \| -1, highlight?}`, optional `better: "higher" \| "lower"` (rule 6). `start` and `total` anchor to zero. |
   | `hbar` | Ranked priorities, Pareto causes, or long Vietnamese item labels (RICE/ICE, top losses) | `items[]`: `{label \| caption, ref, highlight?}`, optional `sort: "desc" \| "asc" \| "none"`. |
   | `stacked` | Part-to-whole or 100% composition across categories (STP segments, TCO/budget breakdown) | `mode: "absolute" \| "percent"`, `series[]` (up to 5; the slide shows more than 5 as a table, so group the smallest first when a chart is wanted), `categories[]` (`refs[]` matching `series.length`). |
   | `range` | Low–Base–High interval spans and sensitivity ranges (3 scenarios on Slide 7) | `items[]`: `{label, low_ref, base_ref?, high_ref, highlight?}`. |
   | `slope` | Multi-metric Before → After or Pilot vs Control comparisons (`test-and-control-pilot`, Outcome) | `left_label`, `right_label`, `items[]` (≥ 2): `{label, from_ref, to_ref, highlight?}`. |
   | `bullet` | Actual vs target over 3 qualitative bands (OKR, SMART, Leading/Lagging KPIs) | `items[]`: `{label, actual_ref, target_ref, band_refs?: [poor_ref, ok_ref, good_ref], max_ref?, highlight?}`. |
2. **Every chart shows its source and period.** A `chart` block names a non-empty `source`, and every figure it plots comes from `numbers[]`, which carries the period. When the plotted figures span different periods, say so in the chart title.
3. **No 3D, no decoration**: no shadows, gradients or dual axes; bars start at zero; label values directly instead of relying on a legend where possible.
4. **Estimates look like estimates**: a chart of estimates carries the "not tech-reviewed" label like any other block, and assumed figures are marked as assumed.
5. **The chart's title is its takeaway**, as for slides.
6. **A waterfall's `better` says which way is good.** A step that moves the bridge the good way gets the accent colour, the other way the risk colour; omitted, an increase is good. Set it from what the idea's own files say about the figure: a cost, loss or delay the idea wants lower is `"lower"`; revenue, profit or customers it wants higher is `"higher"`. When the files do not say, omit it; the sign and the label are no evidence. Losses written as negative figures that rise towards zero already read right as `"higher"`.

## 6. Word limits

Count words as space-separated units (each Vietnamese syllable counts as one). The appendix and the tech view's structured lists (stories, requirements, glossary, open questions) are exempt.

| Element | Limit |
|---|---|
| Slide title | 12 words; 20 at most |
| Slide message | 20 words; 35 at most |
| Body text on one board slide: the message plus `text`, `list` and `callout` blocks; labels, captions, card and cell text, figure source lines and table cells not counted | about 25 words; the template moves text past 30 words to the footer notes |
| Text in one card, cell, tile caption or chip | 8 words |
| A table on a board slide | 5 rows and 4 columns; longer tables go to the appendix |
| A paragraph in the tech view | 80 words |

When the content does not fit, cut words, never facts: move detail to the appendix or the tech view rather than drop it.

## 7. Before handing over

Check each output against this list; the package check verifies the structural items in code, and the rest are yours to check:

- every slide 1–9, the appendix and every tech section is present or listed in `gaps`;
- every slide has a takeaway title and one message within the word limits;
- every slide and section names its `source_fields`;
- every figure is referenced by id and carries source, period and label, and no figure value is typed into text;
- every chart names its source and period;
- estimate labels match `estimate_status`;
- every tech copy of a board block names it with `mirror_of`, the board block's unique `id`, and is a whole copy with the same title (§3);
- every framework applied is named on the slide or section its category feeds;
- nothing is marked public or shared, and `links.md` lists the same links as `data.json`.
