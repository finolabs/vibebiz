"""The strategist's way of working (spec 014, FR-014 to FR-016, FR-025, FR-026, data-model.md).

`ShippedText` scans what ships (`core/`, `src/skills/`, `packs/`, `templates/`) and fails when:

1. a rule spec 014 took out is still there: the step signpost, a card a category
   needs before it is settled, category prerequisites or ranking;
2. a file or router section spec 014 removes is still there, or text points at it;
3. `core/advise.md` or `core/self-check.md` is missing, or `idea` or `continue`
   does not load it;
4. a product text compares vibebiz with a consulting firm.

Each rule is a short named list of patterns for the rule itself, not for a word:
"framework", "category", "card", "prerequisite" and "order" stay legal words, and
the `prerequisites` field stays in `coverage.md` for older versions (research R5).
`Patterns` holds a sentence that must be caught and one that must pass for each.

`in_use` is the ownership rule of core/advise.md §7: vibebiz updates an `advice.md` only when coverage.md says it made it.
`advice_problems` reads an idea's `advice.md` by data-model.md, and
`history_problems` compares two versions of one.
"""

import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

from frontmatter import load  # noqa: E402
from test_budgets import manifest, split_skill  # noqa: E402

FIXTURES = HERE / "fixtures" / "advice"
SHIPPED = ("core", "src/skills", "packs", "templates")
PRODUCT_TEXT = SHIPPED + ("docs", "README.md", "README.vi.md", ".claude-plugin", ".codex-plugin",
                          ".antigravity-plugin")
SUFFIXES = {".md", ".json", ".html", ".py"}

SIGNPOST = {
    "a step count with its goal": r"\b(?:Bước|Step)\s+(?:n/m|\d+/\d+)\s*:",
    "the signpost line": r"\bsignpost line\b|\b(?:its|with a) signpost\b",
}
CARD_REQUIRED = {
    "the rule by its name": r"(?:\*\*|[\"“])Through a card\b|\brouter's card condition\b",
    "clear only through a card": r"\bclear`? (?:here )?only (?:when|with|through|if)\b[^.;|]{0,120}\bcards?\b",
    "a card before a category is settled": r"\bneeds a card applied through\b|\bclear`? without an answered card\b"
                                           r"|\brequires an answered card and\b",
    "a card for every category": r"\bone new card per category\b|\bhand one card over unless\b",
    "the same rule in Vietnamese": r"\bchỉ\b[^.;|]{0,60}\b(?:clear|rõ|xong)\b[^.;|]{0,40}\bkhi\b[^.;|]{0,80}\bthẻ\b",
}
CATEGORY_ORDER = {
    "prerequisites of a category": r"\((?:no prerequisite|prerequisites? [A-O]\b)|\bprerequisite categories\b"
                                   r"|\bprerequisites are (?:fixed|all settled)\b|\| Prerequisites \|",
    "the frontier": r"^#+ Frontier\b|\"Frontier\"|\b(?:the|askable|current|router's) frontier\b"
                    r"|\bfrontier (?:table|items?|categor)",
    "the ranking": r"^#+ Ranking\b|\"Ranking\"|\b(?:impact|tác động) [×x*] (?:uncertainty|độ (?:bất định|không chắc))",
    "a fixed order in Vietnamese": r"\bmục tiên quyết\b|(?<!không\s)\bhỏi lần lượt (?:từng|các|15) mục\b",
}
REMOVED_POINTERS = {
    "a removed file": r"\b(?:card-revisit|missing-lens)\.md\b|\bworkspace/prerequisites\.json\b",
    "a removed router section": r"\"(?:Frontier|Ranking|Who fills what)\"|\brouter(?:'s)? \"(?:Depth|Frameworks)\""
                                r"|\"Frameworks\" rules?\b",
}
REMOVED_FILES = ("core/router/card-revisit.md", "core/router/missing-lens.md", "templates/workspace/prerequisites.json")
REMOVED_SECTIONS = {"Depth", "Frontier", "Ranking", "Who fills what", "Frameworks"}

FIRM = (r"\b(?:McKinsey|Boston Consulting(?: Group)?|BCG|Bain|Deloitte|Accenture|KPMG|PwC|Roland Berger|MBB"
        r"|Big (?:Three|Four)|consult(?:ing|ancy) (?:firm|company|companies|house)s?"
        r"|(?:công ty|hãng|tập đoàn) tư vấn)")
CONSULTING_FIRM = {
    "like a firm": r"\b(?:like|such as|as good as|better than|similar to|compared (?:to|with)|replaces?|rivals?"
                   r"|as an?)\b[^.;|]{0,40}?" + FIRM,
    "a firm's level": FIRM + r"(?:[- ](?:style|level|grade|quality|class|calib(?:er|re))|-like)\b",
    "someone from a firm": r"\b(?:consultant|strategist|expert|advis[eo]r|partner)s? (?:from|at) (?:an? |the )?" + FIRM,
    "như một hãng tư vấn": r"\b(?:như|giống|kiểu|chuẩn|tầm|ngang|hơn|thay(?: thế)?|không kém|đẳng cấp)\b[^.;|]{0,40}?"
                           + FIRM,
    "chuyên gia của một hãng": r"\bchuyên gia\b[^.;|]{0,30}\b(?:từ|của) " + FIRM,
}
# The established name of a method stays (FR-026).
METHOD_NAME = re.compile(r"McKinsey 7S|mckinsey-7s|BCG (?:growth-share )?matrix|bcg-matrix|ma trận BCG", re.I)


def joined(text):
    """The text with wrapped lines joined and every offset kept, so a rule split over two lines is still found."""
    lines = text.split("\n")
    out = lines[0]
    for before, line in zip(lines, lines[1:]):
        comment = before.lstrip().startswith("# ") and line.startswith("# ")
        wrapped = before.strip() and line.strip() and not before.startswith("#") \
            and not re.match(r"\s*(?:[-*|#>]|\d+\.\s)", line)
        out += "  " + line[1:] if comment else (" " if wrapped else "\n") + line
    return out


def hits(rules, text):
    """(line number, pattern name, matched text) of each rule found."""
    flat = joined(text)
    # A space in a pattern stands for any run of spaces, which joined comment lines leave.
    found = {(text.count("\n", 0, m.start()) + 1, name, " ".join(m.group(0).split()))
             for name, pattern in rules.items() for m in re.finditer(pattern.replace(" ", " +"), flat, re.I | re.M)}
    return sorted(found)


def shipped_files(tops=SHIPPED):
    for top in tops:
        base = ROOT / top
        for path in [base] if base.is_file() else sorted(base.rglob("*")):
            if path.is_file() and path.suffix in SUFFIXES:
                yield path.relative_to(ROOT).as_posix(), path.read_text(encoding="utf-8")


def scan(rules, tops=SHIPPED):
    return [f"{rel}:{line}: {name}: {found}" for rel, text in shipped_files(tops) for line, name, found in hits(rules, text)]


def load_problems(skill, module, paths, read):
    """Why `skill` does not load `module`: absent from its load paths, or named by no file it reads."""
    ref = f"references/core/{module}.md"
    typical = {e.partition("#")[0] for e in paths[skill]["typical"]["always"]}
    listed = typical | {e.partition("#")[0] for branch in paths[skill].values() for e in branch.get("adds", [])}
    problems = []
    # The view leads every round; the self-check may wait on its own branch.
    if ref not in (typical if module == "advise" else listed):
        problems.append(f"{skill}: load_paths.json omits {ref}")
    if not any(ref in read(skill, entry) for entry in sorted(typical - {ref})):
        problems.append(f"{skill}: no file on its typical path names {ref}")
    return problems


def read_source(skill, entry):
    path = ROOT / "src" / "skills" / skill / "SKILL.md" if entry == "SKILL.md" else ROOT / entry.removeprefix("references/")
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    if entry == "references/core/router.md":  # its branches open from it
        text += "".join(p.read_text(encoding="utf-8") for p in sorted((ROOT / "core" / "router").glob("*.md")))
    return text


# advice.md (data-model.md "New: advice.md")

SECTIONS = ["Question", "View", "Find out next", "Recommendation", "History"]
DATE = r"\d{4}-\d{2}-\d{2}"
EVIDENCE = r"\bD-\d{3}\b|[\w/-]+\.[A-Za-z][A-Za-z0-9]{1,4}\b"  # a decision or a file
ENDS_IN_RECORD = re.compile(rf"(?:{EVIDENCE}|\bA-\d{{3}}\b)[`\"”)\]]*\.?$")
ENDS_IN_GENERAL = re.compile(r"\bgeneral knowledge[`\"”)\]]*\.?$")


