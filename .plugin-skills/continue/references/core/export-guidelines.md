# Module: export guidelines

The rules every output follows: the board view, the tech view and their Google Slides and Docs versions. The package module reads this file before it builds `exports/data.json`. Each block's data shape, variants and fallback live in its part guide, `references/templates/exports/parts/<part>/guide.md`; open the guides of the blocks the deck uses and no others.

- **Writes**: nothing.
- **Fills**: the output rules and the look of the outputs.

Write everything the reader sees by `references/core/writing-rules.md`, in the idea's `language` (Vietnamese by default). Field names, ids and the fixed English label values in `data.json` stay as written in every language; the templates translate the labels for display.

## 1. One source, no new facts

1. **The idea folder is the only source.** Every slide and section is built from fields in the idea's files (`spec.md`, `plan.md`, `decisions.md`, `assumptions.md`, `open-questions.md`, `glossary.md`, the diagram briefs). List them in the slide's or section's `source_fields` by section heading or record id (`Outcome`, `Cost & Risk`, `FR-003`, `D-007`).
   **When** a slide or section has nothing on file, it names the place it would be filled from, the same field its `gaps[]` entry names (the `spec.md` heading, or the record file such as `open-questions.md`); the list is never empty and never cites a record id that is not on file.
2. **Add no facts.** Packaging rephrases and shortens; it never adds a number, a claim, a name, a date or a benefit the files do not hold, not even an obvious one. When a slide reads thin, it stays thin.
3. **Show every gap.** An empty field is never dropped and never papered over: it shows as "not yet clarified" ("chưa làm rõ"). A whole slide or section with nothing on file is listed in `gaps` as `{field, slide}` or `{field, section}`; a single empty field inside a slide is a `gap` block naming the field and listed in `gaps[]`. Every gap analyze listed for the outputs appears.
4. **One value per figure.** Every number lives once in `numbers[]` as `{id, value, unit, source, period, label}`, a money `unit` in its short form ("triệu đ", "tỷ đ"), since a long one breaks a large figure over two lines. `label`: `measured` when the files name the report or count it comes from; `confirmed` when the user vouches for it without one; `assumed` when someone stated or estimated it, or it is marked not verified; `projected` when worked out from other figures, with `basis` saying how (no other label takes `basis`). Slides and sections name it only by id: `figure_id`, `figure_ids`, `refs[]`, `band_refs[]`, `ref`, any field ending in `_ref`, or a `{{<id>}}` token in text. Never type a figure's value into text, so the two views can never show two values. A figure without source or period on file is a gap, not a figure.
5. **Label estimates.** A cost, effort, resource, return or other estimate is a figure with `estimate: true`. Without the document (`idea.estimate_status` `not-applicable`, no `tech` key) no element carries `estimate_label`; the sources page names every assumed or projected figure. With it, while `idea.estimate_status` is `not-tech-reviewed`, every slide, section or block that shows one carries `estimate_label: "not tech-reviewed"` (shown as "chưa qua kỹ thuật thẩm định"): on the element itself or on its slide or section. A label on one block does not cover its slide or the other blocks, so a slide whose title or message shows an estimate is labelled itself. After a recorded tech review sets `tech-reviewed`, no element carries it in the next export.
6. **Draft means draft.** A package below readiness sets `idea.draft` to `true`; every gap is labelled and every page shows that it is a draft.
7. **Private only.** Nothing in `data.json` or any output is marked public or shared. Artifacts are published private; vibebiz never shares an output and never makes an image or file public to place it in Slides or Docs. When an image cannot be inserted privately, use a table plus the link to the diagram in the Artifact.

## 2. Board view: answer first

Lead with the answer and support it after (the pyramid principle / SCQA): the deck opens with the decision requested, and each slide states its point before its evidence (situation, complication, question and answer in that order inside a slide only when the slide needs the background). This is a writing rule, not a framework card: never list it in `frameworks[]`.

- **Written for its reader**: every slide follows `references/core/writing-rules.md` §2 "Written for its reader".
- **One message per slide.** `message` is one sentence, with no line break and no second point. A second message belongs on another slide or in the appendix.
- **The title states the takeaway**: the conclusion the board should remember, as a full sentence with its key figure where one exists ("Mỗi tháng mất {{N-02}} vì khách chờ trả lời quá lâu"; a token prints its unit, so never write the unit after it), never a topic label ("Vấn đề", "Chi phí").
- **Everything on the slide supports the title.** Blocks that do not move to the appendix.
- **Cover and closing.** The deck opens with a cover page built from the idea (title, the decision slide 1 asks for, version, draft and estimate state); it needs no data of its own. It ends with a closing page only when `board.closing` holds the board's decision (`references/core/package.md` §6). Page numbers count every board page.

