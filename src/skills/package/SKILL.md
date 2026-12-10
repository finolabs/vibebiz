---
name: package
description: "Package a vibebiz idea into a board view and a tech view, as private web pages, PDF, PowerPoint and Word, or the user's own Google Slides and Docs, plus a requirement file the tech team can use with Spec Kit. Package or make slides ('đóng gói ý tưởng', 'làm slide', 'write the PRD'); a labelled draft ('xuất bản nháp'); one named format ('đóng gói thành Google Slides', 'cho tôi bản PDF', 'xuất PowerPoint'). Open this skill before any Google, PowerPoint, Word or PDF skill: its steps call them. Not for a new idea (idea), more questions, feedback on a deck already made or the board's decision (continue), the list of ideas (status) or how to use vibebiz (help)."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/package/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: package an idea

Turn an idea the user has worked through into what the board decides on and what the tech team builds from. The user is a non-technical retail leader: never show them file names, paths, field names, category codes or check codes, never ask them to use a terminal, and speak in the idea's language (Vietnamese by default).

This file writes commands as Cowork and Claude Code show them, `/vibebiz:<name>`; name every command in the form of the app this session runs in (`references/core/writing-rules.md`, "Command names in this host's form").

**Google skills and tools run only from this skill's steps.** Follow this file first.

Only when a step below or a module it loads names it (`references/core/package.md` §9, `references/core/drive-workspace.md`), open a Google Slides, Docs or Drive skill or tool. The board view and the tech view come only from the fixed templates and the Google tools named there: leave a host's own deck or document builder unused, except the PowerPoint or Word companion when `references/core/package.md` §9b calls it.

Load each module from this skill's own folder when its step starts, and follow it exactly:

- `references/core/workspace.md`: working folder check and table of contents.
- `references/core/writing-rules.md`: wording of everything the user reads.
- `references/core/ask-protocol.md`: how every question is asked, recorded and stopped; its §10 alone defines "nobody to answer".
- `references/core/anti-sycophancy.md`: no praise, and a concrete failure reason in every round (§§1, 2, 4, 5).
- `references/core/package.md`: the packaging steps; it loads `references/core/plan.md`, `references/core/checklist.md` and `references/core/analyze.md`.
  When it writes the exports, it loads `references/core/export-guidelines.md`; when findings go back to the interview, `references/core/router.md`.

## 1. Check where the workspace lives

Follow the workspace module's storage check (`references/core/workspace.md` §1) before anything else: a local folder, or Google Drive when the session has none.
In Drive mode, §1a hands every file step to `references/core/drive-workspace.md`. With neither, give §1's stop message for this host word for word, then stop: write nothing, ask nothing, publish nothing.

## 2. Preconditions

- **An idea exists.** If the folder holds no idea folder under `specs/` (the fictional examples in `examples/` never count and are never packaged here), say in one sentence that there is no idea to package yet and that `/vibebiz:idea` starts one, and stop. If the table of contents is missing, restore it by the workspace module's rules before going on.
- **Pick the idea.** If the user named or described one, take the idea whose `title` or `spec.md` `Input` line matches. Otherwise, if exactly one idea's `status` is `ready`, take it; if exactly one idea is open (not `approved` or `rejected`), take it. Otherwise ask one question through the question tool (it does not count toward the question budget): one option per open idea, `ready` ones first, then most recently `updated`, labelled with the title and described by its `next_step`; recommend the first. With more than four, offer the first four; the free-text box takes any other title.
- **Closed ideas.** If the chosen idea is `approved` or `rejected`, say plainly that this version of vibebiz packages only open ideas, and stop. Do not change its status.
- **If** `references/templates/exports/parts/manifest.json` or a shell in `references/templates/exports/shell/` cannot be read, tell the user in plain words that the plugin looks incomplete and ask them to reinstall it; write nothing. Never rebuild a template from memory.

From here on, speak in the idea's `language` from `coverage.md`.

## 3. Package

Run `references/core/package.md` from its first section to its last, in order, as one sequence. Where each part lives:

1. Readiness, the draft path and the floor round: module §2. With nobody to answer, the readiness question and the floor round are recorded as skips with assumptions and packaging goes on as a labelled draft (module §1 rule 3).
2. Plan, readiness checklists and consistency analysis: module §3.
3. The format round: module §4. With nobody to answer, it takes the first options.
4. Diagram briefs: module §5.
5. The data file, the previous version moved to history, both views and the requirement copy: module §§6–7 (Drive mode: §13). With a shell, the pack command maps, assembles, checks and estimates fit; read only its summary. Open the part guide of each block the deck uses, and `references/core/package-branches.md` only for the branch a step names.
6. Private Artifacts, the Google, PDF, PowerPoint or Word files the user chose, and the links file: module §§8–10. Asked only for one more format of a version already packaged: module §4, "One more format".
7. Final checks and close: module §§11–12.

Done when module §3 met its "Done when" in this run and module §12 has closed the run, the idea's page included (one more format with no new version skips module §3 and the page), or the run stopped at one of the points in §4 below.

## 4. When it stops

- **Delivered**: the outputs passed the final checks and the user has the links. Remind them in one sentence that only they can see the links and that they share them with the board or the tech team themselves.
- **Back to the interview**: the user chose to keep answering at the readiness offer, or the analysis found points only the user can settle; the question rounds take over and offer packaging again when the idea is ready.
- **Stopped by the user**: they chose to connect Google first, or skipped every question of the floor round; everything already written stays saved. A skipped readiness offer is not a stop: it takes the labelled draft path (module §2 step 4).
- **Nobody to answer** never pauses packaging: a thin idea, a missing Google tool or a floor round recorded as skips is no reason to stop. The run ends delivered, as a labelled draft with both views and the links file.

## Refusals

Outputs stay private and hold only what the idea's files hold (module §1 rules 1–2); every "not yet clarified" and "not tech-reviewed" label stays until the files settle it. Writes stay inside the workspace, apart from the private pages on the user's own host and the Google files the user chose in their own Drive; earlier versions move to the idea's history (module §7).

When the user asks for something outside these, state the refusal plainly in one or two sentences in their language, then offer what vibebiz can do instead: answer the missing points, or, for sharing, their own share button. Example: "vibebiz không tự chia sẻ tài liệu cho người khác. Anh/chị mở liên kết rồi bấm chia sẻ để gửi cho ban lãnh đạo nhé."
