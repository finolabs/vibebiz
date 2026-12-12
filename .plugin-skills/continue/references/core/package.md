# Module: package

Turn one ready idea into what the board decides on and what the tech team builds from: a board view, a tech view and a copy of the requirement, all rendered from one data file, published private, with the previous version kept. Used by the `package` entry skill.

- **Reads**: the idea's `coverage.md`, `spec.md`, `plan.md`, `decisions.md`, `assumptions.md`, `open-questions.md`, `glossary.md`, `checklists/`, `diagrams/`, `exports/` (the previous set, when there is one); `view/` (its blocks and figure ids, when there is one); the workspace `constitution.md`; the page shells, template parts, their manifest, part guides and framework map in `references/templates/exports/`; the framework cards in `references/packs/frameworks/`.
- **Writes**: diagram briefs and rendered diagrams in `diagrams/`; `exports/data.json`, `exports/board-deck.html`, `exports/tech-prd.html`, `exports/spec.md`, `exports/links.md`, and the PDF, PowerPoint or Word files the user chose; `exports/history/<date>/`; `coverage.md` (`status`, `latest_export`, `next_step`, `updated`, and the `framework_reasons` lines of the planning cards chosen in section 3 step 1); the table of contents; `companions` in the workspace `constitution.md` (`references/core/companions.md`), nothing else there. In Drive mode, no HTML file in Drive (section 13). Outside the workspace: private Artifacts, and the Google Slides and Docs files the user chose, in the user's own Drive.
- **Asks through**: `references/core/ask-protocol.md`. The floor round (section 2, step 7) and the format round (section 4) are not counted against the question budget.
- **Loads, in order**: `references/core/plan.md`, `references/core/checklist.md`, `references/core/analyze.md`, `references/core/export-guidelines.md`; `references/core/router.md` when findings go back to the interview; `references/core/companions.md` when a companion is missing (sections 4 and 5); `references/core/package-branches.md` for a brand theme, assembling without a shell and the Google, PDF, PowerPoint and Word formats; `references/core/workspace.md` for the table of contents; `references/core/working-page.md` at the close.

Follow `references/core/writing-rules.md` for everything the user reads, `references/core/anti-sycophancy.md` §§1, 2, 4 and 5 for the floor round and every summary, and `references/core/export-guidelines.md` for everything in the outputs. Speak and write in the idea's `language` from `coverage.md` (Vietnamese by default). The outputs use the same language; only the requirement copy keeps its Spec Kit headings in English, because the tech team's tools find sections by those headings.

In Drive mode (`references/core/workspace.md` §1a) every read and write in the workspace goes through `references/core/drive-workspace.md`, and section 13 changes sections 6 to 12.

## 1. Rules that hold in every step

1. **Private only.** Publish every Artifact as private. The Artifact tool is any tool of this session that publishes or updates a page only its owner can open, whatever its name. Never share an output with anyone, never change who can see a file, never create a public or "anyone with the link" address, and never make an image or file public to place it in Slides or Docs. When an image cannot be placed privately, put a table and the link to the diagram in the Artifact instead. Sharing is the user's own action; when they ask vibebiz to share or publish, say plainly that vibebiz does not do that and tell them how to share from Claude or Google Drive themselves.
2. **No new facts.** Packaging rephrases and shortens what the idea's files hold; it adds no number, claim, name, date or benefit. An empty field shows as "not yet clarified" (in Vietnamese "chưa làm rõ") and is never dropped.
3. **Ask only through the ask protocol, and never invent an answer.** With nobody to answer (only the case `references/core/ask-protocol.md` §10 defines, wherever this module says it), choose the recommended option where a step says so, ask nothing else, and record nothing as decided. Packaging then never pauses for a question, a thin idea or a missing Google tool: it goes on as a labelled draft to section 12, with the web pages in the idea folder when there is no Artifact tool.
4. **Leave the address form out.** The "Cách xưng hô" decision in `decisions.md` is a working note about how vibebiz talks to the user, not a business decision (the writing rules say so): it appears in neither view, in no slide, section, appendix or decision list.
5. **Write only what this module owns.** Never edit an idea file to make the outputs look complete. A repair the earlier modules ask for is theirs to make; a gap stays a gap.
6. **Speak plainly to the user.** No file names, paths, field names, category codes or check codes in anything the user reads. Say "bản trình bày cho ban lãnh đạo", "tài liệu cho đội kỹ thuật", "thư mục của ý tưởng".

## 2. Readiness and the draft path

A request for one more format of an idea already packaged goes to section 4, "One more format for a version already packaged", first; it comes back here only for a new packaging.

