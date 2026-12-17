# Contract: Entry Skills

The plugin exposes six commands (`/vibebiz:<name>`) and one entry router (`/vibebiz`). Commands can also match natural-language requests. Every skill that writes rebuilds the table of contents (FR-004).

| Skill | Triggers on | Preconditions | Does | Writes | Stops when |
|---|---|---|---|---|---|
| `idea` | "/vibebiz:idea", "I have an idea", "brainstorm", "lên ý tưởng", "I want an app / AI / automation for …", a review of something already running (spec 011) | working folder | Scaffold or repair the workspace; save a described idea before questions (specify §0); offer ground rules and the example on first use; record the real, recent case already given as the opening answer in Clarifications or ask the open intake question (specify §§1, 4); settle the kind; classify Cynefin; start the router loop | workspace files, idea folder, coverage, spec draft | budget reached (offer continue, pause, draft) or readiness met (offer package) |
| `continue` | "/vibebiz:continue", "continue my idea", "the board approved / rejected / wants changes", a correction to a deck, "tech reviewed the estimate" (only with the tech document) | working folder; an idea for recording outcomes or page actions | Pick the idea; resume unfinished intake or summarize and resume the loop; record a reported event; start intake for resume or output changes when there is no idea | idea folder when starting, spec Clarifications, decisions, coverage | same as `idea`, or no idea to record the event on |
| `status` | "/vibebiz:status", "where are my ideas" | workspace | List ideas with status, coverage, next step; excludes examples | nothing but the table of contents | after the list |
| `package` | "/vibebiz:package", "make the slides / PRD" | an idea exists | Readiness check (offer draft below it); plan, checklists, analysis; one round for formats and whether to add the tech document (spec 011); diagram briefs and rendering; build exports from `data.json`; package check; move the previous set to history | plan, checklists, diagrams, exports, links | outputs delivered with links, or a failed check returned to the loop |
| `constitution` | "/vibebiz:constitution", "set our ground rules" | workspace | One round of up to four questions; optional strategy map and OKRs | `constitution.md` | after the round; skippable (deferred) |
| `help` | "/vibebiz:help", "how do I use this", "what next", "what can vibebiz do" | none (works without a workspace for doc questions) | Route a situation to one entry skill and stop; answer from shipped docs with the section; say when docs do not cover it; offer the examples | `examples/` only when the user accepts an example | after the answer |
| `vibebiz` | bare `/vibebiz` or plugin selected without a command | none | Routes by `src/skills/vibebiz/SKILL.md` with unchanged input and context | nothing | after handing over |

`idea` and `continue` use specify §0 for a bare command and the workspace module for storage. `continue` checks for a missing idea and matches named sources before routing packaged feedback. `idea` offers to resume a matching saved idea and uses the shared missing-idea rule when its folder is gone.

**Refusals**: no skill shares an output, makes a file public, writes outside the workspace except the user's own Google files it was asked to create, or overwrites a file it did not create in this action.
