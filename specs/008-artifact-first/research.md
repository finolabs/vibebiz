# Research: Artifact first

**Feature**: `008-artifact-first` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)

Three kinds of statement, kept apart: **measured** (run on 03/12/2026 on the owner's Mac with fictional data), **read** (in a product's documentation or an installed skill, not run), and **not measured**. Nothing below from the last two groups may be relied on by a module before it is run.

## 1. Measured

### The split

A throwaway prototype cut the shared JavaScript down to the functions each data set uses and rendered both versions with `scripts/checks/render_harness.js`. The rendered markup was identical in all four cases. This compares the document structure, not pixels, and the styles were not cut in the rendered pages.

| Case | Shared JavaScript (full: 327 KB) | Whole page, full to cut |
|---|---|---|
| Sample data, board | 132 KB | 527 to 332 KB |
| Sample data, tech | 80 KB | 464 to 217 KB |
| Example idea, board | 155 KB | 546 to 374 KB |
| Example idea, tech | 172 KB | 483 to 327 KB |

- The core every page needs is about 54 KB. A first working page with simple blocks (text, list, figures, questions, gap, callout, table, options, compare, timeline) needs about 91 KB; with the tree, the bar chart and the journey, 113 KB.
- Added by one block kind over the core, in KB: callout 0.8, list 2.7, figures 6.4, options 6.6, compare 7.7, pillars 7.9, timeline 10.6, meter 13.4, tree 13.8, hub 21.8, radar 24.5, canvas 26.3, cause 26.6, flow 33.2, matrix 37.3, all charts 84.5.
- What must change in the source: the tables that list every chart or form in one place, and the chained replacements of the chart, flow and tree blocks from one wave to the next. Both pull in every variant. Several helpers also exist two or three times, once per wave.
- **Estimate, not render-tested**: keeping only the style rules for classes that appear would cut the board styles from 134 KB to 57 KB (sample) or 65 KB (example), and the tech styles from 95 KB to 27 KB or 33 KB.

### The data

The example's `data.json` is 51 KB, the sample's 33 KB. A middle-sized block is 310 to 360 bytes, the largest about 900 bytes, and all figures together about 4 KB. One changed fact is therefore a write of about one kilobyte instead of half a megabyte.

### Delay

Each number is a single run (n=1) and shows the order of size only.

| Step | Time | How it was measured |
|---|---|---|
| The agent writes 2 changed blocks and 2 figures | 20.8 s (16.9 s of model time, 10 turns, 2,452 output tokens) | a separate headless session on Sonnet that first had to read every file; a session already holding the idea reads less |
| A command assembles one page | about 0.05 s | on the Mac |
| First publication, 15 files, 342 KB | 12.2 s | time of the tool call |
| Publishing one changed data file, 1.2 KB | 5.8 s | time of the tool call |
| Changing text in one published file, no shell | 7.6 s | time of the tool call |
| An open page shows the change by itself | visible at the first look, 3 s after publishing | Chrome, private Artifact |

The assembling and publishing targets in FR-014 fit these numbers. The waiting target (the next question at most 10 s later) was not measured: no run had a question following the update. It depends on writing alone where publishing runs beside the question. The writing target (10 s) does not yet: the cold run took 20.8 s. A likely gain is that the interviewing agent already holds the facts; increment 2 must show it. The same run also dropped one number the user gave because it had no figure record, which is why FR-011 records figures first.

### Claude Artifacts (Claude desktop app, Code tab)

- Partial updates are accepted: publishing files changes only the files named, and text can be replaced inside one file.
- One page may consist of several files that load each other and their own JSON. It rendered correctly, the link stayed the same after updates, and the page was visible to its owner only.
- The tools publish files by path, so their content does not pass through the model.
- This session had no tool named `Artifact`; the tools are `mcp__claude-artifacts__publish_files`, `edit_version` and `publish_version`. `core/package.md`, `CLAUDE.md` and the spec 003 host table look for a tool by that one name (FR-019).
- Read in the tool's guide, not tested: pages up to 16 MiB; printing and downloads started by the page are refused inside the viewer; other hosts are blocked.
- The private test page is "vibebiz 008 thử nghiệm (ý tưởng hư cấu)", fictional data, kept or deleted as Fio decides.

