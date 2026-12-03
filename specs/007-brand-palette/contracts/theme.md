# Contract: theme in the export views

## Brand order

`package` picks the first source that has a usable value (a `#RRGGBB` colour or a plain font name); a source with nothing usable, or a hand-edited `brand.color` that is not `#RRGGBB`, is passed over:

1. A diagram-design brand profile available in the session: its colours, mapped to the theme keys by meaning, and its font stacks. `theme.source: "diagram-design"`.
2. The workspace ground rules' `brand.color` (and `brand.font`): `theme.light.accent` and `theme.dark.accent` set to the colour, `theme.fonts.display` and `.text` to the font when recorded. `theme.source: "constitution"`.
3. Neither: no `theme` key. The templates show the Finolabs default (board violet, tech mint).

No logo is used from any source, in the views or in diagram-design's diagrams.

## What the renderer does with `theme`

Per mode (`light`, `dark`):

1. **Validate.** A colour is used only when it matches `^#([0-9A-Fa-f]{3,4}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})$`. A font is used only when it matches `^[A-Za-z0-9 ,"'-]{1,200}$` and every comma-separated name is a plain or quoted family name; the system stack is appended after it. Anything else is ignored. Alpha is dropped.
2. **Backgrounds.** A given `surface` is kept only when the mode's default body and status text colours all reach 4.5:1 on it; a given `canvas` or `accent_soft` only when the default body text does. A rejected background falls back to the default, so a readable foreground always exists. `rule` and `mark` are applied as given.
3. **Derive.** When `accent` is given and `accent_soft` is not: the accent's hue at saturation ≤ 0.55 and lightness 0.94 (light) or 0.17 (dark). When `accent_2` is not given, after step 4 has made the accent readable: in light mode the accent at lightness × 0.62 (or + 0.3 when its lightness is 0.18 or less); in dark mode the accent mixed 35% toward the surface when it reaches 9:1 on it, otherwise 45% toward white.
4. **Contrast.** `accent`, `accent_2`, `ink` and `quiet` given or derived are each moved in HSL lightness, 0.02 a step (down in light, up in dark), until each reaches 4.5:1 against the surface, the tint, the accent soft (the view's default when the profile gives none) and a given canvas; after 50 steps the value becomes #000000 or #FFFFFF.
5. **Text on the accent.** `--on-accent` becomes white or the dark canvas (#0A090F), whichever reaches 4.5:1 on `accent`, `accent_2` and the accent at 85% on the surface (the second funnel stage); if neither does, the accent shades move one more step at a time until one does.
6. **Series tones.** When `accent` is given: five tones of it, lightest first, at its hue and saturation, each moved in lightness to the contrast the default ramp has on the surface (light 3.5, 4.9, 7, 9.5, 15.5; dark 12.2, 8.9, 7, 5.3, 3.7), and for each the label colour, white or #0A090F, that reads better on it, or #000000 where neither reaches 4.5:1. They are not theme keys: `package` never writes them.
7. **Final check.** If any applied text colour is below 4.5:1 on any of the backgrounds above, the whole mode is dropped and the view keeps its default for that mode.
8. **Apply.** Each value is set as `--brand-<key>-<mode>` (with `--brand-on-accent-<mode>`, `--brand-tone-<n>-<mode>` and `--brand-on-tone-<n>-<mode>`), which the token defaults in `shared.css` read first. Print uses the light set.

## Ground-rules question (constitution skill)

One optional question after the round, outside its four-question limit, asked on first recording and whenever the user asks to set or change the company colour; an update round the user did not aim at the brand does not ask it. A skip leaves `brand` as it was. Options: keep the default (recommended), give a name or code, send a logo. A name or logo leads to one confirmation question naming the proposed colour in plain words with its code; up to three proposals when the logo or name is ambiguous. Only a confirmed `#hex` is written: a code the user types is confirmed by typing it on first recording, and through the ground-rules change confirmation when it replaces a recorded colour; a picked proposal is its own confirmation.
