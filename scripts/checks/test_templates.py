"""Build-drift and security checks for the working page's template (T007; the board and tech pages were
removed by spec 013, and their checks with them).

Run:
    python3 -m unittest discover -s scripts/checks -p 'test_templates.py' -v
"""
import json
import shutil
import sys
import tempfile
import unittest
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_templates  # noqa: E402

NODE = shutil.which("node")
HARNESS = HERE / "render_harness.js"
WORKING = HERE / "fixtures" / "templates" / "working-page"
BAD_TEXT = ("NaN", "undefined", "notClarified", "[object")
GAP_VI = "Chưa làm rõ"

EXPECTED_CSP = (
    "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; "
    "img-src data:; font-src data:; base-uri 'none'; form-action 'none'"
)
DATA_SCRIPT_RE = re.compile(
    r'<script\s+type="application/json"\s+id="vibebiz-data">(.*?)</script>',
    re.DOTALL,
)


def working_page(stage="every-block", change=None):
    """The one-file working page of a fixture, built by build_templates from the written parts; `change(data)`
    edits the joined data first."""
    data = json.loads(build_templates.working_data(WORKING / stage))
    if change:
        change(data)
    text = json.dumps(data, ensure_ascii=False)
    return build_templates.assemble("working-page", text), text


class TemplateBuildTest(unittest.TestCase):
    def test_no_template_drift(self):
        problems = build_templates.template_drift()
        self.assertEqual(problems, [], "Run `python3 scripts/build_templates.py` to sync templates/exports/")

    def test_working_page_fixtures_carry_the_current_build(self):  # 008 follow-ups: a stale `build`
        build = json.loads((ROOT / "templates/exports/parts/manifest.json").read_text(encoding="utf-8"))["build"]
        for page in sorted((HERE / "fixtures/templates/working-page").glob("*/page.json")):
            with self.subTest(page=page.parent.name):
                self.assertEqual(json.loads(page.read_text(encoding="utf-8"))["build"], build)

    def test_strict_csp_and_no_unsafe_dom_sinks(self):
        text, _ = working_page()
        self.assertIn(EXPECTED_CSP, text, "working page missing strict CSP")
        # Ensure no innerHTML or outerHTML sinks appear in script code
        scripts = text.split("<script>")[1:]
        self.assertTrue(scripts, "working page missing runtime <script>")
        for idx, chunk in enumerate(scripts):
            self.assertNotIn("innerHTML", chunk, f"working page script[{idx}] contains innerHTML")
            self.assertNotIn("outerHTML", chunk, f"working page script[{idx}] contains outerHTML")
            self.assertNotIn("insertAdjacentHTML", chunk, f"working page script[{idx}] contains insertAdjacentHTML")

        js_files = sorted((build_templates.SRC_DIR / "parts").glob("*/*.js"))
        self.assertTrue(js_files, "no part code found under src/templates/exports/parts/")
        for js_file in js_files:
            src = js_file.read_text(encoding="utf-8")
            name = js_file.relative_to(build_templates.SRC_DIR).as_posix()
            self.assertNotIn("innerHTML", src, f"{name} contains innerHTML")
            self.assertNotIn("outerHTML", src, f"{name} contains outerHTML")
            self.assertNotIn("insertAdjacentHTML", src, f"{name} contains insertAdjacentHTML")

    def test_embedded_json_escaping_and_validity(self):
        text, _ = working_page(change=lambda d: d["page"]["idea"].update(title="A </script><b>B"))
        matches = DATA_SCRIPT_RE.findall(text)
        self.assertEqual(len(matches), 1, "the working page must contain exactly one vibebiz-data block")
        raw_json = matches[0]
        self.assertNotIn("<", raw_json, "vibebiz-data must escape '<' as \\u003c")
        parsed = json.loads(raw_json)
        self.assertIsInstance(parsed, dict)
        self.assertEqual(parsed["page"]["idea"]["title"], "A </script><b>B")

    def test_placeholder_text_inside_the_data_is_left_alone(self):  # A09
        out, _ = working_page(change=lambda d: d["page"]["idea"].update(title="{{SHARED_JS}}"))
        data = json.loads(DATA_SCRIPT_RE.search(out).group(1))
        self.assertEqual(data["page"]["idea"]["title"], "{{SHARED_JS}}")
        self.assertEqual(out.count("{{SHARED_JS}}"), 1)
        self.assertIn("function drawWorking", out)

    def test_build_does_not_write_through_a_symlink(self):  # SEC-08
        with tempfile.TemporaryDirectory() as tmp:
            outside = Path(tmp) / "outside.txt"
            outside.write_text("keep", encoding="utf-8")
            out_dir = Path(tmp) / "out"
            out_dir.mkdir()
            (out_dir / "pack.py").symlink_to(outside)
            build_templates.write_templates(build_templates.SRC_DIR, out_dir)
            self.assertEqual(outside.read_text(encoding="utf-8"), "keep")
            self.assertFalse((out_dir / "pack.py").is_symlink())

    def test_build_refuses_a_symlinked_out_dir(self):  # round 2 SN3
        with tempfile.TemporaryDirectory() as tmp:
            real = Path(tmp) / "real"
            real.mkdir()
            link = Path(tmp) / "out"
            link.symlink_to(real, target_is_directory=True)
            with self.assertRaises(ValueError):
                build_templates.write_templates(build_templates.SRC_DIR, link)
            self.assertEqual(list(real.iterdir()), [])

    def test_json_escape_helper_escapes_angle_brackets(self):
        escaped = build_templates._escape_json_for_script('{"title":"A <script> B"}')
        self.assertNotIn("<", escaped)
        self.assertIn("\\u003c", escaped)
        self.assertEqual(json.loads(escaped)["title"], "A <script> B")


if __name__ == "__main__":
    unittest.main()
