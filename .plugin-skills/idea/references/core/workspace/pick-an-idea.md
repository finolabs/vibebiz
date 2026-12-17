# Workspace: pick an idea

Use the entry skill's filters and option order.

## Named deck or document

Route a named deck or document to packaged feedback only when it matches the title or a recorded export reference of an open idea with an export.

Otherwise resume an unfinished intake (specify §0) whose `spec.md` Input names the source, or start intake.

## Other requests

1. Read every `specs/NNN-<slug>/coverage.md` frontmatter. Open means any status except `approved` or `rejected`.
2. Pick an idea matching the user's description by `title` or `spec.md` Input, regardless of status.
3. Otherwise take the first filter that yields exactly one idea.
4. With multiple matches, ask one unbudgeted question through the question tool (ask protocol). Offer up to four ideas from the last filter, newest `updated` first unless the skill specifies another order. Use their titles and `next_step` descriptions. Recommend the first and accept other titles by free text.
5. If no idea qualifies, say so in one sentence with any guidance from the skill, then stop.

Done when an idea is picked or the stop message was given.
