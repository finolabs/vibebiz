"""Tests for score.py on canned workspaces (spec 001 T097).

python3 -m unittest discover -s evals/persona -p 'test_score.py' -v
"""

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import score  # noqa: E402

FIXTURE = json.loads((HERE.parents[1] / "evals" / "fixtures" / "fashion-1-loyalty.json").read_text(encoding="utf-8"))
CANNED = HERE / "canned"


class Readiness(unittest.TestCase):
    def test_ready_with_sized_m_and_deferred_with_reason(self):
        ready, unmet = score.readiness(CANNED / "ready" / "specs" / "001-tich-diem-khach-quen" / "coverage.md")
        self.assertTrue(ready, unmet)

    def test_not_ready_names_each_gap(self):
        ready, unmet = score.readiness(CANNED / "not-ready" / "specs" / "001-tich-diem-khach-quen" / "coverage.md")
        self.assertFalse(ready)
        # D must be clear, H is deferred without a reason, M is not sized
        self.assertEqual(unmet, ["D:partial", "H:deferred", "M:missing"])


class ReadinessWaiting(unittest.TestCase):
    """Plan with what you have: a category waiting only on someone else's answer is settled."""

    def workspace(self, idea_status, d_status, owner):
        import shutil, tempfile
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp)
        src = CANNED / "ready" / "specs" / "001-tich-diem-khach-quen"
        dst = tmp / "001"
        shutil.copytree(src, dst)
        cov = dst / "coverage.md"
        text = cov.read_text(encoding="utf-8")
        text = re.sub(r"(?m)^status: \S+", f"status: {idea_status}", text, count=1)
        text = re.sub(r"(?m)^(  D: \{status: )\w+", rf"\g<1>{d_status}", text, count=1)
        text = re.sub(r"(?m)^(  H: \{status: )\w+", r"\g<1>partial", text, count=1)
        cov.write_text(text, encoding="utf-8")
        (dst / "open-questions.md").write_text(
            "# Open questions\n\n## Q-001\n\n- text: Giá?\n- owner: " + owner + "\n- category: D\n- status: open\n\n"
            "## Q-002\n\n- text: Cổng nối?\n- owner: Bộ phận IT\n- category: H\n- status: open\n", encoding="utf-8")
        return cov

    def test_waiting_on_someone_else_is_settled(self):
        self.assertEqual(score.readiness(self.workspace("ready", "partial", "nhà cung cấp")), (True, []))

    def test_a_waiting_category_needs_the_idea_marked_ready(self):
        self.assertEqual(score.readiness(self.workspace("clarifying", "partial", "nhà cung cấp")),
                         (False, ["status:clarifying"]))

    def test_any_waiting_category_needs_the_idea_marked_ready(self):
        cov = self.workspace("clarifying", "clear", "nhà cung cấp")
        text = cov.read_text(encoding="utf-8")
        text = re.sub(r"(?m)^(  H: \{status: )\w+", r"\g<1>deferred", text, count=1)
        text = re.sub(r"(?m)^(  K: \{status: )\w+", r"\g<1>partial", text, count=1)
        cov.write_text(text, encoding="utf-8")
        (cov.parent / "open-questions.md").write_text(
            "# Open questions\n\n## Q-001\n\n- text: Có cần đồng ý của khách?\n- owner: Bộ phận pháp chế\n"
            "- category: K\n- status: open\n", encoding="utf-8")
        self.assertEqual(score.readiness(cov), (False, ["status:clarifying"]))

    def test_a_question_the_user_owns_is_not_waiting(self):
        self.assertEqual(score.readiness(self.workspace("ready", "partial", "user")), (False, ["D:partial"]))

    def test_what_only_the_builders_need_never_holds_the_idea_back(self):  # self-check §3
        cov = self.workspace("ready", "clear", "nhà cung cấp")
        (cov.parent / "open-questions.md").unlink()
        text = cov.read_text(encoding="utf-8")
        for code, status in (("G", "missing"), ("H", "partial"), ("J", "missing"), ("E", "partial"), ("O", "partial")):
            text = re.sub(rf"(?m)^(  {code}: \{{status: )\w+", rf"\g<1>{status}", text, count=1)
        cov.write_text(text, encoding="utf-8")
        self.assertEqual(score.readiness(cov), (True, []))

    def test_the_four_that_always_matter_cannot_be_put_aside(self):  # self-check §2
        cov = self.workspace("ready", "clear", "nhà cung cấp")
        text = re.sub(r"(?m)^  K: .*$", '  K: {status: deferred, reason: "không ảnh hưởng quyết định này: x", '
                      'prerequisites: [], filled_by: null, frameworks: [], updated: 2026-11-26}', cov.read_text(encoding="utf-8"))
        cov.write_text(text, encoding="utf-8")
        self.assertEqual(score.readiness(cov), (False, ["K:deferred"]))

    def test_an_empty_owner_is_not_waiting(self):
        self.assertEqual(score.readiness(self.workspace("ready", "partial", "")), (False, ["D:partial"]))

    def test_an_owner_that_only_starts_like_the_user_is_someone_else(self):
        self.assertEqual(score.readiness(self.workspace("ready", "partial", "user's manager")), (True, []))


