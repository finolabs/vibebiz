# vibebiz — project instructions

**The core value** (Fio, 30/11/2026; constitution Principle I). vibebiz turns dry, theory-heavy thinking and document writing into a simple guided interview. Principles, methods and frameworks lead every question; the user only answers questions and gives simple facts and figures, without needing any theory. The package still delivers everything, including what the user did not know they needed. Outcome, critical and design thinking are how it shows: the result and its measure are asked from round 1, every round challenges, and frameworks lead the questions instead of decorating the outputs.

vibebiz is a plugin for Claude Cowork (the primary runtime) and, at parity through each host's own tools, for Claude Code, Codex and Antigravity (Fio, 14/11/2026, constitution 1.4.0). It works as a product owner for founders and business leaders who are not technical, with retail as the first supported industry (Fio, 14/11/2026). A founder or a sales director (in retail: online or offline; fashion, electronics, home appliances and similar) starts from a vague idea about a system, an AI use or an automation; vibebiz interviews them until the idea is clear, challenged and measurable, and packages it as a deck for the board. A detailed requirements document for a tech team is one more form of package, made only when the user chooses it; nothing else names a tech team (Fio, 15/12/2026).

The constitution at `.specify/memory/constitution.md` is the governing law of this repository; this file holds the repository-wide rules and must not contradict it. When the two conflict, raise the conflict and resolve it by amendment instead of picking one.

These rules record the design decisions Fio settled on 12/11/2026. A rule here changes only with Fio's yes. **Where the detail lives**: repository-wide rules are here; the feature design is in `specs/001-idea-to-prd/` (spec appendices A–I for taxonomy, interview protocol, lenses, outputs, diagrams, framework library, fashion pack, workspace, docs and evals; `contracts/` for skills, files and exports; `data-model.md` for fields and states). Change a rule in one place and point to it from the other; when a spec or plan conflicts with this file, raise the conflict instead of picking one.

## Two roles of Spec Kit

- **Development tool.** This repository is developed with Spec Kit 1.4.0 (`.specify/`, `.claude/skills/speckit-*`). Write specs, plans and tasks with it. These files are development tooling and never ship in the plugin.
- **Upstream for the port.** The plugin ports Spec Kit 1.4.0 *content* to Cowork: the spec, plan, checklist and constitution templates, the `clarify` coverage taxonomy, and the specification writing rules. It does not port the mechanics: bash scripts, git branches, hooks, `feature.json`, extensions.
- Pin the port to 1.4.0. `UPSTREAM.md` lists every section taken from upstream and every section that is vibebiz's own. Upgrade only with Fio's yes.
- The snapshot keeps Spec Kit's mandatory headings unchanged in every language, with business sections before them (`contracts/exports.md` "Snapshot").
- Say "compatible with Spec Kit"; never use Spec Kit as vibebiz branding.

## Independence

- vibebiz depends on nothing from `finolabs-vibecode`. vibecode is for development teams. Do not reference, import or reuse its skills (for example `shape`, `fnl-ask`) inside the plugin. The only link to a tech team is the Spec Kit-compatible file format.
- `diagram-design` (cathrynlavery/diagram-design, MIT) is a companion plugin. Never copy it into this repository. vibebiz writes diagram briefs; diagram-design renders them. Brand order (Fio, 02/12/2026): a diagram-design brand profile first, then the company colour recorded in the workspace's ground rules (`constitution`), then vibebiz's default, the Finolabs palette (board view violet, tech view mint; spec 007). No logo. Without diagram-design, exports show a table with a "no diagram" note; do not draw a substitute. PowerPoint and Word come only from the companion plugin or skill named per host in `specs/008-artifact-first/contracts/office-companions.md` (Fio, 03/12/2026): vibebiz checks for it, offers once to set it up, checks the file it makes, and without it makes no such file. No generator code or library for them enters this repository. PDF needs no plugin: the agent prints the finished web view with what the session already has, checks the file and gives it to the user (Fio, 03/12/2026); no PDF library, script or layout engine enters this repository. Template blocks are a separate thing (Fio, 13/11/2026): the export templates may draw fixed-layout infographic blocks (charts, metric tiles, KPI tree, customer journey, Gantt, gauge, source matrix) from `exports/data.json`, because their layout is fixed and every value comes from the data. A free-form diagram is never drawn by vibebiz itself.

## Plugin shape

