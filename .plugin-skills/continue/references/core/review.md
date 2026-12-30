# Module: review

A **review** looks back at something already running (what it delivered, cost and returned) and ends on a proposal for the next period. Load this file only when `coverage.md` has `kind: review`. It says what to compare, what to record and how the deck is laid out. The thinking, the rounds and the self-check are the same as for any idea.

- **Writes**: through the router and the ask protocol, the same files as for any idea, plus the `spec.md` lines of §3 and the `deck` field of `coverage.md` (§4); through packaging, the data fields of §4.

## 1. The question

The question is whether to continue, change or stop what is running (`references/core/advise.md` §1), and the options are stopping, keeping, changing or replacing it. The column "Something already running" of `references/core/self-check.md` §1 says what the board needs. Its blank cells (AI, data, systems, operating needs, exceptions) come up only when the user raises them. When the user says the idea is the other kind, write `kind` and keep every answer.

## 2. What makes a review sound

- **The period.** Before any figure is compared, settle which months the review covers and until which day the figures are real. Months without figures are offered as a projection: record the method (for example "December from the September to November average") and the last day of real data.
- **Comparisons on the same months.** Ask what to compare with (the period before, the plan for the next, another arrangement) and compare the same months on both sides; when the record cannot, the slide says so. A comparison with no data at all is "not yet clarified" with a way to measure it from now on.
- **What it may take to judge it**: what was delivered, the total cost, the same work under another arrangement, the return and how it is worked out (state the formula; one vibebiz derived is marked as its inference, `references/core/ask-protocol.md` §7), what worked and why, the next period's plan and cost, the signals, and the proposal: what to approve, how much, by when, against the alternatives.
- **Test the conclusion.** When the user states the conclusion they want to prove, each round still carries one measure or fact that could count against it, and the option of not continuing the arrangement is weighed beside the proposal.
- **Building something new.** A review that proposes to build something stays a review: the proposal may name a new idea to start with `/vibebiz:idea`.

## 3. What to record

In `spec.md` `## Outcome`, one line each, in the idea's language:

- `Review period: <YYYY-MM> to <YYYY-MM>, real data until <YYYY-MM-DD>, <months> projected from <method>` (no projection: leave out its clause);
- `Comparisons: <what with>, <which months>`.

The Spec Kit sections describe the next period's work; one with nothing on file says "not yet clarified". A figure worked out from others is `projected` with its `basis` (export guidelines §1 rule 4).

## 4. The deck

A review deck has its own roles; `n` names the role, not the position:

| n | Slide | Categories |
|---|---|---|
| 1 | What was delivered in the period | E |
| 2 | Business result against the comparison | C |
| 3 | Total investment, and the same work under another arrangement | M, D |
| 4 | Return, with how it is worked out | M, C |
| 5 | What worked, what did not, and why | A, K |
| 6 | Plan for the next period | E, L |
| 7 | Cost of the next period against this one | M |
| 8 | Signals for looking at it again | O, K |
| 9 | Proposal: what to approve, how much, by when, against the alternatives, with the risks of going on | D, M |
| appendix | Assumptions, open questions, frameworks used, what vibebiz weighed | all |

The default order is 1 to 9, then the appendix. The cover shows the title, the period and the version, never the decision.

- **The user's order and slides left out.** Record the change in Clarifications first, then in `coverage.md` as `deck: {order: [n, …], left_out: [{n, reason}]}` with the user's reason. Role 9 and the appendix are never left out. Every later packaging applies `deck` until the user changes it.
- **Data fields** (`references/core/package.md` §6): `idea.kind: "review"`; `idea.period: {from, to, real_until}` from the review period line; one `board.slides[]` entry per role shown, with its `n`; with a `deck` on file, `board.order` (the roles shown, each once, then `"appendix"`) and `board.left_out` copied from it, together all nine roles. A shown role with nothing on file is a gap, as for any slide.
- **Cards on slides.** The pack command places each card by its `review_slides` in `references/templates/exports/parts/framework-map.json`; a card without them is named in the appendix.

Done when every shown role has its slide or its gap and every left-out role has the user's reason on file.