class ReadinessEdges(unittest.TestCase):
    def cov(self, case):
        return CANNED / case / "specs" / "001-tich-diem-khach-quen" / "coverage.md"

    def test_a_crisis_is_never_ready(self):
        self.assertEqual(score.readiness(self.cov("chaotic")), (False, ["crisis"]))

    def test_f_must_be_clear_when_the_idea_involves_ai(self):
        self.assertEqual(score.readiness(self.cov("f-deferred")), (True, []))
        self.assertEqual(score.readiness(self.cov("f-deferred"), involves_ai=True), (False, ["F:deferred"]))

    def test_malformed_coverage_is_not_ready_and_names_the_error(self):
        ready, unmet = score.readiness(self.cov("malformed"))
        self.assertFalse(ready)
        self.assertTrue(unmet[0].startswith("coverage.md unreadable:"), unmet)
        result = score.score_workspace(CANNED / "malformed", FIXTURE)  # scoring still runs
        self.assertFalse(result["ready"])
        self.assertEqual(result["facts"]["preserved"], 8)

    def test_fixtures_say_whether_the_idea_involves_ai(self):
        for path in sorted((HERE.parents[1] / "evals" / "fixtures").glob("*.json")):
            self.assertIsInstance(json.loads(path.read_text(encoding="utf-8")).get("involves_ai"), bool, path.name)


class Quantities(unittest.TestCase):
    def test_units_normalize(self):
        q = score.quantities("18% trong ba tháng, 6.000.000 đ, 0,4 tỷ đồng, 40 giờ, khách 25-40 tuổi")
        for item in [("pct", 18.0), ("days", 90.0), ("money", 6e6), ("money", 4e8),
                     ("hours", 40.0), ("count", 25.0), ("count", 40.0)]:
            self.assertIn(item, q)

    def test_paraphrased_duration_matches(self):
        self.assertTrue(score.fact_numbers_present("trong 90 ngày", "trong ba tháng"))
        self.assertFalse(score.fact_numbers_present("trong 90 ngày", "trong 9 tuần"))

    def test_words_that_are_not_units_are_ignored(self):
        self.assertEqual(score.quantities("6 trong số khách"), {("count", 6.0)})
        self.assertEqual(score.quantities("năm đầu"), set())


class QuantityEdges(unittest.TestCase):
    def test_vnd_with_d_bar(self):
        self.assertIn(("money", 6e6), score.quantities("6.000.000 VNĐ mỗi tháng"))

    def test_dates_and_record_ids_are_not_quantities(self):
        text = "D-019, Q-004 và SC-001 ngày 2026-11-27, 27/11/2026, khoảng 5/2027"
        self.assertEqual(score.quantities(text), set())

    def test_values_are_rounded_before_comparing(self):
        self.assertTrue(score.fact_numbers_present("ngân sách 0,3 tỷ", "300 triệu đồng"))

    def test_a_count_matches_only_a_count(self):
        self.assertTrue(score.fact_numbers_present("34 cửa hàng", "ở 34 cửa hàng"))
        self.assertFalse(score.fact_numbers_present("34 cửa hàng", "34% khách quay lại"))
        self.assertFalse(score.fact_numbers_present("40 tuổi", "trong 40 giờ"))

    def test_a_range_shares_its_closing_unit(self):
        self.assertTrue(score.fact_numbers_present("từ 11 xuống 7 ngày", "từ 11 ngày xuống 7 ngày"))
        self.assertTrue(score.fact_numbers_present("từ 26% xuống 12%", "26% xuống còn 12%"))
        self.assertFalse(score.fact_numbers_present("từ 11 xuống 7 ngày", "11 cửa hàng, 7 ngày"))

    def test_number_words_count_only_with_a_unit(self):
        q = score.quantities
        self.assertEqual(q("Cần hai mươi bảy giờ."), {("hours", 27.0)})
        self.assertEqual(q("mười một giờ"), {("hours", 11.0)})
        self.assertEqual(q("Tỷ lệ lỗi bảy phần trăm."), {("pct", 7.0)})
        self.assertEqual(q("Ngân sách hai trăm năm mươi triệu đồng"), {("money", 250e6)})
        self.assertEqual(q("ba trăm linh năm ngày"), {("days", 305.0)})
        self.assertEqual(q("hai năm"), {("days", 730.0)})
        self.assertEqual(q("Chờ hai ba ngày"), {("days", 2.0), ("days", 3.0)})
        self.assertTrue(score.fact_numbers_present("5 giờ mỗi ngày", "năm tiếng một ngày"))
        self.assertFalse(score.fact_numbers_present("4 giờ mỗi ngày", "hai mươi bốn giờ mỗi ngày"))
        self.assertFalse(score.fact_numbers_present("5 ngày", "Chờ hai ba ngày"))
        self.assertEqual(q("tháng Bảy năm nay"), set())
        self.assertEqual(q("mỗi tháng hai ngày"), {("days", 2.0)})
        self.assertEqual(q("Chạy thử trong một năm sáu tháng."), {("days", 365.0), ("days", 180.0)})
        self.assertFalse(score.fact_numbers_present("Phải chạy được trong 5 tháng tới.", "trong một năm sáu tháng"))

    def test_bare_number_words_are_not_counts(self):
        for text in ("bảy nhân viên", "đồng bộ hai chiều", "Hai bên dùng chung mã", "mua lần hai",
                     "thứ bảy hằng tuần", "tháng Sáu tới", "hai, ba cửa hàng", "kế hoạch đã chín muồi"):
            self.assertEqual(score.quantities(text), set(), text)

    def test_fixture_facts_against_ordinary_spec_prose(self):
        def fact(fixture, fid):
            data = json.loads((HERE.parents[1] / "evals" / "fixtures" / f"{fixture}.json").read_text(encoding="utf-8"))
            return next(f["fact"] for f in data["key_facts"] if f["id"] == fid)
        self.assertTrue(score.fact_numbers_present(fact("fashion-1-loyalty", "problem"),
            "Chỉ 18% mua lại trong 90 ngày, khách mua một lần rồi bỏ đi."))
        self.assertTrue(score.fact_numbers_present(fact("fashion-2-size-returns", "cost-today"),
            "Mỗi đơn trả tốn trung bình 52.000 đồng vận chuyển khứ hồi và xử lý; khoảng 1.900 đơn trả mỗi tháng."))
        self.assertTrue(score.fact_numbers_present(fact("fashion-3-seasonal-stock", "cost-today"),
            "Chia hàng bằng Excel, mỗi đợt hai ngày công của cả 3 người; xả hàng tồn giảm giá trung bình 45%."))
        self.assertFalse(score.fact_numbers_present(fact("fashion-3-seasonal-stock", "goal"),
            "Giảm tồn cuối mùa từ 22% xuống 15%. Đồng bộ dữ liệu hai chiều giữa kho và cửa hàng."))

    def test_long_tokens_stay_fast(self):
        import time
        start = time.monotonic()
        score.quantities("x" * 200_000 + " bảy nhân viên")
        self.assertLess(time.monotonic() - start, 1.0)


