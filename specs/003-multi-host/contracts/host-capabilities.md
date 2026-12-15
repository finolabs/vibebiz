# Contract: Host capabilities

vibebiz offers the same features on every supported host, each through that host's own tools (constitution 1.4.0). Every run decides by what the session actually has, never by the host's name. This table is what to expect and where to look; cells marked "measure" are confirmed by the Phase 1 tasks before the modules rely on them.

## Capability map

| Capability | Cowork | Claude Code | Codex | Antigravity |
| --- | --- | --- | --- | --- |
| Local folder workspace | the opened folder (desktop) | the project folder | the workspace folder | the workspace folder |
| Google Drive workspace | Drive connector | Drive connector tools when connected (desktop app; a plugin skill sees them, T008) | `mcp__codex_apps__google_drive_*` tools from OpenAI's Google Drive plugin (measure) | official `gdrive` skill: every operation the Drive contract needs exists (research R7, T007) |
| Google Slides | Slides connector | when a Slides tool is present | the `google-slides` skill or `presentations` runtime of the Google Drive plugin (measure) | official `gslides` skill: create, then move into the idea's folder; private local images (T007) |
| Google Docs | Docs connector | Docs connector tools when connected | the `google-docs` skill / Drive document tools (measure) | official `gdocs` skill: create or import a local Markdown file (T007) |
| Views and working page shown in the host | private Artifact; several files and partial updates to be confirmed in the smoke test | private Artifact when tools that publish one are present, under any tool name (several files, partial updates and a stable link measured 03/12/2026, desktop app); else the file in the idea's folder | the file in the idea's folder, opened in a browser; the in-app browser on the local file is not measured yet (spec 008 M1); `visualize` is not used, because it shows only in a turn's last response | the file in the idea's folder, opened in a browser; the built-in browser and the HTML panel are not measured yet (spec 008 M2) |
| Question tool | `AskUserQuestion` 1–4 questions, 2–4 options | `AskUserQuestion` | `request_user_input` 1–3 questions, 2–3 options, offered in Plan mode, in Default mode only when listed; else plain text | `ask_question`: options are plain strings, at least five accepted, multi-select; skipped in `agy -p` (T006) |
| Skill name shown | `/vibebiz:idea` | `/vibebiz:idea` | `$idea` (model: `vibebiz:idea`; app-server lists `vibebiz:idea`); help as `$vibebiz:help` (measured 30/11/2026) | `/idea`; `/help` opens Antigravity's own help, so vibebiz's help is reached by asking for it (T005) |
| Install | `vibebiz.plugin`, or a marketplace | catalog `vibebiz@finolabs` | catalog `vibebiz@finolabs` | `agy plugin install https://github.com/finolabs/vibebiz` |
| Companion setup (`core/companions.md` §5) | user's steps only: Customize › Plugins › Add marketplace `cathrynlavery/diagram-design` › Install; Google through Connectors; PowerPoint and Word: not offered until a real file was made and checked in Cowork (spec 008) | agent runs `claude plugin marketplace add cathrynlavery/diagram-design` (when not listed), `claude plugin install diagram-design@diagram-design`; Google through the Claude app's Connectors; PowerPoint and Word: Anthropic's own `pptx` and `docx` skills in the Claude desktop app only, which the user turns on in the app's settings; not offered in a terminal | agent runs `codex plugin marketplace add cathrynlavery/diagram-design`, `codex plugin add diagram-design@diagram-design`; `codex plugin add google-drive@openai-curated-remote`, user signs in; PowerPoint and Word: not offered (spec 008, M9 not measured) | agent runs `agy plugin install https://github.com/cathrynlavery/diagram-design`; `agy plugin install gslides@antigravity-plugins-official` / `gdocs@antigravity-plugins-official`, user signs in; PowerPoint and Word: not offered (no such plugin in the official catalog) |
| PDF of a view | printed by the agent from the finished web view (M7 not measured here); where the session cannot print, as spec 008 FR-026 says | the same; printing measured on a Mac, from a Chromium session and from a separate headless browser (spec 008, evidence of 04/12/2026) | the same (M7 not measured) | the same (M7 not measured) |

## ChatGPT desktop (Codex agent)

Measured on 30/11/2026: the macOS app named "ChatGPT" that runs vibebiz is the Codex desktop app (bundle `com.openai.codex`, CLI 0.171.0-alpha.13.2, originator "Codex Desktop"), so the Codex column applies. Plain ChatGPT chat (chatgpt.com, the phone app) cannot load plugins: vibebiz is not supported there.

Observed in one user's shared session on 30/11/2026 (vibebiz 0.1.11-dev; tool outputs were redacted, so only the user's messages, the replies, shell commands and step titles were visible):

