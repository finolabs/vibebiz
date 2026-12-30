# Contract: design sources and the pack command

## Files in `exports/`

| File | Made by | When |
|---|---|---|
| `data.json` | the agent, filled by the command | always |
| `deck.src.html` | the agent, by `core/deck-design.md` | always |
| `doc.src.html` | the agent, by `core/document-design.md` | `tech` is in the data |
| `board-deck.html` | the command, from `deck.src.html` | the source is there and passes |
| `tech-prd.html` | the command, from `doc.src.html` | `tech` is in the data, and the source is there and passes |

`doc.src.html` is optional for older workspaces. It moves to `history/` with its set, and the next version starts from the newest one. In Drive mode it follows every rule of `deck.src.html`.

## `doc.src.html`

A plan comment, one `<style>`, then:

```html
<header class="doc-head">…</header>
<nav class="doc-nav">…</nav>
<section class="doc-section" id="requirements" data-drawn="N-24=30 ngày">…</section>
```

- Every id in `tech.sections[]` is the `id` of exactly one `<section>`, and the `<nav>` links to it. Their order is the designer's.
- Allowed elements: those of a slide, plus `header`, `nav`, `main`, `aside`, `h5`, `h6`, `caption`, `colgroup`, `col`, and `a` with an address inside the page only.
- Figures follow the deck's rules: `{{N-08}}`, `{{N-08|v}}`, `{{N-08|tr}}`, `{{N-08|tỷ}}`, and `data-drawn` on the header and on each section that shows one.
- `<span class="estimate"></span>` works as in the deck, once for each section that shows an estimate.

### Text tokens

| Token | Prints | Required |
|---|---|---|
| `{{FR-001}}`, `{{SC-001}}`, `{{A-001}}` | the item's recorded text | yes, for each item with an id in the document's sections |
| `{{Q-001}}`, `{{Q-001.owner}}` | the question and its owner | yes |
| `{{US-1.title}}`, `{{US-1.why}}` | the first story's title and reason | yes, when recorded |
| `{{US-1.2.given}}`, `.when`, `.then` | its second scenario | yes |
| `{{E-1.term}}`, `{{E-1.meaning}}` | a key entity | yes |
| `{{T-1.term}}`, `{{T-1.meaning}}` | a glossary term | yes |
| `{{NF-1}}` | a line of the non-functional list | yes |

An item with an id also needs that id as visible text. Figures inside a filled text count as printed, so they belong in `data-drawn` too.

## Lines the command prints

Existing lines stay. New or changed:

| Line | Meaning | Page written |
|---|---|---|
| `design: exports/<source> is not written yet` | the data passes; design this page | not this one |
| `item: <token>` | after a `design:` line for the document: a text token it must place | – |
| `doc-missing: <token>` | a required item, or its id, is not in the source | no |
| `doc-section: <id>` | a section is missing, doubled or not linked from the contents | no |
| `doc-…` | the document's form of each `deck-…` stop | no |
| `fit:`, and `map:` about layouts | removed | – |

Exit codes stay: 0 without findings, 1 with findings, 2 when the input cannot be used. With `--verify`, a missing source is a finding and stops publishing.

## The finished pages

- Both keep the `vibebiz-data` block, the content policy with one hashed script, the embedded fonts and no outside address.
- **Deck**: free scrolling; the line with the "Trình chiếu" button above the first slide, hidden in print; `P` and `Esc`; one slide per printed page.
- **Document**: A4, 16 mm margins, page number and running draft mark on every sheet; repeated table headings; a heading never last on a sheet.

## `deckCheck()` and `docCheck()`

Both return `ok`, or one finding per line: `small`, `contrast`, `overlap`, `outside`, `hidden label` and `crossing: <text or id of the connector> / <what it crosses>`.

`docCheck()` adds two, and is run at 1280 px and 390 px:

- `figures: <table and column>`: the column holds mostly figures, and they do not end on the same right edge as each other and their heading.
- `wide: <element>`: content runs past the page's width.