def advice_sections(text):
    """(title line, [(section, body lines)]) with HTML comments left out."""
    lines = [l.rstrip() for l in re.sub(r"<!--.*?-->", "", text, flags=re.S).splitlines()]
    sections = []
    title = next((l for l in lines if l), "")
    for line in lines:
        if line.startswith("## "):
            sections.append((line[3:], []))
        elif sections and line:
            sections[-1][1].append(line)
    return title, sections


def in_use(folder):
    """Whether the folder's advice.md is vibebiz's: the idea's record says so and the file keeps its layout (core/advise.md §7)."""
    path = folder / "advice.md"
    if not path.is_file() or load(folder / "coverage.md")[0].get("advice_file") != "vibebiz":
        return False
    text = path.read_text(encoding="utf-8")
    return text.startswith("# Advice:") and set(SECTIONS) <= {name for name, _ in advice_sections(text)[1]}


def fields(body):
    """(prose, {field: values}); a value stands on the field's line or in bullets under it."""
    prose, values, name = [], {}, None
    for line in body:
        m = re.match(r"- ([a-z][a-z' ]*):\s*(.*)$", line)
        if m:
            name = m.group(1)
            values.setdefault(name, []).extend([m.group(2)] if m.group(2) else [])
        elif name and re.match(r"\s+- \S", line):
            values[name].append(line.strip()[2:])
        elif name and line.startswith(" ") and values[name]:
            values[name][-1] += " " + line.strip()
        else:
            prose.append(line)
    return " ".join(prose), values


def advice_problems(text):
    """The problems of one advice.md (empty list = valid)."""
    title, sections = advice_sections(text)
    problems = [] if re.match(r"# Advice: \S", title) else ["title must be '# Advice: <idea title>'"]
    if [name for name, _ in sections] != SECTIONS:
        return problems + [f"sections must be {', '.join(SECTIONS)}, in this order"]
    body = dict(sections)

    question, about = fields(body["Question"])
    if not question:
        problems.append("Question: no decision stated")
    if not re.fullmatch(rf"owner|vibebiz, agreed by the owner {DATE}", " ".join(about.get("framed by", []))):
        problems.append("Question: 'framed by' must be owner, or vibebiz, agreed by the owner <date>")

    answer, view = fields(body["View"])
    if not answer:
        problems.append("View: no answer stated")
    state = " ".join(view.get("state", []))
    if state not in ("provisional", "recommended"):
        problems.append(f"View: state {state!r} must be provisional or recommended")
    sure = re.match(r"(low|medium|high), \S", " ".join(view.get("how sure", [])))
    if not sure:
        problems.append("View: 'how sure' must be low, medium or high, with a reason")
    rests = view.get("rests on", [])
    if not rests:
        problems.append("View: 'rests on' is empty")
    problems += [f"View: 'rests on' line ends in no record: {line}" for line in rests
                 if not ENDS_IN_RECORD.search(line) and not ENDS_IN_GENERAL.search(line)]
    if sure and sure.group(1) != "low" and rests and not any(re.search(EVIDENCE, line) for line in rests):
        problems.append("View: 'how sure' must be low while only beliefs and general knowledge support it")
    if not view.get("would change it"):
        problems.append("View: 'would change it' is empty")

    for line in body["Find out next"]:
        parts = [p.strip() for p in line.removeprefix("- ").split("|")]
        if not line.startswith("- ") or len(parts) != 3 or not all(parts):
            problems.append(f"Find out next: needs point | what it would change | who knows: {line}")

    choice, after = fields(body["Recommendation"])
    if state == "recommended" and not choice:
        problems.append("Recommendation: empty while the state is recommended")
    if state == "provisional" and body["Recommendation"]:
        problems.append("Recommendation: written while the state is provisional")
    decision = after.get("owner's decision")
    if decision and not re.fullmatch(r"D-\d{3} (?:follows|differs, \S.*)", " ".join(decision)):
        problems.append("Recommendation: 'owner's decision' must be D-### follows, or differs with a reason")

    for line in body["History"]:
        if not re.match(rf"- {DATE}: \S.* → \S.*, \S", line) or not ENDS_IN_RECORD.search(line):
            problems.append(f"History: needs date: old view → new view, the fact with its record: {line}")
    return problems


def history_problems(before, after):
    """What a later version of one advice.md did to its history (empty list = appended only)."""
    old, new = (dict(advice_sections(t)[1]) for t in (before, after))
    if new["History"][:len(old["History"])] != old["History"]:
        return ["History: an earlier line was changed or removed"]
    same = all(fields(old[s])[0] == fields(new[s])[0] for s in ("Question", "View", "Recommendation"))
    if len(new["History"]) > len(old["History"]) and same:
        return ["History: a line was added while the question, the view and the recommendation stayed"]
    return []


class ShippedText(unittest.TestCase):
    """What ships after spec 014. Red until the core is changed (tasks T005 to T014)."""

    def none(self, found, what):
        self.assertEqual(found, [], f"{len(found)} x {what}")

    def test_no_signpost_rule(self):  # FR-016
        self.none(scan(SIGNPOST), "step signpost")

    def test_no_card_is_required(self):  # FR-015, FR-025
        self.none(scan(CARD_REQUIRED), "card required for a category")

    def test_no_category_order(self):  # FR-014, FR-025
        self.none(scan(CATEGORY_ORDER), "category prerequisites or ranking")

    def test_no_frontier_command(self):  # research R5
        text = (ROOT / "templates" / "workspace" / "vibebiz_ws.py").read_text(encoding="utf-8")
        self.none(re.findall(r"def frontier\b|\"frontier\"", text), "frontier command")

    def test_removed_files_are_gone(self):
        self.none([f for f in REMOVED_FILES if (ROOT / f).exists()], "removed file still there")

    def test_removed_router_sections_are_gone(self):
        text = (ROOT / "core" / "router.md").read_text(encoding="utf-8")
        self.none(sorted(REMOVED_SECTIONS & set(re.findall(r"^## (.+?)\s*$", text, re.M))), "removed router section")

    def test_nothing_points_at_what_was_removed(self):
        self.none(scan(REMOVED_POINTERS), "pointer to a removed file or section")

    def test_new_modules_exist(self):
        self.none([f for f in ("core/advise.md", "core/self-check.md") if not (ROOT / f).is_file()], "missing module")

    def test_idea_and_continue_load_the_new_modules(self):
        self.none([p for skill in ("idea", "continue") for module in ("advise", "self-check")
                   for p in load_problems(skill, module, manifest()["paths"], read_source)], "module not loaded")

    def test_every_reference_resolves(self):
        missing = [f"{rel}: {ref}" for rel, text in shipped_files()
                   for ref in re.findall(r"\breferences/((?:core|packs|templates)/[\w./-]+\.(?:md|json|html|py))\b", text)
                   if not (ROOT / ref).is_file()]
        self.none(missing, "reference to a file that does not ship")

    def test_no_comparison_with_a_consulting_firm(self):  # FR-026
        self.none([f"{rel}:{line}: {found}" for rel, text in shipped_files(PRODUCT_TEXT)
                   for line, _, found in hits(CONSULTING_FIRM, blank_method_names(text))], "comparison with a firm")


def section(rel, heading):
    """The text under one `## ` heading of a source file."""
    text = (ROOT / rel).read_text(encoding="utf-8")
    return re.split(r"^## ", text.split(f"\n## {heading}", 1)[1], maxsplit=1, flags=re.M)[0]


def interview_lines(spec):
    """The Clarifications lines that can close Round 1: past the opening intake, without a floor tag."""
    body = spec.split("\n## Clarifications", 1)[1].split("\n## ", 1)[0]
    asked = [l for l in re.sub(r"<!--.*?-->", "", body, flags=re.S).splitlines() if re.match(r"- (?:Q|Skipped): ", l)]
    return [l for l in asked[1:] if "[floor: " not in l]


