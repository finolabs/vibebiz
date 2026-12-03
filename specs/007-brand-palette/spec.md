# Feature Specification: Finolabs default palette and a small in-app brand

**Feature Branch**: `007-brand-palette`

**Created**: 2026-12-02

**Status**: Draft

**Input**: Brief from the coordinating session, relaying Fio's decisions of 02/12/2026:
- "Màu Finolabs là bản sắc mặc định của vibebiz."
- "Board deck và tech PRD mỗi view một màu chủ đạo: board dùng violet, tech dùng mint."
- "Các tone class gom về các sắc độ của màu chủ đạo. Các màu trạng thái vẫn giữ nghĩa và vẫn phân biệt được, nhưng hài hoà lại. Đạt WCAG AA ở chế độ sáng, tối và in."
- "`constitution` có thêm một câu tùy chọn: màu chủ đạo của công ty … profile diagram-design trước, rồi brand trong constitution, cuối cùng là mặc định Finolabs. Không làm logo."

## Background

The export templates (`src/templates/exports/`) shipped with one teal accent (#0b6e66), fixed status colours and about twelve tone classes, several of which borrowed status hues (amber for "could", orange-red for "won't", amber and red series in stacked charts). Fio found the result too colourful and disjointed (02/12/2026).

The renderer already reads `exports/data.json` `theme` (`#hex` colours and plain font names, light and dark) and sets `--brand-*` properties that the defaults read first. Only a diagram-design brand profile was meant to fill it, and `core/package.md` never told the agent how. A founder without diagram-design had no way to put their company colour on the outputs.

Three rules forbid the change as written: `CLAUDE.md` ("Its brand profile is the single brand source"; "no organization's constitution or brand"), `core/export-guidelines.md` §4 ("One brand source") and constitution Principle VII ("no organization's constitution or brand"). They are amended in this feature before any code changes (Settled Decisions, last item).

## Settled Decisions

- **Finolabs is the default identity** (Fio, 02/12/2026). With no brand on file, both views use the Finolabs palette. The values come from the Finolabs design-system token package: `packages/tokens/theme.css` holds the colour ramps; `fino-brand.css` in the same package holds only gradients, wordmark and mascot tokens, so no colour is taken from it. The values are written into `src/templates/exports/shared.css` with a one-line source note; no design-system file is copied into vibebiz.
- **One dominant colour per view** (Fio, 02/12/2026): the board deck is violet, the tech document is mint, as proposed. Reason kept from the design system: its product register makes mint the primary (`--color-primary: fn-mint`), which fits the tech document the team works from; violet is the brand's narrative colour (its gradients and marketing field end in violet), which fits the deck shown to the board. The two field colours (#3A1758, #1A0A2E) belong to the marketing register's social-preview art, so the views do not use them; dark mode uses the product register's dark surfaces.
- **Tones are shades of the dominant colour** (Fio, 02/12/2026). Positive, accent, strong and must use the accent; should and medium a second accent shade or a lighter tint; could, low and neutral tints and neutrals; won't neutrals (it means "not now", not danger). Warning and risk tones keep the status colours, because the data author chose them for their meaning.
- **Chart series are tones of one colour** (Fio, 03/12/2026: "Không dùng bộ nào cả, tao nghĩ là sử dụng các tone màu của cùng một màu thì phù hợp hơn"). Every series of a stacked chart or radar is a tone of the view's accent, light to dark in legend order, with no greys, white or second hue; a brand colour gives its own tones the same way. This waives the `dataviz` categorical-palette check, which asks for separate hues; its ordinal check applies instead. Radar series, which overlap, also differ by line style and marker (coordinator's reading, not Fio's words). A series the data author marks `warning` or `risk` keeps its status colour, as above.
- **Status colours keep their meaning and are harmonised** (Fio, 02/12/2026): not yet clarified uses the design system's warning (amber) family, estimates its ink ramp, risk and errors its destructive (rose) family at two depths. Every text colour meets WCAG AA (4.5:1) on its backgrounds in light, dark and print.
- **Brand order** (Fio, 02/12/2026): a diagram-design brand profile first, then the brand recorded in the workspace's ground rules, then the Finolabs default. With a brand, both views use the brand colour as their accent.
- **No logo** (Fio, 02/12/2026).
- **Where the shades are derived** (coordinator decision, 02/12/2026, put to Fio in the PR). The brief asked `package` to derive the accent shades and check contrast. Constitution Principle V forbids skills that need a script, and an agent's hand arithmetic of relative luminance is not reliable. So `package` writes the brand colour as given (`#hex`) into `theme`, and the template's renderer, which already applies `theme`, derives the missing shades and darkens or lightens every brand colour until it meets AA. The guarantee then holds for every brand source, a diagram-design profile included, and one tested function carries it.
- **Rule amendments** (Fio approved the direction, 02/12/2026; the diff is reviewed in the PR): `CLAUDE.md` "Independence" and "Licensing and content hygiene", `core/export-guidelines.md` §4 and constitution Principle VII state the brand order and allow the Finolabs palette as the product's own default identity. Constitution 1.5.0 → 1.6.0.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Calm default look in Finolabs colours (Priority: P1)

A founder packages an idea without any brand set. The board deck reads in violet shades, the tech document in mint shades; labels for gaps, estimates and risks still stand out and mean the same thing.

**Why this priority**: Every export uses the default; it is the first thing a board sees.

**Independent Test**: Render the sample data in both views, light, dark and print, compare with the previous captures, and measure every text token pair.

**Acceptance Scenarios**:

1. **Given** data without `theme`, **When** the board deck renders, **Then** its accent is Finolabs violet and no tone class uses a hue outside violet, the neutrals and the status colours.
2. **Given** the same data, **When** the tech document renders, **Then** its accent is Finolabs mint.
3. **Given** light, dark or print mode, **When** any text token is drawn on its background, **Then** the contrast is at least 4.5:1.

### User Story 2 - Company colour from the ground rules (Priority: P1)

A founder without diagram-design sets ground rules and is asked, optionally, for the company's main colour. They answer "xanh navy", a hex code or a logo image; vibebiz proposes one colour and asks them to confirm. When they package an idea, both views use that colour, adjusted only as far as needed to stay readable.

**Why this priority**: It is the only way a founder without diagram-design gets their own look.

**Independent Test**: Record a brand colour in a workspace's `constitution.md`, run `package`, open both views.

**Acceptance Scenarios**:

1. **Given** the ground-rules round, **When** the user skips the colour question, **Then** nothing is recorded and outputs use the default.
2. **Given** the answer "xanh navy" or a logo, **When** vibebiz reads a colour, **Then** it shows the proposed `#hex` with a plain description and records it only after the user confirms.
3. **Given** a confirmed colour and no diagram-design profile, **When** `package` builds `data.json`, **Then** `theme.light.accent` and `theme.dark.accent` hold that `#hex` and `theme.source` is `constitution`.
4. **Given** a pale, near-white or near-black colour, **When** the views render, **Then** accent text, the second accent shade and text on the accent all meet 4.5:1 in light and dark.

### User Story 3 - diagram-design profile still wins (Priority: P2)

A user with a diagram-design brand profile gets that profile's colours and fonts, also when the ground rules record a colour.

**Acceptance Scenarios**:

1. **Given** both a diagram-design profile and a ground-rules brand, **When** `package` writes `theme`, **Then** the profile's values are used and `theme.source` is `diagram-design`.

### Edge Cases

- A colour name vibebiz cannot map with confidence, or a logo with several strong colours: the user chooses among up to three proposals; never a silent guess.
- Input that is not a colour (CSS text such as `red;}` or `url(...)`): the constitution records nothing; the renderer ignores any `theme` value that is not `#hex`.
- A `#hex` with three, four or eight digits: the renderer reads it and ignores alpha when measuring; `package` writes six digits.
- A font the viewer has not installed: the browser falls back to the system font stack.
- A brand the user later removes: the next `package` writes no `theme`; earlier exports keep theirs.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `shared.css` MUST define the Finolabs palette as the default tokens, with a one-line note naming its source; the board view MUST use violet and the tech view mint as its accent.
- **FR-002**: Every tone class (`is-tone-positive/warning/risk/neutral/accent`, `must/should/could/wont`, `strong/medium/low`) MUST draw from the accent, its second shade, its tints and the neutrals, and every stacked-chart and radar series MUST take a tone of the accent in one light-to-dark order that matches the legend, its label at 4.5:1 on it; warning and risk tones keep the status colours.
- **FR-003**: Status tokens (`--gap-*`, `--est-*`, `--bad-ink`, `--risk-*`) MUST keep their meaning, come from the design system's warning, ink and destructive families, and meet 4.5:1 for text in light, dark and print.
- **FR-004**: The `constitution` skill MUST offer one optional, skippable question for the company's main colour (name, `#hex` or logo image), propose a `#hex` when the answer is not one, and record it only after the user confirms. A font is recorded only when the user names one.
- **FR-005**: `package` MUST write `theme` by the brand order: diagram-design profile, then the ground-rules brand, then none (the template default). It MUST write only `#hex` colours, plain font names and `theme.source`.
- **FR-006**: The renderer MUST derive `accent_soft` and `accent_2` from `accent` when they are absent and the five series tones always, and MUST darken (light mode) or lighten (dark mode) a brand `accent`, `accent_2`, `ink` and `quiet` until each meets 4.5:1 against the surface, the tint and the accent soft, and text on the accent and on the second shade meets 4.5:1.
- **FR-007**: The renderer MUST ignore any `theme` value that is not a `#hex` colour or a plain font name, so no user text reaches CSS.
- **FR-008**: No logo is read into the outputs, stored or drawn; a logo image only helps the user pick a colour.
- **FR-009**: `data-model`, contracts, `core/export-guidelines.md`, `help`'s situation map and `docs/` MUST describe the new question and behaviour; the entry skills stay exactly six.

### Key Entities

- **Brand (ground rules)**: the company's main colour as `#hex`, the user's own words for it, and an optional font name.
- **Theme (data.json)**: per-mode colour sets and fonts the renderer applies, plus the source they came from.

## Success Criteria *(mandatory)*

- **SC-001**: In both views, light, dark and print, every text token pair of the default palette measures at least 4.5:1 (checked in code).
- **SC-002**: For seeds pale yellow (#FFF59D), near white (#FAFAFA), near black (#050505) and a mid colour (#1F3A93), every derived pair measures at least 4.5:1 in light and dark (checked in code).
- **SC-003**: The default views use at most three hues besides the neutrals: the view accent, amber and rose.
- **SC-004**: A ground-rules brand reaches both views end to end: `constitution.md` brand → `data.json` `theme` → rendered `--brand-*` properties.

## Assumptions

- The viewer's browser supports CSS custom properties; `color-mix()` keeps its existing fallbacks.
- Google Slides and Docs outputs keep their current look; this feature changes only the HTML views.
