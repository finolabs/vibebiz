# Router: readiness

**When** none of A, C, D and E is `missing` in `coverage.md`, or `status` is `ready`:

Missing information alone never holds an idea back: what the user can decide is asked, and what only someone else can supply goes into the package as an open question with its owner, to be filled in through `continue` (Fio, 28/11/2026: plan with what you have). A category is **settled** when it is `clear`, `deferred` with a reason, or waiting: its only gaps are open questions owned by someone other than the user ("Waiting on someone else"), or, for D, figures behind the chosen direction ("Direction chosen").

**Name the wait before judging.** A waiting gap counts only when its section names the open question. When it does not (a hand edit, or a workspace written under an older rule), the module that fills the category ("Who fills what") writes, where the gap is, the line "chưa làm rõ, chờ Q-###" (in the idea's language) with the question's short text, and changes nothing else. This is a repair from what the files already hold, not a question: it records no decision, asks nothing and uses no round. The checklist and analyze accept a gap whose section names its open question, so once that line is written neither returns the idea for it.

The idea is ready to package when all of these hold:

- A, C, D and E are settled, and each element the frontier table lists for them is recorded, either answered or as an open question with its owner; a partial A, C, D or E counts only when its remaining gaps are open questions owned by someone other than the user, or, for D, figures behind the chosen direction, each named in its section (the repair above);
- F is settled when the idea involves AI;
- M has at least a small, medium or large size recorded;
- every other category is settled; one with a gap the user can answer (for example K partial with no open question) is asked, not packaged.

A waiting category stays `partial` in `coverage.md`; the package shows its gaps as "not yet clarified" with the open question and its owner, and when that answer arrives `continue` reopens what rests on it ("Waiting on someone else").

When `cynefin` is `chaotic`, do not set `ready` and do not offer to package, even when the conditions hold: the crisis comes first (see "Depth"). Offer pause instead, and write a `next_step` that names returning to the idea once the situation is stable.

When ready and `status` is `clarifying`, set `status` to `ready`. When a later answer reopens a gap in a `ready` idea, set it back to `clarifying`. Do not change any other status; those transitions belong to packaging (`ready` to `packaged`) and to the `continue` entry skill (presented, the board's outcomes, starting on the board's changes and reopening). Do not change `estimate_status` either: only a tech review recorded by `continue` sets it.

**The readiness offer**, through the question tool: package now (recommended), and, only while the askable frontier ("Frontier") still holds a category, keep refining the remaining partial points; when it is empty, the second choice is "Tạm dừng" instead. On package, hand over to the `package` entry skill; if you cannot start it from here, tell the user in one sentence to type `/vibebiz:package`. Once the user chose to keep refining, do not make the offer again until the askable frontier is empty. When it is empty and the user still asks to keep going in their own words, ask nothing: say once, in one sentence, that what is left waits on the people named in the open questions and that the user can type an answer if they have it, write a `next_step` naming who to ask for what, and close the run as a pause. Never make the offer twice in a row with nothing asked between.

Done when `status` matches the conditions above and, when the idea is ready, the readiness offer was made once.
