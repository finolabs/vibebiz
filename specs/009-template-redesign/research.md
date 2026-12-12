# Research: Template redesign

**Feature**: `009-template-redesign` | **Plan**: [plan.md](plan.md) | **Spec**: [spec.md](spec.md)

Measured on 2026-12-11 in the worktree on branch `009-template-redesign` (base `origin/main` 9b6c009).

## Baselines

| Measure | Value | Source |
| --- | --- | --- |
| Export-path guidance words (SC-009 scope, spec 010 Q1) | 10,471 | `core/export-guidelines.md` 5,068; `core/package.md` §6–§9b 4,665 and §11 738 |
| Words packaging always loads (all) | 29,456 | `src/skills/package/SKILL.md` 1,195; `core/package.md` 10,972; `core/export-guidelines.md` 5,068; `core/plan.md` 3,922; `core/writing-rules.md` 2,520; `core/analyze.md` 2,284; `core/checklist.md` 1,887; `core/anti-sycophancy.md` 1,608 |
| Words in package §7 (write files, reference command) | 1,242 | `core/package.md` lines 175–256; the agent retypes a Python heredoc of about 60 lines each time it assembles |
| Built board deck | 531,794 bytes | `templates/exports/board-deck.html` |
| Built tech view | 472,287 bytes | `templates/exports/tech-prd.html` |
| Source parts | 49 folders | 43 blocks, 3 `lib-`, `core`, 3 views |

SC-006 (view size), SC-009 (guidance words) and SC-010 (packaging tokens) are judged against these numbers. The token baseline for SC-010 is taken in stage 2 by packaging the fictional example once in a fresh Claude Code session and reading the session's token count before any guidance change.

## R1. Where judgement ends and code begins (FR-031, FR-032)

