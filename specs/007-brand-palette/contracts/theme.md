# Contract: theme in the export views

## Brand order

`package` picks the first source that has a value:

1. A diagram-design brand profile available in the session: its colours, mapped to the theme keys by meaning, and its font stacks. `theme.source: "diagram-design"`.
2. The workspace ground rules' `brand.color` (and `brand.font`): `theme.light.accent` and `theme.dark.accent` set to the colour, `theme.fonts.display` and `.text` to the font when recorded. `theme.source: "constitution"`.
3. Neither: no `theme` key. The templates show the Finolabs default (board violet, tech mint).

No logo is used from any source.

## What the renderer does with `theme`

Per mode (`light`, `dark`):

1. **Validate.** A colour is used only when it matches `^#([0-9A-Fa-f]{3,4}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})$`; a font only when it matches `^[A-Za-z0-9 ,"'-]{1,200}$`. Anything else is ignored. Alpha is dropped.
2. **Surfaces.** `surface`, `canvas`, `rule` and `mark` given are applied as they are; missing ones keep the defaults (light #FFFFFF surface, #F7F7FB tint; dark #15141A surface, #1F1E24 tint).
3. **Derive.** When `accent` is given and `accent_soft` is not: the accent's hue at saturation ≤ 0.55 and lightness 0.94 (light) or 0.17 (dark). When `accent_2` is not given, after step 4 has made the accent readable: in light mode the accent at lightness × 0.62 (or + 0.3 when its lightness is 0.18 or less); in dark mode the accent mixed 35% toward the surface when it reaches 9:1 on it, otherwise 45% toward white.
4. **Contrast.** `accent`, `accent_2`, `ink` and `quiet` given or derived are each moved in HSL lightness, 0.02 a step (down in light, up in dark), until each reaches 4.5:1 against the surface, the tint, the accent soft and a given canvas; after 50 steps the value becomes #000000 or #FFFFFF.
5. **Text on the accent.** `--on-accent` becomes white or the dark canvas (#0A090F), whichever reaches 4.5:1 on both `accent` and `accent_2`; if neither does, the accent shades move one more step at a time until one does.
6. **Apply.** Each value is set as `--brand-<key>-<mode>` (and `--brand-on-accent-<mode>`), which the token defaults in `shared.css` read first. Print uses the light set.

## Ground-rules question (constitution skill)

One optional question after the round, outside its four-question limit, asked on first recording and whenever the user asks to set or change the company colour; an update round the user did not aim at the brand does not ask it. A skip leaves `brand` as it was. Options: keep the default (recommended), give a name or code, send a logo. A name or logo leads to one confirmation question naming the proposed colour in plain words with its code; up to three proposals when the logo or name is ambiguous. Only a confirmed `#hex` is written.