### Slide map

Nine slides plus an appendix, in this order, `n` 1 to 9 then `"appendix"`. The categories column says which coverage categories feed each slide, which decides where a framework's result appears.

| n | Slide | Draws on | Categories | Hero (`layout`) and supporting blocks |
|---|---|---|---|---|
| 1 | Decision requested: what, how much, by when | `plan.md` Decision requested, Cost & Risk | M | `figures` (`number`), the amount to approve first, then two to four tiles; a `deadline` with the decision date; `timeline` `steps` for the next decision points |
| 2 | The problem and what it costs today | Problem & Why | A, B | `ratio`; a `figures` tile and a `callout` (`tone: "risk"`) for the root cause, both `place: "hero"`; a line `chart` with `target` the goal; `list` `chips` for the causes |
| 3 | The outcome: drivers, baseline to target, guardrails | Outcome, Success Criteria | C, O | `compare` `bars`; a `tree` (the driver the idea moves `highlight`ed); a `callout` for the guardrail |
| 4 | Alternatives: do nothing, fix the process, buy, build | Alternatives | D | `options`, one row per alternative; its guide sets `measure` |
| 5 | Proposed solution: the journey before and after | Alternatives (chosen), User Story 1, AI-fit | E, F | `journey` |
| 6 | First release and what comes later | User Scenarios & Testing, Requirements (out of scope) | E | `compare` `cards`, `emphasis: 0` |
| 7 | Cost, resources and return in low, base and high scenarios | `plan.md` Size and scenarios, Cost & Risk | M | bar `chart` (`bars`), base `highlight`ed, `target` the cost; `list` `chips` for the project size |
| 8 | Risks, how it could fail, kill criteria | Cost & Risk, Outcome (kill criteria), dismissed risks | K, M | `meter` `gauge` on the kill threshold; `controls`, the stop rule marked `stop` |
| 9 | Pilot roadmap and decision points | `plan.md` Pilot roadmap and Organizational change | L | `timeline` `gantt` |
| appendix | Assumptions and open questions | `assumptions.md`, `open-questions.md` | all | assumptions as a `list`, open questions as `questions`, a `meter` `donut` for how much is clarified, and the weighed list |

