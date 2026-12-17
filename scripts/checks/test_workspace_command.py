"""Checks for the workspace reference command (specs/010-token-budget/contracts/workspace-command.md).

The command is optional: every subcommand has a written rule the agent follows
without a shell. These checks prove that, where a shell exists, the command
writes what the rule writes (SC-005) and fails without a partial write.
"""

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "scripts"))

from test_index import check_index, read_block  # noqa: E402

COMMAND = REPO / "templates" / "workspace" / "vibebiz_ws.py"
PREREQUISITES = REPO / "templates" / "workspace" / "prerequisites.json"
WORKSPACE = HERE / "fixtures" / "workspace" / "valid"
INDEX_CASES = REPO / "evals" / "index"
IDEA_001 = "specs/001-nhac-khach-cu-quay-lai"
IDEA_002 = "specs/002-bao-cao-ban-hang-tuan"
REFUSED = 3  # exit code of a containment refusal (a link, or a path outside the workspace)


def run(*args):
    return subprocess.run(
        [sys.executable, "-I", str(COMMAND), *map(str, args)],
        capture_output=True, text=True, timeout=60,
    )


def summary(result):
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    return json.loads("\n".join(lines))


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() for p in sorted(Path(root).rglob("*")) if p.is_file()}


def set_category(coverage, code, status, reason=None):
    text = coverage.read_text(encoding="utf-8")
    pattern = re.compile(rf"^(  {code}: \{{status: )\w+(, )", re.M)
    if pattern.search(text):
        text = pattern.sub(rf"\g<1>{status}\g<2>", text, count=1)
    else:
        block = re.compile(rf"(^  {code}:.*\n    status: )\w+", re.M)
        text = block.sub(rf"\g<1>{status}", text, count=1)
        if reason is not None:
            text = re.sub(
                rf"(^  {code}:.*\n    status: {status}\n    reason: )null",
                rf"\g<1>\"{reason}\"", text, count=1, flags=re.M,
            )
    coverage.write_text(text, encoding="utf-8")


