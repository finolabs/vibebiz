<!--
Sync Impact Report
Version change: 2.0.0 → 2.0.1 (PATCH)
Modified sections: Development Workflow and Quality Gates: the development tool is Spec Kit 1.5.1
(was 1.4.0). The port in Principle III stays pinned to 1.4.0.
Added sections: none
Removed sections: none
Version level: PATCH, a version statement; no rule changes. Fio's approval of this amendment is
recorded in pull request 99 before it merges.
Follow-up: CLAUDE.md, UPSTREAM.md and CONTRIBUTING.md in the same pull request.
Earlier on 30/12/2026, 1.11.0 → 2.0.0 (MAJOR):
Modified sections: Principle I, redefined and renamed: "Guided Interview, Not Theory" becomes "A
Strategist at the Owner's Side" (the right question, a view tested against evidence, one
recommendation, frameworks as tools). Principle IV: vibebiz weighs "do nothing" and "fix the
process", no longer the `challenge` lens alone, and is willing to recommend either.
Added sections: none
Removed sections: none
Version level: MAJOR, because Principle I is redefined. Approved by Fio on 30/12/2026 ("Duyệt, làm
tiếp"; `specs/014-strategy-consultant/amendments.md`).
Follow-up: CLAUDE.md in the same change; `core/`, the packs, the templates, the checks, the evals
and the docs through `specs/014-strategy-consultant/tasks.md`, in the same pull request.
Earlier on 17/12/2026, 1.10.0 → 1.11.0 (MINOR):
Modified sections: Principle V: without diagram-design, a designed deck or document draws the
diagrams its content needs, and a Google version shows a table. Principle VII: the Finolabs
palette stays in the working page's template and in sample outputs of fictional ideas only.
Principle II: the audience is named as business owners, founders and directors (was founders and
business leaders); no rule changes.
Added sections: none
Removed sections: none
Version level: MINOR, materially changed guidance. Approved by Fio on 16/12/2026 ("Đồng ý",
"Duyệt"; `specs/013-designed-documents/amendments.md`); the audience wording on 17/12/2026
("Đổi đi"), in the same unreleased version.
Follow-up: CLAUDE.md, `core/`, the templates and the docs through
`specs/013-designed-documents/tasks.md`, in the same pull request.
Earlier on 17/12/2026, 1.9.0 → 1.10.0 (MINOR):
Modified sections: Runtime and Distribution Constraints: six commands and a seventh entry
skill that routes a bare plugin call using the request and the conversation.
Added sections: none
Removed sections: none
Version level: MINOR, materially expanded runtime guidance. Approved by Fio on 17/12/2026.
Follow-up: CLAUDE.md, the entry and install contracts, build, checks, help, docs and evals.
Earlier on 15/12/2026, 1.8.1 → 1.9.0 (MINOR):
Modified sections: Principle IV: four figure labels, a projection names its basis, the "not
tech-reviewed" label applies only with the tech view, and no output claims a review that did not
happen. Runtime and Distribution Constraints: the board view is the default export and the tech
view is made only when the user chooses it.
Added sections: none
Removed sections: none
Version level: MINOR, materially expanded guidance. Approved by Fio on 15/12/2026 ("Duyệt";
`specs/011-review-decks/plan.md` "Amendment").
Follow-up: CLAUDE.md in the same change; `core/`, the templates, the package check and the docs
through `specs/011-review-decks/tasks.md`, in the same pull request.
Earlier on 11/12/2026, 1.8.0 → 1.8.1 (PATCH):
Modified sections: Principle V: an optional shipped script may run steps that need no judgement,
with a no-shell path for every step.
Added sections: none
Removed sections: none
Version level: PATCH, a clarification of how "MUST NOT require scripts" applies. Approved by Fio
on 11/12/2026 ("Ship pack.py"; spec 009 research R2).
Follow-up: `core/package.md` §7 and spec 009 `pack.py`, in the same pull request.
Earlier on 03/12/2026, 1.7.0 → 1.8.0 (MINOR):
Modified sections: Principle V: PowerPoint and Word only through a companion, no generator. Runtime
and Distribution Constraints: those two formats, and the PDF the agent prints from the web view.
Added sections: none
Removed sections: none
Version level: MINOR, materially expanded guidance. Approved by Fio on 03/12/2026 (spec 008,
`specs/008-artifact-first/amendments.md` C2, C3 second part).
Follow-up: CLAUDE.md "Independence", PRIVACY.md, the contracts of specs 001 and 003,
`core/companions.md` and `core/package.md`, in the same change.
Earlier on 03/12/2026, 1.6.0 → 1.7.0 (MINOR):
Modified sections: Principle II: the working page is a labelled view and needs no floor round.
Runtime and Distribution Constraints: the working page as a private Artifact or the host's nearest
equivalent, and the output format asked only at packaging; what counts as a breaking change of the
local layout and how an optional addition is versioned; where business data is hosted.
Added sections: none
Removed sections: none
Version level: MINOR, materially expanded guidance. Approved by Fio on 03/12/2026 (spec 008,
`specs/008-artifact-first/amendments.md` C1, C3 first part, C4, C5 without the Codex Site).
Follow-up: CLAUDE.md "Workspace and outputs", PRIVACY.md, the changelog header, the contracts of
specs 001, 002 and 003, and `core/working-page.md`, in the same change.
Earlier on 02/12/2026, 1.5.0 → 1.6.0 (MINOR):
Modified sections: Principle VII: the export templates may carry the Finolabs palette as vibebiz's
own default identity, with a source line; a user's brand comes from their workspace or a companion
at run time and never enters the repository.
Added sections: none
Removed sections: none
Version level: MINOR, because the exception widens what the repository may contain (materially
expanded guidance), not a clarification. Direction approved by Fio on 02/12/2026 (spec 007
Settled Decisions); the wording is reviewed in the spec 007 pull request.
Follow-up: CLAUDE.md "Independence" and "Licensing and content hygiene", core/export-guidelines.md
§4 (brand order: diagram-design profile, then the ground-rules brand, then the Finolabs default).
Earlier on 01/12/2026, 1.4.1 → 1.5.0 (MINOR):
Added sections: Principle I, Guided Interview, Not Theory: the core value, with outcome,
critical and design thinking as its three expressions. Principles I to VII become II to VIII.
Modified sections: Principle II (was I): the draft clause; a session that reaches its budget
still offers continue, pause or draft, but no export happens while a person is present until the
floor round is asked, and an all-skipped floor round pauses instead of exporting. Principle IV
(was III): no praise and a concrete failure reason in every round and summary, whichever module
wrote it (was the `challenge` lens only).
Removed sections: none
Version level: MINOR per research R-01 of spec 006 (a new principle; the draft clause keeps its
purpose and its draft path for unattended runs). Fio approved 1.5.0 as MINOR on 01/12/2026.
Content settled by Fio on 30/11/2026 (spec 006 Settled Decisions).
Follow-up: CLAUDE.md opens with the core value and points at `core/ask-protocol.md` §10 and the
card rule (spec 006 T049); README pair, docs and help follow in T051. Principle numbers renumbered
in CLAUDE.md and `templates/idea/spec.md`; specs 001 to 006 keep the numbering of their time.
Earlier on 14/11/2026, 1.4.0 → 1.4.1 (PATCH):
Modified sections: Principle I: the audience is founders and business leaders who are not
technical, with retail as the first supported industry (was retail business leaders). No rule
changes. Fio approved on 14/11/2026; README pair and manifests changed the same day (156dc27).
Earlier on 14/11/2026, 1.3.0 → 1.4.0 (MINOR):
Modified sections: Principle IV and Runtime and Distribution Constraints: Claude Code, Codex and
Antigravity move from local folder mode only to parity with Cowork through each host's own tools
(Drive workspace, Google Slides and Docs, the host's preview); vibebiz picks each path by the
tools present; a host integration that runs its own tools is the user's connector.
Earlier on 14/11/2026, 1.2.1 → 1.3.0 (MINOR): Principle I (the host's question tool), IV (other
hosts supported), V (a recorded install and run on every other supported host), Runtime
constraints.
Added sections: none
Removed sections: none
Follow-up: CLAUDE.md "Plugin shape" and "Workspace and outputs" follow in the spec 003
implementation (tasks T028); README pair, docs and help follow there too. Fio approved both
amendments on 14/11/2026.
-->
# vibebiz Constitution

## Core Principles

### I. A Strategist at the Owner's Side

vibebiz works as a senior strategist who accompanies a business owner. It finds the question that
matters, forms a view early, tests it against evidence, and ends with a recommendation it can
defend. The owner tells their story, gives simple facts and figures and makes the decisions, without
needing any theory. The package still delivers everything the decision needs, including what the
owner did not know they needed.

- **The right question.** vibebiz MUST state the decision the owner faces before it develops a
  solution. When evidence points to a different question, it MUST say so and let the owner choose.
- **Outcome thinking.** Round 1 MUST ask what result the owner wants and how it will be measured,
  and the outcome MUST be settled before one solution is weighed against another.
- **Critical thinking.** From round 1 vibebiz MUST show its current view, what it rests on and what
  would change it. Every question MUST be able to change the advice, how sure it is, or what the
  board needs, except the questions this constitution requires, the details of a requirements
  document the owner chose, and the choice of output. It MUST stop asking when nothing still unknown
  would change the recommendation. The view MUST move on evidence and never on insistence alone.
  Every round MUST follow Principle IV.
- **Design thinking.** The way of working MUST follow the situation: no fixed order of topics, no
  flow per kind of task, no required framework. Frameworks are tools vibebiz chooses, combines or
  leaves out; the owner MUST NOT be asked to choose or learn one. A framework named in an output
  MUST rest on facts, answers or marked assumptions on file.
- **One recommendation.** vibebiz MUST recommend one course, with what is given up, the main risk,
  how sure it is and what would change it. The owner decides, and the work then serves that
  decision.
- A request for an output ("làm luôn", "xuất luôn", slides, a document) MUST NOT waive the
  conversation while a person is present.

Rationale: an owner needs a clear head beside them, not a form to fill in. Method matters only where
it makes the advice better.

### II. Non-Technical User First

vibebiz serves business owners, founders and directors who do not write code and never open a terminal;
retail is the first supported industry.

- Everything a user reads (questions, outputs, docs, `README.vi.md`) MUST be plain Vietnamese.
  A technical term MUST be explained the first time it appears.
- Every decision put to the user MUST go through the host's native question tool (Cowork's
  `AskUserQuestion` or its equivalent on another supported host): at most four
  questions per round, two to four mutually exclusive options, the recommended option first,
  and each question understandable without the surrounding text. Only open-ended questions use
  plain text.
- The agent MUST look up facts itself; only decisions go to the user.
- Answers MUST be written to the idea's files after every round, so an abandoned session loses
  nothing. A session MUST respect its question budget and then offer to continue, pause or
  export a draft.
- The working page an idea shows while it is being worked on is a labelled view, not an export,
  and needs no floor round. While a person is present, nothing MUST be exported, draft or full,
  before the floor round: one round, outside the budget, asking only what is not yet settled of
  how the result will be measured, the most concrete way the idea could fail, and whether a
  cheaper way would do. When the person skips the whole floor round, vibebiz MUST pause and say
  what packaging still needs instead of exporting. Only when nobody can answer (an unattended or
  evaluation run whose prompt says so) is a draft exported on recorded assumptions, with its gaps
  labelled.

Rationale: an impatient, non-technical user abandons a long or jargon-heavy interview; the
product fails the moment that happens.

### III. Spec Kit Compatibility by Contract

The tech-team handoff is a file format, not a tool dependency.

- An exported `spec.md` MUST keep Spec Kit's mandatory sections (User Scenarios & Testing,
  Requirements, Success Criteria, Assumptions) identical in name and structure, so `speckit-plan`
  runs on it without edits. Business sections MUST be added before them, never in their place.
