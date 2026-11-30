"""With nobody to answer, package exports a labelled draft instead of pausing (spec 006 FR-003).

Spec 006's first eval run (30/11/2026, routing/slides-request-to-package) wrote the floor
round as tagged skips and then paused, reading "skips every floor question" as a stop. The
package entry skill's summary named only the person-present pause; these checks keep the
no-answer branch next to it, where a run reads it first.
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


if __name__ == "__main__":
    unittest.main()