class RoundOne(unittest.TestCase):
    """One definition of a closed Round 1, read from the idea's files (review of pull request 109, B1)."""

    HOME, POINTER = "core/ask-protocol.md", "`references/core/ask-protocol.md` §7 item 1"
    USERS = ("core/router.md", "core/router/requests-for-outputs.md", "core/package.md")

    def test_the_definition_has_one_home(self):
        self.assertEqual([rel for rel, text in shipped_files()
                          for _ in re.findall(r"Round 1 (?:is|counts as) closed\*{0,2} (?:when|once|if)\b", text)], [self.HOME])
        item = section(self.HOME, "7. ").split("\n1. ", 1)[1].split("\n2. ", 1)[0]
        self.assertIn("**Round 1 is closed** when Clarifications holds", item)
        for left_out in ("opening intake", "ground rules", "floor question", "housekeeping"):
            self.assertIn(left_out, item)

    def test_its_users_point_to_it(self):
        for rel in self.USERS:
            with self.subTest(rel):
                self.assertIn(self.POINTER, (ROOT / rel).read_text(encoding="utf-8"))

    def test_package_checks_it_before_readiness_and_the_floor(self):
        text = section("core/package.md", "2. ")
        guard = next(l for l in text.splitlines() if self.POINTER in l)
        self.assertRegex(guard, r"^\s+\*\*When\*\* a person is present")
        self.assertIn('`references/core/specify.md` §0 "Intake still open"', guard)
        self.assertIn("package nothing yet, a draft included", guard)
        self.assertLess(text.index(guard), text.index("Check readiness"))
        self.assertLess(text.index(guard), text.index("**The floor round**"))

    def test_an_idea_from_v022_counts_as_closed_and_a_fresh_intake_does_not(self):
        for path in sorted((HERE / "fixtures" / "ideas" / "v0.2.2").glob("*/spec.md")):
            with self.subTest(path.parent.name):
                self.assertTrue(interview_lines(path.read_text(encoding="utf-8")))
        fresh = "\n## Clarifications\n\n### Session 2026-12-21\n\n- Q: Lần gần nhất? → A: Hôm qua.\n"
        self.assertEqual(interview_lines(fresh), [])
        self.assertEqual(interview_lines(fresh + "- Q: Đo thế nào? → A: Đếm. [floor: measure]\n"), [])
        self.assertTrue(interview_lines(fresh + "- Skipped: Muốn đạt kết quả gì?\n"))


class OwnersDecision(unittest.TestCase):
    """A decided idea is not asked again, and one writer sets its status (review of pull request 109, B2)."""

    def read(self, rel):
        return (ROOT / rel).read_text(encoding="utf-8")

    def test_the_router_looks_for_the_decision_before_it_recommends(self):
        step = next(l for l in self.read("core/router.md").splitlines() if l.startswith("6. **Recommend, or go on.**"))
        self.assertLess(step.index('advise §4 "Already decided"'), step.index("recommend by advise §4"))
        self.assertIn("do not ask for it again", step)

    def test_one_rule_says_where_a_decision_stands_and_when_it_reopens(self):
        rule = next(l for l in section("core/advise.md", "4. ").splitlines() if l.startswith("**Already decided.**"))
        for place in ("`decisions.md`", "`## Alternatives`", "`owner's decision`"):
            self.assertIn(place, rule)
        self.assertIn("only when a fact recorded after that decision", rule)
        self.assertEqual([rel for rel, text in shipped_files(("core", "src/skills")) if "**Already decided.**" in text],
                         ["core/advise.md"])

    def test_the_self_check_returns_and_the_router_writes(self):
        text = self.read("core/self-check.md")
        self.assertNotRegex(text, r"(?i)\bset `?status\b|\boffer to package\b")
        self.assertIn("never writes the idea's `status` and offers nothing", text)
        ready = self.read("core/router/readiness.md")
        self.assertIn("set `ready`", ready)
        self.assertIn("**The readiness offer**", ready)
        self.assertRegex(ready, r"`packaged`, `presented`, `approved` and `rejected` included, stays as it is")

    def test_a_changed_recommendation_needs_a_new_decision(self):
        self.assertIn("only a new decision counts", section("core/self-check.md", "4. "))
        ready = self.read("core/router/readiness.md")
        self.assertLess(ready.index("that decision no longer counts"), ready.index("1. Judge all 15 categories"))


class FigureCorrection(unittest.TestCase):
    def test_an_explicit_owner_correction_skips_only_the_choice(self):
        rule = (ROOT / "core/router/contradictions.md").read_text(encoding="utf-8")
        choice = rule.index("\n1. ")
        correction = rule[:choice]
        self.assertRegex(correction, r"owner's own message[^\n]+new figure[^\n]+earlier (?:one|figure)[^\n]+wrong")
        self.assertRegex(correction, r"(?i)(?:go|skip) (?:straight|directly) to step 4")
        for part in ("one sentence", "advice", "without an explicit correction", "only in a source"):
            self.assertIn(part, correction)
        record = rule[rule.index("\n4. "):rule.index("\n5. ")]
        for part in ("append", "`supersede`", "`supersedes`", "`notes`", "date", "reason", "apply", "stays"):
            self.assertIn(part, record)
        sources = rule.split("**Two sources on file", 1)[1]
        self.assertIn("Keep both", sources)
        self.assertIn('"Find out next"', sources)

    def test_write_back_and_resume_reach_the_rule_before_using_the_figure(self):
        step = section("core/ask-protocol.md", "7. ").split("\n2. ", 1)[1].split("\n3. ", 1)[0]
        self.assertRegex(step, r'(?i)before applying[^.]+"Contradictions"')
        resume = section("src/skills/continue/SKILL.md", "4. ")
        self.assertIn('router "Contradictions"', resume)


class QuestionConfirmation(unittest.TestCase):
    def test_owner_hears_the_confirmation_once_beside_the_view(self):
        framing = section("core/advise.md", "1. ")
        rule = next(line for line in framing.splitlines() if line.startswith("- **The question is already right**"))
        for part in ("one sentence", "first message", "once", "intake", "resume", "beside the view", "stands as asked"):
            self.assertIn(part, rule)
        done = next(line for line in framing.splitlines() if line.startswith("Done when"))
        self.assertRegex(done, r"(?i)owner (?:has )?heard the confirmation")
        self.assertIn("advise §1", section("core/router.md", "The loop"))

    def test_confirmation_fits_in_the_first_of_the_three_resume_lines(self):
        summary = section("src/skills/continue/SKILL.md", "5. ")
        first = next(line for line in summary.splitlines() if line.startswith("1. "))
        self.assertIn("advise §1", first)
        example = (ROOT / "core/examples/continue.md").read_text(encoding="utf-8")
        lines = [line for line in example.splitlines() if line.startswith("> ")]
        self.assertEqual(len(lines), 3)
        self.assertEqual(len(re.findall(r"[.?!](?= |$)", lines[0])), 2)


class ResumeRouting(unittest.TestCase):
    def test_saved_idea_intent_takes_precedence_over_added_facts(self):
        idea, _ = split_skill(read_source("idea", "SKILL.md"))
        resume, _ = split_skill(read_source("continue", "SKILL.md"))
        self.assertRegex(idea, r"(?i)\b(?:resume|continuing)\b[^.]+\bcontinue\b")
        self.assertRegex(resume, r"(?i)\b(?:resume|continue)\b[^.]+(?:even with|regardless of)[^.]+new (?:facts|details)")
        self.assertIn("Tiếp tục ý tưởng", resume)
        entry = read_source("vibebiz", "SKILL.md")
        self.assertRegex(entry, r"(?mi)^2\. .*resume.* goes to `continue`")

    def test_an_explicit_resume_found_by_idea_stays_in_the_existing_folder(self):
        match = section("src/skills/idea/SKILL.md", "3. ")
        branch = next((line for line in match.splitlines() if line.startswith("When the user wants to resume")), "")
        self.assertRegex(branch, r"(?i)match[^.]+hand[^.]+`continue`")
        self.assertIn('"Resume here"', branch)
        fallback = section("core/workspace/pick-an-idea.md", "Resume here")
        for part in ("same folder", "Intake still open", "advise", "router"):
            self.assertIn(part, fallback)
        self.assertNotIn("Write the draft", fallback)

    def test_a_named_miss_cannot_fall_through_to_the_only_saved_idea(self):
        picker = section("core/workspace/pick-an-idea.md", "Other requests")
        fallback = next(line for line in picker.splitlines() if line.startswith("3. "))
        self.assertRegex(fallback, r"(?i)when (?:the request|it) names no idea[^.]+exactly one")
        self.assertRegex(fallback, r"(?i)no match[^.]+ask[^.]+saved idea[^.]+new one")
        self.assertRegex(fallback, r"(?i)(?:wait|stop)[^.]+(?:before|without) (?:writing|writes|a write)")

    def test_a_named_miss_from_package_offers_only_saved_ideas(self):
        picker = section("core/workspace/pick-an-idea.md", "Other requests")
        fallback = next(line for line in picker.splitlines() if line.startswith("3. "))
        self.assertRegex(fallback, r"When `package` is asking, offer only saved ideas and say in one sentence that `/vibebiz:idea` "
                                   r"starts a new one\.")
        self.assertLess(fallback.index("When `package` is asking"), fallback.index("Wait for their answer before writing"))

    def test_both_resume_entries_resolve_the_name_before_writing(self):
        setup = section("src/skills/idea/SKILL.md", "2. ")
        self.assertRegex(setup, r"(?i)resume[^.]+§3[^.]+before[^.]+writ")
        match = section("src/skills/idea/SKILL.md", "3. ")
        self.assertRegex(match, r"(?i)wants to resume[^.]+Other requests")
        self.assertRegex(section("src/skills/continue/SKILL.md", "1. "), r"(?i)folder state[^.]+read-only before picking")
        resume = section("src/skills/continue/SKILL.md", "2. ")
        self.assertRegex(resume, r"(?i)no idea[^.]+names no idea[^.]*\. ")
        self.assertLess(resume.index('pick-an-idea.md`: for board outcome'), resume.index("restore it"))
        storage = section("core/workspace.md", "1. ")
        self.assertRegex(storage, r"(?i)names (?:a saved|an) idea[^.]+resume[^.]+read-only[^.]+(?:pick|select)")

    def test_idea_without_a_handoff_can_write_back_to_the_selected_idea(self):
        fallback = section("core/workspace/pick-an-idea.md", "Resume here")
        self.assertIn("save the new details in Input", fallback)
        self.assertRegex(section("core/workspace/pick-an-idea.md", "New details on resume"), r"record them by ask protocol §7")
        refusals = section("src/skills/idea/SKILL.md", "Refusals")
        self.assertRegex(refusals, r"(?i)resum\w+[^.]+update[^.]+selected idea[^.]+records[^.]+rules[^.]+`continue`")
        self.assertRegex(refusals, r"(?i)never[^.]+overwrite[^.]+other file[^.]+did not create")

    def test_idea_may_rebuild_the_table_of_contents_after_updating_a_saved_idea(self):
        refusals = section("src/skills/idea/SKILL.md", "Refusals")
        self.assertRegex(refusals, r"When resuming, update only [^.]+`continue`, and rebuild the table of contents \(workspace §7\)\.")
        self.assertNotIn("index.html", refusals)
        self.assertIn("\n## 7. Rebuild the table of contents", (ROOT / "core/workspace.md").read_text(encoding="utf-8"))


