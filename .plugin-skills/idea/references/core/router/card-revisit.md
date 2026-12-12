# Router: card revisit and cards asked by name

Two branches of the router's "Frameworks" rules, each opened on its own trigger.

## Revisit

**When** a fact changes in a category listed in an applied card's `revisit_when` (a `supersede` entry in `decisions.md`), or `continue` records `board-changes` or `tech-review` and an applied card lists it:

**Revisit**: when a fact changes in a category listed in an applied card's `revisit_when` (a `supersede` entry in `decisions.md`), or `continue` records the event `board-changes` (the board asked for changes) or `tech-review` (the tech team reviewed the estimates) and an applied card lists it, set the category that card filled back to `partial` with the reason `revisit: <card id>`, and hand that card over again in the next round with the change as its context. That round asks only about the change and what it alters: no other frontier category, open question or missing fact joins it, even when the budget has room. Then do the same, in feed order, for each applied card it `feeds` whose result the change alters. The round budget bounds the chain; what is left waits for the next session.

Done when each card to revisit is handed over again in the next round with the change as its context, and the cards it feeds follow in feed order within the budget.

## Asked by name

**When the user asks for a framework by name** (for example "dùng Balanced Scorecard", "phân tích SWOT giúp tôi"), match the name, in any language or common short form, to a card's `name` or `id`:

- **It fits**: the card's `fills` includes a category that is `missing` or `partial` and the card is not already listed in that category's `frameworks`. Apply it in the next round for that category (or as soon as the category reaches the frontier, and say so), even at `clear` depth.
- **It does not fit**: every category in its `fills` is already `clear` or `deferred`, or it is already applied there. Say why in one or two plain sentences (what the framework is for, and that this part is already settled or already covered by that method), then name the card that fits the open gap closest to what the user seems to want, and offer it through the question tool: use the fitting card (recommended), or continue without it. Example: "Balanced Scorecard dùng để gắn ý tưởng với mục tiêu chiến lược, mà phần mục tiêu và cách đo của ý tưởng này đã rõ. Phần còn mở là vì sao doanh số giảm; cách hỏi 5 lần “vì sao” hợp với phần đó hơn."
- **It is a planning card** (`lens: plan`): say its questions are asked when the plan is built at packaging, and note the request in the spec's Clarifications so packaging sees it.
- **There is no card for it**: say this version does not include that method, name the card that fits the open gap instead, and offer it the same way. Organization OKRs are not a card: when the ground rules record them, the outcome lens maps the idea to them.

Done when the named card is applied, or the user was told in plain words why not and offered the card that fits.