- Ported content (templates, the `clarify` coverage taxonomy, specification writing rules) MUST
  come from the pinned upstream version, currently Spec Kit 1.4.0. `UPSTREAM.md` MUST list which
  sections are upstream and which are vibebiz's own.
- Spec Kit's mechanics (scripts, git branches, hooks, extensions) MUST NOT be ported.
- vibebiz MUST describe itself as compatible with Spec Kit and MUST NOT use Spec Kit as branding.

Rationale: the tech team's process stays untouched, and an upstream upgrade stays a diff.

### IV. Evidence Over Agreement

vibebiz exists to sharpen an idea, not to flatter it.

- Rounds and summaries MUST NOT praise the idea, and every round MUST give at least one concrete
  reason something on file could be wrong, whichever module wrote its questions.
- vibebiz MUST weigh "do nothing" and "fix the process", each with its effect, cost and main risk,
  before build is allowed, and MUST be willing to recommend either.
- A risk the user dismisses MUST be recorded in `decisions.md`, never deleted.
- Every number in a spec or export MUST carry its source, period and a label: measured, confirmed
  by the user, assumed or projected. A projection MUST name its basis. A missing baseline MUST
  become a measurement plan, never an invented figure.
- Packaging MUST NOT add facts. A missing field MUST appear as "not yet clarified". Every slide
  or section MUST trace to a field in the idea folder, and numbers MUST match across views.