1. Re-read every idea file listed above. Before using the saved statuses for readiness or the floor, apply router "Who fills what", "Through a card", to each `clear` lens category at the current depth. Treat any category that fails the rule as `partial` for both checks. A recorded `[floor: measure]` answer can settle the floor topic as described in step 7. Category C still needs to meet the router's card rule to count as `clear`.
2. If `cynefin` is `chaotic`, do not package: say in one sentence that the current crisis needs handling first and that the idea is saved, and stop.
3. Check readiness by the router's rule (`references/core/router.md` "Readiness"): problem (A), outcome (C), alternatives (D) and scope (E) are settled, with each element the router's frontier table lists for them recorded, answered or as an open question with its owner; AI fit (F) is settled when the idea involves AI; cost (M) has at least a small, medium or large size; every other category is settled. Settled is `clear`, `deferred` with a reason, or waiting only on open questions someone else owns; missing information alone never holds an idea back. Before judging, make the router's repair "Name the wait before judging": where a waiting gap's section does not name its open question, the module that fills that category writes the "chưa làm rõ, chờ Q-###" line; that is a repair, not a question, and never a reason to go below readiness.
4. **Below readiness**, list what is missing in plain words, one short line per category, then ask one question: continue the interview (recommended, because the board decides better on a complete case) or export a labelled draft now. Example:

   "Ý tưởng còn thiếu ba điểm trước khi trình: cách đo kết quả, so sánh với việc sửa quy trình hiện tại, và quy mô chi phí. Anh/chị muốn làm gì tiếp?"
   - "Hỏi tiếp (Đề xuất)": "Trả lời vài câu nữa để bản trình bày đủ căn cứ cho ban lãnh đạo."
   - "Xuất bản nháp": "Có ngay bản trình bày và tài liệu, mọi chỗ thiếu ghi rõ là “chưa làm rõ”."

   On "Hỏi tiếp", hand the idea to the router's loop and stop packaging; the router offers packaging again at readiness. On "Xuất bản nháp", continue with `draft` set to `true`. Skipped, or nobody to answer: take the labelled draft path, because it changes no decision and every gap stays visible.
5. When the user arrived asking for a draft (the router's or ask protocol's "Xuất bản nháp", or they said so), skip the question and take the draft path.
6. A draft runs every step below. It never changes the idea's `status`.
7. **The floor round**, on the draft and the full path alike, before section 3 and before anything is written to `exports/`. No path skips it, step 5 included. Ask one round through the ask protocol holding each of these topics that is not yet settled, each as a question with a recommended answer built from the idea's files:

   | Topic | The question asks | Settled when |
   |---|---|---|
   | `measure` | how the result will be measured | C is `clear` |
   | `failure` | the most concrete way the idea could fail | Clarifications or `decisions.md` already hold a failure reason the user answered or dismissed |
   | `cheaper` | whether doing nothing, fixing the process or buying would do | D is `clear` |

   When a prior Clarifications answer settles the failure topic, append its `[floor: failure]` tag to that answer before continuing. A topic is settled too when a Clarifications line tagged with it holds the user's answer, so a restart from this section never asks it again. When all three are settled, there is no floor round. The round counts against no question budget and is asked even when the budget is spent. Write it back by the ask protocol (§7, with the `[floor: <topic>]` tag) before anything else, so the answers and skips are on file before the export starts; a failure reason the user dismisses goes to `decisions.md` as the anti-sycophancy module says. Then:
   - **At least one question answered**: go on with section 3 on the path already chosen.
   - **Every question skipped, with a person present**: do not export. Pause: tell the user, in one or two plain sentences, what packaging still needs (the skipped topics in plain words), write `next_step` naming them, and stop packaging. This replaces the ask protocol's all-skipped offer (§9) for this round.
   - **Nobody to answer** (`references/core/ask-protocol.md` §10): record each unsettled topic as §10 records any question (a `- Skipped:` line with its tag, the recommended answer as an assumption), then go on as a labelled draft.

   Done when every unsettled topic is answered or recorded as skipped, with its tag, before section 3 starts, or packaging has paused.

## 3. Plan, checklist and analysis

Run these steps in this order, each to its end, and keep what each hands back:

1. **Choose the planning cards**, before the plan module and in drafts too. Open `references/packs/framework-index.md`; for each category that is `missing` or `partial` in `coverage.md`, list every row with lens `plan` under "By category". Open each listed card and check it against the conditions in `references/core/plan.md` section 6. For each card chosen, write to `coverage.md` now one English line keyed by the card id under the filled category's `framework_reasons`, in the form section 6 gives; the plan asks the card's questions in its round and adds the id to `frameworks` only when the user answered one of them. This step is done when every listed candidate either has its line in `coverage.md` or is dropped with a one-line reason you keep for yourself; with no open category, or no plan row for one, the list is empty and the step is done.
2. **Plan** (`references/core/plan.md`): applies the cards step 1 chose, updates `plan.md`, may ask its one round, and reports the plan's gaps, ground-rule conflicts and `estimate_status`.
3. **Checklist** (`references/core/checklist.md`): writes the two readiness checklists and reports failed items with the categories to reopen.
4. **Analyze** (`references/core/analyze.md`): returns a verdict, findings and the gaps the outputs will show.

Then decide:

