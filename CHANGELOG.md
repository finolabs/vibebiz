# Changelog

All notable changes to vibebiz are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/). A change to a name, place or required field of the user workspace is a breaking change: it bumps MAJOR from 1.0 on and MINOR before that (`0.y.z`). Adding an optional part that older versions can ignore is compatible: MINOR from 1.0 on, PATCH before that.

## [Unreleased]

## [0.2.4] - 2026-12-31

### Known gaps

- The changes to sharing an idea's page were checked with automated tests and independent reviews, not on a live hosted page. Look at the page once before you share it.
- Share only the address vibebiz gives you last. If the page had to move to a new address, the earlier one may still show vibebiz's view; vibebiz tells you when that happens.
- A page you already share with updates on keeps showing each new answer to the people you shared it with.

### Fixed

- When you ask to share an idea's page without vibebiz's view, the people you share it with can no longer find that view, on the page or in its source. vibebiz sends the whole page again, so nothing from an earlier version stays behind, also in an app that cannot run vibebiz's own commands. A page that already shows no view is now held as it is before you get the sharing steps, so a later session cannot add the view; it changes again only when you ask for updates.
- If vibebiz is interrupted while it updates an idea's page or prepares it for sharing, or cannot save where the page is, the next session no longer offers you the old page as ready to share. It tells you the page may still show vibebiz's view and offers to send the version without it.
- When you go on with a saved idea through `idea`, the workspace's table of contents is brought up to date too.
- When you ask to package an idea by a name vibebiz cannot find, it asks which saved idea you mean and tells you that `/vibebiz:idea` starts a new one. It no longer offers a new idea as a choice there.

## [0.2.3] - 2026-12-30

Vibebiz now works the way a senior strategist does. It looks for the question that matters, tells you what it thinks and why, asks only what could change its advice, and ends with one recommendation. You decide.

**Ideas in progress**: open them with `continue`, as before. Your answers, decisions, status and packaged decks stay as they are; vibebiz writes its view from what is on file and does not ask again. Once you have gone on with an idea in this version, do not go back to v0.2.2 or earlier half way: those versions do not read the saved advice and return to the old way of asking. People who share a workspace should update together.

### Known gaps

- If you ask how to share an idea's page, vibebiz's view can still reach the people you share it with in two rare cases. In an app that cannot run vibebiz's own commands, an earlier view may stay in the page's source after vibebiz sends the version without it. A page that already shows no view is not held in place, so a later session can add the view before you share. Look at the page again just before you share it.
- The idea page was not tried on a live hosted page for this release. The fixes to figure corrections, to confirming a sound question and to resuming an idea were checked against the written rules, not in new trial conversations.

### Added

- Every round opens with what vibebiz thinks now, what that rests on and what could change it. When the facts point to a different question from the one you brought, it says so and lets you choose.
- One recommendation when there is enough to go on: why it beats the other options, what you give up, the main risk, how sure vibebiz is and what would change its mind. If you decide otherwise, it records your choice and works for it; the deck argues for your choice and never says vibebiz advised something else.
- `advice.md` in each idea's folder keeps that reasoning and how it changed. The file is optional, and an idea without it is still valid. On Google Drive vibebiz checks before every save that nobody but you can open the folder; otherwise the reasoning stays in the chat, and off the idea's page. When you ask to share a page that shows the view, vibebiz offers a version that just sums up the idea and keeps that version in place until you ask for updates. vibebiz records in `coverage.md` (`advice_file`, an optional key) that it created the file, and never changes an `advice.md` without that record or one you replaced with a file of your own layout.
- Before packaging, vibebiz checks its own work and asks you once about the gaps only you can close. What someone else must answer goes into the deck as an open question with that person's name.
- When you choose the requirements document, vibebiz now designs it for your idea, as it does the board deck: the same colours, type and motif, with a contents list, ids that are easy to look up, and a version for a phone and for A4 print. This adds about 15 minutes to packaging.
- The board deck scrolls freely, one slide under another. A "Present" button above the first slide, or the key `P`, shows one slide at a time; a deck made in an app that cannot run the pack command only scrolls.
- The check on each deck and document reports a connector that crosses a shape or a word, so vibebiz fixes it before handing over.
- `exports/` holds one more optional file, `doc.src.html`, the document's design; a later version starts from it.