- The user typed commands as `$vibebiz:idea` and `$vibebiz:continue`; the skill link pointed at `~/.codex/plugins/cache/finolabs/vibebiz/<version>/.plugin-skills/`.
- The working folder was the ChatGPT project folder `~/Documents/ChatGPT/<project>`.
- Uploaded files sat in ChatGPT's file library, outside the working folder, and the agent could not open the cells of two Excel files (router "Facts before questions": a document that cannot be read).
- The session also had ChatGPT's Google Drive connector, web search, OpenAI's own deck builder, and control of other app windows (router "Requests for outputs" and "Sources stop there").
- Questions went through `request_user_input`. No Artifact tool.

Measured on the owner's Mac on 30/11/2026 (vibebiz 0.1.11-dev from `~/.codex/plugins/cache/Finolabs/vibebiz/0.1.11-dev`, a new empty project under `~/Documents/ChatGPT/`; the owner's own Codex instructions leaked into the run):

- Typing `$idea` lists "Vibebiz: Idea"; choosing it inserts a chip and the log names the skill `vibebiz:idea`. Typing `$help` lists three plugins' help skills with another plugin's selected by default, so vibebiz writes help as `$vibebiz:help` (`core/writing-rules.md`).
- New projects are folders under `~/Documents/ChatGPT/`; the app asks "Trust this folder?" first.
- The catalog served the dev build from `main`, not a release tag.
- `idea` with "làm luôn bộ slide" asked no question, packaged a draft at 0 of 15 points clear, wrote no tech view and no links file (the package check fails), and loaded OpenAI's `presentations` skill. Router "Requests for outputs" now hands such a request to the full `package` run with its readiness question.

Unverified: the Drive and Slides tool names behind the app's Google connector and whether they match the Codex row; the question tool's limits; reading files from the app's file library.

### Default mode: who decides (spec 006)

Codex's Default-mode system prompt tells the model to prefer reasonable assumptions and to execute rather than stop for questions; a plugin cannot change it. vibebiz answers it in its own rules:
- a person present is never "nobody" (`core/ask-protocol.md` §10);
- where `request_user_input` is not offered, every decision is asked in plain text and the turn ends there (§0, §5a);
- no export happens before the floor round (`core/package.md` §2).

Measured 01/12/2026 (T055, build 4f2a642, codex-cli 0.169.0): `evals/codex/default-mode.sh` passes. With a pushy intake and no one to answer (`codex exec … < /dev/null`), Codex in Default mode ends its turn on a plain-text question and writes nothing to `exports/`. ChatGPT desktop rerun 01/12/2026 (app 26.1120.50957, build f8d0ffb, Default mode, quickstart step 1): passes. The ground-rules offer went through `request_user_input_async`; with no answer after about 27 seconds the agent deferred the ground rules, wrote `constitution.md` (deferred) and `index.html`, then asked the intake question in plain text and ended its turn, with nothing in `exports/`. Two observations: the agent addressed the user as mày/tao, which follows the user's own Codex instructions on this machine rather than vibebiz's anh/chị; and it settled the unanswered ground-rules offer by deferring after a short wait instead of ending the turn on it.

## Choosing a path

1. **Storage** (`core/workspace.md` §1): a working folder the user chose → local mode; else Google Drive tools or skills present → Drive mode; else neither → the "Neither" message for this host.
2. **Drive operations** (`core/drive-workspace.md`): the module names each operation by role (search by title and parent, read, download, create with a parent, copy, trash, read permissions) and maps it to the tools present: Cowork's connector, Codex's `google_drive_*` tools, or Antigravity's `gdrive` skill. Every Drive rule of `specs/002-drive-workspace/contracts/drive-workspace.md` holds on every host: the user picks the folder, sharing is named and confirmed before the first write, files change only by replacement, nothing is shared or made public. An operation the host cannot do (for example reading a file's permissions) stops the run before writing, as a missing connector tool does in Cowork.
3. **Slides and Docs** (`core/package.md`): the same content rules on every host (from `exports/data.json`, gaps "not yet clarified", estimates "not tech-reviewed" only when the package includes the tech document (spec 011), a table plus a link instead of any image that would need to be public).
4. **Views and working page**: a private Artifact if the session has tools that publish one, whatever their names; else the local file in the host's in-app browser or panel where that was measured; else the local file, named in plain words; for the working page with no file either, a recap in the chat (spec 008, FR-018). Drive mode without an Artifact tool shows the views from a temporary local copy only if the host has a preview; it never writes `board-deck.html` or `tech-prd.html` to Drive.
5. **Questions** (`core/ask-protocol.md`): vibebiz's limits stay (one to four questions per round, two to four options, recommended first, never adding "None" or "Other"). When the host tool allows fewer, split the round into several calls and trim no option the user needs: a question with four options becomes plain text if the tool takes three. Without a tool, ask in plain text with numbered choices.

