# Approved wording changes

**Feature**: `008-artifact-first` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)

**Approved by Fio on 03/12/2026 as edited here; nothing is applied yet.** One correction came after the approval, also from Fio and also on 03/12/2026: the agent makes the PDF itself. It replaces the PDF sentences in C3 second part and L1, and adds the PDF line in W3 and H4. Fio approved this new wording on 03/12/2026 from a summary (the agent prints with what the session has; no PDF library, script or layout engine ships), not line by line. Each change is made in the increment named, before or with the code that needs it (FR-036). "Now" quotes the file as it is at commit a48ee14; "Proposed" replaces exactly that text.

| Increment | Changes |
|---|---|
| 1. Split | E1 to E5, L5 first part, W6 |
| 2. Working page (constitution 1.7.0) | C1, C3 first part, C4, C5, L2 to L4, L5 second part, L6, V1, V2, W1, W2, W3 first line, W4 (`view`), W5 (working page), D1, D2, H1, H3 |
| 3. Formats (constitution 1.8.0) | C2, C3 second part, L1, V3, V4, W3 second and third lines, W4 (`companions`), W5 (companions), W7, H2, H4 |
| Codex Site, later (its own constitution version) | the sentences about a Site in C5, L6, V1, V2 and H1 |

The sentence "the output format is asked only at packaging" goes in with increment 2: the format round already runs only there today.

## Constitution, from 1.6.0 (each increment's change is MINOR: materially expanded guidance)

### C1. Principle II, floor round

Now:

> While a person is present, nothing MUST be exported, draft or full, before the floor round:

Proposed:

> The working page an idea shows while it is being worked on is a labelled view, not an export, and needs no floor round. While a person is present, nothing MUST be exported, draft or full, before the floor round:

### C2. Principle V, companions

Now:

> `diagram-design` is a companion plugin and MUST NOT be copied into this repository. When it is absent, exports MUST show a table with a "no diagram" note instead of a substitute drawing.

Proposed:

> `diagram-design` is a companion plugin and MUST NOT be copied into this repository. When it is absent, exports MUST show a table with a "no diagram" note instead of a substitute drawing. PowerPoint and Word files are made only by a companion plugin or skill the user's app has, from the official source vibebiz names for that host. vibebiz MUST NOT ship or write a generator for them, and without the companion there is no such file.

### C3. Runtime and Distribution Constraints, views

Now:

> Board view exports to an Artifact, the host's preview or Google Slides; tech view exports to an Artifact, the host's preview or Google Docs, always with the `spec.md` snapshot.

Proposed:

> While an idea is being worked on, its working page is shown as a private Artifact or the host's nearest equivalent, and the output format is asked only at packaging. Board view exports to an Artifact, the host's preview or Google Slides; tech view exports to an Artifact, the host's preview or Google Docs, always with the `spec.md` snapshot.

Second part, added at its end in increment 3:

> Through a companion, the board view also exports to PowerPoint and the tech view to Word. For PDF, the agent prints the finished web view with what the session already has and checks the file; the plugin ships no PDF library, script or layout engine.

### C4. Runtime and Distribution Constraints, workspace layout

Now:

> A change to the local layout is a breaking change for existing users and MUST bump the plugin's MAJOR version.

Proposed:

> A change to a name, a place or a required field of the local layout is a breaking change for existing users and MUST bump the plugin's MAJOR version from 1.0 on, and its MINOR version before that (`0.y.z`). Adding an optional file, folder or field that existing workspaces do without and older versions can ignore is compatible: MINOR from 1.0 on, PATCH before that.

The constitution's own version numbers follow its Governance section and are not affected. This also settles a difference that exists today: `specs/001-idea-to-prd/contracts/workspace-files.md` already calls only a changed name or required field MAJOR, and only after 1.0, while the constitution and the changelog say any layout change.

### C5. Runtime and Distribution Constraints, data

Now:

> Business data stays in the user's workspace and Google Drive; the plugin sends it nowhere else.

Proposed:

> Business data stays in the user's workspace and Google Drive, and in the private pages the user's own app hosts for them: a Claude Artifact, from the first answers on, and an OpenAI-hosted Site only when the user asks for one and confirms. The plugin sends it nowhere else.

The private Artifact is not new: today's wording leaves it out although `package` publishes one.

## CLAUDE.md

### L1. Independence, companions

Now:

> Without diagram-design, exports show a table with a "no diagram" note; do not draw a substitute.

Proposed:

> Without diagram-design, exports show a table with a "no diagram" note; do not draw a substitute. PowerPoint and Word come only from the companion plugin or skill named per host in `specs/008-artifact-first/contracts/office-companions.md` (Fio, 03/12/2026): vibebiz checks for it, offers once to set it up, checks the file it makes, and without it makes no such file. No generator code or library for them enters this repository. PDF needs no plugin: the agent prints the finished web view with what the session already has, checks the file and gives it to the user (Fio, 03/12/2026); no PDF library, script or layout engine enters this repository.

### L2. Workspace and outputs, the workspace

Now:

> The user workspace is a public contract (`contracts/workspace-files.md`): fixed English names, slug from the idea title without diacritics, `idea` never overwrites and repairs only missing pieces, the table of contents is rebuilt after every write.

Proposed:

> The user workspace is a public contract (`contracts/workspace-files.md`): fixed English names, slug from the idea title without diacritics, `idea` never overwrites and repairs only missing pieces, the table of contents is rebuilt after every write. An idea's `view/` folder is optional, derived from the idea's files and never read as facts; adding an optional part like it is compatible: PATCH in `0.y.z`, MINOR from 1.0 (Fio, 03/12/2026).

### L3. Workspace and outputs, Drive mode

Now:

> `board-deck.html` and `tech-prd.html` are never written to Drive.

Proposed:

> `board-deck.html`, `tech-prd.html` and the `view/` folder are never written to Drive.

### L4. Workspace and outputs, views per host

Now:

> Views per host: a private Artifact where the session has the `Artifact` tool (Cowork, the Claude desktop app); otherwise `board-deck.html` and `tech-prd.html` in the idea's `exports/`, opened in a browser (the host's own preview, `visualize` in Codex or Antigravity's preview, is still being measured). In Drive mode without the Artifact tool, Google Slides and Docs are the way to see the views.

Proposed:

> Artifact first (Fio, 03/12/2026): each idea has one working page, made after intake and updated after every round, labelled as a page in progress; it is not an export and changes nothing in `exports/`, `status` or `latest_export`. The output format is asked only when the user asks to package. Views per host: a private Artifact where the session has tools that publish one (recognised by what they do, not by one tool name); otherwise the page file in the idea's folder, shown in the host's in-app browser or panel where that was measured (`specs/008-artifact-first/research.md`), else opened in a browser. In Drive mode without those tools, the working page becomes a short recap in the chat, and Google Slides and Docs are the way to see the packaged views.

### L5. Workspace and outputs, one data file

Now:

> All outputs render from `exports/data.json` into fixed templates;

Proposed:

> All packaged outputs render from `exports/data.json` into fixed layouts built from shared parts, and a page carries only the parts its data needs;

Second part, added after it in increment 2:

> the working page uses the same parts and block shapes;

### L6. Workspace and outputs, privacy

Now:

> Privacy, on every host: Artifacts are published private; vibebiz never shares an output and never makes an image or file public to insert it into Slides or Docs (a table plus the Artifact link instead).

Proposed:

> Privacy, on every host: Artifacts are published private, the working page included, and the user is told so once at its first publication; a working page the user shared stops updating until they say to go on. vibebiz never shares an output and never makes an image or file public to insert it into Slides or Docs (a table plus the Artifact link instead). A Codex Site is made only when the user asks for a link and confirms after hearing that OpenAI hosts it and workspace admins can open it.

## PRIVACY.md

### V1. Opening statement

Now:

> **Your business data stays in your workspace folder and your Google Drive, in every app vibebiz runs in. vibebiz sends it nowhere else.**

Proposed:

> **Your business data stays in your workspace folder, your Google Drive and the private pages your own app hosts for you (Claude Artifacts). vibebiz sends it nowhere else.** In Codex, an online page (a Site hosted by OpenAI) is made only when you ask for a link and confirm.

### V2. What vibebiz does with data

Now:

> In apps without Artifacts (Codex, Antigravity, and Claude Code where the Claude app offers none), the views stay as web pages in your folder.

Proposed:

> In apps with Artifacts, vibebiz publishes a private page of your idea after your first answers and updates it after each round, so what you answer reaches Anthropic's Artifact hosting from that moment, not only when you package. vibebiz tells you when it first does this, and stops when you ask; a page already online stays in your Claude account until you delete it. If you share that page, it stops updating until you say to go on. In apps without Artifacts (Codex, Antigravity, and Claude Code where the Claude app offers none), the pages stay in your folder. If you ask for a link in Codex, OpenAI hosts the page, and your workspace's admins can open it; vibebiz says so and asks before it makes one.

### V3. The companion exception

Now:

