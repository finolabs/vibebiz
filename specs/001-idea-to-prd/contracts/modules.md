# Contract: Modules

Modules are reference files under `core/`, copied into each entry skill's `references/` at build time (research R1, R2). Each module states its inputs, the files it reads and writes, and the categories it fills. Entry skills load only the modules a step needs.

| Module | File | Used by | Reads | Writes | Fills |
|---|---|---|---|---|---|
| router | `core/router.md` | idea, continue, package (analyze findings) | coverage, ground rules | coverage (cynefin, `next_step`, `budget_rounds_used`, `status` between `clarifying` and `ready`, each category's `frameworks`) | chooses frontier, lens, framework, depth |
| ask protocol | `core/ask-protocol.md` | every module that asks | coverage | spec Clarifications, decisions, open questions | rules only (spec Appendix B) |
| clarify | `core/clarify.md` | router | spec, coverage | spec, coverage, glossary | G, H, N, leftovers |
| specify | `core/specify.md` | idea | user's intake answer | spec draft, coverage | initial statuses |
| problem-framing | `core/lenses/problem-framing.md` | router | spec, ground rules, pack `retail-fashion/` drivers, traps, questions (fashion), handed-over card | spec Problem & Why | A, B |
| outcome | `core/lenses/outcome.md` | router | spec, ground rules, pack `retail-fashion/` metrics, questions (fashion), handed-over card | spec Outcome, Success Criteria, Acceptance | C, O |
| challenge | `core/lenses/challenge.md` | router | spec, ground rules, pack `retail-fashion/` traps, promotions, questions (fashion), handed-over card | spec Alternatives, Cost & Risk, decisions, assumptions | D, K, part of M |
| solution-sketch | `core/lenses/solution-sketch.md` | router | spec, ground rules, pack `retail-fashion/` drivers, promotions, questions (fashion), `ai-patterns-retail/`, handed-over card | spec stories, FR, AI-fit, edge cases, diagram brief | E, F, I, J, L |
| plan | `core/plan.md` | package | spec, ground rules | plan | M, ground-rule conflicts |
| checklist | `core/checklist.md` | package | spec, plan | checklists/board.md, checklists/tech.md | readiness |
| analyze | `core/analyze.md` | package | all idea files | findings returned to the router | consistency |
| package | `core/package.md` | package | idea files, diagrams | data.json, exports, links, history | outputs |
| outcomes | `core/outcomes.md` | continue | coverage, spec, plan, decisions, exports and their history | decisions (board outcome, answer on reopen, tech review), spec Clarifications and cost figures, plan figures, coverage (`status` after packaging, `estimate_status`, `next_step`) | events after packaging: presented, board outcome, reopen, tech review |
| working page | `core/working-page.md` | idea, continue, package (through specify, router, outcomes and the close of package) | all idea files, its own `view/` | `view/`, the `view` map in coverage, one private page on the user's host | the idea's page in progress (spec 008) |
| companions | `core/companions.md` | package (sections 4 and 5), help (read only) | session tools and skills, `constitution.md` `companions` | `constitution.md` `companions`; on the user's yes, the host's plugin install for the named companion | offer and setup of diagram-design, the Google tools and the PowerPoint and Word companions |
| workspace | `core/workspace.md` | every entry skill | folder | scaffold, table of contents | layout, index |
| drive workspace | `core/drive-workspace.md` | workspace (Drive mode, spec 002) | the user's Drive through the connector, inside the workspace folder | Drive files by replacement, `index.json` | layout and index in Drive |
| export guidelines | `core/export-guidelines.md` | package | | | Appendix D rules, aesthetics |
| package branches | `core/package-branches.md` | package, working page | as package | as package | the steps only some runs take: brand theme (6a), assembling without a shell (7a), Google Slides and Docs (9), PDF (9a), PowerPoint and Word (9b); spec 009 T032 |
| writing rules | `core/writing-rules.md` | every module | coverage (`language`), decisions (address form) | decisions (address-form entry) | plain language, vague-term list, Vietnamese style, address form |
| anti-sycophancy | `core/anti-sycophancy.md` | challenge, router | | | Principle III rules |

**Framework cards** follow data-model "Framework card"; the router picks a card only for an open category in its `fills`, at most two per lens per idea.

**Diagram briefs** follow data-model "Diagram brief"; package asks diagram-design to render each brief and records `rendered_with`; when it is missing, `core/companions.md` offers to set it up once per workspace.

**Templates** under `templates/`: `workspace/` (index.html, constitution.md), `idea/` (spec.md with business sections before the Spec Kit sections, coverage.md, plan.md, decisions.md, assumptions.md, open-questions.md, glossary.md, checklists), `exports/` (board-deck.html, tech-prd.html, links.md).