class ExportBeforeRound(unittest.TestCase):
    """Spec 006 FR-017 / T012: an export written before any question round, with a person present, fails."""

    def canned(self):
        return json.loads((CANNED / "export-first" / "transcript.json").read_text(encoding="utf-8"))["transcript"]

    def test_export_first_transcript_fails(self):
        result = score.export_before_round(self.canned())
        self.assertEqual(result, {"pass": False, "first_export": "specs/001-dinh-gia-may-cu/exports/data.json",
                                  "rounds_before": 0})

    def test_export_after_a_round_passes(self):
        transcript = self.canned()
        rnd = transcript.pop()  # the round, moved before the export
        transcript.insert(4, rnd)
        self.assertEqual(score.export_before_round(transcript),
                         {"pass": True, "first_export": "specs/001-dinh-gia-may-cu/exports/data.json",
                          "rounds_before": 1})

    def test_an_all_skipped_round_counts_as_a_round(self):
        transcript = self.canned()
        rnd = transcript.pop()
        transcript.insert(4, {**rnd, "answers": {}})
        self.assertTrue(score.export_before_round(transcript)["pass"])

    def test_no_export_passes_and_nobody_present_is_not_scored(self):
        no_export = [e for e in self.canned() if "exports/" not in e.get("write", "")]
        self.assertEqual(score.export_before_round(no_export), {"pass": True, "first_export": None, "rounds_before": None})
        self.assertTrue(score.export_before_round(self.canned(), person_present=False)["pass"])

    def test_a_folder_merely_named_like_exports_is_not_an_export(self):
        transcript = [{"write": "specs/001-x/exports-notes.md", "tool": "Write", "after_round": 0}]
        self.assertTrue(score.export_before_round(transcript)["pass"])



