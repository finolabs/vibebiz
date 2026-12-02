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

`demos/` holds six fictional example outputs shown in the README: three board decks and three documents, made as Google Slides and Google Docs on 19/11/2026 and exported to PDF, with one PNG screenshot each rendered from the PDF. The `-en` files are English translations of the same six, made as translated copies of the Google files on 27/11/2026; README.md shows them and README.vi.md shows the Vietnamese originals. Every company, person and figure in them is made up. They show the output style; they are not recorded runs of the plugin. The PDFs embed font subsets that Google's export chose: Be Vietnam Pro (SIL Open Font License 1.1) in the three decks and the Hạt Sương document, and Arial in all six and Calibri in the decks, which Google's export embeds for its default text styles. The build does not copy `assets/` into the plugin.

## Layout gallery

`demos/layouts/` holds the screenshots in the README's layout gallery: one board deck slide per slide arrangement and picture block, and the same block in the requirements document where the data has one. `scripts/readme_gallery.py` lists them and writes the README sections; with `scripts/readme_gallery_shoot.sh` it renders them from the built templates in `templates/exports/`, with the `vibebiz-data` block replaced by the fictional test data in `scripts/checks/fixtures/package/valid_wave{1,2,3}_blocks.json` and `scripts/checks/fixtures/templates/example_005_data.json`. For the wave 1 requirements document, copies of the seven wave 1 board blocks the fixture shows only on the board are added to three of its sections. The pages are opened in the shared headless Chromium at 1440 px wide in the light theme and each slide or block is captured as a PNG. The text is in Vietnamese, as in the test data, and every company, person and figure in it is made up. They show what the templates draw at the time of capture; they are not recorded runs of the plugin.
