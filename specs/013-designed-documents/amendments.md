# Amendments approved with spec 013

Fio approved the changes on 16/12/2026 ("Đồng ý" to the list, then "Duyệt" to the spec). The wording below is proposed from that list. It is written in the same pull request as the behaviour, where Fio can read it before the merge.

## Constitution 1.10.0 → 1.11.0 (MINOR)

**Principle V**, the `diagram-design` bullet.

- Now: "When it is absent, exports MUST show a table with a "no diagram" note instead of a substitute drawing."
- New: "When it is absent, a designed deck or document draws the diagrams its content needs, by vibebiz's own design guides; a Google version shows a table in their place."

**Principle VII**, the exception for the default identity.

- Now: "the export templates MAY carry the Finolabs palette as their default colours, with a line naming its source"
- New: "the working page's template, and sample outputs of fictional ideas, MAY carry the Finolabs palette, with a line naming its source"

## `CLAUDE.md`

| # | Place | New rule |
|---|---|---|
| 1 | The two values | One set of templates that makes every user's output look alike is not acceptable: there is no fixed layout, and every deck and document is designed. |
| 2 | Independence, brand order | Without a brand, the deck and the document take their colours from the idea's subject. Only the working page keeps the Finolabs palette. |
| 3 | Independence, diagrams | diagram-design draws the diagrams when the session has it. Without it, a designed deck or document draws its own by the design guides, and a Google version shows a table. |
| 4 | Independence, template blocks | Only the working page has template blocks, drawn from its own data. |
| 5 | Workspace and outputs, the deck | The board deck and, when chosen, the document are designed at each packaging, by `core/deck-design.md` and `core/document-design.md`, from `exports/deck.src.html` and `exports/doc.src.html`. The pack command fills them from `exports/data.json`, and the agent looks at every page as an image before handing over. The sentence on the fallback goes. |
| 6 | Workspace and outputs, shared parts | Only the working page renders through shared parts. The rules on facts, gaps, figures and labels stay for every output. |
| 7 | Template design work | Covers the working page's template and the sample decks and documents. |
