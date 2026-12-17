# Writing rules: vague terms

**When** writing or recording a requirement, an outcome, a success criterion, an acceptance scenario or a claim in a board or tech output (`references/core/writing-rules.md` §3).

A vague term is a quality word with no number or test behind it. When one appears in an answer, an outcome, a requirement or a draft sentence, stop before recording it as a requirement and ask for a measurable value.

| Vietnamese | English | Ask for |
|---|---|---|
| thời gian thực, realtime | real-time | the longest acceptable delay, in seconds or minutes, and for which action |
| nhanh, mau, tức thì | fast, quick, instant | the time limit and what is being timed ("khách nhận tin trong tối đa bao lâu?") |
| thông minh, tự học | smart, intelligent | the concrete behavior expected and what would count as a wrong decision |
| tiện, tiện lợi, dễ dùng, thân thiện | convenient, easy, user-friendly | the number of steps or minutes, or a task a new staff member must finish alone |
| tốt, hiệu quả, tối ưu, cải thiện, nâng cao | good, effective, optimize, improve, better | the metric, today's value, the target and the date |
| nhiều, ít, đông, lớn, nhỏ | many, few, big, small, a lot | the actual count or range, per day, store or month |
| sớm, kịp thời, sắp | soon, timely, shortly | a date or a time limit |
| chính xác, đáng tin cậy, ổn định | accurate, reliable, stable | the allowed error rate or downtime, and who measures it |
| cá nhân hóa | personalized | which facts about the customer change what they see, and how |
| mượt, liền mạch, hiện đại, linh hoạt | seamless, modern, flexible, scalable | the situation that must work without a break, or what must be changeable by whom |
| an toàn, bảo mật | secure | which data, against whom, and which rule or law applies |

The list shows the common cases, not every one. Treat any similar word the same way: if two people could read it with different numbers in mind, it is vague.

**What to do when one appears**

1. Say in plain words why you are asking ("Em cần một con số để ban lãnh đạo kiểm tra được: 'nhanh' là bao lâu?"). Do not lecture.
2. Ask through the ask-protocol module: a multiple-choice question with realistic values as options, the recommended one first, when you can offer sensible ranges (for example "trong 1 phút / trong 15 phút / trong 1 giờ"); a value for the future follows the ask protocol's rule 10, and a value describing today follows its rule 5; plain text when the user must supply their own number.
3. When the user gives a value, record the requirement with the value, its unit, its source and whether it is measured or assumed.
4. When the user skips, says they do not know, or nobody can answer: do not record the sentence as a requirement and do not choose a number yourself. Add an open question naming the term and the thing it describes, and mark the category `partial`.
5. Keep the user's original words where they describe the problem (the Problem & Why section may quote "khách phàn nàn giao chậm" as their words). The rule applies to requirements, outcomes, success criteria, acceptance scenarios and any claim in a board or tech output.
6. Do not use these words yourself in outputs, except inside a quote marked as the user's words. Write "gửi trong 5 phút", not "gửi nhanh".
