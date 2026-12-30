# Contract: Template parts and page assembly

**Feature**: `008-artifact-first`, increment 1 | **Plan**: [../plan.md](../plan.md) | **Fields**: [../data-model.md](../data-model.md)

Binds `scripts/build_templates.py`, `core/package.md` §7 and the checks.

> **Since spec 013 (16/12/2026)**: only the working page is assembled from parts. The views `board-deck` and `tech-prd`, their shells, the parts only they used and every `board.css` are removed; the manifest holds the working page's view and blocks. What this contract says about those two views is kept as history, and the part, manifest and assembly rules bind the working page. The designed deck and document are in `specs/013-designed-documents/contracts/design-sources.md`.

## Source part

`src/templates/exports/parts/<id>/part.json`:

```json
{"layer": "block", "draws": ["chart/waterfall"], "needs": ["lib-figure", "lib-chart"]}
```

- `part.js` is a piece of the one closure the page runs, as the files are today. It defines functions and, for a block, calls `register("chart/waterfall", function (b, ctx) { … })`. It replaces nothing another part registered; registering a key twice is a build error.
- A name defined in one part and used in another is either in core or declared through `needs`. One name goes the other way: each view defines `PLAIN_GAPS`, which core reads. No other part or core uses a view's names.
- Needs cover styles too: a part needs another when its markup uses a class whose rules live there.
- The core part's shared styles, with the palette tokens and their source line, keep their present address, `src/templates/exports/shared.css`: `CLAUDE.md` and spec 007 name it.
- A helper used by every page goes to core, one used by several variants to a `lib-` part, one used by a single part stays there. Copies that are identical today are merged; copies that differ are kept, under their own names.

## Manifest

`templates/exports/parts/manifest.json`, shown with invented values:

```json
{
  "order": ["core", "lib-figure", "lib-chart", "chart-waterfall", "view-board", "view-tech"],
  "core": ["core"],
  "views": {"board-deck": {"parts": ["lib-figure", "view-board"], "shell": "shell/board-deck.html"},
            "tech-prd": {"parts": ["lib-figure", "view-tech"], "shell": "shell/tech-prd.html"}},
  "variants": {"chart": "kind", "matrix": "form", "flow": "form", "cause": "form", "canvas": "form"},
  "blocks": {"chart/waterfall": ["lib-figure", "lib-chart", "chart-waterfall"]},
  "defaults": {"chart": "chart/bar"},
  "parts": {"chart-waterfall": {"js": {"file": "chart-waterfall.js", "bytes": 1, "sha256": "…"},
                                "shared": {"file": "chart-waterfall.shared.css", "bytes": 1, "sha256": "…"}}}
}
```

Each generated file starts with one comment line, `vibebiz part: <id>`, so a page shows what it is made of. A part with no file for a view leaves no comment on that view's page.

## Assembling one page

Input: the view's name, `data.json`, the manifest.

1. Walk the view's own data (`board.slides` for the deck, `tech.sections` for the document) and find the key of each object whose `type` is text:
   - A type holding `/` has no key.
   - A type listed under `variants` is told apart by that one field only (`kind` for a chart, `form` for the others); the other field is ignored. When the field is missing, null, empty, zero or false, the key is the type's entry under `defaults`, or none. Otherwise it is `type/value` when the value is text and the manifest has that key, else none.
   - Any other type is its own key when the manifest has it, else none; its form changes nothing.

   This is what the renderer does today: only a chart has a default, and a block without a key is drawn by the fallback in core. The renderer's registry looks blocks up by the same rule. Keys are only compared with the manifest's keys and never become file names.
2. Take core, the union of the lists under `blocks`, and the view's list under `views`, in `order`.
3. Read the shell and replace its placeholders once each, in one pass over the shell, so that text inside a part or the data is never taken for a placeholder:

   | Placeholder | Content |
   |---|---|
   | `{{SHARED_CSS}}` | the `shared` styles of the parts |
   | `{{VIEW_CSS}}` | the parts' `board` or `tech` styles |
   | `{{SAMPLE_DATA}}` | `data.json`, whole, every `<` written as the six characters backslash, `u`, `0`, `0`, `3`, `c` |
   | `{{SHARED_JS}}` | the code of all parts except the view part |
   | `{{VIEW_JS}}` | the view part's code |

   The page has the whole `data.json`, as today, even where a view uses part of it.
4. Read back: one data block equal to `data.json` with no `<` in it, none of the five placeholders left in the shell's own text, and the part comments exactly those of the files placed in step 3. Text such as `{{N-01}}` is normal in the shell's comment and in the data, and an idea's title may even hold a placeholder's name; neither is a fault.

A full page is the same steps with every part.

## Checks (`scripts/checks/test_template_parts.py`)

| Check | Fails when |
|---|---|
| Baseline intact | an unpacked baseline page does not have the recorded SHA-256 |
| Parity | the page from parts, or the full page, renders different markup or inline styles than the baseline (every way the renderer sets a style counts), for the sample, both examples, every package fixture the harness can render, both views |
| Closure | a variant alone, with only its listed parts, differs from the baseline, throws or draws nothing, in any of four places: main visual of a slide, supporting block beside a text block, appendix, tech section; or a view with no blocks at all does |
| Fallback | an unknown type or form, a missing, null, zero or empty form or kind, a chart with only a `form`, a type named like a key (`chart/waterfall`) or a malformed block renders differently than the baseline |
| Needs | a part uses a top-level name or a class another part defines without declaring it, declares an unused need, or makes a loop. Names declared inside the using function, as a variable or a parameter, do not count, and neither do a view's own names |
| Same rules | the full page's styles are not the baseline's, compared as a set of (at-rule, one selector, declarations): a comma list, and an `:is()` list whose entries weigh the same, count as separate selectors, so a shared rule may be divided among the parts it serves |
| Left-out styles | a selector left off a page could match something on it. Each branch of a comma list is judged alone. An `:is()` or `:where()` is unmet only when every entry is unmet; conditions in `:not()` never count. A rule with no class, id or attribute, `:root`, `@page` and other at-rules without selectors are never left out |
| Only what is used | a page holds a part none of its blocks needs |
| Safety | `innerHTML`, `outerHTML`, `eval`, an outside address loaded by the page, or a content policy other than today's |
| Size | an example view is less than 25% smaller than its baseline page with the same data |
| Reference command | the command in `core/package.md` makes a page different from the build's |
| Drift | generated files differ from the source (`build_templates.py --check`), or an unexpected file sits in `templates/exports/parts/` or `shell/` |