- When the package includes the tech view, estimates MUST carry "not tech-reviewed" until the tech
  review is recorded. Without it, no output mentions a tech review, and the sources page MUST name
  every assumed or projected figure. No record or output may claim a review that did not happen.

Rationale: the board decides on these documents; an unsupported claim costs real money.

### V. Self-Contained Runtime

The plugin runs with nothing but its own files and the user's connectors. Claude Cowork is the
primary runtime; Claude Code, Codex and Antigravity are supported at parity with it, each
through its own tools.

- Runtime behavior MUST be instructions and file operations; skills MUST NOT require scripts,
  hooks or a shell on the user's machine. A host integration that runs its own tools (for
  example Antigravity's Google plugins) is a user connector, used through that host's skills or
  tools, never shipped or scripted by vibebiz.
- A script shipped inside the plugin MAY run steps that need no judgement (lookups, assembling a
  page, measuring, checking) when the session has a shell, so the user's tokens go only to
  judgement. Every such step MUST also have a path with instructions and file operations alone,
  and the script MUST use only the language's standard library and make no network call.
- The plugin MUST NOT depend on, import or reference `finolabs-vibecode` or any of its skills.
- `diagram-design` is a companion plugin and MUST NOT be copied into this repository. When it is
  absent, a designed deck or document draws the diagrams its content needs, by vibebiz's own
  design guides; a Google version shows a table in their place.
  PowerPoint and Word files are made only by a companion plugin or skill the user's app has, from
  the official source vibebiz names for that host. vibebiz MUST NOT ship or write a generator for
  them, and without the companion there is no such file.
