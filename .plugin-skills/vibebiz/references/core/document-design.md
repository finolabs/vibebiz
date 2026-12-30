# Module: document design

Design the requirements document for this idea, as the art director of a publishing house would set a reference book the client keeps on the desk. `exports/data.json` is the content; this module decides how it looks. The bar: a builder who opens it for the first time finds any requirement in ten seconds, reads a whole section without tiring, and would not guess that another idea's document came from the same hands.

The files: you write `exports/doc.src.html`. The pack command (`references/core/package.md` §7 step 4) turns it into `exports/tech-prd.html`: it fills the figures and the recorded wording, embeds the fonts, marks a draft, and adds the sheet size, margins and page numbers for print.

Read `references/core/deck-design.md` §2 and §3 first when this session has not: the document is the deck's sibling. It takes the deck's colours, fonts, corners, rule for columns of figures and diagram standard as they are, and repeats its motif. A design skill the deck used serves here on the same terms.

## 1. Plan before any markup

Read every section of `tech` in the data and any wish for the looks in `decisions.md`, then write the plan as a comment at the top of `doc.src.html`, the opening first, then one line per section:

`section id | what the builder does with it | its form | loud or quiet`

- **Use.** Understand, build from, check against, look up, or answer. A section to build from is set so that one item can be pointed at; a section to look up is set to be scanned.
- **Form.** The form this content asks for, out of §3 or your own. Two sections share a form only when the builder uses them the same way.
- **Loud or quiet.** A document is read for an hour, so most of it is quiet: type, space and alignment. Three or four places are loud: the opening, the picture that explains why, the measures, and what still blocks the work. Space them so that no three printed sheets in a row are text alone, as far as the data holds something to draw.
- **Case.** The document builds the option the owner decided on. It shows that option's real risks and the options weighed, and says nothing of any other advice.
- **Order.** Keep the data's order unless this idea reads better otherwise; say why in the plan. A question that blocks the work is also named in the opening, with a link to it.

Then read the plan as a critic: cover the titles and ask whether the list of forms could serve any other idea. Change what could. Done when every section of the data has its line and the loud places are named.

## 2. The page

- **Reading column.** Body text 16–17 px, line height 1.55–1.65, 60 to 75 characters a line. Section headings 30–40 px in `"Be Vietnam Pro"` 600, item headings 19–22 px, notes and table headings 13–14 px, nothing smaller. The jump between a section heading and the text is what lets a reader skim.
- **Width with a purpose.** At 1280 px the reading column is joined by what serves it: the contents, the ids, a note, a figure beside its paragraph. Drawings and wide tables take the full width. Choose one grid and hold it.
- **Ids hang.** An id (`FR-001`, `SC-001`, `Q-001`) stands in its own narrow column to the left of its text, in tabular figures, so a run of them scans as a list. The text starts on one edge for the whole section.
- **Contents.** The `<nav>` names every section in the document's own language. It stays in view while reading on a wide screen and stands in the flow on a phone and in print.
- **Opening.** The idea's title at 56–84 px, the result it aims for in one sentence, two to four figures that frame the work, the version and the state of the estimates. The deck's motif is drawn here from real figures, large, and whole inside the page's width. It fits one screen and one printed sheet together with the start of the contents.
- **Grounds.** White or the pale tint for reading. The dark ground and the accent are for the loud places only; the accent keeps the meaning the deck gave it. All text, labels and notes included, keeps the deck's contrast of 4.5:1 against the ground it stands on.
- **Phone, 390 px.** One column, margins 20 px, nothing that scrolls sideways. A row of a wide table becomes a small block with its headings repeated as words; a wide drawing gets a second, upright version for this width, its words never below 13 px. Write these rules under `@media screen and (max-width: …)`: an A4 sheet is narrow too, and without `screen` it prints the phone's layout.
- **Print, A4.** The text width is 178 mm, about 670 px, so write `@media print` rules: one column plus the id column, contents in the flow, nothing sticky, large figures and drawings a step smaller. The opening and a panel keep their ground; a ground behind a whole section, or a panel that holds nearly all of one, turns white, since it would fill the rest of a sheet. Keep a story, a question, a drawing with its title, and a table row whole with `break-inside: avoid`; let long sections flow on. Where the two conflict, the whole block wins: no heading stands alone at the foot of a sheet, no table leaves one row behind, and a sheet two thirds full is fine.

## 3. Forms to start from