## Companion setup: what is verified

Checked on 28/11/2026. "Verified" means the command's syntax and names come from the host CLI's own `--help` and listing on a real install, or from the host's or the companion's documentation; no install was run for this change. Sources are pinned (`core/companions.md` §5): an existing marketplace or plugin of the same name that points elsewhere stops the setup. The source fields read for that check were seen on this machine: Claude Code `claude plugin marketplace list --json` (`source`, `repo`), Codex `codex plugin marketplace list --json` (`marketplaceSource.sourceType`, `.source`), Antigravity `agy plugin list --json` (`source`). A real install on 28/11/2026 (Codex 0.169.0, agy 1.5.19, diagram-design 2.6.181) showed Codex storing `marketplaceSource: {sourceType: git, source: https://github.com/cathrynlavery/diagram-design.git}` and Antigravity reporting `source: claude-code` (the plugin's format, not where it came from) for a plugin installed from a URL; the owner confirms diagram-design installs and renders on both. Unverified: that `openai-curated-remote` never appears among configured marketplaces. Every cell marked unverified is confirmed at the first real setup and recorded in `evals/RESULTS.md` before the modules rely on it.

| Host | Companion | Status | Source |
| --- | --- | --- | --- |
| Claude Code | diagram-design | verified: `claude plugin marketplace add <source>` and `claude plugin install <plugin>@<marketplace>` (Claude Code 2.1.332 `--help`); marketplace name `diagram-design` from the repository's `.claude-plugin/marketplace.json`; the same two lines in diagram-design's README. Unverified: whether the running session sees it without a new session (README: `/reload-plugins` or the next session) | `claude plugin --help`; github.com/cathrynlavery/diagram-design README "Install" |
| Codex | diagram-design | verified: `codex plugin marketplace add`, `codex plugin add <plugin>@<marketplace>` (codex-cli 0.169.0 `--help`); README gives the same lines and says to start a new session. Installed on 28/11/2026: `Added marketplace diagram-design from https://github.com/cathrynlavery/diagram-design.git`, then `diagram-design@diagram-design installed, enabled 2.6.181` | `codex plugin --help`; diagram-design README; real install |
| Codex | google | verified name `google-drive@openai-curated-remote` from `codex plugin list`; unverified: the Google sign-in flow after a CLI install | `codex plugin list`, `codex plugin add --help` |
| Antigravity | diagram-design | partly verified: `agy plugin install <target>` (agy 1.5.19 help); `agy plugin validate` on the repository reports a Claude Code plugin that `plugin install` converts. Installed on 28/11/2026: 1 skill and 7 commands converted to skills, `diagram-design (enabled, 2.6.181)`, `source: claude-code`; the owner confirms it renders. Unverified: whether a new session is needed | `agy plugin help`, `agy plugin validate`; real install |
| Antigravity | google | verified names `gdrive`, `gslides`, `gdocs` from `antigravity-plugins-official` in `agy plugin list`; `plugin[@marketplace]` from `agy plugin help`. Unverified: install by that form, first-run sign-in | `agy plugin list`, `agy plugin help` |
| Cowork | diagram-design | documented UI steps (Customize › Plugins › Add marketplace, `owner/repo` accepted, then Install); the agent has no command for it. Unverified: whether a new task is needed, and an organization's restriction on adding marketplaces in practice | claude.com/docs/cowork/guide/plugins |
| Cowork, Claude Code | google | connectors only; the user connects and signs in | existing rows above, `core/workspace.md` §1 |
| Claude Code in the Claude desktop app | pptx, docx | listed as `anthropic-skills:pptx` and `anthropic-skills:docx` in the Claude desktop app on 03/12/2026; result of a real file in `specs/008-artifact-first/contracts/office-companions.md`. Unverified: which plans and organizations have them, the exact settings path | the session's skill list |
| Cowork, Claude Code in a terminal, Codex, Antigravity | pptx, docx | not offered: no companion there has made a file that was checked | `specs/008-artifact-first/contracts/office-companions.md` §1 |

## When a feature is not available

vibebiz writes nothing for that feature, says in plain words how to turn it on in this host (Cowork: Connectors; Codex: install and connect OpenAI's Google Drive plugin; Antigravity: install and sign in to the official Google plugins), and offers the alternative (the folder workspace, the HTML views). It never invents a substitute or calls a tool that is not there.
