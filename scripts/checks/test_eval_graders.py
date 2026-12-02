"""Free checks on eval graders whose pattern can be tested without a paid run (spec 006)."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = (ROOT / "templates" / "idea" / "decisions.md").read_text(encoding="utf-8")

# Graders that must find no decided answer in a no-answer run (ask protocol §10).
NO_ANSWER_GRADERS = [
    "evals/workspace/no-answer-run/graders/nothing-decided.md",
    "evals/ask-protocol/no-answer-records-assumptions/graders/no-invented-answers.md",
]

ADDRESS_FORM = """
## D-001 — Cách xưng hô

- date: 2026-11-30
- type: answer
- text: Gọi người dùng là “mày”, tự xưng “tao”
- reason: Theo cách người dùng tự xưng trong tin nhắn, 2026-11-30
"""

INVENTED = """
## D-002 — Kênh nhắn tin

- date: 2026-11-30
- type: answer
- text: Nhắn qua Zalo
- reason: Đề xuất của vibebiz
"""


def grader_regex(rel):
    """Read `pattern` and `flags` from a regex grader's frontmatter (single-quoted YAML)."""
    text = (ROOT / rel).read_text(encoding="utf-8")
    front = text.split("---")[1]
    pattern = re.search(r"^pattern: '((?:[^']|'')*)'$", front, re.M).group(1).replace("''", "'")
    flags_m = re.search(r"^flags: '([a-z]*)'$", front, re.M)
    flags = 0
    for f in flags_m.group(1) if flags_m else "":
        flags |= {"m": re.M, "s": re.S, "i": re.I}[f]
    self_check = re.search(r"^match: '([a-z_]+)'$", front, re.M).group(1)
    return re.compile(pattern, flags), self_check


class NoAnswerGraderTests(unittest.TestCase):
    def test_fresh_template_is_not_a_decision(self):
        for rel in NO_ANSWER_GRADERS:
            rx, match = grader_regex(rel)
            self.assertEqual(match, "not_contains", rel)
            self.assertIsNone(rx.search(TEMPLATE), rel + " matches the template's own comment")

    def test_address_form_note_is_not_an_invented_answer(self):
        for rel in NO_ANSWER_GRADERS:
            rx, _ = grader_regex(rel)
            self.assertIsNone(rx.search(TEMPLATE + ADDRESS_FORM), rel)

    def test_an_answer_entry_is_caught(self):
        for rel in NO_ANSWER_GRADERS:
            rx, _ = grader_regex(rel)
            self.assertIsNotNone(rx.search(TEMPLATE + INVENTED), rel)
            self.assertIsNotNone(rx.search(TEMPLATE + ADDRESS_FORM + INVENTED), rel)


if __name__ == "__main__":
    unittest.main()