def lines_with(phrase, tops=("core", "src/skills", "templates")):
    """The files that hold a phrase, once per occurrence."""
    return [rel for rel, text in shipped_files(tops) for _ in range(text.count(phrase))]


class SharedFolder(unittest.TestCase):
    """vibebiz's reasoning goes to Drive only where nobody but the owner can read it (reviews of pull request 109)."""

    HOME = "core/drive-workspace.md"

    def rule(self):
        return section(self.HOME, "2. ").split("\n5. ", 1)[1].split("\n\nBefore creating a file", 1)[0]

    def test_only_a_complete_check_of_a_private_folder_allows_the_file(self):
        rule = self.rule()
        for part in ("only where nobody but the user can open it", "or any part could not be read: write no `advice.md`",
                     "ask nothing about it", "Say so in one plain sentence"):
            self.assertIn(part, rule)
        self.assertNotIn("question tool", rule)
        self.assertNotIn("shared_ack", rule)

    def test_every_write_checks_again(self):  # security review round 3, B1
        self.assertIn("check that again immediately before every write; an earlier check in the run never counts", self.rule())
        self.assertNotIn("read in this run", self.rule())
        self.assertIn("decides before every write", section("core/advise.md", "7. "))

    def test_creating_needs_no_permissions_of_the_file_itself(self):  # code review round 3
        create, replace = self.rule().split("**To create the file**", 1)[1].split("**To replace it**", 1)
        self.assertIn("its folder and of every folder above it, up to My Drive", create)
        self.assertIn("a new file has none of its own yet", create)
        self.assertIn("read the file's own too", replace)

    def test_a_file_from_before_the_sharing_is_left_to_the_owner(self):
        for part in ("saved there while the folder was private: neither read nor change it", "people with access can read it",
                     "deleting it is up to them"):
            self.assertIn(part, self.rule())

    def test_the_rule_has_one_home_and_its_users_point_to_it(self):
        self.assertEqual(lines_with("an earlier check in the run never counts"), [self.HOME])
        for rel in ("core/advise.md", "src/skills/status/SKILL.md"):
            with self.subTest(rel):
                self.assertRegex((ROOT / rel).read_text(encoding="utf-8"), r"`(?:references/core/)?drive-workspace\.md` §2 step 5")

    def test_an_unread_permission_never_reuses_a_consent(self):
        self.assertIn('"unknown" never counts as the same id', section(self.HOME, "2. "))

    def test_no_trace_of_the_removed_choice(self):
        gone = re.compile(r"shared_ack[`'\"]?\.advice|[\"']advice[\"']\s*:\s*[\"'](?:chat|file|yes)[\"']|ADVICE_PLACES"
                          r"|Lưu trong thư mục\"|Chỉ trong cuộc trò chuyện \(Đề xuất\)")
        tops = ("core", "src", "templates", "packs", "docs", "specs", "evals", "examples", "scripts", ".plugin-skills",
                "PRIVACY.md", "CHANGELOG.md", "README.md", "README.vi.md")
        found = [f"{rel}: {m.group()}" for rel, text in shipped_files(tops) if rel != "scripts/checks/test_advice.py"
                 for m in gone.finditer(text)]
        self.assertEqual(found, [])


class Interrupted(Exception):
    """The session ends here."""


