# Number and name an idea folder

**When** a new idea folder is created under `specs/`.

- **Number `NNN`**: scan `specs/` for numbered folders and, in local mode, include every idea number listed in `index.html` even when its folder is missing. Take the highest number and add one, as three digits with leading zeros (`001`, `014`), or use `001` if neither lists a number. Numbers are never reused, so a gap left by a deleted folder stays a gap. `examples/` folders are excluded from numbering; the example is always `000`. If the highest number is 999, stop and tell the user, since the layout allows three digits.
- **Slug** from the idea title:
  1. Strip diacritics: decompose to NFD and drop combining marks; map `đ` to `d` and `Đ` to `D` first, because they do not decompose.
  2. Lowercase.
  3. Replace every run of characters that are not `a-z` or `0-9` with one hyphen.
  4. Trim hyphens at both ends.
  5. If longer than 40 characters, cut at the last hyphen before the limit.
  6. If nothing is left (a title with no Latin letters or digits), use `idea`.

  Example: "Nhắc khách mua lại qua Zalo" becomes `nhac-khach-mua-lai-qua-zalo`, so the first idea's folder inside `specs/` is `001-nhac-khach-mua-lai-qua-zalo/`.
- Two ideas with the same slug stay distinct through the number prefix.
- The folder name never changes after creation, even if the title is later edited; the `title` field in `coverage.md` carries the current title.

Done when the folder has the next free number and a slug built by these rules.
