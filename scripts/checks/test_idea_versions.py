"""Whole idea folders through the real checks and the real pack command (spec 014 T018, SC-005, SC-006).

`fixtures/ideas/v0.2.2`: ideas as v0.2.2 leaves them, half way and packaged; `data.json` is what that version's pack
command wrote, and the page itself is left out because it is made again here.
`fixtures/ideas/consultant`: an idea made only by the rules of spec 014, whose owner decided against the advice.
Everything in them is fictional.

Run: python3 -m unittest test_idea_versions
"""

from __future__ import annotations

import re
import shutil
import tempfile
import unittest
from pathlib import Path

import package_check
from frontmatter import load
from test_advice import advice_problems, advice_sections, fields
from test_pack import ROOT, run
from test_workspace import check_idea_folder

IDEAS = Path(__file__).resolve().parent / "fixtures" / "ideas"
HALF_WAY = IDEAS / "v0.2.2" / "001-giam-don-giao-tre"
PACKAGED = IDEAS / "v0.2.2" / "002-phieu-ban-giao-ca"
CONSULTANT = IDEAS / "consultant" / "001-giu-khach-mua-giay"
LINKS = "# Liên kết tài liệu\n\n- Bản trình bày cho ban lãnh đạo (Artifact): chưa tạo\n- Bản trình bày trên Google Slides: chưa tạo\n"
PAGE = "exports/board-deck.html"


def words(*parts):
    return " ".join((ROOT.joinpath(*parts)).read_text(encoding="utf-8").split())