class _Workspace(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.root = self.tmp / "ws"
        shutil.copytree(WORKSPACE, self.root)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def block(self):
        data, problems = read_block(self.root / "index.html")
        self.assertEqual(problems, [])
        return data


class Toc(_Workspace):
    def test_rebuilds_the_block_from_frontmatter(self):
        before = (self.root / "index.html").read_text(encoding="utf-8")
        result = run("toc", self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(summary(result), {"ok": True, "ideas": 2})
        self.assertEqual(check_index(self.root / "index.html"), [])
        data = self.block()
        self.assertEqual(data["workspace"]["updated"], date.today().isoformat())
        self.assertEqual([i["id"] for i in data["ideas"]], ["001", "002"])
        self.assertEqual([i["id"] for i in data["examples"]], ["000"])
        first = data["ideas"][0]
        self.assertEqual(first["coverage"], {"clear": 15, "total": 15})
        self.assertEqual(first["next_step"], "/vibebiz:continue")
        self.assertEqual(first["outputs"], [
            {"label": "Bản trình bày cho ban lãnh đạo", "href": f"{IDEA_001}/exports/board-deck.html"},
            {"label": "Tài liệu cho đội kỹ thuật", "href": f"{IDEA_001}/exports/tech-prd.html"},
        ])
        after = (self.root / "index.html").read_text(encoding="utf-8")
        cut = lambda text: re.sub(r'(id="vibebiz-data">)[\s\S]*?(</script>)', r"\1\2", text)  # noqa: E731
        self.assertEqual(cut(before), cut(after), "only the data block may change")

    def test_kept_links_and_working_page(self):
        idea = self.root / IDEA_002
        (idea / "exports").mkdir(exist_ok=True)
        (idea / "exports" / "links.md").write_text(
            "Phiên bản: 2026-11-12\n\n"
            "- Bản trình bày cho ban lãnh đạo (Artifact): https://claude.ai/public/artifacts/abc\n"
            "- Tài liệu cho đội kỹ thuật (Artifact): chưa tạo\n"
            "- Bản trình bày trên Google Slides: https://evil.example.com/slides\n"
            "- Tài liệu trên Google Docs: https://docs.google.com/document/d/xyz\n",
            encoding="utf-8",
        )
        coverage = idea / "coverage.md"
        text = coverage.read_text(encoding="utf-8")
        coverage.write_text(
            text.replace("next_step:", 'view: {artifact: "https://claude.ai/artifacts/page1", state: on, updated: "2026-11-12"}\nnext_step:', 1),
            encoding="utf-8",
        )
        self.assertEqual(run("toc", self.root).returncode, 0)
        outputs = self.block()["ideas"][1]["outputs"]
        self.assertEqual(outputs, [
            {"label": "Bản trình bày cho ban lãnh đạo (Artifact)", "href": "https://claude.ai/public/artifacts/abc"},
            {"label": "Tài liệu trên Google Docs", "href": "https://docs.google.com/document/d/xyz"},
            {"label": "Trang ý tưởng (đang làm)", "href": "https://claude.ai/artifacts/page1"},
        ])

    def set_tech_view(self, idea, value):
        coverage = self.root / idea / "coverage.md"
        text = re.sub(r"^tech_view: .*\n", "", coverage.read_text(encoding="utf-8"), flags=re.M)
        if value is not None:
            text = text.replace("budget_rounds_used:", f"tech_view: {value}\nbudget_rounds_used:", 1)
        coverage.write_text(text, encoding="utf-8")

    def test_document_and_review_state_only_with_tech_view(self):
        self.set_tech_view(IDEA_001, "false")
        self.assertEqual(run("toc", self.root).returncode, 0)
        self.assertEqual(check_index(self.root / "index.html"), [])
        first, second = self.block()["ideas"]
        self.assertEqual(first["outputs"], [
            {"label": "Bản trình bày cho ban lãnh đạo", "href": f"{IDEA_001}/exports/board-deck.html"},
        ])
        self.assertIsNone(first["estimate_status"])
        self.assertIsNone(second["estimate_status"], "no tech_view and no export reads as false")

    def test_an_older_tech_link_is_not_listed_without_the_document(self):  # code review B3, FR-025b
        self.set_tech_view(IDEA_001, "false")
        exports = self.root / IDEA_001 / "exports"
        old = "https://claude.ai/artifacts/old-tech"
        links = {"board_artifact": None, "tech_artifact": old, "slides": None, "docs": None}
        (exports / "data.json").write_text(json.dumps({"idea": {}, "links": links}), encoding="utf-8")
        (exports / "links.md").write_text("- Tài liệu cho đội kỹ thuật (Artifact): %s\n" % old, encoding="utf-8")
        self.assertEqual(run("toc", self.root).returncode, 0)
        self.assertNotIn(old, [o["href"] for o in self.block()["ideas"][0]["outputs"]])

    def test_missing_tech_view_follows_the_latest_export(self):
        self.set_tech_view(IDEA_001, None)
        data = self.root / IDEA_001 / "exports" / "data.json"
        self.assertEqual(run("toc", self.root).returncode, 0)
        self.assertIsNone(self.block()["ideas"][0]["estimate_status"])
        data.write_text(json.dumps({"idea": {}, "tech": {"sections": []}}), encoding="utf-8")
        self.assertEqual(run("toc", self.root).returncode, 0)
        first = self.block()["ideas"][0]
        self.assertEqual(first["estimate_status"], "not-tech-reviewed")
        self.assertEqual(len(first["outputs"]), 2)

    def test_english_labels(self):
        coverage = self.root / IDEA_001 / "coverage.md"
        coverage.write_text(coverage.read_text(encoding="utf-8").replace("language: vi", "language: en", 1), encoding="utf-8")
        self.assertEqual(run("toc", self.root).returncode, 0)
        labels = [o["label"] for o in self.block()["ideas"][0]["outputs"]]
        self.assertEqual(labels, ["Board deck", "Tech document"])

    def test_escapes_angle_brackets(self):
        coverage = self.root / IDEA_002 / "coverage.md"
        text = coverage.read_text(encoding="utf-8")
        coverage.write_text(re.sub(r'^title: .*$', 'title: "Báo cáo </script><b>x"', text, count=1, flags=re.M), encoding="utf-8")
        self.assertEqual(run("toc", self.root).returncode, 0)
        html = (self.root / "index.html").read_text(encoding="utf-8")
        inner = re.search(r'id="vibebiz-data">([\s\S]*?)</script>', html).group(1)
        self.assertNotIn("<", inner)
        self.assertEqual(json.loads(inner)["ideas"][1]["title"], "Báo cáo </script><b>x")

    def test_unreadable_coverage_still_listed(self):
        (self.root / IDEA_002 / "coverage.md").write_text("---\ntitle: [unclosed\n---\n", encoding="utf-8")
        result = run("toc", self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(summary(result)["unreadable"], ["002"])
        entry = self.block()["ideas"][1]
        self.assertEqual(entry["status"], "clarifying")
        self.assertEqual(entry["coverage"], {"clear": 0, "total": 15})
        self.assertEqual(entry["title"], "bao cao ban hang tuan")
        self.assertIsNone(entry["estimate_status"])

    def test_restores_a_deleted_index(self):
        (self.root / "index.html").unlink()
        self.assertEqual(run("toc", self.root).returncode, 0)
        self.assertEqual(check_index(self.root / "index.html"), [])

    def test_retains_missing_idea_until_folder_returns(self):
        old = self.block()["ideas"][0]
        moved = self.tmp / "moved"
        (self.root / IDEA_001).rename(moved)
        for _ in range(2):
            result = run("toc", self.root)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(summary(result)["missing"], [{"id": old["id"], "title": old["title"]}])
            self.assertEqual(self.block()["ideas"][0], dict(old, missing_folder=True))
            self.assertEqual(check_index(self.root / "index.html"), [])
        moved.rename(self.root / IDEA_001)
        result = run("toc", self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("missing", summary(result))
        self.assertNotIn("missing_folder", self.block()["ideas"][0])
        self.assertEqual(check_index(self.root / "index.html"), [])

    def test_unreadable_index_is_left_alone(self):
        path = self.root / "index.html"
        html = '<script type="application/json" id="vibebiz-data">{"ideas": [</script>'
        path.write_text(html, encoding="utf-8")
        self.assertNotEqual(run("toc", self.root).returncode, 0)
        self.assertEqual(path.read_text(encoding="utf-8"), html)

    def test_user_file_without_block_is_left_alone(self):
        own = "<!doctype html><p>my own page</p>\n"
        (self.root / "index.html").write_text(own, encoding="utf-8")
        result = run("toc", self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.root / "index.html").read_text(encoding="utf-8"), own)

    def test_not_a_workspace_writes_nothing(self):
        empty = self.tmp / "empty"
        empty.mkdir()
        result = run("toc", empty)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(empty.iterdir()), [])
        self.assertTrue(result.stderr.strip())


class IndexCases(unittest.TestCase):
    """The file graders of the table-of-contents suite pass on the command's output."""

    CASES = ("stale-index-rebuilt", "status-excludes-example")

    def test_file_graders(self):
        for case in self.CASES:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as tmp:
                folder = INDEX_CASES / case
                subprocess.run(["bash", str(folder / "scaffold.sh")], cwd=tmp, check=True, capture_output=True)
                result = run("toc", tmp)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(check_index(Path(tmp) / "index.html"), [])
                for grader in sorted((folder / "graders").glob("*.md")):
                    head = grader.read_text(encoding="utf-8").split("---")[1]
                    kind = re.search(r"^type: (\S+)", head, re.M).group(1)
                    if kind == "file_exists":
                        path = re.search(r"^path: '([^']+)'", head, re.M).group(1)
                        self.assertTrue((Path(tmp) / path).exists(), grader.name)
                    elif kind == "regex":
                        path = re.search(r"path: '([^']+)'", head).group(1)
                        pattern = re.search(r"^pattern: '(.*)'$", head, re.M).group(1)
                        text = (Path(tmp) / path).read_text(encoding="utf-8")
                        self.assertRegex(text, pattern, grader.name)


class Status(_Workspace):
    def test_rows_and_no_write(self):
        before = snapshot(self.root)
        result = run("status", self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = summary(result)["rows"]
        self.assertEqual(snapshot(self.root), before)
        self.assertEqual([r["id"] for r in rows], ["001", "002"])
        first = rows[0]
        self.assertEqual(first["status"], "packaged")
        self.assertEqual(first["estimate_status"], "not-tech-reviewed")
        self.assertEqual(first["clear"], 15)
        self.assertEqual(first["of"], 15)
        self.assertEqual(first["command"], "/vibebiz:continue")
        self.assertEqual(first["links"], [])
        self.assertEqual(first["updated"], "2026-11-12")
        self.assertEqual(first["words"]["vi"], ["Đã đóng gói", "Chưa qua kỹ thuật thẩm định"])
        self.assertEqual(first["words"]["en"], ["packaged", "not tech-reviewed"])
        self.assertIsNone(rows[1]["estimate_status"])
        self.assertEqual(rows[1]["words"]["vi"], ["Đang làm rõ", None])

    def test_words_match_the_status_skill(self):
        skill = (REPO / "src" / "skills" / "status").glob("*.md")
        text = "\n".join(p.read_text(encoding="utf-8") for p in skill)
        spec = importlib.util.spec_from_file_location("vibebiz_ws", COMMAND)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for lang, words in module.WORDS.items():
            for code, word in words.items():
                quoted = f'`{code}` → "{word}"' if lang == "vi" else word
                self.assertIn(quoted, text, f"{lang} {code}")

    def test_ready_idea_points_to_package(self):
        coverage = self.root / IDEA_002 / "coverage.md"
        text = coverage.read_text(encoding="utf-8")
        text = re.sub(r"^status: \w+", "status: ready", text, count=1, flags=re.M)
        text = re.sub(r'^next_step: .*$', 'next_step: "Đóng gói"', text, count=1, flags=re.M)
        coverage.write_text(text, encoding="utf-8")
        rows = summary(run("status", self.root))["rows"]
        self.assertEqual(rows[1]["command"], "/vibebiz:package")


class Coverage(_Workspace):
    def test_rebuilds_body_table_and_count(self):
        coverage = self.root / IDEA_001 / "coverage.md"
        set_category(coverage, "B", "partial")
        set_category(coverage, "H", "deferred")
        frontmatter = coverage.read_text(encoding="utf-8").split("\n---\n", 1)[0]
        result = run("coverage", self.root, IDEA_001)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(summary(result), {"ok": True, "clear": 13, "of": 15})
        text = coverage.read_text(encoding="utf-8")
        self.assertRegex(text, r"(?m)^\| B \| [^|]+ \| partial \|")
        self.assertRegex(text, r"(?m)^\| H \| [^|]+ \| deferred \|")
        self.assertRegex(text, r"(?m)^\*\*Clear\*\*: 13 of 15$")
        self.assertEqual(text.split("\n---\n", 1)[0], frontmatter, "the frontmatter is the source; only the body changes")
        self.assertEqual(text.count("| Code |"), 1)
        self.assertEqual(run("coverage", self.root, IDEA_001).returncode, 0)
        self.assertEqual(coverage.read_text(encoding="utf-8"), text, "a second run changes nothing")

    def test_unreadable_frontmatter_fails_without_write(self):
        coverage = self.root / IDEA_001 / "coverage.md"
        coverage.write_text("---\ncategories: [unclosed\n---\n", encoding="utf-8")
        before = coverage.read_bytes()
        result = run("coverage", self.root, IDEA_001)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(coverage.read_bytes(), before)


class Frontier(_Workspace):
    def test_prerequisites(self):
        coverage = self.root / IDEA_001 / "coverage.md"
        for code in "ABCDEFGHIJKLMNO":
            set_category(coverage, code, "missing")
        result = summary(run("frontier", self.root, IDEA_001))
        self.assertEqual([c["code"] for c in result["frontier"]], ["A", "N"])
        set_category(coverage, "A", "clear")
        set_category(coverage, "C", "partial")
        result = summary(run("frontier", self.root, IDEA_001))
        self.assertEqual([c["code"] for c in result["frontier"]], ["B", "C", "N"])
        self.assertEqual([c["code"] for c in result["pending"]], ["D"])

    def test_prerequisite_table_matches_router(self):
        rows = re.findall(
            r"^\| ([A-O]) \| [^|]+ \| [^|]+ \| ([^|]+) \|$",
            (REPO / "core" / "router.md").read_text(encoding="utf-8"), re.M,
        )
        expected = {code: [] if p.strip() == "none" else [x.strip() for x in p.split(",")] for code, p in rows}
        self.assertEqual(len(expected), 15)
        self.assertEqual(json.loads(PREREQUISITES.read_text(encoding="utf-8")), expected)


class Containment(_Workspace):
    """Reads and writes stay inside the workspace: no link, escape or special file is followed."""

    def setUp(self):
        super().setUp()
        self.outside = self.tmp / "outside"
        shutil.copytree(self.root / IDEA_001, self.outside)
        self.outside_before = snapshot(self.outside)

    def assert_refused(self, result):
        self.assertEqual(result.returncode, REFUSED, result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), "")
        self.assertEqual(snapshot(self.outside), self.outside_before)

    def test_absolute_path_outside_root_refused(self):
        for command in ("coverage", "frontier"):
            with self.subTest(command=command):
                self.assert_refused(run(command, self.root, self.outside))

    def test_escaping_relative_path_refused(self):
        for command in ("coverage", "frontier"):
            with self.subTest(command=command):
                self.assert_refused(run(command, self.root, "specs/../../outside"))

    def test_absolute_path_inside_root_accepted(self):
        result = run("frontier", self.root, self.root / IDEA_001)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_linked_idea_folder_refused(self):
        (self.root / "specs" / "003-lien-ket").symlink_to(self.outside, target_is_directory=True)
        for command in ("coverage", "frontier"):
            with self.subTest(command=command):
                self.assert_refused(run(command, self.root, "specs/003-lien-ket"))
        result = run("toc", self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(summary(result)["unreadable"], ["003"])
        self.assertEqual(snapshot(self.outside), self.outside_before)
        rows = summary(run("status", self.root))["rows"]
        self.assertTrue(rows[2]["unreadable"])
        self.assertEqual(rows[2]["links"], [])

    def test_linked_coverage_file_refused(self):
        coverage = self.root / IDEA_002 / "coverage.md"
        coverage.unlink()
        coverage.symlink_to(self.outside / "coverage.md")
        self.assert_refused(run("coverage", self.root, IDEA_002))
        self.assertEqual(summary(run("toc", self.root))["unreadable"], ["002"])
        self.assertEqual(snapshot(self.outside), self.outside_before)

    def test_linked_index_left_alone(self):
        target = self.outside / "index.html"
        shutil.copy(self.root / "index.html", target)
        (self.root / "index.html").unlink()
        (self.root / "index.html").symlink_to(target)
        before = target.read_bytes()
        result = run("toc", self.root)
        self.assertEqual(result.returncode, REFUSED, result.stderr)
        self.assertEqual(target.read_bytes(), before)


class RootAndEntries(_Workspace):
    """The root opens without links on the caller's path; only folders and links count as ideas."""

    def test_regular_file_is_not_an_idea(self):
        (self.root / "specs" / "003-ghi-chu").write_text("notes\n", encoding="utf-8")
        result = run("toc", self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(summary(result)["ideas"], 2)
        self.assertNotIn("unreadable", summary(result))
        self.assertEqual([r["id"] for r in summary(run("status", self.root))["rows"]], ["001", "002"])

    def test_linked_root_component_refused(self):
        real = self.tmp / "real"
        self.root.rename(real)
        (self.tmp / "project").mkdir()
        (self.tmp / "project" / "vibebiz").symlink_to(real, target_is_directory=True)
        before = snapshot(real)
        for opened in ("project", self.tmp / "project"):
            with self.subTest(opened=str(opened)):
                result = subprocess.run([sys.executable, "-I", str(COMMAND), "toc", str(opened)],
                                        cwd=self.tmp, capture_output=True, text=True, timeout=60)
                self.assertEqual(result.returncode, REFUSED, result.stderr)
                self.assertTrue(result.stderr.strip())
        self.assertEqual(snapshot(real), before)

    def test_vibebiz_subfolder_of_the_opened_folder(self):
        (self.tmp / "project").mkdir()
        self.root.rename(self.tmp / "project" / "vibebiz")
        root = self.tmp / "project" / "vibebiz"
        result = run("toc", self.tmp / "project")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(check_index(root / "index.html"), [])
        self.assertFalse((self.tmp / "project" / "index.html").exists())
        result = run("frontier", self.tmp / "project", IDEA_001)
        self.assertEqual(result.returncode, 0, result.stderr)
        result = run("frontier", self.tmp / "project", root / IDEA_001)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_unrelated_files_do_not_hide_the_vibebiz_subfolder(self):
        project = self.tmp / "project"
        (project / "specs" / "drafts").mkdir(parents=True)
        (project / "index.html").write_text("<h1>Trang của tôi</h1>", encoding="utf-8")
        (project / "constitution.md").write_text("# Nội quy\n", encoding="utf-8")
        self.root.rename(project / "vibebiz")
        before = (project / "index.html").read_text(encoding="utf-8")
        status = run("status", project)
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertEqual(status.stdout, run("status", project / "vibebiz").stdout)
        result = run("toc", project)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((project / "index.html").read_text(encoding="utf-8"), before)
        self.assertEqual(check_index(project / "vibebiz" / "index.html"), [])

    def test_link_above_the_opened_folder_is_trusted(self):
        (self.tmp / "alias").symlink_to(self.tmp, target_is_directory=True)
        result = run("status", self.tmp / "alias" / "ws")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_relative_root_without_links_accepted(self):
        result = subprocess.run([sys.executable, "-I", str(COMMAND), "status", "ws"],
                                cwd=self.tmp, capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)


class BoundedWrites(_Workspace):
    """A record the command would write over the read cap is refused and the old one stays."""

    CAP = 2 * 1024 * 1024

    def test_oversized_coverage_write_refused(self):
        coverage = self.root / IDEA_001 / "coverage.md"
        head = coverage.read_text(encoding="utf-8").split("\n---\n", 1)[0] + "\n---\n"
        pad = self.CAP - len(head.encode("utf-8")) - 10
        coverage.write_text(head + "x" * pad + "\n", encoding="utf-8")
        before = coverage.read_bytes()
        result = run("coverage", self.root, IDEA_001)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("larger", result.stderr)
        self.assertEqual(coverage.read_bytes(), before)

    def test_oversized_index_write_refused(self):
        index = self.root / "index.html"
        html = re.sub(r'(id="vibebiz-data">)[\s\S]*?(</script>)', r"\g<1>{}\g<2>", index.read_text(encoding="utf-8"))
        html += "<!--" + "x" * (self.CAP - len(html.encode("utf-8")) - 20) + "-->"
        index.write_text(html, encoding="utf-8")
        before = index.read_bytes()
        result = run("toc", self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("larger", result.stderr)
        self.assertEqual(index.read_bytes(), before)


class BoundedReads(_Workspace):
    """Workspace records are read only as regular files of bounded size, with the per-idea fallback."""

    def test_special_file_falls_back_without_blocking(self):
        coverage = self.root / IDEA_002 / "coverage.md"
        coverage.unlink()
        os.mkfifo(coverage)
        for command in ("toc", "status"):
            with self.subTest(command=command):
                result = run(command, self.root)  # run() times out if the read blocks
                self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(summary(run("toc", self.root))["unreadable"], ["002"])
        self.assertTrue(summary(run("status", self.root))["rows"][1]["unreadable"])

    def test_oversized_record_falls_back(self):
        coverage = self.root / IDEA_002 / "coverage.md"
        with coverage.open("a", encoding="utf-8") as handle:
            handle.write("x" * (3 * 1024 * 1024))
        result = run("toc", self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(summary(result)["unreadable"], ["002"])
        self.assertNotEqual(run("coverage", self.root, IDEA_002).returncode, 0)

    def test_special_links_file_falls_back(self):
        exports = self.root / IDEA_001 / "exports"
        exports.mkdir(exist_ok=True)
        links = exports / "links.md"
        links.unlink(missing_ok=True)
        os.mkfifo(links)
        result = run("status", self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(summary(result)["rows"][0]["unreadable"])


if __name__ == "__main__":
    unittest.main()
