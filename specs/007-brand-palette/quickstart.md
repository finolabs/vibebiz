# Quickstart: check the palette and the brand path

1. `python3 scripts/build_templates.py` and open `templates/exports/board-deck.html` and `tech-prd.html` (sample data): the board is violet, the tech document mint. Switch the system to dark mode and print preview; labels stay readable.
2. Add to a copy of the sample data `"theme": {"source": "constitution", "light": {"accent": "#1F3A93"}, "dark": {"accent": "#1F3A93"}}`; both views turn navy, and in dark mode the accent lightens enough to read.
3. Repeat with `#FFF59D`: the accent darkens to an olive that reads on white.
4. In a workspace, run the ground rules, answer the colour question with "xanh navy", confirm the proposal, then package an idea: `exports/data.json` holds the `theme` above and both views show it.
