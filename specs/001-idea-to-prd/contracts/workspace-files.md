# Contract: Workspace Files

The user workspace is a public contract (constitution, Runtime and Distribution Constraints): changing a name, a place or a required field after 1.0 is a MAJOR version change, and before 1.0 a MINOR one; adding an optional part that older versions can ignore is MINOR after 1.0 and PATCH before it (constitution 1.7.0).

```
index.html                       fixed template + JSON block (data-model "Table of contents data")
constitution.md                  frontmatter per data-model "Ground rules" (plus the optional `brand` the constitution skill writes and the optional `companions` record package writes)
specs/NNN-<slug>/
  spec.md                        idea requirement (template in contracts/exports.md "Snapshot")
  coverage.md                    frontmatter per data-model "Idea", plus the optional `kind`, `tech_view` and `deck` of spec 011; body: human table of A–O
  plan.md                        business plan; estimate_status mirrored from coverage
  decisions.md                   append-only D-### entries
  assumptions.md                 append-only A-### entries (only tested and evidence filled in later)
  open-questions.md              Q-### entries
  glossary.md                    term: plain-language meaning
  advice.md                      optional: vibebiz's current view of the owner's decision, with its history; a file of this name without vibebiz's record in `coverage.md` (`advice_file`) stays untouched (specs/014-strategy-consultant/data-model.md)
  checklists/board.md            Definition of Ready for the board view
  checklists/tech.md             Definition of Ready for the tech view
  diagrams/NN-<name>.brief.md    plus rendered .html/.svg
  exports/
    board-deck.html  tech-prd.html  spec.md  data.json  links.md
                                 tech-prd.html only when the user chose the tech document (spec 011)
    deck.src.html                    the design of the board deck (spec 012); a set packaged before it has none
    doc.src.html                     the design of the requirements document, with tech-prd.html (spec 013)
    board-deck.pptx  tech-prd.docx   optional, made by a companion when the user chose them
    board-deck.pdf  tech-prd.pdf     optional, printed from the views by the agent when the user chose PDF
    history/YYYY-MM-DD/          previous export sets
  view/                        optional working page, derived from the files above (specs/008-artifact-first/contracts/working-page.md)
examples/000-<slug>/             same layout as an idea
```

**Rules**

- File and folder names are fixed and English; only `<slug>` varies, derived from the initial idea title without diacritics, lowercase, hyphenated. Keep the original folder number and slug when the title changes (`core/workspace/new-idea-folder.md`).
- `idea` on a partial workspace creates only missing files and reports them; it never overwrites.
- For a local folder with unrelated files, see `core/workspace/unrelated-files.md` for root selection and `core/specify.md` §0 for the save notice.
- Hand edits by the user are authoritative: modules re-read files before writing and append rather than rewrite records.
- Every write ends with a table-of-contents rebuild from frontmatter.
- No file outside the workspace is written, except Google files the user asked `package` to create in their Drive.
- **Drive mode** (0.1.2): without a local folder, the same layout lives in a Google Drive folder the user chooses, with `index.json` in place of `index.html` and no `board-deck.html` or `tech-prd.html` in Drive. The differences and how files are found, checked and replaced are in `specs/002-drive-workspace/contracts/drive-workspace.md`.