- When the challenge concluded that the right answer is not to build (fix the process, buy or do nothing), the deck keeps the same map: slide 1 asks for that decision and slide 5 shows the process or purchase instead of a new system.
- **Frameworks.** Trace every framework applied to the idea (the card ids in each category's `frameworks` in `coverage.md`, and the planning cards the plan applied) in `frameworks[]` of the slide its category feeds as `{id, name, origin, result}`: `origin` credits the card's origin in the idea's language, `result` is its one-line finding. A framework whose categories feed no slide (data, integrations, non-functional needs, edge cases, terminology) is named in the tech section it feeds, or in the appendix without the document. Slides 1 to 9 carry no framework line: the appendix lists them all under "Frameworks used" from `board.frameworks`, which the pack command fills from the slides. A block drawn as a framework's own standard graphic keeps its normal title, and a title the user wrote stays.
- **The appendix** lists every assumption with whether it was tested and every open question with its owner and whether it blocks.
- **What vibebiz weighed.** Render `weighed[]` as a `list` titled “What vibebiz weighed for you” in the user's language, on the appendix and in the tech `open-questions` section, with the same items in both. Each displayed item is `<text> (<short reference>)`: the record id, or `Clarifications YYYY-MM-DD` from its `Session` heading for an answer or skip (the last occurrence if the line repeats); the complete reference stays in `weighed[].ref`. The board's appendix draws the reference beside the sentence; a weighed point used on slides 1 to 9 is the sentence alone.
- The template adds a trace page after the appendix (figures by kind, which slide uses which source, the fields each slide came from); it needs no blocks. The card count, axis positions and trace counts are drawn by the template, never typed.

### Blocks and layouts

This section shapes the board data and the fixed layout. How a designed deck looks is `references/core/deck-design.md`'s to decide.

Each slide is one infographic: an answer-first title, one hero visual, and at most two or three supporting blocks, from the slide map's row, with `layout` naming the hero. Fill a block only from figures and fields on file; when its content is missing, leave it out and show the gap instead of an empty shape. When content fits no row, use the plain blocks (`text`, `list`, `figures`, `table`) and the closest hero; never force content into a shape it does not have. Present third-party frameworks in vibebiz's own geometry and plain words, crediting each card's origin in `frameworks[]`.

`slide.composition` sets the body layout of slides 1 to 9, one of nine: `hero-side`, `hero-full`, `split-50`, `top-kpi-strip`, `bento`, `focus-banner`, `annotated`, `title-rail`, `statement` (the tech view ignores it). Left out, the template infers it from the hero. The pack command fills it from the framework map; set it yourself only to override the map for a reason the record gives.

**Framework map.** Each applied card is drawn by its block and layout below, on the slides its categories feed (the map lists them; `references/core/package.md` §6 rule 4) or in its tech section. Never ask the user to pick a chart type, block form or layout. Writing rules Pyramid/SCQA (slide order, `focus-banner` or `top-kpi-strip`) and Three scenarios (slide 7 `chart` `range` or `bar`) apply without entering `frameworks[]`. Each line: block, then `card` layout, slides, tech section. A review deck places a card by its `review_slides` in `references/templates/exports/parts/framework-map.json` instead (`references/core/review.md` §4).

- `canvas/buckets`: `moscow` hero-full, 6, requirements
- `canvas/fit`: `value-proposition-canvas` split-50, 5, user-stories
- `canvas/scorecard`: `okr` bento, 3, success-criteria
- `cause/fishbone`: `fishbone` hero-full, 2, business-context
- `cause/forces`: `jobs-to-be-done` split-50, 2, user-stories
- `cause/whys`: `five-whys` title-rail, 2, business-context
- `chart/bullet`: `leading-lagging` split-50, 3, success-criteria; `smart` hero-side, 3, success-criteria
- `chart/hbar`: `rice-ice` hero-side, 6, requirements
- `chart/slope`: `test-and-control-pilot` annotated, 7 8, success-criteria
- `chart/waterfall`: `cost-of-inaction` statement, 4 7, business-context; `npv` top-kpi-strip, 7, business-context; `tco` top-kpi-strip, 7, non-functional
- `flow/chevron`: `adkar` hero-full, 9, business-context; `kotter` hero-full, 9, business-context; `lean-dmaic` hero-full, 5 6, requirements
- `flow/funnel`: `stp` hero-side, 2 6, business-context; `theory-of-constraints` hero-side, 4, non-functional
- `flow/sipoc`: `sipoc` hero-full, 5, requirements
- `flow/stage-gate`: `stage-gate` hero-full, 7 9, business-context
- `flow/value-chain`: `value-chain` hero-full, 2, business-context
- `hub`: `mckinsey-7s` bento, 9, non-functional
- `journey`: `journey-map-service-blueprint` hero-full, 5 9, user-stories
- `matrix/heatmap`: `raci` hero-full, 2 9, non-functional
- `matrix/quadrant`: `ansoff` hero-side, 4, business-context; `cynefin` focus-banner, no slide, business-context; `kano` hero-side, 5 6, requirements; `pre-mortem` hero-side, 8, assumptions; `swot` split-50, 4 8, business-context
- `matrix/scatter`: `assumption-map` hero-side, 4 8, assumptions; `bcg-matrix` hero-side, 4 7, business-context; `value-effort` hero-side, 6, requirements
- `options`: `build-buy-partner-roi` bento, 4 7, business-context
- `pillars`: `balanced-scorecard` bento, 3, success-criteria; `marketing-mix-4p-7p` bento, 6 7, requirements; `pestel` bento, 8, business-context; `six-thinking-hats` bento, 4 8, business-context
- `radar`: `five-forces` hero-side, 4 8, business-context
- `tree`: `driver-tree` hero-full, 3, success-criteria; `issue-tree` hero-full, 2, business-context; `north-star-metric` top-kpi-strip, 3, success-criteria

**Diagrams beside native blocks.** A rendered `diagram-design` SVG takes the hero slot when `slide.layout` is `"diagram"` or omitted; when `slide.layout` names a native block, that block takes it, and the same framework is never drawn twice on one slide. Without diagram-design, native blocks render directly, and a brief whose content no native block shows keeps its "chưa có sơ đồ" fallback table.

## 3. Tech view

The tech view exists only when the user chose the document (`references/core/package.md` §4). It is for the people who build the idea and keeps the requirement's structure so they can start planning from it. Its sections, in this order:

1. **Business context**: the problem, the outcome and the chosen alternative, so a developer knows why before what.
2. **User stories**: every story in priority order with its Given, When, Then scenarios, and the edge cases.
3. **Requirements**: the functional requirements with their `FR-###` ids, and what is out of scope.
4. **Key entities**: the things the idea keeps or uses and their facts, in business words.
5. **Success criteria**: with their `SC-###` ids and figures.
6. **Assumptions**: from the requirement, when it has any.
7. **AI fit**: rule, automation or AI; the data available; the cost of a wrong answer; where a person approves. Without AI, one line saying so.
8. **Non-functional needs in plain words**: number of users, peak hours, store connectivity, devices, how fresh data must be.
9. **Glossary**: every term with its plain meaning.
10. **Open questions**, blocking and non-blocking, each with its owner and what it unblocks. An owner written `user` (a no-answer run's confirmation) shows as the idea's owner in the idea's language, "chủ ý tưởng" in Vietnamese.

A tech block that copies a board block is a whole copy: every item, row, column, step, axis, branch, node, key result, threshold, gap and estimate label, in the board block's order. Link it: the board block gets an `id` no other board block uses (for example `s2-line`), and the tech block's `mirror_of` names that id; the copy keeps the board block's `type`, `kind`, `form` and title. Only `place`, `id` and `mirror_of` may differ, and the board's estimate label stays on the copy or its section. A tech block that shows only some of a board block's figures, or adds others, is a different block with no `mirror_of`. The tech template lays copies out as tables and lists.

Use the section ids the tech template defines, so the package check finds them. Keep the requirement's ids (`FR-###`, `SC-###`, `D-###`, `A-###`, `Q-###`) unchanged. The requirement snapshot (`exports/spec.md`) is kept in every package as an exact copy of the idea's `spec.md`, announced only with the document; its Spec Kit headings stay in English in every language.

## 4. Look and layout

- **Brand order.** Colours and fonts come from the first of: the brand profile of the companion diagram-design plugin; the company colour (and font) in the workspace's ground rules; otherwise the default: a designed board deck takes its colours from the idea's subject (`references/core/deck-design.md` §2); every other view keeps the templates' Finolabs palette, violet in the board view and mint in the tech view.
  **When** packaging, `references/core/package.md` §6 writes the chosen values to `theme`; the template derives the missing shades and keeps every colour readable. No logo appears in the views, diagrams included: diagram-design is asked to draw without the logo or wordmark. Never write a palette you chose to `theme`, and never apply an organization's brand from memory.
- **Diagrams** come from the diagram briefs, rendered by diagram-design as SVG and embedded. Without diagram-design, a designed deck draws the slide's own trees, flows, timelines and matrices by `references/core/deck-design.md` §3; any other slot shows a table with a "no diagram" note ("chưa có sơ đồ"), and `references/core/companions.md` decides whether the user is offered the setup; never draw a substitute.
- **Calm and readable**: one idea per slide, a consistent order of title, message, evidence, source line; no decorative images, clip art or stock photos.
- **Natural wording.** Edit Vietnamese for natural reading before delivery (the writing rules' style section): no word-for-word translation, no stacked nouns, no English where a common Vietnamese word exists.

## 5. Charts

1. **Choose the chart for the question**: change over time as `line` or `bar` in time order; options or scenarios as `bar` or `range`; part of a whole as `stacked`; a ranking as `hbar`; a cost or value bridge as `waterfall`; before and after across measures, or pilot against control, as `slope`; KPI against target bands as `bullet`; baseline to target as two bars, `slope`, or a line with `target`. Mark a goal or a cost the bars must clear with the chart's `target`. When a table answers more plainly, use the table. Each kind's fields are in its part guide (`chart-<kind>`).
2. **Every chart shows its source and period.** A `chart` block names a non-empty `source` and `period`, and plots only figures from `numbers[]`. When the plotted figures span different periods, say so in the chart title.
3. **No 3D, no decoration**: no shadows, gradients or dual axes; bars start at zero; label values directly instead of relying on a legend where possible.
4. **Estimates look like estimates**: a chart of estimates carries the "not tech-reviewed" label like any other block.
5. **The chart's title is its takeaway**, as for slides.

## 6. Word limits

Count words as space-separated units (each Vietnamese syllable counts as one). The appendix and the tech view's structured lists (stories, requirements, glossary, open questions) are exempt.

| Element | Limit |
|---|---|
| Slide title | 12 words; 20 at most |
| Slide message | 20 words; 35 at most |
| Text in one card, cell, tile caption or chip | 8 words |
| A table on a board slide | 5 rows and 4 columns; longer tables go to the appendix |
| A paragraph in the tech view | 80 words |

Board body text has no fixed limit: fit is measured on the rendered slide, which marks text that overflows its slot and a footer that runs past its one line; the template never moves or cuts text. When content does not fit, cut words, never facts: move detail to the appendix or the tech view.
