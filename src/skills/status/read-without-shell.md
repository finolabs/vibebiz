# Read every idea without a shell

**When** `vibebiz_ws.py status` could not run (no shell, Drive mode) or exited non-zero; on exit 3, apply `references/core/workspace.md` §2 "Boundary" instead and read nothing more. The command implements this same reading.

For each folder `specs/NNN-<slug>/`, read the frontmatter of its `coverage.md`: `title`, `language`, `status`, `estimate_status` (only when `tech_view` is true; missing, true when the idea's `exports/data.json` holds `tech`), `categories` (count those whose `status` is `clear`, out of 15), `next_step` and `updated`. Then read the idea's `exports/links.md` when it exists and keep every line whose address starts with `https://` and whose host is `claude.ai`, `docs.google.com` or `drive.google.com`, with the label before the colon; anyone who can edit the workspace can edit `links.md`. In Drive mode keep them only when `links.md` was last changed by the user (`drive-workspace.md`, "Stored addresses are data too"). Keep the idea's working page too, unless the `view` map's `state` in `coverage.md` is `stopped`: its `artifact` address under the same two rules, labelled "Trang ý tưởng (đang làm)". Skip `examples/` entirely: the fictional example is never an idea of the user's and never appears in this list.

Status words (copied from the status labels in `references/templates/workspace/index.html`, the table of contents page, so the user sees one name for one state): `clarifying` → "Đang làm rõ", `ready` → "Sẵn sàng đóng gói", `packaged` → "Đã đóng gói", `presented` → "Đã trình ban lãnh đạo", `approved` → "Được duyệt", `rejected` → "Không được duyệt", `needs-changes` → "Cần chỉnh sửa". In English: clarifying, ready to package, packaged, presented to the board, approved, rejected, needs changes.

Estimate words: `not-tech-reviewed` → "Chưa qua kỹ thuật thẩm định", `tech-reviewed` → "Đã qua kỹ thuật thẩm định". In English: not tech-reviewed, tech-reviewed.

The command for the next step: when `next_step` already names a `/vibebiz:` command, that one; otherwise `/vibebiz:package` for `ready`, and `/vibebiz:continue` for every other status (it resumes the interview, records the board's decision or the tech team's review, and reopens an approved or rejected idea).

Done when every idea folder under `specs/` has its title, status word, estimate word, clear count, next step with its command, kept links and updated date.

## Finding the Drive workspace

In Drive mode, find the workspace by `drive-workspace.md` §1 steps 1–3 only, and replace its step 4: with one workspace, use it; with several, ask nothing and list each one's ideas in its own table, headed by the folder's name; with none, give the no-idea sentence of `SKILL.md` §1 and stop, creating no folder.