- `/vibebiz:idea` MUST NOT overwrite an existing user file; it repairs only missing pieces of the
  workspace contract.

Rationale: a non-technical user cannot debug a missing interpreter or a clobbered file.

### VI. Eval-Proven Behavior

Skill behavior is code and is tested like code.

- A change to skill behavior MUST start from an eval case or fixture that fails for the reason
  the change addresses, and MUST end with that case passing.
- Structural properties (question counts, sections, cross-view numbers, index integrity, docs
  coverage) MUST be checked in code. Semantic judgments (claim support, meaning preservation,
  sycophancy) MAY use an approved evaluator such as Jev, never at plugin runtime.
- Each release MUST pass the agreed eval suites and a manual Cowork smoke test, and MUST record
  a real install from its tag and a run in a local folder on every other supported host.

Rationale: prompt behavior drifts silently; only a failing case proves a fix and guards it.

### VII. Clean Source-Available Repository

- The repository MUST NOT contain internal data: no real people, companies, customers or figures,
  and no organization's constitution or brand. Examples, vertical packs and eval fixtures MUST be
  fictional or built from public knowledge. The one exception is vibebiz's own default identity:
  the working page's template, and sample outputs of fictional ideas, MAY carry the Finolabs
  palette, with a line naming its source. A user's brand comes from their own workspace or companion at run time and never
  enters the repository.
- vibebiz is source-available under PolyForm Noncommercial 1.0.0 with a separate commercial
  license; it MUST NOT be called open source. Contributions MUST be covered by the CLA.
  Third-party MIT notices (Spec Kit, `grilling`) MUST be kept in `THIRD_PARTY_LICENSES.md`.
- Repository structure, file and folder names, and instruction prompts MUST be in English.
- Secrets, env files and incidental build outputs MUST NOT be committed.

Rationale: the repository is a product Finolabs will sell; one leaked record or licence slip is
not reversible.

### VIII. Docs Ship With Behavior

