"""Structural, security, and build-drift checks for export HTML templates (T007).

Run:
    python3 -m unittest discover -s scripts/checks -p 'test_templates.py' -v
"""
import json
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_templates  # noqa: E402

EXPECTED_CSP = (
    "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; "
    "img-src data:; base-uri 'none'; form-action 'none'"
)
DATA_SCRIPT_RE = re.compile(
    r'<script\s+type="application/json"\s+id="vibebiz-data">(.*?)</script>',
    re.DOTALL,
)


class TemplateBuildTest(unittest.TestCase):
    def test_no_template_drift(self):
        problems = build_templates.template_drift()
        self.assertEqual(problems, [], "Run `python3 scripts/build_templates.py` to sync templates/exports/")

    def test_strict_csp_and_no_unsafe_dom_sinks(self):
        for view in build_templates.VIEWS:
            path = build_templates.OUT_DIR / view["name"]
            text = path.read_text(encoding="utf-8")
            self.assertIn(EXPECTED_CSP, text, f"{view['name']} missing strict CSP")
            # Ensure no innerHTML or outerHTML sinks appear in script code
            scripts = text.split("<script>")[1:]
            self.assertTrue(scripts, f"{view['name']} missing runtime <script>")
            for idx, chunk in enumerate(scripts):
                self.assertNotIn("innerHTML", chunk, f"{view['name']} script[{idx}] contains innerHTML")
                self.assertNotIn("outerHTML", chunk, f"{view['name']} script[{idx}] contains outerHTML")
                self.assertNotIn("insertAdjacentHTML", chunk, f"{view['name']} script[{idx}] contains insertAdjacentHTML")

        for js_file in sorted((build_templates.SRC_DIR).glob("*.js")):
            src = js_file.read_text(encoding="utf-8")
            self.assertNotIn("innerHTML", src, f"{js_file.name} contains innerHTML")
            self.assertNotIn("outerHTML", src, f"{js_file.name} contains outerHTML")
            self.assertNotIn("insertAdjacentHTML", src, f"{js_file.name} contains insertAdjacentHTML")

    def test_embedded_json_escaping_and_validity(self):
        for view in build_templates.VIEWS:
            path = build_templates.OUT_DIR / view["name"]
            text = path.read_text(encoding="utf-8")
            matches = DATA_SCRIPT_RE.findall(text)
            self.assertEqual(len(matches), 1, f"{view['name']} must contain exactly one vibebiz-data block")
            raw_json = matches[0]
            self.assertNotIn("<", raw_json, f"{view['name']} vibebiz-data must escape '<' as \\u003c")
            parsed = json.loads(raw_json)
            self.assertIsInstance(parsed, dict)

    def test_json_escape_helper_escapes_angle_brackets(self):
        escaped = build_templates._escape_json_for_script('{"title":"A <script> B"}')
        self.assertNotIn("<", escaped)
        self.assertIn("\\u003c", escaped)
        self.assertEqual(json.loads(escaped)["title"], "A <script> B")

    def test_board_and_tech_dispatch_include_wave1_and_fallback(self):
        bd = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        tp = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        for needle in (
            "BLOCKS.matrix", "BLOCKS.flow", "BLOCKS.radar", "BLOCKS.pillars",
            "BLOCKS.hub", "BLOCKS.cause", "BLOCKS.canvas", "BLOCKS.tree",
            "fallbackBlock", "VALID_COMPS", "inferComposition",
            "comp-hero-full", "comp-split-50", "comp-top-kpi-strip", "comp-bento", "comp-focus-banner",
        ):
            self.assertIn(needle, bd)
        for needle in (
            "BLOCKS.matrix", "BLOCKS.flow", "BLOCKS.radar", "BLOCKS.pillars",
            "BLOCKS.hub", "BLOCKS.cause", "BLOCKS.canvas", "BLOCKS.tree", "fallbackBlock",
        ):
            self.assertIn(needle, tp)

    def test_review_fixes_present_in_compiled_templates(self):
        bd = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn("var rawItems = figItems(b);", bd)
        self.assertIn('.comp-bento .slide-body:has(> .aside)', bd)
        fit_pos = bd.index('hb.form === "fit"')
        canvas_pos = bd.index('layout === "canvas"')
        self.assertLess(fit_pos, canvas_pos, "fit must infer split-50 before generic canvas hero-full")


if __name__ == "__main__":
    unittest.main()