- **A failed readiness item** in either checklist, other than the repair in the next line, means the idea is below readiness after all: go to section 2, step 4, unless this is already a draft.
- **A failed item or a finding whose only defect is a waiting gap that does not name its open question** is a repair, not a return to the interview: make the repair of section 2, step 3, and rerun the checklist and analyze.
- **A failed Spec Kit headings item** is a repair of the requirement's structure, not a question: add each missing mandatory heading in its place with "not yet clarified" (in the idea's language) beneath it, change nothing else in the file, and rerun the checklist.
- **Analyze returns `return-to-interview`, or a content or evidence item failed**, and this is not a draft: hand the findings and the failed items to the router (its section "Findings from analyze"), which asks them within its round and budget rules. When the router reaches readiness again, start this module over from section 2; nothing is packaged until a new analyze run returns `clear`. If the user takes "Xuất bản nháp" at the budget offer, come back to section 2 as a draft: its floor round comes before any export.
- **Analyze returns `clear`**, or this is a draft: go on. In a draft, the findings do not block; every gap analyze listed becomes a gap in the outputs.
- **Nobody to answer**: the router records each `ask` finding as an open question and changes no decision; then go on as a labelled draft.

Done when, in this run, steps 1 to 4 each met the end of its own module: the cards chosen, `plan.md` updated, both checklists written and a verdict from analyze on the files as they now are. Reading the idea's files yourself is none of these, and section 4 starts only after it, in drafts and with nobody to answer too.

## 4. The format round

This is the first moment any format is named. Ask one round, through the question tool, with two questions, each listing only what this session can deliver or set up:

| Choice | Board view | Tech view | Offered when |
|---|---|---|---|
| web page | "Artifact trên Claude (Đề xuất)" | "Artifact trên Claude (Đề xuất)" | always; without the Artifact tool it is "Trang web trong thư mục (Đề xuất)", which opens in a browser (section 8, "Artifacts unavailable") |
| PDF | "PDF" | "PDF" | always, except in Drive mode (section 13 step 4); where this session cannot print (section 9a), the description says the user prints it from the web page in two or three steps |
| PowerPoint, Word | "PowerPoint" | "Word" | `references/core/companions.md` §3 for `pptx` or `docx` says so |
| Google | "Google Slides" | "Google Docs" | this session has a tool or skill that creates that Google file (Cowork's or Claude's connector, Codex's Google Drive plugin, Antigravity's Google Slides or Docs skill) |

Write each option's description so it stands alone: the Artifact opens in Claude and is updated at the same link next time; the web page stays in the idea folder; the PDF is the web page printed and is kept beside it; PowerPoint and Word are made by another tool of this app, so the user should look through the file; the Google file is created in the user's own Drive. The Artifact and the Google file are private until the user shares them; a file in the idea folder has that folder's access. On a re-package, recommend the formats the previous version used (from its links and files). Skipped, or nobody to answer: the first option for both. Where the question tool takes fewer options than the list holds, keep the order above and say in the question that another format can be typed.

When the user already named a format in their own words, take it as the answer for that view and ask only what is left.

The web views are always made, whatever the answer: the other formats are made from them or from the same data, and the HTML files are part of every version. The answer decides what vibebiz makes besides and which file or link it gives first.

**A format this session cannot give.** Say so once, in one sentence, and only for a format the user asked for. Then:

