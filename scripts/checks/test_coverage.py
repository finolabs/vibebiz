"""Checks for the coverage check (spec 009 FR-027a, SC-011, research R4).

Run: python3 scripts/checks/test_coverage.py -v
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

# Loaded by path: the name "coverage" may belong to an installed package.
_spec = importlib.util.spec_from_file_location("vibebiz_coverage", HERE / "coverage.py")
cov = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cov)

MANIFEST = {
    "blocks": {"chart/bar": ["lib-chart", "chart-bar"], "chart/line": ["lib-chart", "chart-line"],
               "matrix/quadrant": ["matrix-quadrant"], "text": ["text"]},
    "variants": {"chart": "kind", "matrix": "form"},
    "defaults": {"chart": "chart/bar"},
}
FMAP = {"ansoff": {"block": "matrix/quadrant", "composition": "hero-side", "slides": [4], "tech": "business-context"},
        "kpi": {"block": "chart/bar", "composition": "bento", "slides": [3], "tech": "success-criteria"}}
GUIDE = "Shared rules.\n"


def workspace(guides: dict[str, str], guidance: str = GUIDE, package: str = "") -> Path:
    root = Path(tempfile.mkdtemp(prefix="cov-"))
    (root / "templates/exports/parts").mkdir(parents=True)
    (root / "templates/exports/parts/manifest.json").write_text(json.dumps(MANIFEST), encoding="utf-8")
    (root / "core").mkdir()
    (root / "core/export-guidelines.md").write_text(guidance, encoding="utf-8")
    (root / "core/package.md").write_text(package, encoding="utf-8")
    (root / "src/templates/exports/parts").mkdir(parents=True)
    (root / "src/templates/exports/parts/framework-map.json").write_text(json.dumps(FMAP), encoding="utf-8")
    for part, text in guides.items():
        d = root / "src/templates/exports/parts" / part
        d.mkdir(parents=True)
        (d / "guide.md").write_text(text, encoding="utf-8")
    return root


class MapParsing(unittest.TestCase):
    def test_a_variant_named_with_its_form_is_its_key(self):
        self.assertEqual(cov.keys_named('`matrix` (`form: "quadrant"`)', MANIFEST), {"matrix/quadrant"})

    def test_a_chart_without_a_kind_is_the_default_key(self):
        self.assertEqual(cov.keys_named("`chart`", MANIFEST), {"chart/bar"})

    def test_two_blocks_in_one_cell(self):
        self.assertEqual(cov.keys_named('`text` or `chart` (`kind: "line"`)', MANIFEST), {"text", "chart/line"})

    def test_rows_are_the_map_entries(self):
        self.assertEqual([(r["id"], r["block"], r["layout"]) for r in cov.map_rows(json.dumps(FMAP))],
                         [("ansoff", "matrix/quadrant", "hero-side"), ("kpi", "chart/bar", "bento")])
        self.assertEqual(cov.map_rows("not json"), [])


class Report(unittest.TestCase):
    def test_a_block_needs_a_guide_and_a_map_row_or_a_use(self):
        root = workspace({"matrix-quadrant": "# Quadrant\n", "chart-line": "# Line\n## Use when\nTrends.\n",
                          "text": "# Text\n## Use when\n\n"})
        rep = cov.report(root)["blocks"]
        self.assertIn("map: ansoff", rep["matrix/quadrant"])
        self.assertIn("When to use", rep["chart/line"])
        self.assertIsNone(rep["chart/bar"], "a map entry without a guide is a gap")
        self.assertIsNone(rep["text"], "an empty Use when is a gap")

    def test_layouts_pages_and_fields(self):
        package = "## 5. Before\n`board.closing` here does not count.\n## 6. Build\nWrite `numbers[].name` when known.\n## 7. After\n"
        guidance = GUIDE + "Use `statement` for one sentence. The cover page shows the title. Write `board.closing` when decided.\n"
        rep = cov.report(workspace({}, guidance, package))
        self.assertEqual(rep["layouts"]["hero-side"], "map: ansoff")
        self.assertEqual(rep["layouts"]["statement"], "rule")
        self.assertIsNone(rep["layouts"]["title-rail"])
        self.assertEqual(rep["pages"], {"cover": "rule", "closing": "rule"})
        self.assertEqual(rep["fields"]["numbers[].name"], "package §6")
        self.assertIsNone(rep["fields"]["board.closing"], "only package §6 counts for a field")

    def test_every_gap_is_listed(self):
        found = cov.gaps(cov.report(workspace({})))
        self.assertIn("block chart/bar: no case in the guidance", found)
        self.assertIn("field board.slides[].composition: no case in the guidance", found)  # code review B4
        for name in cov.NEW_ELEMENTS:
            self.assertIn(f"element {name}: no case in the guidance", found)
        self.assertIn("layout title-rail: no case in the guidance", found)
        self.assertIn("field board.slides[].section: no case in the guidance", found)


class Repository(unittest.TestCase):
    def test_every_registered_block_layout_page_and_field_is_listed(self):
        rep = cov.report(ROOT)
        manifest = json.loads((ROOT / "templates/exports/parts/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(sorted(rep["blocks"]), sorted(manifest["blocks"]))
        self.assertEqual(len(rep["layouts"]), 9)
        self.assertEqual(sorted(rep["pages"]), ["closing", "cover"])
        self.assertEqual(len(rep["fields"]), 6)
        self.assertIn("board.slides[].composition", rep["fields"])

    def test_the_new_tech_and_working_page_elements_are_listed(self):  # code review B4, FR-017 to FR-020
        names = set(cov.report(ROOT)["elements"])
        for want in ("tech last page: open questions with owner and blocking", "tech last page: question due",
                     "tech last page: Spec Kit file", "working page: next-step link", "working page: section list",
                     "working page: unknown status", "working page: no topic"):
            self.assertIn(want, names)

    def test_the_repository_has_no_gaps(self):
        self.assertEqual(cov.gaps(cov.report(ROOT)), [])

    def test_the_build_check_fails_on_a_gap_now_the_gate_is_on(self):
        import importlib.util as iu
        spec = iu.spec_from_file_location("vibebiz_build_templates", ROOT / "scripts/build_templates.py")
        bt = iu.module_from_spec(spec)
        spec.loader.exec_module(bt)
        self.assertTrue(bt.COVERAGE_GATE, "spec 009 stage 2 turned the gate on with the guides")
        run = subprocess.run([sys.executable, str(ROOT / "scripts/build_templates.py"), "--check"],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        # A guidance without these cases fails the same check (code review B4).
        import contextlib
        import io
        import unittest.mock
        gap_root = workspace({})
        with unittest.mock.patch.object(bt, "coverage_gaps", lambda: cov.gaps(cov.report(gap_root))), \
                contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(bt.main(["--check"]), 1)
        self.assertIn("coverage: element working page: section list: no case in the guidance", err.getvalue())


if __name__ == "__main__":
    unittest.main()