def files(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


def visible(page):
    """The text a reader of the page sees."""
    page = re.sub(r"<(script|style)\b.*?</\1>", " ", page, flags=re.S)
    return " ".join(re.sub(r"<[^>]+>", " ", page).split())


class Copy(unittest.TestCase):
    def copy(self, source):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        return Path(shutil.copytree(source, Path(tmp.name) / source.name))


class EarlierVersion(Copy):
    def test_both_folders_are_valid_without_the_new_file(self):
        for folder in (HALF_WAY, PACKAGED):
            with self.subTest(folder.name):
                self.assertEqual(check_idea_folder(folder), [])
                self.assertFalse((folder / "advice.md").exists())
                state, _ = load(folder / "coverage.md")
                self.assertNotEqual(state["categories"]["A"]["frameworks"], [])
                self.assertIn("[card: ", (folder / "spec.md").read_text(encoding="utf-8"))

    def test_its_export_passes_and_packs_with_nothing_rewritten(self):
        self.assertEqual(package_check.check_path(PACKAGED), [])
        self.assertEqual(package_check.check_path(PACKAGED, new_export=True), [])
        idea = self.copy(PACKAGED)
        before = files(idea)
        result = run("--idea", idea)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertRegex(result.stdout, r"(?m)^ok board-deck \d+$")
        after = files(idea)
        self.assertIn(PAGE, after)
        self.assertEqual({k: v for k, v in after.items() if k != PAGE}, before)

    def test_the_instructions_leave_it_as_it_is_until_the_owner_acts(self):
        resume = words("src", "skills", "continue", "SKILL.md")
        self.assertIn("**`advice.md` missing**, or not vibebiz's own: follow `references/core/advise.md` §7.", resume)
        self.assertIn("written from what its files hold, asking nothing they already answer", words("core", "advise.md"))
        self.assertIn("Change no export, decision or idea `status` for it, and no category status unless its section "
                      "contradicts it.", resume)
        check = words("core", "self-check.md")
        self.assertIn("An idea from an earlier version keeps its statuses until its section contradicts them.", check)
        self.assertIn("the option chosen in `## Alternatives` counts", check)


class Consultant(Copy):
    def test_the_idea_follows_the_new_rules_only(self):
        self.assertEqual(check_idea_folder(CONSULTANT), [])
        self.assertEqual(advice_problems((CONSULTANT / "advice.md").read_text(encoding="utf-8")), [])
        self.assertNotIn("[card:", (CONSULTANT / "spec.md").read_text(encoding="utf-8"))
        categories = load(CONSULTANT / "coverage.md")[0]["categories"]
        self.assertEqual({c for c, v in categories.items() if v["status"] == "missing"}, set("GHIJNO"))
        for value in categories.values():
            if value["status"] == "deferred":
                self.assertTrue(value["reason"].startswith("không ảnh hưởng quyết định này: "), value["reason"])

    def test_it_packages_as_a_deck_for_the_owners_decision(self):
        idea = self.copy(CONSULTANT)
        first = run("--idea", idea)
        self.assertIn("links: exports/links.md is not written yet", first.stdout)
        (idea / "exports" / "links.md").write_text(LINKS, encoding="utf-8")
        result = run("--idea", idea)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertRegex(result.stdout, r"(?m)^ok board-deck \d+$")
        self.assertEqual(package_check.check_path(idea, new_export=True), [])
        self.assertEqual(run("--verify", "--idea", idea).returncode, 0)

        page = (idea / PAGE).read_text(encoding="utf-8")
        seen = visible(page)
        self.assertIn("để làm ứng dụng tích điểm trong sáu tháng", seen, "the owner's decision")
        self.assertLess(seen.index("Đích đến là"), seen.index("Trong 100 khách"), "the order of the argument")
        self.assertIn("Đã cân nhắc giữ đủ cỡ", seen, "the options weighed")
        self.assertIn("Rủi ro lớn nhất", seen)
        self.assertNotIn("bản nháp", seen.lower())
        self.none_of_the_advice(page, seen)

        (idea / "advice.md").unlink()
        run("--idea", idea)
        self.assertEqual((idea / PAGE).read_text(encoding="utf-8"), page, "the command never reads advice.md")

    def none_of_the_advice(self, page, seen):
        """No sentence of the view, the recommendation, the disagreement or the history stands in the page or its data."""
        body = dict(advice_sections((CONSULTANT / "advice.md").read_text(encoding="utf-8"))[1])
        advice, after = fields(body["Recommendation"])
        decision = " ".join(after["owner's decision"])
        self.assertTrue(decision.startswith("D-002 differs, "), decision)
        said = [advice, fields(body["View"])[0], decision.split("vì ", 1)[1]] + [
            part for line in body["History"] for part in re.split(r": | → |, vì ", line)[1:]]
        for sentence in (s.strip() for text in said for s in re.split(r"(?<=\.)\s", text)):
            with self.subTest(sentence):
                self.assertNotIn(sentence.rstrip(".").lower(), page.lower())
        self.assertNotIn("vibebiz", seen.lower())
        self.assertNotIn("advice.md", page)

    def test_its_method_fails_without_a_record_behind_it(self):
        idea = self.copy(CONSULTANT)
        (idea / "exports" / "links.md").write_text(LINKS, encoding="utf-8")
        state = idea / "coverage.md"
        text = state.read_text(encoding="utf-8")
        self.assertIn('pre-mortem: "D-003, A-002"', text)
        state.write_text(text.replace("D-003, A-002", "D-099"), encoding="utf-8")
        result = run("--idea", idea)
        self.assertEqual(result.returncode, 1)
        self.assertIn("untraced-framework:", result.stdout)
        self.assertIn("D-099", result.stdout)
        self.assertFalse((idea / PAGE).exists())


class WhereGapsGo(unittest.TestCase):
    """One table decides what holds an output back; every module that finds a gap sorts by it."""

    def test_every_module_points_at_the_table(self):
        for parts in (("core", "package.md"), ("core", "checklist.md"), ("core", "analyze.md"),
                      ("core", "router", "findings-from-analyze.md")):
            with self.subTest(parts[-1]):
                self.assertTrue(re.search(r"self-check(?:\.md`)?[^.]{0,80}§3", words(*parts)), "names the table of self-check §3")

    def test_a_gap_reaches_the_owner_once(self):
        check = words("core", "self-check.md")
        self.assertIn("in one round, highest effect first, at most four questions", check)
        self.assertIn("**A gap goes to the owner once**, whichever module finds it", check)
        self.assertIn("**Only gaps asked already**: ask section 2, step 4's question, with the draft recommended.",
                      words("core", "package.md"))

    def test_a_deck_alone_never_waits_for_the_builders(self):
        package = words("core", "package.md")
        self.assertIn("a deck alone never asks these questions and never waits for them", package)
        self.assertIn("at most two rounds of up to four questions", package)

    def test_progress_is_a_view_and_not_a_score(self):
        for parts in (("src", "skills", "status", "SKILL.md"), ("src", "skills", "status", "read-without-shell.md"),
                      ("core", "working-page.md"), ("core", "working-page", "recap.md"), ("core", "router", "close-the-run.md")):
            with self.subTest("/".join(parts)):
                self.assertEqual(re.findall(r"\d+/15|Mức rõ|\bof 15\b", words(*parts)), [])
        table = words("src", "skills", "status", "SKILL.md")
        self.assertLess(table.index("Nhận định hiện tại"), table.index("Bước tiếp theo"))


if __name__ == "__main__":
    unittest.main()
