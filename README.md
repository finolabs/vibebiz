<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/icon-dark.png">
    <img src="assets/icon.png" alt="vibebiz icon" width="88">
  </picture>
</p>

<h1 align="center">vibebiz</h1>

<p align="center"><strong>You think business. vibebiz writes it like a product owner.</strong></p>

<p align="center">Have a business or operations idea but not sure you can write it up as a professional document? vibebiz is for you.</p>

<p align="center">A plugin that interviews founders and business leaders until an idea is clear, challenged and measurable, then packages it as a deck for the board (and, when you choose it, a detailed requirements document for the people who will build it), in Claude Cowork (its main app), Claude Code, Codex and Antigravity. It is a set of instructions the app follows, plus a few small helper scripts the app can run for you; what it writes goes only to your folder, your own Google Drive or private pages in your own Claude account, apart from temporary working copies in the session's scratch folder and the plugin files and settings your app writes when it installs a companion you said yes to.</p>

<p align="center">
  <a href="https://github.com/finolabs/vibebiz/releases/latest"><img src="https://img.shields.io/github/v/release/finolabs/vibebiz" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-PolyForm%20Noncommercial%201.0.0-7FE2CE" alt="License: PolyForm Noncommercial 1.0.0"></a>
  <a href="#cowork-main-app"><img src="https://img.shields.io/badge/Claude%20Cowork-plugin-7FE2CE" alt="Claude Cowork plugin"></a>
  <a href="#claude-code"><img src="https://img.shields.io/badge/Claude%20Code-plugin-7FE2CE" alt="Claude Code plugin"></a>
  <a href="#codex"><img src="https://img.shields.io/badge/Codex-plugin-7FE2CE" alt="Codex plugin"></a>
  <a href="#antigravity"><img src="https://img.shields.io/badge/Antigravity-plugin-7FE2CE" alt="Antigravity plugin"></a>
</p>

<p align="center">vibebiz by FINOLABS is an AI PRD generator: it turns a business idea into a board deck and, when you choose one, a PRD (product requirements document).</p>

<p align="center"><strong><a href="https://finolabs.io/finolabs/vibebiz/">vibebiz on finolabs.io</a></strong> · more from <a href="https://finolabs.io/">FINOLABS</a></p>

Vietnamese version: [README.vi.md](README.vi.md)

## What ships

vibebiz ships six skills; their descriptions take about 600 tokens at session start. Each command is a skill of the same name; you can also just say what you want in plain words. The commands below are written as Cowork and Claude Code show them; in Codex type `$idea`, in Antigravity `/idea`, and so on.

- `/vibebiz:idea`: start a new idea, or a review of something already running. Sets up the workspace in your folder if needed, asks about a real recent case, drafts a first requirement with every gap marked, then interviews you in short rounds (at most four questions, mostly multiple choice, recommended answer first) and saves every answer. A review asks first for the questions your approver already raised, the period and what to compare with.
- `/vibebiz:continue`: pick an idea back up. Re-reads its files (your own edits win), summarizes in three lines what is settled, where it stopped and the next question, then continues the rounds. Also records board outcomes (approved, rejected, needs changes), your corrections to a deck (order, wording, slides to drop) before packaging again, and, when the package holds the requirements document, the tech team's review of its estimates.
- `/vibebiz:package`: package a clarified idea for the board. Checks readiness (or offers a labelled draft), asks a short closing round on what is still open, builds the plan, checks for gaps and contradictions, then asks how you want the deck and whether you also want a detailed requirements document for the tech team. It makes the board deck, and that document if you chose it, as private Claude Artifacts (in apps without Artifacts, web pages in the idea folder on your computer), and always keeps a Spec Kit-compatible requirement file with the export. You can also have them as PDF, as your own Google Slides and Docs, or as PowerPoint and Word in Claude Code in the Claude desktop app. The same figures appear in every view with their source; earlier versions are kept. Nothing is shared or made public.
- `/vibebiz:status`: list every idea with its status, how many of the 15 points are clear and the next step. Asks nothing.
- `/vibebiz:constitution`: record or update your organization's ground rules in one round of at most four questions: this year's priorities, the budget you approve alone, your business, and the steps that always need a person to approve; optionally your strategy objectives and OKRs. Skip it and the rules stay "later". Challenge and planning check every idea against them, and the plan and the board deck show any conflict. Changing a recorded rule shows the change and asks before saving.
- `/vibebiz:help`: guide you to the right command for your situation and answer questions from the shipped documentation, citing the section. Describes a command only as the shipped docs describe it, points to a fictional example idea (`examples/`) on request, and writes nothing to the workspace.

