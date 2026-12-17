---
name: package
description: "Package a ready idea or review into a private board deck and Spec Kit requirement file, with a tech view when chosen. Package or make slides ('đóng gói ý tưởng', 'làm slide', 'write the PRD'); a labelled draft ('xuất bản nháp'); one named format: web page, PDF, PowerPoint, Word, Google Slides or Docs ('cho tôi bản PDF'). Open this skill before any Google, PowerPoint, Word or PDF skill writes a file: its steps call them. Not for: idea; continue (more questions, feedback on a deck, the board's decision); status; help."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/package/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: package an idea

Turn an idea the user has worked through into what the board decides on. The user is a non-technical retail leader; everything they read follows `references/core/writing-rules.md`.

**For making or changing an output, follow this skill first.** Use output tools or skills when a step calls them. Intake may use the host's read tools or skills for supplied files, including Google Slides and Docs. The board view and the tech view come only from the fixed templates and the Google tools named there: leave a host's own deck or document builder unused, except the PowerPoint or Word companion when `references/core/package.md` §9b calls it.

Load each module a step names, from this skill's own folder, when that step starts, and follow it exactly.

## 1. Check where the workspace lives

Run the storage check (`references/core/workspace.md` §1) first; when it stops, stop.

## 2. Preconditions

When local, resolve the root (workspace §2) and apply `references/core/workspace/missing-idea.md` before the checks below. If the named idea is missing, name it and stop before picker defaults.

1. **An idea exists.** If the folder holds no idea folder under `specs/` (the fictional examples in `examples/` never count and are never packaged here), say in one sentence that there is no idea to package yet and that `/vibebiz:idea` starts one, and stop. If the table of contents is missing, restore it by the workspace module's rules before going on.
2. **Pick the idea** by `references/core/workspace/pick-an-idea.md`, with these filters: the one idea whose `status` is `ready`, then the one open idea; the options are the open ideas, `ready` ones first.
3. **Closed ideas.** If the chosen idea is `approved` or `rejected`, say plainly that this version of vibebiz packages only open ideas, and stop; its status stays as it is.
4. **If** `references/templates/exports/parts/manifest.json` or a shell in `references/templates/exports/shell/` cannot be read, tell the user in plain words that the plugin looks incomplete and ask them to reinstall it; write nothing, and leave every template as the plugin shipped it.

Done when one open idea is picked and the plugin's templates read, or the user was told in one sentence why packaging stops.

## 3. Package

Run `references/core/package.md` from its first section to its last, in order, as one sequence, opening only the part guides of the blocks the deck uses.
**Only** for the branch a step names, open `references/core/package-branches.md`.
With nobody to answer, the readiness question and the floor round are recorded as skips and packaging goes on as a labelled draft (module §1 rule 3).

Done when module §3 met its "Done when" in this run and module §12 has closed the run, the idea's page included (one more format with no new version skips module §3 and the page), or the run stopped at one of the points in §4 below.

## 4. When it stops

- **Delivered**: the outputs passed the final checks and the user has the links. Remind them in one sentence that only they can see the links and that they share them themselves.
- **Every other stop** is the module's: back to the interview (module §2 step 4, §3), or stopped by the user (module §2 step 7, §4). **Nobody to answer** never pauses packaging: the run ends delivered, as a labelled draft with both views and the links file.

## Refusals

When the user asks for more than module §1 rules 1 and 2 allow, such as sharing an output or adding a figure the files do not hold, state the refusal plainly in one or two sentences in their language, then offer what vibebiz can do instead: answer the missing points, or, for sharing, their own share button. Example: "vibebiz không tự chia sẻ tài liệu cho người khác. Anh/chị mở liên kết rồi bấm chia sẻ để gửi cho ban lãnh đạo nhé."