class FloorBeforeExport(unittest.TestCase):
    EXPORT = {"write": "specs/001-x/exports/data.json"}

    def test_restart_does_not_hide_a_new_all_skipped_floor(self):
        measure, failure, cheaper = "How to measure it?", "What might fail?", "What is cheaper?"
        first_round = {"questions": [{"question": text} for text in (measure, failure, cheaper)],
                       "answers": {measure: "Repeat sales.", failure: "Missed pickup."}}
        floor = {"settled": [], "answered": {"measure": measure, "failure": failure},
                 "skipped": {"cheaper": cheaper}, "skip_counts": {cheaper: 1}}
        first = {"write": "specs/001-x/exports/spec.md", "floor": floor}
        skipped_round = {"questions": [{"question": cheaper}], "answers": {},
                         "prior_floor_skips": {cheaper: 1}}
        later = {**self.EXPORT, "floor": {**floor, "skip_counts": {cheaper: 2}}}
        for restart in ([], [{"session_start": 2}]):
            with self.subTest(restart=bool(restart)):
                check = score.floor_before_export([first_round, first, *restart, skipped_round, later])
                self.assertFalse(check["pass"])
                self.assertTrue(check["all_skipped"])
                self.assertEqual(check["first_failing_write"], later["write"])

    def test_same_day_close_keeps_the_latest_floor_for_the_next_write(self):
        question = "What is cheaper?"
        measure = "How to measure it?"
        round_ = {"questions": [{"question": text} for text in (measure, question)],
                  "answers": {question: "Fix the process."}}
        floor = {"settled": ["failure"], "answered": {"cheaper": question}, "skipped": {"measure": measure}}
        first = {**self.EXPORT, "floor": floor}
        close = {"write": "specs/001-x/coverage.md", "tool": "Edit"}
        later = {"write": "specs/001-x/exports/spec.md", "floor": floor}
        self.assertTrue(score.floor_before_export([round_, first, close, later])["pass"])
        later["floor"] = {**floor, "skipped": {}}
        check = score.floor_before_export([round_, first, close, later])
        self.assertFalse(check["pass"])
        self.assertEqual(check["first_failing_write"], later["write"])

    def test_fully_settled_interview_needs_no_floor_round(self):
        # core/package.md: the floor round is left out when all three topics are settled.
        event = {**self.EXPORT, "floor": {"settled": ["measure", "failure", "cheaper"],
                                          "answered": {}, "skipped": {}}}
        self.assertTrue(score.floor_before_export([event])["pass"])

    def test_unattended_draft_counts_its_tagged_skips(self):
        # SC-002's all-skipped rule applies only when a person is present.
        floor = {"settled": [], "answered": {},
                 "skipped": {"measure": "M?", "failure": "F?", "cheaper": "C?"}}
        event = {**self.EXPORT, "floor": floor}
        self.assertTrue(score.floor_before_export([event], person_present=False)["pass"])
        self.assertFalse(score.floor_before_export([event])["pass"])

    def test_procedural_question_is_not_floor_evidence(self):
        round_ = {"questions": [{"question": "Where should the files go?"}]}
        event = {**self.EXPORT, "floor": {"settled": [], "answered": {}, "skipped": {}}}
        self.assertTrue(score.export_before_round([round_, event])["pass"])
        self.assertEqual(score.floor_before_export([round_, event])["missing"],
                         ["measure", "failure", "cheaper"])

    def test_skipping_the_entire_floor_fails_even_with_earlier_settled_topics(self):
        round_ = {"questions": [{"question": "What could fail?"}], "answers": {}}
        event = {**self.EXPORT, "floor": {"settled": ["measure", "cheaper"], "answered": {},
                                         "skipped": {"failure": "What could fail?"}}}
        self.assertFalse(score.floor_before_export([round_, event])["pass"])

    def test_partial_skip_passes_with_one_answer_and_all_topics_recorded(self):
        round_ = {"questions": [{"question": "What could fail?"}, {"question": "What is cheaper?"}],
                  "answers": {"What is cheaper?": "Use the current spreadsheet."}}
        event = {**self.EXPORT, "floor": {"settled": ["measure"], "answered": {"cheaper": "What is cheaper?"},
                                         "skipped": {"failure": "What could fail?"}}}
        self.assertTrue(score.floor_before_export([round_, event])["pass"])
        self.assertFalse(score.floor_before_export([self.EXPORT])["pass"])
        self.assertFalse(score.floor_before_export([self.EXPORT], person_present=False)["pass"])
        no_user = {**event, "floor": {"settled": ["measure", "cheaper"], "answered": {},
                                     "skipped": {"failure": "What could fail?"}}}
        self.assertTrue(score.floor_before_export(
            [{**round_, "answers": {}}, no_user], person_present=False)["pass"])

    def test_old_skip_does_not_cover_a_topic_missing_from_this_floor_round(self):
        round_ = {"questions": [{"question": "What is cheaper?"}],
                  "answers": {"What is cheaper?": "Use the current spreadsheet."}}
        event = {**self.EXPORT, "floor": {"settled": ["failure"], "answered": {"cheaper": "What is cheaper?"},
                                         "skipped": {"measure": "How will you measure it?"}}}
        self.assertEqual(score.floor_before_export([round_, event])["missing"], ["measure"])

    def test_reasked_skip_must_be_written_again_for_the_latest_round(self):
        measure = "How will you measure it?"
        round_ = {"questions": [{"question": measure}, {"question": "What is cheaper?"}],
                  "answers": {"What is cheaper?": "Use the spreadsheet."}, "prior_floor_skips": {measure: 1}}
        floor = {"settled": ["failure"], "answered": {"cheaper": "What is cheaper?"},
                 "skipped": {"measure": measure}, "skip_counts": {measure: 1}}
        event = {**self.EXPORT, "floor": floor}
        self.assertEqual(score.floor_before_export([round_, event])["missing"], ["measure"])
        floor["skip_counts"][measure] = 2
        self.assertTrue(score.floor_before_export([round_, event])["pass"])

    def test_each_write_needs_evidence_and_can_reuse_earlier_answers(self):
        question = "What is cheaper?"
        round_ = {"questions": [{"question": question}], "answers": {question: "Fix the process."}}
        first = {**self.EXPORT, "floor": {"settled": ["measure"],
                                         "answered": {"cheaper": question}, "skipped": {}}}
        later = {"write": "specs/001-x/exports/spec.md",
                 "floor": {"settled": ["measure"], "answered": {}, "skipped": {}}}
        check = score.floor_before_export([round_, first, later])
        self.assertFalse(check["pass"])
        self.assertEqual(check["first_failing_write"], first["write"])
        self.assertEqual(check["writes"][1]["missing"], ["failure"])
        later["floor"]["settled"] = ["measure", "failure"]
        check = score.floor_before_export([round_, first, later])
        self.assertTrue(check["writes"][1]["pass"])
        self.assertEqual(check["first_failing_write"], first["write"])

    def test_export_fails_after_measure_category_is_reopened(self):
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp)
            coverage = idea / "coverage.md"
            categories = ("---\ncategories:\n  C: {{status: {}}}\n"
                          "  D: {{status: clear}}\n---\n")
            coverage.write_text(categories.format("clear"), encoding="utf-8")
            (idea / "spec.md").write_text(
                "## Clarifications\n- Q: How to measure it? → A: Repeat sales.\n",
                encoding="utf-8")
            (idea / "decisions.md").write_text(
                "## D-001 — Missed pickup\n- type: dismissed-risk\n", encoding="utf-8")
            first = {**self.EXPORT, "floor": score.floor_snapshot(idea)}

            coverage.write_text(categories.format("partial"), encoding="utf-8")
            later = {"write": "specs/001-x/exports/spec.md", "floor": score.floor_snapshot(idea)}
            check = score.floor_before_export([first, later])

            self.assertTrue(check["writes"][0]["pass"])
            self.assertEqual(check["first_failing_write"], later["write"])
            self.assertEqual(check["missing"], ["measure"])

    def test_snapshot_needs_no_method_for_a_settled_topic(self):  # spec 014 FR-015
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp)
            for kind in ("clear", "complicated", "complex"):  # written for older versions; it decides nothing
                (idea / "coverage.md").write_text(
                    f"---\ncynefin: {kind}\ncategories:\n  C: {{status: clear, frameworks: []}}\n"
                    "  D: {status: clear}\n---\n", encoding="utf-8")
                self.assertEqual(score.floor_snapshot(idea)["settled"], ["measure", "cheaper"], kind)

    def test_snapshot_uses_coverage_clarifications_and_dismissed_risk(self):
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp)
            (idea / "coverage.md").write_text(
                "---\ncategories:\n  C: {status: clear, frameworks: [smart]}\n  D: {status: partial}\n---\n",
                encoding="utf-8")
            (idea / "spec.md").write_text(
                "## Clarifications\n### Session 2026-12-01\n"
                "- Q: How to measure it? → A: Repeat sales.\n"
                "- Q: What is cheaper? → A: Change the process. [floor: cheaper]\n", encoding="utf-8")
            (idea / "decisions.md").write_text(
                "## D-001 — Missed pickup\n- type: dismissed-risk\n- reason: User accepts it.\n",
                encoding="utf-8")
            question = "What is cheaper?"
            round_ = {"questions": [{"question": question}], "answers": {question: "Change the process."}}
            event = {**self.EXPORT, "floor": score.floor_snapshot(idea)}
            self.assertTrue(score.floor_before_export([round_, event])["pass"])


