"""User-facing words name a tech team only where the user chose the document (spec 011 T010).

specs/011-review-decks/contracts/package-forms.md "Words": text the user reads
names a tech team, a tech review or the tech document only in the format
question, the document itself and messages about it once chosen, recording a
tech review the user reports, and docs and `help` explaining the choice.

Plain text search, no parser: every quoted string ("…", “…”, and '…' in code)
in the scanned files is a user-facing candidate; one that names a tech team
must match an entry of ALLOWED for its file.

docs/ (T030) is prose a person reads, so every line counts, not only quoted
strings: a line that names a tech team must sit under a heading listed in
ALLOWED_DOCS for its file, a section that explains the choice, the document,
its label or the tech review the user reports. README is reviewed by hand at
release. Run: python3 -m unittest test_tech_mentions (from scripts/checks).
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


# (file under docs/, text of the nearest heading above the line, reason). A
# docs line naming a tech team is allowed when its file matches and its nearest
# heading contains the text.
ALLOWED_DOCS = (
    ("docs/admin-setup.md", "vibebiz (installed plugin)", "the admin snippet explains the optional document"),
    ("docs/commands.md", "/vibebiz:continue", "recording a tech review the user reports, only with the document"),
    ("docs/commands.md", "/vibebiz:package", "the packaging question and the document once chosen"),
    ("docs/commands.md", "/vibebiz:status", "the review state, shown only with the document"),
    ("docs/commands.md", "Trạng thái của một ý tưởng", "the next step after approval and the estimate label, only with the document"),
    ("docs/commands.md", "/vibebiz:help", "an example question about the estimate label"),
    ("docs/faq.md", "1. vibebiz là gì", "what vibebiz delivers, naming the document as an option"),
    ("docs/faq.md", "8. Nhãn", "the estimate label, only with the document"),
    ("docs/faq.md", "20. Vì sao mỗi bản trình bày một màu", "the colour of the document, made only when chosen"),
    ("docs/framework-map.md", "Các phương pháp nối với nhau thế nào",
     "generated from the cards: a recorded tech review re-runs a card"),
    ("docs/glossary.md", "Tài liệu cho đội kỹ thuật", "defines the optional document"),
    ("docs/glossary.md", "Bản sao yêu cầu tương thích Spec Kit", "the snapshot, kept with or without the document"),
    ("docs/glossary.md", "Chưa qua kỹ thuật thẩm định", "defines the estimate label, only with the document"),
    ("docs/questions.md", "faq.md", "generated list of the FAQ headings"),
    ("docs/questions.md", "glossary.md", "generated list of the glossary headings"),
    ("docs/questions.md", "reading-outputs.md", "generated list of the reading-outputs headings"),
    ("docs/quick-start.md", "5. Xem tổng quan", "the review state, shown only with the document"),
    ("docs/quick-start.md", "6. Đóng gói", "the packaging question and the document once chosen"),
    ("docs/quick-start.md", "7. Báo cáo kết quả", "reporting a tech review, only with the document"),
    ("docs/reading-outputs.md", "Đọc các tài liệu vibebiz tạo ra", "introduces the deck and the optional document"),
    ("docs/reading-outputs.md", "Bản trình bày cho ban lãnh đạo", "how the deck's pictures show in the document, when chosen"),
    ("docs/reading-outputs.md", "Tài liệu cho đội kỹ thuật", "the document itself"),
    ("docs/reading-outputs.md", "Bản sao yêu cầu tương thích với Spec Kit", "the snapshot, kept with or without the document"),
    ("docs/reading-outputs.md", "Các nhãn bạn sẽ gặp", "the estimate label, only with the document"),
    ("docs/reading-outputs.md", "Tính nhất quán của con số", "figures shared with the document, when chosen"),
    ("docs/reading-outputs.md", "Trang ý tưởng khác", "the working page against the packaged views"),
    ("docs/reading-outputs.md", "Các định dạng hỗ trợ", "formats of the document, when chosen"),
    ("docs/reading-outputs.md", "Cập nhật kết quả sau buổi trình", "reporting a tech review, only with the document"),
    ("docs/reading-outputs.md", "Trang mục lục ý tưởng", "the review state and link, only with the document"),
    ("docs/workflow.md", "vibebiz hỏi ý tưởng của bạn như thế nào", "the journey, naming the tech review as conditional"),
    ("docs/workflow.md", "Các phương pháp quản trị có sẵn", "where framework names show, the document when chosen"),
)


def doc_hits():
    """(relative path, line number, nearest heading) for every docs line naming a tech team."""
    found = []
    for path in sorted((ROOT / "docs").rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        heading = ""
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("#"):
                heading = line.lstrip("#").strip()
            if TECH.search(line):
                found.append((rel, number, heading))
    return found


def doc_allowed(rel, heading):
    return [entry for entry in ALLOWED_DOCS if entry[0] == rel and entry[1] in heading]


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

    def test_docs_mention_only_in_allowed_sections(self):
        stray = [f"{rel}:{n} under '{heading}'" for rel, n, heading in doc_hits() if not doc_allowed(rel, heading)]
        self.assertEqual(stray, [], "docs name a tech team outside a section that explains the choice "
                         "(reword to 'người triển khai', move it behind the choice, or add an entry with its reason)")

    def test_every_allowed_docs_entry_is_used(self):
        used = {entry for rel, _, heading in doc_hits() for entry in doc_allowed(rel, heading)}
        unused = [f"{f}: {h}" for f, h, _ in ALLOWED_DOCS if (f, h, _) not in used]
        self.assertEqual(unused, [], "allowed docs entries that match nothing any more")
        for rel, _, reason in ALLOWED_DOCS:
            self.assertTrue(reason.strip(), rel)
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_the_search_finds_a_planted_mention(self):
        line = 'Nói: "Gửi cho đội kỹ thuật xem"'
        self.assertTrue(any(TECH.search(m.group(1)) for p in QUOTED for m in p.finditer(line)))


if __name__ == "__main__":
    unittest.main()