- Plugin name `vibebiz`, skills-only. **Exactly six skills**, the entry points, with sources written as `src/skills/*/SKILL.md` and never as legacy `commands/`: `idea`, `continue`, `status`, `package`, `constitution`, `help` (Fio, 12/11/2026). Everything else (router, ask protocol, clarify, specify, the four lenses, plan, checklist, analyze, package, workspace, export guidelines, writing rules, anti-sycophancy) is a **module** in `core/`, never a skill (`contracts/modules.md`).
- The build (`scripts/build_plugin.py`) copies `core/`, `templates/` and `packs/` into each skill's `references/` (and `docs/` and `examples/` into `help`'s) and writes the built skills to `.plugin-skills/`, which is tracked and never edited by hand. All three manifests (`.claude-plugin/`, `.codex-plugin/`, `.antigravity-plugin/`) point `skills` at `./.plugin-skills/`, and the root has no `skills/` folder; the Cowork archive `dist/vibebiz.plugin` holds the same tree (`specs/003-multi-host/contracts/install-layout.md`). Regenerate `.plugin-skills/` after every source change. A `SKILL.md` refers only to files inside its own folder. Keep `SKILL.md` bodies under 3,000 words.
- Write and edit every `SKILL.md`, `core/` module and framework card with the `writing-for-agents` skill (Fio, 13/11/2026): the description is a context pointer, steps end on completion criteria, detail moves into references, and no-ops and duplicates are pruned.
- On Claude Code, Codex and Antigravity vibebiz offers the folder and Drive workspaces, Google Slides and Docs, and the views in the host's preview through that host's own tools, choosing each path by the tools present (`specs/003-multi-host/contracts/host-capabilities.md`).
- Installed plugins also load in claude.ai chat and in Cowork on the web or a phone, which have no local folder. Every entry skill picks its storage first: a local folder, then Google Drive through the host's Drive tools or skills, otherwise it writes nothing and names both ways forward (`core/workspace.md` §1).
- Questions follow the interview protocol (spec Appendix B) through the host's question tool (Cowork's `AskUserQuestion`, or its equivalent on another supported host): never add "None" or "Other" (the tool has Skip and free text), a skip leaves the category unchanged, and with nobody to answer (defined only in `core/ask-protocol.md` §10) proceed on recorded assumptions without inventing answers. A person present is never "nobody": "làm luôn" or a request for slides waives neither the intake question nor the floor round before an export (`core/package.md` §2).
- First-release content: `packs/retail-fashion`, `packs/ai-patterns-retail`, and the framework library in `packs/frameworks/` (spec 004); a card is applied only while its category is open and not already filled by a card. At `complicated` and `complex` depth a lens category, and C at every depth, becomes `clear` only through a card whose question the user answered, traced with `[card: <id>]` in Clarifications (`core/router.md` "Who fills what", `core/ask-protocol.md` §7).

## Workspace and outputs

- The user workspace is a public contract (`specs/001-idea-to-prd/contracts/workspace-files.md`): fixed English names, slug from the idea title without diacritics, `idea` never overwrites and repairs only missing pieces, the table of contents is rebuilt after every write. An idea's `view/` folder is optional, derived from the idea's files and never read as facts; adding an optional part like it is compatible: PATCH in `0.y.z`, MINOR from 1.0 (Fio, 03/12/2026).
- Drive mode keeps the same layout in a Drive folder the user chooses, with the differences listed in `specs/002-drive-workspace/contracts/drive-workspace.md`: `index.json` instead of `index.html`, and the board and tech views as private Artifacts or, at the user's choice, private Google Slides and Docs; `board-deck.html`, `tech-prd.html` and the `view/` folder are never written to Drive. vibebiz never shares or changes the visibility of a Drive file. Drive mode works on every host whose session has Google Drive tools or skills: Cowork's and Claude's connector, OpenAI's Google Drive plugin in Codex, Antigravity's official `gdrive` plugin; Slides and Docs likewise come from the host's own Google tools or skills (`specs/003-multi-host/contracts/host-capabilities.md`).
- Artifact first (Fio, 03/12/2026): each idea has one working page, made after intake and updated after every round, labelled as a page in progress; it is not an export and changes nothing in `exports/`, `status` or `latest_export`. The output format is asked only when the user asks to package. Views per host: a private Artifact where the session has tools that publish one (recognised by what they do, not by one tool name); otherwise the page file in the idea's folder, shown in the host's in-app browser or panel where that was measured (`specs/008-artifact-first/research.md`), else opened in a browser. In Drive mode without those tools, the working page becomes a short recap in the chat, and Google Slides and Docs are the way to see the packaged views.
- Plan with what you have (Fio, 28/11/2026): an idea is never complete at one moment, so missing information alone never blocks finishing it. What the user can decide is asked; what only someone else can supply is packaged as an open question with its owner and filled in later through `continue` (router "Readiness").
- All packaged outputs render from `exports/data.json` into fixed layouts built from shared parts, and a page carries only the parts its data needs; the working page uses the same parts and block shapes; packaging adds no facts, shows gaps as "not yet clarified", keeps numbers identical across views with source, period and label, and, only when the package includes the tech view, labels estimates "not tech-reviewed" until reviewed; without it the sources page names every assumed or projected figure (Fio, 15/12/2026).
- Privacy, on every host: Artifacts are published private, the working page included, and the user is told so once at its first publication; a working page the user shared stops updating until they say to go on. vibebiz never shares an output and never makes an image or file public to insert it into Slides or Docs (a table plus the Artifact link instead).
- Outputs and questions use the language the user communicates in, Vietnamese by default.

## Template design work

