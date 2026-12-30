# Record a strategy map and OKRs

**When** the user gives a strategy map or OKRs, in a message or a document they point to.

Write only what they wrote:
- `strategy_map`: the balanced scorecard's four perspectives (`financial`, `customer`, `internal_process`, `learning_and_growth`), each with the list of objectives the user placed under it. Place an objective under a perspective only when the user or the document did; an objective without a perspective is a question for the user, not a guess. Omit a perspective with no objective.
- `okrs`: one entry per objective, `{objective, key_results}`, with the key results exactly as given, figures and dates unchanged.
- Never draft objectives or key results for the user and never fill a perspective to make the map look complete. Name the method only if the user did.

Done when every objective and key result the user gave is recorded as given, and nothing was added.
