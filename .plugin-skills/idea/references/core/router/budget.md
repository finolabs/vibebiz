# Router: the budget offer

This file owns the budget offer: when it is made, its wording, its recommendation and what each choice does (`references/core/ask-protocol.md` §8 fixes the budget itself).

**When** the idea is not ready and either `budget_rounds_used` reaches the session budget (three rounds by default) or its next multiple, or the user left the recommendation undecided and only answers waiting on someone else are left, or the plan's round finds the budget used up (`references/core/plan.md` §8): stop asking, and do these in order.

1. **Recommend on what is known** by `references/core/advise.md` §4, thin evidence included: say how sure you are and which open point could still change the advice. Ask its one question. A choice goes to "Readiness" and replaces the offer below. Skip this step whenever the owner's decision stands (advise §4 "Already decided"), or when the same recommendation was just given.
2. **Make the offer** when they skip that question, say something is missing, or step 1 was skipped. Open it with your current advice in one sentence, then ask one question through the question tool with exactly these three choices in the idea's language:

- **"Hỏi tiếp"** (continue with more questions now): allow another budget of the same size in this session; the counter keeps counting and the offer returns at the next multiple (after six rounds, then nine).
- **"Tạm dừng"** (pause; everything is already saved): tell the user in one sentence where the idea stopped, what comes next, and that they resume with `/vibebiz:continue`.
- **"Xuất bản nháp"** (draft: an export with every gap labelled "not yet clarified", in the idea's language): hand over to the `package` entry skill and say a labelled draft is wanted; its draft path asks its floor round before any export (`references/core/package.md` §2). If it is not available, tell the user the draft requirement is already saved in the idea folder and offer pause.

Recommend "Hỏi tiếp" when a point the user can answer could still change the advice. When only answers someone else must give are left, recommend "Xuất bản nháp", each such point an open question with its owner in the draft. Otherwise recommend "Tạm dừng".

When nothing the user can answer is left and they still choose "Hỏi tiếp", ask nothing: say in one sentence that what is left waits for the person named in `next_step`, that the user can type that answer if they have it, and pause. A skipped offer pauses. With nobody to answer, choose pause and stop. The one exception: when the run holds feedback on the outputs with a request for a new deck or document, hand over to `package` instead ("Feedback on the outputs" step 3).

Done when the user has decided on the recommendation or answered the offer, or the run paused.
