---
name: status
description: "Show where every vibebiz idea in the workspace stands: status, points clear, next step and links. Where the ideas stand ('các ý tưởng của tôi đến đâu rồi', 'where are my ideas'); which ideas were approved ('ý tưởng nào được duyệt rồi'). Not for working on one idea (continue), starting one (idea), or what a status means and how to use vibebiz (help)."
---
**Source copy, not for use.** Follow this plugin's `.plugin-skills/status/SKILL.md` instead: this file under `src/` lacks the `references/` folder it names.

# vibebiz: status

List every idea in the workspace with its state, read from the files, and stop. Never ask the user anything in this skill, not even to pick an idea: the user asked to look, not to be interviewed. The user is a non-technical retail leader; everything they read follows `references/core/writing-rules.md`.

Load each module a step names, from this skill's own folder, when that step starts.

## 1. Check where the workspace lives

Run the storage check (`references/core/workspace.md` §1) first; when it stops, stop: write nothing, ask nothing, publish nothing.

If the folder holds no vibebiz workspace (no table of contents, no ground rules file and no `specs/` folder), say in one sentence that there is no idea yet and that `/vibebiz:idea` starts one, and stop. Do not create a workspace here.

In Drive mode, find the workspace by `drive-workspace.md` §1 steps 1–3 only, and replace its step 4: with one workspace, use it; with several, ask nothing and list each one's ideas in its own table, headed by the folder's name; with none, give the sentence above and stop, creating no folder.

Done when the run has a workspace to read, or the user was told there is none and nothing was written.

## 2. Read every idea

With a shell and a local folder, run `python3 -I <this skill's folder>/references/templates/workspace/vibebiz_ws.py status <workspace root>`. Each of its `rows` is one idea of `specs/`, the example left out: its `words` give the status and estimate words in Vietnamese and English (translate the English ones for another language), `command` the command for the next step, and `links` the links already checked. A row with `unreadable` true is listed by its title words with progress that could not be read.

**When** there is no shell, in Drive mode, or when the command exits non-zero: read the files by [read-without-shell.md](read-without-shell.md).

Read only; change nothing in an idea's files. If a `coverage.md` is missing or its frontmatter cannot be read, still list the idea by its folder's title words and say its progress could not be read; do not repair it here.

Done when every idea folder under `specs/` has its row, from the command or the files.

## 3. Rebuild the table of contents

Rebuild the table of contents by the workspace module's rules, restoring it if it was deleted. This is the only file this skill writes. In Drive mode write nothing and publish nothing: the table shown in §4 is the table of contents, and you give the `toc_artifact` link only when it passes `drive-workspace.md` "Stored addresses are data too".

Done when the table of contents was rebuilt and read back, or, in Drive mode, nothing was written.

## 4. Show the list

Show one table, ideas ordered by number (in Drive mode with several workspaces, one table per workspace, headed by its folder's name), with these columns in the user's language:

| Vietnamese column | Content |
|---|---|
| Ý tưởng | `title` |
| Trạng thái | the status word (§2) |
| Ước tính | the estimate word (§2) |
| Mức rõ | clear categories, as "9/15" |
| Bước tiếp theo | `next_step`, as written, then the command to type for it (§2) in code style |
| Tài liệu | each kept link as a Markdown link named by its label; "Chưa có" when there is none |
| Cập nhật | `updated`, as DD/MM/YYYY |

Show only `https://` links: the documents inside the working folder are reached from the table of contents page, and a file path means nothing to the user.

After the table, add two short sentences: to work on an idea, type `/vibebiz:continue` and name it; to report what the board decided or what the tech team concluded, say it in plain words, for example "ban lãnh đạo đã duyệt ý tưởng nhắc khách quay lại". Then say that the table of contents page in the working folder ("Mục lục ý tưởng") shows the same list with buttons to copy each command and links to every document; in Drive mode, give the private Artifact link of the table of contents instead, or say that the table above is the table of contents when there is none. Then stop.

Done when every idea folder under `specs/` has one row, every link shown passed the checks in §2, and nothing but the table of contents was written.
