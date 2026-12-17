# Router: the budget offer

This file owns the budget offer: when it is made, its wording, its recommendation and what each choice does (`references/core/ask-protocol.md` §8 fixes the budget itself).

**When** `budget_rounds_used` reaches the session budget (three rounds by default) or its next multiple and the idea is not ready, or, before that, only categories waiting on someone else are left and the idea is not ready ("Frontier", "The askable frontier"): stop asking lens questions and make the offer, one question through the question tool with exactly these three choices in the idea's language:

- **"Hỏi tiếp"** (continue with more questions now): allow another budget of the same size in this session; the counter keeps counting and the offer returns at the next multiple (after six rounds, then nine).
- **"Tạm dừng"** (pause; everything is already saved): tell the user in one sentence where the idea stopped, what comes next, and that they resume with `/vibebiz:continue`.
- **"Xuất bản nháp"** (draft: an export with every gap labelled "not yet clarified", in the idea's language): hand over to the `package` entry skill and say a labelled draft is wanted; its draft path asks its floor round before any export (`references/core/package.md` §2). If it is not available, tell the user the draft requirement is already saved in the idea folder and offer pause.

Recommend "Hỏi tiếp" when the askable frontier ("Frontier") still holds a category scoring 6 or more on the impact × uncertainty ranking ("Ranking"). When only answers someone else must give are missing (the offer made early for waiting categories included), recommend "Xuất bản nháp", each such point an open question with its owner in the draft. Otherwise recommend "Tạm dừng".

When the askable frontier is empty and the user still chooses "Hỏi tiếp", ask nothing: say in one sentence that nothing can be asked until the person named in `next_step` answers, that the user can type that answer if they have it, and pause. A skipped offer pauses. With nobody to answer, choose pause and stop. The one exception: when the run holds feedback on the outputs with a request for a new deck or document, hand over to `package` instead ("Feedback on the outputs" step 3).
