# Quickstart: checking spec 013

Run tests through the heavy-job lock, at most two modules at a time.

| # | Do | Expect |
|---|---|---|
| 1 | `test_doc`, `test_deck`, `test_pack` | all pass; `test_doc` covers each stop in [contracts/design-sources.md](contracts/design-sources.md) |
| 2 | Run `pack.py --idea` on a copy of `examples/000-giu-chan-khach-cu` without its two sources | two `design:` lines, the `item:` list, no page |
| 3 | Put the sources back and run again | `ok board-deck`, `ok tech-prd`; `--verify` passes |
| 4 | Delete `{{FR-002}}` from the document source | `doc-missing: FR-002`, no page |
| 5 | Open the document at 1280 px and 390 px and run `docCheck()` | `ok` at both widths |
| 6 | Print it and look at every sheet | A4; nothing cut, headings repeated, figure columns aligned right |
| 7 | Open a sample deck; stop between two slides; use the keys; press `P`, the arrows, `Esc` | free scrolling; one slide at a time while presenting; back at the same slide |
| 8 | Run `deckCheck()` on the test page with an arrow through a diamond, then on the ten sample decks | one `crossing:` line; `ok` ten times |
| 9 | Compare the working page with all its blocks before and after the removal | the same images |
| 10 | Search `core/`, `src/`, `docs/`, the README pair and `CLAUDE.md` for "simple design", "fixed layout" and "bố cục cố định" | nothing that describes the product |