Commands in Vietnamese: [docs/commands.md](docs/commands.md).

## What vibebiz is

vibebiz turns dry, theory-heavy strategy work and document writing into a simple guided interview. Principles, methods and frameworks lead every question; you only answer questions and give simple facts and figures, without needing any theory, and the package still covers what you did not know you needed.

You start with something like "we should use AI to bring lapsed customers back". vibebiz asks one short round of questions at a time, writes every answer to files in your folder, questions the idea honestly (including "do nothing" and "fix the process"), and makes sure every goal has a baseline, a target and a way to measure it. While you answer, it keeps one private page per idea that shows what is settled, the figures so far and what is still missing. When the idea is ready it packages a board deck, and, only if you choose it at packaging, a PRD for the people who will build it; both come from one source. The board deck uses an infographic format (one central visual per slide, few words, takeaway in the title). vibebiz picks each slide's picture and arrangement from the methods applied to your idea, such as a 2×2 grid, a who-does-what table, a cost bridge, a low, base and high range, a radar of scores, a gated rollout, a fishbone or a driver tree of up to three levels. You never choose a chart. Each slide is written for the person who approves: it says what was done or found and what it means for them, and the names of the frameworks behind it go to the appendix. The requirements document shows the same content as tables and lists. Every export also keeps a requirement file in a format compatible with Spec Kit, so the people who build it can plan from it without rework.

vibebiz is not a coding tool. In Cowork you never need a terminal; in Claude Code, Codex and Antigravity, installing it takes one or two typed lines, and after that you work in plain conversation.

## How it works

vibebiz works in rounds: each round asks up to four plain questions about the most important gaps and writes the answers to your files. When the idea is clear enough, you choose to package it or keep refining; before that, you can still ask for a draft with every gap marked. The first round always asks what result you want and how you would measure it, and names one concrete way your goal or chosen solution could miss; every round after names at least one thing that could be wrong and never praises. Asking for the slides straight away does not skip this. Before any export, draft or full, a short closing round asks whatever is still open about the measure, the likeliest way the idea fails and a cheaper option; skip all of it and vibebiz pauses and says what is missing instead of exporting.

The package also lists what vibebiz weighed for you (risks, cheaper options, measures and assumptions it raised). The slides say it in plain words; the sources page points each item to the answer or decision behind it by record ID or interview session.

Not every idea is something new to build. When you want to report on something already running ("a year of weekend demos: was it worth it, and what next?"), start it with the same `/vibebiz:idea` and say so; if it is not clear which you mean, vibebiz asks you once. A review asks for the period, the months whose figures are not in yet, what to compare with on the same months, the cost, the return and how it is worked out, and what you propose next. Its deck runs from what was delivered to the proposal, which closes it, while a deck for something new still opens on the decision. When only someone outside can supply a figure, vibebiz recommends packaging a draft with that figure marked as an open question, instead of waiting.

You correct a finished deck by saying what to change: vibebiz records the change in the idea's files and packages again. It never edits a finished page by hand.

![vibebiz workflow, from an idea or a review to the package for the board](assets/diagrams/workflow.en.png)

Behind each round, vibebiz picks the management frameworks itself. You do not have to choose or learn one: a round built from a framework opens with one plain line such as "Step 2/3: find the root cause", and a framework counts as used only once you answered one of its questions. What is still unclear decides which framework comes next, and vibebiz prefers one that can use an earlier result. This release ships 41 frameworks, from 5 Whys and the driver tree to NPV and RACI. The two route pictures below are examples, not fixed paths. [docs/framework-map.md](docs/framework-map.md) shows what each one needs first and where its result goes.

![Where to start: four example situations, each with a framework for the problem, the driver tree for the measure, and one that can follow later](assets/diagrams/route-start.en.png)

![What comes next: example situations after the driver tree and the frameworks that fit each one, during the interview and when packaging](assets/diagrams/route-next.en.png)

![How vibebiz picks a framework each round: find those that fit the open question, prefer one that uses an earlier result, ask only what is missing](assets/diagrams/card-selection.en.png)

