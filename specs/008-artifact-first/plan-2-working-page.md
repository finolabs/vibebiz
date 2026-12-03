# Implementation Plan: increment 2, the working page

**Branch**: `008-artifact-first` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md) (FR-007 to FR-022, FR-037, and FR-033 to FR-036) | **Behaviour**: [contracts/working-page.md](contracts/working-page.md)

Fio asked on 03/12/2026 for the whole backlog in one go, with one test pass at the end. This plan is therefore short and builds on increment 1's parts and manifest.

## Design

1. **A third view.** `working-page` joins `board-deck` and `tech-prd` in the manifest. Its own part, `view-working`, draws the frame; every block in it is drawn by the same block parts as the views, with the `tech` style layer, because the page reads like a document.
2. **Two shells, one source.** `shell/working-page.html` holds everything in one file with today's content policy. `shell/working-page-files.html` holds the same code and styles but loads its data from its own folder; its policy adds `connect-src 'self'` and nothing else. The build makes both from one template, so they differ only there.
3. **Data in small files, joined the same way by both.** The renderer takes one object, `{"page": …, "figures": […], "blocks": {"<id>": …}}`. The one-file page has it in the data block; the several-file page fetches `page.json`, `figures.json` and the block files `page.json` names.
4. **One module owns it.** `core/working-page.md` decides where the page is shown, writes `view/` and the `view` map, and publishes. Every other module only calls it at its own moment: `specify` after intake, the router after a round, `outcomes` after an event, `continue` when it opens, `package` when it takes blocks over.
5. **No script ships.** With a shell, one throwaway reference command joins the parts, as in `core/package.md` §7; a check runs the command from the module and compares it with the build's page.

## Page data

`view/page.json`:

| Field | Content |
|---|---|
| `idea` | `id`, `title`, `language`, `updated`, `estimate_status` from coverage; `sentence`, the idea in one sentence |
| `topics[]` | `{id, heading, state, blocks}` in category order: `heading` in plain words, `state` `settled` or `open`, `blocks` the block ids in order. A topic with no fact on file has no entry here; it is under `open` |
| `open[]` | `{text, owner}`: each "chưa làm rõ" point and who is to supply it, in plain words; `owner` is null when it is the user |
| `next` | `next_step` as written, without a command or a code |
| `theme` | as `data.json` `theme`, only when a brand is on file |
| `build`, `parts` | the manifest's `build` value and the part ids of the page last shown: when either differs, the page itself is sent again and not only its data |

`view/figures.json` is a list in the shape of `numbers[]`, each entry with a `name` in plain words that the page shows in place of the id. `view/blocks/<id>.json` is `{"id", "topic", "block", "from": [{"field", "text"}]}`: `block` in the shape of `exports/data.json`, `from` the fields it came from with a short copy of the text it was written from. Block ids are `<topic>-<n>` in lowercase English.

The manifest gets `build`: the SHA-256 of all shell and part hashes in order.

The page shows, in this order: the label of FR-009 and the title; the idea in one sentence; topics; figures so far; what is "chưa làm rõ"; what comes next. Phone, print and dark mode work as in the tech view. It holds no code, command, file name or framework the user did not answer.

## Where it is shown

The first row of FR-018 that fits. Two details settled here:

- Where the host publishes files by path but refuses a path outside the opened folder, the one-file page is written to `view/index.html` and published whole. The contract's line on `index.html` says so too.
- A host whose in-app browser or panel was not measured (M1, M2) gets the third row: the local file, named once, with "reload to see changes". ChatGPT desktop and Antigravity start there and move up when measured.

## Checks and evals

- `test_template_parts.py` gains: working page from parts in both shells renders the same markup from the same data; the policy of each shell; a gap, an estimate label and a missing figure show as in the views; closure for the working page; the module's reference command equals the build.
- A fixture of a page after intake and after a round, `scripts/checks/fixtures/templates/working-page/`, built from the fictional example.
- Eval cases (written now, run only with Fio's yes): page after intake; update after a round touching only its blocks, with nothing in `exports/` and `status` unchanged; figure corrected everywhere; failed update; stopped page; shared page; no format question before packaging.

## Measured on this Mac, and left open

M4 (several files under their own content policy) and the publishing part of M5 are measured with a private Artifact holding the fictional page. Not measurable here now: M1, M2, M3, and the waiting time inside a real interview (M5), which needs interview runs.

## Constitution check

Principle II changes by C1 and the Runtime section by C3 first part, C4 and C5 (constitution 1.7.0, approved). The others hold: the interview asks nothing new (I), no fact is added and labels stay (IV), no script or address is required (V), cases come with the change (VI), fixtures are fictional (VII), documents change in the same increment (VIII).
