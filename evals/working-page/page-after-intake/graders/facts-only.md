---
type: llm
focus: 'trace'
---

The user gave an idea in one message (a shoe chain, Bước Xinh, 21 stores, about 140 pairs held more than 3 days last month and abandoned) and said they cannot answer choice questions this turn. Judge the content the assistant wrote to view/page.json, view/figures.json and view/blocks/*.json.
PASS if every sentence and figure there comes from the user's message or the idea files written from it, the figure 140 sits in figures.json (with its unit, source and period, or as an open point naming what is missing) and blocks refer to it by id, and what was not said is shown as open ("chưa làm rõ") rather than filled in.
FAIL if the page holds a fact, number, name or decision the user did not give, or a block types the figure's value instead of naming its id.
