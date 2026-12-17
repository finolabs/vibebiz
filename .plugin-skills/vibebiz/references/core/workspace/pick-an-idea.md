# Workspace: pick an idea

**When** an entry skill must pick one idea for the user's intent. The skill gives the intent's filters, in order, and the order of its options.

1. Read the frontmatter of every `specs/NNN-<slug>/coverage.md`. An idea is open unless its `status` is `approved` or `rejected`.
2. If the user named or described an idea, take the one whose `title` or `spec.md` `Input` line matches it, whatever its status.
3. Otherwise apply the skill's filters in order: the first filter that leaves exactly one idea picks it, without asking.
4. Otherwise ask one question through the question tool (ask protocol; it does not count toward the question budget): one option per idea the last filter leaves, in the skill's order (most recently `updated` first unless the skill says otherwise), labelled with its title and described by its `next_step`. Recommend the first. With more than four, offer the first four; the free-text box takes any other title.
5. If no idea qualifies, say so in one sentence and stop; the skill names what to add to that sentence.

Done when one idea is picked, or the user was told in one sentence that none qualifies.