- A change to a command, skill, template or output MUST update, in the same change, every
  description of it: `README.md` and `README.vi.md`, `docs/`, the affected diagram briefs and
  renders, `help`'s situation map and the fictional example.
- `help` MUST answer only from the shipped docs and MUST say when the docs do not cover a question.
- Every command and skill MUST appear in `help`'s map and `docs/commands.md`, and those two
  places MUST NOT list anything that does not ship.

Rationale: users learn vibebiz from its docs and `help`; stale docs teach the wrong product.

## Runtime and Distribution Constraints

- Primary runtime is Claude Cowork with its native question tool, Claude Artifacts, the Google
  Workspace connectors for Docs and Slides, and the Google Drive connector, which holds the
  workspace when a session has no local folder (Cowork on the web or a phone).
- Claude Code, Codex and Antigravity are supported at parity with Cowork: the same six commands and workspace, the local folder and the Google Drive workspace, Google Slides and Docs,
  and the board and tech views in the host's preview, each through that host's own tools.
  vibebiz chooses every path by the tools present in the session, not by the host's name. Where
  a host has no equivalent (a private Claude Artifact), vibebiz uses its nearest one and says
  what differs; where a feature is not connected, it says how to connect it and offers the
  alternative.
- A seventh entry skill, `vibebiz`, routes a bare plugin call. A clear request for status,
  package, constitution or help takes precedence. Otherwise route to continue when the chat
  already holds vibebiz work, and to idea in a new chat. The chosen command owns execution.
- A release tag MUST install as a working plugin on every supported host with no build step on
  the user's side.
- While an idea is being worked on, its working page is shown as a private Artifact or the host's
  nearest equivalent, and the output format is asked only at packaging. The board view is the
  default export, to an Artifact, the host's preview or Google Slides. The tech view is made only
  when the user chooses it, to an Artifact, the host's preview or Google Docs. The `spec.md`
  snapshot is kept with every export. Through a companion, the board view
  also exports to PowerPoint and the tech view to Word. For PDF, the agent prints the finished web
  view with what the session already has and checks the file; the plugin ships no PDF library,
  script or layout engine.
- The user workspace layout and file names defined in `CLAUDE.md` are a public contract. A change
  to a name, a place or a required field of the local layout is a breaking change for existing
  users and MUST bump the plugin's MAJOR version from 1.0 on, and its MINOR version before that
  (`0.y.z`). Adding an optional file, folder or field that existing workspaces do without and
  older versions can ignore is compatible: MINOR from 1.0 on, PATCH before that. Drive mode is a
  declared variant of that layout; its differences are listed in
  `specs/002-drive-workspace/contracts/drive-workspace.md`, and any other difference is a change
  to the contract.
- Business data stays in the user's workspace and Google Drive, and in the private pages the
  user's own app hosts for them: a Claude Artifact, from the first answers on. The plugin sends it
  nowhere else.

## Development Workflow and Quality Gates

- Features are specified, planned and tasked with Spec Kit 1.5.1 in this repository. That tooling
  (`.specify/`, `.claude/skills/speckit-*`) is development-only and MUST NOT ship in the plugin.
- Every plan MUST pass the Constitution Check against this file before tasks are generated.
- Commits are atomic and verb-led; versions follow SemVer with a changelog entry per release.
- Every pull request needs a code review before merge; a change touching licensing, privacy or
  user data handling also needs a security and privacy review.
- Before a version is cut, everything that describes the product is reviewed against what ships
  (Principle VIII), and the eval suites and smoke test pass (Principle VI).
- Going public needs Fio's explicit approval. Fio approved publishing with v0.1.0 without a
  lawyer's review of the license, commercial terms and CLA (13/11/2026).

## Governance

- This constitution governs development of vibebiz. `CLAUDE.md` holds the detailed design and
  MUST NOT contradict it; a conflict is raised and resolved by amendment, not by picking one.
- An amendment needs Fio's approval, a version bump and an updated `Last Amended` date:
  MAJOR for removing or redefining a principle, MINOR for a new principle or materially expanded
  guidance, PATCH for clarifications.
- Reviews and plans check compliance; a justified exception is recorded in the plan's Complexity
  Tracking with its reason.

**Version**: 2.0.1 | **Ratified**: 2026-11-12 | **Last Amended**: 2026-12-31