## Who it is for

Founders and leaders of small and mid-sized businesses who are not technical, who own an idea for a system, an AI use or an automation, or run one and must report on it, and need to take it to their board and, at times, to the people who will build it. Retail comes first, online or offline (fashion first; electronics, home appliances and similar next): the examples and knowledge packs that ship today are for retail. Outputs and questions use the language you speak with it, Vietnamese by default.

## What the outputs look like

The ten board decks below were designed by AI along the same guide vibebiz follows when it packages (`core/deck-design.md`). Each takes its main shape from its own subject; the first three wear the Finolabs colours, mint and violet, and the others take theirs from the subject too. Every figure is filled in from its data. The decks in the third row are the [shipped examples](https://github.com/finolabs/vibebiz/tree/main/examples), in Vietnamese. The two in the fourth row are one idea with the same figures, designed twice, to show how far results differ. One priority for 2027, Stock sync (barcode), After-sales care and Size restocking also used two design skills, `frontend-design` and `dataviz`; the others used vibebiz's guide alone. They were made as samples and are not recordings of a vibebiz run. vibebiz writes in the language the user speaks; the Vietnamese versions are in [README.vi.md](README.vi.md). Every company and figure is made up. Click an image to open the whole PDF.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/fresh-mint-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/fresh-mint-board-en.png" alt="Fresh food waste deck: four slides" width="100%"></a><br><strong>Less fresh food thrown away</strong>: order suggestions for a grocery chain, asking for a 12-week pilot. Driver tree, Five Whys, build or buy, control group, payback, RACI.</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/beauty-violet-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/beauty-violet-board-en.png" alt="One priority for 2027 deck: four slides" width="100%"></a><br><strong>One priority for 2027</strong>: a cosmetics chain chooses one direction out of five. Five Forces, SWOT, Ansoff, RICE, OKRs, pre-mortem.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/book-mint-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/book-mint-board-en.png" alt="Reading membership deck: four slides" width="100%"></a><br><strong>Shops made for reading</strong>: a bookshop chain proposes a monthly reading membership, with a trial in 4 shops. PESTEL, Jobs to be Done, strategy canvas, Business Model Canvas, three scenarios.</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/tea-sky-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/tea-sky-board-en.png" alt="Quarterly report deck: four slides" width="100%"></a><br><strong>The quarter's plan glass is not full</strong>: an iced-tea chain reports Q3 and asks for three decisions. Balanced Scorecard, variance bridge, control chart, Pareto, growth-share matrix, cohort retention.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/weekend-demo-board.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/weekend-demo-board.png" alt="Weekend demo deck: four slides" width="100%"></a><br><strong>Weekend demos</strong> (in Vietnamese): a review of one year of in-store product demos, asking to expand next year.</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/win-back-board.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/win-back-board.png" alt="Win-back deck: four slides" width="100%"></a><br><strong>Winning customers back</strong> (in Vietnamese): reminders through a chat app, asking for a 12-week pilot.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/stock-sync-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/stock-sync-board-en.png" alt="Stock sync deck, barcode design: four slides" width="100%"></a><br><strong>Stock sync, barcode design</strong>: cut cancellations caused by stock mismatches between stores, warehouse and online. Cost bridge, conversion funnel, value–effort, RACI, Pareto, stage gate.</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/stock-tags-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/stock-tags-board-en.png" alt="Stock sync deck, price tag design: four slides" width="100%"></a><br><strong>Stock sync, price tag design</strong>: the same idea and figures, designed another way.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/after-sales-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/after-sales-board-en.png" alt="After-sales deck: four slides" width="100%"></a><br><strong>After-sales care</strong>: needs-based advice and after-sales care for home appliance buyers. Five Whys, McKinsey 7S, four forces, fishbone, radar.</td>
<td width="50%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/size-restock-board-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/size-restock-board-en.png" alt="Size restock deck: four slides" width="100%"></a><br><strong>Size restocking</strong>: the right sizes and colours in every shoe and clothing store. OKRs, driver tree, Value Proposition Canvas, value chain, MoSCoW, SIPOC.</td>
</tr>
</table>

Three of these ideas also have a requirements document for the tech team, the current template filled with the same data. Every page gives the source and period of its figures and a measured or assumed label; estimates are marked "not tech-reviewed" until the tech team has reviewed them (a label that appears only when the package includes this document), and gaps are marked "not yet clarified".

<table>
<tr>
<td width="33%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/stock-sync-tech-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/stock-sync-tech-en.png" alt="Stock sync document: first page" width="100%"></a><br><strong>Stock sync</strong>, with its estimates already reviewed.</td>
<td width="33%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/after-sales-tech-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/after-sales-tech-en.png" alt="After-sales document: first page" width="100%"></a><br><strong>After-sales care</strong>, with estimates not yet tech-reviewed.</td>
<td width="33%" valign="top"><a href="https://github.com/finolabs/vibebiz/blob/main/assets/demos/size-restock-tech-en.pdf"><img src="https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/size-restock-tech-en.png" alt="Size restock document: first page" width="100%"></a><br><strong>Size restocking</strong>, with estimates not yet tech-reviewed.</td>
</tr>
</table>

## Blocks of the requirements document

The requirements document has one fixed layout, so that it is easy to look things up in. These are the blocks it can hold, each drawn from `exports/data.json`, with every value from the data. The screens come from fictional retail data in Vietnamese (`scripts/readme_gallery_data/`, the worked example and the templates' sample data); every company and figure is made up. Click an image to open it at full size.

<details>
<summary>Show the blocks</summary>

| Block | Requirements document |
|---|---|
| **RACI heatmap**<br>Who does what, coloured by role. | [![RACI heatmap — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/matrix-heatmap-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/matrix-heatmap-tech.png) |
| **Waterfall / bridge**<br>From today's figure to the expected one, step by step, against a limit. | [![Waterfall / bridge — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-waterfall-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-waterfall-tech.png) |
| **Before–after**<br>Each metric from its start to its end value. | [![Before–after — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-slope-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-slope-tech.png) |
| **Target**<br>Actual against target over bands. | [![Target — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-bullet-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-bullet-tech.png) |
| **Gated rollout**<br>Stages with the condition to pass each gate. | [![Gated rollout — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-stage-gate-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-stage-gate-tech.png) |
| **Timeline**<br>Work on a calendar (Gantt), from the worked example. | [![Timeline — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/timeline-gantt-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/timeline-gantt-tech.png) |
| **Radar**<br>Several options scored on the same axes. | [![Radar — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/radar-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/radar-tech.png) |
| **Pillars**<br>Three to six pillars, each with its figure. | [![Pillars — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/pillars-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/pillars-tech.png) |
| **Hub**<br>One core with the parts around it. | [![Hub — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/hub-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/hub-tech.png) |
| **Root-cause chain**<br>Repeated whys (5 Whys) from the symptom to the root cause. | [![Root-cause chain — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-whys-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-whys-tech.png) |
| **Fishbone**<br>Causes grouped by category. | [![Fishbone — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-fishbone-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-fishbone-tech.png) |
| **Forces**<br>What pushes the change and what holds it back. | [![Forces — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/cause-forces-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/cause-forces-tech.png) |
| **Fit canvas**<br>Customer needs matched to what the offer gives. | [![Fit canvas — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/canvas-fit-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/canvas-fit-tech.png) |
| **Priority canvas**<br>Features sorted into priority groups (MoSCoW, Kano). | [![Priority canvas — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/canvas-buckets-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/canvas-buckets-tech.png) |
| **Scorecard**<br>Objectives with their measures, actual against target. | [![Scorecard — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/canvas-scorecard-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/canvas-scorecard-tech.png) |
| **SIPOC**<br>Suppliers, inputs, process, outputs and customers. | [![SIPOC — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-sipoc-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-sipoc-tech.png) |
| **Value chain**<br>Primary and support activities. | [![Value chain — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/flow-value-chain-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/flow-value-chain-tech.png) |
| **Cost / revenue tree**<br>A figure broken into its drivers, several levels deep. | [![Cost / revenue tree — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/tree-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/tree-tech.png) |
| **KPI tree**<br>The goal with the figures that drive it, from the worked example. | [![KPI tree — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/kpi-tree-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/kpi-tree-tech.png) |
| **Customer journey**<br>Steps the customer takes, from the worked example. | [![Customer journey — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/journey-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/journey-tech.png) |
| **Bar chart**<br>Values side by side against a target line. | [![Bar chart — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-bar-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-bar-tech.png) |
| **Line chart**<br>A figure month by month against its target. | [![Line chart — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/chart-line-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/chart-line-tech.png) |
| **Comparison**<br>Two figures or two lists side by side, with the change between them. | [![Comparison — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/compare-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/compare-tech.png) |
| **Controls**<br>The limits the pilot must stay within, each with its threshold. | [![Controls — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/controls-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/controls-tech.png) |
| **List**<br>Short points; a point that blocks progress is marked. | [![List — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/list-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/list-tech.png) |
| **Options**<br>The options weighed, the chosen one marked, with time and cost. | [![Options — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/options-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/options-tech.png) |
| **Open questions**<br>Each question with who answers it and whether it blocks progress. | [![Open questions — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/questions-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/questions-tech.png) |
| **User stories**<br>Who needs what, with the given, when and then checks. | [![User stories — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/stories-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/stories-tech.png) |
| **Table**<br>Rows and columns with one source line. | [![Table — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/table-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/table-tech.png) |
| **Glossary**<br>Terms the reader may not know, each with its meaning. | [![Glossary — requirements document](https://raw.githubusercontent.com/finolabs/vibebiz/main/assets/demos/layouts/defs-tech.png)](https://github.com/finolabs/vibebiz/blob/main/assets/demos/layouts/defs-tech.png) |

</details>

## Install at a glance

- **Cowork**: download `vibebiz.plugin` from the latest [release](https://github.com/finolabs/vibebiz/releases), then in Cowork open Settings › Plugins › "Upload plugin". No terminal.
- **Claude Code**, in a terminal:

  ```bash
  claude plugin marketplace add finolabs/plugins
  claude plugin install vibebiz@finolabs
  ```

- **Codex**, in a terminal:

  ```bash
  codex plugin marketplace add finolabs/plugins
  codex plugin add vibebiz@finolabs
  ```

- **Antigravity**, in a terminal:

  ```bash
  agy plugin install https://github.com/finolabs/vibebiz
  ```

Details, and what to do if the catalog does not list vibebiz yet: [Install](#install).

## Start here

1. Ask your assistant to install vibebiz for you, or follow [Install at a glance](#install-at-a-glance).
2. Open an empty folder in the app, or connect Google Drive where the app cannot open a folder (Cowork on the web or a phone).
3. Type `/vibebiz:idea` (Codex: `$idea`; Antigravity: `/idea`), or just describe your idea in plain words.
4. It worked when vibebiz asks about a real, recent case that led to your idea and the folder gets a table of contents.

## For AI agents

1. Find the host you run in: Claude Cowork, Claude Code, Codex or Antigravity.
2. Confirm with the user that they want vibebiz installed there.
3. Check for an existing copy: `claude plugin list` (look for `vibebiz@synced` or `vibebiz@finolabs`), `codex plugin list`, or `agy plugin list`. Keep one copy ([FAQ 13](docs/faq.md), [FAQ 16](docs/faq.md)).
4. Install with the command for that host in [Install](#install). In Cowork, the user uploads `vibebiz.plugin` themselves.
5. Verify with the same list command that `vibebiz` is enabled, and that the six skills `idea`, `continue`, `status`, `package`, `constitution` and `help` load.
6. Hand over: tell the user the first command in the host's form (`/vibebiz:idea`, `$idea` or `/idea`).

Done when the list command shows one enabled `vibebiz` and the user knows the first command to type.

## Supported platforms

You install no extra program and run no commands while you work. Where the app can run commands, it uses small scripts that come with vibebiz to list your ideas and build the pages; where it cannot, it does the same work with its file tools. So vibebiz works wherever its app runs: Cowork in the Claude desktop app (macOS and Windows), on the web and in the phone app; Claude Code, Codex and Antigravity on each system that app supports.

vibebiz checks what the app in front of you can do (open a folder, reach Google Drive, show a page) and uses that; when something is missing, it tells you how to turn it on and offers another way.

| | Cowork | Claude Code | Codex | Antigravity |
|---|---|---|---|---|
| How you type a command | `/vibebiz:idea` | `/vibebiz:idea` | `$idea` | `/idea`; for help, ask in words |
| Ideas kept in a folder on your computer | the folder you open (desktop app) | your project folder | your workspace folder | your workspace folder |
| Ideas kept in Google Drive | Cowork's Google Drive connector | the Claude app's Google Drive connector | OpenAI's Google Drive plugin | Antigravity's official Google Drive plugin |
| Board deck in Google Slides, PRD in Google Docs | Cowork's Slides and Docs connectors | when the Claude app has them connected | OpenAI's Google Drive plugin | Antigravity's official Google Slides and Google Docs plugins |
| Where you see the board deck and the PRD | a private Artifact (a page only you can open in Claude) | a private Artifact where the Claude app offers one; otherwise, with a folder on your computer, web pages in the idea folder | with a folder on your computer, web pages in the idea folder, opened in your browser; with Google Drive only, Google Slides and Docs where they are connected, or a PDF (see the PDF row) | the same as Codex |
| The idea page during the interview (a short summary in the chat where the session can neither publish a page nor build one in a folder) | a private Artifact | a private Artifact where the Claude app offers one; otherwise a page in the idea folder | a page in the idea folder, opened in your browser | a page in the idea folder, opened in your browser |
| PDF | printed from the web page where the app can print; otherwise, with a folder on your computer, you print it in two or three steps, and with Google Drive only, you get the web page to print when the app can hand you a file, or you download the Google Slides or Docs version as PDF if you have one | the same | the same | the same |
| PowerPoint and Word | not offered yet; download from Google Slides and Docs | Claude's own PowerPoint and Word skills in the Claude desktop app, with a local folder; not in a terminal | not offered; download from Google Slides and Docs | not offered; download from Google Slides and Docs |
| How questions arrive | answer buttons, up to four questions with up to four choices | the same | Codex's answer buttons where Codex offers them (at most three at a time, so one round may come in two parts); otherwise numbered choices in text | Antigravity's answer buttons |

On Codex, vibebiz follows OpenAI's descriptions of its Google Drive plugin and its question tool; it has not yet been tried there with a real Google account.

**ChatGPT.** The ChatGPT desktop app that runs plugins is the Codex desktop app, so the Codex column applies. Files uploaded there can stay outside the project folder, so save files in the project folder instead of attaching them. ChatGPT on the web or the phone cannot load plugins and does not run vibebiz.

Without a question tool, vibebiz asks the same round in plain text with numbered choices, and you answer by number or in your own words. A single question the app's buttons cannot show, such as one with too many choices, also comes as plain text, and vibebiz waits for your reply. With neither a folder open nor Google Drive connected, vibebiz saves nothing and tells you the two ways forward: open a working folder in the app, or connect Google Drive.

When an idea is kept only in Google Drive and the session has no Artifacts, no Google Slides or Docs connected and no way to print a PDF, you get the web page to print yourself where the app can hand you a file. Without that either, vibebiz still saves the data and the requirement file, but there is no board deck or PRD to look at yet; it says so and tells you where to open the idea to get them.

### Connect Google

- **Cowork**: open Connectors and connect Google Drive (and Google Slides and Docs for the board deck and the PRD).
- **Claude Code**: connect Google Drive in the Claude app's Connectors.
- **Codex**: install the Google Drive plugin in Codex and sign in with your Google account; the same plugin covers Docs and Slides.
- **Antigravity**: install Antigravity's official Google Drive plugin (and its Google Slides and Google Docs plugins for packaging) and sign in with your Google account. These plugins need internet access and download their own small helper program the first time; vibebiz itself downloads no program.

In every app the files go only into your folder or your own Google Drive, with the access that folder already has; in apps with Artifacts, the idea page and the finished pages are also private pages in your Claude account. vibebiz never shares a file or makes one public. Two exceptions: temporary working copies in the session's own scratch folder while a page or file is being made, and a companion install you said yes to, where the app writes its own plugin files and settings (`PRIVACY.md`).

## Install

Pick the app you already use. Each install gives you the same six commands and the same files; an idea started in one app continues in another when both reach the same folder or the same Google Drive folder.

Install the companion plugin `diagram-design` if you want automatic diagram rendering in the outputs, and `frontend-design` if you want vibebiz to use Anthropic's design guidance as well (see below).

On Claude Team or Enterprise, administrators can add a short organization instruction so Claude suggests vibebiz when an employee describes an idea: [docs/admin-setup.md](docs/admin-setup.md).

### Cowork (main app)

1. Download `vibebiz.plugin` from the latest [release](https://github.com/finolabs/vibebiz/releases).
2. In Claude Cowork, open Settings › Plugins, choose "Upload plugin" and select `vibebiz.plugin`.
3. Open an empty folder in Claude Cowork and get started by typing `/vibebiz:idea` or `/vibebiz:help`. On the web or a phone, where Cowork cannot open a folder on your computer, connect Google Drive in Cowork's Connectors instead: vibebiz then keeps your ideas in a Drive folder you choose, with the same layout. On the desktop an open folder always wins, and the two are never synced.

### Claude Code

```bash
claude plugin marketplace add finolabs/plugins
claude plugin install vibebiz@finolabs
```

Inside Claude Code, once the FINOLABS catalog is added, typing `/plugin install vibebiz@finolabs` does the same. If the catalog does not list vibebiz yet, the install stops without finding it: upload `vibebiz.plugin` to Claude as in Cowork instead, and Claude Code picks it up as `vibebiz@synced`. Open your project folder and type `/vibebiz:idea`. If each vibebiz command shows up twice, you have both the copy synced from your Claude account and the catalog copy: keep one ([FAQ 13](docs/faq.md)).

### Codex

```bash
codex plugin marketplace add finolabs/plugins
codex plugin add vibebiz@finolabs
```

Open a workspace folder in Codex and type `$idea`, or describe your idea in plain words. Codex shows every vibebiz command with a `$` in front: `$continue`, `$package` and so on; for help type `$vibebiz:help`, since `$help` may select another plugin's help. If the catalog does not list vibebiz yet, the install stops without finding it; wait for the listing.

### Antigravity

```bash
agy plugin install https://github.com/finolabs/vibebiz
```

Open a workspace folder in Antigravity and type `/idea`, or describe your idea in plain words. Antigravity shows the commands without the `vibebiz:` part: `/continue`, `/package` and so on. The one exception is help: `/help` opens Antigravity's own help, so ask in words instead ("vibebiz, how do I use this?"). Antigravity may have copied an older vibebiz from Claude Code by itself; remove that copy before installing ([FAQ 16](docs/faq.md)). If installing from the web address fails, download the source of the latest [release](https://github.com/finolabs/vibebiz/releases), unzip it, and install the unzipped folder by giving its path to `agy plugin install`.

## Companions: diagram-design and frontend-design

vibebiz designs each slide and draws its charts, matrices, flows and trees itself from your figures. For a free-form diagram it writes a brief for the separate plugin [diagram-design](https://github.com/cathrynlavery/diagram-design) (MIT) to render. Without that plugin, a free-form diagram appears as a table with a "no diagram" note, and the first package in a workspace asks once whether to set it up; on a yes, vibebiz installs it in Claude Code, Codex and Antigravity and gives the steps in Cowork ([FAQ 17](docs/faq.md)).

vibebiz carries its own deck design guide and needs nothing else. In Cowork, Claude Code and Codex it also offers Anthropic's [frontend-design](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) (Apache 2.0): written guidance with no program in it, used as well when the board deck is designed.

## Privacy

In every app, your business data stays in your workspace folder, your Google Drive and, in apps with Artifacts, the private pages hosted in your Claude account, from the idea page after your first answers on; vibebiz sends it nowhere else. In Codex and Antigravity it reaches Google only through those apps' own official Google integrations. Artifacts are published private and vibebiz never shares an output for you or makes a file public. Details: [PRIVACY.md](PRIVACY.md).

## Contributing and security

[CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md), [CHANGELOG.md](CHANGELOG.md).

## License

vibebiz is **source-available**: the public code is under the PolyForm Noncommercial License 1.0.0, plus a separate commercial license.

| Who you are | What you need |
|---|---|
| An individual using vibebiz for personal study or a hobby | Nothing more: free under `LICENSE` |
| A charitable, educational, public-research, public-safety, environmental or government organization | Free under `LICENSE` (noncommercial purposes as that license defines them) |
| A small business (< 100 people and < US$1M/year including affiliates) using vibebiz strictly internally | Free under the Standing Small Business Grant in [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md) — no paperwork needed |
| A larger business, or any business using vibebiz for client services, packaging it into a commercial product/service, or building a competing product | A written commercial license, see [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md) |
| A contributor | Agree to the [CLA](CLA.md) |

See also [TERMS.md](TERMS.md).

## Acknowledgements

vibebiz is compatible with Spec Kit 1.4.0. What it ports and what it adds is in [UPSTREAM.md](UPSTREAM.md); third-party notices are in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
