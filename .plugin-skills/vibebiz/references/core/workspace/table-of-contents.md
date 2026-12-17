# Rebuild the table of contents

**When** a write changed the workspace and `vibebiz_ws.py toc` could not run (no shell) or exited non-zero other than 3 (exit 3: `references/core/workspace.md` §2 "Boundary"). The command implements this same rule.

Only the JSON block inside `index.html` changes; the layout, styles and renderer in the file stay exactly as they are.

**Build the data from frontmatter** (the frontmatter is the source of truth; never from memory of earlier rounds). Key order as below, two-space indent:

- `workspace`: `updated` is today's date; `ground_rules_status` is `status` from `constitution.md` frontmatter (`set` or `deferred`; `deferred` when the file or the field is missing).
- `ideas[]`: include every folder in `specs/` named `NNN-<slug>` and keep existing entries whose number has no folder, in number order. For a missing folder, preserve the old entry and set `missing_folder: true`; give any notice still due by `references/core/workspace/missing-idea.md`. A restored folder supplies a fresh entry. For each existing folder:
  - `id`, `title`, `status`, `estimate_status`: from `coverage.md` frontmatter (`id` as three-digit text); `estimate_status` is `null` unless the idea's `tech_view` is true (missing: true only when `exports/data.json` holds `tech`).
  - `coverage`: `{ "clear": <count of categories A–O whose status is clear>, "total": 15 }`. Deferred, partial and missing do not count as clear.
  - `next_step`: the `next_step` value from that idea's `coverage.md`, copied as written (the router writes it after every round). If it is empty or absent, use `/vibebiz:continue`.
  - `outputs`: a list of `{ "label", "href" }` for what exists now, in this order, never for anything absent:
    1. `exports/board-deck.html`: label "Bản trình bày cho ban lãnh đạo", href `specs/NNN-<slug>/exports/board-deck.html`.
    2. `exports/tech-prd.html`, only when `tech_view` is true: label "Tài liệu cho đội kỹ thuật", href likewise.
    3. every `https://` link recorded in `exports/links.md` (Artifact, Slides, Docs) whose host is `claude.ai`, `docs.google.com` or `drive.google.com`, label taken from the name written beside it. With `tech_view: false`, leave out the addresses `exports/data.json` holds in `links.tech_artifact` and `links.docs`. Leave out any other link: `links.md` can be edited by anyone who can edit the workspace.

    4. the working page, unless the `view` map's `state` in `coverage.md` is `stopped`: label "Trang ý tưởng (đang làm)", href its `artifact` address when the host is `claude.ai`, otherwise `specs/NNN-<slug>/view/index.html` when that file exists.

    Hrefs are relative to the workspace root, or `https://` only. No other scheme, no absolute paths. Use English labels instead when the idea's `language` is `en`: "Board deck", "Tech document", "Idea page (in progress)". An idea with no exports and no working page has `"outputs": []`.
  - `updated`: `updated` from `coverage.md`.
- `examples[]`: the same entry shape for each folder under `examples/` (`000-<slug>`, numbered `000`), ascending by folder name; `[]` when there is none. Examples appear here and nowhere in `ideas[]`, `status` counts or numbering.

If an idea's `coverage.md` exists but its frontmatter cannot be read, still list the folder: `title` from the folder name, `status` `clarifying`, `estimate_status` `null`, `coverage` `{ "clear": 0, "total": 15 }`, `next_step` saying the coverage record needs repair ("Bản ghi tiến độ của ý tưởng cần sửa lại"), `outputs` `[]`, `updated` today, and tell the user. Do not edit that file here.

**Write the block safely.**

1. Compose the JSON as valid JSON: double quotes, escaped inner quotes and backslashes, no trailing commas, line breaks inside strings written as `\n`.
2. Escape every `<` inside the JSON text as `\u003c` (backslash, `u`, `0`, `0`, `3`, `c`). After that, the block must contain no `<` character at all. This is what stops a title or next step such as `</script>` from closing the block early and breaking the page or injecting markup. Keep other characters as they are, including Vietnamese letters.
3. Replace only the text between `<script type="application/json" id="vibebiz-data">` and the first `</script>` after it. Leave everything else in the file untouched.
4. If `index.html` is missing, restore it from the template first and then replace the block. If it exists but the block is missing or its JSON or existing ideas list cannot be read, leave it untouched and tell the user why.

**Check after writing.** Read the file back and confirm: exactly one `vibebiz-data` block; the JSON parses; `ideas` lists the `specs/` folders and retained missing-folder entries, and `examples` lists exactly the folders under `examples/`; no `<` inside the block. Fix and rewrite the block if any check fails. Never claim the table of contents is up to date without this read-back.

Done when the read-back above passed and the user was told about any idea listed with a coverage record that needs repair.