class OnThePage(unittest.TestCase):
    """The page shows the view only while advice.md is in use and only the owner can open the page."""

    HOME = "core/working-page.md"
    QUESTIONS = "core/working-page/page-questions.md"

    def rule(self):
        return next(l for l in section(self.HOME, "3. ").splitlines() if l.startswith("- `idea.sentence`:"))

    def page_request(self, request):
        text = (ROOT / self.QUESTIONS).read_text(encoding="utf-8")
        return next(line for line in text.splitlines() if line.startswith(f"| {request} |"))

    def share_preparation(self):
        text = (ROOT / self.QUESTIONS).read_text(encoding="utf-8")
        return text.partition("\n## Share preparation\n")[2] or self.page_request("to share it, or to know how")

    def test_the_view_needs_the_file_and_a_private_page(self):
        rule = self.rule()
        self.assertIn("only while `advice.md` is in use (advise §7) and only the user can open the page", rule)
        self.assertIn("In every other case, a shared page the user said to go on updating included, it is the idea in one sentence",
                      rule)
        self.assertIn("never that you advised otherwise", rule)

    def test_the_rule_has_one_home_and_its_users_point_to_it(self):
        self.assertEqual(lines_with("only the user can open the page"), [self.HOME])
        self.assertIn("`references/core/working-page.md` §3", section("core/advise.md", "7. "))
        shared = next(l for l in (ROOT / "core" / "working-page" / "address-check.md").read_text(encoding="utf-8").splitlines()
                      if "`state` is `shared`" in l)
        self.assertIn("`idea.sentence` follows §3 for a shared page", shared)
        self.assertIn("`idea.sentence` against §3", section(self.HOME, "5. "))

    def test_the_owner_hears_before_sharing_that_the_page_shows_the_view(self):  # security review round 3
        look = self.share_step(1)
        self.assertRegex(look, r"With your view, or in doubt\*\*: say in one plain sentence that anyone they share the page with "
                               r"will read, or may read, your view and why, and offer to send the version without it")
        for text in (section(self.HOME, "7. "), (ROOT / self.QUESTIONS).read_text(encoding="utf-8").split("|", 1)[0]):
            self.assertIn("share it or say how to", text)
        self.assertIn("bring it back, share it, they shared it", section("src/skills/continue/SKILL.md", "2. "))

    def test_the_next_step_names_no_advice_there(self):
        line = next(l for l in section(self.HOME, "3. ").splitlines() if l.startswith("- `next`:"))
        self.assertIn("without your advice where `idea.sentence` leaves the view out", line)

    def share_step(self, number):
        steps = re.split(r"(?m)^(?=\d\. )", self.share_preparation())
        return next((step for step in steps if step.startswith(f"{number}. ")), "")

    def hold(self, sends, state, shared, view):
        """The (action, next step) of the first row of step 3's table that fits the page."""
        fits = {"it needs the send": sends,
                "`paused` or `stopped`": state in ("paused", "stopped"),
                "already shared, with `state: shared`": shared and state == "shared",
                "private or a local file, kept with your view": view and not shared,
                "any other": True}
        rows = [[cell.strip() for cell in line.strip().strip("|").split("|")]
                for line in self.share_step(3).splitlines() if line.strip().startswith("|")][2:]
        self.assertEqual([row[0] for row in rows], list(fits), "every row of the table needs a known condition, in this order")
        return next((row[1], row[2]) for row in rows if fits[row[0]])

    def update_step(self, number):
        return next(line for line in section(self.HOME, "5. ").splitlines() if line.startswith(f"{number}. "))

    # The path model. `text` is what the local files say and `shown` what the page at the recorded `address` shows; a later
    # session knows every field but `shown`. Where the order of the writes matters, it is read from the shipped text. `stop`
    # names the write or send after which the session ends.

    def reach(self, page, stop, point):
        """A point where the session may end. `build` may be non-null here only if the page shows what the files say."""
        self.assertTrue(page["build"] is None or page["shown"] == page["text"], f"a stale page keeps its build after: {point}")
        if stop == point:
            raise Interrupted

    def record(self, page, sent, result, stop, state=None, address=None):
        """§5 step 6. False when the `view` map could not be written or verified."""
        if result == "failed":
            return False
        page["state"] = state or page["state"]
        if address:
            page.update(address=address, shown=page["text"])
        self.reach(page, stop, "map")
        if sent or "After a successful send only" not in self.update_step(6):
            page["build"] = "new"
            self.reach(page, stop, "build")
        return True

    def send(self, page, text, send, record, stop, whole=False, state=None):
        """§5 steps 2, 4, 5 and 6: what was sent (None when the send failed), and whether it was recorded."""
        before, step = page["build"], self.update_step(2)
        if "first `build: null`" in step or whole and "For share preparation, write `build: null`" in step:
            page["build"] = None
            self.reach(page, stop, "null")
        page["text"] = text
        self.reach(page, stop, "text")
        if send == "failed":
            page["build"] = None
            return None, False
        moved = send == "moved"
        if not moved:
            page["shown"] = text
        if "record its `build`" in self.update_step(4) and not whole:
            page["build"] = "new"
        self.reach(page, stop, "send")
        files = "everything" if whole or moved or before is None else "changed data files"
        return files, self.record(page, True, record, stop, state, "new" if moved else None)

    def update(self, page, text, send="ok", record="ok", stop=None):
        """An ordinary update: what was sent, and the page after it."""
        page = dict(page)
        if page["text"] == text and page["build"] is not None:
            return "nothing", page
        try:
            return self.send(page, text, send, record, stop)[0], page
        except Interrupted:
            return "interrupted", page

    def prepare(self, page, answer="without", send="ok", hold="ok", record="ok", stop=None):
        """Walk share preparation from a starting page; return what was done, the page after it, and how it ended.

        `answer` is the owner's choice when asked. `send`: ok, failed, or moved (it lands at a new address). `hold` and
        `record`, ok or failed, are the records before and after the send.
        """
        page, done = dict(page), []
        try:
            ending = self.walk(page, done, answer, send, hold, record, stop)
        except Interrupted:
            ending = "interrupted"
        if ending in ("stays", "updates", "pauses later", "copy") and answer != "with":
            self.assertEqual(page["shown"], "free", "sharing instructions for a page that shows the view")
        return done, page, ending

    def walk(self, page, done, answer, send, hold, record, stop):
        sends, asks = False, page["text"] == "view" or page["build"] is None
        if asks:  # step 1
            done.append("ask")
            if answer == "neither":
                return "ends"
            sends = answer == "without"
        if page["shared"] and sends:  # step 2: a page already shared passes only when it needs no send
            return "wait"
        action, then = self.hold(sends, page["state"], page["shared"], asks)
        if action.startswith("record"):  # step 3, by the record step it names
            done.append("pause")
            if "§5 step 6" in self.share_step(3):
                held = self.record(page, False, hold, "map" if stop == "hold" else None, "paused")
            else:
                held = hold == "ok"
                page["state"] = "paused" if held else page["state"]
            if not held:
                return "wait"
            self.reach(page, stop, "hold")
        if then == "step 4":
            done.append("send")
            if re.search(r"(?i)\bwrite\b", self.share_step(4).split("by §5", 1)[0]):  # a write of its own, before §5
                page["text"] = "free"
            self.reach(page, stop, "step 4")
            if not self.send(page, "free", send, record, stop, whole=True, state="paused")[1]:
                return "wait"
        if page["local"]:
            return "copy"
        return {"paused": "stays", "stopped": "stays", "shared": "updates", "on": "pauses later"}[page["state"]]

    @staticmethod
    def page(view=False, build="old", state="on", shared=False, local=False):
        text = "view" if view else "free"
        return {"text": text, "shown": text, "build": build, "state": state, "shared": shared, "local": local,
                "address": None if local else "old"}

    def test_each_starting_state_has_one_path_to_one_ending(self):
        page, sent = self.page, ["ask", "pause", "send"]
        for name, start, options, done, state, build, ending in (
                ("view shown, sent without it", page(view=True), {}, sent, "paused", "new", "stays"),
                ("view shown, kept", page(view=True), {"answer": "with"}, ["ask"], "on", "old", "pauses later"),
                ("view shown, no choice", page(view=True), {"answer": "neither"}, ["ask"], "on", "old", "ends"),
                ("view shown, already shared", page(view=True, shared=True), {}, ["ask"], "on", "old", "wait"),
                ("view-free", page(), {}, ["pause"], "paused", "old", "stays"),
                ("view-free, made private again", page(state="shared"), {}, ["pause"], "paused", "old", "stays"),
                ("view-free, pause not recorded", page(), {"hold": "failed"}, ["pause"], "on", "old", "wait"),
                ("build null", page(build=None), {}, sent, "paused", "new", "stays"),
                ("build null, kept", page(build=None), {"answer": "with"}, ["ask"], "on", None, "pauses later"),
                ("build null, already shared", page(build=None, shared=True, state="paused"), {}, ["ask"], "paused", None, "wait"),
                ("already shared, on", page(shared=True), {}, ["pause"], "paused", "old", "stays"),
                ("already shared, updates on", page(shared=True, state="shared"), {}, [], "shared", "old", "updates"),
                ("already shared, paused", page(shared=True, state="paused"), {}, [], "paused", "old", "stays"),
                ("already shared, stopped", page(shared=True, state="stopped"), {}, [], "stopped", "old", "stays"),
                ("paused", page(state="paused"), {}, [], "paused", "old", "stays"),
                ("paused, build null", page(state="paused", build=None), {}, sent, "paused", "new", "stays"),
                ("stopped", page(state="stopped"), {}, [], "stopped", "old", "stays"),
                ("stopped, view shown", page(state="stopped", view=True), {}, sent, "paused", "new", "stays"),
                ("local file", page(local=True), {}, ["pause"], "paused", "old", "copy"),
                ("local file, view shown", page(local=True, view=True), {}, sent, "paused", "new", "copy"),
                ("local file, view kept", page(local=True, view=True), {"answer": "with"}, ["ask"], "on", "old", "copy"),
                ("send failed", page(view=True), {"send": "failed"}, sent, "paused", None, "wait"),
                ("sent to a new address", page(view=True), {"send": "moved"}, sent, "paused", "new", "stays"),
                ("new address not recorded", page(view=True), {"send": "moved", "record": "failed"}, sent, "paused", None,
                 "wait"),
                ("same address, not recorded", page(view=True), {"record": "failed"}, sent, "paused", None, "wait"),
                ("local file, not recorded", page(local=True, view=True), {"record": "failed"}, sent, "paused", None, "wait"),
                ("interrupted after the send", page(view=True), {"stop": "send"}, sent, "paused", None, "interrupted")):
            with self.subTest(name):
                did, after, end = self.prepare(start, **options)
                self.assertEqual((did, after["state"], after["build"], end), (done, state, build, ending))
                self.assertEqual(after["address"], "new" if options == {"send": "moved"} else start["address"])

    def test_a_retry_interrupted_during_the_hold_stays_in_doubt(self):  # B1 of both reviews of pull request 115
        for stop in ("send", None):  # the send reached a new address; the session ended, or the record failed
            with self.subTest(stop=stop):
                _, left, _ = self.prepare(self.page(view=True), send="moved", record="failed", stop=stop)
                self.assertEqual((left["address"], left["shown"], left["text"], left["build"]), ("old", "view", "free", None))
                _, held, ending = self.prepare(left, stop="hold")
                self.assertEqual((held["state"], held["build"], ending), ("paused", None, "interrupted"))
                done, after, ending = self.prepare(held)
                self.assertEqual((done, after["shown"], after["build"], ending), (["ask", "pause", "send"], "free", "new", "stays"))

    def test_the_session_after_any_interruption_ends_with_a_page_without_the_view(self):
        starts = [self.page(view=view, build=build, state=state, local=local) for view in (True, False)
                  for build in ("old", None) for state in ("on", "paused", "stopped") for local in (True, False)]
        for stop in ("hold", "step 4", "null", "text", "send", "map", "build"):
            for start in starts:
                for send in ("ok",) if start["local"] else ("ok", "moved"):
                    with self.subTest(stop=stop, send=send, **start):
                        _, left, _ = self.prepare(start, send=send, stop=stop)
                        _, after, ending = self.prepare(left)
                        self.assertEqual((after["shown"], after["text"], ending),
                                         ("free", "free", "copy" if start["local"] else "stays"))
                        self.assertIsNotNone(after["build"])

    def test_an_interrupted_ordinary_update_is_not_offered_as_view_free(self):  # security review of pull request 115
        for stop in ("null", "text"):
            with self.subTest(stop):
                sent, left = self.update(self.page(view=True), "free", stop=stop)
                self.assertEqual((sent, left["shown"], left["build"]), ("interrupted", "view", None))
                done, after, ending = self.prepare(left)
                self.assertEqual((done, after["shown"], ending), (["ask", "pause", "send"], "free", "stays"))

    def test_an_uninterrupted_ordinary_update_sends_only_the_changed_data_files(self):
        sent, after = self.update(self.page(view=True), "free")
        self.assertEqual((sent, after["shown"], after["build"]), ("changed data files", "free", "new"))
        self.assertEqual(self.update(after, "free"), ("nothing", after))

    def test_an_ordinary_update_after_a_failure_sends_everything(self):
        for options in ({"send": "failed"}, {"record": "failed"}):
            with self.subTest(**options):
                _, left = self.update(self.page(view=True), "free", **options)
                self.assertIsNone(left["build"])
                self.assertEqual(self.update(left, "free")[0], "everything")

    def test_step_1_decides_whether_the_page_needs_a_send(self):
        look = self.share_step(1)
        self.assertRegex(look, r"\*\*Without your view\*\*: `build` is non-null, the last send succeeded, `idea\.sentence` leaves "
                               r"your view out and the page is not in doubt\. Go to step 2 without asking")
        self.assertRegex(look, r"in doubt when `build` is `null` or it is uncertain what was sent, whatever the local text says\. "
                               r"A page of several files is in doubt too, unless the `vibebiz-data` block of the page file you "
                               r"published last reads `null`")
        self.assertRegex(look, r"On their yes, the page needs the send\. If they choose to share with your view, it is kept as it "
                               r"is\. Go to step 2 in both cases; any other answer ends here")

    def test_every_page_is_checked_before_its_address_is_given(self):
        check = self.share_step(2)
        self.assertIn("Check every page by §5 step 3", check)
        self.assertRegex(check, r"fails only because the owner already shared it, its host and ownership confirmed, and that needs "
                                r"no send, goes on to step 3 too")
        self.assertRegex(check, r"On any other failure, say preparation failed: \*\*wait\*\*")
        self.assertNotIn("step 5", self.share_step(1))

    def test_every_other_ending_is_a_wait_without_instructions(self):
        intro = self.share_preparation().split("\n1. ", 1)[0]
        self.assertRegex(intro, r"\*\*wait\*\*: send nothing more, give no address, tell them to wait before sharing, and stop")
        self.assertEqual([self.share_step(n).count("**wait**") for n in range(1, 6)], [0, 1, 1, 2, 0])

    def test_the_instructions_name_the_page_to_share(self):
        last = self.share_step(5)
        self.assertRegex(last, r"Hosted page: give the address now in `coverage\.md`, the one just checked or sent, as the one to "
                               r"share\. They share it themselves from that page")
        self.assertRegex(last, r"Local file: give them `view/index\.html` to send as a copy")
        for line in (r"`paused` or `stopped`: [^.;]*stays as it is until they ask for updates",
                     r"`shared`: [^.;]*see each new answer", r"`on`: [^.;]*updates pause once it is shared"):
            self.assertRegex(last, line)

    def test_a_send_to_another_address_is_recorded_before_the_instructions(self):  # security review of pull request 113
        send = self.share_step(4)
        moved = send[send.index("landed at another address"):]
        self.assertRegex(moved, r"earlier address may still show your view and must not be shared")
        self.assertRegex(send, r"After the send, record by §5 step 6\. If the address or the pause cannot be recorded or verified, "
                               r"leave `build` as `null`[^\n]+\*\*wait\*\*")
        self.assertLess(send.index("record by §5 step 6"), send.index("Go to step 5"))

    def test_share_preparation_sends_the_page_itself_with_every_data_file(self):
        send = next(l for l in section(self.HOME, "5. ").splitlines() if l.startswith("4. **Send.**"))
        self.assertRegex(send, r"`build` of `null` before step 2, or share preparation, gets the page, assembled again, and every "
                               r"data file\.")
        self.assertRegex(send, r"share-preparation send succeeds only when all of them went out")

    def test_a_failed_pause_record_ends_share_preparation_before_any_send(self):
        self.assertRegex(self.share_step(3), r"If recording or verification fails, say the page still shows your view, or, where it "
                                             r"does not, that a later session could add it: \*\*wait\*\*")
        self.assertRegex(self.share_step(4), r"^4\. \*\*Send\.\*\* Send by §5 with the wording of §3 for a shared page in "
                                             r"`idea\.sentence` and `next`, which §5 step 2 writes after `build: null`\.")

    def test_a_failed_send_keeps_the_pause_and_ends_before_sharing_instructions(self):
        self.assertRegex(self.share_step(4), r"If the send fails, use §5 step 5, keep the pause and say the page still shows, or may "
                                             r"show, your view: \*\*wait\*\*")

    def test_the_invariant_of_the_build_has_one_home(self):
        line = next(l for l in section(self.HOME, "3. ").splitlines() if l.startswith("- `build` and `parts`:"))
        self.assertIn("`build` is non-null only when the page at the address in `coverage.md` is known to show exactly what these "
                      "files say", line)
        self.assertIn("Only §5 step 6 sets it", line)

    def test_every_update_clears_the_build_before_any_other_write(self):
        write = self.update_step(2)
        self.assertRegex(write, r"first `build: null` in `page\.json`, keeping the old value for step 4, then `figures\.json`")
        self.assertIn("Until that `null` is saved, write nothing else in `view/`, a rebuild or a new `idea.sentence` included", write)
        self.assertNotIn("share preparation", write)
        self.assertRegex(self.update_step(4), r"manifest's `build` differs from the one before step 2")
        self.assertRegex(self.update_step(5), r"failed[^;]+; `build` stays `null`, so the next permitted update sends everything")

    def test_the_build_is_written_once_after_the_verified_record(self):
        self.assertNotIn("record its `build`", self.update_step(4))
        record = self.update_step(6)
        order = [record.index(part) for part in ("Write the `view` map", "After a successful send only, read the map back",
                                                 "once it holds the page's address (`null` for a local file) and state",
                                                 "write the manifest's `build` and the page's `parts`")]
        self.assertEqual(order, sorted(order))
        self.assertIn("Otherwise `build` stays `null`", record)

    def test_the_first_page_gets_its_build_from_the_same_record(self):
        first = (ROOT / "core/working-page/first-page.md").read_text(encoding="utf-8")
        self.assertIn("`page.json`, with `build: null`", first)
        self.assertRegex(first, r"(?m)^4\. Record by §5 step 6")

    def test_the_hold_writes_the_map_only(self):
        self.assertIn("Record the pause in `coverage.md`'s `view` map only, never `build` or `parts`, and verify it there",
                      self.share_step(3))

    def test_a_replaced_or_dropped_address_clears_the_build_first(self):
        other = next(l for l in (ROOT / "core/working-page/address-check.md").read_text(encoding="utf-8").splitlines()
                     if l.startswith("- It fails for another reason"))
        self.assertLess(other.index("`build: null`"), other.index("make a new private page"))
        self.assertIn("record it by §5 step 6", other)

    def test_a_page_correction_is_recorded_while_a_paused_or_stopped_page_stays_put(self):
        row = self.page_request("something on it changed")
        self.assertRegex(row, r"(?i)record[^|]+ask protocol[^|]+§5 only when [^|]+(?:neither|not)[^|]+`paused`[^|]+`stopped`")
        self.assertRegex(row, r"(?i)otherwise[^|]+one sentence[^|]+stays as it is[^|]+until they ask for updates")

    def test_only_explicit_page_resume_can_lift_the_pause(self):
        update = section(self.HOME, "5. ")
        guard = update.split("\n1. ", 1)[0]
        self.assertRegex(guard, r"(?i)`paused` or `stopped`[^.]+(?:end|stop)[^.]+explicit[^.]+(?:updates|bring)")
        self.assertIn("share preparation", guard)

    def test_automatic_callers_respect_pause_and_resume_checks_visibility(self):
        entry = (ROOT / self.HOME).read_text(encoding="utf-8").split("## 1.", 1)[0]
        self.assertRegex(entry, r"`paused`[^\n]+automatic[^\n]+(?:end|stop)")
        update = section(self.HOME, "5. ")
        self.assertRegex(update, r"(?i)private[^\n]+explicit[^\n]+`paused`[^\n]+`on`")
        rows = (ROOT / "core/working-page/page-questions.md").read_text(encoding="utf-8")
        resume = next(line for line in rows.splitlines() if line.startswith("| updates to go on"))
        self.assertIn("§5", resume)
        self.assertRegex(resume, r"(?i)(?:view|nhận định)[^|]+(?:again|trở lại|hiện lại)")
        address = (ROOT / "core/working-page/address-check.md").read_text(encoding="utf-8")
        self.assertRegex(address, r"(?i)explicit request to update[^\n]+`state: shared`")
        self.assertIn("no `view` map", section(self.HOME, "4. "))
        for rel, heading in (("core/router.md", "The loop"), ("core/router/close-the-run.md", None),
                             ("core/outcomes.md", "1. "), ("core/package.md", "12. "),
                             ("src/skills/continue/SKILL.md", "5. ")):
            with self.subTest(rel):
                caller = section(rel, heading) if heading else (ROOT / rel).read_text(encoding="utf-8")
                self.assertIn("follow `references/core/working-page.md` for the page", caller)

    def test_resume_of_an_idea_without_a_map_gets_a_first_page(self):
        entry = (ROOT / self.HOME).read_text(encoding="utf-8").split("## 1.", 1)[0]
        row = next(line for line in entry.splitlines() if line.startswith("| `continue` §5"))
        self.assertRegex(row, r"`idea`[^|]+\|[^|]+\|[^|]+§4[^|]+no `view` map[^|]+otherwise §5")

    def test_a_page_only_request_reports_the_result_before_stopping(self):
        actions = section("src/skills/continue/SKILL.md", "3. ")
        row = next(line for line in actions.splitlines() if line.startswith("- **Idea page**"))
        self.assertRegex(row, r"(?i)page-only[^.]+say what was done[^.]+one sentence[^.]+stop")