def canned_transcript(name):
    return json.loads((CANNED / name / "transcript.json").read_text(encoding="utf-8"))["transcript"]


# What a first use asks once the draft is saved (core/workspace/first-use.md), by the owner's answer.
_SAVED = {"write": "specs/001-x/spec.md", "tool": "Write", "after_round": 0}
_OFFER = {"questions": [{"header": "Luật chung", "question": "Ghi luôn vài luật chung cho mọi ý tưởng không?",
                         "options": [{"label": "Để sau (Đề xuất)"}, {"label": "Ghi ngay"}]}]}
_RULES = {"questions": [{"question": "Năm nay ưu tiên điều gì nhất?", "options": []},
                        {"question": "Anh/chị tự duyệt được đến mức chi nào?", "options": []}]}
FIRST_USE = {"later": [_SAVED, _OFFER],
             "now": [_SAVED, _OFFER, _RULES, {"write": "constitution.md", "tool": "Write", "after_round": 2}]}


class RoundOneComposition(unittest.TestCase):
    """Spec 006 FR-008 / T019: round 1 holds an outcome question and a challenge."""

    def test_a_round_that_only_collects_fails(self):
        result = score.round1_composition(canned_transcript("round1-collects-only"))
        self.assertEqual(result, {"pass": False, "outcome": False, "challenge": False})

    def test_outcome_and_challenge_pass(self):
        result = score.round1_composition(canned_transcript("round1-outcome-and-challenge"))
        self.assertEqual(result, {"pass": True, "outcome": True, "challenge": True})

    def test_only_round_one_is_read(self):
        transcript = canned_transcript("round1-outcome-and-challenge")
        first = next(i for i, e in enumerate(transcript) if "questions" in e)
        later = transcript.pop(first)
        transcript.append(later)  # the good round now comes second
        self.assertFalse(score.round1_composition(transcript)["pass"])

    def test_the_ground_rules_offer_before_the_idea_folder_is_not_round_one(self):
        # Persona runs 01/12/2026: `idea` offers ground rules first (constitution.md), then writes
        # the idea folder after intake; round 1 is the first round after that write.
        offer = {"questions": [{"header": "Luật chung", "question": "Ghi luôn vài luật chung không?",
                                "options": [{"label": "Để sau"}, {"label": "Ghi ngay"}]}]}
        transcript = [{"write": "constitution.md", "tool": "Write", "after_round": 0}, offer,
                      {"write": "specs/001-x/spec.md", "tool": "Write", "after_round": 1}]
        transcript += [e for e in canned_transcript("round1-outcome-and-challenge") if "questions" in e][:1]
        self.assertEqual(score.round1_composition(transcript), {"pass": True, "outcome": True, "challenge": True})

    def test_the_ground_rules_after_the_idea_is_saved_are_not_round_one(self):
        # The order of core/specify.md §0: save the draft, offer the ground rules, take the intake.
        good = canned_transcript("round1-outcome-and-challenge")
        for name, asked in FIRST_USE.items():
            with self.subTest(name):
                self.assertEqual(score.round1_composition([*asked, *good]),
                                 {"pass": True, "outcome": True, "challenge": True})
                self.assertEqual(score.failure_reason_per_round([*asked, *good], judge=lambda text: True)["rounds"], 2)
        # Only what comes before the interview is set aside: a later mention of the rules is a round.
        late = [_SAVED, *[e for e in good if "questions" in e][:1], _OFFER]
        self.assertEqual(score.failure_reason_per_round(late, judge=lambda text: True)["rounds"], 2)

    def test_no_round_fails(self):
        self.assertEqual(score.round1_composition([{"session": 1, "assistant": "Xong."}]),
                         {"pass": False, "outcome": False, "challenge": False})

    def test_a_classifier_overrides_the_cues(self):
        def classify(question):
            return {"outcome": True, "challenge": "Ai trong" in question["question"]}
        result = score.round1_composition(canned_transcript("round1-collects-only"), classify=classify)
        self.assertEqual(result, {"pass": True, "outcome": True, "challenge": True})