### Printing to PDF

Both example views were printed from their HTML in a Chromium browser: the board deck to 11 landscape pages, the tech document to 10 portrait pages. One board page was looked at and reads well. The tool forced Letter paper, while the styles ask for 338.67 × 190.5 mm (board) and A4 (tech), so paper size, page breaks and all pages still need a look (M7), including why the deck of ten slides came to 11 pages. This shows that a browser on this Mac can print the views, not that each host's agent can.

## 2. Read, not run

### Codex and ChatGPT desktop

- The bundled `visualize` skill takes an HTML fragment under 1 MB and shows it in the turn's final response, so it cannot update during a turn. The in-app browser plugin names `file://` addresses as a local target. The browser is not available in Codex CLI or the IDE extension. Automatic refresh is not mentioned; the docs show a manual reload.
- Codex Sites ([sites](https://learn.chatgpt.com/docs/sites), [publishing and sharing](https://learn.chatgpt.com/codex/sites/publishing-and-sharing)): a new site is limited to its owner and the workspace admins until that is changed. Not stated: whether one static HTML file deploys, whether the address survives an update, and the price by plan. Plugin seen: `sites@openai-curated-remote` 1.1.7.

### Antigravity

- The built-in `generative_ui` skill wants one self-contained HTML file saved with the app's own file tool, because a file written by a shell does not get the artifact record. Pages taller than 450 px go to the side panel. Outside scripts are blocked except Google's Tailwind file. The agent must update the file after data changes, and the command-line version cannot show it ([generative UI](https://antigravity.google/docs/commands/generative-ui/), [artifacts](https://antigravity.google/docs/artifacts)).
- Consequence: a page of 200 KB or more would have to be typed by the model. The other candidate is a file made by a shell and opened in the app's browser.

### Office plugins

See [contracts/office-companions.md](contracts/office-companions.md). Names and sources were checked; nothing was installed and no Office file was made.

## 3. Not measured

| # | Question | Needed by | Who or when |
|---|---|---|---|
| M1 | ChatGPT desktop (Codex): does the in-app browser show a local page, and does it refresh or need a reload? | increment 2 | evening of 03/12/2026, when quota returns (Fio) |
| M2 | Antigravity app: does a file made by a shell show in its browser or panel, can an existing file be registered, does overwriting refresh it? | increment 2 | evening of 03/12/2026 (Fio) |
| M3 | Cowork: the same Artifact tools? Can parts be published straight from the plugin's folder (the tool's guide says a client may refuse paths outside the working folder; the same question for the Claude desktop app with an installed plugin)? Do the tools report the owner and the sharing state (FR-021)? Desktop, web and phone | increment 2 | Cowork smoke test |
| M4 | Claude Artifacts: will a several-file page run under a content policy that allows only its own files? | increment 2 | plan |
| M5 | Delay per host, at least five updates: the wait before the next question, the total with each part apart, and the first page's added wait | increment 2 | during the increment |
| M6 | Pixel comparison of pages with split styles | increment 1 | during the increment |
| M7 | Can the agent print a view to PDF with what the session already has? On Cowork (its VM may have no browser), Claude Code (terminal and desktop app), ChatGPT/Codex (app and CLI) and Antigravity (app and CLI): which browser or tool, whether the sandbox or an approval stops it, whether the paper size of the view is kept, the page count, anything cut off, and how the agent checks the file. For the sessions that cannot: the steps a user needs from a Claude Artifact or a downloaded page | increment 3 | before PDF is offered; installs nothing |
| M8 | Each Office companion: install when missing, a real local file, fidelity to the data | increment 3 | needs Fio's yes to install |
| M9 | OpenAI's `presentations`: does it make a local PPTX when told to, without its hosted Spaces? | increment 3 | before PowerPoint is offered on Codex |
| M10 | Codex Site: deploy one static page, access, stable link, removal | later | needs Fio's yes |
| M11 | PDF when the idea is in Google Drive, per host with Drive tools: can the view be printed from a temporary copy, and can the Drive tools upload the PDF from disk into the idea's folder without changing who can see it? | increment 3 | before PDF is offered in Drive mode |

**Protocol for M1 to M3**, with the fictional example only:

1. Assemble the working page as one file and ask the app to show it the way a skill would. Record the exact tool and words.
2. Change one figure, update the file in place, and record whether the open page changes by itself, after a reload, or not at all.
3. Record whether one part can be sent or the whole page must be.
4. Record who can see it: this Mac, the account, the workspace, or anyone with the link; and whether the tool itself reports the owner and sharing.
5. Time writing, assembling and showing separately, at least five times.
6. Publish no Site, install nothing and share nothing.

## 4. Choices and what was rejected

| Choice | Why | Rejected |
|---|---|---|
| Parts already grouped with everything they need, listed in a manifest | an agent without a shell can pick them by joining lists; a check can compare them | working out dependencies at run time, which needs a script |
| One file or several, by what the host serves | the several-file page updates about 1 KB; the one-file page opens from disk, where a page may not load neighbouring files | one form for every host: either no live update in Claude or no page on disk |
| Data per block, figures in one place | small writes, and one value cannot differ between blocks | one growing data file, rewritten every round |
| The page is derived and never read as fact | the idea's files stay the only truth; a lost page costs nothing | keeping facts in the page and exporting them later |
| A `view/` folder in the idea | it survives sessions on hosts with no hosted page; Fio chose it | scratch space only: rebuilt on every session and nowhere to open it |
| Separate link from the board deck | sharing the deck never reveals later work in progress | one link that changes role at packaging |
| The agent prints the web view to PDF | the print styles exist and a Chromium browser printed both views; the PDF cannot differ from the page; Fio decided it (corrected 03/12/2026) | the user printing it, which this spec first recorded by mistake; a PDF plugin; a PDF library or layout engine shipped with vibebiz |

## 5. Plan decisions for increment 1 (03/12/2026)

A second reader checked the plan against the code on 03/12/2026 and found twelve points, all settled in the plan, the contract and the tasks. The ones that changed the design: one named field tells a type's forms apart; a view has its own finished part list; a shared style rule may be divided by selector; the harness must record directly set styles.

| Decision | Rationale | Alternatives considered |
|---|---|---|
| One part per block type; one per form for chart, matrix, flow, cause and canvas | those five hold most of the weight: matrix/scatter alone is 18 KB, chart/bullet 13 KB, while all forms of timeline or meter together are 9 KB each | one part per type (a bar chart would bring all 84 KB of charts); one per function (hundreds of files) |
| Core of about 57 KB on every page, with the views' helpers | the trial's base; every page needs labels, icons, figures, theme, SVG safety, tables and the fallback | splitting core further: each piece is used by nearly every page |
| Shared helpers in a few `lib-` parts | 2 to 3 KB helpers such as wrapped SVG text and the phone list serve 12 to 24 variants each | copying them into every part |
| A part's styles in up to three files: shared, board, tech | the full page puts all shared styles before the view's styles, and that order decides which rule wins | one style file per part: it would mix the two layers |
| Ship parts and no full page in the skills | templates are copied into all six skills. Full pages are about 1 MB per skill; shells and parts are about half that. One way to make a page means one thing to test | shipping both (about 3 MB more in `.plugin-skills/`, and a second path that could drift); keeping only full pages (no saving) |
| Full pages stay tracked at their present address | `test_templates.py`, `test_theme.py`, `test_package_check.py` and pull request 65's gallery script read them there | moving them breaks another session's work |
| Baseline as compressed fixtures with hashes | CI checks out one commit, so `git show a48ee14` fails there; 226 KB | full history in CI; storing rendered output, which is larger and hides the cause |
| The style check reasons on selectors; the browser run proves the look | the first runs on every pull request with Node only; the second needs a browser and is run by hand three times | a browser in CI: a new dependency and slow |
| File hashes in the manifest, no plugin version in each part | a version there would change every generated file at each release | a version stamp per part |

**Facts read for the plan**: 26 block types and 43 variants. The fixtures hold 41 of them. `gap` and `table` appear in no data file as blocks, so the closure check needs a small fixture for each. Eleven have board data only (callout, chart hbar, range and stacked, deadline, figures, flow chevron and funnel, matrix quadrant and scatter, ratio); the check places their board block in a tech section. An unknown chart kind, flow form or type goes to the fallback today, and a chart with no kind is a bar chart.