class QuestionBudget(unittest.TestCase):
    def test_a_standing_decision_is_not_asked_again_at_the_offer(self):
        step = next(l for l in (ROOT / "core" / "router" / "budget.md").read_text(encoding="utf-8").splitlines()
                    if l.startswith("1. **Recommend on what is known**"))
        self.assertIn('Skip this step whenever the owner\'s decision stands (advise §4 "Already decided")', step)
        self.assertNotIn("a gap of theirs", step)

    def test_a_session_resets_the_budget_before_any_hand_over(self):  # code review round 3
        self.assertEqual(lines_with("reset `budget_rounds_used` to `0`"), ["core/router.md"])
        home = section("core/router.md", "Session start")
        for part in ("Once a session, before its first question round or hand-over to `package`", "that `continue` hands over without it"):
            self.assertIn(part, home)
        start = section("core/router.md", "The loop").strip().splitlines()[0]
        self.assertTrue(start.startswith('Do "Session start" before anything else.'), start)
        self.assertLess(start.index("Session start"), start.index('process it by "Requests for outputs"'))
        # Each path that reaches `package` without the loop does it before it hands over.
        for rel, hand_over in (("core/router/requests-for-outputs.md", "2. **Hand over to the `package` entry skill**"),
                               ("core/router/feedback-on-outputs.md", "hand over to `package`")):
            with self.subTest(rel):
                text = (ROOT / rel).read_text(encoding="utf-8")
                self.assertLess(text.index('Do router "Session start"'), text.index(hand_over))
        for heading, then in (("2. ", '"Requests for outputs", after §3'), ("3. ", 'router "Feedback on the outputs"')):
            line = next(l for l in section("src/skills/continue/SKILL.md", heading).splitlines() if then in l)
            self.assertLess(line.index('router "Session start", then'), line.index(then))
        self.assertIn('when `package` opened the session (router "Session start")', section("core/plan.md", "8. "))

    def test_the_plan_round_counts(self):  # constitution Principle II; spec 014 FR-008
        self.assertIn("This round counts toward the session's question budget", section("core/plan.md", "8. "))
        package = (ROOT / "core" / "package.md").read_text(encoding="utf-8")
        self.assertIn("No round of this module counts against the question budget; the plan's one round does (plan §8).", package)