For work on the export templates (`src/templates/exports/`) and their mocks and reviews, load each design skill that is installed at its step, not once at the start (advisory, agent judgment):

- Direction, composition and type: `frontend-design` before redesigning a part or a composition.
- Charts, meters, KPI tiles and series colours: `dataviz` before the first line of chart code; run its palette validator on the whole affected palette, not pair by pair.
- Critique of a rendered part: `design:design-critique`, with `design:accessibility-review` for contrast and reading order, both read-only on local renders: no tickets, tracker or other connector writes unless Fio asks.
- Template tells: `hallmark`'s `sloplint` on local files only, never with `--render` or `--url` (both launch Chrome), keeping its rules on uppercase tracked labels, colour literals outside tokens, svg without aria, side stripes, tabular figures, balanced wrapping and pills on non-controls. Its themes, photos and hero flow do not apply.
- Before merge: `ui-review-gate` beside the code and security reviews. It posts one review comment on this repository's own pull request, marker on the first line, report and receipt below, as `review-gate` sets out; a required review authorizes no other external write.

These skills are development tools: none is named, copied or required in `src/` or the built plugin (see Independence). Where a skill's defaults clash with this repository, the repository wins: the Finolabs palette in `shared.css`, fixed layouts filled only from `exports/data.json`, and no logo, outside brand, photo or free-form diagram in the committed templates and mocks; a user's brand at runtime still follows the brand order under Independence.

## Language and naming

- Repository structure, file and folder names, and the instruction prompts in `SKILL.md`, modules and templates are in English.
- Text for users (questions, outputs, `docs/` content, `README.vi.md`) is in the user's language, Vietnamese by default, written for people who are not technical. Edit Vietnamese prose for natural wording before release.
- `README.md` is in English; `README.vi.md` is in Vietnamese with the same sections and the same license and install tables.

## Licensing and content hygiene

- Source-available, not open source: PolyForm Noncommercial 1.0.0 for the public code plus a commercial license (`COMMERCIAL-LICENSE.md`). Never call vibebiz "open source". Qualifying small businesses (< 100 individuals and < US$1,000,000 annual revenue/funding, including affiliates) have an automatic Standing Free Grant for strictly internal use; larger businesses, and any business using vibebiz for client services, commercial product packaging, redistribution or competing products, need a written commercial license (a free written grant still states the business, term, scope and update rights).
- Copyright holder is Fioenix for now. Before Finolabs sells a license, Fioenix needs a written assignment or license to Finolabs.
- Contributions require the CLA (`CLA.md`).
- Keep the MIT notices of Spec Kit and `grilling` in `THIRD_PARTY_LICENSES.md`.
- Framework cards and packs describe third-party frameworks (for example Strategyzer's canvases, which are CC BY-SA) in vibebiz's own words and credit their origin; never copy their text, layout or artwork verbatim.
- The repository goes public with v0.1.0; Fio decided on 13/11/2026 that the license, the commercial terms and the CLA ship without a lawyer's review.
- No internal data in the repository: no real people, companies, customers or figures, and no organization's constitution or brand, except vibebiz's own default palette from the Finolabs design system in `src/templates/exports/shared.css`, with its source line (constitution Principle VII). A user's brand stays in their workspace. Examples, packs and eval fixtures are fictional or built from public knowledge.
- `PRIVACY.md` states that business data stays in the user's workspace and Google Drive and that the plugin sends it nowhere else. TypeSafe/Jev is used only in developer evals, never at runtime.

## Release review

Before cutting a version, review everything that describes the product (README pair, `docs/` and its diagrams, `help`'s situation map, the fictional example) against what ships; every entry skill appears in `help`'s map and `docs/commands.md` and nothing else does; the example passes the package check and the Spec Kit compatibility check; the eval suites (spec Appendix I) and the Cowork smoke test (`quickstart.md`) pass.

## Platform findings and open checks

Findings from documentation and web sources on 12/11/2026, not yet run in Cowork:

- Cowork runs a Linux VM with Bash, Python 3.10 and pip behind a network allowlist that admins can turn off; scripts stay optional (constitution Principle V).
- Cowork's question tool is `AskUserQuestion` with a Skip button; the 1–4 questions and 2–4 options limits are documented for Claude Code only.
- Headless `claude -p` and `claude plugin eval` cannot answer `AskUserQuestion`; put answers in the eval prompt. The simulated-persona suite uses an Agent SDK harness that answers through `canUseTool`.
- diagram-design's PNG export needs Playwright and a Chromium download that Cowork's allowlist blocks; SVG needs no script. Google Slides and Docs accept only PNG, JPEG or GIF from a public URL.
- Cowork's Google Docs and Slides connectors write text, tables and layout directly (Fio, 12/11/2026).
- Spec Kit 1.4.0 templates match 1.0.5; `clarify` changed only its Deferred rule. 1.4.0 adds template presets, a later option for a vibebiz preset on the tech side.

Verify at the first Cowork smoke test: the question tool's limits in Cowork, private image insertion in Slides and Docs, updating an Artifact in place, resolving files across skill folders, and installing from a private repository.