- **Decision**: The model writes only `frameworks[]`, `title`, `message` and block content (text and figure references). Code fills `type/form`, `composition` and the variant from the framework map when the model left them out, assembles the views, measures fit and runs the package check, then prints one summary line per problem.
- **Rationale**: Framework choice, story order, titles, messages and challenge are the strategic logic Fio named as vibebiz's value; picking the part for a recorded framework is a table lookup. Today the agent does the lookup by reading a 41-row table and copying values, and retypes the assembly code.
- **Alternatives**: Let code also choose frameworks (rejected: that is the interview's judgement, spec 004). Keep the model filling every field (rejected: tokens on a lookup).

## R2. How the reference command ships (Principle V)

- **Decision (Fio, 2026-12-11, "Ship pack.py")**: Ship the reference command as one file, `templates/exports/pack.py` (Python 3.10 standard library), copied into `package`'s `references/` by the build, and have `core/package.md` §7 tell the agent to run it with `python3`. Sessions without a shell keep the file-tool path. The heredoc leaves `package.md`.
- **Rationale**: A file costs a one-line command; the heredoc costs about 60 lines of model output on every packaging. Principle V forbids *requiring* scripts or a shell; an optional file with a no-shell path keeps to its letter, but "Runtime behavior MUST be instructions and file operations" reads as a stronger line than today's inline snippet, so this is Fio's call and may want a constitution PATCH clarifying that an optional shipped script with a no-shell path is allowed.
- **Alternatives**: Keep the inline heredoc (no constitution question, keeps the cost). Move only mapping and fit into the heredoc (longer heredoc, more tokens).

## R3. Part guides (FR-029, FR-030)

- **Decision**: Each block part gets `guide.md` beside `part.json`: data shape, variants, when to use, fallback, one example object. The build copies it to `templates/exports/parts/<id>/guide.md`. `export-guidelines.md` keeps the shared rules (one source, answer first, slide map, look, word-fit, before handing over) and the framework map as a compact table; the 41-row prose moves to `parts/framework-map.json` read by code (R1) and to a short table for the no-shell path.
- **Rationale**: Material that only some decks need moves behind a pointer (writing-for-agents: disclose by branch). One guide per part is the single source for its shape, so the contract `exports.md` points to it instead of restating it.
- **Alternatives**: One guide per family (`chart`, `matrix`): fewer files but loads variants the deck does not use.

## R4. Coverage check (FR-027a, SC-011)

- **Decision**: A new check in `scripts/checks/` fails the build when any registered block key, layout name, cover/closing page, optional field or new working-page or tech element has no case in the guidance: for a block key, a `guide.md` and at least one framework-map row or a named general use; for a layout, a map row or a rule naming it; for a field, a line in package §6 naming the answer it comes from.
- **Rationale**: Turns "everything approved is reachable" into a red/green test.

## R5. Fonts (FR-021, FR-022)

- **Decision**: Subset at build time with `pyftsubset` (available on the maintainer's machine; never shipped) to Latin + Vietnamese, WOFF2, embedded as `data:` URLs in `shared.css`; CSP `font-src data:`. Font sources are the official OFL releases on GitHub (Be Vietnam Pro, IBM Plex Sans); Fio approved the download on 2026-12-11 ("Cho tải"); the files go under `assets/fonts/` with their licence.
- **Reserved Font Name**: IBM Plex Sans is licensed with the Reserved Font Name "Plex"; a subset is a Modified Version under the OFL, so the subset's font name table and the CSS `font-family` use another name (`VB Sans`), and the notice credits IBM Plex Sans as its origin. Be Vietnam Pro declares no Reserved Font Name.
- **Rationale**: Zero network requests (SC-005). Subset size is measured against SC-006 before and after.

## R6. Stage order and release

- **Decision**: Four stages as the spec's Assumptions say. Stage 2 carries everything a user's agent needs for new decks (US2, US8, US9), so a PATCH release after stage 2 gives users the new decks.
- **Rationale**: Fio's goal is users' agents packaging the new decks; stages 3–4 do not block that.

## R7. Mocks as reference

- **Decision**: Each task names its mock: `.finolabs/mocks/v2-part2a/`, `.finolabs/mocks/v2-part2b/`, `.finolabs/mocks/v4-part1/` (git-ignored, maintainer-local). UI review compares the shipped render with the mock render side by side.

## R8. Demo data for checks

- **Decision**: The fictional example plus the three gallery sets `scripts/readme_gallery_data/w1|w2|w3.json`; the six real demo cases exist only as images and are used by eye, not as fixtures.

## SC-009 measure (T032)

Counted as whitespace-separated tokens (`wc -w`, the baseline's method): `core/export-guidelines.md` whole, plus `core/package.md` from the `## 6.` heading up to `## 10.` and from `## 11.` up to `## 12.`.

| | export guidelines | package §6–§9b | package §11 | total |
|---|---|---|---|---|
| Baseline (9b6c009) | 5,068 | 4,665 | 738 | 10,471 |
| Before the cut (5e80f3f, after 2d-A's §6 additions) | 5,062 | 4,991 | 738 | 10,791 |
| After the cut | 2,905 | 1,650 | 674 | 5,229 |
| After the PR 79 review fixes (slide 4 points to the options guide's `measure` rule; §6 names `board.slides[].composition`) | 2,909 | 1,648 | 674 | 5,231 |
| After the PR 79 re-review (§6 `board.closing` names its `export_version`) | 2,909 | 1,652 | 674 | 5,235 |

5,229 is 49.9% of the baseline, under the 5,235 the spec allows. What left the always-loaded set went to the part guides (one per block, opened only for the blocks a deck uses), `core/package-branches.md` (opened only on the branch a step names: brand theme, no shell, Google, PDF, PowerPoint and Word), the pack command, and merges of duplicated rules (export guidelines §1 now holds what package §6 rules 1, 2, 3, 5 and 6 restated; package §11 holds the export guidelines' own checklist).

## Rule trace

T033 (FR-032), 11/12/2026: every bullet or numbered rule of `core/export-guidelines.md` and `core/package.md` §6–§9b and §11 as they stood before the cut (seed `.finolabs/briefs/009-rule-trace.seed.tsv`, line numbers of that seed), with where it lives now. Dispositions: **kept** (same rule, maybe moved or reworded), **merged** (one source now holds it and the old place points there), **guide** (a part guide holds it), **code** (a mechanical step `templates/exports/pack.py` runs; the no-shell path keeps it as text). None is dropped.

No judgement step moved to code: choosing the frameworks and their order (export guidelines §2 "Frameworks", package §6 rule 4), the answer-first order, titles and messages (§2), the challenge of weak claims (package §§2–3, untouched), and open questions with owners (§3 item 10, the appendix) stay with the model. Code does only the map lookup, assembly, read-back, fit estimate and the package check.

| Old place | Rule (start) | Disposition | New place |
|---|---|---|---|
| `core/export-guidelines.md:14` | 1. **The idea folder is the only source.** Every slide and section is… | kept | core/export-guidelines.md §1 rule 1 (with the source-naming detail of package §6 rule 6 merged in) |
| `core/export-guidelines.md:15` | 2. **Add no facts.** Packaging rephrases and shortens; it never adds a… | kept | core/export-guidelines.md §1 rule 2 |
| `core/export-guidelines.md:16` | 3. **Show every gap.** An empty field is never dropped and never paper… | kept | core/export-guidelines.md §1 rule 3 (with package §6 rule 5 merged in) |
| `core/export-guidelines.md:17` | 4. **One value per figure.** Every number lives once in `numbers[]` as… | kept | core/export-guidelines.md §1 rule 4 (with package §6 rules 1, 2 merged in) |
| `core/export-guidelines.md:18` | 5. **Label estimates until the tech team reviews them.** A cost, effor… | kept | core/export-guidelines.md §1 rule 5 (with package §6 rules 1, 2 merged in) |
| `core/export-guidelines.md:19` | 6. **Draft means draft.** A package below readiness sets `idea.draft`… | kept | core/export-guidelines.md §1 rule 6 |
| `core/export-guidelines.md:20` | 7. **Private only.** Nothing in `data.json` or any output is marked pu… | kept | core/export-guidelines.md §1 rule 7 |
| `core/export-guidelines.md:26` | - **One message per slide.** `message` is one sentence, with no line b… | kept | core/export-guidelines.md §2 |
| `core/export-guidelines.md:27` | - **The title states the takeaway.** `title` is the conclusion the boa… | kept | core/export-guidelines.md §2 |
| `core/export-guidelines.md:28` | - **Everything on the slide supports the title.** Blocks that do not s… | kept | core/export-guidelines.md §2 |
| `core/export-guidelines.md:47` | - When the challenge concluded that the right answer is not to build (… | kept | core/export-guidelines.md §2 "Slide map" (bullets under the table) |
| `core/export-guidelines.md:48` | - **Frameworks**: name every framework applied to the idea (the card i… | kept | core/export-guidelines.md §2 "Slide map" (bullets under the table) |
| `core/export-guidelines.md:49` | - **The appendix** lists every assumption with whether it was tested a… | kept | core/export-guidelines.md §2 "Slide map" (bullets under the table) |
| `core/export-guidelines.md:80` | - `hero-side` (default): primary hero visual on the left/main column w… | merged | core/export-guidelines.md §2 "Blocks and layouts" (the nine names); each layout's look is in board.css; the per-card choice is parts/framework-map.json |
| `core/export-guidelines.md:81` | - `hero-full`: full-width hero canvas for wide timelines, journeys, ma… | merged | core/export-guidelines.md §2 "Blocks and layouts" (the nine names); each layout's look is in board.css; the per-card choice is parts/framework-map.json |
| `core/export-guidelines.md:82` | - `split-50`: balanced 50/50 two-column comparison (opposing forces, f… | merged | core/export-guidelines.md §2 "Blocks and layouts" (the nine names); each layout's look is in board.css; the per-card choice is parts/framework-map.json |
| `core/export-guidelines.md:83` | - `top-kpi-strip`: 2–4 summary KPI tiles across the top band above a p… | merged | core/export-guidelines.md §2 "Blocks and layouts" (the nine names); each layout's look is in board.css; the per-card choice is parts/framework-map.json |
| `core/export-guidelines.md:84` | - `bento`: symmetric multi-card grid (3–6 pillars, scorecards, balance… | merged | core/export-guidelines.md §2 "Blocks and layouts" (the nine names); each layout's look is in board.css; the per-card choice is parts/framework-map.json |
| `core/export-guidelines.md:85` | - `focus-banner`: high-contrast executive decision or context callout… | merged | core/export-guidelines.md §2 "Blocks and layouts" (the nine names); each layout's look is in board.css; the per-card choice is parts/framework-map.json |
| `core/export-guidelines.md:88` | - `hero-full`: when the hero block is `journey`, `timeline` (`form: "g… | code | inferred by the board template (view-board inferComposition); the pack command fills `composition` from the map first |
| `core/export-guidelines.md:89` | - `split-50`: when the hero block is `cause` (`form: "forces"`) or `ca… | code | inferred by the board template (view-board inferComposition); the pack command fills `composition` from the map first |
| `core/export-guidelines.md:90` | - `hero-side`: all other cases (preserves backward compatibility with… | code | inferred by the board template (view-board inferComposition); the pack command fills `composition` from the map first |
| `core/export-guidelines.md:107` | - **Licensing & attribution hygiene**: Present third-party frameworks… | kept | core/export-guidelines.md §2 "Blocks and layouts" |
| `core/export-guidelines.md:111` | 1. When a rendered `diagram-design` SVG exists for a slide and `slide.… | kept | core/export-guidelines.md §2 "Diagrams beside native blocks" |
| `core/export-guidelines.md:112` | 2. When `slide.layout` explicitly names a native block (for example `m… | kept | core/export-guidelines.md §2 "Diagrams beside native blocks" |
| `core/export-guidelines.md:113` | 3. When `diagram-design` is absent, native framework blocks render dir… | kept | core/export-guidelines.md §2 "Diagrams beside native blocks" |
| `core/export-guidelines.md:167` | 1. **Business context**: a short summary of the problem, the outcome a… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:168` | 2. **User stories**: every story in priority order with its Given, Whe… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:169` | 3. **Requirements**: the functional requirements with their `FR-###` i… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:170` | 4. **Key entities**: the things the idea keeps or uses and their facts… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:171` | 5. **Success criteria**: with their `SC-###` ids and figures.… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:172` | 6. **Assumptions**: from the requirement, when it has any.… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:173` | 7. **AI fit**: rule, automation or AI; the data available; the cost of… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:174` | 8. **Non-functional needs in plain words**: number of users, peak hour… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:175` | 9. **Glossary**: every term with its plain meaning.… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:176` | 10. **Open questions**, split into blocking and non-blocking, each wit… | kept | core/export-guidelines.md §3 |
| `core/export-guidelines.md:184` | - **Brand order.** Colors and fonts come from the first of: the brand… | kept | core/export-guidelines.md §4 |
| `core/export-guidelines.md:185` | - **Diagrams** come from the diagram briefs, rendered by diagram-desig… | kept | core/export-guidelines.md §4 |
| `core/export-guidelines.md:186` | - **Calm and readable**: generous white space, one idea per slide, a c… | kept | core/export-guidelines.md §4 "Calm and readable" (light and dark mode left to the templates: a no-op for the agent) |
| `core/export-guidelines.md:187` | - **Natural wording.** Edit Vietnamese for natural reading before deli… | kept | core/export-guidelines.md §4 |
| `core/export-guidelines.md:191` | 1. **Choose the chart for the question**: change over time as `line` o… | guide | core/export-guidelines.md §5 rule 1 (choice by question); per-kind fields to parts/chart-*/guide.md; "pie" to chart-stacked guide |
| `core/export-guidelines.md:201` | 2. **Every chart shows its source and period.** A `chart` block names… | kept | core/export-guidelines.md §5 rules 2-5 |
| `core/export-guidelines.md:202` | 3. **No 3D, no decoration**: no shadows, gradients or dual axes; bars… | kept | core/export-guidelines.md §5 rules 2-5 |
| `core/export-guidelines.md:203` | 4. **Estimates look like estimates**: a chart of estimates carries the… | kept | core/export-guidelines.md §5 rules 2-5 |
| `core/export-guidelines.md:204` | 5. **The chart's title is its takeaway**, as for slides.… | kept | core/export-guidelines.md §5 rules 2-5 |
| `core/export-guidelines.md:205` | 6. **A waterfall's `better` says which way is good.** A step that move… | guide | parts/chart-waterfall/guide.md Shape (`better`) |
| `core/export-guidelines.md:225` | - every slide 1–9, the appendix and every tech section is present or l… | merged | core/package.md §11 rules 1-12 (one list; the export-guidelines copy was a duplicate) |
| `core/export-guidelines.md:226` | - every slide has a takeaway title and one message within the word lim… | merged | core/package.md §11 rules 1-12 (one list; the export-guidelines copy was a duplicate) |
| `core/export-guidelines.md:227` | - every slide and section names its `source_fields`;… | merged | core/package.md §11 rules 1-12 (one list; the export-guidelines copy was a duplicate) |
| `core/export-guidelines.md:228` | - every figure is referenced by id and carries source, period and labe… | merged | core/package.md §11 rules 1-12 (one list; the export-guidelines copy was a duplicate) |
| `core/export-guidelines.md:229` | - every chart names its source and period;… | merged | core/package.md §11 rules 1-12 (one list; the export-guidelines copy was a duplicate) |
| `core/export-guidelines.md:230` | - estimate labels match `estimate_status`;… | merged | core/package.md §11 rules 1-12 (one list; the export-guidelines copy was a duplicate) |
| `core/export-guidelines.md:231` | - every tech copy of a board block names it with `mirror_of`, the boar… | merged | core/package.md §11 rules 1-12 (one list; the export-guidelines copy was a duplicate) |
| `core/export-guidelines.md:232` | - every framework applied is named on the slide or section its categor… | merged | core/package.md §11 rules 1-12 (one list; the export-guidelines copy was a duplicate) |
| `core/export-guidelines.md:233` | - nothing is marked public or shared, and `links.md` lists the same li… | merged | core/package.md §11 rules 1-12 (one list; the export-guidelines copy was a duplicate) |
| `core/package.md:148` | - `framework_trace`: write `true` on every export or re-export after c… | kept | core/package.md §6 top level |
| `core/package.md:149` | - `idea`: `id`, `title`, `language` from `coverage.md`; `version` toda… | kept | core/package.md §6 top level |
| `core/package.md:150` | - `board.slides[]`: the nine slides and the appendix of the export gui… | kept | core/package.md §6 top level |
| `core/package.md:151` | - `tech.sections[]`: the tech view's sections, in order, with the sect… | kept | core/package.md §6 top level |
| `core/package.md:152` | - `numbers[]`: every figure used anywhere, once, `{id, value, unit, so… | kept | core/package.md §6 top level |
| `core/package.md:153` | - `diagrams[]`: one entry per brief placed in the outputs, `{id, messa… | kept | core/package.md §6 top level |
| `core/package.md:154` | - `gaps[]`: one entry per field shown as "not yet clarified": `{field,… | kept | core/package.md §6 top level |
| `core/package.md:155` | - `links`: `{board_artifact, tech_artifact, slides, docs}`, each an `h… | kept | core/package.md §6 top level |
| `core/package.md:156` | - `theme` (only when a brand is on file), by the brand order in `refer… | kept | core/package.md §6 top level `theme` line, detail to core/package-branches.md §6a |
| `core/package.md:157` | 1. **diagram-design brand profile**, when the companion is available i… | kept | core/package-branches.md §6a (branch: only when a brand is on file) |
| `core/package.md:158` | 2. **Ground-rules brand**, when `constitution.md` holds `brand.color`:… | kept | core/package-branches.md §6a (branch: only when a brand is on file) |
| `core/package.md:159` | 3. **Neither**: no `theme` key; the templates show their default look.… | kept | core/package-branches.md §6a (branch: only when a brand is on file) |
| `core/package.md:165` | 1. **Figures by id only.** Slides, sections and blocks name a figure t… | merged | core/export-guidelines.md §1 rule 4; core/package.md §6 keeps a pointer line under the same rule number; checked in code by the pack command (package check) |
| `core/package.md:166` | 2. **Estimates labelled.** While `estimate_status` is `not-tech-review… | merged | core/export-guidelines.md §1 rule 5; core/package.md §6 keeps a pointer line under the same rule number; checked in code by the pack command (package check) |
| `core/package.md:167` | 3. **Charts.** Every `chart` block names a non-empty `source` and a `p… | merged | core/export-guidelines.md §5 rule 2; core/package.md §6 keeps a pointer line under the same rule number; checked in code by the pack command (package check) |
| `core/package.md:168` | 4. **Trace frameworks and what vibebiz weighed.** For each card applie… | kept | core/package.md §6 rules 4 and 7 |
| `core/package.md:169` | - Add a top-level `weighed[]` when there are recorded items to show. I… | kept | core/package.md §6 rules 4 and 7 |
| `core/package.md:170` | 5. **Gaps shown.** Every element with nothing on file is a `gap` block… | merged | core/export-guidelines.md §1 rule 3; core/package.md §6 keeps a pointer line under the same rule number; checked in code by the pack command (package check) |
| `core/package.md:171` | 6. **Sources named.** Every slide and section lists its `source_fields… | merged | core/export-guidelines.md §1 rule 1; core/package.md §6 keeps a pointer line under the same rule number; checked in code by the pack command (package check) |
| `core/package.md:172` | 7. **Decisions shown are business decisions.** Leave out the address-f… | kept | core/package.md §6 rules 4 and 7 |
| `core/package.md:173` | 8. **Automatic visual layout & presentation hints.** Select visual blo… | code | core/package.md §6 rule 8: the model names the card; pack.py fills type, form and composition from parts/framework-map.json (no-shell: the short map in core/export-guidelines.md §2) |
| `core/package.md:177` | 1. **Move the previous set first.** If `exports/` holds any of `board-… | kept | core/package.md §7 steps 1-2 |
| `core/package.md:178` | 2. **Requirement copy.** Copy the idea's `spec.md` unchanged to `expor… | kept | core/package.md §7 steps 1-2 |
| `core/package.md:179` | 3. **Data file, checked first.** Write `exports/data.json` as valid UT… | code | core/package.md §7 step 3 and 4: pack.py runs the package check before any page; fix loop kept with the model |
| `core/package.md:180` | 4. **HTML views.** Assemble `board-deck.html` and `tech-prd.html` fres… | code | pack.py --idea (assembly); core/package.md §7 step 4 keeps the run and the summary actions |
| `core/package.md:182` | 1. **Keys.** In the view's own data (`board.slides` for the deck, `tec… | kept | core/package-branches.md §7a steps 1-3 (no-shell path); same steps in pack.py |
| `core/package.md:183` | 2. **Parts.** Join the `core` list, the lists `blocks` gives for those… | kept | core/package-branches.md §7a steps 1-3 (no-shell path); same steps in pack.py |
| `core/package.md:184` | 3. **Fill the shell**, each placeholder once: `SHARED_CSS` with the pa… | kept | core/package-branches.md §7a steps 1-3 (no-shell path); same steps in pack.py |
| `core/package.md:254` | 5. **Read back.** Open each HTML file and confirm: exactly one `vibebi… | code | pack.py read-back; written out in core/package-branches.md §7a "Read back" and core/package.md §11 rule 9 |
| `core/package.md:260` | - **First version**: create each Artifact, private, and record its add… | kept | core/package.md §8 |
| `core/package.md:261` | - **Later versions**: update the existing Artifact at the address in t… | kept | core/package.md §8 |
| `core/package.md:262` | - **Artifacts unavailable** in this session: keep the HTML files in th… | kept | core/package.md §8 |
| `core/package.md:268` | 1. Write from `data.json` through the Google Slides or Docs tool or sk… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:269` | 2. Show each figure by its value from `numbers[]` with its source, per… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:270` | 3. **Diagrams**: insert an image only when the connector accepts it wi… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:289` | 4. **Later versions**: create a new file for the new version and leave… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:290` | 5. Never change the file's sharing. Record its address in `links.slide… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:291` | 6. When the connector fails midway, say what was written and what was… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:292` | 7. **Antigravity: the official `gslides` and `gdocs` skills.** Run eac… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:293` | - Slides: `gslides mutate create --title '<title>'`, then one `gslides… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:294` | - Docs: write the tech view as Markdown (one heading per `tech.section… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:295` | - Read each new file back (`gslides readonly read-all`, `gdocs readonl… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:296` | 8. **A host whose Google tools have other names** (Codex's Google plug… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:297` | - Slides: create a presentation with a title in the user's own Drive;… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:298` | - Docs: create a document with a title in the user's own Drive from th… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:299` | - Check every figure read back against `data.json` before recording ea… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:300` | - When a role has no matching tool, treat it as a missing Google tool… | kept | core/package-branches.md §9 (branch: Google Slides and Docs chosen) |
| `core/package.md:306` | 1. **Print** after section 10 step 2, when the page holds its final li… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:307` | - its own browser tool, when that can save the open page as a PDF with… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:308` | - a Chromium browser on this machine, from one throwaway command with… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:311` | 2. **Check** the file before anyone hears of it, page by page and by l… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:312` | - it opens, and its paper is the view's own (the deck 338.67 × 190.5 m… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:313` | - the deck has one page per slide in order, and the appendix starts on… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:314` | - nothing is cut off, overlapping or blank;… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:315` | - every figure the view shows is there with its label, and so are each… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:316` | 3. **One more print** when a check fails for a reason a second print c… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:317` | 4. Save it as `exports/board-deck.pdf` or `exports/tech-prd.pdf`.… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:318` | 5. **No PDF from this session** (no browser, a block or a decline, or… | kept | core/package-branches.md §9a (branch: PDF chosen) |
| `core/package.md:324` | 1. **Hand over** two files in scratch space and nothing else: the vers… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:325` | - Use only what the brief holds: no added fact, number, name, picture,… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:326` | - Keep every slide or section and its order: nine slides and the appen… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:327` | - Figures exactly as written, each with its source, period and label o… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:328` | - Where the web view has a chart, a native chart or a table with the s… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:329` | - Make one local file. Create no hosted copy, upload nothing, share no… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:330` | 2. **Read the file back** with the companion's reader or by unpacking… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:331` | - it opens and is the right type;… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:332` | - every slide 1 to 9 and the appendix, or every tech section, is there… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:333` | - every figure of that view appears with its value, unit, source, peri… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:334` | - every visible text and picture comes from the brief: no other name,… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:335` | - every gap, estimate label and draft mark is where the brief has it;… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:336` | - the same holds for what a slide or page does not show: speaker notes… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:337` | - the only web addresses, linked pictures and files included, are thos… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:338` | 3. **One repair** by the companion. A file that still fails, cannot be… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:339` | 4. Save a passing file as `exports/board-deck.pptx` or `exports/tech-p… | kept | core/package-branches.md §9b (branch: PowerPoint or Word chosen) |
| `core/package.md:350` | 1. Every slide 1 to 9, the appendix and every tech section listed in s… | kept | core/package.md §11 rule 1 |
| `core/package.md:351` | 2. Every figure referenced anywhere exists in `numbers[]` once, with s… | kept | core/package.md §11 rule 2 |
| `core/package.md:352` | 3. Every slide has a non-empty title that states the takeaway and one… | kept | core/package.md §11 rule 3 |
| `core/package.md:353` | 4. Every chart names its source and period.… | kept | core/package.md §11 rule 4 |
| `core/package.md:354` | 5. While `not-tech-reviewed`, every element that shows an estimate car… | kept | core/package.md §11 rule 5 (estimate search kept, shortened) |
| `core/package.md:355` | 6. Every `FR-###` and `SC-###` the tech view names exists in `spec.md`… | kept | core/package.md §11 rule 6 |
| `core/package.md:356` | 7. `links.md` lists exactly the addresses in `links`, and no address a… | kept | core/package.md §11 rule 7 |
| `core/package.md:357` | 8. `exports/spec.md` is identical to the idea's `spec.md`, and its Spe… | kept | core/package.md §11 rule 8 |
| `core/package.md:358` | 9. The HTML read-back of section 7 passes for both files.… | kept | core/package.md §11 rule 9 |
| `core/package.md:359` | 10. Validate every new export and re-export with `python3 scripts/chec… | code | core/package.md §11 rule 10: pack.py runs the package check in `--new-export` mode; the trace and weighed checks stay on every host |
| `core/package.md:360` | 11. Every tech block that copies a board block names it: the board blo… | kept | core/package.md §11 rule 11 |
| `core/package.md:361` | 12. The rest of the export guidelines' list before handing over.… | merged | core/package.md §11 rule 12 (the export guidelines' list merged into §11) |
| `core/package.md:362` | 13. Every PDF, PowerPoint or Word file this run made passed its check… | kept | core/package.md §11 rule 13 |
| `core/package.md:363` | 14. Section 3 is done in this run, except for one more format with no… | kept | core/package.md §11 rule 14 |
| `core/package.md` §6 rule 9 (2d-A) | Optional fields from the record only: section, closing, name, publication, locator; block fields | kept | core/package.md §6 rule 9; block fields' detail in their part guides |
| `core/package.md` §7 step 4 heredoc | The reference command (about 60 lines of Python) | code | `templates/exports/pack.py` (`--idea`, and `--view` for one page and the working page) |
| `core/package.md` §7 step 4, "Without a shell…" | Hand assembly when there is no shell or the host blocks the command; decline and missing-file stops | kept | core/package-branches.md §7a |
| `board-deck.tpl.html` header "blocks[]" | Per-block data shapes | guide | parts/<part>/guide.md; the header points there |
| `specs/001-idea-to-prd/contracts/exports.md` "Presentation blocks" | Per-block fields and optional fields | guide | parts/<part>/guide.md; the contract points there |

Totals: 148 rules; code 9, guide 4, kept 114, merged 21.
