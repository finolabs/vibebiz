# Module: self-check

Check your own work before the board sees it. The 15 categories below catch what a free conversation can miss. They never drive the conversation. Run §§2 to 4 on all 15 when the owner has decided on a recommendation (`references/core/advise.md` §4). At intake and after a round, use §§1 and 2 only to write each answer in its section and to judge the categories it touched.

- **Writes**: each category's `status`, `reason` and `updated` in `coverage.md`, and its body table.
- **Asks**: only the owner's gaps of §3, through the ask protocol, in one round outside the question budget.

## 1. What each category covers

A category the idea touches is written in the section named here, whenever its facts arrive and in whatever order.

| Code | Category (its Vietnamese name) | New initiative | Something already running (`kind: review`) | Section of `spec.md` |
|---|---|---|---|---|
| A | Problem and why (Vấn đề và lý do) | who suffers, the situation, how often, current cost, root cause, why now | why the review is wanted now; what worked, what did not, and why | Problem & Why |
| B | People (Người dùng và người liên quan) | who uses it, who is affected, who approves, who may resist | who decides, who reads the deck, who is affected | Problem & Why |
| C | Result and measure (Kết quả mong muốn và cách đo) | baseline or a plan to measure it, target, time frame, what must not get worse, when to stop | the period; the comparisons; the result against each; how the return is worked out | Outcome |
| D | Options (Các phương án) | do nothing, fix the process, buy, build; or the competing initiatives and doing none | stop, keep, change or replace it, with the same work under another arrangement priced beside it | Alternatives |
| E | Scope (Phạm vi và cách hoạt động) | what changes for people, in priority order; what is left out | what was delivered in the period; the plan for the next one | User Scenarios & Testing, Requirements |
| F | AI fit (Có cần AI hay không) | rule, automation or AI; what an AI error costs; where a person approves | | AI-fit |
| G | Data (Dữ liệu) | sources, quality, owner | | Requirements, Key Entities |
| H | Connected systems (Kết nối với hệ thống khác) | point of sale, ERP, marketplaces, chat apps, logistics | | Requirements |
| I | Operating needs (Yêu cầu vận hành) | number of users, peak hours, store connection, devices | | Requirements |
| J | Exceptions (Tình huống ngoại lệ) | what can go wrong in use and what happens then | | Edge Cases |
| K | Risk and compliance (Rủi ro và tuân thủ) | how it could fail, with likelihood and impact; personal data, promotions, labour rules | what went wrong, and the risks of going on | Cost & Risk |
| L | Change for people (Thay đổi với nhân sự) | training, changed targets, who loses authority or work | who and what changes in the next period | Cost & Risk (its organizational change part) |
| M | Cost and return (Chi phí và lợi ích) | small, medium or large; low, base and high scenarios | total investment in the period; return; cost of the next period against this one | Cost & Risk |
| N | Terms (Thuật ngữ) | the business's own words with a plain meaning | the same | `glossary.md` |
| O | Signs it is done (Dấu hiệu hoàn thành) | results someone can check | signals for looking at the arrangement again | Success Criteria |

## 2. Judge each one

From the files as they are now, give each category one result:

| Result | Written as |
|---|---|
| **Settled** | `clear`: every element that bears on this decision is on file. |
| **Not relevant** | `deferred`, with `reason` starting "không ảnh hưởng quyết định này: " (English "does not bear on this decision: ") and why. Use it only when a different answer would change neither the recommendation nor what the board needs. |
| **Open, with an owner** | `partial`, and its section names the open question ("chưa làm rõ, chờ Q-###") that someone other than the user will answer, or the figure behind the chosen option that a trial will give. When the question is on file and its line is missing, write that line; ask nothing. |
| **A gap** | `partial` or `missing`. |

- A deferral the owner chose keeps their own reason. One you wrote is reopened as soon as a fact makes the category matter.
- For something already running, a blank cell in §1 is not relevant until the owner raises it.
- A, C, D and K are always relevant. F is when the idea uses AI. M needs at least a size; scenarios still open never hold the deck back.
- A status is a claim: read the section, not the old status. An idea from an earlier version keeps its statuses until its section contradicts them.
- A contradiction on file is a gap.

## 3. Decide where each gap goes

For each gap, ask: could the answer change the recommendation, or does the board need it to decide? This table alone says what holds an output back; the checklist, analyze and package modules sort what they find by it.

| Gap | Ask the owner | The deck | The requirements document |
|---|---|---|---|
| **The owner's**: yes, and they can answer | in one round, highest effect first, at most four questions | waits for that round | waits for that round |
| **Asked already**: the owner's, and its question was skipped or did not fit that round | no | goes out only as a labelled draft that shows it | the same |
| **Someone else's**: yes, and another person must answer | no; the open question names that person as owner | goes ahead and shows it | goes ahead and shows it |
| **The builders'**: only they need it (usually G, H, I, J, N and the detail of E and O) | nothing now; leave "chưa làm rõ" | goes ahead, no draft | asked once the owner chooses it (the package module §4 "The builders' rounds"); what stays open is shown, no draft |
| **Neither** | no | mark the category not relevant | the same |

**A gap goes to the owner once**, whichever module finds it: its question stands in Clarifications, answered or skipped, or, when it did not fit the round, in `open-questions.md` with the owner's name on it. Ask it again only when a new fact changes it or the owner takes it up. The floor round (the package module §2) keeps its own rule for its three topics.

When an answer moves the view, go back to `references/core/advise.md` §2 before anything is packaged.

## 4. Ready

The idea is ready when all of these hold:

- the owner has decided on a recommendation (in an idea from an earlier version, the option chosen in `## Alternatives` counts);
- the recommendation has not materially changed since that decision: no fact recorded after it, and no later line in the History of `advice.md`, changed the option, its price or its main risk. When one did, only a new decision counts;
- the result and its measure are settled;
- no gap is left in the first two rows of §3.

Return the result to the module that asked: ready, or what is missing. This module never writes the idea's `status` and offers nothing; only the router does ("Readiness").

What the owner hears of the result, in one or two plain sentences: what the deck can now show and what stays open, by what it means for the decision. Give no count of categories, no code and no status word.

Done when every category has one of the first three results, or its gap stands in a row of §3 that asks the owner nothing more.