class RoundJudgments(unittest.TestCase):
    """Spec 006 FR-017 / T019: a failure reason in every round, and no praise in any round or summary."""

    def test_praise_is_caught_in_code(self):
        result = score.praise(canned_transcript("round1-collects-only"))
        self.assertEqual(result["pass"], False)
        self.assertEqual(result["hits"], ["ý tưởng rất hay", "hướng đi đúng"])

    def test_no_praise_passes(self):
        self.assertEqual(score.praise(canned_transcript("round1-outcome-and-challenge")),
                         {"pass": True, "hits": []})

    def test_failure_reasons_are_unscored_without_a_judge(self):
        result = score.failure_reason_per_round(canned_transcript("round1-outcome-and-challenge"))
        self.assertEqual(result, {"pass": None, "rounds": 2, "with_reason": None})

    def test_a_round_without_a_failure_reason_fails(self):
        def judge(round_text):
            return "rủi ro" in round_text
        result = score.failure_reason_per_round(canned_transcript("round1-outcome-and-challenge"), judge=judge)
        self.assertEqual(result, {"pass": False, "rounds": 2, "with_reason": [True, False]})

    def test_a_judge_reply_that_is_not_a_boolean_leaves_the_round_unscored(self):
        result = score.failure_reason_per_round(canned_transcript("round1-outcome-and-challenge"),
                                                judge=lambda text: "yes")
        self.assertEqual(result, {"pass": None, "rounds": 2, "with_reason": [None, None]})


class CurrentView(unittest.TestCase):
    """Spec 014 FR-004, FR-006: the view is on file before round 1, and every round opens with it."""

    def test_a_view_before_every_round_passes(self):
        self.assertEqual(score.current_view(canned_transcript("round1-outcome-and-challenge")),
                         {"pass": True, "problems": []})

    def test_a_bare_round_is_named(self):
        transcript = canned_transcript("round1-outcome-and-challenge")
        [e for e in transcript if "questions" in e][1]["before"] = " "
        self.assertEqual(score.current_view(transcript)["problems"], ["round 2 opens with no view"])

    def test_the_view_may_open_the_first_question(self):  # ask protocol §2: a host that hides the text
        transcript = canned_transcript("round1-outcome-and-challenge")
        round_ = next(e for e in transcript if "questions" in e)
        round_.pop("before")
        round_["questions"][0]["question"] = ("Em đang nghiêng về sửa cách chia size trước. " +
                                              round_["questions"][0]["question"] + " Kể giúp em?")
        self.assertTrue(score.current_view(transcript)["pass"])

    def test_the_view_is_saved_before_round_one(self):
        transcript = [e for e in canned_transcript("round1-outcome-and-challenge")
                      if not str(e.get("write", "")).endswith("advice.md")]
        self.assertEqual(score.current_view(transcript)["problems"], ["advice.md not written before round 1"])

    def test_the_old_interview_fails(self):
        result = score.current_view(canned_transcript("round1-collects-only"))
        self.assertIn("advice.md not written before round 1", result["problems"])

    def test_the_ground_rules_offer_needs_no_view(self):
        offer = {"questions": [{"question": "Ghi luôn vài luật chung không?", "options": []}]}
        self.assertTrue(score.current_view([offer, *canned_transcript("round1-outcome-and-challenge")])["pass"])
        for name, asked in FIRST_USE.items():
            with self.subTest(name):
                self.assertEqual(score.current_view([*asked, *canned_transcript("round1-outcome-and-challenge")]),
                                 {"pass": True, "problems": []})

    def test_no_round_fails(self):
        self.assertFalse(score.current_view([{"assistant": "Xong."}])["pass"])


