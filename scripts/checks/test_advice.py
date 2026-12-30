"""The strategist's way of working (spec 014, FR-014 to FR-016, FR-025, FR-026).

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
"""

import json
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

from test_budgets import manifest  # noqa: E402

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


if __name__ == "__main__":
    unittest.main()
