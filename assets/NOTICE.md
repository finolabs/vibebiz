# vibebiz icon

Copyright (c) 2026 Fioenix. Distributed under the project license (PolyForm Noncommercial 1.0.0, with a separate commercial license).

The owner chose this hand-authored mark on 14/11/2026 from three concepts: a lowercase b whose bowl is a speech bubble, for the interview that turns an idea into a clear brief. The dot inside the bowl is the idea; the tail is the bubble's. Rounded 9–10-unit strokes follow the FINOLABS icon family, with violet (#9750C4) for light surfaces and mint (#7FE2CE) for dark surfaces. Both themes share identical geometry on a transparent 128-unit canvas. No third-party artwork, font, bitmap tracing or image-model output is included.

Editable sources are icon.svg and icon-dark.svg. The two PNG files are transparent 512×512 exports rendered from them with headless Chrome.

- `icon.svg` SHA-256: `20783efbd2126b72b366c8bdff3ccc6b0eeba7a8176a488ede88dbccb127e23b`
- `icon-dark.svg` SHA-256: `4f8f67e629030ec5dd4d0daa55c97cd3856cef361d6fe7896b861c4cd3748a71`
- `icon.png` SHA-256: `124f84da18343b0a165e490fe8fb52d4ef509627750e3c6a660da99a6bf51daf`
- `icon-dark.png` SHA-256: `56bbbe133e490587ad5c948d1d08cf1fa4da46e6ec32e9470589ba9acacb9976`

## Social preview

`.github/social-preview.json` renders the 1280×640 GitHub social preview with the FINOLABS social-preview template and `icon-dark.svg`. Its input is the README's example idea and its output is an excerpt of the fictional example's `coverage.md` (`examples/000-giu-chan-khach-cu`). GitHub has no API for it: upload the PNG under the repository's Settings, General, Social preview.

## README demos

`demos/` holds ten fictional board decks, shown in the README, and the designed requirements documents of two of them (`stock-sync-tech`, `win-back-tech`), linked from `docs/reading-outputs.md`: one PDF per page and one PNG of four slides or of a document's first two A4 sheets, in Vietnamese and, with the suffix `-en`, in English where the README shows both. `uv run scripts/readme_demos.py <work>` makes each page with the plugin's own `deck.py` and `doc.py` from the hand-designed sources and the data in `scripts/readme_gallery_data/` (texts translated through `en.json` for the English set), takes the shipped example's pages from `examples/`, and prints them through the shared headless Chromium. Every company, person and figure in them is made up. They show what vibebiz makes at the time of capture; they are not recorded runs of the plugin. The PDFs embed subsets of the plugin's own fonts, Be Vietnam Pro and VB Sans (both SIL Open Font License 1.1). The build does not copy `assets/` into the plugin.
