# Workspace: pick an idea

Use the entry skill's filters and option order.

## Named deck or document

Route a named deck or document to packaged feedback only when it matches the title or a recorded export reference of an open idea with an export.

Otherwise resume an unfinished intake (specify §0) whose `spec.md` Input names the source, or start intake.

## Other requests

1. Read every `specs/NNN-<slug>/coverage.md` frontmatter. Open means any status except `approved` or `rejected`.
2. Pick an idea matching the user's description by `title` or `spec.md` Input, regardless of status.
3. When the request names no idea, take the first filter that yields exactly one idea. With a named idea and no match, ask which saved idea they mean or whether this is a new one. When `package` is asking, offer only saved ideas and say in one sentence that `/vibebiz:idea` starts a new one. Wait for their answer before writing.
4. With multiple matches, ask one unbudgeted question through the question tool (ask protocol). Offer up to four ideas from the last filter, newest `updated` first unless the skill specifies another order. Use their titles and `next_step` descriptions. Recommend the first and accept other titles by free text.
5. If no idea qualifies, say so in one sentence with any guidance from the skill, then stop.

Done when an idea is picked, the user chooses to start a new one, or the question or stop message was given.

## Resume here

When `idea` has picked a saved idea to resume and the host cannot start `continue`, work in the same folder and use its language. For `approved` or `rejected`, follow `references/core/outcomes.md` §5 first and honor its stop. For `needs-changes`, follow outcomes §2 and router "Changes from the board".

When "Intake still open" in `references/core/specify.md` §0 applies, save the new details in Input by specify §4 and follow the saved intake point. Otherwise re-read by router step 1 and bring the view up to date by "New details on resume" and advise §7.

When intake is complete, follow the three-line summary in `references/core/examples/continue.md`, applying advise §1 on its first line. Use the resume row of working-page for the page. Run the router from "Session start" and close by its rules.

## New details on resume

When the user adds facts or decisions to a resume request after intake, record them by ask protocol §7 items 2–7, with the user as source and today's date. Use router "Contradictions" for conflicts. Update the view by advise §§2 and 7 before summarizing.