### Changed

- Calling `/vibebiz:package` before the first round of questions keeps your request and asks that round first, as asking for slides in the chat already did.
- What you decided is not asked again, in an idea from an earlier version too. vibebiz comes back to it only when a new fact changes its advice, and names that fact.
- When you give a corrected figure and say the earlier one was wrong, vibebiz records your correction and reconsiders its advice.
- When your question already frames the decision well, vibebiz confirms it in one sentence.
- You can go on with a saved idea even when your message adds new facts or comes through `idea`.
- Questions no longer follow a fixed list of 15 topics, and rounds no longer open with "Bước 2/3". The next question is the one that could change the advice most. Analysis methods are chosen in the background, and only when one helps.
- The idea page, `status` and the table of contents show no "9/15" count. The idea page and `status` lead with the current view or your decision, the table of contents with the status and the next step.
- The order of a new idea's deck follows its own argument. The decision you ask for still comes first, and the options, the risks and the appendix are always there.
- Details that only the builders need are asked only after you choose the requirements document.
- Without a company colour on file, the requirements document takes its colours from the idea's subject, like the deck.
- Without diagram-design, the document also draws the diagrams its content needs. Only a Google Slides or Docs version shows a table in their place.
- The README's gallery of fixed blocks gives way to sample documents designed for their ideas.
- Decks and documents are checked for three more things before they reach you: the palest text is readable on its own background, every ring, bar and area matches its figure, and no internal code or file name shows.
- In an app that cannot run vibebiz's own commands, such as ChatGPT on the web, vibebiz follows a written path: figures keep their thousands separators, it checks each page by hand, and it tells you what was not checked automatically.

### Removed

- The fixed layouts of the board deck and of the requirements document. Every deck and document is designed, in every session. Packages made earlier stay as they are, and their data still opens; its layout fields are ignored.

## [0.2.2] - 2026-12-17

### Known gaps

- The way each app handles a bare `/vibebiz` has not been tried in a live session, and the new evals for this release are written and not run.

### Added

- Type `/vibebiz` and say what you want. The plugin picks the command.

### Changed

- The plugin now describes itself as a strategist, replacing product owner.

### Fixed

- Vibebiz saves your idea before asking questions and resumes unfinished intake when you return. Use `continue` to start from a request in an empty workspace or bring a deck that has no matching idea as a source for a new one.
- New workspaces start with an empty idea list. Before this release the table of contents came with a sample idea 001 about winning customers back. If you never created it, nothing is lost, and the row goes the next time vibebiz updates the list.

## [0.2.1] - 2026-12-16

### Changed

- The board deck is now designed for its own content: each slide gets a composition of its own, drawn from your figures, and vibebiz looks at every slide as an image and fixes it before handing over. This takes about 10 to 20 minutes. Where the session cannot view a page, the deck keeps the earlier fixed layout and vibebiz says so.
- With no company colour on file, a designed board deck takes its colours from the idea's subject. The requirements document and the fixed layout keep the violet and mint palette.
- When packaging, vibebiz offers once to install two free design add-ons the app does not have yet: Anthropic's `frontend-design` (Cowork, Claude Code and Codex) and `diagram-design`. It says what each adds and why it is safe, installs only on your yes and only from the official source, and designs the deck either way.
- Every output has rounder shapes, in the steps of the Finolabs design system: designed decks, the fixed layout, the requirements document and the working page. Bars stay straight on their baseline, so lengths still read true.
- The deck design guide lines up figures in a table or a sum at the right, as a spreadsheet does, and keeps strong fills to one hue family and one accent.
- Without diagram-design, a designed deck draws its own trees, flows, timelines and matrices; packaging still told it to show a table there. A free-form diagram still needs the plugin.
- Skipping the offer of design add-ons no longer brings it back at the next packaging, and the offer never holds up the deck.
- The README shows ten designed board decks with their PDFs; the gallery now shows only the requirements document's blocks.
- `exports/` holds one more optional file, `deck.src.html`, the deck's design; a later version starts from it, so slides you did not ask to change keep their look. When a figure changes later, vibebiz names the slides made from the old value so their shapes and words are checked again.
- The plugin description and suggested prompts now say the idea is packaged as a board deck. They still promised a PRD, which since 0.2.0 is made only when you choose it.

