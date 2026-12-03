# Contract: Template parts and page assembly

**Feature**: `008-artifact-first`, increment 1 | **Plan**: [../plan.md](../plan.md) | **Fields**: [../data-model.md](../data-model.md)

Binds `scripts/build_templates.py`, `core/package.md` §7 and the checks.

## Source part

`src/templates/exports/parts/<id>/part.json`:

```json
{"layer": "block", "draws": ["chart/waterfall"], "needs": ["lib-figure", "lib-chart"]}
```

- `part.js` is a piece of the one closure the page runs, as the files are today. It defines functions and, for a block, calls `register("chart/waterfall", function (b, ctx) { … })`. It replaces nothing another part registered; registering a key twice is a build error.
- A name defined in one part and used in another is either in core or declared through `needs`.
- A helper used by every page goes to core, one used by several variants to a `lib-` part, one used by a single part stays there. Copies that are identical today are merged; copies that differ are kept, under their own names.

## Manifest

`templates/exports/parts/manifest.json`, shown with invented values:

```json
{
  "order": ["core", "lib-figure", "lib-chart", "chart-waterfall", "view-board", "view-tech"],
  "core": ["core"],
  "views": {"board-deck": {"part": "view-board", "shell": "shell/board-deck.html"},
            "tech-prd": {"part": "view-tech", "shell": "shell/tech-prd.html"}},
  "blocks": {"chart/waterfall": ["lib-figure", "lib-chart", "chart-waterfall"]},
  "defaults": {"chart": "chart/bar"},
  "parts": {"chart-waterfall": {"js": {"file": "chart-waterfall.js", "bytes": 1, "sha256": "…"},
                                "shared": {"file": "chart-waterfall.shared.css", "bytes": 1, "sha256": "…"}}}
}
```

Each generated file starts with one comment line, `vibebiz part: <id>`, so a page shows what it is made of.

## Assembling one page

Input: the view's name, `data.json`, the manifest.

1. Walk the view's own data (`board.slides` for the deck, `tech.sections` for the document) and collect each object's `type` with its `form` or `kind`. The key is `type/form` when the manifest has it, else `type` when it has that, else, only for a block with no form or kind, the type's default, else none. Keys are compared with the manifest's keys and never become file names.
2. Take core, the union of the lists under `blocks`, and the view's part, in `order`.
3. Read the shell and replace its placeholders once each, in one pass over the shell, so that text inside a part or the data is never taken for a placeholder:

   | Placeholder | Content |
   |---|---|
   | `{{SHARED_CSS}}` | the `shared` styles of the parts |
   | `{{VIEW_CSS}}` | the parts' `board` or `tech` styles |
   | `{{SAMPLE_DATA}}` | `data.json`, whole, every `<` written as `<` |
   | `{{SHARED_JS}}` | the code of all parts except the view's |
   | `{{VIEW_JS}}` | the view part's code |

   The page has the whole `data.json`, as today, even where a view uses part of it.
4. Read back: one data block equal to `data.json` with no `<` in it, no placeholder left, and the part comments exactly those of step 2.

A full page is the same steps with every part.

## Checks (`scripts/checks/test_template_parts.py`)

| Check | Fails when |
|---|---|
| Baseline intact | an unpacked baseline page does not have the recorded SHA-256 |
| Parity | the page from parts, or the full page, renders different markup or inline styles than the baseline, for the sample, both examples, every package fixture the harness can render, both views |
| Closure | a variant alone, with only its listed parts, in the board or the tech view, differs from the baseline, throws or draws nothing |
| Fallback | an unknown type, unknown form, missing form or malformed block renders differently than the baseline |
| Needs | a part uses a name another part defines without declaring it, declares an unused need, or makes a loop |
| Left-out styles | a selector left off a page could match something on it |
| Only what is used | a page holds a part none of its blocks needs |
| Safety | `innerHTML`, `outerHTML`, `eval`, an outside address loaded by the page, or a content policy other than today's |
| Size | an example view is less than 25% smaller than its baseline page with the same data |
| Reference command | the command in `core/package.md` makes a page different from the build's |
| Drift | generated files differ from the source (`build_templates.py --check`), or an unexpected file sits in `templates/exports/parts/` or `shell/` |
