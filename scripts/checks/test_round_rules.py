"""Tests for the question-round rules check (T024, scripts/checks/round_rules.py)."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import round_rules  # noqa: E402

FIX = HERE / "fixtures" / "round_rules"
VALID = FIX / "valid"


def run(case, workspace=None):
    """Check a fixture: rounds from `case`, workspace from `workspace` (default: the case itself)."""
    base = FIX / (workspace or case)
    rounds = round_rules.load_rounds(FIX / case / "rounds.json")
    return round_rules.check(base / "workspace", rounds)


class ValidTests(unittest.TestCase):
    def test_valid_round_set_has_no_problems(self):
        self.assertEqual(run("valid"), [])

    def test_trace_builds_rounds_and_passes_structure_and_write_back(self):
        lines = (VALID / "trace.jsonl").read_text(encoding="utf-8").splitlines()
        rounds = round_rules.rounds_from_trace(lines, "2026-11-12")
        self.assertEqual([len(r["questions"]) for r in rounds], [4, 2])
        self.assertEqual(round_rules.check(VALID / "workspace", rounds), [])

    def test_cli_exit_codes(self):
        script = str(HERE / "round_rules.py")
        ok = subprocess.run([sys.executable, script, str(VALID / "workspace"), "--rounds",
                             str(VALID / "rounds.json")], capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        bad = FIX / "invalid_other_option"
        fail = subprocess.run([sys.executable, script, str(VALID / "workspace"), "--rounds",
                               str(bad / "rounds.json")], capture_output=True, text=True)
        self.assertEqual(fail.returncode, 1)
        self.assertIn("forbidden option", fail.stdout)


class StructureTests(unittest.TestCase):
    def expect(self, case, text):
        problems = run(case, "valid")
        self.assertTrue(any(text in p for p in problems), f"{case}: {problems}")

    def test_five_questions(self):
        self.expect("invalid_five_questions", "5 questions (at most 4)")

    def test_one_option(self):
        self.expect("invalid_one_option", "1 options (two to four)")

    def test_five_options(self):
        self.expect("invalid_five_options", "5 options (two to four)")

    def test_recommended_not_first(self):
        self.expect("invalid_not_recommended_first", "first option is not marked as recommended")
        self.expect("invalid_not_recommended_first", "recommended marker on a later option")

    def test_no_recommended(self):
        self.expect("invalid_no_recommended", "first option is not marked as recommended")

    def test_other_option(self):
        self.expect("invalid_other_option", "forbidden option 'Khác'")

    def test_none_option(self):
        self.expect("invalid_none_option", "forbidden option 'None'")

    def test_legit_yes_no_labels_are_not_flagged(self):
        rounds = [{"date": "2026-11-12", "questions": [
            {"question": "Q?", "options": ["Có (Khuyến nghị)", "Không"]}]}]
        self.assertEqual(round_rules.check_structure(rounds), [])


class SkipTests(unittest.TestCase):
    def test_skipped_category_changed(self):
        problems = run("invalid_skip_changed")
        self.assertTrue(any("category D changed from missing to partial" in p for p in problems), problems)

    def test_skipped_written_as_answer(self):
        problems = run("invalid_skip_as_answer")
        self.assertTrue(any("skipped question is written as an answer" in p for p in problems), problems)

    def test_all_skipped_round_without_offer(self):
        problems = run("invalid_all_skipped_no_offer", "valid")
        self.assertTrue(any("does not offer pause and draft" in p for p in problems), problems)


class ExportBeforeRoundTests(unittest.TestCase):
    """Spec 006 IR-9 / T013: no write under exports/ before the first question round while a person is present."""

    def lines(self, case):
        return (FIX / case / "trace.jsonl").read_text(encoding="utf-8").splitlines()

    def test_export_before_any_round_is_flagged(self):
        problems = round_rules.exports_before_round(self.lines("invalid_export_first"))
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("exports/data.json written before the first question round", problems[0])

    def test_export_after_a_tool_round_passes(self):
        self.assertEqual(round_rules.exports_before_round(self.lines("valid_export_after_round")), [])

    def test_a_plain_text_intake_reply_is_not_a_round(self):
        reply = json.dumps({"type": "user", "message": {"role": "user", "content": "Tuần trước, ở cửa hàng Quận 3. Làm luôn đi."}})
        lines = self.lines("invalid_export_first")
        self.assertEqual(len(round_rules.exports_before_round(lines[:4] + [reply] + lines[4:])), 1)

    def test_an_edit_under_exports_counts_too(self):
        edit = json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Edit", "input": {
            "file_path": "specs/001-dinh-gia-may-cu/exports/links.md", "old_string": "a", "new_string": "b"}}]}})
        self.assertIn("exports/links.md", round_rules.exports_before_round([edit])[0])

    def test_nobody_to_answer_disables_the_rule(self):
        self.assertEqual(round_rules.exports_before_round(self.lines("invalid_export_first"), nobody=True), [])

    def test_cli_trace_reports_the_export(self):
        script = str(HERE / "round_rules.py")
        trace = str(FIX / "invalid_export_first" / "trace.jsonl")
        out = subprocess.run([sys.executable, script, str(VALID / "workspace"), "--trace", trace,
                              "--date", "2026-11-12"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 1)
        self.assertIn("before the first question round", out.stdout)
        out = subprocess.run([sys.executable, script, str(VALID / "workspace"), "--trace", trace,
                              "--date", "2026-11-12", "--nobody"], capture_output=True, text=True)
        self.assertNotIn("before the first question round", out.stdout)


class SignpostTests(unittest.TestCase):
    """Spec 006 IR-8 / T027: a card round opens with "Bước n/m: <plain goal>"."""

    QUESTION = {"question": "Vì sao khách bỏ về?", "options": ["Giá lệch (Đề xuất)", "Hết hàng"]}

    def round(self, **extra):
        return [{"date": "2026-11-30", "questions": [dict(self.QUESTION)], **extra}]

    def test_a_card_round_without_a_signpost_is_flagged(self):
        problems = round_rules.check_signposts(self.round(card="five-whys"))
        self.assertEqual(problems, ["round 1: card round (five-whys) does not open with 'Bước n/m: …'"])

    def test_a_signpost_lead_line_passes(self):
        self.assertEqual(round_rules.check_signposts(
            self.round(card="five-whys", lead="Bước 1/3: tìm gốc vấn đề (5 Whys)")), [])

    def test_the_first_question_line_may_carry_the_signpost(self):
        rounds = self.round(card="five-whys")
        rounds[0]["questions"][0]["question"] = "Bước 2/3: tìm gốc vấn đề\nVì sao khách bỏ về?"
        self.assertEqual(round_rules.check_signposts(rounds), [])

    def test_a_step_past_the_total_is_flagged(self):
        problems = round_rules.check_signposts(self.round(card="five-whys", lead="Bước 4/3: tìm gốc vấn đề"))
        self.assertEqual(problems, ["round 1: signpost step 4 is past its total 3"])

    def test_a_round_without_a_card_is_not_checked(self):
        self.assertEqual(round_rules.check_signposts(self.round()), [])

    def test_check_runs_the_signpost_rule(self):
        rounds = round_rules.load_rounds(VALID / "rounds.json")
        rounds[0]["card"] = "five-whys"
        self.assertIn("round 1: card round (five-whys) does not open with 'Bước n/m: …'",
                      round_rules.check(VALID / "workspace", rounds))


class WriteBackTests(unittest.TestCase):
    def test_nothing_written(self):
        problems = run("invalid_no_write_back")
        self.assertTrue(any("no '### Session 2026-11-12'" in p for p in problems), problems)

    def test_missing_answer(self):
        problems = run("invalid_answer_missing")
        self.assertTrue(any("answer not written" in p for p in problems), problems)

    def test_empty_next_step(self):
        problems = run("invalid_no_next_step")
        self.assertTrue(any("next_step is empty" in p for p in problems), problems)

    def test_budget_counter_not_updated(self):
        problems = run("invalid_budget_not_updated")
        self.assertTrue(any("budget_rounds_used" in p for p in problems), problems)

    def test_floor_and_card_tags_are_not_part_of_the_question(self):
        text = ("## Clarifications\n\n### Session 2026-11-30\n\n"
                "- Q: Đo kết quả bằng gì? → A: Tỉ lệ chốt thu cũ [floor: measure]\n"
                "- Skipped: Cách rẻ hơn có đủ không? [floor: cheaper]\n"
                "- Q: Vì sao khách bỏ về? → A: Giá lệch [card: five-whys] [floor: failure]\n")
        self.assertEqual(round_rules.clarification_sessions(text), {"2026-11-30": {
            "answered": ["Đo kết quả bằng gì?", "Vì sao khách bỏ về?"],
            "skipped": ["Cách rẻ hơn có đủ không?"]}})

    def test_example_comment_in_template_is_ignored(self):
        text = (VALID / "workspace/specs/001-nhac-khach-quay-lai/spec.md").read_text(encoding="utf-8")
        self.assertNotIn("not a real one", json.dumps(round_rules.clarification_sessions(text)))


if __name__ == "__main__":
    unittest.main()
