# Feature Specification: Artifact first

**Feature Branch**: `008-artifact-first`

**Created**: 2026-12-03

**Status**: Approved by Fio on 2026-12-03, with P1 to P5 and two edits (waiting time, version numbers). PDF rule corrected by Fio the same day (decision 9), with P6 and P7 approved the same day; these concern increment 3 only

**Input**: Brief from the coordinating session, relaying Fio's decisions of 03/12/2026:
- "trong quá trình làm thì nên bắt đầu bằng artifacts và luôn render ra artifacts là ưu tiên, khi nào user yêu cầu pack thì mới hỏi là pack về dạng nào"
- "việc cập nhật artifacts trong quá trình hỏi-đáp giúp cho users hình dung được real-time và không còn nặng về tạo và render nữa"
- "agent phải check và yêu cầu họ cài plugin riêng đúng từng loại, nếu không có thì không sinh. chứ tao không muốn nỗ lực đóng gói việc generate chúng vào vibebiz"

Supporting files: [research.md](research.md) (what was measured and what was not), [contracts/working-page.md](contracts/working-page.md) (parts, files, updates), [contracts/office-companions.md](contracts/office-companions.md) (PowerPoint and Word), [amendments.md](amendments.md) (wording that needs Fio's yes).

## Background

Today the user answers questions for several rounds and sees nothing until `package` runs. `package` then builds both views in one go, each from one large file: 528 KB for the board deck and 465 KB for the tech document (03/12/2026). Every page carries every chart and layout the product knows, even when the idea uses four of them, and a change to one sentence means writing the whole page again.

This feature turns that around. The user sees a page of their idea from the first answers, and it grows as they answer. The output format is a question only when they ask to package.

"Artifacts" is Fio's umbrella term for Claude Artifacts, Codex Sites and Antigravity's HTML view. This spec says **working page** for the page shown during the interview, and **views** for the board deck and the tech document made by `package`.

## Settled Decisions

All by Fio on 03/12/2026. Items 1 to 5 came through the coordinator's brief; items 6 to 12 were answered in this session through the question tool.

1. **Artifact first.** Work starts with a page and the page is the priority; the format is asked only when the user asks to package.
2. **Live during the questions.** The page is updated while the user answers, so rendering stops being one heavy step at the end.
3. **The export templates are split.** Each of the two big files becomes separate layouts or blocks.
4. **PDF, PPTX and DOCX are offered at packaging** ("Nên thêm").
5. **vibebiz does not generate PPTX or DOCX.** It checks for the right plugin for that type and asks the user to install it when missing. Without the plugin, no such file. No generator code, no library, no home-made substitute.
6. **One page that grows** ("Một trang lớn dần"). It shows what is settled, the figures so far, what is "chưa làm rõ" and what comes next. At packaging the board and tech views use the same blocks and stay two separate pages, so they can be shared separately.
7. **Updated after every round** ("Sau mỗi vòng"): first right after intake, then after each round. Only blocks whose facts changed are rewritten. A failed update is one line and the interview goes on.
8. **Codex shows the local page in the app** ("Trên máy, trong app"). A Codex Site only when the user asks for a link, because OpenAI hosts it and workspace admins can open it.
9. **The agent makes the PDF itself** ("agent tự xuất PDF"), directly from the finished web view and with no plugin. Corrected by Fio on 03/12/2026, relayed by the coordinating session: this spec had read the earlier answer "In trực tiếp" as the user printing the page, and the approval given that day covered the wrong reading. It replaces that wording on this point only.
10. **The working page lives in the idea's folder** ("Trong ý tưởng, MINOR"): a `view/` folder that can be deleted and rebuilt, with no existing file changed, and a constitution amendment saying how such an optional addition is versioned. "MINOR" is the level from 1.0 on. vibebiz is still in `0.y.z`, where by Fio's versioning rule a compatible addition bumps the last digit and an incompatible change bumps MINOR; so this addition is a PATCH now (0.1.x).
11. **The split ships first** ("Tách trước"), as its own increment, proven to render the same pages as today.
12. **Measurements.** A private Claude Artifact test was allowed and done. ChatGPT and Antigravity are measured on the evening of 03/12/2026, when their quota returns; until then this spec treats both as unmeasured.

### Proposed by this spec, approved by Fio on 03/12/2026

These filled gaps the decisions above left. Fio approved all five, with the waiting-time edit in P1 ("Duyệt, sửa luôn", relayed by the coordinating session). They are Fio's decisions from that date.

- **P1. Delay targets**: because of an update, the next question appears at most 10 seconds later (median), and the whole update takes at most 20 seconds (median). The first is what the user waits for; the second is how soon the page is right. The single measurements made so far sit above both when the agent works cold (FR-014, research "Delay").
- **P2. PowerPoint and Word are not offered on Antigravity or in Drive mode** in the first release. No suitable plugin exists in Antigravity's official catalogs, and in Drive mode Google Slides and Docs already download as PowerPoint and Word.
- **P3. A shared working page stops updating until the user says go on.** Otherwise someone the user shared the page with once would keep seeing every later answer live.
- **P4. No shell and no tool that publishes files means no working page in that session**, only a short recap in the chat. The agent never retypes a large page by hand for it.
- **P5. The Codex Site stays off** until one static page has been deployed with Fio's yes and its access and update behaviour recorded.

### Proposed with the PDF correction, approved by Fio on 03/12/2026

Fio approved both ("Duyệt cả hai", relayed by the coordinating session) from a summary of each, fallbacks included. They are Fio's decisions from that date.

- **P6. A session that cannot print**: vibebiz says so in one line and gives the web page with two or three plain steps to print it, so the user always has a way to a PDF. PDF stays among the choices there, described as printed by the user. The same applies when the user declines the print command or the file fails its check twice. Which hosts this concerns is unmeasured (M7); Cowork is the likely one.
- **P7. PDF when the idea is in Google Drive**: the agent prints from a temporary copy of the view and saves the PDF in the idea's `exports/` folder in Drive, with that folder's access unchanged. Where the Drive tools cannot upload a file from disk, the user gets the file from the session, or P6. Unmeasured (M11).

### Settled during the pull request's review, by Fio on 04/12/2026

Fio agreed to the coordinating session's recommendation ("OK theo lời khuyên của mày đi", relayed by that session).

- **P8. Writing a page without a shell keeps the rule of every other idea file**: the file tool writes the page at its fixed name in the idea's folder or in scratch space, also over the one an earlier session made, and stops where the session shows the name or its folder as a link to somewhere else. **Accepted risk**: a file tool can follow a link in a parent folder, or write over a file that has a second name elsewhere, without the session seeing it, so a page could land outside the idea's folder. `spec.md` and the other idea files, which hold the same answers, have been written this way since before this spec. The reference command, used where there is a shell, still checks both.

Fio agreed to two narrower promises the same day ("Đồng ý cả hai", relayed by that session).

- **P9. What P3 does not notice**: once the user has said to go on updating a page they shared, that yes holds until an update finds the page private. A page made private and shared again between two updates is not noticed and not asked about, and its new viewers see the new answers. Every update still needs the host to report who can see the page (FR-021).
- **P10. A PDF that fails late in Drive mode**: when printing fails after the format was chosen and the app cannot hand over a file, vibebiz says so and tells the user they can ask for the Google version next, which downloads as PDF. It makes none in that run. This narrows "always has a way to a PDF" in P6 for Drive mode.

Fio accepted one more the same day ("Chấp nhận làm tròn", relayed by that session).

- **P11. Figures a page works out are rounded for display**: the idea page shows a figure the user gave exactly as stored. A figure a page works out itself (a total, a difference, a share, the scale of a chart without a usable maximum) is rounded for display, and is not promised to the last digit. A percent share is a whole percent (one decimal where that would read 0% or 100%, and on the idea page "<0.1%" or ">99.9%" where one decimal still would) and can be one point off when the exact share ends in a half, also with everyday decimals: 0.33 and 0.55 show 37% for an exact 37.5%. Where a radar names a maximum (`max_ref`) it cannot use, the scale it infers instead is shown on the idea page to 15 significant digits, so its label can differ from a longer stored figure; a radar with no `max_ref` shows its scale only on its axis ticks. On the idea page, a total or difference no number can hold exactly shows "—". The board and tech views keep the display rounding they had before this spec.

## Clarifications

### Session 2026-12-03

Asked through the question tool while the spec was being prepared; the answers are Settled Decisions 6 to 12. A scan of the finished spec found no further question whose answer would change the design.

- Q: What does the working page show before the idea is ready? → A: One page that grows, with two separate pages at packaging (FR-008, FR-025)
- Q: How often does it update? → A: After intake and after each round (FR-007)
- Q: What does Codex use by default? → A: The local page in the app; a Site only when the user asks for a link (FR-018, FR-032)
- Q: How is a PDF made? → A: The agent prints the finished web view to a PDF and gives the user the file; no plugin (FR-026; corrected by Fio the same day)
- Q: Where does the working page live, and which kind of version change is that? → A: In the idea's folder, as an optional part, MINOR from 1.0 and PATCH before it (FR-016, amendment C4)
- Q: What ships first? → A: The split, as its own increment (Order of delivery)
- Q: Which measurements may run now? → A: A private Claude Artifact now; ChatGPT and Antigravity this evening, when quota returns (research M1, M2)

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Lighter pages that look the same (Priority: P1, increment 1)

A founder packages an idea as they do today. The deck and the document look and read exactly as before, but each page carries only the layouts their idea uses.

**Why this priority**: The live page is affordable only when one changed answer means one small file. Shipping the split alone proves that nothing the board sees has moved, before any behaviour changes.

**Independent Test**: Build both views for every fixture, the sample and the example from parts and from today's full template, and compare the rendered results.

**Acceptance Scenarios**:

1. **Given** any fixture, the sample data or the example idea, **When** a view is made from parts, **Then** its rendered content is identical to the same view from today's full template, in light, dark, print and phone width.
2. **Given** an idea that uses four kinds of block, **When** its board view is made, **Then** the page carries those blocks and what they need, and no other.
3. **Given** data naming a block the product does not know, **When** the page renders, **Then** it falls back as today, with no blank page.
4. **Given** an idea packaged by an earlier version, **When** it is opened or packaged again, **Then** it works without any migration.

---

### User Story 2 - Watch the idea take shape (Priority: P1, increment 2)

A sales director starts with "I want to remind customers to come back". After the first answers they get a private page of their idea: the problem in their words, the figures given so far, what is still "chưa làm rõ", and what comes next. They answer the next round; the page changes while they read the next question.

**Why this priority**: This is the change Fio asked for. The user sees progress, spots a wrong fact early, and learns what is missing without a lecture.

**Independent Test**: Run an idea through intake and two rounds in the Claude desktop app with a fictional case; look at the page after each, and at the idea's files.

**Acceptance Scenarios**:

1. **Given** intake has just been written to the idea's files, **When** the next question appears, **Then** the user has the page's link or location, one line saying it is a page in progress that only they can see, and the page shows the intake facts.
2. **Given** a round, or a tech review or board decision recorded outside a round, changes two facts, **When** the page updates, **Then** only the blocks holding those facts, the figures and the page's own state are rewritten, and the link is the same.
3. **Given** a figure appears in three blocks and the user corrects it, **When** the page updates, **Then** all three show the new value with its source, period and measured or assumed label.
4. **Given** something nobody has answered, **When** the page shows its place, **Then** it reads "chưa làm rõ" and is counted among what is still open.
5. **Given** an update fails, **When** the interview goes on, **Then** the next question is not held back, the user reads one plain line about it in the first message sent after the failure is known, and the next update brings the page fully up to date.
6. **Given** the user says they do not want the page, **When** later rounds and sessions run, **Then** it is not updated or offered again until they ask for it.
7. **Given** only a working page exists, **When** the idea's files are checked, **Then** nothing is in `exports/` and `status` and `latest_export` are unchanged.
8. **Given** the user returns days later with `continue`, **When** the session opens, **Then** the same link is given, and the page is rebuilt first when the idea's files are newer.

---

### User Story 3 - Choose the format only when packaging (Priority: P2, increment 3)

The founder says "đóng gói đi". Only now does vibebiz ask how they want the deck and the document. They pick the web page for the board and PDF for the tech team.

**Why this priority**: It completes "artifact first", but the working page already gives value without it.

**Independent Test**: Run one idea from intake to package and record every point where a format is mentioned.

**Acceptance Scenarios**:

1. **Given** an interview in progress, **When** rounds run, **Then** no question or offer names an output format unless the user raised it.
2. **Given** the user asks to package and the floor round is done, **When** the format round runs, **Then** it asks about the board deck (web page, PDF, PowerPoint, Google Slides) and the tech document (web page, PDF, Word, Google Docs), the web page recommended, showing only formats this host can deliver or set up.
3. **Given** the user chose PDF and the session can print, **When** packaging closes, **Then** they have the web page and a finished PDF of it, checked by the agent, and did nothing themselves to make it.
4. **Given** an idea packaged today and unchanged since, **When** the user asks for one more format, **Then** it is made from the same version's data, with no new version and no new questions about the idea.
5. **Given** the user chose PDF and the session cannot print, **When** packaging closes, **Then** one line says so and they have the web page with the print steps (P6), or, in Drive mode when the app cannot hand over a file, the next thing to ask for (P10).
6. **Given** a printed PDF with a slide cut off or a figure missing, **When** the check finds it, **Then** it is printed once more; a file that still fails is not delivered.

---

### User Story 4 - PowerPoint and Word through the user's own plugin (Priority: P2, increment 3)

The founder's board wants a PowerPoint file. vibebiz checks whether the app has the official PowerPoint plugin. It does, so vibebiz hands it the deck's content, checks the file that comes back, and tells the founder where it is. Without the plugin, vibebiz offers once to set it up and delivers the web page meanwhile.

**Why this priority**: Fio asked for these formats on the condition that vibebiz does not build them.

**Independent Test**: On one host with the plugin and one without, package the example idea as PowerPoint and Word; compare every figure in the files with the idea's data.

**Acceptance Scenarios**:

1. **Given** the plugin for that type is present, **When** the user chooses PowerPoint, **Then** the file is made by the plugin, and vibebiz names it to the user only after checking that every slide, figure, label and gap is there.
2. **Given** the plugin is missing, **When** the user chooses PowerPoint, **Then** vibebiz asks once about setting it up, makes no PowerPoint file in that run, and gives the web page.
3. **Given** the user answered "Không cần" earlier, **When** they package again, **Then** PowerPoint is not set up or asked about again, unless they ask for it themselves.
4. **Given** the file lacks a slide or shows a wrong figure, **When** the check finds it, **Then** one repair is tried; if it still fails, no file is delivered and the user is told in one sentence.
5. **Given** a plugin that would place the deck on someone's server, **When** it cannot make a local file instead, **Then** nothing is sent and the user is told why.
6. **Given** Antigravity or a Drive workspace, **When** the format round runs, **Then** PowerPoint and Word are not among the choices; when the user asks for them, vibebiz explains the Google Slides or Docs route and its download.

---

### User Story 5 - The same interview where no page can be shown (Priority: P2, increment 2)

A founder works in a terminal or on a phone with only Google Drive. The interview is the same; they get the nearest thing to the page that their app can show.

**Why this priority**: Parity across hosts is a constitutional rule, and a missing view must never break the interview.

**Independent Test**: Run intake and one round on each host in the fallback table (FR-018) and compare with its row.

**Acceptance Scenarios**:

1. **Given** Claude Code in a terminal, Codex CLI or Antigravity CLI with a local folder, **When** a round ends, **Then** the page file is updated in the idea's folder; the user is told once where it is and that they reload their browser to see changes.
2. **Given** a Drive workspace with Artifact tools, **When** a round ends, **Then** the private Artifact is updated and no page or page data is written to Drive.
3. **Given** neither a way to assemble nor to publish a page, **When** a round ends, **Then** the chat shows a recap of at most five lines (settled, figures, still open, next) and the interview goes on.

---

### User Story 6 - A link from Codex, only on request (Priority: P3, after increment 3)

A founder using Codex asks for a link to open on another computer. vibebiz says in one line that OpenAI hosts the page and the workspace's admins can open it, and creates the Site only after the founder confirms.

**Why this priority**: Local display covers the work; a Site moves business data to another host and has not been measured.

**Independent Test**: With Fio's yes, deploy a fictional page, and record who can open it and whether its link survives an update.

**Acceptance Scenarios**:

1. **Given** Codex, **When** the user never asks for a link, **Then** no Site is created or offered.
2. **Given** the user asks and confirms after the one-line notice, **When** the Site is made, **Then** it keeps the owner-and-admins access it starts with, and vibebiz never widens it.

### Edge Cases

- **The user declines the host's prompt to write or publish the page.** The page is stopped, as if they had asked for that; nothing is tried by another route, and the interview goes on. A declined write of the idea's own files still ends the run, as today.
- **The user edits a file in `view/` by hand.** The idea's files win. The edit is not read as a fact and is replaced at the next update.
- **The idea's files were edited by hand between sessions.** The page is rebuilt from them at the next `continue`.
- **`view/` was deleted.** The next round rebuilds it. The link is kept, because it is recorded with the idea's state and not in `view/`.
- **Two sessions work on one idea.** Publishing over a newer version is refused by the host; that counts as a failed update, and the next round starts from the live version.
- **The stored link was changed by someone who can edit the folder.** It is used only when its address is allowed and the host says the page belongs to this user; otherwise a new private page is made.
- **The user shared the working page.** Updates stop and one line says so, until the user says to go on (P3).
- **A contradiction reopens a settled category.** Its block shows the point as open again, and the old value appears nowhere on the page.
- **An idea in a crisis (`chaotic`).** The page may show the facts recorded; its next step is the crisis, and it offers no packaging.
- **All questions in a round were skipped.** Nothing changed, so nothing is updated.
- **Nobody to answer (unattended run).** The page is built once, at the end of the run, with its assumptions labelled.
- **The user asks for slides in the first message.** Nothing changes: intake, Round 1 and the floor round still come first. The working page is not the deck.
- **The user asks to share the working page.** vibebiz explains how they share it themselves and that it is a working page; it recommends packaging for the board.
- **An older vibebiz opens a workspace with `view/`.** It ignores the folder and the extra field, and loses nothing.

## Requirements *(mandatory)*

### Functional Requirements

**Split templates and data (increment 1)**

- **FR-001**: Each layout or block the views can show MUST be a separate part, and the shared core MUST be split so that a page carries only the core pieces its blocks need. Parts are named by what they draw, not by the release that added them.
- **FR-002**: A manifest shipped with the plugin MUST list every part, the block kinds it draws and the complete set of parts each kind needs, already worked out and in a fixed order, so that choosing the parts for a page needs no calculation beyond joining lists.
- **FR-003**: A page made from parts MUST render the same content as today's full template for the same data. "Today's full template" is the pair built at commit a48ee14, kept unchanged as the baseline, so that a fault introduced while splitting cannot appear on both sides. The baseline is retired only when a later change alters a block's look on purpose, and that change records it. A repository check MUST compare both for every fixture, the sample and the example. Captures in light, dark, print and phone width MUST accompany the change.
- **FR-004**: The parts, the manifest and any full template kept in the plugin MUST be generated from one source, and a check MUST fail when they drift apart.
- **FR-005**: Every page MUST keep today's protections: no outside request, no text from the idea's files run as code, and the same treatment of drawings and links. A page in one file MUST keep today's content policy; a page in several files MUST load only its own files.
- **FR-006**: `exports/data.json` MUST keep its shape and stay the one data file of a packaged version. Increment 1 MUST change nothing the user sees, is asked or finds in their folder, apart from smaller page files.

**The working page (increment 2)**

- **FR-007**: vibebiz MUST make one working page per idea right after intake is written to the idea's files, and update it once after every round whose answers changed a fact, when the round's answers and the next step are on file. A change recorded outside a round (a tech review, new cost figures, a board decision) updates it too, once per event.
- **FR-008**: The page MUST show, in this order: the idea in one sentence; what is settled, by topic in plain words; the figures so far; what is "chưa làm rõ" and who is to supply it; and what comes next. A topic's block MUST use the kind of block the views would use for the same content, as soon as the facts for it exist.
- **FR-009**: The page MUST carry a permanent visible label saying it is a page in progress and not the version to present ("Bản đang làm, chưa phải bản trình").
- **FR-010**: Every value MUST come from the idea's files as written after the round, or be worked out from those values and rounded for display (P11). The page MUST add no fact, MUST show each gap as "chưa làm rõ", MUST label each estimate "chưa qua kỹ thuật thẩm định" until the tech review is recorded, and MUST leave out the address-form decision. A framework MUST be named only when the user answered its question.
- **FR-011**: Every figure MUST be recorded once, with value, unit, source, period and measured or assumed label, before any block mentions it, and blocks MUST refer to it instead of repeating it. A number in an answer that cannot be recorded this way MUST appear as a gap naming what is missing and MUST NOT disappear.
- **FR-012**: An update MUST rewrite only the blocks whose facts changed, the figures when one changed, and the page's own state. The plugin's shared parts MUST be sent again only when the page first uses a new block kind or the plugin's version changed.
- **FR-013**: An update MUST NOT hold back the next question beyond its one attempt: no retry before the question, and where the host runs calls side by side, publishing goes out together with the question. The next question MUST appear at most 10 seconds later (median) because of an update. The first publication goes before the question, because its link comes with it. A failure is one plain line in the first message sent after it is known; the next update MUST bring the page fully up to date. A declined prompt stops the page and not the interview.
- **FR-014**: Two times MUST be measured separately on every host that shows the page, over the same five or more updates:
  - **Waiting**: how much later the next question appears because of the update. Median at most 10 seconds.
  - **Total**: from the start of the update until the page shows it, in three parts (writing, assembling, publishing). Median at most 20 seconds, of which writing at most 10, assembling at most 1 and publishing at most 9.

  A host above either target is reported to Fio with its numbers before release. A host that cannot run publishing beside the question waits for the total, so it is likely to be reported.
- **FR-037**: The first page is outside both medians, because it is published before the question that follows intake, so the user waits for all of it. From the single runs so far that is about 12 seconds of publishing plus the writing of the intake's blocks, which has not been measured on its own; with the cold writing run's 21 seconds it would be about 33 seconds. The user MUST be told in one line that the page is being made, and this time MUST be measured on every host and reported to Fio with the others.
- **FR-015**: The page is a view, not an export. Making or updating it MUST NOT write to `exports/`, change `status` or `latest_export`, need the floor round or count against the question budget. The floor round MUST still come before any export.
- **FR-016**: The page's files MUST live in `view/` inside the idea's folder, MUST be rebuildable from the idea's files alone, and MUST never be read as a source of facts. In Drive mode nothing of the page is written to Drive except its address in the idea's state (FR-017).
- **FR-017**: The page's address MUST be kept in an optional field of the idea's state, written by one module only and only when the address or the page's state changes, under the rules for stored addresses. The page MUST keep the same link for the life of the idea where the host allows it, and the link MUST be separate from the links of the board and tech views.
- **FR-018**: Each host MUST use the first row that fits what the session has, never the host's name:

  | The session has | The working page is |
  |---|---|
  | tools that publish a private Claude Artifact | the private Artifact, at one link |
  | no such tools, a local folder, a way to assemble the file, and an in-app browser or HTML panel measured to show it | the local file, shown there |
  | a local folder and a way to assemble the file (Claude Code in a terminal, Codex CLI, Antigravity CLI) | the local file; the user is told once where it is, and to reload |
  | Drive mode with no Artifact tools | a temporary local copy, only if the host has a measured way to show it; otherwise the chat recap |
  | none of these | the chat recap of at most five lines |

- **FR-019**: Artifact tools MUST be recognised by what they do (publish or update a private page), not by the single tool name `Artifact`.
- **FR-020**: vibebiz MUST publish the page private, MUST tell the user once, at the first publication, that only they can see it and that they can ask to stop it, and MUST remember a request to stop.
- **FR-021**: Before updating a published page, vibebiz MUST use what the host reports about it. When it belongs to someone else, a new private page is made. When the user has shared it, updates stop until the user says to go on (P3); that yes holds for that one page only, until an update finds it private (P9), and never for a page made later. When the host cannot report who owns or sees the page, no update is sent to it, whoever made it: a session that did not create the page makes a new private one and says so in one line, and the session that created it says so and goes on with the recap.
- **FR-022**: `idea`, `continue`, `status` and `help` MUST know the page: `continue` gives its link and refreshes it, `status` and the table of contents may link to it, `idea` and `continue` tell the user that a page they stop stays online until they delete it themselves, `help` explains what it is and how it differs from the deck. This feature adds no entry skill.

**Packaging and formats (increment 3)**

- **FR-023**: vibebiz MUST NOT ask about or offer an output format before the user asks to package, or accepts vibebiz's offer to package.
- **FR-024**: The format round MUST ask, after the floor round, one question for the board deck and one for the tech document, with the formats of User Story 3, the web page first and recommended. A re-package recommends the formats of the previous version. Where a host's question tool takes fewer options, the existing rule for that host applies.
- **FR-025**: The web views MUST always be made, whatever the format, as two separate pages, from the working page's blocks where those still match the idea's files. Every packaging rule on figures, gaps, labels, sources, history and final checks MUST still hold.
- **FR-026**: For PDF, the agent MUST make the file itself from the finished web view, with what the session already has, for example a browser on the machine that prints to PDF from one throwaway command.
  - **Plugin-free**: it MUST NOT ask for a plugin, install anything or send the page to a conversion service. vibebiz MUST ship no PDF library, script or layout engine: the PDF is the web view printed, with the view's own paper size and no browser header or footer. It MUST NOT use the user's signed-in browser profile for this.
  - **Checked before it is named to the user**: it opens; the paper size is the view's; the board deck has one page per slide, in order, and the appendix starts on its own page; the tech document has every section; nothing is cut off, judged by looking at the pages; every figure the view shows is there with its label, and so are the gaps and the draft mark. One more print is allowed. A file that still fails, or cannot be checked, is not delivered.
  - **No way to print** (P6, and P10 in Drive mode): one line says so, and the user gets the web page with the print steps, except in the case P10 names. Where the host blocks printing inside its own viewer, the steps say how to open the page in a browser first.
- **FR-027**: PowerPoint and Word MUST be made only by the companion named for that host and type in [contracts/office-companions.md](contracts/office-companions.md), with detection, one question, a remembered answer and pinned sources as `core/companions.md` already does. Without the companion there MUST be no such file. vibebiz MUST ship no generator code, library or substitute for them.
- **FR-028**: The handoff MUST give the companion the same content as the views, under the rules listed in the contract: identical figures with source, period and label; gaps and estimate labels shown; draft mark; no added facts, images or logos; local file only; nothing hosted or shared.
- **FR-029**: vibebiz MUST read the file back and check it against the version's data before naming it to the user. One repair is allowed; a file that still fails is not delivered. Layout quality is the companion's job and is not judged.
- **FR-030**: Adding a format to an unchanged packaged version MUST use that version's data and make no new version. The idea counts as changed when its requirement differs from the copy packaged with that version, or when a figure, decision, assumption or open question in its other files contradicts that version's data, whatever its date, or when its whole record is missing from that version's data and requirement and is dated on or after that version's day, or not dated. A detail the views shortened away from a record they carry is no change, and neither is an older record they left out; a file's own date does not decide, because packaging and an edit can fall on one day. When it changed, or this cannot be told, the user is offered a new packaging first.
- **FR-031**: PDF, PowerPoint and Word files MUST be kept in `exports/` beside the views and move to history with them. The PDF files are `board-deck.pdf` and `tech-prd.pdf`. In Drive mode, P7 applies to the PDF, and a PDF whose access is not exactly the history folder's stays where it is, with the user told.
- **FR-032**: A Codex Site MUST be created only when the user asks for a link and confirms after one line saying that OpenAI hosts it and workspace admins can open it. vibebiz MUST NOT widen its access. The option MUST stay off until User Story 6's test is recorded.

**Across all increments**

- **FR-033**: No skill may require a shell, a script or a network address beyond what the host already offers. Where a shell exists, assembling a page or printing it to PDF MAY each use one throwaway command, with no text from the idea on its command line.
- **FR-034**: Each increment MUST update, in the same change, every description it affects: docs, `help`, the README pair, `PRIVACY.md`, the changelog and the fictional example.
- **FR-035**: Each behaviour change MUST start from an eval case or fixture that fails without it. At least: page after intake, update after a round, no write to `exports/`, failed update, stopped page, shared page, figure corrected everywhere, no format question before packaging, missing Office plugin, a defective Office file caught by the check, a PDF made and checked, a defective PDF caught, and a session that cannot print.
- **FR-036**: The wording in [amendments.md](amendments.md) MUST be approved by Fio and applied before, or in the same change as, the code that depends on it.

### Key Entities

- **Part**: one piece of the page the plugin ships (a block kind, a shared piece or its styles), listed in the manifest with what it needs.
- **Working page**: the private page of one idea in progress. It has a label, an address or a file, and a state (shown, stopped by the user, paused because it was shared). It is derived from the idea's files.
- **Block data**: the content of one block, kept apart from the others, with the idea fields it came from.
- **Figure**: one number with its value, unit, source, period and label, kept once and used by any block.
- **View**: the board deck or the tech document of a packaged version.
- **Office companion**: a plugin or skill the user's app has, from a named official source, that makes a PowerPoint or Word file.

## Order of delivery

| Increment | Contains | Done when |
|---|---|---|
| **1. Split** | FR-001 to FR-006 | pages from parts match today's pages on every fixture, the sample and the example; no change the user can see; can be released alone |
| **2. Working page** | FR-007 to FR-022, FR-037 | User Stories 2 and 5 pass on every host offered; delays recorded per host; its amendments are applied |
| **3. Formats** | FR-023 to FR-031 | User Stories 3 and 4 pass; an Office type is offered only on a host where a real file was made and checked; PDF printing is recorded per host (M7, M11) |
| **Later** | FR-032 (Codex Site) | Fio says yes to a test Site and its result is recorded |

Each increment has its own plan check, reviews and release decision. All three are compatible, so each is a PATCH release while vibebiz is in `0.y.z` (0.1.x); from 1.0 they would be MINOR.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For 100% of fixtures, the sample and the example, pages made from parts show the same content as today's pages.
- **SC-002**: For the example idea, each view is at least 25% smaller than today's. The trial measured 31% and 32% before styles were split.
- **SC-003**: In every test session on a host that can show a page, the user has their page before the second question round starts.
- **SC-004**: Over at least five updates per host, the next question appears at most 10 seconds later (median) because of an update, and the page shows the update within 20 seconds (median). The first page's added wait is recorded beside them.
- **SC-005**: In every test session with a forced update failure, the next question is not held back, and the user reads exactly one line about the failure.
- **SC-006**: After a figure is corrected, 100% of its appearances on the page show the new value by the end of that update.
- **SC-007**: In every interview test where the user does not mention a format, zero format questions or offers appear before packaging.
- **SC-008**: Every PowerPoint or Word file delivered in tests holds all slides or sections, and 100% of its figures match the packaged data with their labels.
- **SC-009**: Zero pages are public or shared by vibebiz, and zero files are written to Drive for the working page.
- **SC-010**: In a hand test with at least three people who are not technical, each can say from the page alone what is settled and what is still missing about their idea.
- **SC-011**: On every host where printing was measured to work, 100% of the PDF files delivered in tests pass the check of FR-026, and the user took no step to make them.

## Assumptions

- The interview already writes every answer to the idea's files after each round, so the page needs no new question.
- Claude's hosting of a private Artifact is acceptable for the working page as it is for today's views. What changes is the moment: from the first answers instead of at packaging. `PRIVACY.md` says so (amendments).
- Claude Cowork offers the same private, several-file publishing measured here in the Claude desktop app's Code tab. This is unmeasured and checked in the Cowork smoke test; without it, Cowork publishes the page as one file.
- Only one Office type per view is made per packaging; the user can ask for another afterwards (FR-030).
- Google Slides and Docs keep working as today, from the same packaged data.
- The host measurements of the evening of 03/12/2026 change the fallback rows or the host tables, not the design: a host that cannot show the page falls to the next row of FR-018.

## Out of scope

- Editing the idea on the page, comments, or any input from the page back to vibebiz.
- A new look, a new block kind or a new framework.
- A page for several ideas beyond today's table of contents.
- Excel, images of slides, e-mail or any sharing by vibebiz.
- A PowerPoint or Word generator of any kind inside vibebiz, and any PDF library, script or layout engine shipped with it. Printing the web view to PDF is in scope (FR-026).
- `README.md`, `README.vi.md`, `assets/demos/layouts/` and `scripts/readme_gallery*` in this spec's branch: pull request 65 owns them now. Increments update the README pair after it lands.
- Links in the folders above a workspace file, for every file vibebiz writes (P8): a question for the whole workspace, not for the page alone.
