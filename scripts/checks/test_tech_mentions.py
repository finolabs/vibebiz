"""User-facing words name a tech team only where the user chose the document (spec 011 T010).

specs/011-review-decks/contracts/package-forms.md "Words": text the user reads
names a tech team, a tech review or the tech document only in the format
question, the document itself and messages about it once chosen, recording a
tech review the user reports, and docs and `help` explaining the choice.

Plain text search, no parser: every quoted string ("…", “…”, and '…' in code)
in the scanned files is a user-facing candidate; one that names a tech team
must match an entry of ALLOWED for its file. docs/ and README are a later
stage (T030). Run: python3 -m unittest test_tech_mentions (from scripts/checks).
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

SCANNED = (
    ("core", "**/*.md"),
    ("src/skills", "**/*.md"),
    ("src/templates/exports/parts", "**/*.js"),
    ("src/templates/exports/parts", "**/*.json"),
    ("templates/workspace", "*.html"),
    ("templates/workspace", "*.py"),
    ("templates/workspace", "*.md"),
)

TECH = re.compile(
    r"đội kỹ thuật|bên kỹ thuật|tài liệu kỹ thuật|kỹ thuật thẩm định|thẩm định kỹ thuật|kỹ thuật đã|"
    r"tech[- ]team|tech[- ]review|"
    r"tech document|technical team|dev(elopment)? team",
    re.I,
)
QUOTED = (re.compile(r'"([^"\n]{3,})"'), re.compile(r"“([^”\n]{3,})”"))
CODE_QUOTED = re.compile(r"'([^'\n]{3,})'")

# (file, text inside the quoted string, reason). A hit is allowed when its
# file matches and the quoted string contains the text.
ALLOWED = (
    # The format question and its answer (package-forms.md "The question").
    ("core/package.md", "Tài liệu riêng cho đội kỹ thuật", "the format question's answer"),
    ("core/package.md", "tài liệu cho đội kỹ thuật", "the document's name once chosen, and the user asking for it by name"),
    # The document itself and messages about it once chosen.
    ("core/export-guidelines.md", "not tech-reviewed", "the estimate label, only with the document"),
    ("core/export-guidelines.md", "chưa qua kỹ thuật thẩm định", "the estimate label, only with the document"),
    ("core/package-branches.md", "chưa qua kỹ thuật thẩm định", "the estimate label in a chosen document's copy"),
    ("core/plan.md", "not tech-reviewed", "says the label belongs only to a package with the document"),
    ("core/working-page.md", "not tech-reviewed", "the estimate label, only while tech_view is true"),
    ("core/outcomes/board.md", "đội kỹ thuật", "next step after approval, only when tech_view is true"),
    ("core/workspace/table-of-contents.md", "Tài liệu cho đội kỹ thuật", "the document's link, listed only when tech_view is true"),
    ("core/workspace/table-of-contents.md", "Tech document", "the document's link, listed only when tech_view is true"),
    ("templates/workspace/vibebiz_ws.py", "Tài liệu cho đội kỹ thuật", "the document's link, listed only when tech_view is true"),
    ("templates/workspace/vibebiz_ws.py", "Tech document", "the document's link, listed only when tech_view is true"),
    ("templates/workspace/vibebiz_ws.py", "kỹ thuật thẩm định", "the review state, shown only when tech_view is true"),
    ("templates/workspace/vibebiz_ws.py", "tech-review", "the review state, shown only when tech_view is true"),
    ("templates/workspace/index.html", "kỹ thuật thẩm định", "the review badge, drawn only when estimate_status is set"),
    ("templates/workspace/index.html", "tech-reviewed", "the review state's data value"),
    ("src/skills/status/read-without-shell.md", "kỹ thuật thẩm định", "the review state, shown only when tech_view is true"),
    # Template part words: core/part.js draws each only when the data holds
    # `tech` (techOff false) or inside the document; the rest are data values.
    ("src/templates/exports/parts/core/part.js", "đội kỹ thuật", "drawn only when the package holds the document"),
    ("src/templates/exports/parts/core/part.js", "tech team", "drawn only when the package holds the document"),
    ("src/templates/exports/parts/core/part.js", "tech document", "drawn only when the package holds the document"),
    ("src/templates/exports/parts/core/part.js", "kỹ thuật thẩm định", "the estimate label, drawn only with the document"),
    ("src/templates/exports/parts/core/part.js", "tech-reviewed", "the estimate label and the review state's data value"),
    ("src/templates/exports/parts/view-working/part.js", "tech-reviewed", "the review state's data value"),
    # Recording a tech review the user reports (core/outcomes/tech-review.md),
    # and help explaining it.
    ("core/outcomes/tech-review.md", "kỹ thuật thẩm định", "recording a tech review the user reports"),
    ("src/skills/continue/SKILL.md", "kỹ thuật", "recording a tech review the user reports"),
    ("src/skills/help/situation-map.md", "kỹ thuật thẩm định", "help: reporting a tech review"),
)


def files():
    seen = set()
    for base, pattern in SCANNED:
        for path in sorted((ROOT / base).glob(pattern)):
            if path.is_file() and path not in seen:
                seen.add(path)
                yield path


def hits():
    """(relative path, line number, quoted text) for every quoted string naming a tech team."""
    found = []
    for path in files():
        rel = path.relative_to(ROOT).as_posix()
        patterns = QUOTED + ((CODE_QUOTED,) if path.suffix in (".js", ".py", ".html") else ())
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for pattern in patterns:
                for match in pattern.finditer(line):
                    if TECH.search(match.group(1)):
                        found.append((rel, number, match.group(1)))
    return found


def allowed(rel, text):
    return [entry for entry in ALLOWED if entry[0] == rel and entry[1].lower() in text.lower()]


class TechMentions(unittest.TestCase):
    def test_mentions_only_in_allowed_places(self):
        stray = [f"{rel}:{n}: {text}" for rel, n, text in hits() if not allowed(rel, text)]
        self.assertEqual(stray, [], "a tech team named outside the allowed places "
                         "(reword, move behind the choice, or add an entry with its reason)")

    def test_every_allowed_entry_is_used(self):
        used = {entry for rel, _, text in hits() for entry in allowed(rel, text)}
        unused = [f"{f}: {t}" for f, t, _ in ALLOWED if (f, t, _) not in used]
        self.assertEqual(unused, [], "allowed entries that match nothing any more")

    def test_every_entry_has_a_reason(self):
        for rel, _, reason in ALLOWED:
            self.assertTrue(reason.strip(), rel)
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_the_search_finds_a_planted_mention(self):
        line = 'Nói: "Gửi cho đội kỹ thuật xem"'
        self.assertTrue(any(TECH.search(m.group(1)) for p in QUOTED for m in p.finditer(line)))


if __name__ == "__main__":
    unittest.main()
