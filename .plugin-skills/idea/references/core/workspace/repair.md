# Repair a partial workspace

**When** section 3 of `references/core/workspace.md` finds a partial workspace.

1. List what is missing: workspace pieces, and for every folder in `specs/`, any missing file or folder from the idea layout in `references/core/workspace/scaffold.md`. A deleted `index.html` counts as missing and is restored from the template, then rebuilt (section 7).
2. Create only the missing items from the templates. Existing files are never touched, even when they differ from the template.
3. A restored `coverage.md` starts with every category `missing`: take the id and slug from the folder name and the title from the first heading of `spec.md` (the folder name if there is none). Tell the user the coverage record was rebuilt, and judge the statuses from the spec by `references/core/self-check.md` §2 when work on that idea goes on, never by guessing here.
4. Report every restored item to the user in plain words ("Em đã tạo lại: mục lục, nguyên tắc chung"), without file paths where a plain name will do. Say nothing when nothing was missing.

Done when every missing piece was restored, nothing present was overwritten, and the user was told what was restored.