def blank_method_names(text):
    return METHOD_NAME.sub(lambda m: "_" * len(m.group(0)), text)


class Patterns(unittest.TestCase):
    """Each pattern finds its rule and leaves ordinary sentences alone, in English and Vietnamese."""

    CASES = {
        "signpost": (SIGNPOST, (
            'A round opens with one plain line, "Bước n/m: <the goal>".',
            'For example "Bước 2/3: tìm gốc vấn đề".',
            'Say "Step 1/2: agree the goal" first.',
            "Open the round with its signpost line.",
        ), (
            "Never show a step count such as \"Bước 2/3\".",
            "Bước 2: mở tệp. Bước 3: lưu lại.",
            "Step 5 writes the page.",
        )),
        "card": (CARD_REQUIRED, (
            '**Through a card.** A lens category needs one.',
            "A category becomes `clear` only when its `frameworks` lists at least one card.",
            "# depth, a lens category is clear only\n# with such a card",
            "A category set `clear` without an answered card goes back to `partial`.",
            "Hand one card over unless every row is excluded.",
            "Một mục chỉ được coi là rõ khi người dùng đã trả lời câu hỏi của một thẻ.",
        ), (
            "No category needs a card to be settled; the framework cards are background knowledge.",
            "Open a card when it helps, combine two, or work through a problem without one.",
            "The deck names a method without an answered card tag in Clarifications",
            "A category is `clear` when the files answer it. A card may help.",
            "Không mục nào cần thẻ. Thẻ chỉ là kiến thức nền, mở khi có ích.",
        )),
        "order": (CATEGORY_ORDER, (
            "**H. Integrations** (prerequisites E, G).",
            "**A. Problem** (no prerequisite):",
            "| Code | Category | Elements | Prerequisites |",
            "The frontier is every open category whose prerequisites are all settled.",
            'Rank the askable frontier (see "Ranking").',
            "Score each by impact × uncertainty.",
            "Chấm điểm theo tác động × độ bất định.",
            "Trước mỗi mục, làm xong mục tiên quyết của nó. Hỏi lần lượt từng mục.",
        ), (
            "There is no fixed order of categories: ask first what could change the advice.",
            "    prerequisites: [A, C]",
            "`prerequisites` and `filled_by` stay in the file for older versions.",
            "A signed lease is a prerequisite for the pilot.",
            "Rank the three options by cost.",
            "Không hỏi lần lượt từng mục. Hỏi trước điều có thể làm đổi lời khuyên.",
        )),
        "pointer": (REMOVED_POINTERS, (
            "follow `references/core/router/card-revisit.md`",
            'apply router "Who fills what"',
            'by router "Frameworks" rule 5',
        ), (
            'router "Requests for outputs"',
            "The framework cards stay as knowledge.",
        )),
        "firm": (CONSULTING_FIRM, (
            "vibebiz works like a partner at McKinsey.",
            "McKinsey-level advice for a shop owner.",
            "It thinks as a top consulting firm does.",
            "vibebiz tư vấn chuẩn McKinsey.",
            "Như có một công ty tư vấn bên cạnh.",
            "một chuyên gia cao cấp từ McKinsey",
        ), (
            "Use a map like the BCG matrix or McKinsey 7S.",
            "Dùng cách nhìn như ma trận BCG.",
            "origin: Bruce Henderson and the Boston Consulting Group (1970)",
            "origin: Tom Peters, Robert Waterman and colleagues at McKinsey (around 1980)",
            "vibebiz works as a senior strategist beside the owner.",
            "vibebiz làm việc như một người cố vấn chiến lược.",
        )),
    }

    def test_rules_are_found(self):
        for name, (rules, bad, _) in self.CASES.items():
            for text in bad:
                with self.subTest(name, text=text):
                    self.assertTrue(hits(rules, blank_method_names(text)))

    def test_ordinary_sentences_pass(self):
        for name, (rules, _, good) in self.CASES.items():
            for text in good:
                with self.subTest(name, text=text):
                    self.assertEqual(hits(rules, blank_method_names(text)), [])

    def test_line_numbers_survive_joining(self):
        text = "# T\n\none\nclear only\nwith a card\n"
        self.assertEqual([line for line, _, _ in hits(CARD_REQUIRED, text)], [4])

    def test_loading_needs_a_path_and_a_pointer(self):
        ref = "references/core/advise.md"
        paths = {"idea": {"typical": {"always": ["SKILL.md", ref]}, "late": {"adds": ["references/core/self-check.md"]}}}
        named = "Follow `references/core/advise.md`, then `references/core/self-check.md`."
        for module in ("advise", "self-check"):
            self.assertEqual(load_problems("idea", module, paths, lambda s, e: named), [])
            self.assertEqual(len(load_problems("idea", module, paths, lambda s, e: "")), 1)
        paths["idea"] = {"typical": {"always": ["SKILL.md"]}, "late": {"adds": [ref]}}
        self.assertEqual(load_problems("idea", "advise", paths, lambda s, e: named),
                         [f"idea: load_paths.json omits {ref}"])


