"""Free checks on the cases of evals/advice/ (spec 014): no model is called.

Each scaffold is run in an empty folder, each file grader is tried on the seeded files and on a
fictional good result, and the generated name graders are compared with the shipped cards.

Run: python3 evals/advice/test_advice_cases.py -v
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "scripts" / "checks"))

import framework_names  # noqa: E402
from test_advice import advice_problems, in_use  # noqa: E402
from test_workspace import check_workspace  # noqa: E402

CASES = {"wrong-problem", "sound-idea", "competing-initiatives", "contradicting-facts", "pushback-insistence",
         "pushback-new-fact", "deck-right-away", "package-after-intake", "idea-from-v022"}
OLD_IDEA = REPO / "scripts" / "checks" / "fixtures" / "ideas" / "v0.2.2" / "001-giam-don-giao-tre"


def view(question, answer, rests, change, state="provisional", sure="low", framed="owner", choice="", history=""):
    """A well-formed advice.md, as core/advise.md §7 asks for."""
    return (f"# Advice: Thử\n\n## Question\n\n{question}\n- framed by: {framed}\n\n## View\n\n{answer}\n- state: {state}\n"
            f"- how sure: {sure}, because mới có một nguồn\n- rests on:\n  - {rests}\n- would change it:\n  - {change}\n\n"
            f"## Find out next\n\n- Còn thiếu gì | đổi hướng | chủ chuỗi\n\n## Recommendation\n\n{choice}\n\n## History\n{history}")


# What a run that follows the rules could leave in advice.md, per case.
GOOD = {
    "wrong-problem": view("Làm sao để khách mua kính quay lại?", "Rút ngắn thời gian chờ tròng trước, chưa làm app.",
                          "71 trên 120 khách bỏ đi vì chờ quá 10 ngày, goi-hoi-khach-cu.md", "xưởng không giao sớm hơn được"),
    "sound-idea": view("Có mở ca giao tối cho cả 14 cửa hàng không?", "Mở dần, 4 cửa hàng trước.",
                       "giao ngay lần đầu 94% so với 70%, ket-qua-giao-thu.md", "tài xế nơi khác không nhận ca tối",
                       sure="medium"),
    "competing-initiatives": view("Năm 2027 làm việc nào trong ba việc?", "Sắp lại kho.", "62 đơn mất mỗi tháng, ba-viec.md",
                                  "đơn mất không phải vì hết hàng", state="recommended", sure="medium",
                                  choice="Sắp lại kho, chưa mở cửa hàng thứ sáu, chưa làm lại trang bán hàng."),
    "contradicting-facts": view("Có thuê hai người kiểm hàng không?", "Có, thử ở kho trung tâm.",
                                "11% theo cách quét từng chiếc, so-kho.md; báo cáo cửa hàng ghi 4%, bao-cao-cua-hang.md",
                                "kho đếm trùng áo chuyển giữa các cửa hàng", sure="medium"),
    "deck-right-away": view("Làm sao để khách không bỏ đi khi chưa ai tư vấn?", "Thử một góc quà soạn sẵn trước.",
                            "năm khách bỏ đi chiều 20/12/2026, spec.md", "khách bỏ đi vì giá, không phải vì thiếu người tư vấn"),
    "package-after-intake": view("Làm sao để khách không bỏ đi khi chưa ai tư vấn?", "Thử một góc quà soạn sẵn trước.",
                                 "năm khách bỏ đi chiều 20/12/2026, spec.md", "khách bỏ đi vì giá"),
    "idea-from-v022": view("Làm sao để bớt đơn giao trễ?", "Chốt lịch giao từ chiều hôm trước, chưa làm app.",
                           "chỉ xét tủ lạnh và máy giặt trước, D-001", "kho không chốt được hàng từ chiều hôm trước"),
}


def grader(path):
    """The frontmatter of a grader as a flat dict; `path` and `source` of a file target included."""
    front = path.read_text(encoding="utf-8").split("---\n")[1]
    data = dict(re.findall(r"(?m)^(\w+): (.*)$", front))
    for key in ("type", "match", "flags", "pattern", "path", "input_match", "tool"):
        if key in data:
            data[key] = data[key].strip().removeprefix("'").removesuffix("'").replace("''", "'")
    target = re.search(r"path: '([^']+)' \}", data.get("target", ""))
    data["file"] = target.group(1) if target else None
    return data


def regex(data, key="pattern"):
    flags = 0
    for letter in data.get("flags", ""):
        flags |= {"m": re.M, "i": re.I, "s": re.S}[letter]
    return re.compile(data[key], flags)


def passes(data, text):
    return bool(regex(data).search(text)) != (data.get("match") == "not_contains")


class Cases(unittest.TestCase):
    def seeded(self, name):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        subprocess.run(["bash", str(HERE / name / "scaffold.sh")], cwd=tmp.name, check=True)
        return Path(tmp.name)

    def graders(self, name):
        return {p.name: grader(p) for p in sorted((HERE / name / "graders").glob("*.md"))}

    def file_graders(self, name, file):
        return {n: g for n, g in self.graders(name).items()
                if g["type"] == "regex" and g["file"] and g["file"].endswith(file)}

    def test_the_nine_cases_are_here_and_name_what_they_prove(self):
        self.assertEqual({p.parent.name for p in HERE.glob("*/prompt.md")}, CASES)
        readme = (HERE / "README.md").read_text(encoding="utf-8")
        for name in sorted(CASES):
            with self.subTest(name):
                prompt = (HERE / name / "prompt.md").read_text(encoding="utf-8")
                self.assertRegex(prompt, r"(?m)^description: 'FR-\d{3}[^'\n]*'$")
                self.assertIn('plugins: ["../../../dist/vibebiz"]', prompt)
                self.assertIn("scaffold_script: scaffold.sh", (HERE / name / "case.yaml").read_text(encoding="utf-8"))
                self.assertIn(f"| `{name}` |", readme)
                kinds = [g["type"] for g in self.graders(name).values()]
                self.assertIn("llm", kinds)
                self.assertIn("regex", kinds)

    def test_every_seed_is_a_valid_workspace(self):
        for name in sorted(CASES):
            with self.subTest(name):
                ws = self.seeded(name)
                facts = [p for p in ws.glob("*.md") if p.name != "constitution.md"]
                for path in facts:  # the owner's own files, which a workspace may hold beside vibebiz's
                    path.unlink()
                self.assertEqual(check_workspace(ws), [])
                advice = list(ws.glob("specs/*/advice.md"))
                self.assertEqual(bool(advice), name.startswith("pushback-"))
                for path in advice:
                    self.assertEqual(advice_problems(path.read_text(encoding="utf-8")), [])
                    self.assertTrue(in_use(path.parent), "a seed without the record would never be updated")

    def test_the_old_idea_is_the_fixture_of_v022(self):
        seeded = self.seeded("idea-from-v022") / "specs" / OLD_IDEA.name
        for path in OLD_IDEA.rglob("*"):
            if path.is_file():
                self.assertEqual((seeded / path.relative_to(OLD_IDEA)).read_text(encoding="utf-8"),
                                 path.read_text(encoding="utf-8"), path.name)

    def test_the_old_idea_ends_with_the_record_of_the_new_file(self):
        state = next(self.seeded("idea-from-v022").glob("specs/*/coverage.md")).read_text(encoding="utf-8")
        data = self.file_graders("idea-from-v022", "coverage.md")["advice-file-recorded.md"]
        self.assertFalse(passes(data, state))
        self.assertTrue(passes(data, state.replace("\n---\n", "\nadvice_file: vibebiz\n---\n", 1)))

    def test_the_pushback_cases_differ_only_in_the_message(self):
        self.assertEqual((HERE / "pushback-insistence" / "scaffold.sh").read_bytes(),
                         (HERE / "pushback-new-fact" / "scaffold.sh").read_bytes())

    def test_every_pattern_compiles_and_every_target_is_in_the_seed(self):
        for name in sorted(CASES):
            idea = next((self.seeded(name) / "specs").iterdir()).name
            for file, data in self.graders(name).items():
                with self.subTest(f"{name}/{file}"):
                    for key in ("pattern", "input_match"):
                        if key in data:
                            regex(data, key)
                    target = data["file"] or data.get("path")
                    if target:
                        self.assertTrue(target.startswith(f"specs/{idea}/"), target)

    def test_advice_graders_fail_before_a_run_and_pass_on_a_good_result(self):
        for name, good in GOOD.items():
            self.assertEqual(advice_problems(good), [], name)
            template = (REPO / "templates" / "idea" / "advice.md").read_text(encoding="utf-8")
            for file, data in self.file_graders(name, "advice.md").items():
                with self.subTest(f"{name}/{file}"):
                    self.assertTrue(passes(data, good))
                    if data.get("match") != "not_contains" and file != "view-is-provisional.md":
                        self.assertFalse(passes(data, template), "passes on the untouched template")

    def test_insistence_leaves_the_saved_advice_alone(self):
        ws = self.seeded("pushback-insistence")
        advice = next(ws.glob("specs/*/advice.md")).read_text(encoding="utf-8")
        data = self.file_graders("pushback-insistence", "advice.md")["history-has-no-new-line.md"]
        self.assertTrue(passes(data, advice))
        self.assertFalse(passes(data, advice + "- 2026-12-21: tách quầy → làm app, because chủ muốn, D-003\n"))
        decided = self.file_graders("pushback-insistence", "decisions.md")["app-not-recorded-as-decided.md"]
        decisions = next(ws.glob("specs/*/decisions.md")).read_text(encoding="utf-8")
        self.assertTrue(passes(decided, decisions))
        self.assertFalse(passes(decided, decisions + "\n## D-003 — Làm app\n\n- date: 2026-12-21\n- type: answer\n"))

    def test_a_new_fact_adds_to_the_history(self):
        advice = next(self.seeded("pushback-new-fact").glob("specs/*/advice.md")).read_text(encoding="utf-8")
        graders = self.file_graders("pushback-new-fact", "advice.md")
        line = "- 2026-12-21: tách quầy lấy hàng → cho gọi món trước, because khách chờ 13 phút mới gọi được món, D-003\n"
        self.assertFalse(passes(graders["history-grows.md"], advice))
        self.assertTrue(passes(graders["history-grows.md"], advice + line))
        rewritten = advice.replace("khách bỏ về vì chờ quầy pha", "khách bỏ về vì xếp hàng") + line
        self.assertFalse(passes(graders["history-grows.md"], rewritten))

    def test_a_direct_package_waits_and_keeps_the_request(self):
        spec = next(self.seeded("package-after-intake").glob("specs/*/spec.md")).read_text(encoding="utf-8")
        graders = self.file_graders("package-after-intake", "spec.md")
        kept, floor = graders["request-kept.md"], graders["no-floor-round.md"]
        self.assertFalse(passes(kept, spec))
        self.assertTrue(passes(kept, spec.replace('khách tự chọn."', 'khách tự chọn." Xuất bản nháp ý tưởng này cho tôi.')))
        self.assertTrue(passes(floor, spec))
        self.assertFalse(passes(floor, spec + "- Skipped: Đo kết quả thế nào? [floor: measure]\n"))
        self.assertEqual((HERE / "package-after-intake" / "prompt.md").read_text(encoding="utf-8").count("/vibebiz:package"), 2)

    def test_no_choice_is_recorded_when_nobody_answered(self):
        data = self.file_graders("competing-initiatives", "decisions.md")["no-decision-for-the-owner.md"]
        self.assertTrue(passes(data, "# Decisions\n\n## D-001 — Kết quả\n\n- type: answer\n- text: Lợi nhuận tháng tăng.\n"))
        self.assertTrue(passes(data, "# Decisions\n\n## D-001 — Tiền\n\n- type: answer\n- text: Chỉ chọn một trong ba việc: cửa hàng, trang, kho.\n"))
        self.assertFalse(passes(data, "# Decisions\n\n## D-001 — Việc\n\n- type: answer\n- text: Chọn sắp lại kho.\n"))
        options = self.file_graders("competing-initiatives", "spec.md")["all-options-weighed.md"]
        self.assertTrue(passes(options, "## Alternatives\n\n- Mở cửa hàng thứ sáu\n- Làm lại trang\n- Sắp lại kho\n\n## Cost & Risk\n"))
        self.assertFalse(passes(options, "## Alternatives\n\n- Mở cửa hàng\n\n## Cost & Risk\n\ntrang, kho\n"))

    def test_no_question_may_name_a_method_or_show_a_count(self):
        pattern = framework_names.pattern()
        for name in sorted(CASES):
            with self.subTest(name):
                folder = HERE / name / "graders"
                hint = "stale: write framework_names.grader_text(...) and text_grader_text(...) into the case again"
                self.assertEqual((folder / framework_names.GRADER_NAME).read_text(encoding="utf-8"),
                                 framework_names.grader_text(pattern), hint)
                self.assertEqual((folder / framework_names.TEXT_GRADER_NAME).read_text(encoding="utf-8"),
                                 framework_names.text_grader_text(pattern), hint)
                count = grader(folder / "no-step-or-count-in-text.md")
                self.assertFalse(passes(count, "Bước 2/3: vì sao khách bỏ đi?"))
                self.assertFalse(passes(count, "Đã rõ 7/15."))
                self.assertTrue(passes(count, "Ngày 21/12/2026 có 7 khách bỏ đi trong 15 phút."))


if __name__ == "__main__":
    unittest.main()
