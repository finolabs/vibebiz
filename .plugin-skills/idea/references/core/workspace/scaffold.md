# Scaffold a workspace

**When** section 3 of `references/core/workspace.md` finds the folder empty and the action creates the workspace, or an idea folder is created from `templates/idea/`.

Make the scaffold's writes one call after another, never several in parallel, so that a declined write stops the rest (top of this module). Create, from the templates, only what the state calls for:

1. `index.html` from `templates/workspace/index.html`.
2. `constitution.md` from `templates/workspace/constitution.md` (status stays `deferred`; the `constitution` skill sets ground rules).
3. `specs/` (empty folder).

`examples/` is never created here; the example returns only when the user asks for it (`help`).

An idea folder (`specs/NNN-<slug>/`, `references/core/workspace/new-idea-folder.md`) is created from `templates/idea/`: `spec.md`, `coverage.md`, `plan.md`, `decisions.md`, `assumptions.md`, `open-questions.md`, `glossary.md`, `checklists/board.md`, `checklists/tech.md`, plus the empty folders `diagrams/` and `exports/`. The files `board-deck.html`, `tech-prd.html`, `spec.md`, `data.json` and `links.md` inside `exports/` are made by `package`, not here. The optional `view/` folder is made by `references/core/working-page.md`; an idea without it is complete, and section 5 never restores it. So is the optional `advice.md`, which intake (`references/core/specify.md` §6) or `continue` writes from its template.

**Placeholders.** A template marks values to fill as `{{...}}` on its live lines (lines inside comments are guidance and stay as they are). Replace every one on a live line:

- Structural values you know: `{{NNN}}`, `{{slug}}`, `{{YYYY-MM-DD}}` (today's date from the session), the idea title, the language and vertical the caller (the specify module) passes in.
- When the braces hold an example default (`{{vi}}`, `{{fashion}}`, `{{VND}}`, `{{complicated}}`) and no value is known, keep that default as the value. The router updates `cynefin` after each round.
- When the braces hold a description (`{{next step}}`, `{{Idea title}}`) and nothing is known, write "not yet clarified" in the user's language.

Leave no `{{` on a live line of a file you wrote. Never mark a category `clear` while scaffolding; every category starts `missing` as the template says.

**Write rules.** Never overwrite: before creating any file, check it does not exist; if it does, leave it untouched. Re-read a file just before changing it, because the user may have edited it by hand, and hand edits win. If a write fails, report the file name and what is left undone; do not retry by overwriting.

Done when every piece of the layout above exists in the folder and nothing outside it was written.
