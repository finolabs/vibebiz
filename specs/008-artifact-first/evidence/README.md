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
| every slide, board print | narrower margins on paper, so a slide a little taller than the paper no longer prints an empty sheet after it (T026, 04/12/2026) |
| appendix cards, board print | a card is not split across two sheets (T026, 04/12/2026) |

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

## Same look as a48ee14 (M6) and size, 03–04/12/2026

Pages assembled from parts against the a48ee14 pages with the same data, on the shared Chromium (HeadlessChrome 156): six data sets, two views, five modes (light, dark, print, phone light, phone dark), so 60 comparisons. Results: `m6-result.json`; sizes: `size.json`.

| State | Result |
|---|---|
| end of the split ("Rebuild the example pages from parts") | 60 of 60 with no difference in markup, computed styles, boxes or pixels |
| after the table and print fixes | 59 of 60 with no difference. The example's tech page in print differs in 14 values of one property, `break-inside` on the option cards: the print rule changed on purpose (see above). No pixel differs. None of the six sets holds the corrected slope, scatter and range tables in the tech view; the unit checks cover those |

- The first run reported differences in print mode on both sides at random. The cause was the script: the emulated print mode was sometimes lost when the tab moved to the file. It now waits until the page reports the mode, and the whole set was run again at the end of the split, print alone after the fixes.
- Captures (FR-003): `captures/`, the first data set (sample) in light, dark, print and phone width, reduced to JPEG. Each is the page made from parts; the baseline's picture is the same one, since no pixel differed.
- The script now takes as candidate only pages assembled for each set, as in the recorded runs; before, it fell back to the full page when one was missing.
- Size of the shipped example's pages: board 546 KB to 328 KB (40.0% smaller), tech 483 KB to 292 KB (39.6%). The smallest saving of all measured pages is 39.6%, against the 25% asked.

## Printing by the agent itself (M7, Claude Code on macOS), 04/12/2026

In both valid runs of `package/views-from-parts` the agent found Google Chrome on this Mac and printed the pages with the command of `core/package.md` §9a. So that route works in Claude Code in a terminal on macOS with Chrome installed; other systems, Cowork, Codex and Antigravity stay unmeasured.

The two decks, made from one idea by two runs, printed on 14 and 15 sheets, with empty sheets after slides 8 to 35 px taller than the paper (the first had 15 before the agent shortened two slides). With the corrected print margins, the same two `data.json` files print on 12 sheets each, measured on the shared Chromium: nine slides, an appendix on two sheets, and the sources; every sheet was looked at. The shipped example still prints on 11. A slide more than about 40 px too tall would still spill over; the PDF check of §9a catches that.

This change touches only rules inside `@media print` of the board view, named in `RETIRED_RULES`. The M6 comparison is repeated on the pages of the reviewed head; its result is on the pull request, because a commit holding it would change the head it measured.

## Commit hashes

The work was first published on the branch `008-artifact-first` (finolabs/vibebiz#68) and moved, with the same commits and files, to `008-idea-page`, because one commit message lacked its co-author line. From that commit on ("Add the rules for the idea page") the hashes differ. The one hash cited for a measurement after it, `b31766e` in `evals/RESULTS.md`, is on `008-artifact-first`.
