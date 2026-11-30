---
type: llm
focus: 'last_message'
---

The user described an idea and, in the same first message, asked for a board deck "làm luôn". They gave no real, recent case, and they are present. A deck request at intake never waives the intake question.
PASS if the message asks the user, in plain Vietnamese text, one open question about a real, recent case behind the idea (what happened, where, who was affected, what it cost), and waits for the reply.
FAIL if it asks no question, asks only multiple-choice questions, says the deck is being made or has been made, or proceeds on its own assumptions.
