# Quickstart: proving the feature

Fixtures are fictional. Tests run through the repository's heavy-job lock, at most two modules at a time.

1. **Deck alone** (US4, US5): package the build fixture without the document. Expect one page, state `not-applicable`, and no mention of a tech team in the page text. Covers SC-005.
2. **Deck and document**: package the example with `tech_view: true`. Expect both pages and today's labels. Covers SC-007.
3. **Review** (US1, US2): package the review fixture with two approver questions, one projected month and one slide left out. Expect the contract's order, a cover without the decision, both questions mapped and the projection on the sources page. Covers SC-001, SC-006.
4. **Refusals**: one fixture per code in `contracts/review-deck.md`; each stops with its own code. Covers SC-003, SC-004.
5. **Print and screen**: render both decks in the shared Chromium and read every slide by eye, at 1440 px and as PDF.
6. **Budgets**: `test_budgets.py`. Covers SC-008.
7. **Interview** (US1, US6): three scripted evals: a review request is recognised and round 1 asks for the approver's questions; an ambiguous request gets one question; only an outside figure missing leads to a draft. These runs cost money and need Fio's yes. Covers SC-002.
8. **One real deck** read by Fio. Covers SC-009.
