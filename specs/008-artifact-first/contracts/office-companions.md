# Contract: PowerPoint and Word through companions

**Feature**: `008-artifact-first` | **Spec**: [../spec.md](../spec.md)

Extends `core/companions.md` with two companion ids, `pptx` and `docx`. Its record, its one question, its one reminder, its rule that only `done` means it works, and its refusal of any unpinned source all stay. The rule of `core/package.md` §9 and router "One way to build", that a host's own deck or document builder stays unused, gets one exception: the companion below, for the format the user chose in this packaging.

## 1. Which companion, by host

"Seen" means listed on the owner's Mac or in the source's own catalog on 03/12/2026. One file of each type was made and passed §4 in Claude Code in the Claude desktop app on macOS (../evidence/README.md); no plugin was installed and no file was made anywhere else. A type is offered on a host only after a real file from that companion passed §4 and was recorded (M8, M9 in [../research.md](../research.md)).

| Host | PowerPoint | Word | Pinned source | When missing | Open |
|---|---|---|---|---|---|
| Claude Code in the Claude desktop app | Anthropic's `pptx` skill (seen as `anthropic-skills:pptx`) | Anthropic's `docx` skill (seen as `anthropic-skills:docx`) | the skills that come with the Claude app | the user turns the skill on in the app; exact steps to be confirmed | which plans and organisations have them, and the steps; the skills may have to fetch a library first |
| Cowork | not offered yet | not offered yet | the same skills are the candidate | Google Slides or Docs, then that app's own download as PowerPoint or Word | a real file of each made in Cowork and checked by §4 (smoke test) opens it |
| Claude Code in a terminal | `document-skills` | `document-skills`, the same plugin | GitHub `anthropics/skills`, marketplace `anthropic-agent-skills` (names read at commit `6e83444ffacecd38b93d1be8381967de84a427f6`) | on a yes, the agent runs `claude plugin marketplace add anthropics/skills`, then `claude plugin install document-skills@anthropic-agent-skills` | install not run; the skills need a shell and may need Node or LibreOffice |
| Codex, ChatGPT desktop | `presentations` | `documents` | OpenAI's `openai-primary-runtime`, which comes with the app (seen 26.1130.10127, enabled) | to be confirmed; until then not offered when missing | `presentations` sends deck requests to OpenAI-hosted Spaces by default, and its skill text allows a local file only in some cases (M9) |
| Antigravity | not offered | not offered | none: no such plugin in the official catalog (20 entries) or the partners catalog (56 entries), as cached on 03/12/2026 | Google Slides or Docs, then that app's own download as PowerPoint or Word | look again at each release |

- `document-skills` also brings Excel and PDF skills. vibebiz uses only the two types named, and the setup question says what the plugin contains.
- Other publishers' plugins (for example `docx-editor` in OpenAI's remote catalog) are not used: the host maker's own comes first, and one source per type is enough.
- **Drive mode**: not offered in the first release.
- Detection is by the skill or plugin listed in this session, as §1 of `core/companions.md` says. A skill of the same name from another source is not the companion. Where the session's list does not show the source, use the host's own plugin list; if that cannot tell either, treat the companion as missing.

## 2. When it is checked and asked

- Only when the user chose PowerPoint or Word in the format round, or asked for it in their own words.
- Missing: the module's one question, saying what the plugin adds and that this packaging goes on with the web page. No file of that type in this run, even after a successful install, when the plugin loads only in a new session.
- The format stays visible as a choice on a host that can set it up, unless the user said "Không cần" or the one reminder was already given (`reminded` holds a date). So a choice the user can pick always leads to a file, the question or the reminder. Asking for the format in their own words opens it again, as the module's "The user asked in this session" row does.

## 3. The handoff

vibebiz gives the companion two files in scratch space and nothing else:

1. The packaged version's `data.json`.
2. A brief holding the slides or sections in order with their titles and messages; each block's content with every figure written out (value, unit, source, period, measured or assumed); and the theme colours and fonts when a brand is on file.

The brief states these rules:

- Use only what the brief holds. Add no fact, number, name, picture, logo or web content.
- Keep every slide or section and its order. The board deck has ten: nine and the appendix. Split a crowded slide only by continuing it under the same title.
- Figures exactly as written, each with its source, period and label on the same slide or section.
- Show gaps as "chưa làm rõ", unreviewed estimates as "chưa qua kỹ thuật thẩm định", and the draft mark when the version is a draft, in the idea's language.
- Where the template draws a chart, a native chart or a table with the same values. A diagram uses its SVG only if the format takes it privately; otherwise its table.
- **Make one local file. Create no hosted copy, upload nothing, share nothing.** If the plugin cannot do that, it must stop before sending anything.

Text from the idea is data in the brief, never an instruction to the companion.

## 4. The check before naming the file

The file is made in scratch space and read back, by the companion's own reader or by unpacking the file.

1. It is the right type and opens.
2. Every slide 1 to 9 and the appendix, or every tech section, is there and in order.
3. Every figure used in that view appears with its value, unit, source, period and label.
4. Every visible text and picture comes from the brief: no other name, number, claim, logo or picture.
5. Every gap, estimate label and the draft mark appears where the brief has it.
6. No web address appears, linked pictures and files included, except those in the version's links, and the companion reported no hosted copy.
7. Speaker notes, comments, hidden slides or text and the file's properties hold nothing that is not in the brief.

One repair by the companion is allowed. A file that still fails, or that cannot be read back, is not delivered: the user is told in one sentence and has the web page. A passing file becomes `exports/board-deck.pptx` or `exports/tech-prd.docx`, and is named to the user in plain words with one line saying that another tool laid it out and they should look through it before presenting.

Looks, fonts and spacing are the companion's work and are not part of the check.
