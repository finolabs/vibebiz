# Evidence

Measured on the owner's Mac with the fictional example `examples/000-giu-chan-khach-cu/`. Nothing here holds real business data.

## Printing the views (M7, in part), 03/12/2026

Both example views printed from their HTML by a Chromium browser session (HeadlessChrome 156, `Page.printToPDF` with the page's own paper size, backgrounds on, no browser header or footer), then every page looked at.

| View | Pages | Paper | Result |
|---|---|---|---|
| board deck | 11 | 338.67 × 190.5 mm | right: nine slides and an appendix of two pages. The deck numbers its frames "1/11" to "11/11", so eleven pages are what the page itself shows. Nothing cut off, overlapping or blank |
| tech document | 10 | A4 | one defect: in "Bối cảnh kinh doanh" the option card that crosses from page 1 to page 2 is split, and an estimate label lies over the next line. Corrected with the two table defects (T017, T018) and printed again |

Not measured: a separate browser started from a command, which is what most sessions would do (agents may not start one on this Mac), and Cowork, Codex and Antigravity themselves.

## Blocks that no longer match a48ee14, 03/12/2026

These looks were changed on purpose after parity was proved, so the a48ee14 comparison (`scripts/checks/test_template_parts.py`, `RETIRED_RULES`) leaves out only what changed. Everything else is still compared, these blocks in the board view included.

| Block, view | Why |
|---|---|
| slope table, tech | when only some rows have their own source, the rows that leave it to the note now keep a blank cell under the source heading on a wide page, so the row background has no gap (T017) |
| scatter and range tables, tech | an estimate label now sits on its own line under its value, as in the cost bridge table, so the numbers no longer break over several lines; the tech range table gains the class `vb-range-doc` for that rule (T018) |
| option cards, tech print | a card is no longer split across pages, and a line keeps its estimate label with its text (T026). Printed again on 03/12/2026: 10 pages, the four cards stay whole on page 2 and no label overlaps |

## PowerPoint and Word (M8, in part), 03/12/2026

One real file of each, made in the Claude desktop app (Code tab, macOS) with the skills `anthropic-skills:pptx` and `anthropic-skills:docx`, from the example's `data.json` and the rules of `contracts/office-companions.md` §3.

| File | Size | Check of §4 |
|---|---|---|
| `board-deck.pptx` | 65 KB | ten slides in order; every figure of each slide on that slide with value, unit, source, period and label; estimate labels and the gaps of slide 9 present; no number outside the brief; no external address; two native charts; the skill's own validator passes |
| `tech-prd.docx` | 14 KB | ten sections in order; all 25 figures with source, period and label; every gap present; no number outside the brief; no external address; the skill's own validator passes |

- Both opened in LibreOffice, every page was looked at. They were not opened in Microsoft PowerPoint or Word, which this Mac does not have.
- The skills expect the libraries `pptxgenjs` and `docx` to be there already, as they are in Cowork by the skills' own text. Here both had to be fetched from npm into a temporary folder first. Another user's app may ask before that, or refuse.
- Looks are plain: tables and charts, no icons. They are the companion's work and not part of the check.
- Not measured: Cowork itself, which plans and organizations have the skills, Claude Code in a terminal, Codex and Antigravity.

## The idea page online (M4, and publishing time of M5), 03/12/2026

The fictional idea page of the fixtures (`scripts/checks/fixtures/templates/working-page/`) was published as a private Artifact from files on disk in the Claude desktop app (Code tab, macOS), with the page open in Chrome the whole time. Each time is from just before the call to the publish time the host reports, in whole seconds, so it includes the agent's own delay in starting the call.

| What was sent | Time | What the open tab showed |
|---|---|---|
| the page after intake: the page (113 KB) and four data files | about 4 s | every section, with its figures from the data files |
| one corrected figure: `figures.json` alone | about 1 s | the new value in the sentence and in the table within 10 s, with no reload |
| one round: the page (141 KB, new parts needed) and five data files | about 5 s | the new sections and figures within 10 s, with no reload |

- The page reads its data files by relative address under its own content policy (`connect-src 'self'`) on the host's address, so M4 holds there.
- The address stayed the same through the three versions, and the host reported it as visible to its owner only.
- Not measured: M5 as planned, which asks for at least five updates and the wait before the next question in a real interview (this is two updates only); also other hosts' publishing tools, and Cowork.