- **Google**: `references/core/companions.md` §3 for `google` decides whether vibebiz also says how to turn it on, offers to set it up or says nothing more. Offer, in one question, the other format for that view (the web page, recommended) or stopping so the user can connect Google first. When §3 has nobody to answer, its one sentence is how to turn it on in this app (the host's step from `references/core/workspace.md` §1, "Connecting Google on this host", naming Slides or Docs; in Cowork, its Connectors). Check for the tool before writing, whatever the user asked for, and treat a Google tool that fails the same way.
- **PowerPoint or Word**: `references/core/companions.md` §3 for that id. Where the app has no companion for it, offer the PDF in its place (section 9a; the user prints it where this session cannot), and say that a Google Slides or Docs file downloads as PowerPoint or Word from Google's own menu, when this session has Google.
- With nobody to answer, take the web page. Never call a tool the session does not have.

**One more format for a version already packaged.** When the user asks for another format and the idea was packaged before, compare first: the idea's `spec.md` against `exports/spec.md`, the copy taken at that packaging, and the figures, decisions, assumptions and open questions in the other idea files against `exports/data.json`. Something counts as changed in two cases. It contradicts the packaged data, whatever its date. Or its whole record is missing from that data and the packaged `spec.md`, and it is dated on or after that version's day, or has no date. A record is there when the data names its id or holds its substance: a detail the views shortened away is no change. Nor is an older record they left out, or a Clarifications line that only records the board's decision. A file's own `updated` date decides nothing.

- **Nothing changed**: make only that format from the current set (sections 9 to 9b; a PDF is printed from a page assembled again in scratch space, section 9a step 1, in Drive mode too), add its address to `links` (section 10) when it has one, and close by section 12 step 3. No new version, no history, no question about the idea.
- **Something changed, or you cannot tell**: say what changed in one line and offer, in one question, packaging again with that format (recommended) or the format from the packaged version as it is. With nobody to answer, make it from the packaged version and name what changed since.

## 5. Diagram briefs

A diagram brief says what one diagram must show; the diagram-design companion draws it. Write a brief only for content the idea's files hold; a diagram with nothing to draw is not briefed.

| Content | Type | Placement | Write when the files hold |
|---|---|---|---|
| Driver tree: the outcome and what drives it | tree | board slide 3; tech success criteria | the outcome's drivers |
| Journey before and after | swimlane, or flowchart with one role | board slide 5; tech user stories | the journey brief the solution lens wrote; update it, never add a second |
| Alternatives compared | quadrant or radar | board slide 4 | at least three alternatives weighed |
| Risks by impact and likelihood | quadrant | board slide 8 | risks with impact and likelihood |
| AI fit: rule, automation or AI | decision flowchart | board slide 5; tech AI fit | an AI-fit section, when AI is involved |
| Pilot and rollout | timeline or Gantt | board slide 9 | pilot phases with dates or durations |
| Return in three scenarios | bar | board slide 7 | the low, base and high scenarios |
| Stakeholders and people affected | org chart or nested | board slide 9 or tech business context | stakeholders and the people whose work changes |
| Baseline to target | line or bar | board slide 3 | a baseline and a target |

A framework card applied to the idea names its `diagram_type`; when its result is on file, its diagram is one of the rows above or its own brief with that type, placed on the slide its category feeds.

Write each brief as `diagrams/NN-<name>.brief.md`, with `NN` the next free two-digit number and `<name>` a short English name (`driver-tree`, `alternatives`, `risks`, `ai-fit`, `pilot`, `scenarios`, `stakeholders`, `baseline-target`). When a brief for the same content exists, update it in place. Frontmatter:

```markdown
---
message: "<the takeaway in the idea's language>"
type: tree
source_fields:
  - "spec.md: Outcome"
placement: "board slide 3; tech view, success criteria"
rendered: none
rendered_with: none
---

The nodes, values or rows to draw, copied from the source fields in the idea's language, figures by their ids.
```

When a brief's message or source content changed since it was last rendered, set `rendered` and `rendered_with` back to `none` so it is redrawn.

**Rendering.** If the diagram-design companion is available in this session, ask it to render each brief whose `rendered` is `none` as SVG (not PNG: PNG needs a browser download that Cowork may block), using its brand profile for colors and fonts. Save the SVG beside the brief as `diagrams/NN-<name>.svg`, then set `rendered` to that file name and `rendered_with` to both versions, for example `vibebiz 0.1.0, diagram-design 1.0.0`; write `unknown` for a version you cannot read, never a guess.

**Without diagram-design**: first follow `references/core/companions.md` §3 for `diagram-design`, here, before any brief would be rendered: it may ask the companion question once, set the companion up on a yes, or give its one line. Nothing is rendered in the rest of this run either way, since a plugin set up now loads only in a new session. Leave `rendered` and `rendered_with` as `none`; each diagram slot shows the brief's content as a table with the "no diagram" note (in Vietnamese "chưa có sơ đồ"). Never draw a substitute, in SVG, HTML or any other form. With nobody to answer, tell the user once, in one sentence, that diagrams appear once the diagram-design plugin is added, and that the outputs show tables until then.

## 6. Build `exports/data.json`

Build the data in memory first; section 7 writes it after the previous set is moved. When the idea has a `view/` folder, start from its blocks: take one over as it is only when every `from` text still matches the idea's file and the named fields, read now, support each statement in the block (it may have been edited by hand); write it afresh otherwise. Only its `block` goes into the data, never its notes, and it still passes every rule below; nothing else in `view/` is read as a fact. Follow `references/core/export-guidelines.md` for the content of every slide and section, and the guide of each block part you use (`references/templates/exports/parts/<part>/guide.md`) for its fields.

Top level, in this order:

- `framework_trace`: `true` on every export or re-export, after checking the answered-card traces in rule 4. Packages without the field predate that trace check.
- `idea`: `id`, `title`, `language` from `coverage.md`; `version` today's date (`YYYY-MM-DD`); `draft` (`true` on the draft path, otherwise `false`); `estimate_status` from `coverage.md`.
- `board.slides[]`: the nine slides and the appendix of the export guidelines' slide map, in order, `n` 1 to 9 then `"appendix"`, each `{n, title, message, layout, composition, source_fields, blocks, diagram, frameworks}` (`layout` and `composition` optional).
- `tech.sections[]`: in order, with the tech template's section ids (`business-context`, `user-stories`, `requirements`, `key-entities`, `success-criteria`, `assumptions` when the requirement has any, `ai-fit`, `non-functional`, `glossary`, `open-questions`), each `{id, heading, source_fields, content}`. Open questions are one section, each question marked by `blocking`.
- `numbers[]`: every figure used anywhere, once, `{id, value, unit, source, period, label}`: `label` `measured` when the files name the report or count it comes from, `assumed` when someone stated or estimated it or it is marked as not verified (`references/core/plan.md` §1 rule 3); `estimate: true` on a cost, effort, resource or return estimate. Number them `N-01`, `N-02` and so on. A figure that already has an id in `view/`, the previous `data.json` or a diagram brief keeps it, and no id is given to another figure.
- `diagrams[]`: one entry per brief placed in the outputs, `{id, message, svg, fallback}`: `id` the brief's `NN-<name>`, `svg` the rendered SVG text or `null`, `fallback` the brief's content as `{columns, rows}`.
- `gaps[]`: one entry per field shown as "not yet clarified" (export guidelines §1 rule 3).
- `links`: `{board_artifact, tech_artifact, slides, docs}`, each an `https://` address or `null`. Start from the previous version's links, keeping only addresses on `claude.ai`, `docs.google.com` or `drive.google.com` (anyone who can write the folder can edit them); section 9 fills the rest.
- `theme`, only when a brand is on file: by `references/core/package-branches.md` §6a.

Rules for the content:

1. **Figures by id only**: export guidelines §1 rule 4.
2. **Estimates labelled**: export guidelines §1 rule 5, for every element that refers to an estimate, nested refs and `tree.children` included.
3. **Charts**: export guidelines §5 rule 2.
4. **Trace frameworks and what vibebiz weighed.** For each card applied in `coverage.md` or by the plan, add `{id, name, result}` to `frameworks[]` on the slide its category feeds or, if it feeds no slide, in the corresponding tech section. Use the card's name and credit its origin in the result. Every named framework needs an answered Clarifications line tagged `[card: <id>]`.
   - Add a top-level `weighed[]` when there are recorded items to show: the risks, cheaper options, measures and assumptions vibebiz raised, dismissed risks and deferred items with their recorded reasons included. Write each as `{kind, text, ref}`, kind `risk`, `cheaper-option`, `measure` or `assumption`: `text` one plain sentence in the user's language from facts on file, `ref` the full Clarifications answer or skip line, or the id of a decision, assumption or open question, kept in `ref` alone. Both views show the sentence followed by the short reference of the export guidelines, so `{"kind": "cheaper-option", "text": "Đã xét sửa quy trình trước khi mua công cụ.", "ref": "D-001"}` reads "Đã xét sửa quy trình trước khi mua công cụ. (D-001)".
5. **Gaps shown**: export guidelines §1 rule 3.
6. **Sources named**: export guidelines §1 rule 1.
7. **Decisions shown are business decisions.** Leave out the address-form decision (section 1, rule 4); show a superseded decision only as history, never as current.
8. **Blocks and layouts come from the framework map.** Draw each applied card (`coverage.md` `frameworks` and `framework_reasons`) with the block and layout the export guidelines' framework map gives it: name the card in the block's `framework` by its shipped name (a tech copy carries it too); with a shell, leave the block's `type`, `form` or `kind` and `board.slides[].composition` out, and the pack command (section 7) fills them; without one, copy them from the map. Never ask the user, in section 4 or anywhere, to pick a chart type, block form or layout. Presentation fields (`layout`, `composition`, `place`, `highlight`) follow the part guides and never carry facts.
9. **Optional fields, from the record only.** Write each one when its recorded answer exists and leave it out otherwise; a missing optional field shows nothing, so never invent one to fill a slot.
   - `board.slides[].section`: string, ≤ 24 characters, when the slide opens a part of the story the deck names (the board's own words for that part, such as "Giải pháp đề xuất"); it shows above the title.
   - `board.closing`: `{decision, export_version, actions: [{what, owner, when}]}`, only when the record holds the board's decision: the latest `board-outcome` entry in `decisions.md` for the version it decides (`references/core/outcomes.md` §3). `decision` is its `text`, `export_version` likewise; `actions` copies its action lines, `when` as `YYYY-MM-DD`, an empty owner or date left `""`. `actions` may be empty only when the decision says no action (`actions: none`). Absent, there is no closing page.
   - `numbers[].name`: string, ≤ 40 characters: the figure's plain name as the interview gave it ("Tỷ lệ khách quay lại"); the tech tables show it in place of the bare id.
   - `numbers[].publication`: string, when the figure's source is a named publication or report; `numbers[].locator`: the page, table or section inside it ("trang 22", "bảng 3"), written only with its publication.
   - Block fields a part draws when present (a fit canvas item's `zone`, a 7S hub's `seven_s`, a pillars total, `compare` `relation`, a stop control's `threshold_ref` and `months`, a question's `due`, a list item's `blocking` and `owner`): each from its recorded answer, as its part guide says.

## 7. Keep the previous version, then write the files

1. **Move the previous set first.** If `exports/` holds any of `board-deck.html`, `tech-prd.html`, `spec.md`, `data.json`, `links.md`, `board-deck.pdf`, `tech-prd.pdf`, `board-deck.pptx`, `tech-prd.docx`, move all of them into `exports/history/<date>/`, where `<date>` is the previous set's `idea.version` from its `data.json` (or `latest_export` in `coverage.md` when that file is unreadable, or today's date when neither exists). Use a value only when it is a date in the form `YYYY-MM-DD`, optionally followed by `-` and a number; anything else (a path, spaces, quotes or other signs) is someone's edit, not a date: use the next source in that order instead. If that folder already exists, use `<date>-2`, then `<date>-3`, and so on. Never overwrite or delete anything in `history/`. Move, do not copy: `exports/` holds only the latest set.
2. **Requirement copy.** Copy the idea's `spec.md` unchanged to `exports/spec.md`. Do not translate, reorder or rename its headings.
3. **Data file.** Write `exports/data.json` as valid UTF-8 JSON, two-space indent. Whenever a later fix changes `data.json` or the draft mark, make the views and every PDF, PowerPoint, Word and Google file of this version again, so no file shows an earlier state.
4. **Views, checked first.** With a shell in the session (Cowork's VM has Bash and Python), run the reference command once, with this skill's `references` folder and the idea's folder, each path in single quotes with every `'` in it written as `'\''`, here and in every other command that takes a path; add `--draft` on the draft path:

   ```bash
   python3 '…/references/templates/exports/pack.py' --idea '…/<idea folder>'
   ```

   It fills the block forms and layouts the map gives (rule 8 of section 6), runs the package check (section 11 rules 1 to 6, 10 and 11) on `data.json` before any page is made, writes `board-deck.html` and `tech-prd.html` fresh from the plugin's parts, reads each back (rule 9), estimates fit, and prints the pack summary: one line per finding, `<code>: <slide or section> <detail>`, then `ok <view> <bytes>` for each page written. Read only the summary, and act on each line: a check line or `stop`, fix `data.json` and run again until none is left; `map`, set that block's type and form from its part guide; `fit`, cut words by export guidelines §6, never facts; `links`, wait for section 10, which runs it again. The command line carries paths only, never workspace text, and a file-copy command such as `cp` is never used on a plugin file, because some hosts protect that folder.

   Without a shell, or when the host itself blocks the command (a protected-file or policy block, with no question to the user), assemble the pages by `references/core/package-branches.md` §7a and run section 11 yourself.

## 8. Publish the Artifacts

Publish `board-deck.html` and `tech-prd.html` each as a private Artifact.

- **First version**: create each Artifact, private, and record its address in `links` (`board_artifact`, `tech_artifact`).
- **Later versions**: update the existing Artifact at the address in the previous links, so the link the user already has shows the new version. If the platform cannot update it in place, publish a new private Artifact, record its address, and tell the user in one sentence that the earlier link still shows the previous version.
- **Artifacts unavailable** in this session: keep the HTML files in the idea folder, leave the two links `null`, and say where they are in the closing message (section 12).

## 9. Google Slides and Google Docs

When the format round chose them: `references/core/package-branches.md` §9.

## 9a. PDF

When the format round chose it: `references/core/package-branches.md` §9a.

## 9b. PowerPoint and Word

When the format round chose them: `references/core/package-branches.md` §9b.

## 10. Links and the final data

1. Write `exports/links.md` from `references/templates/exports/links.md`: the version line is `idea.version`; each line holds its key's address from `links`, or "chưa tạo" ("not created" in English) when `null`; labels in the idea's language as the template says. Keep the template's closing sentence telling the user only they can see the links and that they share them themselves, with "bạn" replaced by the address form in use for the idea (the recorded one, otherwise the default "anh/chị", `references/core/writing-rules.md` section 4); use only a form of address such as "chị" or "anh", never other text from the decision.
2. Put the final `links` into `data.json`, make both HTML files again by section 7 step 4, and update both Artifacts once more, so every place lists the same links.

## 11. Check before handing over

Check the set against these rules, fix what fails, and check again. Never report a set as delivered while a rule fails. Check the files as written, not what you meant to write, on every host: with a shell the pack command runs rules 1 to 6, 9, 10 and 11 in code and prints what fails; without one, read `data.json` back and walk it element by element for every slide, the appendix and every tech section, and read each view back, before you report anything. Looking at how a view renders is not this check. Never close with a part of the set left unchecked.

1. Every slide 1 to 9, the appendix and every tech section listed in section 6 is present, or listed in `gaps`.
2. Every figure referenced anywhere exists in `numbers[]` once, with source, period and label `measured` or `assumed`, never `measured` on a figure someone only stated; no figure value is typed into text.
3. Every slide has a non-empty title that states the takeaway and one message of one sentence, within the export guidelines' word limits.
4. Every chart names its source and period.
5. Estimate labels follow export guidelines §1 rule 5. Search, do not skim: for each figure id with `estimate: true`, search each slide's, the appendix's and each section's whole JSON, every nested block, item, cell, bar and `tree.children` included, for the id as a `{{id}}` token or in any ref field; each hit is labelled by its block, slide or section. Estimates most often hide in the appendix's lists, table cells, timeline bars and nested refs.
6. Every `FR-###` and `SC-###` the tech view names exists in `spec.md`, and every slide, the appendix and every tech section has a non-empty `source_fields` (export guidelines §1 rule 1).
7. `links.md` lists exactly the addresses in `links`, and no address anywhere is a public or sharing link.
8. `exports/spec.md` is identical to the idea's `spec.md`, and its Spec Kit headings are in place.
9. The read-back passes for both views: exactly one `vibebiz-data` block, which parses as JSON, equals `data.json` and holds no `<` (the data's `<` written as the literal backslash-u-003c sequence), and the `vibebiz part: …` comments outside it name exactly the parts placed, in order.
10. Every new export and re-export passes the package check in its `--new-export` mode, which the pack command runs on the idea folder; the default mode is for archived fixtures only. On every host: `framework_trace` is `true`, the answered-card traces and each `weighed[]` item hold by section 6 rule 4, both views show the same weighed items in the places the export guidelines give, every planning card named in the outputs has its `frameworks` and `framework_reasons` entries in `coverage.md`, and neither view contains the address-form decision (section 1 rule 4).
11. Every tech block that copies a board block names it with `mirror_of` and is a whole copy with the same title (export guidelines §3); a partial one has no `mirror_of`.
12. Every framework applied is named on the slide or section its category feeds, and nothing is marked public or shared.
13. Every PDF, PowerPoint or Word file this run made passed its check in this run (sections 9a and 9b); one left from an earlier version on purpose (section 13 step 2) is not checked again.
14. Section 3 is done in this run, except for one more format with no new version (section 4), which skips section 3 and the idea's page. When it was skipped, run it now and build the set again from its result.

A failure you can fix from the files (a missing id, a stray value in text, a missing label) is fixed here. A failure that needs a fact the files do not hold becomes a gap in the outputs and in `gaps[]`, and the set is then a draft: set `draft` to `true` and tell the user why (the floor round of section 2 has already run; it is not asked again).

## 12. Close

1. In `coverage.md`: set `latest_export` to `idea.version`; when this is not a draft and `status` is `ready`, set `status` to `packaged` (a draft and any other status stay as they are); write `next_step` in plain words (for example "Gửi bản trình bày cho ban lãnh đạo và báo lại kết quả", or for a draft "Trả lời các điểm còn thiếu rồi đóng gói lại"); set `updated` to today.
2. Rebuild the table of contents by `references/core/workspace.md`, then update the working page (`references/core/working-page.md` §5; an idea that has none yet gets its first page by §4, with nobody to answer too). It stays at its own address, apart from the views.
3. Tell the user, in a few lines in the idea's language, describing any method used by what it did (`references/core/writing-rules.md` §2, "Methods by what they did"):
   - the links, board view first, by their plain names, and each PDF, PowerPoint or Word file by its plain name and where it is kept ("bản PDF của bản trình bày, trong thư mục của ý tưởng"); for a PowerPoint or Word file, one line that another tool laid it out and they should look through it before presenting;
   - whether this is a draft, and how many points show "chưa làm rõ";
   - that estimates are marked as not yet reviewed by the tech team, when they are;
   - that diagrams are tables until diagram-design is added, when that applies, and in one sentence what the companion setup did in this run (`references/core/companions.md` §5); after "Không cần", only that the diagrams are tables;
   - that the previous version is kept in the idea folder, on a re-package;
   - when the idea's page was first made in this run, its link or place and the facts of `references/core/working-page.md` §4 step 5;
   - that everything is private and they share it with the board or the tech team themselves.
   - **Without the Artifact tool**, in place of the links: that the two views are web pages saved in the idea's folder, inside the folder they work in, named by their plain titles ("bản trình bày cho ban lãnh đạo", "tài liệu cho đội kỹ thuật"), and that each opens in a web browser by double-clicking the file or dragging it into the browser window. Give no `file://` link and promise no preview pane or other host feature. When a view could not be written (section 7), say which one and that it was not saved, instead of saying where it is.

   Example: "Đã đóng gói xong ý tưởng nhắc khách quay lại. Bản trình bày cho ban lãnh đạo: <link>. Tài liệu cho đội kỹ thuật: <link>. Các con số chi phí đang ghi “chưa qua kỹ thuật thẩm định”. Hai liên kết này chỉ anh/chị xem được; anh/chị tự chia sẻ khi muốn gửi."

   Before sending, check the message against the card names and ids in `references/packs/framework-index.md` "Cards": each one you find, with its abbreviation, becomes what the method did. The message is ready when it holds none of them.

Before sending the closing message, read it once against `references/core/writing-rules.md` and fix it in place: every command in this host's form (§2, "Command names in this host's form"); no file name, path or `file://` link, the views named as "bản trình bày" and "tài liệu cho đội kỹ thuật" with where they are kept in plain words; every term in the user's language, explained if new. On every host, the run is done only when this last look and section 11 both pass.

## 13. Drive mode

In Drive mode, the workspace lives in the user's Google Drive (`references/core/drive-workspace.md`), and these replace the matching steps:

1. **Write the Drive files even without views.** `data.json`, the requirement copy and `links.md` are written in every Drive-mode run that packages, whether or not the views can be shown. A new set is written even when it looks like the previous one: its history copy and the closed `coverage.md` and table of contents are what make the run traceable. Make the requirement copy with the connector's copy tool (the idea's `spec.md` copied to `exports/spec.md`), so it is byte for byte the same without retyping it.
2. **History by copy** (section 7 step 1). Step 3's scratch run comes first: only once its summary has no check line and no `stop` left, and before writing the new set, copy each of `spec.md`, `data.json`, `links.md`, `board-deck.pdf` and `tech-prd.pdf` that `exports/` holds into a new `exports/history/<date>/` folder (named as section 7 says). That is two folder levels: find `history` inside `exports/` and create it when it is missing, then create the `<date>` folder inside `history`, never directly in `exports/`; compare the permission ids of `history` and the new folder with the workspace folder's as `drive-workspace.md` §2 says for subfolders. **Right before each copy**, take the file's `modifiedTime` and compare its own permission ids with those of the new history folder, both read now, since the copy gets that folder's access: a file whose permission ids are not exactly the folder's is never copied there. When that file is `spec.md`, `data.json` or `links.md`, stop there, with nothing of the new set written and nothing trashed, and say that the packaging did not finish and which file has its own access; copies already in `history/` stay. A PDF like that stays in `exports/` as it is, and the closing message says it belongs to the earlier version and why it was not moved. Copy with the connector's copy tool, passing `title` equal to the source file's title (without it the copy is named "Copy of …") and `parentId` the new history folder's id; copy only within the workspace, and never trash or change anything in `history/`. Then write the new `spec.md`, `data.json` and `links.md` by replacement (`drive-workspace.md` §3), and retire each old PDF, whether or not this version gets a new one, so `exports/` holds only the latest set: after its copy is confirmed, apply steps 1, 2, 5 and 6 of `drive-workspace.md` §3 to it; a PDF that changed since is kept and the user told.
3. **No HTML in Drive** (section 7 step 4). Never save `board-deck.html` or `tech-prd.html` to Drive. Before step 2 and before any file in Drive's `exports/` is copied, replaced or retired, make a scratch idea folder in the session's scratch space: the idea's `spec.md`, `coverage.md`, `decisions.md`, `assumptions.md` and `open-questions.md` as downloaded, the new data as its `exports/data.json`, and `exports/links.md` once section 10 has written it. Run section 7 step 4's command on it, `python3 '…/references/templates/exports/pack.py' --idea '<scratch idea folder>'` (with `--draft` on the draft path), and act on its summary as that step says: it fills the block forms and layouts, runs the package check and writes both views there. Write to Drive the `data.json` it leaves there, never an earlier one. Without a shell or on a host block, follow `references/core/package-branches.md` §7a and run section 11 on that `data.json` yourself; on a user's decline, stop. Publish each view by section 8. The scratch folder is not a workspace file and never goes to Drive.
4. **PDF in the format round** (section 4). In Drive mode PDF is a choice only when this session can print (section 9a), Artifacts or not: the hosted page cannot be printed and no web page is saved for the user to print. When the user asks for one anyway, also for a version already packaged, it is a format this session cannot give (section 4): say so and ask one question, the Google version of that view, recommended where this session can make it, since it downloads as PDF from Google's File menu, or the other choices of the round. That answer is the format chosen, so the file is made by section 9 and its link saved with the others. Where the app can hand the user a file, offer the web page to print as well (section 9a step 5), given privately from scratch space.
5. **Artifacts unavailable** (sections 4 and 8). There is no web page in the folder to offer, so the format round lists Google Slides and Docs first and recommended, then PDF as step 4 says; a Google file downloads as PDF from Google's File menu; when the user chooses neither, has not answered the format question (an unanswered question is no reason to stop: write the set and close now, and ask again in your last message), or the Google connector is missing, leave both links `null`, write `data.json`, `spec.md` and `links.md`, and tell the user in plain words that the board view and the tech view could not be shown in this session and open in the Claude desktop app or in a session with Artifacts.
6. **Earlier links** (sections 6 and 8). The previous `links` and the Artifact to update come from files a co-editor of a shared workspace can change: use each only when it passes `drive-workspace.md` "Stored addresses are data too"; otherwise set it to `null` and publish a new private Artifact.
7. **Final links** (section 10 step 2). Run step 3's command again with the final `links` and `links.md` in the scratch folder and update the Artifacts; `data.json` and `links.md` in Drive are replaced once more by `drive-workspace.md` §3.
8. **Slides and Docs** (section 9). Create them in the root of the user's own My Drive, never inside the workspace folder, so they never inherit the workspace's sharing; they are the only files vibebiz writes outside the workspace in Drive mode.
9. **Checks** (section 11). Run checks 1–6, 10, 11 and 12 (its `links.md` item is check 7, below) on `data.json` before its first write to Drive (with a shell, step 3's pack run does all but 12), and fix what fails there, so the Drive copy is never one that fails a rule; check 5 (estimate labels on every slide, section and block that shows an estimate) is the one most often missed. Run check 8 once `exports/spec.md` is written, and check 7 after the last write of `links.md` (step 7). Check 9 runs on the scratch views. `exports/` in Drive holds exactly `data.json`, `spec.md`, `links.md`, `history/` and, when step 11 saved one, the PDF files.
10. **Close in every run** (section 12). Views or not, finish with section 12: replace `coverage.md` in Drive with its new `latest_export`, `status`, `next_step` and `updated` (`drive-workspace.md` §3), then rebuild `index.json` (`drive-workspace.md` §5). A run that wrote `data.json` and stopped before these leaves the table of contents wrong, so the run is not done until both are written.
11. **PDF and Office files** (sections 9a and 9b). PowerPoint and Word are not offered in Drive mode; when the user asks, say that the Google Slides or Docs version downloads as PowerPoint or Word from Google's File menu. Print a PDF from the scratch view, check it there, and save it into the idea's `exports/` in Drive with the create tool, when that takes a file from disk; its access is the folder's, and you change none. Where the tool takes no file from disk, give the file from this session when the app can hand it over, otherwise no PDF. The same holds while an older PDF of that name stays in `exports/` (step 2): the new one is handed over in the session and not saved beside it. **No PDF after all** (the print failed, or the file cannot be given): say so in one line. Where the app can hand the user a file, give them the scratch HTML page privately with the steps of section 9a step 5; otherwise give the links this version has, and say that they can ask for the Google version of that view next (where this session can make one), which downloads as PDF from the File menu, or make the PDF in a session with a folder on their computer.