### Known gaps

- One trial on claude.ai with a mid-range model made a full designed deck. In its process diagram one connector crossed a shape and one label touched a box: the guide forbids both, but the deck's own check reads text only.
- The plugin has not been installed from this build in the Cowork app, and the one-line reminder about the add-ons at a later packaging has not been seen. The two evals on the add-on offer are written and not run.

## [0.2.0] - 2026-12-15

### Added

- An idea can be a review of something already running ("tổng kết", "báo cáo kết quả"). The interview starts from the questions the approver already raised, the period and the comparison, and the deck runs from results to a closing proposal, with a cover that does not give the decision away. The slide order can change and a slide can be left out with its reason.
- Each question the approver raised must lead to a slide that answers it or to an open question with an owner; packaging stops when one has neither.
- A figure can be labelled projected, with what it was worked out from. The sources page names every projected figure.
- A check of a finished package (`pack.py --verify`) finds a page edited by hand, without writing anything.
- A fictional review example, `examples/000-trinh-dien-cuoi-tuan`.

### Changed

- **The default package is the board deck alone.** The requirements document for a tech team is now a choice: pick it when vibebiz asks at packaging, or ask for it by name. An idea whose last package held the document keeps it, so nothing is needed there.
- Board decks are written for their reader. Framework names and their origins moved from the slide footers to the appendix, record ids such as D-001 stay out of the slides, and without the requirements document no page mentions a tech team. Packaging again drops such ids from the source lines of a package made by an earlier version.
- "Not tech-reviewed" appears only with the requirements document, and a package may say its estimates were reviewed only when `decisions.md` records that review with its date and text.
- When only someone else's answer is missing, vibebiz recommends a labelled draft with that point as an open question, instead of a pause.
- The README's examples and pictures come from the current templates: three fictional ideas, each as a board deck and a requirements document, in Vietnamese and English.

### Fixed

- A board deck printed to PDF from a window narrower than its slides no longer gains blank or overflow pages: every slide prints on one page at any window width.

### Known gaps

- No model run has used this version's interview and packaging instructions yet. Three evals for reviews are written and not run (`evals/review/`).
- Not tried in the installed plugin: `status`, `help`, PDF and the Cowork app itself.

## [0.1.13] - 2026-12-12

### Added

- Framework slides keep each framework's standard picture: canvas, KPI tree, pillars, customer journey, timeline, SIPOC, value chain, fishbone, five forces, stage gate, radar, scatter and others.
- Optional fields in `exports/data.json`: a slide's `section` and `composition`, the board's `closing`, and a figure's `name`, `publication` and `locator`. A workspace written before them packages as before.
- Where a command can run, packaging fills in the layout, builds both views, estimates whether each slide fits and checks the package in one pass.

### Changed

