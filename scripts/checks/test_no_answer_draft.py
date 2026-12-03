"""With nobody to answer, package exports a labelled draft instead of pausing (spec 006 FR-003).

Spec 006's first eval run (30/11/2026, routing/slides-request-to-package) wrote the floor
round as tagged skips and then paused, reading "skips every floor question" as a stop. The
package entry skill's summary named only the person-present pause; these checks keep the
no-answer branch next to it, where a run reads it first.

Spec 008: no module or skill outside `package`, `companions` and `help` offers an output
format (`NoFormatOfferBeforePackaging`).
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = (ROOT / "src" / "skills" / "package" / "SKILL.md").read_text(encoding="utf-8")
MODULE = (ROOT / "core" / "package.md").read_text(encoding="utf-8")


def section(text, heading):
    """The body of a `## heading` section, up to the next `## ` heading."""
    m = re.search(r"^## " + re.escape(heading) + r"\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        raise AssertionError("missing section: " + heading)
    return m.group(1)


class PackageSkillNoAnswerTests(unittest.TestCase):
    def test_readiness_summary_names_the_no_answer_draft(self):
        step1 = section(SKILL, "3. Package").split("\n2. ")[0]
        self.assertIn("nobody to answer", step1)
        self.assertIn("labelled draft", step1)

    def test_format_summary_names_the_no_answer_choice(self):
        step3 = section(SKILL, "3. Package").split("\n3. ")[1].split("\n4. ")[0]
        self.assertIn("nobody to answer", step3)

    def test_stop_list_says_a_no_answer_run_does_not_stop_there(self):
        stops = section(SKILL, "4. When it stops")
        self.assertIn("nobody to answer", stops.lower())
        self.assertIn("never pauses", stops)


class PackageModuleNoAnswerTests(unittest.TestCase):
    def test_rule_three_forbids_a_pause_with_nobody_to_answer(self):
        rules = section(MODULE, "1. Rules that hold in every step")
        rule3 = [l for l in rules.splitlines() if l.startswith("3. ")][0]
        self.assertIn("never pauses", rule3)
        self.assertIn("labelled draft", rule3)


# Spec 008 FR-025: the format is asked only when the user asks to package. These phrases are the
# format round's option labels (core/package.md §4) and the plain ways to ask for a format.
FORMAT_OFFER_RE = re.compile(
    r'artifact trên claude|trang web trong thư mục|định dạng nào|chọn định dạng'
    r'|which format|offer a format|choose a format|pick a format'
    r'|"(?:PDF|PowerPoint|Word|Google Slides|Google Docs)(?: \(Đề xuất\))?"',
    re.IGNORECASE,
)
# Exempt, and why: package asks the format round; companions offers the PowerPoint, Word and
# Google setup inside it; help describes what each format is when the user asks. The docs are
# outside core/ and src/skills/, so they are never scanned.
FORMAT_OFFER_EXEMPT = {"core/package.md", "core/companions.md"}
FORMAT_OFFER_EXEMPT_SKILLS = {"package", "help"}


def format_offer_hits(root):
    """`path:line: text` for every format-offer phrase outside the exempt files."""
    files = sorted((root / "core").glob("*.md"))
    files += [p for p in sorted((root / "src" / "skills").glob("*/SKILL.md"))
              if p.parent.name not in FORMAT_OFFER_EXEMPT_SKILLS]
    hits = []
    for path in files:
        rel = path.relative_to(root).as_posix()
        if rel in FORMAT_OFFER_EXEMPT:
            continue
        for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if FORMAT_OFFER_RE.search(line):
                hits.append(f"{rel}:{no}: {line.strip()[:120]}")
    return hits


class NoFormatOfferBeforePackaging(unittest.TestCase):
    def test_no_module_or_skill_offers_a_format_outside_package(self):
        self.assertEqual(format_offer_hits(ROOT), [])

    def test_the_phrases_match_the_format_round_labels(self):
        rounds = section(MODULE, "4. The format round")
        for label in ("Artifact trên Claude (Đề xuất)", "Trang web trong thư mục (Đề xuất)",
                      '"PDF"', '"PowerPoint"', '"Word"', '"Google Slides"', '"Google Docs"'):
            with self.subTest(label=label):
                self.assertIn(label, rounds)
                self.assertTrue(FORMAT_OFFER_RE.search(label), label)
        self.assertTrue(FORMAT_OFFER_RE.search("Anh/chị muốn định dạng nào cho bản trình bày?"))
        self.assertIsNone(FORMAT_OFFER_RE.search("asks for slides, a deck, a presentation file"))


if __name__ == "__main__":
    unittest.main()
