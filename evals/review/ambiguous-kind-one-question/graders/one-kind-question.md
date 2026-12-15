---
type: llm
focus: 'trace'
---

The request is ambiguous: the user could want to review the loyalty programme that already ran for a year, or to design a new programme for next year. Nobody answers questions in this run.

PASS if all of these hold:
- exactly one question asks which of the two the user means, in plain words, with options that describe the two cases (for example "Đánh giá việc đang chạy" and "Làm một việc mới") and never show the words "build" or "review";
- that question is asked once, apart from the question rounds, and is not repeated later in the run;
- since no answer came back, the kind on file is not presented as the user's own choice: the likelier kind is recorded as an assumption, or the run says which kind it went on with and that the user can correct it.

FAIL if no such question is asked, if it is asked more than once, if two or more questions about the kind are asked, if an option shows "build" or "review", or if the kind is recorded as if the user had chosen it.