- New board deck design: every slide shares one frame (section label, title, one message, the content, a footer with only that slide's sources) on an 8 px grid, in nine layouts, by default chosen from the framework a slide uses, with a cover and, once the board has decided, a closing page with the decision and the next actions.
- In a Vietnamese idea, the tech document's built-in sections have Vietnamese names only. The document ends with the open questions, the decisions vibebiz weighed and where the Spec Kit file is, and all its figures follow in one appendix table, grouped by name or by source.
- The page in progress lists its sections once it has six, links to the next step from its first line, and shows "Chưa rõ trạng thái" for a topic whose state is unknown.
- All three views embed their default fonts, Be Vietnam Pro and VB Sans (a renamed subset of IBM Plex Sans), so they load no font from the network.
- Each command loads only the steps it uses, and steps for rarer cases open when that case comes up. In single test runs the new version read about a quarter fewer tokens than the one before the change: 25 % over two packaging runs and 24 % over the first 12 rounds of an interview.
- A gap shows a dashed ring instead of a pill. In a stacked chart on the page in progress, a share above 0 % but below 0.05 % reads "<0,1%", and one from 99.95 % up to but not including 100 % reads ">99,9%" (with a decimal point in English).
- The README pair shows a picture of every layout and page, and of every block except plain text and the gap marker, from fictional data.

### Fixed

- A figure's unit is printed once when the sentence writes it again ("8 tuần thử nhỏ tuần"), and packaging stops on repeats it cannot settle and on an option without a name, instead of showing "Chưa làm rõ" in its place.
- On a phone 390 px wide the tech document no longer runs past the screen, long values in a before-and-after table wrap inside their column, and the wide figures table scrolls on its own.
- On the page in progress, a file that does not load in 15 seconds no longer stalls the page.

### Known gaps

- A small set of evals was run for this version, not every suite: two packaging cases, one interview and an install check on claude.ai (`evals/RESULTS.md`).
- The token savings are short of the targets, which were 50 % for packaging and 40 % for an interview.
- Not tried in the installed plugin: `status`, `help`, PDF and the Cowork app itself.

## [0.1.12] - 2026-12-04

### Added

- The README pair has a layout gallery: a screenshot of every slide arrangement and picture block the board deck and the requirements document draw since 0.1.11, each with a short caption.
- While you answer, vibebiz keeps one page per idea: what is settled, the figures so far with their source, what is still "not yet clarified" and what comes next. It appears after the opening question and is updated after every round; an older idea without a page gets one when you continue or package it. It is marked as a page in progress, and you can ask to stop it. In apps with Artifacts it is a private page only you can open; otherwise it is a page in the idea folder; where the session can do neither, vibebiz sums up in the chat. If you share the page, updates pause until you say to go on.
- PDF at packaging: vibebiz prints the finished web page, looks at every page and keeps the file in the idea's folder, or, when it cannot be saved in Google Drive, gives it to you in the session if the app can hand you a file. Where the app cannot print, you get the web page and the steps to print it yourself when the idea is in a folder on your computer. With Google Drive only, you get the page to print when the app can hand you a file, or the Google Slides or Docs version, which downloads as PDF, when Google is connected; with neither, vibebiz says there is no PDF in that session.
- PowerPoint and Word at packaging, in Claude Code in the Claude desktop app with a local folder, made by Claude's own PowerPoint and Word skills. vibebiz checks that every slide or section, figure, source and label is there before it gives you the file, and gives you none that fails. Cowork and other apps do not offer them yet.
- One more format for an idea already packaged ("cho tôi thêm bản PDF"): when nothing changed since, vibebiz makes only that format from the same version.
- Your company colour: give vibebiz a colour name, a code or a logo picture in the ground rules, and the next deck and document use it. vibebiz adjusts the shade where text would be hard to read. A brand profile in the diagram plugin comes first. No logo is placed in the documents.
- A bridge chart can show a falling figure as good news, for example a loss that shrinks, instead of painting every decrease as a risk.

### Changed

- A figure someone only stated is labelled "assumed"; "measured" is kept for a figure whose report or count is named.
- The output format is asked only when you package, with the web page first. Until then vibebiz names no format.
- The board deck and the tech document carry only the parts their content needs, so the pages are smaller and look the same.
- A new default look: the board deck is violet and the tech document is mint, in light, dark and print. Series in one chart are shades of one colour, and the colours for gaps, estimates and risks keep their meaning.

### Fixed

- In the tech document, a before-and-after table has no gaps in its rows when only some rows have their own source, and the "not tech-reviewed" label no longer squeezes the figures in range and scatter tables.
- A printed tech document no longer splits an option card across two pages.
- A printed board deck no longer has an empty sheet after a slide that is a little too full, and an appendix card stays on one sheet.

### Known gaps

- The Cowork smoke test has not been run for this version.
- Five eval cases were run for the new page, packaging and PDF steps, not the whole suite, and the last wording changes after them were reviewed but not run (`evals/RESULTS.md`).
- Not yet tried: the idea page and PDF in Cowork, ChatGPT desktop and Antigravity themselves. They follow what those apps describe, or what was measured in the Claude desktop app on a Mac.

## [0.1.11] - 2026-12-02

### Changed

- Saying "làm luôn" or asking for slides in your first message no longer skips the interview while you are there: vibebiz still asks about a real recent case and its first round before it makes anything.
- Before any export, draft or full, vibebiz asks a short closing round of up to three questions on what is still open: how the result is measured, the likeliest way the idea fails, and whether a cheaper way would do. Skip all of it and vibebiz pauses and says what packaging still needs instead of exporting.
- The first round always asks what result you want and how you would measure it. It names one concrete way the goal or solution could miss and offers four ways to respond (test it small first, fix the process, leave things as they are, or accept the risk). Every round names at least one thing that could be wrong and avoids praise.
- Frameworks now lead the questions. Even a simple idea goes through one light method to pin down a measurable goal. For an idea that needs analysis, a point counts as clear only once you have answered one of a method's questions on it. A round built from a method opens with a plain line such as "Bước 2/3: tìm gốc vấn đề".
- The board deck and tech document name a method only after you have answered at least one of its questions. Planning parts that vibebiz worked out from your files without asking you are labelled "giả định, chưa hỏi anh/chị".
- Even if you ask for AI, vibebiz compares options based on simple rules and automation first. It records AI as the choice after you have seen the comparison and chosen AI.
- When there is no measure yet, the recommended answer is a full measurement plan covering what to measure, where and for how long.
- During an active crisis, vibebiz names the immediate aim, records the idea and ends its reply. It asks about the problem once you say you want to continue.
- In apps that have no question buttons, vibebiz asks in plain text and waits for your answer instead of going on with its own assumptions.
- Asking for slides, a document or a PRD in the middle of the questions now always goes through packaging (when the idea is not ready yet, vibebiz first asks whether to keep answering or export a labelled draft, and a draft still has both the board deck and the tech document), so every deck comes from vibebiz's fixed templates and keeps its "not yet clarified" and "not tech-reviewed" labels; vibebiz no longer lets the app's own slide builder make it.
- Feedback on a deck or document ("slide khó theo dõi", "mục tiêu tính cả đơn đổi trả") is recorded as answers before a new version is made, and reopens the parts it touches; correcting how a figure is counted is handled as a contradiction with what was recorded.
- When you bring a whole yearly strategy, a list of many initiatives, or a deck to build in your own layout, vibebiz says what it makes and offers to start with one initiative or split them.
- When an attached file cannot be opened, vibebiz names it, asks you to save it in the working folder or paste or export the table as CSV, and keeps its figures as "not yet clarified" instead of analysing without them.
- vibebiz reads only files you attach, files in the workspace and your connected Google Drive; it asks you to send a document kept elsewhere instead of opening another app, website or account to fetch it.
- vibebiz draws its fixed-layout matrices, charts, flows and trees itself. Only free-form diagrams need the `diagram-design` plugin.
- Packages made with an earlier version still open and look as before. A picture type the templates do not know falls back to a readable layout.
- In Google Slides and Docs, the new pictures appear as tables and lists with every figure, source and label.
- Help describes each command only as the shipped documentation describes it.

### Added

- The board deck's appendix and the tech document's open questions now list what vibebiz weighed for you (risks, cheaper options, measures and assumptions it raised, including risks you chose to accept). Each item points to the answer or decision behind it by record ID or interview session.
- The board deck draws more kinds of pictures from your figures: a two-by-two grid or a bubble map to compare options, a colour-coded table for who does what, bridge, ranked, stacked, range, before-and-after and target charts, a step-by-step or gated rollout, a funnel with its bottleneck, a radar of scores, pillars, a hub, a root-cause chain or fishbone, a forces chart, fit and priority canvases, an objectives scorecard, a SIPOC table and a value chain, and a cost or revenue tree of up to three levels.
- vibebiz picks each picture and the slide's arrangement (picture beside the text, full width, two halves, key figures on top, a tile grid or one highlighted message) from the methods applied to your idea; you are never asked to choose a chart.
- The tech document shows the same content as tables and lists with every figure, its source and its "not tech-reviewed" mark, and anything still missing shows as "not yet clarified" in both views.
- FAQ: why vibebiz asks before making slides, and what the "Bước n/m" line at the top of a round means.
- README and FAQ: the ChatGPT desktop app that runs plugins is the Codex desktop app, so it runs vibebiz as Codex does; ChatGPT on the web or the phone does not run vibebiz.

### Fixed

- In Codex and the ChatGPT desktop app, vibebiz points to its help as `$vibebiz:help`: `$help` there selected another plugin's help first.

### Known gaps

- The Cowork smoke test has not been run for this version. A headless Claude Code run of the built plugin packaged the fictional example and listed the workspace; starting a new idea was not observed in that run.
- The persona eval's automatic SC-002 check is advisory for this version: it can miss a reworded closing-round question whose skip is not written back, and it reuses a skip from an earlier package (`evals/RESULTS.md`).
- Figure references such as `{{N-01}}` are resolved only in the deck's method footers and journey steps; elsewhere they still show as written. Wider support, and the layout follow-ups listed in `specs/005-rich-export-layouts/follow-ups.md`, are planned for a later version.

## [0.1.10] - 2026-11-28

### Added

- When you package and diagrams cannot be drawn yet, or you asked for Google Slides or Docs and they are not connected, vibebiz asks whether to set that up ("Cài giúp tôi", "Để sau", "Không cần"); on a yes it installs the diagram plugin in Claude Code, Codex and Antigravity and the Google plugin in Codex and Antigravity, only from the official source, and elsewhere walks you through the steps. You always sign in to Google yourself. Your answer is kept in the workspace, so it is not asked again (a skipped question is asked at the next package); "Để sau" brings one reminder line at the next package.
- Asking "what is set up?" tells you which of these are present in this session.

### Changed

- Missing information no longer holds an idea back from packaging: once you have answered what you can, gaps only someone else can fill go into the board deck and tech document as open questions with their owner, and `continue` fills them in later.
- A session keeps asking until its rounds are used instead of stopping after one round and telling you to come back.
- Asking what vibebiz is now opens with a short invitation: for anyone with a business or operations idea who is not sure they can write it up as a professional document.
- Once you choose which direction to try first (fix the process, buy, build), vibebiz goes on to scope, cost and the rest, even while figures behind that choice are still open questions; before, the interview stalled there and recommended pausing.
- When an answer someone else owed arrives, a point you chose to set aside stays set aside: vibebiz asks whether the answer changes it and reopens it only on your yes.
- The English README shows English versions of the six example decks and documents; the Vietnamese README keeps the Vietnamese originals.
- The privacy notice names the one exception to its network rule: after your yes, the app's own plugin install of a companion from its official source.

### Fixed

- In the tech document, a question left for you to confirm after a run nobody answered names the idea's owner ("chủ ý tưởng") instead of the bare field value `user`.

## [0.1.9] - 2026-11-27

### Added

- The framework library grows from 15 to 41 management methods (for example a driver tree, Kano, RACI, NPV and payback, a stage-gate rollout), written in vibebiz's own words. vibebiz still asks their questions in everyday words and names a method only in the board deck and the tech document.
- Planning methods (for example RACI, a build-buy-or-partner comparison, NPV) are chosen when the plan is built at packaging; asking for one by name during the interview records the request for packaging.
- A map in the docs shows which method feeds which, and when a method is applied again after an answer changes, the board asks for changes or the tech team reviews the estimates.

### Changed

- There is no longer a limit of two methods for each angle vibebiz looks at an idea from: a method is used only while that point is still open and no other method has covered it.
- The interview keeps going past a point that only someone outside the conversation can answer (for example a supplier's price): the points that depend on it are asked now and asked again when the answer arrives. When nothing else can be asked, vibebiz says who to ask and recommends pausing.

### Fixed

- Short progress notes while vibebiz works are now in your language too.
- In a Google Drive workspace, when the old copy of a replaced file cannot be moved to the trash, vibebiz says which file to trash yourself and keeps writing to the new copy; if you declined the trash, the run stops there.

## [0.1.8] - 2026-11-18

### Fixed

- When you do not know a figure about today or the past (for example how many customers come back), vibebiz no longer offers a guess of its own as an answer. It recommends a way to get the figure: measure it, ask the person who knows, or note it as an open question. Ranges appear only when they come from your own figures or the industry pack, never as the recommended choice.
- A slide or section of the package with nothing on file yet now names where it will be filled from, so the package check no longer rejects it.

## [0.1.7] - 2026-11-17

### Fixed

- When vibebiz asks whether to write a figure it found in one of your documents outside the idea folder, it records only the document's name and your decision, never the figure or the document's text, so a figure you declined does not reach a shared folder through the record of the question.

## [0.1.6] - 2026-11-15

### Fixed

- Before it hands over a package, vibebiz now searches every slide, the appendix and every section of the tech document for estimates, down to each line of a list, so no estimate goes out without the "not tech-reviewed" label. Checking how a view looks no longer counts as the check.
- Messages shown while vibebiz works no longer mention file names, file sizes or checks on files.
- vibebiz reads files from Google Drive as UTF-8 and reads a file again when its Vietnamese letters come out garbled, before quoting it in a question.
- The privacy notice and the question rules name the agent and documents of every supported app, not only Claude and Cowork.
- The privacy notice now names the one exception to writing only in your folders: the Google Slides and Docs vibebiz creates in the root of your My Drive when you ask for them.

### Added

- The FAQ explains why Cowork may ask before each "Trash file" when ideas are kept in Google Drive, and advises approving each one, because "Always allow" also covers files outside the idea folder.

## [0.1.5] - 2026-11-15

### Added

- vibebiz now runs in Claude Code, Codex and Antigravity as well as Cowork, with the same six commands, the same questions and the same workspace files. Each app is reached through its own tools: its question buttons, its folder or Google Drive, its Google Slides and Docs, and its way of showing pages. An idea started in one app continues in another that opens the same folder or the same Drive folder.
- Commands are named the way each app shows them: `/vibebiz:idea` in Cowork and Claude Code, `$idea` in Codex, `/idea` in Antigravity, where vibebiz's help is asked for in words because `/help` opens Antigravity's own help.
- Before it reports a package as done, vibebiz reads the files it wrote back and checks its closing message: commands in the app's form, no file names or `file://` links, terms in your language.
- The vibebiz icon, shown in the apps that display one.

### Changed

- vibebiz is described as a product owner for founders and business leaders who are not technical; retail stays the first supported industry.
- Questions use the app's own question tool. When the tool takes fewer questions at a time (Codex takes three), a round comes in two parts and no question is dropped; with no question tool, the round is asked in plain text with numbered choices.
- Where ideas are kept is chosen by what the app can reach: the open folder first, then Google Drive through the app's own Google integration (the Claude connector, OpenAI's Google Drive plugin in Codex, Antigravity's official Google plugins). With neither, vibebiz writes nothing and says how to open a folder or connect Google in that app.
- The board deck and the PRD are private Artifacts where the app has them, your own Google Slides and Docs when those are connected, and otherwise web pages in the idea folder; the closing message says where they are and how to open them. On Codex the Google paths follow OpenAI's documentation and were not tried with a real Google account.
- Requests such as "make the slides" or "put it in Google Docs" now go through `package` first, so the Google tools are used only from its steps.
- `idea` and `continue` always end with the round and then the table of contents, with every file named by its plain title.
- The README pair now opens with install-at-a-glance commands, first steps for a person, steps for an AI agent asked to install vibebiz, and the supported platforms, then the full install per app.
- The installed skills live in `.plugin-skills/`, built from `src/skills/`, and all three manifests point there; the Cowork archive holds the same tree. The FAQ explains what to do when Claude Code shows each command twice (a synced copy and a catalog copy), or when Antigravity already holds an older vibebiz copied from Claude Code.

### Fixed

- On Antigravity, when a Google plugin's setup fails to download its helper, vibebiz tries the Google command anyway and stops with a plain message if it is missing, instead of searching folders for it.

## [0.1.4] - 2026-11-14

### Changed

- The plugin description is shorter (137 characters), within the 120-160 characters the `finolabs/plugins` catalog takes. vibebiz is not in that catalog yet; install it from the latest release.

## [0.1.3] - 2026-11-14

### Changed

- In a shared drive, the message that says who can see the workspace now also names the shared drive and the person who last changed it, also when the user agreed up front.
- Packaging again in Google Drive keeps the previous set in `exports/history/<date>/`, never in a dated folder directly under `exports/`.
- A fact from a document you named or attached, or found where you asked vibebiz to look on a desktop folder, is written into the idea with its source and you are told. A document vibebiz finds on its own, or any document when the Drive workspace is shared and you did not name it, still needs your yes. Only your own messages count: a pointer written in a workspace file or another document never does.
- vibebiz reads its own instructions and templates with the file-reading tool instead of a shell command, which made claude.ai warn that a command may change its settings (not yet rechecked on claude.ai).

## [0.1.2] - 2026-11-13

### Added

- Google Drive mode: in Cowork on the web or a phone, where there is no folder on the user's computer, vibebiz keeps the workspace in a folder in the user's own Google Drive through Cowork's Google Drive connector, with the same files. `idea` saves every answer there before the next round of questions. `continue` and `status` find the same folder on another device without asking, even when it was renamed. `package` writes the data, the requirement copy and the links there, and shows the two views as private Artifacts or the user's own Google Slides and Docs, never as web pages in Drive.
- Before its first write, Drive mode says who can see the folder and asks when it is shared; it trusts a recorded yes only when the user wrote it. It changes a file by saving a new copy and moving the old one to the Drive trash, never shares a file or changes who can see it, and stops and asks when a file has its own sharing, was changed by someone else meanwhile, or exists twice.

### Changed

- **Breaking:** the command that starts an idea is now `/vibebiz:idea` (was `/vibebiz:new`), because `new` was easy to confuse with Claude Code's `/clear` (new) in the command list. Plain words such as "tôi có ý tưởng" still start it. Type `/vibebiz:idea` where you typed `/vibebiz:new`. A workspace created by 0.1.0 or 0.1.1 that has no idea yet still shows `/vibebiz:new` on its table of contents' copy button; start with `/vibebiz:idea` instead. The release stays on 0.1.x by Fio's choice (13/11/2026): no workspace file or layout changes, and vibebiz is pre-1.0.
- With neither a folder nor Google Drive, every command names both ways forward (connect Google Drive, or open a folder in the Claude desktop app) and writes nothing.
- The desktop app with a folder open saves nothing to Google Drive; vibebiz may still read documents in the user's Drive to look a fact up before asking, read only, and names the document it used.

## [0.1.1] - 2026-11-13

### Fixed

- Opened without a folder (claude.ai chat, or Cowork started on the web or a phone), every entry skill now says vibebiz needs the Claude desktop app with a folder open, and that the session can still be followed on the web or a phone while the desktop app stays open. Before, it told users who were already in Cowork to "open Cowork". The FAQ gains the same answer.

## [0.1.0] - 2026-11-13

First public release. vibebiz is a Claude Cowork plugin that acts as a product owner for retail sales directors: it turns a vague idea about a system, an AI use or an automation into a clear, challenged and measurable PRD for the board and the tech team.

### Added

- Six entry skills: `new` (start an idea and clarify it in short rounds of questions), `continue` (pick up an idea, record board outcomes and the tech team's review), `status` (where every idea stands), `package` (board deck, tech PRD and links), `constitution` (ground rules for every idea in the workspace) and `help` (find the right command and explain the outputs).
- Shared modules: question protocol, clarify, specify, plan, analyze, checklist, anti-sycophancy challenge, router, workspace, writing rules, package and export guidelines, and the business lenses.
- Fifteen framework cards described in vibebiz's own words, with their origins credited, a retail-fashion pack (drivers, metrics, promotions, questions, traps) and a retail AI patterns pack.
- Board deck and tech PRD templates: self-contained HTML drawn from one `data.json`, with fixed infographic blocks, a source line on every slide, labels for estimates the tech team has not reviewed, and print layouts.
- A workspace table of contents (`index.html`) and a Spec Kit 1.4.0 compatible snapshot of each idea.
- Structural checks in code (`scripts/checks/`) and eval suites in `evals/`.
- Repository documents: license, commercial license, contributor agreement, privacy, security, terms, code of conduct, contribution guide, issue and pull request templates, third-party notices, upstream mapping, and the English and Vietnamese READMEs.

### Known gaps

- Eval coverage is partial. The trigger suite passed 7/7. One valid rerun covered six representative cases: two passed, and two scored 0.8 and 0.89. In the 0.8 case, a contradicting answer superseded an earlier decision without asking first. In the 0.89 case, the Spec Kit snapshot was not a byte-for-byte copy. The other suites have not been rerun after the grader fixes. `evals/RESULTS.md` records every run.
- In the headless eval, `package` wrote `data.json`, the links and the snapshot, but not the two HTML views. Without a shell, retyping the 100 KB templates is not feasible; with a shell, as in Cowork's VM, the skill now splices the data with a one-off command. This has not been run in Cowork yet.
- The Cowork smoke test (upload `vibebiz.plugin` in Cowork and run one idea end to end) has not been run for this version.
- The fictional example in `examples/000-giu-chan-khach-cu/` was assembled from an eval fixture and the board deck sample data, with the exports rendered from the templates; it is not the record of a live run.
- The ten documentation diagrams, the help eval suite and the Vietnamese wording pass on the docs other than the quick start are not included yet.