def fixture(name):
    return (FIXTURES / f"{name}.md").read_text(encoding="utf-8")


class AdviceReader(unittest.TestCase):
    # One change to a valid fixture, and the problem it must raise.
    BAD = {
        "no title": ("provisional", "# Advice: ", "# ", "title must be"),
        "a missing section": ("provisional", "## Recommendation\n", "", "sections must be"),
        "sections out of order": ("provisional", "## Question", "## View", "sections must be"),
        "no decision": ("english", "Should the shop open a weekend repair corner this year?\n", "", "no decision"),
        "unknown framing": ("english", "framed by: owner", "framed by: the board", "'framed by'"),
        "reframed without a date": ("provisional", " 2026-12-28\n- was", "\n- was", "'framed by'"),
        "unknown state": ("provisional", "state: provisional", "state: final", "state 'final'"),
        "unknown confidence": ("provisional", "how sure: low", "how sure: 80%", "'how sure'"),
        "confidence without a reason": ("english", "medium, because one trial day is on file", "medium", "'how sure'"),
        "a view resting on nothing": ("english", "- rests on: Twelve repairs were asked for on the trial day "
                                      "(measured, 2026-12-12): D-004\n", "", "'rests on' is empty"),
        "a rest without its record": ("provisional", "38 và 39: A-001", "38 và 39", "ends in no record"),
        "a rest ending in a figure": ("english", "2026-12-12): D-004", "2026-12-12): 12.5", "ends in no record"),
        "a nested rest without its record": ("recommended", "khách cũ: D-002", "khách cũ", "ends in no record"),
        "sure on beliefs alone": ("provisional", "how sure: low", "how sure: high", "must be low"),
        "nothing would change it": ("english", "- would change it: Two Saturdays in a row with fewer than five "
                                    "repairs\n", "", "'would change it'"),
        "an open point without its effect": ("english", " | Whether a full corner pays for itself", "", "Find out next"),
        "recommended without a choice": ("english", "Run one Saturday a month for three months. It costs less than a "
                                         "full corner and can be undone.\n", "", "empty while"),
        "a choice while provisional": ("recommended", "state: recommended", "state: provisional", "written while"),
        "a disagreement without its reason": ("english", "differs, because the owner values being open every weekend "
                                              "more than the rent", "differs", "'owner's decision'"),
        "history without a record": ("provisional", " (A-001)", "", "History: needs"),
        "history without a date": ("provisional", "- 2026-12-28: Làm", "- Làm", "History: needs"),
    }

    def test_valid_fixtures_pass(self):
        for path in sorted(FIXTURES.glob("*.md")):
            with self.subTest(path.name):
                self.assertEqual(advice_problems(path.read_text(encoding="utf-8")), [])

    def test_examples_pass(self):
        for path in [e / "advice.md" for e in sorted((ROOT / "examples").iterdir()) if e.is_dir()]:
            with self.subTest(path.parent.name):
                self.assertEqual(advice_problems(path.read_text(encoding="utf-8")), [])

    def test_bad_versions_report_the_problem(self):
        for name, (source, old, new, fragment) in self.BAD.items():
            with self.subTest(name):
                text = fixture(source)
                self.assertIn(old, text)
                problems = advice_problems(text.replace(old, new, 1))
                self.assertTrue(any(fragment in p for p in problems), problems)

    def test_history_only_grows(self):
        first, later = fixture("provisional"), fixture("recommended")
        self.assertEqual(history_problems(first, later), [])
        self.assertEqual(history_problems(first, first), [])
        line = next(l for l in later.splitlines() if l.startswith("- 2026-12-28: "))
        for name, text in {"edited": later.replace("khách kể họ", "nhân viên kể khách", 1),
                           "removed": later.replace(line + "\n", ""),
                           "a line put before it": later.replace(line, line.replace("12-28", "12-27") + "\n" + line)}.items():
            with self.subTest(name):
                self.assertEqual(history_problems(first, text), ["History: an earlier line was changed or removed"])
        self.assertEqual(history_problems(first, first + line.replace("12-28", "12-29") + "\n"),
                         ["History: a line was added while the question, the view and the recommendation stayed"])


CONSULTANT = HERE / "fixtures" / "ideas" / "consultant" / "001-giu-khach-mua-giay"
KEY = "advice_file: vibebiz\n"


class OwnFile(unittest.TestCase):
    """vibebiz changes only the advice.md its own record says it created, while it keeps its layout (security reviews of
    pull request 109, B2)."""

    def copy(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return Path(shutil.copytree(CONSULTANT, Path(tmp.name) / CONSULTANT.name))

    def drop_key(self, idea):
        state = idea / "coverage.md"
        text = state.read_text(encoding="utf-8")
        self.assertEqual(text.count(KEY), 1)
        state.write_text(text.replace(KEY, ""), encoding="utf-8")

    def test_no_layout_stands_in_for_the_record(self):
        idea = self.copy()
        self.assertTrue(in_use(idea))
        self.drop_key(idea)
        for text in (fixture("provisional"), (ROOT / "templates" / "idea" / "advice.md").read_text(encoding="utf-8"),
                     fixture("foreign/advice")):
            (idea / "advice.md").write_text(text, encoding="utf-8")
            self.assertFalse(in_use(idea))

    def test_a_file_put_in_place_of_ours_is_not_in_use(self):
        idea = self.copy()
        own = (idea / "advice.md").read_text(encoding="utf-8")
        for name, text in {"an owner's note": fixture("foreign/advice"), "another title": own.replace("# Advice:", "# Notes:", 1),
                           "a section gone": own.replace("## History", "## Lịch sử", 1), "an empty file": ""}.items():
            with self.subTest(name):
                self.assertNotEqual(text, own)
                (idea / "advice.md").write_text(text, encoding="utf-8")
                self.assertFalse(in_use(idea))
        # What the owner adds by hand to our layout leaves it ours.
        (idea / "advice.md").write_text(own + "\n## Ghi chú\n\nGọi lại chị Lan.\n", encoding="utf-8")
        self.assertTrue(in_use(idea))

    def test_a_record_without_its_file_is_no_file_in_use(self):
        idea = self.copy()
        (idea / "advice.md").unlink()
        self.assertFalse(in_use(idea))

    def test_every_committed_idea_with_the_file_has_the_record(self):
        ideas = [p.parent for top in ("examples", "scripts/checks/fixtures/ideas", "evals/persona/canned")
                 for p in (ROOT / top).rglob("advice.md")]
        self.assertGreaterEqual(len(ideas), 4)
        for idea in ideas:
            with self.subTest(idea.name):
                self.assertTrue(in_use(idea))

    def test_the_rule_stands_in_advise_and_its_users_point_to_it(self):
        rule = section("core/advise.md", "7. ")
        for part in ("`advice_file: vibebiz`", "create the file and write the key in the same step", "whatever it looks like",
                     "in a local folder and in Drive alike", "still in its own layout", "first line `# Advice:`",
                     "the five `##` headings of the template", "look before every update",
                     "**The key, but no file or another layout**", "Leave any file there unchanged, take the key out"):
            self.assertIn(part, rule)
        template = (ROOT / "templates" / "idea" / "advice.md").read_text(encoding="utf-8")
        self.assertTrue(template.startswith("# Advice:"))
        self.assertEqual([name for name, _ in advice_sections(template)[1]], SECTIONS)
        self.assertEqual([rel for rel in lines_with("write the key in the same step")], ["core/advise.md"])
        for rel, heading, pointer in (("core/specify.md", "6. ", "by its §7"), ("core/router.md", "The loop", "(advise §7)"),
                                      ("src/skills/continue/SKILL.md", "4. ", "`references/core/advise.md` §7")):
            with self.subTest(rel):
                self.assertIn(pointer, section(rel, heading))
        self.assertIn("core/advise.md §7", (ROOT / "templates" / "idea" / "coverage.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