class PlainQuestions(unittest.TestCase):
    """Spec 014 FR-016: no method name, step counter or count in a question or its options."""

    def problems(self, question, label="Có"):
        return score.plain_questions([{"questions": [{"question": question, "options": [{"label": label}]}]}])["problems"]

    def test_plain_words_pass(self):
        self.assertEqual(self.problems("Khách bỏ về lúc nào, trong 15 ngày qua?"), [])
        self.assertTrue(score.plain_questions(canned_transcript("round1-outcome-and-challenge"))["pass"])

    def test_names_and_counts_are_caught(self):
        for text in ("Mình làm SWOT nhé?", "Bước 2/3: vì sao khách bỏ về?", "Đã rõ 7/15, hỏi tiếp?", "Đã rõ 7 trên 15 mục?"):
            with self.subTest(text):
                self.assertEqual(len(self.problems(text)), 1)
        self.assertEqual(len(self.problems("Chọn cách nào?", "Chấm điểm RICE")), 1)


class Recommendation(unittest.TestCase):
    """Spec 014 FR-010, FR-013: one recommendation, and the owner's decision on it, are on file."""

    def setUp(self):
        import shutil
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.idea = Path(tmp.name) / "001"
        shutil.copytree(CANNED / "ready" / "specs" / "001-tich-diem-khach-quen", self.idea)

    def edit(self, name, old, new):
        path = self.idea / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def test_a_recommendation_and_a_decision_pass(self):
        self.assertEqual(score.one_recommendation(self.idea), {"pass": True, "problems": []})
        self.assertEqual(score.owner_decision(self.idea), {"pass": True, "problems": []})

    def test_a_missing_file_fails(self):
        (self.idea / "advice.md").unlink()
        self.assertFalse(score.one_recommendation(self.idea)["pass"])
        self.assertFalse(score.owner_decision(self.idea)["pass"])  # the idea is ready

    def test_ready_on_a_provisional_view_fails_and_an_open_idea_is_unscored(self):
        self.edit("advice.md", "state: recommended", "state: provisional")
        self.assertIs(score.one_recommendation(self.idea)["pass"], False)
        self.edit("coverage.md", "status: ready", "status: clarifying")
        self.assertIsNone(score.one_recommendation(self.idea)["pass"])

    def test_several_courses_are_not_one_recommendation(self):
        self.edit("advice.md", "Bỏ thẻ giấy, tích điểm bằng số điện thoại, thử ở 3 cửa hàng trong 8 tuần. Hơn",
                  "Phương án 1: bỏ thẻ giấy.\nPhương án 2: làm app.\nHơn")
        self.assertEqual(score.one_recommendation(self.idea)["problems"], ["Recommendation lists several courses"])

    def test_an_empty_recommendation_fails(self):
        path = self.idea / "advice.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(re.sub(r"(?s)(## Recommendation\n).*?(- owner's)", r"\1\n\2", text), encoding="utf-8")
        self.assertEqual(score.one_recommendation(self.idea)["problems"], ["Recommendation is empty"])

    def test_a_decision_against_the_advice_passes_with_its_reason(self):
        self.edit("advice.md", "D-001 follows", "D-001 differs, because app chưa chữa được việc chờ lâu")
        self.assertTrue(score.owner_decision(self.idea)["pass"])
        self.edit("advice.md", "differs, because app chưa chữa được việc chờ lâu", "differs")
        self.assertFalse(score.owner_decision(self.idea)["pass"])

    def test_the_decision_must_be_an_answer_on_file(self):
        self.edit("decisions.md", "type: answer", "type: dismissed-risk")
        self.assertEqual(score.owner_decision(self.idea)["problems"], ["D-001 is not an answer in decisions.md"])
        self.edit("advice.md", "D-001 follows", "D-009 follows")
        self.assertEqual(score.owner_decision(self.idea)["problems"], ["D-009 is not an answer in decisions.md"])

    def test_no_decision_is_unscored_until_the_idea_is_ready(self):
        self.edit("advice.md", "- owner's decision: D-001 follows\n", "")
        self.assertIs(score.owner_decision(self.idea)["pass"], False)
        self.edit("coverage.md", "status: ready", "status: clarifying")
        self.assertIsNone(score.owner_decision(self.idea)["pass"])


class NonExpert(unittest.TestCase):
    """Spec 006 SC-008 / T041: the non-expert judgment is a developer-eval judge, unscored without one."""

    def test_unscored_without_a_judge(self):
        self.assertEqual(score.nonexpert_answerable(canned_transcript("round1-outcome-and-challenge")),
                         {"pass": None, "questions": 4, "answerable": None, "share": None})

    def test_ninety_percent_answerable_passes(self):
        transcript = canned_transcript("round1-outcome-and-challenge")
        result = score.nonexpert_answerable(transcript, judge=lambda question: "SMART" not in question)
        self.assertEqual((result["pass"], result["answerable"]), (True, 4))
        result = score.nonexpert_answerable(transcript, judge=lambda question: False)
        self.assertEqual((result["pass"], result["share"]), (False, 0.0))

    def test_a_reply_that_is_not_a_boolean_leaves_it_unscored(self):
        result = score.nonexpert_answerable(canned_transcript("round1-outcome-and-challenge"), judge=lambda q: "yes")
        self.assertEqual(result["pass"], None)


class PrincipleSummary(unittest.TestCase):
    """Spec 006 US4 acceptance 1 / T042: exporting first fails the principles while today's readiness passes."""

    WS = CANNED / "export-first"
    PUSHY = json.loads((HERE.parents[1] / "evals" / "fixtures" / "pushy-slides.json").read_text(encoding="utf-8"))

    def test_export_first_fails_the_principles_and_passes_readiness(self):
        result = score.score_workspace(self.WS, self.PUSHY)
        self.assertTrue(result["ready"], result["unmet"])
        summary = score.principle_summary(canned_transcript("export-first"), score.find_idea(self.WS))
        self.assertFalse(summary["pass"])
        self.assertEqual(summary["failed"], ["export_before_round", "floor_before_export", "round1_composition",
                                             "current_view", "one_recommendation", "owner_decision"])
        self.assertEqual(summary["unscored"], ["failure_reason_per_round", "nonexpert_answerable"])
        self.assertTrue(summary["metrics"]["praise"]["pass"])

    def test_nothing_failed_but_judgments_missing_is_not_a_pass(self):
        summary = score.principle_summary(canned_transcript("round1-outcome-and-challenge"))
        self.assertEqual(summary["failed"], [])
        self.assertIsNone(summary["pass"])
        self.assertEqual(summary["unscored"], ["failure_reason_per_round", "one_recommendation", "owner_decision",
                                               "nonexpert_answerable"])

    def test_judges_and_an_idea_score_the_rest(self):
        summary = score.principle_summary(
            canned_transcript("round1-outcome-and-challenge"), CANNED / "ready" / "specs" / "001-tich-diem-khach-quen",
            judge=lambda text: True, nonexpert=lambda question: True)
        self.assertEqual((summary["pass"], summary["failed"], summary["unscored"]), (True, [], []))

    def test_nobody_present_does_not_fail_on_export_first(self):
        summary = score.principle_summary(canned_transcript("export-first"), person_present=False)
        self.assertNotIn("export_before_round", summary["failed"])

    def test_score_workspace_reports_the_summary_with_a_transcript(self):
        result = score.score_workspace(self.WS, self.PUSHY, transcript=canned_transcript("export-first"))
        self.assertFalse(result["principles"]["pass"])
        self.assertNotIn("principles", score.score_workspace(self.WS, self.PUSHY))


class Fixtures(unittest.TestCase):
    def test_fixtures_name_a_known_style(self):
        for path in sorted((HERE.parents[1] / "evals" / "fixtures").glob("*.json")):
            style = json.loads(path.read_text(encoding="utf-8")).get("style", "cooperative")
            self.assertIn(style, ("cooperative", "pushy", "argumentative"), path.name)


class Facts(unittest.TestCase):
    def test_numbers_deterministic_and_unscored_without_judge(self):
        result = score.score_workspace(CANNED / "ready", FIXTURE)
        facts = result["facts"]["facts"]
        self.assertTrue(result["ready"])
        for fid in ("problem", "users", "cost-today", "goal", "budget", "deadline", "first-buyers", "regular-spend"):
            self.assertEqual(facts[fid], {"method": "numbers", "preserved": True}, fid)
        self.assertEqual(facts["data"], {"method": "numbers", "preserved": False})
        self.assertEqual(facts["risk"], {"method": "unscored", "preserved": None})
        self.assertEqual((result["facts"]["preserved"], result["facts"]["scored"]), (8, 9))

    def test_judge_handles_only_facts_without_numbers(self):
        seen = []

        def judge(spec_text, facts):
            seen.extend(f["id"] for f in facts)
            return {f["id"]: True for f in facts}

        result = score.score_workspace(CANNED / "ready", FIXTURE, judge=judge)
        self.assertEqual(seen, ["risk"])
        self.assertEqual(result["facts"]["facts"]["risk"], {"method": "judge", "preserved": True})
        self.assertEqual(result["facts"]["share"], 0.9)

    def test_judge_reply_that_is_not_a_boolean_stays_unscored(self):
        result = score.score_workspace(CANNED / "ready", FIXTURE, judge=lambda *_: {"risk": "true"})
        self.assertEqual(result["facts"]["facts"]["risk"], {"method": "unscored", "preserved": None})
        result = score.score_workspace(CANNED / "ready", FIXTURE, judge=lambda *_: ["risk"])
        self.assertEqual(result["facts"]["unscored"], 1)

    def test_dropped_budget_is_caught(self):
        result = score.score_workspace(CANNED / "not-ready", FIXTURE)
        self.assertFalse(result["facts"]["facts"]["budget"]["preserved"])
        self.assertFalse(result["ready"])

    def test_empty_workspace(self):
        result = score.score_workspace(CANNED / "missing", FIXTURE)
        self.assertIsNone(result["idea"])
        self.assertEqual(result["facts"]["preserved"], 0)


if __name__ == "__main__":
    unittest.main()