> (the diagram plugin `diagram-design`, or the app's official Google plugin)

Proposed:

> (the diagram plugin `diagram-design`, the app's official Google plugin, or the official PowerPoint and Word plugin vibebiz names for that app)

### V4. Services you already use

Now:

> If you install the companion plugin `diagram-design`, it processes the diagram briefs vibebiz writes, including the business content in them.

Proposed:

> If you install the companion plugin `diagram-design`, it processes the diagram briefs vibebiz writes, including the business content in them. If you choose PowerPoint or Word, the plugin or skill of your app that makes the file processes the whole content of that deck or document. vibebiz tells it to make a file on your computer and nothing online, and makes no such file where the plugin cannot do that.

## CHANGELOG.md and spec 001

### W1. CHANGELOG.md, header

Now:

> A change to the user workspace layout or file names is a breaking change and bumps the MAJOR version.

Proposed:

> A change to a name, place or required field of the user workspace is a breaking change: it bumps MAJOR from 1.0 on and MINOR before that (`0.y.z`). Adding an optional part that older versions can ignore is compatible: MINOR from 1.0 on, PATCH before that.

### W2. specs/001-idea-to-prd/contracts/workspace-files.md, rule

Now:

> changing a name or a required field after 1.0 is a MAJOR version change.

Proposed:

> changing a name, a place or a required field after 1.0 is a MAJOR version change, and before 1.0 a MINOR one; adding an optional part that older versions can ignore is MINOR after 1.0 and PATCH before it (constitution 1.7.0).

### W3. The same file, layout

Now:

> history/YYYY-MM-DD/          previous export sets

First line, added in increment 2 at the level of `exports/`:

> view/                        optional working page, derived from the files above (specs/008-artifact-first/contracts/working-page.md)

Second line, added in increment 3 to the files in `exports/`:

> board-deck.pptx  tech-prd.docx   optional, made by a companion when the user chose them

Third line, added in increment 3 beside it:

> board-deck.pdf  tech-prd.pdf     optional, printed from the views by the agent when the user chose PDF

### W4. specs/001-idea-to-prd/data-model.md

- "Idea" table: add the row `view`, "optional map `{artifact, state, updated}`; `state` `on`, `stopped`, `paused` or `shared`; written only by the working-page module (spec 008)".
- `companions` row. Now:

> optional map, companion id (`diagram-design`, `google`)

Proposed:

> optional map, companion id (`diagram-design`, `google`, `pptx`, `docx`)

### W5. specs/001-idea-to-prd/contracts/modules.md

Add a row for the working-page module (reads the idea's files; writes `view/`, the `view` map in coverage and the private page). In the companions row, now:

> offer and setup of diagram-design and the Google tools

Proposed:

> offer and setup of diagram-design, the Google tools and the PowerPoint and Word companions

### W6. specs/001-idea-to-prd/contracts/exports.md, the HTML views

Now:

> Fixed templates with one `<script type="application/json" id="vibebiz-data">` block holding `data.json` and an inline renderer.

Proposed:

> Pages with fixed layouts, assembled from the template parts their data needs (spec 008), with one `<script type="application/json" id="vibebiz-data">` block holding `data.json` and an inline renderer.

### W7. specs/001-idea-to-prd/spec.md, packaging scenario

Now:

> (board: Artifact or Slides; tech: Artifact or Docs)

Proposed:

> (board: web page, PDF, PowerPoint or Google Slides; tech: web page, PDF, Word or Google Docs; spec 008)

## Spec 002

### D1. specs/002-drive-workspace/contracts/drive-workspace.md, differences

After the sentence listing "exactly three differences", which stays true for the required files, add: "The optional `view/` folder of local mode does not exist in Drive; the working page is published as a private Artifact or replaced by a recap in the chat." The same line goes into `core/drive-workspace.md`, beside:

> `board-deck.html` and `tech-prd.html` are never written to Drive;

### D2. specs/002-drive-workspace/data-model.md and the opening of core/drive-workspace.md

Both name "three differences". Add the same sentence as D1 after each, for example in the data model after:

> with three differences:

## Spec 003, contracts/host-capabilities.md

### H1. Capability map, "Views shown in the host"

Now:

> | Views shown in the host | private Artifact | private Artifact when the `Artifact` tool is present (desktop app, T008); else file paths | `visualize` inline preview (desktop app) or in-app browser on the `file://` path; else file paths (measure) | app preview or built-in browser where available; else file paths (measure) |

Proposed, with the two measured cells filled in from M1 and M2 before it is applied:

> | Views and working page shown in the host | private Artifact; several files and partial updates to be confirmed in the smoke test | private Artifact when tools that publish one are present, under any tool name (several files, partial updates and a stable link measured 03/12/2026, desktop app); else the file in the idea's folder | in-app browser on the local file (result of M1); `visualize` is not used, because it shows only in a turn's last response; else the file; a Site only when the user asks for a link | the built-in browser on the local file, or the HTML panel (result of M2); else the file |

### H2. Capability map, "Companion setup"

Add to each host's cell the PowerPoint and Word companion and its step, from `specs/008-artifact-first/contracts/office-companions.md` §1, and add its rows to "Companion setup: what is verified" with the status recorded there. The row begins now:

> | Companion setup (`core/companions.md` §5) |

### H3. Choosing a path, item 4

Now:

> 4. **Views**: Artifact if the tool exists; else the host's preview of the local file; else the file paths.

Proposed:

> 4. **Views and working page**: a private Artifact if the session has tools that publish one, whatever their names; else the local file in the host's in-app browser or panel where that was measured; else the local file, named in plain words; for the working page with no file either, a recap in the chat (spec 008, FR-018).

### H4. Capability map, a new row for PDF

Added in increment 3, with the cells filled in from M7 and M11:

> | PDF of a view | printed by the agent from the finished web view (result of M7 per host); where the session cannot print, as spec 008 FR-026 says |

## Spec 005

Spec 005 is delivered. These lines get a note that spec 008 replaces them and keep their original text, so the record of why they were chosen stays.

### E1. plan.md, summary item 1

Now:

> eliminates CSS/JS duplication between `board-deck.html` and `tech-prd.html` during development while compiling into the exact same self-contained, strict-CSP HTML templates for plugin distribution.

Note to add: "Since spec 008 the plugin also ships the parts and their manifest, and a page carries only the parts its data needs."

### E2. plan.md, performance goals

Now:

> keep compiled template sizes compact enough for single-pass Artifact and shell writes.

Note to add: "Replaced by spec 008: pages are assembled from parts (SC-002), and an update sends only what changed (FR-012)."

### E3. plan.md, Constitution Check, Principle IV row

Now:

> runtime ships only static `templates/exports/*.html` with zero external requests or user-side scripts;

Note to add: "Spec 008 adds static parts and a manifest; still no outside request and no script required."

### E4. research.md, R1, rejected alternative

Now:

> *Load external CSS/JS files at runtime*: Rejected; violates strict CSP (`default-src 'none'`), breaks single-file Claude Artifacts, and breaks local double-click opening in `exports/`.

Note to add: "Partly replaced by spec 008. On 03/12/2026 a private Claude Artifact made of several files was published, rendered and updated in part, so pages hosted that way may load their own files. Pages opened from disk stay one file, for the reason given here."

### E5. contracts/export-blocks.md, scope

Now:

> governs `core/export-guidelines.md`, `core/package.md`, `templates/exports/board-deck.html`, `templates/exports/tech-prd.html`, and `scripts/checks/package_check.py`.

Proposed:

> governs `core/export-guidelines.md`, `core/package.md`, the template parts and their manifest (spec 008), the pages made from them, and `scripts/checks/package_check.py`.

## Modules that change with the code

Listed so nothing is missed; their wording is written in each increment, with the `writing-for-agents` skill: a new module for the working page, `core/package.md` §§1, 4, 6 to 13, `core/ask-protocol.md` §7, `core/router.md` (the end of its loop, "Requests for outputs" item 3), `core/specify.md` (after intake), `core/outcomes.md` (tech review and board decision), `core/workspace.md` (including "A declined write is final"), `core/drive-workspace.md`, `core/companions.md`, `core/export-guidelines.md`, the entry skills `idea`, `continue`, `status`, `package` and `help`, `templates/idea/coverage.md`, and the docs `commands.md`, `quick-start.md`, `reading-outputs.md` and `faq.md`.

## Narrowed on 04/12/2026

Fio approved both with "Đồng ý cả hai" (04/12/2026, relayed by the coordinating session). Neither changes the wording above; spec P9 and P10 hold the full text.

- **P3, FR-021**: the yes to go on updating a shared page holds until an update finds the page private. Turning sharing off and on again between two updates is not noticed.
- **P6, Drive mode only**: when printing fails after the format was chosen and the app cannot hand over a file, vibebiz says so and the user asks for the Google version, which downloads as PDF.

Fio approved one more with "Chấp nhận làm tròn" (04/12/2026, relayed by the coordinating session). It changes no wording above either; spec P11 holds the full text.

- **FR-010**: figures the user gave show on the idea page exactly as stored. Figures a page works out (totals, differences, shares, an inferred scale) are rounded for display: a share can be one point off at an exact half, and the scale a radar infers on the idea page, when its `max_ref` is unusable, shows 15 significant digits (with no `max_ref`, only its axis ticks show the scale).