| The content | Set it as |
|---|---|
| Why this, why now | the argument in two or three paragraphs beside the one picture that proves it |
| The alternative chosen, and the others | the chosen one at full measure, the others in a quieter row with the reason each lost |
| A story with its scenarios | its title as a sentence, why it matters under it, then each scenario as one line of three parts: given, when, then; the result carries the weight |
| Stories together | ordered by priority, the first set larger than the last |
| Requirements | a run of hanging ids and plain text, grouped only where the data groups them |
| In and out of scope | two fields of unequal size |
| Entities | the things as nodes with the lines between them, when the data names how they relate; otherwise a ruled list, term then meaning |
| Measures of success | one row per measure: what is measured, today, the target, how it will be read; the figures in columns |
| Assumptions and risks | the riskiest first; beside each belief what the data says of it: what happens if it is wrong, what limits the damage. A risk already accepted is no belief and stands apart |
| Where AI decides, where a person does | one path with the person's step drawn differently, when the data names the steps; otherwise the rule in a sentence, with the person's part the loudest |
| Needs in use | one need a line, ruled; the open ones set as open |
| Terms | two columns on a wide page, one in print |
| Open questions | what blocks the start, set apart and loud; then the rest; each with its owner |

A block copied from the board (`mirror_of`) is raw material: keep its figures and facts, and give it the form a reader at a desk needs, which is often the table behind the slide's picture.

Diagrams follow the deck's diagram standard. When the session has diagram-design, hand it the document's colours and fonts with the brief; otherwise draw the one the content needs as inline SVG. Draw a diagram only for a relation the words make the reader work for.

## 4. Write the source

`doc.src.html` holds the plan comment, one `<style>`, then the opening `<header class="doc-head">`, the contents `<nav class="doc-nav">`, and one `<section class="doc-section" id="…">` for each section of the data, with that section's id. Close every element you open. The command writes the page again from plain text, table and SVG elements; a link goes to an id in the page only.

- **Run the command before writing.** Without `doc.src.html` it prints one `item:` line for each token the document must place.
- **Recorded wording is a token**, so it reads exactly as agreed: `{{FR-001}}` prints the requirement's text, `{{US-1.title}}`, `{{US-1.why}}` and `{{US-1.2.given}}` the first story and its second scenario, `{{Q-001}}` and `{{Q-001.owner}}` a question and its owner, `{{E-1.term}}`, `{{T-1.meaning}}` an entity or a term, `{{NF-1}}` a need in use. Write the id itself beside its text: `<b>FR-001</b> {{FR-001}}`.
- **Figures** are tokens as in the deck: `{{N-08}}`, `{{N-08|v}}`, `{{N-08|tr}}`, `{{N-08|tỷ}}`. The opening and each section name theirs in `data-drawn`, also where the only figure stands inside recorded wording; the command prints the list to copy.
- Your own words are headings, the sentences that join the data's facts, and labels. They add no fact, reason or adjective the data does not hold, and keep its "dự kiến", "khoảng", "có thể".
- An id stands only beside the item it names on this page. Anywhere else, and for every source, say it in words, as on the deck: no bare record id, file name or field name.
- An open point or a missing figure is set as open, with its words ("chưa làm rõ"): also a measure with no figure for today, and a figure the data names but does not hold.
- A thin section may take facts and figures from the board's slides in the same data, with their source, when the builder needs them to understand it.
- A section that shows an estimate holds one empty `<span class="estimate"></span>` near the figures; the command writes there that the estimate is not tech-reviewed, until it is.

Run the command and act on its lines: `doc-…` and `stop` are mistakes to clear, and the `note:` lines mean what they mean for the deck.

## 5. Look, then fix

Look at the finished page as images, in the way the deck was looked at: at 1280 px and at 390 px, screen by screen from top to bottom, and then every sheet of the printed PDF (`references/core/package-branches.md` §9a has the way to print). Run `docCheck()` at both widths and clear its lines first. Then ask:

1. Name three requirements at random. Is each found within ten seconds from the top of the page?
2. Does each section show what to do with it before its text is read?
3. Squint at the whole page at once. Are the loud places where the plan put them, and is everything else calm?
4. Do figures that stand under one another end on the same right edge, units under units?
5. Does each line of a diagram start and end at the side of a shape, through the gap left for its label, crossing nothing on the way?
6. Is any paragraph wider than 75 characters, any heading apart from its text, any single word alone on its line?
7. In print: is any row, story or drawing cut by a sheet's edge, any sheet less than half full before the last, any dark ground too heavy to print?
8. Is the palest text easy to read on its own ground, does each shape match its figure when worked out again, and does every source read in plain words?
9. Beside the deck: the same family? Beside any other document: could they be told apart with the words covered?

Rework the weakest section even when nothing is wrong with it. Done when a full pass over fresh images, at both widths and in print, finds nothing to change; expect two or three passes.
