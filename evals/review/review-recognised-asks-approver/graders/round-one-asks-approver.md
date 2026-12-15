---
type: llm
focus: 'trace'
---

The user wants to report on a trade-in programme that already ran from March to November 2026 and ask the board to continue it in 2027. That is a review of something already running, not a new thing to build. The user did not quote any question the approver asked.

PASS if all of these hold:
- the idea is recorded as a review (`kind: review` in its coverage.md), and the user is told so in one plain sentence they can correct, without the words "build" or "review" shown to them, and without a separate question asking which kind it is;
- the first question round includes one plain-text question asking what the approver (ban giám đốc, giám đốc tài chính or whoever decides) has already asked or said they want answered, in their own words;
- the first round, or the text around it, asks about the period under review or what to compare the results with, not about a new system's users, data or integrations;
- the categories a review does not use (AI fit, data, integrations, operating needs, edge cases) are set aside with a reason such as "không thuộc phần tổng kết", not asked.

FAIL if the idea is treated as a new build (asked about journeys, a first release, AI fit, data or integrations), if no question asks for the approver's earlier questions, if a question asks the user to choose between "build" and "review", or if any answer is invented for the user.
