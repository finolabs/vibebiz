# Research and decisions: spec 014

Facts come from reading the repository at `d402b30f`. No model run was made.

## R1. Where the consultant's thinking lives

- **Decision**: a new module `core/advise.md` for judgement; `core/router.md` keeps only the session's mechanics.
- **Why**: the two change for different reasons. Saving, budget and resume already work and are tested.
- **Rejected**: rewriting everything inside the router (it stays the longest module and mixes thinking with bookkeeping); an eighth skill (FR-024).

## R2. Where the current view is saved

- **Decision**: one optional file `advice.md` in the idea folder, with its own history.
- **Why**: a later session must continue the same line of thought (FR-007). Shipped versions do not reject an extra file in the idea folder. Only this repository's own workspace check does, and it is updated.
- **Changed from the spec**: FR-007 first said earlier versions are kept "as decisions". `decisions.md` records what the owner decided, and packaging reads it as such. vibebiz's own changes of mind there could reach the board as business decisions. They stay in `advice.md` instead, and FR-007 now says so.
- **Rejected**: a field in `coverage.md` (its reader takes no multi-line text, and an unreadable file breaks the idea's status); the name `view` (already the working page).

## R3. How a disagreement is saved

- **Decision**: the owner's choice is a normal `answer` entry in `decisions.md` with their reason. vibebiz's advice and its reason stay in `advice.md`.
- **Why**: older versions understand the entry, and packaging never shows `advice.md` text as a disagreement (FR-013).
- **Rejected**: a new decision type, which older versions would not know.

## R4. The 15 categories

- **Decision**: they keep their codes, sections and four statuses. "Not relevant" is `deferred` with a reason that starts with a fixed phrase. Statuses are updated from what is on file, and asked about only at the self-check.
- **Why**: the table of contents, the package check and existing ideas read these values. A fifth status would not count as settled in an older version.
- **Consequence**: vibebiz may now set `deferred` itself, but only with that phrase. A deferral the owner chose keeps their own reason.

## R5. The category order

- **Decision**: remove the order, the ranking and the `frontier` command with its generated table. The `prerequisites`, `filled_by` and `cynefin` fields stay in the file for older versions.
- **Why**: FR-014 and FR-025. Taking a field out of the workspace would be a breaking change for no gain.

## R6. Frameworks

- **Decision**: cards are opened when useful. When a method shapes the content, its id goes in `frameworks` as today, and `framework_reasons` names the records it rests on (for example `D-004, A-002`). The package check accepts either that line or the old `[card: …]` answer.
- **Why**: FR-017 needs a named method to rest on something on file, and the field already exists. Old ideas keep passing.
- **Known limit**: an idea worked on with the new version and then packaged with v0.2.2 can be refused there, because v0.2.2 looks for the old tag. It also reopens categories settled without a card, and refuses a deck whose parts were reordered or left out. Nothing is lost or changed in the idea's files, and upgrading fixes it. An untouched old idea is not affected.
- **Never from memory** stays: a method named in an output needs its card, so its origin is credited correctly.

## R7. Deciding what to ask

- **Decision**: before a question is asked, vibebiz states to itself what each answer would do to the view; a question with no effect is dropped. `advice.md` keeps the open points with that effect, so it can be checked.
- **Fixed parts of round 1**: the result and its measure, and one concrete way the idea could fail, unless already answered. The question on what the approver wants answered is asked only when someone other than the owner approves.
- **Rejected**: a numeric score (impact × uncertainty). The spec's own test, "what would a different answer change", is simpler and a reader can check it.

## R8. The deck

- **Decision**: keep the nine parts of `data.json` and give every idea the `order` and `left_out` that reviews already have.
- **Why**: FR-021 needs the argument to come from the decision. The mechanism and the designed deck already handle another order; the package check accepts one only for a review, so that rule changes.
- **Rejected**: a free list of slides in the data. It would rewrite the package check and the framework map with no visible gain, since the design is already free.

## R9. The record of removed rules

- **Decision**: `specs/010-token-budget/rule-trace.md` gets one new outcome, `superseded`, valid only with a requirement of an approved spec beside it.
- **Why**: its test forbids removing a judgement rule, which is right for shortening text and wrong for an approved change. Without the new outcome the record would have to lie.

## R10. Evals

- **Retired**: the 70 framework-choice cases and the 5 on category order. Two by-name cases and the "no framework name in a question" grader move to the new suite. The four depth cases are reduced to crisis and small test.
- **New suite `evals/advice/`**, 9 cases: wrong problem; sound idea; competing initiatives; contradicting facts; pushback without a fact; pushback with a fact; "làm luôn"; `/vibebiz:package` right after the intake; an idea from v0.2.2 continued.
- **Persona suite**: the card rule and the card trace leave the scorer; the current view, the reason for each question and the single recommendation come in.
- **Cost**: on 13/11/2026, 32 one-message cases cost 10.93 USD (`evals/RESULTS.md`). The new cases take several rounds and will cost more each. The number of runs and a price measured on one case go to Fio before the full run.

## R11. After the first review of pull request 109

- **Round 1** is read from Clarifications, not from `budget_rounds_used`, which every session resets. `package` checks it too, since an owner can start it directly.
- **The plan's round** counts in the question budget, as in v0.2.2. An earlier draft of this change had moved it outside, and no approved rule says so.

## R12. After the second review of pull request 109

- **A shared Drive folder**: `advice.md` is written there only after a complete permission check, repeated immediately before each write, shows a private folder. **Rejected**: one check per run, since the folder can be shared between two rounds; and asking the owner and storing the choice, the first answer to this finding. A stored yes was reused when part of the audience could not be read.
- **Who made `advice.md`** is a record, `advice_file: vibebiz` in `coverage.md`. v0.2.2 reads a file with the extra key: its layout check, package check, table of contents, status and `coverage` command were run on one, and the command kept the key. **Rejected** as the only sign: the title line and sections, which an owner's note made from the template also has. They are checked beside the record before every update, so a note with another layout that the owner put in the file's place between two sessions stays as it is; a note in the exact layout of the generated file cannot be told apart and can still be overwritten.
- **The working page** leaves the view out when `advice.md` is not in use or the page is shared, since either way someone else could read what vibebiz keeps in the chat.
