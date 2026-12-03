# Data Model: brand and theme

## Ground rules: `brand` (workspace `constitution.md` frontmatter, optional)

| Field | Type | Rule |
|---|---|---|
| `brand.color` | string | Six-digit `#RRGGBB`, upper case. Written only after the user confirmed it. |
| `brand.said` | string | The user's own words for the colour ("xanh navy", "màu trong logo"), for the human view and later questions. |
| `brand.font` | string, optional | A plain font family name the user named; letters, digits, spaces, `-` only, at most 60 characters. |

Absent `brand` means no company brand. `brand` is not a ground rule: `status` does not depend on it, and the plan module never checks an idea against it.

## Export data: `theme` (`exports/data.json`, optional)

| Field | Type | Rule |
|---|---|---|
| `theme.source` | `"diagram-design"` \| `"constitution"` | Where the values came from. |
| `theme.light`, `theme.dark` | object | Keys `accent`, `accent_soft`, `accent_2`, `ink`, `quiet`, `canvas`, `surface`, `rule`, `mark`; each optional; each a `#hex` of 3, 4, 6 or 8 digits. |
| `theme.fonts` | object | `display`, `text`; each a plain font name list (`[A-Za-z0-9 ,"'-]{1,200}`). |

The renderer ignores every other value. From a ground-rules brand, `package` writes `theme.light.accent` and `theme.dark.accent` (both the brand colour), `theme.fonts.display` and `theme.fonts.text` (the brand font, when recorded) and `theme.source`; the renderer derives the rest (contract `contracts/theme.md`).

## States

No new states. A brand added or changed after an export shows in the next `package` run; earlier exports keep the `theme` they were written with.
