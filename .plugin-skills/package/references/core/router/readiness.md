# Router: readiness

**When** the user has decided on a recommendation, or `status` is `ready`:

**When** the recommendation materially changed after the owner's decision (`references/core/advise.md` §4 "Already decided"): that decision no longer counts. Recommend again and get a new one before the steps below.

1. Judge all 15 categories by `references/core/self-check.md` §2, then sort the gaps by its §3. Ask the owner's gaps in its one round, save it by router step 8 without counting it, and judge again.
2. The idea is ready exactly when `references/core/self-check.md` §4 holds. Its table says what never holds it back.
3. When it is ready and `status` is `clarifying`, set `ready`. When a later answer reopens a gap for the user or the advice, set a `ready` idea back to `clarifying`. Every other status, `packaged`, `presented`, `approved` and `rejected` included, stays as it is while this is checked: packaging (`ready` to `packaged`) and the `continue` entry skill own those changes. Leave `estimate_status` alone: only a tech review recorded by `continue` sets it.
4. When it is not ready because an answer moved the view, go back to the loop at step 4. When only gaps asked already are left, ask none of them again: say in one sentence what the deck would show as open, then offer, through the question tool, "Xuất bản nháp" (recommended) or "Tạm dừng", with a `next_step` that names those points so the user can answer them whenever they like.

While a crisis is on (`cynefin: chaotic`), leave `status` as it is and offer pause instead, with a `next_step` that names returning to the idea once the situation is stable.

**The readiness offer**, through the question tool: package now (recommended), or work further on the one open point in `advice.md` "Find out next" that the user can answer, named in plain words; when there is none, the second choice is "Tạm dừng". On package, hand over to the `package` entry skill; if you cannot start it from here, tell the user in one sentence to type `/vibebiz:package`. After they choose to work further, make the offer again only when that point is settled. When nothing the user can answer is left and they still want to go on, ask nothing: say once that what is left waits on the people named in the open questions, write a `next_step` naming who to ask for what, and close the run as a pause.

Done when `status` is what step 3 says and, when the idea is ready, the readiness offer was made once.
