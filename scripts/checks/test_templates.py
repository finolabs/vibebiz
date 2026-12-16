"""Structural, security, and build-drift checks for export HTML templates (T007).

Run:
    python3 -m unittest discover -s scripts/checks -p 'test_templates.py' -v
"""
import copy
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_templates  # noqa: E402

NODE = shutil.which("node")
HARNESS = HERE / "render_harness.js"
FIX = HERE / "fixtures" / "package"
# Template tests that pin slide content read a frozen copy of the spec 005
# example, so the shipped example can change without breaking them.
EXAMPLE_DATA = Path(__file__).resolve().parent / "fixtures" / "templates" / "example_005_data.json"
SHIPPED_EXAMPLE = ROOT / "examples" / "000-giu-chan-khach-cu" / "exports" / "data.json"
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

        js_files = sorted((build_templates.SRC_DIR / "parts").glob("*/*.js"))
        self.assertTrue(js_files, "no part code found under src/templates/exports/parts/")
        for js_file in js_files:
            src = js_file.read_text(encoding="utf-8")
            name = js_file.relative_to(build_templates.SRC_DIR).as_posix()
            self.assertNotIn("innerHTML", src, f"{name} contains innerHTML")
            self.assertNotIn("outerHTML", src, f"{name} contains outerHTML")
            self.assertNotIn("insertAdjacentHTML", src, f"{name} contains insertAdjacentHTML")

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

    def test_placeholder_text_inside_the_sample_is_left_alone(self):  # A09
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src"
            shutil.copytree(build_templates.SRC_DIR, src)
            sample = json.loads((src / "sample-data.json").read_text(encoding="utf-8"))
            sample["idea"]["title"] = "{{SHARED_JS}}"
            (src / "sample-data.json").write_text(json.dumps(sample, ensure_ascii=False), encoding="utf-8")
            out = build_templates.render_view(build_templates.VIEWS[0], src)
        data = json.loads(DATA_SCRIPT_RE.search(out).group(1))
        self.assertEqual(data["idea"]["title"], "{{SHARED_JS}}")
        self.assertEqual(out.count("{{SHARED_JS}}"), 1)
        self.assertIn("function sanitizeSvg", out)

    def test_build_does_not_write_through_a_symlink(self):  # SEC-08
        with tempfile.TemporaryDirectory() as tmp:
            outside = Path(tmp) / "outside.txt"
            outside.write_text("keep", encoding="utf-8")
            out_dir = Path(tmp) / "out"
            out_dir.mkdir()
            (out_dir / "board-deck.html").symlink_to(outside)
            build_templates.write_templates(build_templates.SRC_DIR, out_dir)
            self.assertEqual(outside.read_text(encoding="utf-8"), "keep")
            self.assertFalse((out_dir / "board-deck.html").is_symlink())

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

    def test_board_and_tech_dispatch_include_wave1_and_fallback(self):
        bd = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        tp = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        # Blocks are looked up by the contract's key rule: a variant type by "type/value", any other type by itself.
        blocks = (
            {"type": "matrix", "form": "quadrant"}, {"type": "flow", "form": "chevron"},
            {"type": "radar"}, {"type": "pillars"}, {"type": "hub"},
            {"type": "cause", "form": "whys"}, {"type": "canvas", "form": "fit"}, {"type": "tree"},
        )
        for page in (bd, tp):
            keys = re.findall(r'\bregister\("([^"]+)", ', page)
            self.assertEqual(len(keys), len(set(keys)), "a block key is registered twice")
            for b in blocks:
                variant = {"matrix": "form", "flow": "form", "cause": "form", "canvas": "form"}.get(b["type"])
                key = b["type"] + "/" + b[variant] if variant else b["type"]
                self.assertIn(key, keys)
            self.assertIn("fallbackBlock", page)
        for needle in (
            "VALID_COMPS", "inferComposition",
            "comp-hero-full", "comp-split-50", "comp-top-kpi-strip", "comp-bento", "comp-focus-banner",
        ):
            self.assertIn(needle, bd)

    def test_review_fixes_present_in_compiled_templates(self):
        bd = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn("var rawItems = figItems(b);", bd)
        self.assertIn('.comp-bento .slide-body:has(> .aside)', bd)
        fit_pos = bd.index('hb.form === "fit"')
        canvas_pos = bd.index('layout === "canvas"')
        self.assertLess(fit_pos, canvas_pos, "fit must infer split-50 before generic canvas hero-full")


def _load(name):
    return json.loads((FIX / name).read_text(encoding="utf-8"))


def _slide(data, n):
    return next(s for s in data["board"]["slides"] if str(s["n"]) == str(n))


def _section(data, sid):
    return next(s for s in data["tech"]["sections"] if s["id"] == sid)


def _fig(data, fid):
    return next(f for f in data["numbers"] if f["id"] == fid)


def _text(markup):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", markup)).replace("&lt;", "<").replace("&amp;", "&")


def _to_tech(data, n, index, sid="business-context"):
    """Show board slide n's block `index` in a tech section too (same data, doc role)."""
    _section(data, sid)["content"] = [copy.deepcopy(_slide(data, n)["blocks"][index])]


def render(view, data, styles=False):
    """Run a built template's renderer on `data` under node with a minimal DOM shim."""
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False)
        path = handle.name
    try:
        out = subprocess.run([NODE, str(HARNESS), str(build_templates.OUT_DIR / f"{view}.html"), path]
                             + (["--styles"] if styles else []),
                             capture_output=True, text=True, timeout=120)
    finally:
        os.unlink(path)
    result = json.loads(out.stdout)
    if not result["ok"]:
        raise AssertionError(f"{view} renderer threw: {result['error']}")
    return result


def slide_markup(result, n):
    m = re.search(r'<div class="frame" id="slide-%s">(.*?)(?=<div class="frame" id="slide-|$)' % re.escape(str(n)),
                  result["markup"], re.S)
    return m.group(1) if m else ""


def section_markup(result, sid):
    m = re.search(r'<section class="doc-section[^"]*" id="%s">(.*?)</section>' % re.escape(sid), result["markup"], re.S)
    return m.group(1) if m else ""


def at_rule_css(html, prelude):
    """The rules inside every block of the at-rule `prelude` on a page, in page order: each part of the
    templates puts its own rules under the same at-rule (spec 008), so one at-rule has several blocks."""
    out, start = [], 0
    while True:
        i = html.find(prelude + " {", start)
        if i < 0:
            return "\n".join(out)
        j, depth = i + len(prelude) + 1, 0
        while True:
            depth += {"{": 1, "}": -1}.get(html[j], 0)
            j += 1
            if not depth:
                break
        out.append(html[i + len(prelude) + 2:j - 1])
        start = j


def top_level_css(html):
    """The style text of a page outside every at-rule block (container and media queries), whatever its indentation."""
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S))
    out, i, depth, n = [], 0, 0, len(css)
    while i < n:
        ch = css[i]
        if ch == "@" and depth == 0:
            j = i
            while j < n and css[j] not in "{;":
                j += 1
            if j < n and css[j] == "{":
                d = 0
                while j < n:
                    d += {"{": 1, "}": -1}.get(css[j], 0)
                    j += 1
                    if not d:
                        break
            else:
                j += 1
            i = j
            continue
        depth += {"{": 1, "}": -1}.get(ch, 0)
        out.append(ch)
        i += 1
    return "".join(out)


def css_rules_with(css, needle):
    """The rules of `css` (no nested blocks) whose selector holds `needle`, joined."""
    return "\n".join(m.group(0) for m in re.finditer(r"[^{}]*\{[^{}]*\}", css) if needle in m.group(0).split("{")[0])


# ---- Board/tech parity (UI review round 1) ----
PARITY_DOCS = [FIX / f"valid_wave{n}_blocks.json" for n in (1, 2, 3)] + [EXAMPLE_DATA, SHIPPED_EXAMPLE]
# Block types and forms added by spec 005, plus the older chart, meter, compare and timeline kinds
# (a tech copy of the example's line chart once dropped its target unnoticed).
PARITY_KEYS = {("matrix", "quadrant"), ("matrix", "scatter"), ("matrix", "heatmap"), ("chart", "waterfall"),
               ("chart", "hbar"), ("chart", "stacked"), ("chart", "range"), ("chart", "slope"), ("chart", "bullet"),
               ("radar", None), ("pillars", None), ("hub", None), ("flow", "chevron"), ("flow", "stage-gate"),
               ("flow", "funnel"), ("flow", "sipoc"), ("flow", "value-chain"), ("cause", "whys"),
               ("cause", "fishbone"), ("cause", "forces"), ("canvas", "fit"), ("canvas", "buckets"),
               ("canvas", "scorecard"), ("tree", None),
               ("chart", "line"), ("chart", "bar"), ("meter", "gauge"), ("meter", "donut"), ("compare", "bars"),
               ("compare", "cards"), ("timeline", "gantt"), ("timeline", "steps")}
# Fields that style or link a block rather than name an item; the board shows none of them as an item label.
PARITY_SKIP = {"type", "form", "kind", "tone", "status", "ref", "refs", "figure_ids", "band_refs", "estimate_label",
               "composition", "role", "icon", "id", "n", "source", "period", "unit", "group"}


def _block_key(b):
    return (b.get("type"), b.get("form") or b.get("kind"))


def _block_labels(node, out):
    """Every item text in a block (labels, steps, causes, cells), skipping styling and link fields."""
    if isinstance(node, dict):
        for k, v in node.items():
            if k not in PARITY_SKIP and not k.endswith("_ref"):
                _block_labels(v, out)
    elif isinstance(node, list):
        for v in node:
            _block_labels(v, out)
    elif isinstance(node, str) and node.strip() and "{{" not in node:
        out.append(re.sub(r"\s+", " ", node.strip()))
    return out


def _block_refs(node, out):
    if isinstance(node, dict):
        for k, v in node.items():
            if isinstance(v, str) and (k == "ref" or k.endswith("_ref")):
                out.append(v)
            elif k in ("refs", "figure_ids", "band_refs") and isinstance(v, list):
                out.extend(x for x in v if isinstance(x, str))
            else:
                _block_refs(v, out)
    elif isinstance(node, list):
        for v in node:
            _block_refs(v, out)
    elif isinstance(node, str):
        out.extend(re.findall(r"\{\{([^}]+)\}\}", node))
    return out


def _item_lists(node, out):
    """The names of each ordered list of items in a block (stages, steps, rows, branches, KRs...)."""
    if isinstance(node, dict):
        for v in node.values():
            _item_lists(v, out)
    elif isinstance(node, list):
        names = [str(x.get("label") or x.get("text") or x.get("title") or "").strip()
                 for x in node if isinstance(x, dict)]
        names = [re.sub(r"\s+", " ", s) for s in names if len(s) > 2 and "{{" not in s]
        if len(names) > 1 and len(set(names)) == len(names):
            out.append(names)
        for v in node:
            _item_lists(v, out)
    return out


def _vi_number(v):
    """A figure's number as the vi-VN templates print it (1.234,5)."""
    s = f"{v:,.6f}".rstrip("0").rstrip(".") if isinstance(v, float) else f"{v:,}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


class _Units(HTMLParser):
    """The text of every element and text node (a cell, a list item, a label...) and every `data-label`,
    plus, for each record (a table row or list item), the units inside it, so matches respect element
    boundaries and a label/value pair can be checked within one record."""
    ROWS = {"tr", "li"}
    VOID = {"br", "img", "hr", "input", "meta", "link", "col", "wbr", "source", "area", "base", "embed"}

    def __init__(self, markup):
        super().__init__(convert_charrefs=True)
        self.stack, self.units, self.rows = [], [], []
        self.feed(markup)
        self.close()
        while self.stack:
            self._pop()

    def _add(self, text):
        if text:
            self.units.append(text)
            for frame in self.stack:
                frame[2].append(text)

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "data-label" and v:
                self._add(_norm(v))
        if tag not in self.VOID:
            self.stack.append([tag, [], []])

    def handle_endtag(self, tag):
        if any(f[0] == tag for f in self.stack):
            while self.stack and self._pop() != tag:
                pass

    def handle_data(self, data):
        for frame in self.stack:
            frame[1].append(data)
        self._add(_norm(data))

    def _pop(self):
        tag, parts, inner = self.stack.pop()
        text = _norm(" ".join(parts))
        self._add(text)
        if tag in self.ROWS and text:
            self.rows.append(inner + [text])
        return tag


def _norm(s):
    return re.sub(r"\s+", " ", s).strip()


# A label counts only as a whole element text or a segment between separators ("Khách" is not in "Khách cũ").
_SEP = r"[:;·,()\[\]—–|/→=•]"


def _label_in(label, texts):
    pat = re.compile(r"(?:^(?:\d+[.)])?|%s)\s*%s\s*(?:%s|$)" % (_SEP, re.escape(label), _SEP))
    return any(pat.search(t) for t in texts)


def _num_in(num, texts):
    """A number as a token: no digit, or a digit group or decimal part, on either side."""
    pat = re.compile(r"(?<![\d.,])%s(?![\d]|[.,]\d)" % re.escape(num))
    return any(pat.search(t) for t in texts)


def _item_values(node, figs, out, item=False):
    """(label, number) for each list item that names itself and points at one numeric figure."""
    if isinstance(node, dict):
        label = next((node[k] for k in ("label", "name", "title", "text")
                      if isinstance(node.get(k), str) and node[k].strip() and "{{" not in node[k]), None)
        refs = [v for k, v in node.items() if isinstance(v, str) and (k == "ref" or k.endswith("_ref"))]
        if item and label and len(refs) == 1:
            f = figs.get(refs[0])
            if f and isinstance(f.get("value"), (int, float)) and not isinstance(f.get("value"), bool):
                out.append((_norm(label), _vi_number(f["value"])))
        for v in node.values():
            _item_values(v, figs, out)
    elif isinstance(node, list):
        for v in node:
            _item_values(v, figs, out, True)
    return out


def _parity_misses(data, block, board_markup, tech_markup):
    """Item labels, figure numbers and label/value pairs the board shows for `block` that the tech view
    lacks, matched on element boundaries; a pair must sit in one tech record (row or list item)."""
    figs = {f["id"]: f for f in data["numbers"] if isinstance(f, dict)}
    bu, tu = _Units(board_markup), _Units(tech_markup)
    miss = [s for s in _block_labels(block, []) if _label_in(s, bu.units) and not _label_in(s, tu.units)]
    for ref in _block_refs(block, []):
        f = figs.get(ref)
        if f and isinstance(f.get("value"), (int, float)) and not isinstance(f.get("value"), bool):
            num = _vi_number(f["value"])
            if _num_in(num, bu.units) and not _num_in(num, tu.units):
                miss.append(f"{ref}={num}")
    # Per item: a tech record that names the item also carries its value.
    for label, num in _item_values(block, figs, []):
        rows = [r for r in tu.rows if _label_in(label, r)]
        if rows and _label_in(label, bu.units) and _num_in(num, bu.units) and not any(_num_in(num, r) for r in rows):
            miss.append(f"{label}: {num} not in its row")
    return miss


def _board_match(data, tb):
    """The board slide and block a tech block copies: the board block whose `id` its `mirror_of` names.
    A tech block without `mirror_of` is never compared (code review round 8, N2), as in the package check."""
    if "mirror_of" not in tb:
        return None
    cands = [(s, b) for s in data["board"]["slides"] for b in s.get("blocks", []) if isinstance(b, dict)]
    return next(((s, b) for s, b in cands if b.get("id") == tb["mirror_of"]), None)


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class BoardTechParity(unittest.TestCase):
    """The tech view shows every item and figure the board shows for the same block, in both directions of
    the data: blocks the package repeats in a tech section, and any board block rendered in the doc role."""

    # Tech sections that repeat a board block carry the whole block, never a subset.
    def test_tech_sections_repeat_every_board_item(self):
        for path in PARITY_DOCS:
            data = json.loads(path.read_text(encoding="utf-8"))
            board, tech = render("board-deck", data), render("tech-prd", data)
            for sec in data["tech"]["sections"]:
                for tb in [b for b in sec.get("content") or [] if isinstance(b, dict)]:
                    key = _block_key(tb)
                    if key not in PARITY_KEYS:
                        continue
                    match = _board_match(data, tb)
                    if "mirror_of" in tb:
                        self.assertIsNotNone(match, f"{path.name}: mirror_of {tb['mirror_of']!r} names no board block")
                    if not match:
                        continue
                    slide, bb = match
                    with self.subTest(doc=path.name, section=sec["id"], block=key):
                        self.assertEqual(_parity_misses(data, bb, slide_markup(board, slide["n"]),
                                                         section_markup(tech, "sec-" + sec["id"])), [])

    # Every board block, rendered in a tech section, keeps all its items, figures and their order.
    def test_doc_role_renders_every_board_item(self):
        for path in PARITY_DOCS:
            data = json.loads(path.read_text(encoding="utf-8"))
            board = render("board-deck", data)
            pairs = []
            for s in data["board"]["slides"]:
                for i, b in enumerate(s.get("blocks", [])):
                    sid = f"parity-{s['n']}-{i}"
                    data["tech"]["sections"].append({"id": sid, "heading": sid, "source_fields": ["Plan"],
                                                     "content": [copy.deepcopy(b)]})
                    pairs.append((s["n"], b, "sec-" + sid))
            tech = render("tech-prd", data)
            for n, b, sid in pairs:
                bm, tm = slide_markup(board, n), section_markup(tech, sid)
                bt, tt = _text(bm), _text(tm)
                with self.subTest(doc=path.name, slide=n, block=_block_key(b)):
                    self.assertEqual(_parity_misses(data, b, bm, tm), [])
                    if _block_key(b) in PARITY_KEYS:
                        for names in _item_lists(b, []):
                            names = [s for s in names if s in bt]
                            pos = -1
                            for s in names:
                                pos = tt.find(s, pos + 1)
                                self.assertGreaterEqual(pos, 0, f"{s!r} out of order in {names}")


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class UiReviewRound1(unittest.TestCase):
    """Pin the runtime fixes of the spec 005 UI review, round 1 (board and tech screenshots)."""

    # Tech blocking: the stage-gate rows carry metric, pass condition and stop rule; no gate is said once.
    def test_stage_gate_rows_carry_conditions_and_say_when_no_gate(self):
        data = _load("valid_wave1_blocks.json")
        tech = section_markup(render("tech-prd", data), "sec-non-functional")
        text = _text(tech)
        self.assertIn("30 nhân viên", text)
        self.assertIn("Dừng nếu sai lệch > 5%", text)
        self.assertIn('colspan="3"', tech)
        self.assertIn("Không có cổng sau giai đoạn này", text)
        self.assertNotIn("— — —", text)
        del _slide(data, 9)["blocks"][0]["stages"][0]["gate"]["kill_rule"]
        _to_tech(data, 9, 0, "non-functional")
        row = re.search(r"<tr>.*?</tr>", section_markup(render("tech-prd", data), "sec-non-functional").split("<tbody>")[1]).group(0)
        self.assertIn('<td data-label="Điều kiện dừng"><span class="tag-gap">Chưa làm rõ</span></td>', row)
        board = _text(slide_markup(render("board-deck", data), 9))
        self.assertIn("Đi tiếp khi: Độ chính xác tồn kho đạt ngưỡng", board)
        self.assertIn("Điều kiện dừng Chưa làm rõ", board)  # the missing kill rule stays a gap on the slide

    # Board blocking: trace-bar widths are exact shares; a narrow segment's label sits outside; badge on its own line.
    def test_trace_bar_is_proportional_with_outside_labels(self):
        trace = slide_markup(render("board-deck", _load("valid_wave2_blocks.json"), styles=True), "trace")
        segs = re.findall(r'<div class="kind-seg ([^"]*)" title="([^"]*)" style="width: ([0-9.]+)%">([^<]*)</div>', trace)
        self.assertEqual([(c, t, w, x) for c, t, w, x in segs], [
            ("is-measured", "15 đo thực tế", "41.67", "15 đo thực tế"),
            ("is-assumed is-narrow", "3 giả định", "8.33", ""),
            ("is-estimate", "18 ước tính", "50", "18 ước tính")])
        self.assertIn('<div class="kind-legend"><span class="kind-key"><span class="kind-sw is-assumed"></span>3 giả định</span></div>', trace)
        # UI round 2: the roadmap gate's figures trace to their source on page 9.
        self.assertIn("Kế hoạch triển khai Q1", _text(trace))
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".kind-note { display: flex; justify-content: flex-end; margin-top: 0.6em; }", html)

    # Board blocking: the excluded B2B branch sits outside the equation and keeps readable text.
    def test_tree_excluded_branch_sits_outside_the_equation(self):
        board = slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 2)
        level = board.index('class="tree-kids vb-tree-level is-d1"')
        out = board.index('class="vb-tree-out"')
        self.assertLess(level, out)
        self.assertNotIn("Đơn hàng kênh bán sỉ B2B", board[level:out])
        self.assertIn("Ngoài phép tính", _text(board[out:]))
        # UI round 2: the card sits in a branch wrapper, which hides the tree connector into it.
        self.assertIn('<div class="vb-tree-branch"><div class="tree-node vb-tree-node is-excluded">', board[out:])
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertNotIn("text-decoration: line-through", html)
        self.assertIn(".vb-tree-out .tree-node::before", html)

    # Code review N1: an excluded branch keeps its children on the board, with no gap badge for a parent.
    def test_tree_excluded_branch_keeps_its_children(self):
        data = _load("valid_wave3_blocks.json")
        b2b = _slide(data, 2)["blocks"][0]["children"][2]
        del b2b["text"]
        b2b["children"] = [{"label": "Đơn đại lý cấp hai", "text": "Chờ hợp đồng khung"}]
        board = slide_markup(render("board-deck", data), 2)
        out = board[board.index('class="vb-tree-out"'):]
        self.assertIn("Đơn đại lý cấp hai", _text(out))
        self.assertIn("Chờ hợp đồng khung", _text(out))
        self.assertIn('class="vb-tree-sub is-d2"', out)
        self.assertNotIn("Chưa làm rõ", _text(out))

    # Code review N8: an excluded branch shows its operator between its card and children, as an included one does.
    def test_tree_excluded_branch_shows_its_operator(self):
        data = _load("valid_wave3_blocks.json")
        b2b = _slide(data, 2)["blocks"][0]["children"][2]
        b2b["operator"] = "+"
        b2b["children"] = [{"label": "Đơn đại lý cấp hai"}, {"label": "Đơn dự án"}]
        board = slide_markup(render("board-deck", data), 2)
        out = board[board.index('class="vb-tree-out"'):]
        self.assertIn('<div class="vb-tree-op-row is-sub"><span class="vb-tree-op is-sub">+</span></div>', out)

    # Tech status: a field listed for several places shows once, with each place.
    def test_gap_summary_merges_repeated_fields(self):
        gaps = _text(re.search(r'<section[^>]*id="gaps">(.*?)</section>', render("tech-prd", _load("valid_wave2_blocks.json"))["markup"], re.S).group(1))
        self.assertEqual(gaps.count("Quy trình đổi tuyến khi đối tác quá tải"), 1)
        self.assertIn("Quy trình đổi tuyến khi đối tác quá tải (Trang 6 của bản trình bày; Yêu cầu)", gaps)
        self.assertEqual(gaps.count("Chưa làm rõ"), 3)

    # Code review N6: a field listed twice for the same place names that place once.
    def test_gap_summary_names_each_place_once(self):
        data = _load("valid_wave2_blocks.json")
        dup = next(g for g in data["gaps"] if g.get("field") == "Quy trình đổi tuyến khi đối tác quá tải")
        data["gaps"].append(copy.deepcopy(dup))
        gaps = _text(re.search(r'<section[^>]*id="gaps">(.*?)</section>', render("tech-prd", data)["markup"], re.S).group(1))
        self.assertIn("Quy trình đổi tuyến khi đối tác quá tải (Trang 6 của bản trình bày; Yêu cầu)", gaps)

    # Cowork smoke test 12/12/2026: a page reference matches the number printed on that slide (the cover is page 1),
    # and a gap block in the slide body is not repeated under the message.
    def test_page_references_match_the_printed_pages(self):
        data = _load("valid_wave1_blocks.json")
        result = render("board-deck", data)
        printed = re.search(r'class="pageno">(\d+) / ', slide_markup(result, 4)).group(1)
        self.assertEqual(printed, "05")
        app = result["markup"][result["markup"].index('id="slide-appendix"'):]
        self.assertIn("Tích hợp đối tác ngoài chưa rõ API (Trang 5)", _text(app))
        heads = re.findall(r'<th scope="col"[^>]*>([^<]*)</th>', re.search(r'<table class="trace-matrix">.*?</table>', result["markup"], re.S).group(0))
        self.assertEqual(heads[-10:], ["2", "3", "4", "5", "6", "7", "8", "9", "10", "PL"])

    def test_phone_text_keeps_its_line_height(self):
        # Font sizes have a px floor, so a line height in slide units would stack the lines on a phone.
        for css in sorted((ROOT / "src/templates/exports/parts").glob("*/*.css")):
            for rule in re.findall(r"line-height:[^;}]*", css.read_text(encoding="utf-8")):
                self.assertNotIn("var(--u)", rule, css)

    def test_line_and_bar_charts_bring_their_phone_form(self):
        board = render("board-deck", json.loads(EXAMPLE_DATA.read_text(encoding="utf-8")))
        for n in (2, 7):
            self.assertIn("vb-phone-only", slide_markup(board, n))
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".line-path { fill: none;", html)

    def test_bar_list_draws_losses_left_of_a_shared_zero(self):
        data = _load("valid_wave1_blocks.json")
        base = _fig(data, "N-w1-sp-1a")
        data["numbers"] += [dict(base, id="N-ls-%d" % i, value=v, unit="triệu đ") for i, v in enumerate((-100, -50, 100))]
        items = [{"ref": "N-ls-%d" % i, "caption": "Kho %d" % i} for i in range(3)]
        data["board"]["slides"][7]["blocks"] = [{"type": "chart", "kind": "bar", "source": "Nhật ký", "period": "2026-Q3", "items": items}]
        html = slide_markup(render("board-deck", data, styles=True), 8)
        bars = [(neg, float(w), float(m)) for neg, w, m in re.findall(
            r'<span class="bar-fill( is-neg)?" style="width: ?([\d.]+)%; ?margin-left: ?([\d.]+)%', html)]
        self.assertEqual(bars, [(" is-neg", 40.0, 0.0), (" is-neg", 20.0, 20.0), ("", 40.0, 40.0)], html[-1500:])

    def test_tech_gap_list_names_the_deck_for_a_page(self):
        tech = _text(str(render("tech-prd", json.loads(EXAMPLE_DATA.read_text(encoding="utf-8")))))
        self.assertIn("của bản trình bày", tech)

    def test_narrow_footer_wraps_and_drops_the_wide_fit_marks(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".foot-lines { white-space: normal; overflow-wrap: anywhere; }", html)
        fit = html[html.index("function fitSlides()"):]
        self.assertLess(fit.index("/ is-over/g"), fit.index("w < 900"))

    # Print fits the slides at the paper's width, whatever the window's, then the screen fit comes back.
    def test_print_fits_slides_at_the_paper_width(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn('addEventListener("beforeprint", fitForPrint)', html)
        self.assertIn('addEventListener("afterprint", fitSlides)', html)
        paper = re.search(r"@page \{ size: ([\d.]+mm) 190\.5mm; margin: 0; \}", html)[1]
        body = html[html.index("function fitForPrint()"):]
        steps = ['setProperty("width", "%s")' % paper, "fitSlides();", 'removeProperty("width")']
        self.assertEqual([body.index(s) for s in steps], sorted(body.index(s) for s in steps))

    def test_gap_block_is_not_repeated_under_the_message(self):
        data = _load("valid_wave1_blocks.json")
        data["gaps"].append({"field": "plan.Cost: Chi phí hằng năm", "slide": 7})
        _slide(data, 7)["blocks"].append({"type": "gap", "field": "Chi phí hằng năm"})
        self.assertEqual(_text(slide_markup(render("board-deck", data), 7)).count("Chi phí hằng năm"), 1)

    # Tech phone: every table cell carries its column name, so a narrow screen shows stacked records.
    def test_tech_tables_label_every_cell_for_stacked_records(self):
        markup = render("tech-prd", _load("valid_wave1_blocks.json"))["markup"]
        self.assertIn('<td class="item-id" data-label="Mã">N-w1-', markup)
        self.assertNotRegex(markup, r"<td(?: class=\"[^\"]*\")?>")
        html = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        self.assertIn("td[data-label]::before { content: attr(data-label);", html)
        self.assertIn(".item-id { white-space: nowrap; }", html)

    # Board phone: dense figures carry their tech-view list, shown only on a phone-width slide.
    def test_board_dense_figures_carry_phone_lists(self):
        board = render("board-deck", _load("valid_wave2_blocks.json"))
        for n, kind, replace in ((4, "radar", False), (5, "hub", True), (8, "fishbone", True)):
            with self.subTest(block=kind):
                s = slide_markup(board, n)
                self.assertIn('class="vb-phone-pair"', s)
                self.assertEqual("vb-wide-only" in s, replace)
                phone = s[s.index("vb-phone-only"):]
                if "<table" in phone:
                    self.assertIn("data-label=", phone)
        hub = slide_markup(board, 5)
        self.assertIn("Thưởng KPI đóng gói", _text(hub[hub.index("vb-phone-only"):]))
        w1 = render("board-deck", _load("valid_wave1_blocks.json"))
        self.assertIn("vb-phone-only is-extra", slide_markup(w1, 2))  # waterfall values as rows
        fit = slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 4)
        self.assertIn("vb-phone-only", fit)

    # Board phone: each stacked quadrant names its two axis ends.
    def test_quadrants_name_their_axis_ends(self):
        board = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 4)
        self.assertEqual(re.findall(r'<div class="vb-quad-coords">([^<]*)</div>', board), [
            "Tác động cao; Ít công sức", "Tác động cao; Nhiều công sức",
            "Tác động thấp; Ít công sức", "Tác động thấp; Nhiều công sức"])

    # Board labels: keys for RACI letters and bubble size; options without a figure say so.
    def test_keys_for_raci_and_bubble_size_and_options_without_measure(self):
        data = _load("valid_wave1_blocks.json")
        board = render("board-deck", data)
        # Part 1 v4 (2c): the letters are bold beside their words, and the key names the tinted main role.
        self.assertIn("R người thực hiện; A người chịu trách nhiệm cuối; C người góp ý; I người được báo",
                      re.sub(r"</?b>", "", slide_markup(board, 6)))
        # Part 1 v4 (2c): the bubble key draws a ring for each real size with its value.
        key = re.search(r'<div class="vb-scatter-key"><span class="vb-scatter-kl">Cỡ bóng</span>(.*?)</div>',
                        slide_markup(board, 5), re.S)
        self.assertTrue(key)
        self.assertGreaterEqual(key.group(1).count('class="vb-scatter-kc"'), 1)
        self.assertIn("R: người thực hiện", _text(section_markup(render("tech-prd", data), "sec-requirements")))
        legacy = slide_markup(render("board-deck", _load("valid_legacy_compat.json")), 4)
        self.assertEqual(legacy.count("Không có số đo"), 2)
        self.assertNotIn('<div class="opt-track"></div>', legacy)

    # Line charts: a value label sits below a dot whose neighbours are all higher, off the stroke.
    def test_line_labels_move_below_local_minima(self):
        board = slide_markup(render("board-deck", _load("valid_legacy_compat.json")), 2)
        ys = [float(y) for y in re.findall(r'<text x="[0-9.]+" y="([0-9.]+)"[^>]*class="vc-v vc-lv"', board)]
        dots = [float(y) for y in re.findall(r'<circle cx="[0-9.]+" cy="([0-9.]+)"[^>]*class="vc-dot"', board)]
        data = _load("valid_legacy_compat.json")
        vals = [_fig(data, it["ref"])["value"] for it in _slide(data, 2)["blocks"][3]["items"]]
        self.assertEqual(len(ys), len(vals))
        below = 0
        for i, v in enumerate(vals):
            nb = [vals[j] for j in (i - 1, i + 1) if 0 <= j < len(vals)]
            with self.subTest(point=i):
                if all(n > v for n in nb):
                    below += 1
                    self.assertGreater(ys[i], dots[i])
                else:
                    self.assertLess(ys[i], dots[i])
        self.assertGreater(below, 0)

    # CSS-only fixes: target lines pass behind values, labels get a halo, secondary marks reach 3:1.
    def test_collision_and_contrast_rules_in_compiled_templates(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        for rule in (".bar-value { position: relative; z-index: 1; background: var(--surface);",
                     "paint-order: stroke fill;",
                     ".g-gapnote .tag-gap { background: var(--surface);",
                     ".vb-quad-yaxis, .vb-quad-xaxis { display: none; }",
                     ".trace-matrix td:has(> .dot.is-none) { display: none; }"):
            self.assertIn(rule, html)
        # Part 1 v4 (2c): bones and twigs in --mark-2 (3:1 on the surface), the marked branch in the accent.
        self.assertIn(".vc .vb-fishbone-rib, .vc .vb-fishbone-twig { stroke: var(--mark-2); stroke-width: 1.5; }", html)
        self.assertIn(".vc .is-hl > .vb-fishbone-rib, .vc .is-hl > .vb-fishbone-twig { stroke: var(--accent); }", html)
        self.assertIn(".vc .vb-slope-line { stroke: var(--mark-2); stroke-width: 2; }", html)  # part 1 v4 (2c)


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class UiReviewRound2(unittest.TestCase):
    """Pin the runtime fixes of the spec 005 UI review, round 2 (captures in ui-review-005/r2b)."""

    # Tech blocking: a table-shaped chart uses the section width, cells never split a word, nothing widens a section.
    def test_tech_tables_get_room_and_sections_wrap(self):
        html = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        for rule in (".doc .chart.vb-chart-doc, .doc .chart.vb-radar-doc { max-width: none; }",
                     "th, td { overflow-wrap: break-word; }",
                     ".doc-section { overflow-wrap: break-word; }",
                     ".doc-section > *, .doc-section figure { max-width: 100%; min-width: 0; }",
                     ".figures-table thead { position: static;",
                     ".compare:has(.side-list) { grid-template-columns: minmax(0, 1fr); }"):
            self.assertIn(rule, html)
        self.assertNotIn(".compare { grid-template-columns: minmax(0, 1fr); }", html)

    # Board and tech: each bullet band is named with its bounds, so the headline can be checked.
    # UI round 3: no shared endpoints, the scale maximum named, a bound never split across lines.
    def test_bullet_bands_name_their_bounds(self):
        data = _load("valid_wave3_blocks.json")
        board = slide_markup(render("board-deck", data), 7)
        # UI round 4: the stretch above "Tốt" is named, so no reading is left without a band.
        # Part 1 v4 (2c): the first band is named by its bound, every band edge is a tick under the bands, the
        # scale end carries the unit and the unbanded stretch is a dashed box, named in the plot or, too short, in the key.
        svg = re.search(r'<svg[^>]*vb-bullet-svg.*?</svg>', board, re.S).group(0)
        names = re.findall(r'class="vb-bullet-bname(?: is-b1)?">([^<]*)<', svg)
        self.assertEqual([n for n in names if n.startswith("kém")], ["kém dưới 70%", "kém dưới 75%", "kém dưới 3,2"])
        ticks = re.findall(r'class="vc-tk">([^<]*)<', svg)
        self.assertEqual(ticks[:5], ["0", "70", "85", "98", "100%"])
        self.assertEqual(ticks[-5:], ["0", "3,2", "4", "4,8", "5 điểm"])
        self.assertEqual(len(re.findall(r'class="vb-bullet-tail"', svg)), 3)
        self.assertIn("ngoài dải", _text(board).lower())
        tech = _text(section_markup(render("tech-prd", data), "sec-success-criteria"))
        self.assertIn("Kém < 3,2 điểm ; Đạt 3,2 điểm – dưới 4 điểm ; Tốt 4 điểm – 4,8 điểm", tech)

    # Tech: an OKR result without a baseline says so; later rows name their objective or group.
    def test_scorecard_and_value_chain_rows_name_their_group(self):
        data = _load("valid_wave3_blocks.json")
        tech = render("tech-prd", data)
        okr = _text(section_markup(tech, "sec-success-criteria"))
        self.assertIn("Giảm sai lệch tồn kho chi nhánh Chưa làm rõ", okr)
        self.assertIn("Chờ số hiện tại", okr)
        self.assertIn("↳ Rút ngắn chu kỳ xử lý đơn hoàn", okr)
        self.assertNotRegex(tech["markup"], r">↳<")

    # Code review N9 + UI round 3: a KR without actual_ref reads the same on board and tech, with no
    # gap badge the data does not mark and no empty track that reads as 0%.
    def test_scorecard_kr_without_actual_matches_on_board_and_tech(self):
        data = _load("valid_wave3_blocks.json")
        board = slide_markup(render("board-deck", data), 1)
        start = board.index('<td class="vb-sc-kr-text">Giảm sai lệch tồn kho chi nhánh')
        row = board[start:board.index("</tr>", start)]
        # Spec 009: the "Hiện tại" cell of the OKR table says it in words; the card draws no track at all.
        self.assertIn('<td class="num-cell vb-sc-actual"><span class="vb-sc-none">Chưa làm rõ</span></td>', row)
        self.assertNotIn("vb-sc-bar-svg", board)
        self.assertNotIn("tag-gap", row)
        tech = section_markup(render("tech-prd", data), "sec-success-criteria")
        trow = re.search(r"<tr[^>]*>(?:(?!</tr>).)*Giảm sai lệch tồn kho chi nhánh.*?</tr>", tech, re.S).group(0)
        self.assertIn('<span class="muted">Chưa làm rõ</span>', trow)
        self.assertIn("Chờ số hiện tại", trow)
        self.assertNotIn("tag-gap", trow)

    # Spec 009 canvas-buckets: MoSCoW's own name heads each toned column, the data's label below it; a neutral
    # column has no MoSCoW name, and no column carries a count.
    def test_canvas_buckets_name_moscow_columns_without_counts(self):
        data = _load("valid_wave3_blocks.json")
        cols = _slide(data, 6)["blocks"][0]["columns"]
        moscow = {"must": "Must have", "should": "Should have", "could": "Could have", "wont": "Won\u2019t have"}
        board = slide_markup(render("board-deck", data), 6)
        names = re.findall(r'<div class="vb-bucket-name">(.*?)</div>', board)
        self.assertEqual(names, [moscow[c["tone"]] for c in cols if c.get("tone") in moscow])
        labels = re.findall(r'<div class="vb-bucket-label">(.*?)</div>', board)
        self.assertEqual(labels, [c["label"] for c in cols])
        self.assertNotIn("vb-bucket-count", board)
        cols[0]["tone"] = "neutral"
        board = slide_markup(render("board-deck", data), 6)
        first = board[board.index('class="vb-bucket-col'):board.index("</div></div>", board.index('class="vb-bucket-col'))]
        self.assertNotIn("vb-bucket-name", first)

    # Spec 009 canvas-fit: three zones per shape, items placed by their group's words, an empty zone shows the
    # gap mark, and the two "Khớp" arrows are drawn only when the data records a match.
    def test_canvas_fit_zones_and_arrows_follow_the_data(self):
        data = _load("valid_wave3_blocks.json")
        board = slide_markup(render("board-deck", data), 4)
        self.assertEqual(re.findall(r'class="vb-fit-zone is-(\w+)"', board),
                         ["products", "gains", "pains", "jobs", "gains", "pains"])
        zones = re.split(r'<div class="vb-fit-zone ', board)[1:]
        self.assertIn("Đồng bộ tồn kho tức thời", zones[2])  # group "Giảm rào cản" relieves a pain
        self.assertIn("Theo dõi đổi trả trực tuyến", zones[0])  # group "Sản phẩm"
        cust = _slide(data, 4)["blocks"][0]["customer_side"]["items"]
        if not any(re.search(r"việc|nhiệm vụ|job", str(i.get("group", "")), re.I) for i in cust):
            self.assertIn("tag-gap", zones[3])
        self.assertEqual(board.count('class="vb-fit-arrows"'), 1)
        self.assertIn('<div class="vb-fit-link-label">Khớp</div>', board)
        _slide(data, 4)["blocks"][0]["matches"] = []
        board = slide_markup(render("board-deck", data), 4)
        self.assertNotIn("vb-fit-arrows", board)
        self.assertNotIn("vb-fit-link-label", board)

    # Spec 009 canvas-scorecard: one fluid ground per objective, neighbours in different shapes, and no
    # progress track, slider or perspective pill.
    def test_canvas_scorecard_grounds_one_per_objective(self):
        data = _load("valid_wave3_blocks.json")
        objs = _slide(data, 1)["blocks"][0]["objectives"]
        board = slide_markup(render("board-deck", data), 1)
        grounds = re.findall(r'<svg[^>]*class="vb-sc-ground"[^>]*><path d="([^"]+)"', board)
        self.assertEqual(len(grounds), len(objs))
        self.assertNotEqual(grounds[0], grounds[1])
        for gone in ("vb-sc-bar-svg", "vb-sc-await", "vb-pill"):
            self.assertNotIn(gone, board)
        owners = re.findall(r'<div class="vb-sc-owner">(.*?)</div>', board)
        self.assertEqual(owners, ["Phụ trách: " + o["owner"] for o in objs if o.get("owner")])

    # Board: an option without a figure shows its own summary, not a placeholder.
    def test_option_without_figure_shows_its_summary(self):
        board = slide_markup(render("board-deck", json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))), 4)
        self.assertIn('<div class="vb-opt-summary">Bắt đầu được ngay, chưa ước tính ngày xong</div>', board)
        self.assertNotIn("Không có số đo", board)

    # Board appendix: each open field once, with its places.
    def test_appendix_chips_show_each_gap_once(self):
        board = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), "appendix")
        chips = re.findall(r'<span class="tag-gap">([^<]*)</span>', board)
        self.assertEqual(len(chips), len(set(chips)))
        # The page cue keeps its number with a no-break space (UI round 8).
        self.assertIn("Quy trình đổi tuyến khi đối tác quá tải (Trang 6; Yêu cầu)", chips)

    # Board low: radar ticks sit left of the axis; small scatter markers keep an outline; wide slides cap SVG height.
    def test_radar_ticks_scatter_outline_and_svg_cap(self):
        board = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 4)
        # Part 1 v4 (2c): ring values end just left of the 12 o'clock spoke.
        self.assertRegex(board, r'<text x="[0-9.]+" y="[0-9.]+" class="vc-tk vb-radar-tick" text-anchor="end">')
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        # Part 1 v4 (2c): an unmarked bubble keeps an outline in --mark-2 over its low fill.
        self.assertRegex(html, r"\.vc \.vb-scatter-dot \{[^}]*stroke: var\(--mark-2\);")
        self.assertIn(".vb-funnel-svg, .vb-chart-svg { max-height: 26cqw; }", html)


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class UiReviewRound3(unittest.TestCase):
    """Board UI review round 3 (r3 captures at 6ebd3c0)."""

    # High: a split slide (ratio, line, compare, meter, tree) stacks on a phone, and its chart labels grow.
    def test_split_layouts_stack_on_phones_with_readable_labels(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        phone = at_rule_css(html, "@container slide (max-width: 680px)")
        rule = phone[phone.index(".slide-body.split, .layout-appendix .slide-body,"):]
        self.assertTrue(rule[rule.index("{"):].startswith("{ grid-template-columns: minmax(0, 1fr); }"))
        rule = rule[:rule.index("{")]
        for layout in ("ratio", "line", "compare", "meter", "tree"):
            self.assertIn(f".layout-{layout} .slide-body.split", rule)
        self.assertIn(".gauge-svg .gauge-note { font-size: 20px; }", phone)

    # High and medium: takeaway and label text agree with what the block shows (fixture and example text).
    def test_takeaways_match_their_blocks(self):
        w1 = _text(slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 6))
        self.assertNotIn("Mỗi hạng mục có đúng một", w1)
        # UI round 6: the takeaway is now the decision in the title.
        self.assertIn("Cần chỉ định người duyệt cuối ở Tài chính cho kiểm soát hoàn tiền", w1)
        w3 = _text(slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 5))
        self.assertIn("khâu xử lý đơn và hậu mãi", w3)
        w2 = render("board-deck", _load("valid_wave2_blocks.json"))
        # Fix round 16: the title names both gate conditions the slide's own milestones state (SLA 95%, sai lệch 2%).
        s9 = _text(slide_markup(w2, 9))
        self.assertIn("Lên 15 cửa hàng chỉ khi tuần 8 đạt cả SLA và ngưỡng sai lệch tồn kho", s9)
        self.assertIn("Tuần 8 đạt SLA ≥ 95% và sai lệch tồn kho ≤ 2%", s9)
        appendix = slide_markup(w2, "appendix")
        self.assertIn("Cần chốt trước khi ký", _text(appendix))
        example = _text(slide_markup(render("board-deck", json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))), 3))
        # UI round 4: the rate sits on its own driver line under the count node.
        self.assertIn("Số khách quay lại Tỷ lệ quay lại 18% → 24%", example)

    # Medium: every actual mark uses the legend's colour.
    def test_bullet_actual_uses_the_legend_colour(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        # Part 1 v4 (2c): one actual colour, the bar and its key mark alike.
        self.assertRegex(html, r"\.vb-bullet-actual \{ fill: var\(--acc-ink\);")
        self.assertIn(".slide .vc-sw.is-actual { background: var(--acc-ink); }", html)

    # Medium: the range limit is one value on its own labelled row, not filed under "Thấp".
    def test_range_limit_has_its_own_labelled_value(self):
        board = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 7)
        row = re.search(r"<tr><td data-label=\"Biến số\">Giới hạn</td>(.*?)</tr>", board, re.S).group(1)
        self.assertRegex(row, r'^<td class="num-cell" colspan="3" data-label="Giá trị">')
        self.assertNotIn('data-label="Thấp"', row)

    # Medium: provenance every phone record shares is marked once-only; a differing column is kept.
    def test_shared_provenance_is_marked_on_phone_records(self):
        board = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 8)
        table = board[board.index("vb-phone-only"):]
        table = table[:table.index("</table>")]
        # UI round 9: rows that say the block note's source leave it to the note; the threshold row keeps its own.
        self.assertEqual(table.count('class="vb-shared-prov" data-label="Nguồn"'), table.count("<tr") - 2)
        self.assertIn('<td data-label="Nguồn">Mục tiêu vận hành</td>', table)
        self.assertNotIn('<th class="vb-shared-prov">Nguồn</th>', table)
        self.assertEqual(table.count('class="vb-shared-prov" data-label="Kỳ"'), table.count("<tr") - 1)
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".vb-phone-only td.vb-shared-prov { display: none; }", html)

    # Round 7 F5: cells map to columns by their colspans, so the range table's limit row counts too.
    def test_shared_provenance_counts_colspans(self):
        board = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 7)
        table = board[board.index("vb-phone-only"):]
        table = table[:table.index("</table>")]
        self.assertIn('colspan="3"', table)
        self.assertEqual(table.count('class="vb-shared-prov" data-label="Kỳ"'), table.count("<tr") - 1)
        # The limit row keeps its own source; the rows that say the note's source leave it to the note (UI round 9).
        self.assertEqual(table.count('class="vb-shared-prov" data-label="Nguồn"'), table.count("<tr") - 2)
        self.assertIn('<td data-label="Nguồn">Ban giám đốc</td>', table)

    # Round 7 F4: bounds that need a third line end the second with "…"; the tech view keeps them all.
    def test_bullet_bounds_never_drop_text_silently(self):
        data = _load("valid_wave3_blocks.json")
        for f in data["numbers"]:
            if f["id"] in ("N-w3-bl-1p", "N-w3-bl-1o", "N-w3-bl-1g", "N-w3-bl-1m"):
                f["unit"] = "đơn hàng mỗi ngày"
        board = slide_markup(render("board-deck", data), 7)
        # Part 1 v4 (2c): a row whose first band name or ticks have no room lists its bounds in full under the chart.
        lines = re.findall(r'class="vb-bullet-bounds">([^<]*)</span>', board.split("vb-phone-only")[0])
        row1 = [line for line in lines if "đơn hàng mỗi ngày" in line]
        self.assertEqual(len(row1), 1)
        self.assertIn("Tốt 85 đơn hàng mỗi ngày – 98 đơn hàng mỗi ngày", row1[0])
        self.assertNotIn("…", row1[0])
        tech = _text(section_markup(render("tech-prd", data), "sec-success-criteria"))
        self.assertIn("Tốt 85 đơn hàng mỗi ngày – 98 đơn hàng mỗi ngày ; Trên 98 đơn hàng mỗi ngày: chưa xếp dải "
                      "100 đơn hàng mỗi ngày", tech)
        self.assertIn("Tốt 85 đơn hàng mỗi ngày – 98 đơn hàng mỗi ngày", _text(board.split("vb-phone-only", 1)[1]))

    # PR 96 review: an actual of zero draws no fill, and a short actual is never drawn longer than its value.
    def test_bullet_actual_is_never_longer_than_its_value(self):
        data = _load("valid_wave3_blocks.json")
        for f in data["numbers"]:
            if f["id"] == "N-w3-bl-1a":
                f["value"] = 0
            if f["id"] == "N-w3-bl-2a":
                f["value"] = 1
        board = slide_markup(render("board-deck", data), 7).split("vb-phone-only")[0]
        bars = re.findall(r'<path d="M([0-9.]+) [0-9.]+H([0-9.]+)a([0-9.]+) [^"]*" class="vb-bullet-actual', board)
        self.assertEqual(len(bars), 2)  # three rows; the zero row draws none
        x, h, r = (float(v) for v in bars[0])
        width = h + r - x
        self.assertGreater(width, 0)
        self.assertLess(width, 16)
        self.assertLessEqual(r, width / 2)

    # Low: radar ticks sit above the series with a backing halo.
    def test_radar_ticks_draw_over_the_series(self):
        board = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 4)
        # Part 1 v4 (2c): each ring value draws after the series on a surface backing of its own.
        self.assertGreater(board.rindex('vb-radar-tick"'), board.rindex('class="vb-radar-poly'))
        self.assertEqual(len(re.findall(r'<rect [^>]*class="vc-bk"(?:/>|></rect>)<text [^>]*class="vc-tk vb-radar-tick"', board)), 5)


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class UiReviewRound4(unittest.TestCase):
    """UI review round 4 (board and tech), checked on the r5b captures, and code review round 8 N2."""

    @staticmethod
    def _board_html():
        return (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")

    @staticmethod
    def _tech_html():
        return (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")

    # High (w3-tech-desk-light-04): no narrow source and period columns; provenance below each comparison.
    def test_kpi_threshold_table_puts_provenance_below_each_row(self):
        tech = section_markup(render("tech-prd", _load("valid_wave3_blocks.json")), "sec-success-criteria")
        table = tech[tech.index("vb-bullet-doc"):]
        table = table[:table.index("</table>")]
        heads = re.findall(r"<th>([^<]*)</th>", table)
        self.assertEqual(heads, ["Chỉ tiêu", "Thực tế", "Mục tiêu", "Dải ngưỡng", "Thang tối đa"])
        rows = re.findall(r'<tr( class="[^"]*")?>(.*?)</tr>', table.split("<tbody>")[1], re.S)
        self.assertEqual(len(rows), 6)
        for i in range(0, 6, 2):
            self.assertNotIn("vb-row-prov", rows[i][0] or "")
            self.assertIn("vb-row-prov", rows[i + 1][0])
            self.assertIn('colspan="5"', rows[i + 1][1])
            self.assertRegex(_text(rows[i + 1][1]), r"^ ?Nguồn: .+; Kỳ: ")
        self.assertIn("Nguồn: Khảo sát CSAT; Kế hoạch điều hành Q1; Chuẩn vận hành; Kỳ:", _text(rows[5][1]))
        css = self._tech_html()
        for rule in (".vb-bullet-doc th:first-child, .vb-bullet-doc td:first-child { min-width: 9em; }",
                     ".vb-bullet-doc:not(.vb-phone-only) td.num-cell .badge-est { display: table; margin: 0.3em 0 0; }",
                     ".vb-bullet-doc tr.vb-row-prov td::before { display: none; }"):
            self.assertIn(rule, css)

    # Shared provenance stays once, in the block's note, when every row has the same.
    def test_kpi_threshold_table_says_shared_provenance_once(self):
        data = _load("valid_wave3_blocks.json")
        for f in data["numbers"]:
            if f["id"].startswith("N-w3-bl-"):
                f["source"], f["period"] = "Hệ thống đo lường vận hành", "2026-Q4"
        tech = section_markup(render("tech-prd", data), "sec-success-criteria")
        self.assertNotIn("vb-row-prov", tech)

    # High (example-tech-phone-light-00): the target label stays inside the chart's right edge.
    def test_line_target_label_is_inset_from_the_edge(self):
        tech = section_markup(render("tech-prd", json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))), "sec-business-context")
        m = re.search(r'<svg viewBox="0 0 ([0-9.]+) [0-9.]+"[^>]*class="line-svg".*?<text x="([0-9.]+)"[^>]*class="line-target-label"', tech, re.S)
        self.assertIsNotNone(m)
        self.assertLessEqual(float(m.group(2)), float(m.group(1)) - 6)

    # 16:9 (seven slides over 720 px at 1280): the rules and structure each slide's fit relies on.
    def test_sixteen_nine_budget_rules(self):
        html = self._board_html()
        wide = at_rule_css(html, "@container slide (min-width: 681px)")
        # Part 1 v4 (2c): the radar draws at its own size with its key beside it; only the hub keeps the cap.
        self.assertIn(".vb-hub-svg { max-height: 23cqw; }", wide)
        self.assertNotIn("vb-radar", wide)
        for rule in (".trace-matrix th, .trace-matrix td { border: 0; padding: 0.04em 0.2em; text-align: center; vertical-align: middle; line-height: 1.2; }",
                     ".trace-legend > .kind-note { margin: 0 0 0 auto; }",
                     ".vb-tree-sub.is-d2 { grid-template-columns: repeat(auto-fit, minmax(min(100%, 12em), 1fr)); align-items: stretch; }",
                     ".vb-tree-out .vb-tree-node { display: flex; flex-wrap: wrap;"):
            self.assertIn(rule, html)
        # Text in the capped figures stays at 12 px or more at 1280 px (1cqw = 12.8 px).
        self.assertGreaterEqual(14 * (24 * 12.8 / 312), 12)     # hub notes: 1152 x 312 7S frame at 24cqw
        w2 = render("board-deck", _load("valid_wave2_blocks.json"))
        trace = slide_markup(w2, "trace")
        legend = trace[trace.index('class="trace-legend"'):]
        self.assertIn('<div class="kind-note"><span class="badge-est">', legend)
        self.assertNotIn('class="kind-note"', trace[:trace.index('class="trace-legend"')])
        self.assertIn('viewBox="0 0 1152 312" class="vb-hub-svg is-7s"', slide_markup(w2, 5))
        self.assertIn('viewBox="0 0 704 336" class="vc vb-radar-svg"', slide_markup(w2, 4))
        w1 = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 5)
        # Part 1 v4 (2c): the block head (name, then unit and period) leads the plot; the key sits beside it.
        self.assertRegex(w1, r'<div class="vb-scatter-main"><p class="vc-h">[^<]*</p><p class="vc-u">[^<]*</p><svg ')

    # Medium (w1-board-desk-dark-06): the high-end label stops before the 12-month guide.
    def test_range_end_label_stays_clear_of_the_limit_guide(self):
        board = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 7)
        # Part 1 v4 (2c): the label is centred on its cap unless that would cross the guide; then it ends there.
        guide = float(re.search(r'<line x1="([0-9.]+)"[^>]*class="vc-tg"', board).group(1))
        m = re.search(r'<text x="([0-9.]+)" y="[0-9.]+" text-anchor="(end|middle)" class="vc-v vb-range-num">10,5<', board)
        half = 0 if m.group(2) == "end" else 17
        self.assertLess(float(m.group(1)) + half, guide)

    # Medium (example-board-desk-light-02): the rate is its own driver line under the count node.
    def test_tree_node_names_its_driver_on_its_own_line(self):
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        board = slide_markup(render("board-deck", data), 3)
        self.assertIn('<div class="tree-label">Số khách quay lại</div><span class="tree-value tree-driver">Tỷ lệ quay lại '
                      '<span class="tree-driver-fig" data-figure="N-01 N-02">18% → 24%</span>', board)
        self.assertIn(".tree-driver-fig {", self._board_html())

    # Medium: fixture text names what each percentage measures and where the 42% sits.
    def test_takeaways_name_their_measures(self):
        w2 = render("board-deck", _load("valid_wave2_blocks.json"))
        self.assertIn("42% đơn trễ phải điều chuyển chéo giữa các kho; nguyên nhân gốc là lịch đồng bộ tồn kho chạy theo lô.",
                      _text(slide_markup(w2, 2)))
        w3 = _text(slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 9))
        self.assertIn("Lộ trình chưa có mốc kiểm tra cho từng chặng", w3)
        self.assertIn("tỷ lệ giao đúng hẹn đạt mục tiêu 94%", w3)
        tech2 = _text(section_markup(render("tech-prd", _load("valid_wave2_blocks.json")), "sec-success-criteria"))
        self.assertIn("Chỉ số: độ chính xác tồn kho.", tech2)
        self.assertIn("Chỉ số: tỷ lệ đơn xuất từ điểm tối ưu.", tech2)
        tech1 = _text(section_markup(render("tech-prd", _load("valid_wave1_blocks.json")), "sec-success-criteria"))
        self.assertIn("độ chính xác tồn kho đạt 95%", tech1)

    # Medium (appendix, w1/w2/w3 -09): one list of open items; a signing dependency is a badge, said once.
    def test_appendix_lists_each_open_item_once_with_its_badge(self):
        w2 = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), "appendix")
        rows = re.findall(r'<li class="gap-row">(.*?)</li>', w2)
        self.assertEqual(len(rows), 3)
        self.assertEqual(sum('<span class="gap-sign">Cần chốt trước khi ký</span>' in r for r in rows), 2)
        self.assertEqual(_text(w2).count("Quy trình đổi tuyến khi đối tác quá tải"), 1)
        self.assertNotIn('class="card', w2)
        html = self._board_html()
        self.assertIn(".layout-appendix .slide-body:has(> .app-col:only-child) { grid-template-columns: minmax(0, 1fr); }", html)

    # Medium (phone chart records): one tinted card per highlighted row, a badge for a highlighted column.
    def test_phone_records_highlight_the_card_and_name_the_row(self):
        html = self._board_html()
        phone = html[html.rindex("@container slide (max-width: 680px)"):]
        for rule in (".vb-phone-only tbody td:first-child::before { display: none; }",
                     ".vb-phone-only tr.is-hl { background: var(--accent-soft); }",
                     ".vb-phone-only tr.is-hl td, .vb-phone-only td.is-hl { background: none; }",
                     ".vb-phone-only td.num-cell.is-hl .fig-inline { background: var(--accent-soft);"):
            self.assertIn(rule, phone)

    # Medium (w3-tech-desk-light-05): B2B follows the equation under its own label, not as a third operand.
    def test_tech_tree_lists_the_excluded_branch_outside_the_equation(self):
        tech = section_markup(render("tech-prd", _load("valid_wave3_blocks.json")), "sec-ai-fit")
        out = tech.index('class="vb-tree-out-doc"')
        self.assertNotIn("Đơn hàng kênh bán sỉ B2B", tech[:out])
        self.assertIn("Ngoài phép tính", _text(tech[out:]))
        self.assertIn("Đơn hàng kênh bán sỉ B2B", _text(tech[out:]))

    # Medium (w3-tech-phone-*-00/04): later key results and activities continue their group's record.
    def test_scorecard_and_value_chain_rows_continue_their_group(self):
        tech = render("tech-prd", _load("valid_wave3_blocks.json"))
        okr = section_markup(tech, "sec-success-criteria")
        okr = okr[okr.index("vb-scorecard-doc"):]
        self.assertEqual(okr.count('<tr class="is-cont">') + okr.count('<tr class="is-hl is-cont">'), 2)
        vc = section_markup(tech, "sec-business-context")
        self.assertIn("is-cont", vc)
        html = self._tech_html()
        self.assertIn(".vb-scorecard-doc tr.is-cont > td:first-child, .vb-vc-doc tr.is-cont > td:first-child { display: none; }", html)

    # Medium (w1-tech-desk-light-00): role and period never break; the badge sits under the value.
    def test_cost_bridge_table_keeps_role_and_period_whole(self):
        tech = section_markup(render("tech-prd", _load("valid_wave1_blocks.json")), "sec-business-context")
        self.assertIn('class="chart vb-chart-doc vb-wf-doc"', tech)
        self.assertIn(".vb-wf-doc td:nth-child(2), .vb-wf-doc td:last-child { white-space: nowrap; }", self._tech_html())

    # Dark theme (w3-board-desk-dark-06): the fair band stays visible over the dark track; print stays light.
    # Part 1 v4 (2c): the bands take --band-1/2/3, which each theme steps for itself.
    def test_dark_theme_bullet_bands_stay_distinct(self):
        html = self._board_html()
        self.assertIn(".vc .vc-b1 { fill: var(--band-1); }", html)
        board = slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 7)
        self.assertEqual(re.findall(r'class="vb-bullet-band (is-\w+) (vc-b\d)"', board)[:3],
                         [("is-poor", "vc-b1"), ("is-ok", "vc-b2"), ("is-good", "vc-b3")])

    # Whitespace (w1-08, w2-06): decision figures read larger on a wide slide.
    def test_wide_slides_enlarge_pillar_and_gate_figures(self):
        html = self._board_html()
        self.assertIn(".slide .vb-pillar-num { font-size: max(2.5cqw, 24px);", html)
        # Part 1 v4 (2c): a stage's value is 32 px display above its summary.
        self.assertIn(".slide .vb-sg-stage .vb-sg-val { margin-top: calc(8 * var(--u)); font-family: var(--font-display); "
                      "font-size: max(calc(32 * var(--u)), 20px);", html)

    # Code review round 8 N2: a tech block without mirror_of is never matched to a board block.
    def test_unlinked_tech_blocks_are_not_compared(self):
        data = _load("valid_wave1_blocks.json")
        linked = next(b for sec in data["tech"]["sections"] for b in sec.get("content") or []
                      if isinstance(b, dict) and b.get("mirror_of"))
        self.assertIsNotNone(_board_match(data, linked))
        drill = copy.deepcopy(linked)
        del drill["mirror_of"]
        self.assertIsNone(_board_match(data, drill))


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class UiReviewRound5(unittest.TestCase):
    """UI review round 5 (board and tech), checked on the r6 captures, and code review round 9 F1-F4."""

    # Blocking (w3-board-desk-light-02, w3-tech-desk-light-06): an assumed "after" value reads as projected.
    def test_slope_marks_assumed_endpoints_as_projected(self):
        data = _load("valid_wave3_blocks.json")
        board = slide_markup(render("board-deck", data), 3)
        self.assertIn("dự kiến cải thiện rõ rệt sau 12 tuần", _text(board))
        self.assertIn(">Dự kiến sau 12 tuần<", board)
        # Part 1 v4 (2c): the column head says "Dự kiến" once; each projected slope is dashed, its value hatched.
        self.assertEqual(board.count('class="vb-slope-proj"'), 0)
        self.assertEqual(len(re.findall(r'class="vb-slope-line[^"]* is-proj"', board)), 3)
        tech = section_markup(render("tech-prd", data), "sec-non-functional")
        # Number and word kept together (UI round 7); the tech heading names the series period (UI round 8).
        self.assertIn('<th>Dự kiến sau 12 tuần<span class="vb-th-sep">; </span>'
                      '<span class="vb-th-period">2026-Q4</span></th>', tech)
        # UI round 6: the column says "Dự kiến" once for a series that is all projected.
        self.assertEqual(tech.count('<span class="vb-proj-tag">dự kiến</span>'), 0)
        # A measured "after" value stays plain.
        for f in data["numbers"]:
            if f["id"] == "N-w3-sl-1b":
                f["label"] = "measured"
        board = slide_markup(render("board-deck", data), 3)
        self.assertEqual(len(re.findall(r'class="vb-slope-line[^"]* is-proj"', board)), 2)
        self.assertNotIn("dự kiến 2026-Q4", board)  # the head no longer says the whole column is projected

    # Spec 009 FR-006 (replaces the kicker badge of UI round 6): an estimate keeps its hatched mark at every
    # width, and a slide that shows one carries the key once, in its footer. No rule hides the mark or the key.
    def test_estimate_key_sits_in_the_footer_at_every_width(self):
        for wave in (1, 2, 3):
            data = _load(f"valid_wave{wave}_blocks.json")
            est = {f["id"] for f in data["numbers"] if f.get("estimate") is True}
            result = render("board-deck", data)
            keyed = 0
            for slide in data["board"]["slides"]:
                markup = slide_markup(result, slide["n"])
                foot = markup[markup.index("<footer"):]
                body = markup[:markup.index("<footer")]
                shown = {i for ids in re.findall(r'data-figure="([^"]*)"', body) for i in ids.split()}
                want = 1 if shown & est else 0
                self.assertEqual(foot.count('class="est-key"'), want, (wave, slide["n"]))
                self.assertNotIn('class="kicker"', markup)
                keyed += want
            self.assertGreater(keyed, 0, wave)
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertNotRegex(html, r"\.badge-est[^{]*\{[^}]*display:\s*none")
        self.assertNotRegex(html, r"\.est-(key|sw)[^{]*\{[^}]*display:\s*none")


    # F2: shared figure provenance that differs from the block's source is named in the note.
    def test_kpi_table_names_shared_figure_source_unlike_the_block(self):
        data = _load("valid_wave3_blocks.json")
        for f in data["numbers"]:
            if f["id"].startswith("N-w3-bl-"):
                f["source"], f["period"] = "Nguồn riêng", "2026-Q4"
        for sec in data["tech"]["sections"]:
            for b in sec.get("content") or []:
                if isinstance(b, dict) and b.get("kind") == "bullet":
                    b["source"] = "Nguồn khối"
        tech = section_markup(render("tech-prd", data), "sec-success-criteria")
        table = tech[tech.index("vb-bullet-doc"):]
        self.assertNotIn("vb-row-prov", table)
        cap = re.search(r'<figcaption class="cap">(.*?)</figcaption>', table, re.S).group(1)
        self.assertIn("Nguồn khối", cap)
        self.assertIn("số liệu theo: Nguồn riêng", cap)

    # F4: on a narrow bar the high label that would cross the guide takes a line below the bar.
    def test_range_high_label_on_a_narrow_bar_takes_a_second_line(self):
        data = _load("valid_wave1_blocks.json")
        _fig(data, "N-w1-rg-1l")["value"] = 10
        _fig(data, "N-w1-rg-1b")["value"] = 10.2
        board = slide_markup(render("board-deck", data), 7)
        lo = re.search(r'<text x="[0-9.]+" y="([0-9.]+)" text-anchor="\w+" class="vc-v vb-range-num">10<', board)
        hi = re.search(r'<text x="[0-9.]+" y="([0-9.]+)" text-anchor="\w+" class="vc-v vb-range-num">10,5<', board)
        self.assertGreater(float(hi.group(1)), float(lo.group(1)) + 20)

    # Medium (w2-board-desk-*-02, 799 px); spec 009 2b figures C: a strip figure is plain type with no icon
    # and no card; pillar copy is short.
    def test_kpi_strip_tiles_put_the_icon_beside_the_value(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertNotIn("tile-ico", html)
        w2 = _text(slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 3))
        self.assertIn("Bốn trụ cột nhắm 95% đơn giao đúng hẹn trong 24 giờ", w2)
        self.assertNotIn("tại quầy và kho", w2)

    # Medium (w2-board-desk-*-03; w2/w3 tech phone): a source column every row shares is hidden with its
    # header on the board, and said once in the note for the tech radar and slope tables.
    def test_shared_provenance_column_hides_with_its_header(self):
        w2 = render("board-deck", _load("valid_wave2_blocks.json"))
        radar = slide_markup(w2, 4)
        self.assertIn('<th class="vb-shared-prov">Nguồn</th>', radar)
        tech = render("tech-prd", _load("valid_wave3_blocks.json"))
        slope = section_markup(tech, "sec-non-functional")
        # The slope's source heading also carries vb-prov-col, the class the phone hides it by (N16-2).
        self.assertIn('<th class="vb-prov-col vb-shared-prov">Nguồn</th>', slope)
        # Each slope period is said in its column heading, so the table has no period column (N15-3).
        self.assertNotIn(">Kỳ</th>", slope)
        css = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        self.assertIn(".vb-radar-doc .vb-shared-prov, .vb-slope-doc .vb-shared-prov { display: none; }", css)

    # Medium (w2-board-desk-*-04): a hub node with a figure also shows its description.
    def test_hub_node_shows_value_and_description(self):
        hub = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 5)
        self.assertIn("Đồng bộ theo sự kiện", re.sub(r"<title>.*?</title>", "", hub, flags=re.S))
        self.assertIn("Tự động chuyển kho dự phòng", re.sub(r"<title>.*?</title>", "", hub, flags=re.S))
        self.assertEqual(hub.count('class="vb-hub-node-dot'), 6)

    # Medium (w3-board-*-08): the missing checkpoints lead; target and budget are its context.
    def test_roadmap_leads_with_the_missing_checkpoints(self):
        w3 = slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 9)
        self.assertIn("Cần chốt mốc kiểm tra trước khi chạy", _text(w3))
        self.assertIn("Điều kiện 1: tỷ lệ giao đúng hẹn đạt mục tiêu", _text(w3))
        self.assertIn("Điều kiện 2: chi trong ngân sách thí điểm", _text(w3))

    # Medium takeaways (w3-03 fit, w1-06 budget) and low copy (w2 "30 phút" said once).
    def test_takeaways_match_round_five_evidence(self):
        self.assertIn("tiến độ hoàn tiền mới là kỳ vọng, chưa đo",
                      _text(slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 4)))
        self.assertIn("theo hai giai đoạn",
                      _text(slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 7)))
        tech = _text(render("tech-prd", _load("valid_wave2_blocks.json"))["markup"])
        self.assertNotIn("30 phút (30 phút)", tech)
        self.assertNotIn("lô 30 phút", tech)

    # Medium (appendix, all waves): full-width ruled rows that hold their signing badge; spec 009 D5: the gap
    # itself is the dashed ring and the gap ink, with no outline round the row.
    def test_appendix_rows_are_full_width_outlines(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".app-col > .gap-chips:has(.gap-list) { justify-self: stretch; }", html)
        self.assertRegex(html, r"\.gap-row \{[^}]*box-shadow: inset 0 -1px 0 var\(--rule\);")
        self.assertNotRegex(html, r"\.gap-row \{[^}]*border:")
        self.assertIn(".gap-row > .tag-gap { font-size: max(1.1cqw, 13px); }", html)

    # Medium (example-board-*-02), spec 009 tree v3: the driver sits under the count on its own lines, its
    # name and then its from-to figures, inside the highlighted card.
    def test_tree_driver_is_a_nested_card(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertRegex(html, r"\.tree-driver \{[^}]*display: grid;")
        board = slide_markup(render("board-deck", json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))), 3)
        self.assertRegex(board, r'<div class="tree-node is-hl"><div class="tree-label">[^<]*</div><span class="tree-value tree-driver">')

    # Medium (tech phone): paired figures share a line; a highlighted row is one fill; register period+kind.
    def test_tech_phone_records_pair_figures(self):
        html = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        phone = html[html.index("@container section (max-width: 560px)"):]
        for rule in (".vb-chart-doc td.num-cell, .vb-radar-doc td.num-cell { display: inline-block;",
                     ".doc-section table tr.is-hl > td { background: none; }"):
            self.assertIn(rule, phone)

    # Low: radar tick offset; dark muted connectors lighter.
    def test_radar_tick_offset_and_dark_connectors(self):
        board = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 4)
        cx = float(re.search(r'<line x1="([0-9.]+)" y1="[0-9.]+" x2="[0-9.]+" y2="[0-9.]+" class="vb-radar-spoke"', board).group(1))
        xs = re.findall(r'<text x="([0-9.]+)" y="[0-9.]+" class="vc-tk vb-radar-tick" text-anchor="end">', board)
        self.assertTrue(xs)
        for x in xs:  # part 1 v4 (2c): the values end just left of the 12 o'clock spoke
            self.assertLessEqual(float(x), cx - 4)
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".j-arrow:not(.is-emph), .ccards > .compare-arrow, .vb-chevron-sep { color: var(--quiet); }", html)


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class RenderBehaviour(unittest.TestCase):
    """Run each built template on real data (G4) and pin the review-round-1 fixes."""

    def test_figure_tokens_in_framework_results_and_journey_steps(self):
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        data["idea"]["estimate_status"] = "not-tech-reviewed"
        slide = _slide(data, 5)
        section = _section(data, "business-context")
        journey = next(b for b in slide["blocks"] if b["type"] == "journey")
        figure = _fig(data, "N-24")
        for number in data["numbers"]:
            number["estimate"] = False
        data["numbers"].extend([
            dict(figure, id="N-98", value=31, estimate=True, source="Journey-only source"),
            dict(figure, id="N-99", value=37, estimate=True, source="Framework-only source"),
        ])
        journey["steps"][1] = "Journey step <&> {{N-98}}"
        framework = {"name": "Framework {{N-24}}", "result": "Result <&> {{N-99}}"}
        slide["frameworks"] = section["frameworks"] = [framework]
        section["content"] = [journey]

        for view in ("board-deck", "tech-prd"):
            with self.subTest(view=view):
                result = render(view, data)
                board = view == "board-deck"
                content = (slide_markup(result, 5) if board
                           else section_markup(result, "sec-business-context"))
                # On the board the framework is named in the appendix only (spec 011 FR-020).
                where = slide_markup(result, "appendix") if board else content
                footer = re.search(r'<(?:p|div)[^>]*class="(?:frameworks|app-frameworks[^"]*)"[^>]*>(.*?)</p>',
                                   where, re.S).group(1)
                self.assertIn("Framework {{N-24}}", unescape(_text(footer)))
                self.assertIn("Result <&> 37 ngày", unescape(_text(footer)))
                self.assertNotIn("{{N-99}}", footer)
                # On the board the estimate's label becomes the figure's hatched mark (FR-006).
                self.assertIn("is-est" if board else "badge-est", footer)
                self.assertIn("Framework-only source", _text(where))
                self.assertIn("Journey-only source", _text(content))
                if board:
                    self.assertNotIn('class="frameworks"', content)

                if board:
                    labels = [
                        re.findall(r'<div[^>]*class="j-step[^"]*"[^>]*>(.*?)</div>', content, re.S),
                        re.findall(r'<span[^>]*class="j-cell-step"[^>]*>(.*?)</span>', content, re.S),
                    ]
                    foot = content[content.index("<footer"):]
                    self.assertIn('class="est-key"', foot)
                else:
                    headings = re.findall(r'<th(?:\s[^>]*)?>(.*?)</th>', content, re.S)
                    labels = [headings]
                    self.assertTrue(any("badge-est" in h and "Journey step" in h for h in headings))
                for group in labels:
                    self.assertTrue(any("Journey step <&> 31 ngày" in unescape(_text(label)) for label in group))
                    self.assertNotIn("{{N-", " ".join(group))

    def test_tech_journey_heading_shows_the_exact_amount(self):
        # The register shows 1.049.999 đ; the tech heading must not round it to "1 triệu đ".
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        section = _section(data, "business-context")
        journey = next(b for b in _slide(data, 5)["blocks"] if b["type"] == "journey")
        figure = _fig(data, "N-24")
        data["numbers"].append(dict(figure, id="N-97", value=1049999, unit="đ", estimate=False,
                                    source="Exact-amount source"))
        journey["steps"][1] = "Sau {{N-97}}"
        section["content"] = [journey]
        content = section_markup(render("tech-prd", data), "sec-business-context")
        headings = [unescape(_text(h)) for h in re.findall(r'<th(?:\s[^>]*)?>(.*?)</th>', content, re.S)]
        self.assertTrue(any("1.049.999" in h for h in headings), headings)
        self.assertFalse(any("1 triệu" in h for h in headings), headings)

    def test_gap_block_renders_in_both_views(self):
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        gap = {"type": "gap", "field": "Ngày chốt ngân sách"}
        _slide(data, 5)["blocks"] = [gap]
        _section(data, "business-context")["content"] = [gap]

        for view in ("board-deck", "tech-prd"):
            with self.subTest(view=view):
                result = render(view, data)
                line = re.search(r'<p[^>]*class="gap-line"[^>]*>(.*?)</p>', result["markup"], re.S)
                self.assertIsNotNone(line)
                self.assertIn(gap["field"], _text(line.group(1)))

    def test_fixtures_render_without_errors_or_raw_values(self):
        sources = [FIX / f"valid_wave{n}_blocks.json" for n in (1, 2, 3)] + [
            FIX / "valid_legacy_compat.json", FIX / "valid_unknown_fallbacks.json", EXAMPLE_DATA, SHIPPED_EXAMPLE]
        for path in sources:
            data = json.loads(path.read_text(encoding="utf-8"))
            for view in ("board-deck", "tech-prd"):
                with self.subTest(fixture=path.name, view=view):
                    text = render(view, data)["text"]
                    for bad in BAD_TEXT:
                        self.assertNotIn(bad, text)

    # A07 / FR-014: a package without new blocks or composition lays out as before spec 005.
    def test_legacy_package_keeps_pre_005_layout(self):
        result = render("board-deck", _load("valid_legacy_compat.json"))
        bodies = re.findall(r'<div class="frame" id="slide-([^"]+)"><section class="([^"]+)"[\s\S]*?<div class="(slide-body[^"]*)">',
                            result["markup"])
        # Spec 009 FR-009 puts a cover before slide 1 in every deck; the pre-005 slides after it are unchanged.
        self.assertEqual([(n, cls, body) for n, cls, body in bodies], [
            ("cover", "slide is-cover", "slide-body"),
            ("1", "slide layout-number", "slide-body split"), ("2", "slide layout-ratio", "slide-body split"),
            ("3", "slide layout-compare", "slide-body split"), ("4", "slide layout-options", "slide-body"),
            ("5", "slide layout-journey", "slide-body"), ("6", "slide layout-compare", "slide-body"),
            ("7", "slide layout-bars", "slide-body"), ("8", "slide layout-meter", "slide-body split"),
            ("9", "slide layout-timeline", "slide-body"), ("appendix", "slide layout-appendix", "slide-body"),
            ("trace", "slide layout-trace", "slide-body")])

    def test_unknown_composition_is_hero_side_and_omitted_is_inferred(self):
        data = _load("valid_wave2_blocks.json")
        _slide(data, 8)["composition"] = "mystery-grid"
        self.assertIn("slide layout-cause comp-hero-side", slide_markup(render("board-deck", data), 8))
        del _slide(data, 8)["composition"]
        self.assertIn("slide layout-cause comp-hero-full", slide_markup(render("board-deck", data), 8))

    # A08: top-kpi-strip puts only the figures above the hero.
    def test_top_kpi_strip_moves_only_figures_above_the_hero(self):
        board = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 3)
        self.assertRegex(board, r'<div class="slide-body[^"]*"><div class="kpi-strip"><div class="nums">')
        self.assertLess(board.index('class="kpi-strip"'), board.index('class="hero"'))

    # SEC-07, A06, B14: unknown types, forms and kinds show their text, figures and gaps.
    def test_unknown_blocks_show_readable_fallbacks(self):
        data = _load("valid_unknown_fallbacks.json")
        board, tech = render("board-deck", data), render("tech-prd", data)
        s2 = _text(slide_markup(board, 2))
        self.assertIn("Xu hướng khách quay lại", s2)
        self.assertIn("Tỷ lệ quay lại 18%", s2)
        self.assertIn("Cửa hàng thí điểm; 17%", s2)
        s4 = _text(slide_markup(board, 4))
        self.assertIn("Thí điểm; 4 tuần", s4)
        self.assertIn(GAP_VI, s4)
        self.assertIn("Phí công cụ; 180.000.000 đ", _text(slide_markup(board, 7)))
        self.assertIn("Xu hướng khách quay lại", _text(section_markup(tech, "sec-business-context")))

    # A01, B01, SEC-05: one signed delta for the bar, its label, the aria label and the tech table.
    def test_waterfall_delta_sign_matches_across_views(self):
        data = _load("valid_wave1_blocks.json")
        _to_tech(data, 2, 0)
        board = slide_markup(render("board-deck", data), 2)
        tech = _text(section_markup(render("tech-prd", data), "sec-business-context"))
        self.assertIn("-340 triệu đ", _text(board))
        self.assertIn("Tiết kiệm hoàn hàng -340 triệu đ", board)  # aria-label
        self.assertIn("Tiết kiệm hoàn hàng Biến động -340 triệu đ", tech)
        _fig(data, "N-w1-wf-add")["value"] = -90
        _to_tech(data, 2, 0)
        board = slide_markup(render("board-deck", data), 2)
        tech = _text(section_markup(render("tech-prd", data), "sec-business-context"))
        self.assertIn('class="vb-chart-val is-neg">-90<', board)  # v4: the unit sits once in the block head
        self.assertIn('<p class="vc-u">Triệu đ', board)
        self.assertIn("Phí tích hợp Biến động -90 triệu đ", tech)
        self.assertIn("830 triệu đ", tech)

    # Fio 03/12/2026: `better: "lower"` paints a falling cost good and a rising one bad; nothing else moves.
    def test_waterfall_better_lower_swaps_only_the_step_colours(self):
        def views(better):
            data = _load("valid_wave1_blocks.json")
            if better is not None:
                _slide(data, 2)["blocks"][0]["better"] = better
            _to_tech(data, 2, 0)
            return (slide_markup(render("board-deck", data), 2),
                    section_markup(render("tech-prd", data), "sec-business-context"))

        def tones(board):
            return (re.findall(r'class="vb-wf-bar is-(\w+)', board),
                    re.findall(r'class="vb-chart-val is-(\w+)"', board))

        def neutral(board):
            return re.sub(r"\bis-(pos|neg)\b", "is-step", board)

        board, tech = views(None)
        steps = ["start", "pos", "neg", "neg", "total"]  # +90, -340, -130
        self.assertEqual(tones(board), (steps, steps))
        self.assertEqual(views("higher"), (board, tech))
        low_board, low_tech = views("lower")
        steps = ["start", "neg", "pos", "pos", "total"]
        self.assertEqual(tones(low_board), (steps, steps))
        self.assertEqual(neutral(low_board), neutral(board))  # positions, signs and values as before
        self.assertIn("-340 triệu đ", _text(low_board))
        self.assertEqual(low_tech, tech)
        data = _load("valid_wave1_blocks.json")  # a step of zero is never a risk, whichever way is good
        _fig(data, "N-w1-wf-save1")["value"] = 0
        for better in ("higher", "lower"):
            _slide(data, 2)["blocks"][0]["better"] = better
            bars, values = tones(slide_markup(render("board-deck", data), 2))
            self.assertEqual((bars[2], values[2]), ("pos", "pos"), better)

    # B03: an unknown step leaves the running balance unknown until a known total.
    def test_waterfall_missing_step_keeps_balance_unknown(self):
        data = _load("valid_wave1_blocks.json")
        data["numbers"] = [f for f in data["numbers"] if f["id"] != "N-w1-wf-save1"]
        _to_tech(data, 2, 0)
        tech = _text(section_markup(render("tech-prd", data), "sec-business-context"))
        self.assertNotIn("880 triệu đ", tech)
        self.assertEqual(tech.count("1.010 triệu đ"), 1)
        self.assertIn("Giảm nhân sự CSKH Biến động -130 triệu đ Chưa qua kỹ thuật thẩm định " + GAP_VI, tech)
        # UI round 6: the projected total names its kind before the review badge.
        self.assertIn("Chi phí sau tối ưu Tổng 540 triệu đ Dự kiến Chưa qua kỹ thuật thẩm định 540 triệu đ", tech)

    # B02: negative amounts stack below zero and the total is the signed net.
    def test_stacked_keeps_negative_amounts_and_nets_the_total(self):
        data = _load("valid_wave1_blocks.json")
        _fig(data, "N-w1-st-1a")["value"] = -40
        _fig(data, "N-w1-st-1b")["value"] = 60
        board = slide_markup(render("board-deck", data), 7)
        self.assertEqual(board.count('class="vb-stacked-seg '), 4)
        _to_tech(data, 7, 1)
        tech = _text(section_markup(render("tech-prd", data), "sec-business-context"))
        self.assertRegex(tech, r"Giai đoạn 1 -40 \S+ \S+ ?.*?60 [^0-9]*?20 ")

    # UI r5: two thin series with an empty one between them touch (slate and violet, 1.04:1 in the
    # dark board); every visible segment keeps a strip of the surface between it and its neighbour.
    def test_stacked_thin_neighbours_keep_a_gap(self):
        data = _load("valid_wave1_blocks.json")
        block = data["board"]["slides"][7]["blocks"][1]
        base = _fig(data, "N-w1-sp-1a")
        block["series"] = [{"label": "S%d" % i} for i in range(5)]
        refs = []
        for i, value in enumerate((98.4, 0, 0.8, 0, 0.8)):
            fig = dict(base, id="N-w1-thin-%d" % i, value=value)
            data["numbers"].append(fig)
            refs.append(fig["id"])
        block["categories"] = [{"label": "Tháng 8", "refs": refs}]
        board = slide_markup(render("board-deck", data), 8)
        rects = {int(m.group(3)): (float(m.group(1)), float(m.group(2)))
                 for m in re.finditer(r'<rect[^>]*?y="([\d.]+)"[^>]*?height="([\d.]+)"[^>]*?class="vb-stacked-seg is-s(\d)', board)}
        self.assertEqual(sorted(rects), [0, 2, 4])
        for si in (2, 4):
            self.assertGreater(rects[si][1], 0.8)
        ends = sorted((y, y + h) for y, h in rects.values())
        for (_, bottom), (top, _) in zip(ends, ends[1:]):
            self.assertGreater(top - bottom, 0.4)

    # Fio 03/12/2026: every series is a tone of the view's one colour, lightest first and in legend order;
    # only an author's warning or risk keeps its status colour.
    def test_stacked_series_take_tones_of_one_colour_in_legend_order(self):
        data = _load("valid_wave1_blocks.json")
        block = data["board"]["slides"][7]["blocks"][1]
        base = _fig(data, "N-w1-sp-1a")
        for tones, expected in (((None,), ["0"]), ((None, None), ["1", "5"]), ((None,) * 3, ["1", "3", "5"]),
                                ((None,) * 4, ["1", "2", "4", "5"]), ((None,) * 5, ["1", "2", "3", "4", "5"]),
                                (("accent", "neutral"), ["1", "5"]), ((None, "risk", None), ["1", "risk", "5"])):
            d = copy.deepcopy(data)
            blk = d["board"]["slides"][7]["blocks"][1]
            blk["series"] = [dict({"label": "S%d" % i}, **({"tone": tone} if tone else {})) for i, tone in enumerate(tones)]
            refs = ["N-tone-%d" % i for i in range(len(tones))]
            d["numbers"] += [dict(base, id=r, value=20) for r in refs]
            blk["categories"] = [{"label": "Tháng 8", "refs": refs}]
            board = slide_markup(render("board-deck", d), 8)
            with self.subTest(tones=tones):
                # Part 1 v4 (2c): the series are named beside the last column; no swatch legend.
                self.assertNotIn("vb-legend-swatch", board)
                self.assertEqual(sorted(re.findall(r'class="vc-l vb-stacked-key">(S\d)<', board)), ["S%d" % i for i in range(len(tones))])
                for cls in ("vb-stacked-seg", "vb-stacked-seglab"):
                    got = re.findall(r'class="%s is-s\d vb-tone (?:vb-t(\d)|is-tone-(\w+))"' % cls, board)
                    self.assertEqual([a or b for a, b in got], expected, cls)

    # Round 7: the ramp has five tones, so a sixth series would repeat the first; the slide shows the table.
    def test_stacked_with_more_than_five_series_is_a_table(self):
        for count, table in ((5, False), (6, True)):
            data = _load("valid_wave1_blocks.json")
            block = data["board"]["slides"][7]["blocks"][1]
            base = _fig(data, "N-w1-sp-1a")
            block["series"] = [{"label": "Kênh %d" % i} for i in range(count)]
            refs = ["N-six-%d" % i for i in range(count)]
            data["numbers"] += [dict(base, id=r, value=11 + i) for i, r in enumerate(refs)]
            block["categories"] = [{"label": "Tháng 8", "refs": refs}]
            data["board"]["slides"][7]["blocks"] = [block]
            board = slide_markup(render("board-deck", data), 8)
            with self.subTest(series=count):
                self.assertEqual("vb-stacked-seg" in board, not table)
                self.assertEqual("vb-wide-only" in board, table)  # a phone shows the cards once, not after a table
                if table:
                    wide = board[board.index("vb-wide-only"):board.index("vb-phone-only")]
                    for i in range(count):
                        self.assertIn("Kênh %d" % i, wide)
                        self.assertIn(">%d ca (" % (11 + i), wide)

    # Round 7: a label wider than its bar left white text on the white slide. It is listed under the chart
    # instead, with every other value of its category that is not written in the bar.
    def test_stacked_labels_wider_than_the_bar_are_listed_below(self):
        data = _load("valid_wave1_blocks.json")
        block = data["board"]["slides"][7]["blocks"][1]
        base = _fig(data, "N-w1-sp-1a")
        block["mode"] = "absolute"
        block["series"] = [{"label": "Mới"}, {"label": "Cũ"}, {"label": "Giữ lại"}]
        cats = []
        for ci, (label, unit, vals) in enumerate((("Cửa hàng", "tài khoản", (20000, 410000, 950000)),
                                                  ("Website", "đ", (500000, 400000, 300000)))):
            refs = ["N-wide-%d-%d" % (ci, i) for i in range(3)]
            data["numbers"] += [dict(base, id=r, value=v, unit=unit) for r, v in zip(refs, vals)]
            cats.append({"label": label, "refs": refs})
        block["categories"] = cats
        board = slide_markup(render("board-deck", data), 8)
        labels = re.findall(r'class="vb-stacked-seglab [^"]*">([^<]*)<', board)
        self.assertEqual(labels, ["500.000 đ", "400.000 đ", "300.000 đ"])
        listed = re.search(r'class="vb-chart-legend vb-stacked-vals">(.*?)</div>', board, re.S).group(1)
        self.assertEqual(re.findall(r"<span>(.*?)</span>", listed),
                         ["Cửa hàng: Mới 20.000; Cũ 410.000; Giữ lại 950.000 tài khoản"])
        # No label left in a bar is wider than it, at the width of the widest system face (SF, 0.66 em a digit).
        bar = float(re.search(r'width="([\d.]+)"[^>]*class="vb-stacked-seg', board).group(1))
        for text in labels:
            self.assertLessEqual(sum(0.3 if c in " .," else 0.66 for c in text) * 11, bar)

    # Round 8: a stack of six drew a warning or risk series like any other; its table heading and its
    # phone card label keep the status, as the status colour and a word.
    def test_stacked_table_keeps_a_series_status(self):
        data = _load("valid_wave1_blocks.json")
        block = data["board"]["slides"][7]["blocks"][1]
        base = _fig(data, "N-w1-sp-1a")
        block["series"] = ([{"label": "Kênh %d" % i} for i in range(4)]
                           + [{"label": "Đại lý", "tone": "warning"}, {"label": "Sỉ", "tone": "risk"}])
        refs = ["N-status-%d" % i for i in range(6)]
        data["numbers"] += [dict(base, id=r, value=11 + i) for i, r in enumerate(refs)]
        block["categories"] = [{"label": "Tháng 8", "refs": refs}]
        data["numbers"].append(dict(base, id="N-status-target", value=100))
        block["mode"] = "absolute"
        block["target"] = {"ref": "N-status-target", "label": "Mục tiêu tháng"}
        data["board"]["slides"][7]["blocks"] = [block]
        board = slide_markup(render("board-deck", data), 8)
        wide = board[board.index("vb-wide-only"):board.index("vb-phone-only")]
        phone = board[board.index("vb-phone-only"):]
        heads = re.findall(r"<th([^>]*)>(.*?)</th>", wide)
        self.assertIn((' class="vb-status-warning"', "Đại lý, Cảnh báo"), heads)
        self.assertIn((' class="vb-status-risk"', "Sỉ, Rủi ro"), heads)
        self.assertIn(("", "Kênh 0"), heads)
        cells = re.findall(r'<td class="([^"]*)" data-label="([^"]*)"', phone)
        self.assertIn(("num-cell vb-status-warning", "Đại lý, Cảnh báo"), cells)
        self.assertIn(("num-cell vb-status-risk", "Sỉ, Rủi ro"), cells)
        self.assertIn(("num-cell", "Kênh 0"), cells)
        # Round 9: the target is the whole chart's, so its one value spans the series and takes no series' name or status.
        for part in (wide, phone):
            row = re.search(r"<tr[^>]*>(?:(?!</tr>).)*Mục tiêu tháng.*?</tr>", part, re.S).group(0)
            tds = re.findall(r"<td([^>]*)>(.*?)</td>", row, re.S)
            self.assertEqual([_text(body).strip() for _, body in tds], ["Mục tiêu tháng", "100 ca"])
            self.assertIn('colspan="7"', tds[1][0])
            self.assertIn('data-label="Giá trị"', tds[1][0])
            self.assertNotIn("vb-status", row)
        css = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".vb-wide-only td.vb-span-all { text-align: center; background: var(--accent-soft); }", css)
        for tone, ink in (("warning", "--gap-ink"), ("risk", "--risk-ink")):
            self.assertRegex(css, r"th\.vb-status-%s[^{]*\{[^}]*color: var\(%s\)" % (tone, ink))
            self.assertRegex(css, r"\.vb-phone-only td\.vb-status-%s\[data-label\]::before[^{]*\{[^}]*color: var\(%s\)"
                             % (tone, ink))

    # Round 8: a glyph outside the measured set (CJK, fullwidth letters) was given a Latin width, so its
    # white label passed the fit test and spilled past the bar; such a label is listed under the chart.
    def test_stacked_labels_with_unmeasured_glyphs_are_listed_below(self):
        # Part 1 v4 (2c): a unit every value shares is stated once in the block head, so the bars hold bare
        # numbers and no unmeasured glyph reaches a bar.
        for unit, vals, inside in (("立方公尺", (123, 98), ["123", "98"]), ("ｍｉｎｕｔｅ", (1, 2), ["1", "2"]),
                                   ("triệu", (20, 30), ["20", "30"]), ("%", (45, 40), ["45%", "40%"]),
                                   ("orders", (12, 15), ["12", "15"])):
            data = _load("valid_wave1_blocks.json")
            block = data["board"]["slides"][7]["blocks"][1]
            base = _fig(data, "N-w1-sp-1a")
            block["mode"] = "absolute"
            block["series"] = [{"label": "Kho A"}, {"label": "Kho B"}]
            refs = ["N-glyph-%d" % i for i in range(2)]
            data["numbers"] += [dict(base, id=r, value=v, unit=unit) for r, v in zip(refs, vals)]
            block["categories"] = [{"label": "Tháng 8", "refs": refs}]
            board = slide_markup(render("board-deck", data), 8)
            labels = re.findall(r'class="vb-stacked-seglab [^"]*">([^<]*)<', board)
            with self.subTest(unit=unit):
                if inside:
                    self.assertEqual(labels, inside)
                    if unit != "%":
                        self.assertIn('<p class="vc-u">%s; ' % unit.capitalize(), board)
                    continue
                self.assertEqual(labels, [])
                listed = re.search(r'class="vb-chart-legend vb-stacked-vals">(.*?)</div>', board, re.S).group(1)
                self.assertEqual(re.findall(r"<span>(.*?)</span>", listed),
                                 ["Tháng 8: Kho A %d; Kho B %d %s" % (vals[0], vals[1], unit)])

    def test_radar_series_differ_by_tone_line_and_marker(self):
        data = _load("valid_wave2_blocks.json")
        radar = _slide(data, 4)["blocks"][0]
        refs = radar["series"][0]["refs"]
        radar["series"] = [{"label": "S%d" % i, "refs": refs} for i in range(3)]
        board = slide_markup(render("board-deck", data), 4)
        # Part 1 v4 (2c): each series keeps its class, marker and dash in the plot and in the key beside it.
        self.assertEqual(re.findall(r'class="vb-radar-poly vb-radar-line is-s(\d) vb-t(\d)[ "]', board), [("0", "1"), ("1", "3"), ("2", "5")])
        marks = [set(re.findall(r'<g class="vb-radar-pt-group is-s%d [^"]*"><title>[^<]*</title><(\w+)[^>]*class="vb-radar-dot"' % i, board)) for i in range(3)]
        self.assertEqual(marks, [{"circle"}, {"rect"}, {"path"}])
        legend = re.search(r'<ul class="vb-radar-key">.*?</ul>', board, re.S).group(0)
        self.assertEqual(re.findall(r'class="vb-radar-line is-s(\d) vb-t(\d)"', legend), [("0", "1"), ("1", "3"), ("2", "5")])
        for view in ("board-deck", "tech-prd"):  # on a phone the third value stays under the third heading
            css = (build_templates.OUT_DIR / f"{view}.html").read_text(encoding="utf-8")
            self.assertIn(".vb-radar-doc tr:has(> td.num-cell:nth-child(4)) > td.num-cell { width: 33.3%; }", css)
            self.assertIn(".vb-radar-doc thead th:last-child", css)  # only the source heading is hidden
        self.assertNotIn(".vb-radar-doc thead th:nth-child(n+4)", css)
        self.assertIn(".vb-radar-doc thead tr:has(> th:nth-child(5)) > th { width: 33.3%; }", css)
        tech = _load("valid_wave2_blocks.json")
        _section(tech, "business-context")["content"] = [dict(radar)]
        heads = re.findall(r"<th[^>]*>(.*?)</th>", re.search(
            r"vb-radar-doc.*?</thead>", section_markup(render("tech-prd", tech), "sec-business-context"), re.S).group(0))
        self.assertEqual(len(heads), 5)  # dimension, three series, source: the rules above count on this order
        self.assertEqual(_text(heads[-1]).strip(), "Nguồn")
        css = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        for i in (0, 1, 2):  # any two unmarked series differ by their dash
            self.assertRegex(css, r"\.vb-radar-line\.is-s%d[^{]*\{[^}]*stroke-dasharray" % i)

    # Fio 02/12/2026: a share that rounds to 0% or 100% keeps one decimal; category names use the
    # width of their column and the full name stays in a title.
    def test_stacked_shares_and_category_names_read_true(self):
        data = _load("valid_wave1_blocks.json")
        block = data["board"]["slides"][7]["blocks"][1]
        base = _fig(data, "N-w1-sp-1a")
        block["series"] = [{"label": "Cửa hàng"}, {"label": "Website"}]
        long_name = "Bán sỉ qua đại lý cấp một tỉnh phía Bắc"
        cats = []
        for ci, (label, vals) in enumerate(((long_name, (99.5, 0.5)), ("Website", (60, 40)), ("Ứng dụng", (55, 45)))):
            refs = []
            for i, value in enumerate(vals):
                fig = dict(base, id="N-sh-%d-%d" % (ci, i), value=value)
                data["numbers"].append(fig)
                refs.append(fig["id"])
            cats.append({"label": label, "refs": refs})
        block["categories"] = cats
        board = slide_markup(render("board-deck", data), 8)
        # Part 1 v4 (2c): a share too wide for its column is listed under the chart; a long category name
        # wraps under its column in full, never cut.
        text = _text(board)
        self.assertIn("99,5%", text)
        self.assertNotRegex(text, r"(?<![\d,])100%")
        self.assertIn(">60%<", board)
        self.assertNotIn("…", board)
        self.assertIn(long_name, re.sub(r"</tspan><tspan[^>]*>", " ", board))

    # P11 (008 follow-ups item 7): "<0,1%" and ">99,9%" are the idea page's; the board keeps its rounding.
    def test_board_keeps_its_rounding_for_extreme_shares(self):
        data = _load("valid_wave1_blocks.json")
        block = data["board"]["slides"][7]["blocks"][1]
        base = _fig(data, "N-w1-sp-1a")
        block["series"] = [{"label": "Cửa hàng"}, {"label": "Website"}]
        refs = []
        for i, value in enumerate((99997, 3)):
            fig = dict(base, id="N-ex-%d" % i, value=value)
            data["numbers"].append(fig)
            refs.append(fig["id"])
        block["categories"] = [{"label": "Cửa hàng", "refs": refs}]
        text = _text(slide_markup(render("board-deck", data), 8))
        self.assertRegex(text, r"(?<![\d,])100%")
        self.assertRegex(text, r"(?<![\d,])0%")
        self.assertNotIn("99,9%", text)
        self.assertNotIn("0,1%", text)

    def test_tech_target_legend_items_are_spaced(self):
        css = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        self.assertRegex(css, r"\.chips \{[^}]*display: flex;[^}]*gap:")
        self.assertRegex(css, r"\.chip-dot \{[^}]*background: var\(--mark-2\)")

    # Round 7: an above-target bar has two fills (highlighted, others); the tech legend shows each one that is
    # drawn, and takes it from the bar's own rule. Part 1 v4 (2c): the board colours by the data's highlight
    # only, accent on the marked column and --mark-2 on the rest, with no above/below legend or pill.
    def test_target_legend_shows_the_fills_the_bars_use(self):
        css = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        self.assertIn(".bar-row-above .bar-fill, .chip-dot.is-above {", css)
        self.assertIn(".bar-row-hl .bar-fill, .chip-dot.is-above.is-hl {", css)
        self.assertEqual(len(re.findall(r"\.chip-dot\.is-above[ .{]", css)), 2)
        board_css = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertNotRegex(board_css, r"\.chip \{[^}]*border-radius")
        values = (110, 105, 95)
        for highlight, fills in ((0, ["vc-ac", "vc-mk", "vc-mk"]), (2, ["vc-mk", "vc-mk", "vc-ac"]), (None, ["vc-mk"] * 3)):
            data = _load("valid_wave1_blocks.json")
            base = _fig(data, "N-w1-sp-1a")
            data["numbers"] += [dict(base, id="N-tl-%d" % i, value=v, unit="đơn") for i, v in enumerate(values + (100,))]
            items = [dict({"ref": "N-tl-%d" % i, "caption": "Kho %d" % i}, **({"highlight": True} if i == highlight else {})) for i in range(3)]
            block = {"type": "chart", "kind": "bar", "source": "Nhật ký", "period": "2026-Q3", "items": items,
                     "target": {"ref": "N-tl-3", "label": "Mục tiêu"}}
            data["board"]["slides"][7]["blocks"] = [block]
            board = slide_markup(render("board-deck", data), 8)
            with self.subTest(highlight=highlight):
                self.assertEqual(re.findall(r'<path d="[^"]*" class="(vc-ac|vc-mk)"', board), fills)
                # The phone form under the plot brings the tech chart's legend; the plot itself has none.
                self.assertNotIn('class="chip', board.split("vb-phone-only")[0])
                self.assertIn('class="vc-tl">Mục tiêu: 100</text>', board)
                self.assertIn('<p class="vc-u">Đơn; 2026-Q3</p>', board)

    # Install test 12/12/2026: text that writes the unit again after a figure token ("{{N}} tuần" with the
    # unit "tuần thử nhỏ") prints the unit once; other words after a figure stay.
    def test_a_unit_written_after_its_figure_prints_once(self):
        cases = (("tuần thử nhỏ", " tuần, chưa rõ", "220 tuần thử nhỏ, chưa rõ"),
                 ("lượt mua mỗi tháng", " lượt mua vì hết size", "220 lượt mua mỗi tháng vì hết size"),
                 ("lượt mua mỗi tháng", " mỗi tháng.", "220 lượt mua mỗi tháng."),
                 ("%", "% khách", "220% khách"),
                 ("đôi", " đôi", "220 đôi"),
                 ("cửa hàng", " hàng tháng", "220 cửa hàng hàng tháng"),
                 ("ngày", " ngàynay", "220 ngày ngàynay"),
                 # Words that only share the unit's first words carry their own meaning (review of PR 84).
                 ("per store", " per month", "220 per store per month"),
                 ("orders per store", " orders per month", "220 orders per store orders per month"),
                 ("mỗi cửa hàng", " mỗi tuần", "220 mỗi cửa hàng mỗi tuần"),
                 ("khách hỏi", " khách mới", "220 khách hỏi khách mới"),
                 ("đơn mỗi tháng", " nếu họp mỗi tháng", "220 đơn mỗi tháng nếu họp mỗi tháng"),
                 ("", " khách", "220 khách"))
        for unit, after, expected in cases:
            data = _load("valid_wave3_blocks.json")
            data["numbers"].append({"id": "N-rep", "value": 220, "unit": unit, "source": "Sổ", "period": "11/2026",
                                    "label": "measured"})
            _slide(data, 7)["message"] = "Mất {{N-rep}}%s" % after
            _slide(data, 7)["blocks"][0]["items"][0]["label"] = "Nhãn {{N-rep}}%s" % after
            _section(data, "business-context")["content"] = [{"type": "text", "text": "Mất {{N-rep}}%s" % after}]
            for view in ("board-deck", "tech-prd"):
                with self.subTest(view=view, unit=unit, after=after):
                    # _text puts a space where a tag was, so one lands before punctuation after a figure.
                    text = " ".join(_text(render(view, data)["markup"]).replace("\u00a0", " ").split())
                    text = re.sub(r" ([,.])", r"\1", text)
                    self.assertIn("Mất " + expected, text)
                    if view == "board-deck":
                        self.assertIn("Nhãn " + expected, text)

    # Chart review 02/12/2026: a {{figure}} token in a bullet or slope item label is resolved like
    # every other label, never shown raw (the example's bullet read "trong {{N-26}}").
    def test_bullet_and_slope_labels_resolve_figure_tokens(self):
        data = _load("valid_wave3_blocks.json")
        bullet = _slide(data, 7)["blocks"][0]
        slope = next(b for s in data["board"]["slides"] for b in s.get("blocks", []) if b.get("kind") == "slope")
        ref = bullet["items"][0]["target_ref"]
        bullet["items"][0]["label"] = "Tỷ lệ giao đúng hẹn (mục tiêu {{%s}})" % ref
        slope["items"][0]["label"] = "Tỷ lệ giao đúng hẹn ({{%s}})" % ref
        _section(data, "business-context")["content"] = [copy.deepcopy(bullet), copy.deepcopy(slope)]
        for view in ("board-deck", "tech-prd"):
            with self.subTest(view=view):
                text = _text(render(view, data)["markup"])
                self.assertNotIn("{{", text)
                if view == "board-deck":
                    self.assertIn("(mục tiêu 94%)", text)

    # Round 7: an unreviewed estimate named in an item's label marks the slide; spec 009: the slide's footer
    # carries the estimate key, so the slide shows it at every width.
    def test_estimate_in_a_bullet_or_slope_label_carries_the_badge(self):
        for kind in ("bullet", "slope"):
            for estimate in (False, True):
                data = _load("valid_wave3_blocks.json")
                n, slide = next((i + 1, s) for i, s in enumerate(data["board"]["slides"])
                                if any(b.get("kind") == kind for b in s.get("blocks", [])))
                block = next(b for b in slide["blocks"] if b.get("kind") == kind)
                for f in data["numbers"]:
                    f["estimate"] = False
                data["numbers"].append(dict(data["numbers"][0], id="N-in-label", value=77, unit="%", estimate=estimate))
                block["items"][0]["label"] = "Giao đúng hẹn {{N-in-label}}"
                slide["blocks"] = [block]
                board = slide_markup(render("board-deck", data), n)
                with self.subTest(kind=kind, estimate=estimate):
                    self.assertIn("77%", _text(board))
                    self.assertEqual('class="est-key"' in board[board.index("<footer"):], estimate)

    # B04: reversed range bounds are flagged, not silently swapped.
    def test_range_with_low_above_high_is_flagged(self):
        data = _load("valid_wave1_blocks.json")
        item = _slide(data, 7)["blocks"][0]["items"][0]
        _fig(data, item["low_ref"])["value"] = 9e9
        board = _text(slide_markup(render("board-deck", data), 7))
        self.assertIn(item["label"] + ": Khoảng không hợp lệ", board)

    # A05, B05: scale bounds and dividers keep their values and badges in the tech view.
    def test_tech_view_shows_scatter_bounds_and_bullet_max(self):
        data = _load("valid_wave1_blocks.json")
        _to_tech(data, 5, 0)
        tech = _text(section_markup(render("tech-prd", data), "sec-business-context"))
        self.assertIn("Chi phí (triệu đồng) tối đa:", tech)
        self.assertIn("Đường chia Tiết kiệm/năm (triệu đồng):", tech)
        w3 = _load("valid_wave3_blocks.json")
        _to_tech(w3, 7, 0, "success-criteria")
        tech3 = _text(section_markup(render("tech-prd", w3), "sec-success-criteria"))
        self.assertIn("Thang tối đa", tech3)
        self.assertIn(_fig(w3, "N-w3-bl-1m")["source"], tech3)

    # B06, SEC-04: thresholds come only from band_refs and keep their slots.
    def test_bullet_bands_use_band_refs_and_keep_their_slots(self):
        data = _load("valid_wave3_blocks.json")
        block = _slide(data, 7)["blocks"][0]
        block["items"] = block["items"][:1]
        data["numbers"] = [f for f in data["numbers"] if f["id"] != "N-w3-bl-1p"]
        board = slide_markup(render("board-deck", data), 7)
        self.assertNotIn("vb-bullet-band is-poor", board)
        self.assertIn("vb-bullet-band is-good", board)
        block["items"][0]["bands"] = block["items"][0].pop("band_refs")
        self.assertNotIn("vb-bullet-band", slide_markup(render("board-deck", data), 7))

    # B03, B07: a missing radar value is not plotted; a non-positive max shows the scale used.
    def test_radar_missing_vertex_and_bad_maximum(self):
        data = _load("valid_wave2_blocks.json")
        radar = _slide(data, 4)["blocks"][0]
        radar["series"][0]["refs"][1] = ""
        _fig(data, radar["max_ref"])["value"] = 0
        board = slide_markup(render("board-deck", data), 4)
        self.assertIn("<polyline", board)
        self.assertNotIn("Tối đa 0", _text(board))
        self.assertIn(GAP_VI, _text(board))
        for ref in [radar["max_ref"]] + [r for x in radar["series"] for r in x["refs"] if r]:
            _fig(data, ref)["unit"] = "%"
        _fig(data, radar["series"][0]["refs"][0])["value"] = 128.0005
        self.assertIn("Thang 128,001", _text(slide_markup(render("board-deck", data), 4)))  # part 1 v4: the block's unit line

    # A05, B09: figure tokens resolve in the tree root (tech) and fishbone labels (board).
    def test_figure_tokens_resolve_in_tree_root_and_fishbone(self):
        w3 = _load("valid_wave3_blocks.json")
        next(b for b in _section(w3, "ai-fit")["content"] if b.get("type") == "tree")["root"] = "Doanh thu {{N-w3-sl-1a}}"
        tech = _text(section_markup(render("tech-prd", w3), "sec-ai-fit"))
        self.assertIn("Doanh thu 76%", tech)
        w2 = _load("valid_wave2_blocks.json")
        _slide(w2, 8)["blocks"][0]["branches"][0]["causes"][1] = "Nghẽn {{N-w2-fb-1}}"
        board = slide_markup(render("board-deck", w2), 8)
        self.assertNotIn("{{N-w2-fb-1}}", board)

    # V1: the change between two % figures is in percentage points.
    def test_slope_change_between_percentages_is_in_points(self):
        data = _load("valid_wave3_blocks.json")
        board = _text(slide_markup(render("board-deck", data), 3))
        self.assertIn("+18 điểm %", board)
        self.assertNotIn("+18%", board)
        self.assertIn("+18 điểm %", _text(section_markup(render("tech-prd", data), "sec-non-functional")))

    # A04, SEC-06, B10: explicit gaps show in place in both views.
    def test_inline_gaps_show_in_scorecard_sipoc_and_stage_gate(self):
        w3 = _load("valid_wave3_blocks.json")
        kr = _slide(w3, 1)["blocks"][0]["objectives"][0]["key_results"][1]
        del kr["target_ref"]
        kr["gap"] = True
        row = _slide(w3, 8)["blocks"][0]["rows"][0]
        row["output"] = ""
        board = render("board-deck", w3)
        self.assertIn(GAP_VI, _text(slide_markup(board, 1)))
        self.assertIn(GAP_VI, _text(slide_markup(board, 8)))
        w1 = _load("valid_wave1_blocks.json")
        _slide(w1, 9)["blocks"][0]["stages"][0]["gap"] = True
        self.assertIn(GAP_VI, _text(slide_markup(render("board-deck", w1), 9)))

    # B12: values on the pale funnel stages use dark text.
    def test_funnel_values_on_pale_stages_use_dark_text(self):
        # Part 1 v4 (2c): values sit after their bars on the surface, in ink; the rate is "so với bước trước".
        board = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 3)
        self.assertEqual(re.findall(r'class="vc-v vb-funnel-v">([^<]*)<', board), ["10.000", "6.800", "2.600", "2.100"])
        self.assertIn(">So với bước trước<", board)
        self.assertEqual(re.findall(r'class="vc-v vb-funnel-rate[^"]*">([^<]*)<', board), ["68%", "38%", "81%"])

    # B13: labels of points at the same coordinates do not overlap.
    def test_scatter_labels_at_same_point_are_separated(self):
        data = _load("valid_wave1_blocks.json")
        items = _slide(data, 5)["blocks"][0]["items"]
        items[1].update({"x_ref": items[0]["x_ref"], "y_ref": items[0]["y_ref"], "size_ref": items[0]["size_ref"]})
        board = slide_markup(render("board-deck", data), 5)
        ys = re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*class="vb-scatter-label', board)
        self.assertEqual(len(ys), len(set(ys)))

    # SEC-03: a block draws at most 200 entries of a list and says so.
    def test_large_lists_are_capped_with_a_note(self):
        data = _load("valid_wave1_blocks.json")
        block = _slide(data, 5)["blocks"][0]
        block["items"] = [dict(block["items"][0], label=f"Mục {i}") for i in range(5000)]
        board = slide_markup(render("board-deck", data), 5)
        self.assertEqual(board.count('class="vb-scatter-dot'), 200)
        self.assertIn("Chỉ hiện 200 mục đầu", _text(board))

    # SEC-01: diagram ids are namespaced and inline style keeps presentation properties only.
    def test_diagram_svg_ids_are_namespaced_and_style_filtered(self):
        data = _load("valid_legacy_compat.json")
        data["diagrams"] = [{"id": "d-x", "message": "Sơ đồ", "svg": (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><defs><linearGradient id="g"/></defs>'
            '<rect id="sec-figures" fill="url(#g)" style="position:fixed;top:0;fill:red;width:9999px"/>'
            '<use href="#g"/></svg>')}]
        _section(data, "business-context")["diagram"] = "d-x"
        markup = render("tech-prd", data)["markup"]
        self.assertEqual(markup.count('id="sec-figures"'), 1)
        self.assertIn('<rect id="vbd1-sec-figures" fill="url(#vbd1-g)" style="fill: red">', markup)
        self.assertIn('<use href="#vbd1-g">', markup)
        self.assertRegex(markup, r'<section class="doc-section doc-appendix" id="sec-figures"><h2>')

    # Round 2 SN1: the root <svg> cannot paint outside its figure or take page classes.
    def test_diagram_svg_root_cannot_paint_outside_its_figure(self):
        data = _load("valid_legacy_compat.json")
        data["diagrams"] = [{"id": "d-x", "message": "Sơ đồ", "svg": (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" overflow="visible" class="opt-fill" '
            'clip-path="none" transform="translate(-400,0)" style="fill:red">'
            '<g transform="translate(5,5)" class="sr-only"><rect class="opt-fill" x="0" y="0" width="40" height="20" fill="#2a2b86"/>'
            '<text x="2" y="12" class="kpi">Kho</text></g></svg>')}]
        _section(data, "business-context")["diagram"] = "d-x"
        markup = render("tech-prd", data)["markup"]
        root = re.search(r'<div class="diagram-svg"><svg([^>]*)>(.*?)</svg>', markup, re.S)
        self.assertIsNotNone(root)
        for attr in ("overflow=", "class=", "clip-path=", "transform=", "style="):
            self.assertNotIn(attr, root.group(1))
        self.assertIn('viewBox="0 0 100 100"', root.group(1))
        inner = root.group(2)
        self.assertNotIn("class=", inner)
        self.assertIn('<g transform="translate(5,5)">', inner)
        self.assertIn('<rect x="0" y="0" width="40" height="20" fill="#2a2b86">', inner)
        self.assertIn(">Kho</text>", inner)
        html = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        self.assertIn(".diagram-svg { overflow: hidden; contain: paint; position: relative; }", html)
        self.assertIn("overflow: hidden !important;", html)

    # Round 2 SN2: url() in any attribute keeps only local ids, case-insensitively.
    def test_diagram_svg_attribute_urls_follow_the_style_rule(self):
        data = _load("valid_legacy_compat.json")
        data["diagrams"] = [{"id": "d-x", "message": "Sơ đồ", "svg": (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><defs><linearGradient id="g"/></defs>'
            '<rect fill="URL(#g)" filter="url(#sec-figures) url(https://h.example/x.svg#f)" '
            'mask="url(\\#g)" stroke="url(https://h.example/x.svg#g)" width="5" height="5"/></svg>')}]
        _section(data, "business-context")["diagram"] = "d-x"
        markup = render("tech-prd", data)["markup"]
        rect = re.search(r"<rect[^>]*>", markup).group(0)
        # Round 3: CSS decodes url(\#g) to the local url(#g), which is prefixed like the others.
        self.assertEqual(rect, '<rect fill="url(#vbd1-g)" mask="url(#vbd1-g)" width="5" height="5">')

    # Round 3 R3-2: a CSS escape spells url( differently; it is decoded before the url() rule.
    def test_diagram_svg_attribute_escaped_urls_follow_the_style_rule(self):
        data = _load("valid_legacy_compat.json")
        data["diagrams"] = [{"id": "d-x", "message": "Sơ đồ", "svg": (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><defs><linearGradient id="g"/></defs>'
            '<rect fill="\\75 rl(https://evil.example/p.svg#g)" filter="u\\72l(#sec-figures)" '
            'cursor="\\55RL(https://evil.example/c.png),auto" stroke="\\75rl(#g) \\\\75 rl(https://evil.example/s)" '
            'mask="U\\RL( #g )" width="5" height="5"/></svg>')}]
        _section(data, "business-context")["diagram"] = "d-x"
        markup = render("tech-prd", data)["markup"]
        rect = re.search(r"<rect[^>]*>", markup).group(0)
        self.assertEqual(rect, '<rect filter="url(#vbd1-sec-figures)" mask="url(#vbd1-g)" width="5" height="5">')

    # Round 4 R4-1: image-set() and src() take a quoted URL; plain or escaped, the attribute is dropped.
    def test_diagram_svg_attribute_image_set_and_src_are_dropped(self):
        data = _load("valid_legacy_compat.json")
        data["diagrams"] = [{"id": "d-x", "message": "Sơ đồ", "svg": (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
            '<rect cursor=\'image-set("https://e.example/c.png" 1x),auto\' '
            'mask=\'\\69 mage-set("data:image/png;base64,AAAA" 1x)\' '
            'filter=\'-WEBKIT-Image-Set("https://e.example/f.png" 1x)\' '
            'stroke=\'SRC("https://e.example/s.svg")\' fill="#123456" width="5" height="5"/></svg>')}]
        _section(data, "business-context")["diagram"] = "d-x"
        markup = render("tech-prd", data)["markup"]
        rect = re.search(r"<rect[^>]*>", markup).group(0)
        self.assertEqual(rect, '<rect fill="#123456" width="5" height="5">')

    # Round 4 R4-2: every aria-* id reference points inside the diagram, never at a page id.
    def test_diagram_svg_aria_id_references_are_prefixed(self):
        names = ("aria-labelledby", "aria-describedby", "aria-owns", "aria-controls", "aria-activedescendant",
                 "aria-details", "aria-errormessage", "aria-flowto")
        data = _load("valid_legacy_compat.json")
        data["diagrams"] = [{"id": "d-x", "message": "Sơ đồ", "svg": (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><g '
            + " ".join(f'{n}="sec-figures gaps"' for n in names) + ' aria-label="Kho"/></svg>')}]
        _section(data, "business-context")["diagram"] = "d-x"
        g = re.search(r"<g [^>]*>", render("tech-prd", data)["markup"]).group(0)
        for name in names:
            self.assertIn(f'{name}="vbd1-sec-figures vbd1-gaps"', g)
        self.assertIn('aria-label="Kho"', g)

    # Round 5 R5-1: element() and -moz-element() paint a live page element, so the attribute is dropped.
    def test_diagram_svg_attribute_element_function_is_dropped(self):
        data = _load("valid_legacy_compat.json")
        data["diagrams"] = [{"id": "d-x", "message": "Sơ đồ", "svg": (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
            '<rect mask="-moz-element(#sec-figures)" filter="ELEMENT(#gaps)" '
            'stroke=\'\\65 lement(#sec-figures)\' fill="#123456" width="5" height="5"/></svg>')}]
        _section(data, "business-context")["diagram"] = "d-x"
        rect = re.search(r"<rect[^>]*>", render("tech-prd", data)["markup"]).group(0)
        self.assertEqual(rect, '<rect fill="#123456" width="5" height="5">')

    # Round 5 R5-1: aria-actions (ARIA 1.3 IDREFS) is prefixed like the other id references.
    def test_diagram_svg_aria_actions_is_prefixed(self):
        data = _load("valid_legacy_compat.json")
        data["diagrams"] = [{"id": "d-x", "message": "Sơ đồ", "svg": (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><g aria-actions="sec-figures"/></svg>')}]
        _section(data, "business-context")["diagram"] = "d-x"
        g = re.search(r"<g [^>]*>", render("tech-prd", data)["markup"]).group(0)
        self.assertIn('aria-actions="vbd1-sec-figures"', g)

    # Round 2 CN1: a __proto__ key in a block reaches neither the copy's prototype nor the view.
    def test_capped_block_copy_ignores_proto_key(self):
        data = _load("valid_wave1_blocks.json")
        blk = _slide(data, 7)["blocks"][1]
        self.assertEqual(blk["kind"], "stacked")
        blk["mode"] = "percent"
        blk["__proto__"] = {"target": {"ref": blk["categories"][0]["refs"][0], "label": "Mục tiêu lén"}}
        _to_tech(data, 7, 1)
        self.assertNotIn("Mục tiêu lén", _text(render("tech-prd", data)["markup"]))
        self.assertNotIn("Mục tiêu lén", _text(render("board-deck", data)["markup"]))

    # Round 2 CN2: a missing vertex breaks the radar line; no chord crosses its axis.
    def test_radar_missing_vertex_draws_no_chord(self):
        data = _load("valid_wave2_blocks.json")
        radar = _slide(data, 4)["blocks"][0]
        refs = radar["series"][0]["refs"]
        refs[1] = refs[3] = ""
        board = slide_markup(render("board-deck", data), 4)
        lines = re.findall(r'<polyline points="([^"]*)" class="vb-radar-poly vb-radar-line is-s0', board)
        # Known vertices 0, 2, 4: only 4 and 0 are adjacent (wrap-around).
        self.assertEqual([len(p.split()) for p in lines], [2])
        # Round 3 R3-1: an open run has no fill, so no shading closes across the gap.
        self.assertRegex(board, r'<polyline points="[^"]*" class="vb-radar-poly vb-radar-line is-s0[^"]* is-open[" ]')
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")  # the tech page draws no plot
        self.assertRegex(html, r"\.vb-radar-poly\.is-open\s*\{\s*fill:\s*none")
        refs[3] = refs[2]
        refs[1] = ""
        board = slide_markup(render("board-deck", data), 4)
        lines = re.findall(r'<polyline points="([^"]*)" class="vb-radar-poly vb-radar-line is-s0', board)
        self.assertEqual([len(p.split()) for p in lines], [4])


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class ReviewRound10(unittest.TestCase):
    """Code review round 10 N1-N3 and security review round 10 S10-1."""

    CX, CY, R = 230, 250, 180

    def _gauge_svg(self, value=None, unit=None, max_value=None, below=None, above=None):
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        gauge = next(b for b in _slide(data, 8)["blocks"] if b.get("form") == "gauge")
        n10 = _fig(data, "N-10")
        if value is not None:
            n10["value"], n10["unit"] = value, unit
        if max_value is not None:
            data["numbers"].append(dict(n10, id="N-gauge-max", value=max_value))
            gauge["max_ref"] = "N-gauge-max"
        if below is not None:
            gauge["below"] = below
        if above is not None:
            gauge["above"] = above
        board = slide_markup(render("board-deck", data), 8)
        return re.search(r'<svg viewBox="0 0 460 ([0-9.]+)" class="gauge-svg".*?</svg>', board, re.S)

    def _check_legend(self, svg, p, case):
        cx, cy, r = self.CX, self.CY, self.R
        height = float(svg.group(1))
        body = svg.group(0)
        # The threshold label keeps its place at the tick.
        th = re.search(r'<text x="([0-9.]+)" y="([0-9.]+)" text-anchor="middle" font-size="16" class="gauge-th">', body)
        a = math.pi * (1 - p)
        self.assertAlmostEqual(float(th.group(1)), cx + (r + 44) * math.cos(a), delta=0.11, msg=case)
        ends = [float(y) for y in re.findall(r'<text x="[0-9.]+" y="([0-9.]+)" text-anchor="middle" font-size="14" class="gauge-end">', body)]
        self.assertTrue(ends, case)
        zones = re.findall(r'<text x="([0-9.]+)" y="([0-9.]+)" text-anchor="(end|start)" font-size="15" '
                           r'class="gauge-zone-(ok|stop)">(.*?)</text>', body, re.S)
        self.assertEqual([(anc, k) for _, _, anc, k, _ in zones], [("end", "ok"), ("start", "stop")], case)
        keys = re.findall(r'<rect x="([0-9.]+)" y="([0-9.]+)" width="14" height="14" rx="3" class="gauge-key-(ok|stop)"', body)
        self.assertEqual([k for _, _, k in keys], ["ok", "stop"], case)
        for x, y, _ in keys:
            self.assertGreater(float(y), max(ends) + 6, case)  # the swatch sits below the dial's end labels
        self.assertLess(float(keys[0][0]) + 14, cx, case)
        self.assertGreater(float(keys[1][0]), cx, case)
        for x, y, anchor, _, inner in zones:
            lines = re.findall(r"<tspan[^>]*>([^<]*)</tspan>", inner) or [inner]
            self.assertLessEqual(len(lines), 2, case)
            for k, text in enumerate(lines):
                base = float(y) + 26 * k
                # Its own row below the end labels (glyph top at the 22 px phone size), clear of the arc band.
                self.assertGreaterEqual(base - 22, max(ends) + 6, case)
                self.assertGreater(base - 22, cy, case)
                self.assertLessEqual(base + 6, height, case)
                w = len(text) * 22 * 0.6
                if anchor == "end":
                    self.assertGreaterEqual(float(x) - w, 0, case)
                    self.assertLessEqual(float(x), cx - 28, case)
                else:
                    self.assertGreaterEqual(float(x), cx + 28, case)
                    self.assertLessEqual(float(x) + w, 460, case)

    # N1, N2: the zone names are a legend row below the dial at any threshold position and label length.
    def test_gauge_zone_legend_sits_below_the_dial(self):
        below, above = "Tiếp tục mở rộng dần", "Dừng lại, rà soát kỹ"
        self.assertEqual((len(below), len(above)), (20, 20))
        for p, mx in ((0.2, 150), (0.3, 100), (0.5, 60), (0.85, 30 / 0.85)):
            svg = self._gauge_svg(30, "triệu đồng", mx, below, above)
            self.assertIsNotNone(svg, p)
            self.assertIn(">30 triệu đồng<", svg.group(0))
            self._check_legend(svg, 30 / mx, p)
            text = _text(svg.group(0))
            self.assertIn("Tiếp tục mở rộng", text)
            self.assertIn("Dừng lại, rà soát", text)

    # N2: a name too long for two lines of its half ends with "…" inside its cell.
    def test_gauge_long_zone_name_truncates_in_its_cell(self):
        svg = self._gauge_svg(max_value=4, below="Tiếp tục triển khai mở rộng ra toàn bộ chuỗi cửa hàng")
        self._check_legend(svg, 0.5, "long")
        self.assertIn("…</tspan>", svg.group(0))

    # Part 1 v4 (2c, mock meter): the example has a threshold but no scale maximum, so the slide states the rule:
    # the threshold as a number, then both outcomes in neutral columns; no dial, no invented scale, no lights.
    def test_example_gauge_without_a_scale_states_the_rule(self):
        self.assertIsNone(self._gauge_svg())
        board = slide_markup(render("board-deck", json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))), 8)
        rule = re.search(r'<figure class="vc-fig mt-rule">.*?</figure>', board, re.S).group(0)
        self.assertIn('<p class="mt-lb">Ngưỡng dừng</p>', rule)
        self.assertIn("<b>2%</b>", rule)
        self.assertEqual(re.findall(r'<p class="zn">([^<]*)</p>', rule), ["Tiếp tục", "Dừng"])
        self.assertIn("Vượt 2%: hủy nhận tin, hai tháng liền", _text(rule))
        self.assertNotIn("&gt; 2%", rule)
        html = self._board_html() if hasattr(self, "_board_html") else (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertNotRegex(html, r"\.gauge-[a-z-]+ \{[^}]*var\(--risk")

    # The current value is a pointer at the dial, and the big threshold text fits between its ends.
    def test_gauge_text_and_pointer_stay_apart(self):
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        gauge = next(b for b in _slide(data, 8)["blocks"] if b.get("form") == "gauge")
        n10 = _fig(data, "N-10")
        data["numbers"].append(dict(n10, id="N-gauge-max", value=500))
        data["numbers"].append(dict(n10, id="N-gauge-now", value=150))
        gauge["max_ref"], gauge["ref"] = "N-gauge-max", "N-gauge-now"
        for value, unit in ((5, "%"), (480, "triệu đồng")):
            n10["value"], n10["unit"] = value, unit
            board = slide_markup(render("board-deck", data), 8)
            x1, y1, x2, y2 = map(float, re.search(
                r'<line x1="([0-9.]+)" y1="([0-9.]+)" x2="([0-9.]+)" y2="([0-9.]+)" class="gauge-needle"', board).groups())
            inner = min(math.hypot(x1 - self.CX, y1 - self.CY), math.hypot(x2 - self.CX, y2 - self.CY))
            size, text = re.search(r'font-size="([0-9.]+)" class="gauge-big">([^<]*)<', board).groups()
            corner = math.hypot(len(text.replace("&gt;", ">")) * float(size) * 0.28, 50 + 0.72 * float(size))
            self.assertLess(corner, inner, text)
        # The stop arc and its key keep a strong outline on any surface, like the funnel's blocked step.
        self.assertRegex(board, r'class="gauge-stop-edge"[^>]*></path><path [^>]*class="gauge-stop"')
        css = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        # Part 1 v4 (2c): no traffic-light colours; the edge and key outline use the darker neutral band.
        self.assertRegex(css, r"\.gauge-stop-edge \{ stroke: var\(--band-2\); \}")
        self.assertRegex(css, r"\.gauge-key-stop \{[^}]*stroke: var\(--band-2\)")

    def test_donut_names_a_missing_figure_below_the_ring(self):
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        gauge = next(b for b in _slide(data, 8)["blocks"] if b.get("form") == "gauge")
        gauge.clear()
        gauge.update({"type": "meter", "form": "donut", "ref": "N-nope", "label": "Chưa rõ"})
        board = slide_markup(render("board-deck", data), 8)
        self.assertNotIn('class="donut-value"', board)
        self.assertRegex(board, r'</svg><p class="missing">[^<]*N-nope')

    # A share of an unknown whole is not a share: no "100%" for the only part that is known.
    def test_stacked_shares_wait_for_every_part(self):
        data = _load("valid_wave1_blocks.json")
        block = data["board"]["slides"][7]["blocks"][1]
        full = slide_markup(render("board-deck", data), 8)
        block["categories"][0]["refs"][1] = "N-nope"
        board = slide_markup(render("board-deck", data), 8)
        self.assertEqual(len(re.findall(r'class="vb-stacked-seg ', board)),
                         len(re.findall(r'class="vb-stacked-seg ', full)) - 2)
        self.assertNotIn("100%", board)
        self.assertIn("N-nope", board)

    # N3, S10-1: a source every row shares stays in its column when the note names another source.
    def test_radar_and_slope_keep_a_shared_source_the_note_does_not_name(self):
        w3 = _load("valid_wave3_blocks.json")
        for f in w3["numbers"]:
            if f["id"].startswith("N-w3-sl-"):
                f["source"] = "Kho dữ liệu POS"
        slope = section_markup(render("tech-prd", w3), "sec-non-functional")
        slope = slope[slope.index("vb-slope-doc"):]
        slope = slope[:slope.index("</figure>")]
        self.assertIn('<th class="vb-prov-col">Nguồn</th>', slope)  # hidden on phone by class (N16-2)
        self.assertIn("Kho dữ liệu POS", slope)
        self.assertNotIn('vb-shared-prov" data-label="Nguồn"', slope)
        self.assertNotIn(">Kỳ</th>", slope)  # each period is said in its column heading, not a column (N15-3)
        w2 = _load("valid_wave2_blocks.json")
        for f in w2["numbers"]:
            if f["id"].startswith("N-w2-rad"):
                f["source"] = "Kho dữ liệu POS"
        radar = section_markup(render("tech-prd", w2), "sec-non-functional")
        radar = radar[radar.index("vb-radar-doc"):]
        radar = radar[:radar.index("</figure>")]
        self.assertIn("<th>Nguồn</th>", radar)
        self.assertIn("Kho dữ liệu POS", radar)
        self.assertNotIn("vb-shared-prov", radar)
        board = slide_markup(render("board-deck", w2), 4)
        self.assertIn("<th>Nguồn</th>", board[board.index("vb-radar-doc"):])


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class UiReviewRound6(unittest.TestCase):
    """UI review round 6 (board and tech, r8 captures) and code/security review round 11 LOW findings."""

    # Blocking (w1-board-*-01): a modelled end value is labelled "Dự kiến", the observed start "Thực tế".
    def test_waterfall_endpoints_name_their_kind(self):
        data = _load("valid_wave1_blocks.json")
        board = slide_markup(render("board-deck", data), 2)
        self.assertIn("Chi phí vận hành ròng dự kiến giảm từ 920 xuống 540", _text(board))
        svg = re.search(r'<svg[^>]*vb-wf-svg.*?</svg>', board, re.S).group(0)
        self.assertEqual(re.findall(r'<text[^>]*class="vb-wf-kind[^"]*">([^<]*)<', svg), ["Thực tế", "Dự kiến"])
        # The phone list repeats the kinds beside the values.
        self.assertEqual(re.findall(r'<span class="vb-wf-kind">([^<]*)</span>', board), ["Thực tế", "Dự kiến"])
        tech = section_markup(render("tech-prd", data), "sec-business-context")
        self.assertEqual(re.findall(r'<span class="vb-wf-kind">([^<]*)</span>', tech), ["Thực tế", "Dự kiến"])
        # Observed endpoints only: no kind labels at all.
        _fig(data, "N-w1-wf-total").update(label="measured", estimate=False)
        board = slide_markup(render("board-deck", data), 2)
        self.assertNotIn("vb-wf-kind", board)
        # An assumed start is "Dự kiến" too.
        data = _load("valid_wave1_blocks.json")
        _fig(data, "N-w1-wf-total").update(label="measured", estimate=False)
        _fig(data, "N-w1-wf-start")["label"] = "assumed"
        board = slide_markup(render("board-deck", data), 2)
        self.assertEqual(re.findall(r'<text[^>]*class="vb-wf-kind[^"]*">([^<]*)<', board), ["Dự kiến", "Thực tế"])

    # Spec 009 T038 (FR-016, mock tech-css v4 A): one table grammar for the figures ledger. Consecutive figures
    # with one name, or else one source, form a run whose group row says it once; rows keep period, value and
    # code; every ID, value and badge stays; a kind shared by the run sits in its group row; the table stays a
    # table that scrolls on a narrow screen and repeats its header in print.
    def test_figures_ledger_groups_runs_under_one_group_row(self):
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        figs = data["numbers"]
        sec = section_markup(render("tech-prd", data), "sec-figures")
        heads = re.findall(r"<th[^>]*>([^<]*)</th>", re.search(r"<thead>(.*?)</thead>", sec, re.S).group(1))
        self.assertEqual(heads[:3], ["Kỳ", "Giá trị", "Mã"])
        bodies = re.findall(r'<tbody class="fig-group">(.*?)</tbody>', sec, re.S)
        shown = re.findall(r'<td class="item-id"[^>]*>([^<]*)</td>', sec)
        self.assertEqual(shown, [f["id"] for f in figs])  # every ID, in order, once
        est = sum(1 for f in figs if f.get("estimate") is True)
        self.assertEqual(sec.count('class="badge-est"'), est)
        runs = []
        for f in figs:
            key = ("n:" + f["name"]) if f.get("name") else ("s:" + f["source"]) if f.get("source") else None
            if runs and key is not None and runs[-1][0] == key:
                runs[-1][1].append(f["id"])
            else:
                runs.append((key, [f["id"]]))
        by_id = {f["id"]: f for f in figs}
        self.assertEqual(len(bodies), len(runs))
        self.assertTrue(any(len(ids) > 1 for _, ids in runs))
        for body, (key, ids) in zip(bodies, runs):
            self.assertTrue(body.lstrip().startswith('<tr class="fig-grp"><th class="fig-grp-cell"'), body[:80])
            self.assertEqual(body.count('class="fig-grp"'), 1)
            grp = _text(re.search(r'<tr class="fig-grp">(.*?)</tr>', body, re.S).group(1))
            self.assertIn(key[2:], grp)
            self.assertEqual(re.findall(r'<td class="item-id"[^>]*>([^<]*)</td>', body), ids)
            if len({by_id[i].get("label") for i in ids}) == 1:
                self.assertIn({"measured": "đo thực tế", "assumed": "giả định"}[by_id[ids[0]]["label"]], grp)
        html = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        phone = html[html.index("@container section (max-width: 560px)"):]
        for rule in (".figures-table { display: table; width: 100%; }",
                     ".figures-table tr { display: table-row;",
                     ".figures-table td::before { display: none; }"):
            self.assertIn(rule, phone)
        self.assertIn(".figures-table { table-layout: fixed; min-width: 30em; }", html)
        printing = html[html.index("@media print"):]
        self.assertIn(".figures-table thead { display: table-header-group; }", printing)

    # Spec 009 T038: a name groups its figures and says the unit once; a source or kind every figure shares is
    # one line under the table.
    def test_figures_ledger_names_the_unit_once_and_says_shared_provenance_under_the_table(self):
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        data["numbers"] = [
            {"id": "N-01", "value": 28.7, "unit": "triệu người", "name": "Thành viên", "source": "Báo cáo quý", "period": "Q4 FY22", "label": "measured"},
            {"id": "N-02", "value": 34.2, "unit": "triệu người", "name": "Thành viên", "source": "Báo cáo quý", "period": "Q4 FY25", "label": "measured"},
            {"id": "N-03", "value": 55, "unit": "%", "name": "Phần chi tiêu", "source": "Báo cáo quý", "period": "Q4 FY22", "label": "measured"},
        ]
        sec = section_markup(render("tech-prd", data), "sec-figures")
        grps = [_text(g).strip() for g in re.findall(r'<tr class="fig-grp">(.*?)</tr>', sec, re.S)]
        self.assertEqual(grps, ["Thành viên (triệu người)", "Phần chi tiêu (%)"])
        self.assertNotIn("triệu người</td>", sec)
        note = _text(re.search(r'<p class="fig-ledger-note">(.*?)</p>', sec, re.S).group(1))
        self.assertEqual(note, "Nguồn: Báo cáo quý. Mọi số trong bảng là số đo thực tế.")

    # Medium (w3-board-*-00, w3-board-desk-*-06; tech phone 04/06): paired values name themselves.
    def test_paired_values_are_labelled_actual_and_target(self):
        data = _load("valid_wave3_blocks.json")
        board = render("board-deck", data)
        okr = slide_markup(board, 1)
        # Spec 009: each OKR card is a table whose header names the actual and the target columns; an
        # estimate's label stays in the markup for screen readers, after the underlined figure.
        heads = [_text(h).strip() for h in re.findall(r'<th[^>]*>(.*?)</th>', okr, re.S)]
        self.assertEqual(heads[:3], ["Kết quả then chốt", "Hiện tại", "Đích"])
        rows = [[_text(c).strip() for c in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
                for r in re.findall(r'<tr class="vb-sc-kr">(.*?)</tr>', okr, re.S)]
        self.assertTrue(any(r[1] == "24%" and r[2].startswith("36%") for r in rows), rows)
        self.assertNotIn(" / ", " ".join(" ".join(r) for r in rows))
        bullet = slide_markup(board, 7)
        # Part 1 v4 (2c): the actual is the big figure, the target is named on its line, periods in the head.
        self.assertIn('<p class="vc-u">Thực tế 2026-Q4; mục tiêu cho 2027-Q1</p>', bullet)
        self.assertEqual(re.findall(r'class="vc-tl">([^<]*)<', bullet), ["Mục tiêu 94%", "Mục tiêu 97%", "Mục tiêu 4,6 điểm"])
        self.assertEqual(re.findall(r'class="vb-bullet-fig">([^<]*)<', bullet), ["89%", "91%", "4,4"])
        for css_view, rules in (
                ("tech-prd", (".vb-radar-doc td.num-cell, .vb-slope-doc td.num-cell, .vb-scorecard-doc td.num-cell { display: inline-block; box-sizing: border-box; width: 50%;",
                              ".vb-radar-doc td.num-cell .badge-est, .vb-slope-doc td.num-cell .badge-est, .vb-scorecard-doc td.num-cell .badge-est { display: table;")),
                ("board-deck", (".vb-phone-only.vb-radar-doc td.num-cell, .vb-phone-only.vb-slope-doc td.num-cell { box-sizing: border-box; width: 50%;",))):
            html = (build_templates.OUT_DIR / f"{css_view}.html").read_text(encoding="utf-8")
            for rule in rules:
                self.assertIn(rule, html)
        # A mixed series keeps the per-value tag (round 5 semantics).
        _fig(data, "N-w3-sl-1b")["label"] = "measured"
        tech = section_markup(render("tech-prd", data), "sec-non-functional")
        self.assertEqual(tech.count('<span class="vb-proj-tag">dự kiến</span>'), 2)

    # Medium (w{1,2,3}-board-*-10): a source-page cell shows one marker per status present.
    def test_trace_cell_shows_every_status_present(self):
        result = render("board-deck", _load("valid_wave3_blocks.json"))
        matrix = re.search(r'<table class="trace-matrix">.*?</table>', result["markup"], re.S).group(0)
        heads = re.findall(r'<th scope="col"[^>]*>([^<]*)</th>', matrix)
        row = re.search(r'<tr><th scope="row">Báo cáo thử nghiệm vận hành</th>(.*?)</tr>', matrix, re.S).group(1)
        cells = re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)
        cell = cells[heads.index("4")]
        self.assertEqual(re.findall(r'class="dot is-(\w+)"', cell), ["measured", "estimate"])
        self.assertEqual(cell.count('class="sr-only"'), 2)
        # Each marker lists only its own figures.
        titles = re.findall(r'class="dot is-\w+" title="([^"]*)"', cell)
        self.assertEqual(len(titles), 2)
        self.assertFalse(set(titles[0].split(", ")) & set(titles[1].split(", ")))

    # Medium (w1-board-phone-light-{02,06}, w3-board-phone-light-07): scatter dividers are labelled on the plot,
    # the trailing bounds paragraph is gone from the phone list, and highlight fills cover the whole card.
    def test_board_phone_scatter_thresholds_and_card_fills(self):
        data = _load("valid_wave1_blocks.json")
        board = slide_markup(render("board-deck", data), 5)
        # Part 1 v4 (2c): the dividers' values are bold ticks on the axes they cut (vc kit text).
        svg = re.search(r'<svg[^>]*class="vc vb-scatter-svg".*?</svg>', board, re.S).group(0)
        th = re.findall(r'<text x="([0-9.]+)" y="([0-9.]+)" class="vc-tk vb-scatter-th" text-anchor="(\w+)">([^<]*)<', svg)
        self.assertEqual([t[3] for t in th], ["200", "300"])
        self.assertEqual(th[0][2], "middle")  # under the x divider
        self.assertEqual(th[1][2], "end")     # left of the y divider
        x_div = re.findall(r'<line x1="([0-9.]+)" y1="[0-9.]+" x2="\1" y2="[0-9.]+" class="vb-scatter-split"', svg)
        self.assertEqual(float(th[0][0]), float(x_div[0]))
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertNotIn(".vb-scatter-scale { display: none; }", html)  # UI round 9: the cards name the bounds
        for rule in (".vb-phone-only tr.is-bottleneck { background: var(--risk-soft); }",
                     ".vb-phone-only tr.is-bottleneck td { background: none; }",
                     ".slide .vb-sipoc-table tbody tr.is-hl { background: var(--accent-soft); }",
                     ".slide .vb-sipoc-table tbody tr.is-hl td { background: none; }"):
            self.assertIn(rule, html)
        # The board phone list keeps a key line (UI round 10 made it the brief dividers line).
        self.assertIn('<p class="muted vb-scatter-scale is-brief">', board)

    # Medium (w3-board-*-08): the decision leads, both completion criteria sit together in the body, and the
    # slide carries the estimate key once, in its footer (spec 009 FR-006), not one label per figure.
    def test_roadmap_groups_completion_criteria_with_one_badge(self):
        w3 = slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 9)
        title = re.search(r'<h2 class="slide-title">([^<]*)</h2>', w3).group(1)
        self.assertTrue(title.startswith("Cần chốt mốc kiểm tra trước khi chạy"))
        body = w3[w3.index('<div class="slide-body">'):w3.index('<footer')]
        self.assertIn(">94%<", body)
        self.assertIn("250", body)
        foot = w3[w3.index('<footer'):]
        self.assertNotIn("data-figure", foot)
        self.assertEqual(foot.count('class="est-key"'), 1)
        self.assertEqual(len(re.findall(r'class="badge-est"', body)), 0)

    # R11-1, S11-1: a first word longer than the line is cut with "…" in svgWrapText (zone names, hub, axes).
    def test_long_first_word_is_truncated(self):
        r10 = ReviewRound10()
        for below in ("Omnichannel-rollout phase 2", "Tiếp-tục-mở-rộng-toàn-chuỗi ngay"):
            svg = r10._gauge_svg(max_value=4, below=below)
            r10._check_legend(svg, 0.5, below)
            zone = re.search(r'class="gauge-zone-ok">(.*?)</text>', svg.group(0), re.S).group(1)
            lines = re.findall(r"<tspan[^>]*>([^<]*)</tspan>", zone) or [zone]
            self.assertTrue(lines[0].endswith("…"), lines)
            self.assertLessEqual(len(lines[0]), 14)

    # R11-2, S11-2: a board phone list that hides a shared figure source names it in the note.
    def test_board_phone_list_names_a_hidden_shared_source(self):
        data = _load("valid_wave1_blocks.json")
        hbar = next(b for b in _slide(data, 8)["blocks"] if b.get("kind") == "hbar")
        hbar["source"] = "Báo cáo nội bộ"
        refs = {str(it.get("ref")) for it in hbar.get("items", [])} | {hbar["target"]["ref"]}
        for f in data["numbers"]:
            if f["id"] in refs:
                f["source"] = "Kho dữ liệu POS"
        board = slide_markup(render("board-deck", data), 8)
        lst = board[board.index("vb-phone-only"):]
        self.assertIn('<th class="vb-shared-prov">Nguồn</th>', lst)
        cap = re.search(r'class="cap">(.*?)</(?:figcaption|p)>', lst, re.S).group(1)
        self.assertIn("Báo cáo nội bộ", cap)
        self.assertIn("số liệu theo: Kho dữ liệu POS", cap)
        # When the note already names the shared source, nothing is added.
        data = _load("valid_wave1_blocks.json")
        board = slide_markup(render("board-deck", data), 8)
        self.assertNotIn("số liệu theo:", board[board.index("vb-phone-only"):])

    # Low: appendix rows name the page of a gap that shows in one place; hub centre says its metric once;
    # radar ticks share a lane clear of every series edge; the unresolved hub route uses the gap ink;
    # the hbar value never straddles the target guide; SIPOC is a table.
    def test_round_six_low_findings(self):
        w1 = render("board-deck", _load("valid_wave1_blocks.json"))
        app = slide_markup(w1, "appendix") or w1["markup"][w1["markup"].index('id="slide-appendix"'):]
        self.assertIn("Chặng 3 chưa chốt điều kiện mở rộng (Trang 2)", _text(app))
        self.assertIn("Tích hợp đối tác ngoài chưa rõ API (Trang 5)", _text(app))
        w3 = render("board-deck", _load("valid_wave3_blocks.json"))
        app3 = w3["markup"][w3["markup"].index('id="slide-appendix"'):]
        self.assertIn("Mốc kiểm tra từng chặng của lộ trình 12 tuần (Trang 10)", _text(app3))
        w2 = render("board-deck", _load("valid_wave2_blocks.json"))
        core = re.search(r'<g class="vb-hub-core">.*?</g>', slide_markup(w2, 5), re.S).group(0)
        core = _text(re.sub(r"<title>.*?</title>", "", core, flags=re.S))
        self.assertEqual(core.count("2 giây"), 1)
        self.assertIn("Phân bổ đơn dưới 2 giây", core)
        # Part 1 v4 (2c): the ring values share one column on the 12 o'clock spoke, drawn over the series,
        # each on a surface backing, so a series edge passing under a value never cuts it.
        radar = slide_markup(w2, 4)
        ticks = re.findall(r'<rect x="([0-9.]+)" y="([0-9.]+)" width="([0-9.]+)" height="([0-9.]+)" class="vc-bk"(?:/>|></rect>)'
                           r'<text x="([0-9.]+)" y="([0-9.]+)" class="vc-tk vb-radar-tick" text-anchor="end">', radar)
        self.assertEqual(len(ticks), 5)
        self.assertEqual(len({t[4] for t in ticks}), 1)  # one column
        for bx, by, bw, bh, x, y in ticks:
            self.assertGreaterEqual(float(bx) + float(bw), float(x) - 0.1)  # the backing reaches the value's end
            self.assertLessEqual(float(by), float(y) - 9 + 0.1)
        self.assertGreater(radar.rindex('vb-radar-tick"'), radar.rindex('class="vb-radar-poly'))
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertRegex(html, r"\.vb-hub-line\.is-gap \{\s*stroke: var\(--gap-ink\);")
        hb = slide_markup(w1, 8)
        # Part 1 v4 (2c): each value follows its bar by 8 px and never straddles the threshold guide.
        guide = float(re.search(r'<line x1="([0-9.]+)" y1="[0-9.]+" x2="\1" y2="[0-9.]+" class="vc-tg"', hb).group(1))
        vals = re.findall(r'<text x="([0-9.]+)" y="[0-9.]+" class="vc-vk?">([^<]+)</text>', hb)
        self.assertEqual(len(vals), 3)
        for x, txt in vals:
            x0, x1 = float(x), float(x) + len(txt) * 10
            self.assertFalse(x0 - 4 < guide < x1 + 4, (x, txt, guide))
        tech = section_markup(render("tech-prd", _load("valid_wave3_blocks.json")), "sec-key-entities")
        self.assertIn("Bảng SIPOC", tech)
        self.assertNotIn("Sơ đồ SIPOC", tech)

    # Medium (w1 04/05, w2 07, w3 07 board; w3 tech 05): the decision is the title and the framework is named in
    # the appendix, never on the slide (spec 011 FR-020); the AI-fit section opens with its two drivers and says the
    # conclusion is not yet clarified.
    def test_headlines_carry_the_decision(self):
        cases = ((1, 5, "Chọn phương án B", "Option scatter"),
                 (1, 6, "Cần chỉ định người duyệt cuối ở Tài chính", "RACI"),
                 (2, 8, "Xử lý trước hai nhánh nguyên nhân", "Ishikawa Fishbone"),
                 (3, 8, "Khâu kiểm tra tồn kho phải đồng bộ dưới 5 giây", "SIPOC"))
        for wave, n, lead, framework in cases:
            deck = render("board-deck", _load(f"valid_wave{wave}_blocks.json"))
            markup = slide_markup(deck, n)
            title = re.search(r'<h2 class="slide-title">([^<]*)</h2>', markup).group(1)
            self.assertTrue(title.startswith(lead), (wave, n, title))
            self.assertNotIn('class="frameworks"', markup)
            frameworks = re.search(r'class="app-frameworks[^"]*">(.*?)</p>',
                                   slide_markup(deck, "appendix"), re.S).group(1)
            self.assertIn(framework, _text(frameworks), (wave, n))
        tech = section_markup(render("tech-prd", _load("valid_wave3_blocks.json")), "sec-ai-fit")
        body = tech[tech.index("</h2>") + 5:]
        self.assertLess(body.index("nhắc lịch tự động và ưu đãi thành viên"), body.index("Doanh thu giữ chân"))
        self.assertIn("kết luận cho từng đòn bẩy chưa làm rõ", _text(body))

    # Low (example-board-*-06, example-board-desk-*-08): a bar chart with a target puts its values in a lane
    # after the track; a decision line inside a Gantt bar leaves the bar's copy on one side of it.
    def test_example_bar_lane_and_gantt_line_clear_of_copy(self):
        data = json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))
        board = render("board-deck", data)
        bars = slide_markup(board, 7)
        # Part 1 v4 (2c): the target label sits in its own right margin past the last column, and every value
        # above a column has a surface backing, so the dashed line never crosses copy.
        svg = re.search(r'<svg [^>]*class="vc"[^>]*>(.*?)</svg>', bars, re.S).group(1)
        tl = re.search(r'<text x="([0-9.]+)"[^>]*class="vc-tl">', svg)
        self.assertIsNotNone(tl)
        values = re.findall(r'<rect [^>]*class="vc-bk"></rect><text [^>]*class="vc-vk?">', svg)
        self.assertEqual(len(values), 3)
        base = re.search(r'<line [^>]*x2="([0-9.]+)"[^>]*class="vc-base"', svg)
        self.assertGreaterEqual(float(tl.group(1)), float(base.group(1)) + 16)
        gantt = slide_markup(board, 9)
        # Spec 009 timeline v4: the copy is the task name in the left column, so no decision line crosses it;
        # each bar is empty but for its range, read by screen readers.
        self.assertRegex(gantt, r'<div class="g-bar is-emph in-emph" title="Tuần 5–12"[^>]*><span class="g-range">Tuần 5–12</span></div>')
        self.assertRegex(gantt, r'<div class="g-bar" title="Tuần 1–12"[^>]*><span class="g-range">Tuần 1–12</span></div>')
        self.assertRegex(gantt, r'<div class="g-bar in-emph" title="Tuần 1–4"[^>]*><span class="g-range">Tuần 1–4</span></div>')
        self.assertRegex(gantt, r'<div class="g-task is-emph"[^>]*>Nhắc khách ngày 30, đo tỷ lệ quay lại</div>')


@unittest.skipUnless(NODE, "node is required to run the renderers")
class ReviewRound12(unittest.TestCase):
    # N12-2, S12-2: a hidden figure source is named unless the note lists exactly that source.
    def test_hidden_source_compares_exact_values(self):
        data = _load("valid_wave1_blocks.json")
        hbar = next(b for b in _slide(data, 8)["blocks"] if b.get("kind") == "hbar")
        hbar["source"] = "Kho POS miền Bắc"
        refs = {str(it.get("ref")) for it in hbar.get("items", [])} | {hbar["target"]["ref"]}
        for f in data["numbers"]:
            if f["id"] in refs:
                f["source"] = "Kho POS"
        board = slide_markup(render("board-deck", data), 8)
        lst = board[board.index("vb-phone-only"):]
        self.assertIn('<th class="vb-shared-prov">Nguồn</th>', lst)
        cap = re.search(r'class="cap">(.*?)</(?:figcaption|p)>', lst, re.S).group(1)
        self.assertIn("Kho POS miền Bắc", cap)
        self.assertIn("số liệu theo: Kho POS", cap)

    # UI round 6 hierarchy and whitespace: a lone band visual fills the wide slide's body and its decision
    # values are set larger; the fill flexes inside the body's fixed row, so it adds no height.
    FILL_SLIDES = {1: (1, 6, 9), 2: (7, 9), 3: (8,)}

    def test_lone_band_visuals_fill_the_slide_body(self):
        for wave, slides in self.FILL_SLIDES.items():
            result = render("board-deck", _load(f"valid_wave{wave}_blocks.json"))
            for n in slides:
                self.assertIn('<div class="slide-body is-fill"><div class="hero">', slide_markup(result, n), (wave, n))
            filled = re.findall(r'id="slide-(\w+)">(?:(?!<div class="frame").)*?slide-body is-fill', result["markup"], re.S)
            self.assertEqual(sorted(filled), sorted(str(n) for n in slides), wave)
        # A legacy deck (no composition) keeps its layout; a supporting block beside the band keeps the split.
        self.assertNotIn("is-fill", render("board-deck", json.loads(EXAMPLE_DATA.read_text(encoding="utf-8")))["markup"])
        data = _load("valid_wave2_blocks.json")
        _slide(data, 7)["blocks"].append({"type": "text", "text": "Ghi chú"})
        self.assertNotIn("is-fill", slide_markup(render("board-deck", data), 7))

    def test_filled_visuals_flex_inside_the_body_and_enlarge_decision_values(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        block = css_rules_with(at_rule_css(html, "@container slide (min-width: 681px)"), ".slide-body.is-fill")
        for rule in (
            ".slide-body.is-fill { grid-template-rows: minmax(0, 1fr); align-content: stretch; align-items: stretch; }",
            ".slide-body.is-fill > .hero { display: flex; flex-direction: column; justify-content: center; "
            "gap: max(1.1cqw, 10px); min-height: 0; }",
            ".slide-body.is-fill > .hero > * { flex: 1 1 auto; min-height: 0;",
            ".slide-body.is-fill > .hero > * > .table-wrap { flex: 1 1 auto; min-height: 0; }",
            ".slide-body.is-fill .vb-pillar-num { font-size: max(3.2cqw, 28px);",
            ".slide-body.is-fill .tl-decision .fig-inline { font-family: var(--font-display); font-size: max(2.8cqw, 24px); }",
        ):
            self.assertIn(rule, block)
        # No fixed or viewport heights: the visual can only take the space the slide row already has.
        heights = re.findall(r"(?<![-\w])((?:min-|max-)?height)\s*:\s*([^;}]+)", block)
        self.assertTrue(heights)
        self.assertTrue(all(v.strip() in ("0", "100%") for _, v in heights), heights)
        # The decision values these rules enlarge are the ones in the data.
        w1 = render("board-deck", _load("valid_wave1_blocks.json"))
        # Part 1 v4 (2c): a gap cell keeps its role letter before the mark ("A", then "Chưa làm rõ").
        self.assertRegex(slide_markup(w1, 6), r'is-tone-risk"><div class="vb-hm-cell-inner"><span class="vb-hm-code">A</span><span class="tag-gap">Chưa làm rõ</span>')
        # Part 1 v4 (2c): the gate's threshold is a named value in the gate block, hatched as an estimate.
        self.assertIn('<div class="vb-gate-th"><dt>Ngưỡng đi tiếp</dt><dd><span class="fig-inline is-est" data-figure="N-w1-sg-t1">95%</span>',
                      slide_markup(w1, 9))
        w2 = render("board-deck", _load("valid_wave2_blocks.json"))
        self.assertIn('<div class="vb-pillar is-hl">', slide_markup(w2, 7))
        self.assertIn('data-figure="N-w2-ben-1">380 triệu đ', slide_markup(w2, 7))
        self.assertIn('data-figure="N-w2-rm-sla">95%', slide_markup(w2, 9))
        sipoc = slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 8)
        self.assertIn('<td class="is-req" data-label="Yêu cầu">Độ trễ dưới <span class="fig-inline is-est" '
                      'data-figure="N-w3-sp-lat">5 giây</span>', sipoc)


@unittest.skipUnless(NODE, "node is required to run the renderers")
class ReviewRound13(unittest.TestCase):
    @staticmethod
    def _hub(summary, value=2, unit="giây"):
        data = _load("valid_wave2_blocks.json")
        _fig(data, "N-w2-hub-core").update({"value": value, "unit": unit})
        next(b for b in _slide(data, 5)["blocks"] if b.get("type") == "hub")["core"]["summary"] = summary
        hub = slide_markup(render("board-deck", data), 5)
        core = re.search(r'<g class="vb-hub-core">.*?</g>', hub, re.S).group(0)
        phone = re.search(r'<div class="vb-hub-doc-core">.*?</div></div>', hub[hub.index("vb-phone-only"):], re.S).group(0)
        return core, _text(re.sub(r"<title>.*?</title>", "", core, flags=re.S)), phone

    # N14-1, S14-1 (Fio, 01/12/2026): the centre hides its value line only when the summary names the centre's
    # own figure by its token; the summary then shows the value once, on desktop and on the phone list.
    def test_hub_core_token_in_summary_says_the_value_once(self):
        core, text, phone = self._hub("Phân bổ đơn dưới {{N-w2-hub-core}}")
        self.assertNotIn("vb-hub-core-val", core)
        self.assertIn("Phân bổ đơn dưới 2 giây", text)
        self.assertEqual(text.count("2 giây"), 1)
        self.assertEqual(phone.count('data-figure="N-w2-hub-core"'), 1)
        self.assertIn('dưới <span class="fig-inline is-est" data-figure="N-w2-hub-core">2 giây</span>', phone)

    # Without the token the value line is always drawn, even when the summary repeats the number as text
    # or names another figure's token.
    def test_hub_core_value_drawn_without_its_token(self):
        for summary, value, unit, shown in (
            ("Phân bổ đơn dưới 2 giây", 2, "giây", "2 giây"),
            ("Giảm –5% chi phí", 5, "%", "5%"),
            ("Tỷ lệ đạt 35% khách", 35, "", "35"),
            ("Đồng bộ {{N-w2-hub-n1}}", 2, "giây", "2 giây"),
        ):
            core, _, phone = self._hub(summary, value, unit)
            self.assertRegex(core, r'class="vb-hub-core-val"[^>]*>' + re.escape(shown) + "<", summary)
            self.assertIn('data-figure="N-w2-hub-core">', phone, summary)

    # UI round 7, redrawn in part 1 v4 (2c): a filled SIPOC no longer stretches its rows; each row takes its
    # text's height, top-aligned, and the table keeps its own height inside the filled body.
    def test_filled_sipoc_centres_rows_without_a_closing_rule(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        block = css_rules_with(at_rule_css(html, "@container slide (min-width: 681px)"), ".slide-body.is-fill")
        self.assertIn(".slide-body.is-fill > .hero > .vb-sipoc-wrap > .table-wrap { flex: none; }", html)
        self.assertIn(".slide-body.is-fill .vb-sipoc-wrap .table-wrap > table { height: auto; }", html)
        self.assertIn("vertical-align: top;", html[html.index(".slide .vb-sipoc-table tbody td {"):][:120])
        sipoc = slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 8)
        self.assertIn('<div class="slide-body is-fill">', sipoc)
        self.assertRegex(sipoc, r"</table></div></figure></div></div><footer")
        # The fill adds no height of its own, so the slide keeps its 1280×720 frame.
        heights = re.findall(r"(?<![-\w])((?:min-|max-)?height)\s*:\s*([^;}]+)", block)
        self.assertTrue(all(v.strip() in ("0", "100%") for _, v in heights), heights)


@unittest.skipUnless(NODE, "node is required to run the renderers")
class UiReviewRound7(unittest.TestCase):
    # Medium (w3-board-*-08): both completion conditions sit in one gate, set at the same size, joined by
    # "và", with one estimate badge for the gate.
    def test_all_of_figures_form_one_gate(self):
        data = _load("valid_wave3_blocks.json")
        for ref in ("N-w3-bl-1t", "N-w3-bk-must"):
            _fig(data, ref)["estimate"] = True
        slide = slide_markup(render("board-deck", data), 9)
        gate = re.search(r'<div class="nums nums-all">.*?(?=</div></div><footer)', slide, re.S).group(0)
        self.assertNotIn("num-hero", slide)
        self.assertRegex(gate, r'class="nums-cond-value is-est" data-figure="N-w3-bl-1t">94%</span>.*?'
                               r'<span class="nums-and">và</span>.*?'
                               r'class="nums-cond-value is-est" data-figure="N-w3-bk-must">250')
        # Spec 009 FR-006: the gate's estimates are underlined in place, and the footer carries the key once.
        self.assertEqual(slide.count('class="est-key"'), 1)
        self.assertNotIn("badge-est", gate)
        # Without the form the first figure stays the hero number.
        del next(b for b in _slide(data, 9)["blocks"] if b.get("type") == "figures")["form"]
        self.assertIn("num-hero", slide_markup(render("board-deck", data), 9))

    # Medium (w2-board-desk-*-08): the week-8 decision is a two-line callout; each metric keeps its threshold
    # (a no-break space after the operator, no wrap inside a line on the wide slide).
    def test_timeline_decision_lines_keep_metric_and_threshold(self):
        tl = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 9)
        lines = re.findall(r'<span class="tl-dec-line">(.*?)</span>(?=<span class="tl-dec-line">|</span>)', tl, re.S)
        self.assertEqual(len(lines), 2, lines)
        self.assertIn('Tuần 8 đạt SLA ≥ <span class="fig-inline" data-figure="N-w2-rm-sla">95%', lines[0])
        self.assertIn('và sai lệch tồn kho ≤ <span class="fig-inline" data-figure="N-w2-rm-var">2%', lines[1])
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        # N15-2: a line wraps inside the callout; only the figure stays whole (see ReviewRound15).
        self.assertIn(".slide-body.is-fill .tl-decision .fig-inline { white-space: nowrap; }", html)
        self.assertIn("background: var(--accent-soft); border-radius: var(--r-card); width: max-content;", html)

    # Medium (w1-board-desk-*-{00,08}, w2-board-desk-*-06): stage, gate and pillar cards keep their content
    # height on a filled slide; the w1 gate card outranks the stages' own figures.
    def test_filled_cards_are_content_sized_and_the_gate_leads(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        block = css_rules_with(at_rule_css(html, "@container slide (min-width: 681px)"), ".slide-body.is-fill")
        self.assertNotRegex(block, r"(?:vb-flow-chevron|vb-flow-stagegate|vb-pillars)[^{}]*\{\s*flex: 1 1 auto")
        # Part 1 v4 (2c): the gate is an ink diamond on the rail with its block beneath, not a tinted card.
        self.assertNotIn(".vb-sg-gate { background", html)
        w1 = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 9)
        self.assertIn('<i class="vb-gate-diamond"></i>', w1)
        self.assertIn('<div class="slide-body is-fill">', w1)
        self.assertIn('data-figure="N-w1-sg-t1">95%', w1)

    # Medium (w2-board-phone-*-03, w3-board-phone-light-02): radar and slope records share their column
    # headings and align their numbers under them; a number keeps its unit and a heading keeps "12 tuần" whole.
    def test_phone_comparisons_share_column_headings(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        for rule in (
            ".vb-phone-only:is(.vb-radar-doc, .vb-slope-doc) thead { position: static; width: auto; height: auto; "
            "overflow: visible; clip-path: none; display: block; }",
            ".vb-phone-only.vb-slope-doc thead th, .vb-phone-only.vb-slope-doc td.num-cell { width: 33.333%; }",
            ".vb-phone-only:is(.vb-radar-doc, .vb-slope-doc) td.num-cell::before { display: none; }",
            ".vb-phone-only:is(.vb-radar-doc, .vb-slope-doc) .fig-inline { white-space: nowrap; }",
        ):
            self.assertIn(rule, html)
        slope = slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 3)
        lst = slope[slope.index("vb-phone-only"):]
        self.assertIn("<th>Dự kiến sau 12 tuần<span", lst)
        self.assertNotIn("<th>Dự kiến sau 12 tuần<", lst)  # plain space: the heading could split there

    # Medium (w3-board-*-04): each value-chain figure shows the name of its measure, on the board and tech.
    def test_value_chain_figures_name_their_measure(self):
        data = _load("valid_wave3_blocks.json")
        board = slide_markup(render("board-deck", data), 5)
        for measure, ref, value in (("Tồn kho khớp", "N-w3-vc-p1", "98%"), ("Đóng góp biên", "N-w3-vc-p2", "140"),
                                    ("Thời gian giao", "N-w3-vc-p3", "2,4"), ("Đóng góp biên", "N-w3-vc-p4", "190")):
            # Spec 009 FR-006: an unreviewed estimate is hatched in place (class is-est); part 1 v4 (2c) puts the
            # measure on its own line above the value.
            self.assertRegex(board, re.escape('<p class="vb-vc-step-measure">%s</p><p class="vb-vc-step-val">'
                                              '<span class="fig-inline' % measure) +
                             r'(?: is-est)?' + re.escape('" data-figure="%s">%s' % (ref, value)))
        tech = render("tech-prd", data)["markup"]
        self.assertIn('<td class="num-cell" data-label="Chỉ số">Tồn kho khớp: <span class="fig-inline" data-figure="N-w3-vc-p1">98%', tech)
        # Without a measure the figure stands alone, as before.
        for it in next(b for b in _slide(data, 5)["blocks"] if b.get("form") == "value-chain")["primary"]:
            it.pop("measure", None)
        self.assertNotIn("vb-vc-step-measure", slide_markup(render("board-deck", data), 5))

    # Part 1 v4 (2c): the Four Forces board reads in the standard order (present above, new way below; left pushes
    # to the new way, right holds the old), every item shows, the gap item keeps its gap mark, each figure keeps
    # its value and unit, and the estimate is hatched in place.
    def test_forces_board_reads_in_the_standard_order(self):
        data = _load("valid_wave2_blocks.json")
        board = slide_markup(render("board-deck", data), 6)
        self.assertEqual(re.findall(r'<p class="vb-forces-qh">([^<]+)</p>', board),
                         ["Bất cập hiện tại", "Thói quen hiện tại", "Sức hút của cách mới", "Lo ngại về cách mới"])
        block = next(b for b in _slide(data, 6)["blocks"] if b.get("form") == "forces")
        text = _text(board)
        for key in ("push", "pull", "anxiety", "habit"):
            for it in block[key]:
                words = it if isinstance(it, str) else it["text"]
                self.assertIn(words, text)
        self.assertIn("35 phút/ngày", text)
        self.assertIn("40 đơn/giờ", text)
        self.assertRegex(board, r'<span class="fig-inline is-est" data-figure="N-w2-frc-anx">')
        if any(isinstance(it, dict) and it.get("gap") for it in block["habit"]):
            self.assertIn('class="tag-gap"', board)


class UiReviewRound8(unittest.TestCase):
    # Medium (w2-tech-phone-light-06, w3-tech-phone-*-06): the tech phone radar and slope records share their
    # column headings like the board phone view; numbers align under them, keep their units, badges sit below.
    def test_tech_phone_comparisons_share_column_headings(self):
        html = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        block = html[html.index("@container section (max-width: 560px)"):]
        for rule in (
            ":is(.vb-radar-doc, .vb-slope-doc) thead { position: static; width: auto; height: auto; overflow: visible; "
            "clip-path: none; display: block; }",
            ".vb-slope-doc thead th, .vb-slope-doc td.num-cell { width: 33.333%; }",
            ":is(.vb-radar-doc, .vb-slope-doc) td.num-cell::before { display: none; }",
            # 008 follow-ups: a long slope value wraps in its column instead of running into the next one.
            ".vb-radar-doc .fig-inline { white-space: nowrap; }",
            ".vb-slope-doc td.num-cell { overflow-wrap: anywhere; }",
            ":is(.vb-radar-doc, .vb-slope-doc) td.num-cell .badge-est { max-width: 100%; white-space: normal; }",
        ):
            self.assertIn(rule, block)
        self.assertNotIn(".vb-slope-doc td.num-cell { white-space: nowrap; }", block)
        # The headings the CSS shows are the number columns, in order.
        slope = section_markup(render("tech-prd", _load("valid_wave3_blocks.json")), "sec-non-functional")
        # Read the heading text as written: `_text` would pad each tag with a space and fold the no-break space.
        heads = [re.sub(r"<[^>]+>", "", h) for h in re.findall(r"<th[^>]*>(.*?)</th>", slope[slope.index("vb-slope-doc"):])]
        self.assertEqual(heads[1:4], ["Trước triển khai; 2026-Q3", "Dự kiến sau 12\u00a0tuần; 2026-Q4", "Thay đổi"])
        self.assertIn('<span class="vb-th-period">2026-Q4</span>', slope)  # the period is one unbroken unit
        radar = section_markup(render("tech-prd", _load("valid_wave2_blocks.json")), "sec-non-functional")
        heads = [re.sub(r"<[^>]+>", "", h) for h in re.findall(r"<th[^>]*>(.*?)</th>", radar[radar.index("vb-radar-doc"):])]
        self.assertEqual(heads[1:3], ["Hiện trạng; 2026-Q4", "Phương án mục tiêu; 2027-Q1"])

    # Medium (w1-board-desk-*-{00,08}, w2-board-desk-*-06): the content-height stage, gate and pillar group is
    # centred vertically in the filled body instead of leaving the empty band below it.
    def test_filled_card_groups_centre_in_the_body(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        block = css_rules_with(at_rule_css(html, "@container slide (min-width: 681px)"), ".slide-body.is-fill")
        self.assertIn(".slide-body.is-fill > .hero > *:has(> :is(.vb-flow-chevron, .vb-flow-stagegate, .vb-pillars)) "
                      "{ justify-content: center; }", block)
        # The group the rule targets is the filled hero's direct child on every flagged slide.
        # Part 1 v4 (2c): the chevron band reads from its block head instead (vc-h, vc-u), not centred.
        chevron = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 1)
        self.assertRegex(chevron, r'<div class="hero"><figure class="vc-fig vb-flow-wrap"><p class="vc-h">[^<]*</p>'
                                  r'<p class="vc-u">[^<]*</p><ol class="vb-flow-chevron"')
        # So does the stage-gate rail (2c).
        gate = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 9)
        self.assertRegex(gate, r'<div class="hero"><figure class="vc-fig vb-flow-wrap vb-sg-wrap"><p class="vc-h">[^<]*</p>'
                               r'(?:<p class="vc-u">[^<]*</p>)?<div class="vb-flow-stagegate"')
        self.assertIn(".slide-body.is-fill > .hero > .vb-flow-wrap:has(> .vb-flow-stagegate) { justify-content: flex-start; gap: 0; }", html)
        for name, n, group in (("valid_wave2_blocks.json", 7, "vb-pillars"),):
            slide = slide_markup(render("board-deck", _load(name)), n)
            self.assertRegex(slide, r'<div class="slide-body is-fill"><div class="hero"><figure class="[^"]+">'
                                    r'<div class="chart-title">[^<]*</div><(?:div|ol) class="%s"' % group)

    # Medium ({example,w3}-tech-phone-*-09, {w1,w2}-tech-phone-light-09): adjacent register entries group by
    # shared source even when period or kind differs; the differing period or kind stays on each row.
    def test_figures_register_groups_by_source_and_keeps_differences(self):
        data = _load("valid_wave3_blocks.json")
        sec = section_markup(render("tech-prd", data), "sec-figures")
        body = next(b for b in re.findall(r'<tbody(?: class="[^"]*")?>(.*?)</tbody>', sec, re.S)
                    if "N-w3-sl-1a" in b)
        ids = re.findall(r'<td class="item-id"[^>]*>([^<]*)</td>', body)
        figs = {f["id"]: f for f in data["numbers"]}
        self.assertGreater(len(ids), 1)
        self.assertEqual({figs[i]["source"] for i in ids}, {"Báo cáo thử nghiệm vận hành"})
        self.assertGreater(len({figs[i]["period"] for i in ids}), 1)  # the case round 7 left split
        self.assertIn('<tbody class="fig-group">' + body, sec)
        for i in ids:  # each row keeps its own period, unhidden, before its value and code
            row = re.search(r'<tr><td[^>]*>([^<]*)</td><td class="num-cell"[^>]*>(?:(?!</tr>).)*?<td class="item-id"[^>]*>%s</td>' % re.escape(i), body, re.S)
            self.assertIsNotNone(row, i)
            self.assertEqual(row.group(1), figs[i]["period"])
        grp = _text(re.search(r'<tr class="fig-grp">(.*?)</tr>', body, re.S).group(1))
        self.assertIn("Báo cáo thử nghiệm vận hành", grp)
        self.assertNotIn("Kỳ:", grp)


    # Medium (w3-tech-{desk-light,phone-light,phone-dark}-{04,06}): KPI and slope series name their period in
    # place, from each figure's own period, so 89% (2026-Q4) and the 76% baseline (2026-Q3) read without the register.
    def test_tech_series_values_name_their_period(self):
        data = _load("valid_wave3_blocks.json")
        tech = render("tech-prd", data)
        kpi = section_markup(tech, "sec-success-criteria")
        self.assertIn('data-figure="N-w3-bl-1a">89%</span><span class="vb-val-period">2026-Q4</span>', kpi)
        self.assertIn('data-figure="N-w3-bl-1t">94%</span><span class="vb-val-period">2027-Q1</span>'
                      '<span class="badge-est">', kpi)
        slope = section_markup(tech, "sec-non-functional")
        self.assertIn('<th>Trước triển khai<span class="vb-th-sep">; </span><span class="vb-th-period">2026-Q3</span></th>', slope)
        self.assertNotIn("vb-val-period", slope)  # said once in the heading when the series shares it
        # When a series' periods differ, each value names its own instead.
        _fig(data, "N-w3-sl-2a")["period"] = "2026-Q2"
        slope = section_markup(render("tech-prd", data), "sec-non-functional")
        self.assertIn("<th>Tr\u01b0\u1edbc tri\u1ec3n khai</th>", slope)
        self.assertIn('data-figure="N-w3-sl-2a">24%</span><span class="vb-val-period">2026-Q2</span>', slope)
        self.assertIn('data-figure="N-w3-sl-1a">76%</span><span class="vb-val-period">2026-Q3</span>', slope)
        # Fix round 16 (item 3): the board names periods too: the bullet values each beside the value, the slope
        # once per column heading when its series shares one (never repeated per value).
        board = render("board-deck", _load("valid_wave3_blocks.json"))["markup"]
        self.assertIn('data-figure="N-w3-bl-1a">89%</span><span class="vb-val-period">2026-Q4</span>', board)
        self.assertIn('data-figure="N-w3-bl-1t">94%</span><span class="vb-val-period">2027-Q1</span>', board)
        bslope = next(s for s in re.findall(r'<section class="slide[^"]*".*?</section>', board, re.S) if "vb-slope" in s)
        self.assertIn('<span class="vb-th-period">2026-Q3</span>', bslope)
        self.assertNotIn("vb-val-period", bslope)
        html = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        self.assertIn(".vb-val-period { margin-left: 0.4em; font-size: var(--fs-small); font-weight: 400; "
                      "color: var(--quiet); white-space: nowrap; }", html)


    # Medium (w1-board-phone-light-{01,02,04,06,07}, w3-board-phone-light-06): where the card list follows a small
    # plot on a phone, the plot keeps names and marks and the cards give the values; the scatter's quadrant key
    # is not repeated under the plot that names its quadrants.
    def test_phone_plots_leave_values_to_the_cards(self):
        # UI round 9 widened the round-8 rule to every plot text; see UiReviewRound9 for the size floor.
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".vb-phone-pair:has(> .vb-phone-only.is-extra) svg text { display: none; }", html)
        # Every value the rule hides on the plot is in the card list that follows it.
        board = render("board-deck", _load("valid_wave1_blocks.json"))
        for n, plot_cls in ((2, "vb-chart-val"), (3, "vc-v vb-funnel-v"), (7, "vc-v vb-range-num")):
            slide = slide_markup(board, n)
            pair = slide[slide.index('<div class="vb-phone-pair">'):]
            cards = _text(pair[pair.index("vb-phone-only is-extra"):])
            vals = re.findall(r'<text[^>]*class="%s[^"]*"[^>]*>([^<]+)</text>' % plot_cls, pair)
            self.assertTrue(vals, (n, plot_cls))
            for v in vals:
                self.assertIn(v.strip().lstrip("+"), cards, (n, v))
        scatter = slide_markup(board, 5)
        self.assertEqual(len(re.findall(r'class="vc-nt vb-scatter-qlabel"', scatter)), 4)  # the plot names all four
        self.assertIn('class="muted vb-scatter-quads is-key"', scatter[scatter.index("vb-phone-only is-extra"):])


    # LOW (example-board-desk-*-09, w1-board-phone-light-09, w2-board-phone-*-09): each appendix "Trang N" cue
    # stays one unit; its word and number never break apart.
    def test_appendix_page_cue_does_not_wrap(self):
        board = render("board-deck", _load("valid_wave1_blocks.json"))["markup"]
        rows = re.findall(r'<li class="gap-row"><span class="tag-gap">(.*?)</span>', board)
        self.assertTrue(rows)
        self.assertTrue(any("Trang\u00a0" in r for r in rows))
        self.assertFalse(any(re.search(r"Trang \d", r) for r in rows), rows)


    # LOW (example-board-desk-dark-{00,02}, w2-board-*-dark-08, w3-board-desk-dark-01): tree branches and the
    # timeline rail use the quiet ink in the dark theme; a highlighted branch keeps its accent.
    def test_dark_connectors_use_the_quiet_ink(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        dark = at_rule_css(html, "@media screen and (prefers-color-scheme: dark)")
        for rule in (".tree-root::after, .tree-node::before { border-left-color: var(--quiet); }",
                     ".tree-node::after { border-top-color: var(--quiet); }",
                     ".slide .tl::before { background: var(--quiet); }"):
            self.assertIn(rule, dark)
        # The accent branch outranks the dark rule (more specific selector).
        self.assertIn(".tree-node.is-hl::before { border-left-color: var(--accent); }", html)

    # LOW (w2-tech-phone-light-01): on a phone the Four Forces put Push and Pull under the driving heading, then
    # Anxiety and Habit under the restraining one.
    def test_tech_phone_four_forces_group_by_direction(self):
        html = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        phone = html[html.index("@container section (max-width: 560px)"):]
        for rule in (".vb-forces-doc tbody tr { display: contents; }",
                     ".vb-forces-doc tbody td:first-child { order: 1; }",
                     ".vb-forces-doc tbody tr:not(:first-child) td::before { display: none; }"):
            self.assertIn(rule, phone)
        sec = section_markup(render("tech-prd", _load("valid_wave2_blocks.json")), "sec-user-stories")
        rows = re.findall(r"<tr>(.*?)</tr>", sec[sec.index("<tbody>"):], re.S)
        self.assertEqual(len(rows), 2)
        subs = [re.findall(r'<div class="vb-forces-doc-sub">([^<]*)</div>', r) for r in rows]
        # First cells (order 1) are Push then Pull; last cells (order 2) are Anxiety then Habit.
        self.assertEqual([x[0] for x in subs], ["B\u1ea5t c\u1eadp hi\u1ec7n t\u1ea1i (Push)", "S\u1ee9c h\u00fat gi\u1ea3i ph\u00e1p m\u1edbi (Pull)"])
        self.assertTrue(subs[0][1].endswith("(Anxiety)") and subs[1][1].endswith("(Habit)"))


    # LOW (w2-board-{desk,phone}-*-03), reworked for part 1 v4 (2c): the scale reads on the 12 o'clock spoke, one
    # value per ring, each level with its ring's vertex on that spoke and just left of it; no lane, no guides.
    def test_radar_ticks_sit_in_a_lane_outside_the_plot(self):
        board = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 4)
        cx = float(re.search(r'<line x1="([0-9.]+)" y1="[0-9.]+" x2="[0-9.]+" y2="[0-9.]+" class="vb-radar-spoke"', board).group(1))
        rings = re.findall(r'<polygon points="([^"]+)" class="vb-radar-ring', board)
        tops = sorted(float(r.split()[0].split(",")[1]) for r in rings)
        ticks = re.findall(r'<text x="([0-9.]+)" y="([0-9.]+)" class="vc-tk vb-radar-tick" text-anchor="end">([^<]+)</text>', board)
        self.assertEqual([t[2] for t in ticks], ["1", "2", "3", "4", "5"])
        for (x, y, _), top in zip(ticks, sorted(tops, reverse=True)):
            self.assertAlmostEqual(float(y), top + 4, places=1)
            self.assertLess(float(x), cx)
        self.assertNotIn("vb-radar-tick-guide", board)
        self.assertGreater(board.rindex('vb-radar-tick"'), board.rindex('class="vb-radar-poly'))


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class UiReviewRound9(unittest.TestCase):
    """UI review round 9 (board, r13) and tech round 8."""

    # Medium regression (w1-board-phone-light-{01,02,04,06,07}, w3-board-phone-light-{02,06}, w2-board-phone-*-03):
    # a slide plot shrinks to the phone width, so no SVG text it shows there may land under 12 css px. A plot whose
    # cards follow it hides its text on a phone; a plot a list replaces is hidden; any other must meet the floor.
    def test_phone_plots_show_no_text_under_12px(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        phone = html[html.index("@container slide (max-width: 680px) {"):]
        self.assertIn(".vb-phone-pair:has(> .vb-phone-only.is-extra) svg text { display: none; }", phone)
        self.assertRegex(html, r"\.vb-phone-only \{ display: block; \}\n[ \t]*\.vb-wide-only \{ display: none; \}")
        width = 390 - 2 * 20  # the phone slide's body at 390 css px, generously wide
        seen = 0
        for name in ("valid_wave1_blocks.json", "valid_wave2_blocks.json", "valid_wave3_blocks.json"):
            markup = render("board-deck", _load(name))["markup"]
            for frame in re.split(r'(?=<div class="frame" id="slide-)', markup):
                for sv in re.finditer(r'<svg[^>]*viewBox="0 0 ([0-9.]+) [0-9.]+"[^>]*>', frame):
                    svg = frame[sv.start():frame.index("</svg>", sv.start())]
                    if "<text" not in svg:
                        continue
                    seen += 1
                    before = frame[:sv.start()]
                    fig = before[before.rfind("<figure"):]
                    fig = fig[:fig.index(">") + 1]
                    pair = before.rfind('<div class="vb-phone-pair">')
                    if "vb-wide-only" in fig:
                        continue
                    if pair >= 0 and re.search(r'class="[^"]*vb-phone-only is-extra', frame[sv.start():]):
                        continue
                    sizes = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', svg)]
                    self.assertGreaterEqual(min(sizes) * width / float(sv.group(1)), 12, (name, fig))
        self.assertGreaterEqual(seen, 10)
        # With the plot's text gone on a phone, the cards name what it named: scatter bounds and quadrants show,
        # and the radar's scale is said once, in the block's unit line (part 1 v4, 2c).
        self.assertNotIn(".vb-scatter-scale { display: none; }", html)
        self.assertNotIn(".vb-scatter-quads { display: none; }", html)
        self.assertIn(".vb-phone-pair > .vb-phone-only.is-extra.vb-radar-doc .vb-radar-scale.is-chip-dup { display: none; }", phone)
        radar = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 4)
        self.assertIn('<p class="vc-u">Thang 5 điểm</p>', radar)

    # Medium (w3-board-phone-light-02): the slope cards read in the plot's order (highest start value first).
    def test_phone_slope_cards_follow_the_plot_order(self):
        data = _load("valid_wave3_blocks.json")
        slide = slide_markup(render("board-deck", data), 3)
        lst = slide[slide.index("vb-phone-only is-extra"):]
        order = re.findall(r'data-figure="(N-w3-sl-\da)"', lst)
        figs = {f["id"]: f["value"] for f in data["numbers"]}
        self.assertEqual(order, sorted(order, key=lambda i: -figs[i]))
        self.assertNotEqual(order, ["N-w3-sl-1a", "N-w3-sl-2a", "N-w3-sl-3a"])  # the data order it replaced
        # The tech page keeps the data order.
        tech = section_markup(render("tech-prd", data), "sec-non-functional")
        self.assertEqual(re.findall(r'data-figure="(N-w3-sl-\da)"', tech), ["N-w3-sl-1a", "N-w3-sl-2a", "N-w3-sl-3a"])

    # Medium (w3-board-*-{02,06}, w2-tech-{desk,phone}-light-06, w3-tech-phone-*-06): each value or series names
    # its own period from the figure: the board slope's columns, the bullet cards' actual and target, the radar's
    # series headings; a heading's period is a unit of its own on a narrow screen.
    def test_values_and_series_name_their_period(self):
        board = render("board-deck", _load("valid_wave3_blocks.json"))
        slope = slide_markup(board, 3)
        svg = re.search(r'<svg[^>]*vb-slope-svg.*?</svg>', slope, re.S).group(0)
        self.assertIn('<p class="vc-u">Phần trăm; trước triển khai 2026-Q3, dự kiến 2026-Q4; ', slope)
        bullet = slide_markup(board, 7)
        lst = bullet[bullet.index("vb-phone-only is-extra"):]
        self.assertIn('data-figure="N-w3-bl-1a">89%</span><span class="vb-val-period">2026-Q4</span>', lst)
        self.assertIn('data-figure="N-w3-bl-1t">94%</span><span class="vb-val-period">2027-Q1</span>', lst)
        radar = section_markup(render("tech-prd", _load("valid_wave2_blocks.json")), "sec-non-functional")
        self.assertIn('Hiện trạng<span class="vb-th-sep">; </span><span class="vb-th-period">2026-Q4</span></th>', radar)
        for view, block in (("tech-prd", "@container section (max-width: 560px)"),
                            ("board-deck", "@container slide (max-width: 680px)")):
            html = (build_templates.OUT_DIR / f"{view}.html").read_text(encoding="utf-8")
            css = html[html.index(block):]
            self.assertRegex(css, r"thead \.vb-th-sep \{ display: none; \}")
            self.assertRegex(css, r"thead \.vb-th-period \{ display: block; white-space: nowrap;")
        tech = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        self.assertIn(".vb-slope-doc td.num-cell .badge-est { max-width: none; white-space: nowrap; }", tech)

    # Medium (*-tech-phone-*-09), carried into the stage 3 ledger: each group opens with one row naming what its
    # figures share, so a reader meets the provenance before the rows it covers.
    def test_figures_register_names_group_provenance_first(self):
        for name in ("valid_wave1_blocks.json", "valid_wave3_blocks.json"):
            sec = section_markup(render("tech-prd", _load(name)), "sec-figures")
            groups = re.findall(r'<tbody class="fig-group">(.*?)</tbody>', sec, re.S)
            self.assertTrue(groups, name)
            for body in groups:
                rows = re.findall(r"<tr[^>]*>", body)
                self.assertEqual(rows[0], '<tr class="fig-grp">', (name, body[:120]))
                self.assertEqual(rows.count('<tr class="fig-grp">'), 1)

    # Medium (w1-board-desk-*-{01,04}): a plot alone across the body draws to its width, so the waterfall and
    # scatter fill the 16:9 body and their labels render larger; a plot beside a side column keeps its frame.
    def test_lone_hero_plots_span_the_body(self):
        board = render("board-deck", _load("valid_wave1_blocks.json"))
        # Part 1 v4 (2c): the plot is drawn in design px at the body's width (1152 of the 1280 slide).
        self.assertRegex(slide_markup(board, 2), r'viewBox="0 0 1152 [0-9]+" class="vc vb-wf-svg"')
        # The scatter with two items gives columns 9-12 to their values, so its plot takes columns 1-7.
        self.assertIn('viewBox="0 0 704 280" class="vc vb-scatter-svg"', slide_markup(board, 5))
        self.assertIn('class="vc-fig vb-scatter-wrap has-side"', slide_markup(board, 5))
        bars = re.findall(r'<(?:rect|path)[^>]*?width="([0-9.]+)"[^>]*class="vb-wf-bar|class="vb-wf-bar[^"]*" width="([0-9.]+)"', slide_markup(board, 2))
        self.assertTrue(bars and all(float(a or c) > 54 for a, c in bars), bars)
        # At the 26cqw height cap (333 px at 1280), the frame is about as wide as the 1,150 px body.
        self.assertGreater(333 * 1000 / 320, 1000)
        data = _load("valid_wave1_blocks.json")
        _slide(data, 2)["blocks"].append({"type": "callout", "text": "Ghi chú bên cạnh"})
        self.assertRegex(slide_markup(render("board-deck", data), 2), r'viewBox="0 0 704 [0-9]+" class="vc vb-wf-svg"')

    # Medium (w1-board-phone-light-08), redrawn in part 1 v4 (2c): on a phone the stages stack in reading order
    # (stage, its bar, its gate), the rail's diamond and lead go, and the gate keeps its threshold.
    def test_phone_gate_keeps_its_fill_and_large_threshold(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        phone = at_rule_css(html, "@container slide (max-width: 680px)")
        for rule in (".slide .vb-flow-stagegate { display: block; }", ".slide .vb-gate-diamond { display: none; }"):
            self.assertIn(rule, phone)
        slide = slide_markup(render("board-deck", _load("valid_wave1_blocks.json")), 9)
        order = [slide.index(c) for c in ('class="vb-sg-stage', 'class="vb-sg-bar', 'class="vb-sg-gate', 'class="vb-gate-th"')]
        self.assertEqual(order, sorted(order))

    # Medium (w1 06/07, w2 03/05/06/08, w3 01/02): the title states the slide's result; the topic moves to the
    # subtitle. Every title fact is already in the slide's own data (the old subtitle or its blocks).
    def test_board_titles_lead_with_the_result(self):
        for name, n, title in (
                ("valid_wave1_blocks.json", 7, "Ngay cả kịch bản xấu vẫn hoàn vốn dưới 11 tháng"),
                ("valid_wave1_blocks.json", 8, "Lỗi đồng bộ tồn kho chiếm tỷ trọng lớn nhất"),
                ("valid_wave2_blocks.json", 4, "Giải pháp mới nâng tốc độ đồng bộ lên 4,6/5"),
                ("valid_wave2_blocks.json", 6, "Cần xóa bỏ lo ngại sai số đếm tay"),
                ("valid_wave2_blocks.json", 7, "Tiết kiệm vận chuyển chéo đóng góp 60%"),
                ("valid_wave2_blocks.json", 9, "Lên 15 cửa hàng chỉ khi tuần 8 đạt cả SLA"),
                ("valid_wave3_blocks.json", 2, "Nhắc lịch tự động và ưu đãi thành viên là hai đòn bẩy"),
                ("valid_wave3_blocks.json", 3, "Tỷ lệ giao đúng hẹn dự kiến tăng 18 điểm phần trăm")):
            s = _slide(_load(name), n)
            self.assertTrue(s["title"].startswith(title), (name, n, s["title"]))
            self.assertNotRegex(s["title"], r"^(So sánh|Phân tích|Xếp hạng|Độ nhạy|Lộ trình|Cây|Các chỉ số|Ba trụ)")

    # LOW (w2-board-desk-*-07, w3-board-phone-light-08, w3-board-desk-dark-01, w2-tech-phone-light-01): a number
    # keeps its unit in a wrapped SVG label and a gap badge; the dark driver-tree rail uses the quiet ink; each
    # tech phone Four Forces direction is one container.
    def test_units_rails_and_force_containers(self):
        fish = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 8)
        svg = re.search(r'<svg[^>]*vb-fishbone-svg.*?</svg>', fish, re.S).group(0)
        lines = re.findall(r"<tspan[^>]*>([^<]*)</tspan>", svg) + re.findall(r'<text[^>]*>([^<]+)</text>', svg)
        self.assertTrue(any("30 phút" in l for l in lines), lines)
        self.assertFalse(any(l.rstrip().endswith(" 30") or l.strip().startswith("phút") for l in lines), lines)
        road = slide_markup(render("board-deck", _load("valid_wave3_blocks.json")), 9)
        self.assertIn("lộ trình 12 tuần", road)
        self.assertNotIn("lộ trình 12 tuần", road)
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        dark = at_rule_css(html, "@media screen and (prefers-color-scheme: dark)")
        self.assertIn(".vb-tree-sub { border-left-color: var(--quiet); }", dark)
        tech = (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")
        phone = tech[tech.index("@container section (max-width: 560px)"):]
        for rule in (".vb-forces-doc tbody { gap: 0; }",
                     ".vb-forces-doc tbody tr:first-child td { border-top: 1px solid var(--rule); border-radius: var(--r-md) var(--r-md) 0 0; }",
                     ".vb-forces-doc tbody tr:last-child td { border-bottom: 1px solid var(--rule); border-radius: 0 0 var(--r-md) var(--r-md); }",
                     ".vb-forces-doc tbody tr:last-child td:first-child { margin-bottom: 0.6em; }",
                     ".vb-forces-doc > .block-title { text-wrap: balance; }"):
            self.assertIn(rule, phone)

    # Medium (w1-board-desk-*-{06,07}): two charts side by side start at the top of their columns, so their
    # headings share one baseline; the pair, not each column, is centred in the body.
    def test_side_by_side_charts_share_a_top_line(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        sel = ".slide-body.split:has(> .hero figure.chart):has(> .aside figure.chart)"
        self.assertIn(sel + " { align-items: start; }", html)
        self.assertIn(sel + " > :is(.hero, .aside) { align-content: start; }", html)
        # Spec 009 frame: the body starts at the content line (304 of 720), so the pair starts there.
        self.assertIn(".slide-body { display: grid; gap: max(4.4cqw, 18px); align-content: start;", html)
        board = render("board-deck", _load("valid_wave1_blocks.json"))
        for n in (7, 8):
            body = slide_markup(board, n)
            body = body[body.index('<div class="slide-body split">'):]
            aside = body.index('<div class="aside">')
            self.assertIn('<figure class="chart', body[:aside], n)
            self.assertIn('<figure class="chart', body[aside:], n)


@unittest.skipUnless(NODE, "node is required to run the renderers")
class ReviewRound15(unittest.TestCase):
    # N15-1, S15-1: the token is necessary, not sufficient (Fio, 01/12/2026). When the summary's two kept lines
    # cut before the centre's value, the value line is drawn; a short summary still says the value once.
    def test_hub_core_value_drawn_when_the_wrap_cuts_its_token(self):
        long_sum = "Phân bổ đơn tự động cho cửa hàng gần nhất với khách trong thời gian dưới {{N-w2-hub-core}}"
        core, text, _ = ReviewRound13._hub(long_sum)
        self.assertIn("…", text)
        self.assertRegex(core, r'class="vb-hub-core-val"[^>]*>2 giây<')
        core, text, _ = ReviewRound13._hub("Phân bổ đơn dưới {{N-w2-hub-core}}")
        self.assertNotIn("vb-hub-core-val", core)
        self.assertEqual(text.count("2 giây"), 1)

    # N15-2: a long decision written on one line (no "\n") wraps inside its callout instead of overflowing the
    # slide: no rule keeps a decision line unbroken, the callout is capped at its column, and the figure stays whole.
    def test_long_one_line_decision_wraps_inside_the_callout(self):
        data = _load("valid_wave2_blocks.json")
        tl = next(b for b in _slide(data, 9)["blocks"] if b.get("type") == "timeline")
        item = next(i for i in tl["items"] if i.get("decision"))
        item["decision"] = ("Tuần 8 chỉ mở rộng khi đạt SLA ≥ {{N-w2-rm-sla}} trong ba tuần liên tiếp ở mọi cửa hàng "
                            "thí điểm và sai lệch tồn kho ≤ {{N-w2-rm-var}}")
        slide = slide_markup(render("board-deck", data), 9)
        lines = re.findall(r'<span class="tl-dec-line">', slide)
        self.assertEqual(len(lines), 1)
        self.assertIn('SLA ≥\u00a0<span class="fig-inline" data-figure="N-w2-rm-sla">95%', slide)
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        css = re.sub(r"/\*.*?\*/", "", html, flags=re.S)
        self.assertIsNone(re.search(r"\.tl-dec-line[^{}]*\{[^}]*white-space:\s*nowrap", css))
        self.assertIsNone(re.search(r"\.tl-decision\s*\{[^}]*white-space:\s*nowrap", css))
        self.assertRegex(css, r"\.slide-body\.is-fill \.tl-item\.is-decision \.tl-decision \{[^}]*max-width: 100%;")
        self.assertIn(".slide-body.is-fill .tl-decision .fig-inline { white-space: nowrap; }", css)

    # N15-3: a period already said in a column heading or beside a value is not repeated in a period column or
    # a provenance line; a period said nowhere else stays.
    def test_tech_slope_and_bullet_say_each_period_once(self):
        data = _load("valid_wave3_blocks.json")
        tech = render("tech-prd", data)
        slope = section_markup(tech, "sec-non-functional")
        slope = slope[slope.index("vb-slope-doc"):]
        slope = slope[:slope.index("</table>")]
        heads = [re.sub(r"<[^>]+>", "", h) for h in re.findall(r"<th[^>]*>(.*?)</th>", slope)]
        self.assertNotIn("Kỳ", heads)
        self.assertNotIn('data-label="Kỳ"', slope)
        kpi = section_markup(tech, "sec-success-criteria")
        provs = [_text(p) for p in re.findall(r'<tr class="vb-row-prov[^"]*">(.*?)</tr>', kpi, re.S)]
        self.assertTrue(provs)
        for p in provs:  # the bands' 2026 is said nowhere else; the actual and target periods are beside them
            self.assertIn("Kỳ: 2026", p)
            self.assertNotIn("2026-Q4", p)
            self.assertNotIn("2027-Q1", p)
        # A slope series whose periods differ names each beside its value, so the column still has nothing to add;
        # a figure without a period brings the column back.
        _fig(data, "N-w3-sl-2a")["period"] = "2026-Q2"
        slope = section_markup(render("tech-prd", data), "sec-non-functional")
        slope = slope[slope.index("vb-slope-doc"):slope.index("</table>", slope.index("vb-slope-doc"))]
        self.assertIn('data-figure="N-w3-sl-2a">24%</span><span class="vb-val-period">2026-Q2</span>', slope)
        self.assertNotIn('data-label="Kỳ"', slope)
        del _fig(data, "N-w3-sl-2a")["period"]
        slope = section_markup(render("tech-prd", data), "sec-non-functional")
        slope = slope[slope.index("vb-slope-doc"):slope.index("</table>", slope.index("vb-slope-doc"))]
        self.assertIn('data-label="Kỳ"', slope)

    # Round-16 leftover, reworked for part 1 v4 (2c): the scale is named once, in the block's unit line beside
    # the plot ("Thang 5 điểm"), so the numbers on the spoke read as the scale; the block's name drops the
    # bracketed scale it would repeat.
    def test_radar_scale_lane_has_a_heading(self):
        board = slide_markup(render("board-deck", _load("valid_wave2_blocks.json")), 4)
        info = re.search(r'<div class="vb-radar-info">(.*?)<ul', board, re.S).group(1)
        self.assertEqual(re.findall(r'<p class="vc-u">([^<]+)</p>', info), ["Thang 5 điểm"])
        self.assertTrue(re.findall(r'class="vc-tk vb-radar-tick"', board))


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class UiReviewRound10(unittest.TestCase):
    """UI review board round 10 (r14), the three Medium rows."""

    # Medium regression (w2-board-phone-*-03): the phone radar hid every axis name. It numbers its vertices at
    # 12 css px or more, each card leads with the same number, and the dotted scale guides hide with their ticks.
    def test_phone_radar_numbers_its_vertices_and_cards(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        phone = html[html.index("@container slide (max-width: 680px) {"):]
        self.assertIn(".vb-phone-pair:has(> .vb-phone-only.is-extra) svg text.vb-radar-vnum { display: inline; }", phone)
        self.assertNotIn("vb-radar-tick-guide", html)  # part 1 v4 (2c): the scale has no guides to hide
        self.assertIn(".vb-phone-pair > .vb-phone-only.is-extra.vb-radar-doc .vb-axis-num {", phone)
        # The hiding rules sit at the top level, outside every container query.
        top = top_level_css(html)
        self.assertRegex(top, r"(?m)^[ \t]*\.vb-radar-vnum \{\s*display: none;")
        self.assertRegex(top, r"(?m)^[ \t]*\.vb-axis-num \{ display: none; \}")
        data = _load("valid_wave2_blocks.json")
        radar = slide_markup(render("board-deck", data), 4)
        svg = re.search(r'<svg[^>]*viewBox="0 0 ([0-9.]+) [0-9.]+"[^>]*vb-radar-svg.*?</svg>', radar, re.S)
        nums = re.findall(r'<text [^>]*font-size="([0-9.]+)" class="vb-radar-vnum"[^>]*>(\d+)</text>', svg.group(0))
        block = next(b for s in data["board"]["slides"] if s["n"] == 4 for b in s["blocks"] if b.get("type") == "radar")
        n = len(block["axes"])
        self.assertEqual([x[1] for x in nums], [str(i) for i in range(1, n + 1)])
        width = 390 - 2 * 20  # as in UiReviewRound9's floor
        for size, _ in nums:
            self.assertGreaterEqual(float(size) * width / float(svg.group(1)), 12)
        lst = radar[radar.index("vb-phone-only is-extra"):]
        labels = [a["label"] if isinstance(a, dict) else a for a in block["axes"]]
        for i, label in enumerate(labels, 1):
            # The cell may carry attributes (the renderer adds data-label): compare its contents.
            self.assertRegex(lst, r'<td(?: [^>]*)?><span class="vb-axis-num">%d</span>%s</td>' % (i, re.escape(label)))
        # The tech page has no numbers: it keeps the plain axis names.
        tech = render("tech-prd", data)["markup"]
        self.assertNotIn("vb-axis-num", tech)

    # Medium (w3-board-desk-*-06): on a wide slide each bullet actual and target names its own period beside
    # it, as the phone cards do, from the figure's period only; a figure without one shows none.
    def test_desktop_bullet_values_name_their_period(self):
        # Part 1 v4 (2c): the head names the actual and target periods from the figures only; none, nothing.
        data = _load("valid_wave3_blocks.json")
        figs = {f["id"]: f for f in data["numbers"]}
        bullet = slide_markup(render("board-deck", data), 7)
        self.assertIn('<p class="vc-u">Thực tế %s; mục tiêu cho %s</p>' % (figs["N-w3-bl-1a"]["period"], figs["N-w3-bl-1t"]["period"]), bullet)
        for f in figs.values():
            if f["id"].startswith("N-w3-bl-") and f["id"][-1] in "at":
                f.pop("period", None)
        bullet = slide_markup(render("board-deck", data), 7)
        self.assertNotIn("Thực tế 2026", bullet)
        self.assertNotIn("mục tiêu cho", bullet)

    # Medium (w1-board-phone-light-04): the phone scatter key drops the axis bounds, says the two dividers on one
    # brief line and the quadrant names as a 2x2 key; a card says the unit once. The tech page keeps it all.
    def test_phone_scatter_key_is_brief(self):
        data = _load("valid_wave1_blocks.json")
        slide = slide_markup(render("board-deck", data), 5)
        lst = slide[slide.index("vb-phone-only is-extra"):]
        text = _text(lst)
        self.assertNotIn("tối thiểu", text)
        self.assertNotIn("tối đa", text)
        self.assertNotIn("Đường chia", text)
        self.assertNotIn("N-w1-sc-xmin", lst)
        self.assertNotIn("N-w1-sc-ymax", lst)
        scale = re.search(r'<p class="muted vb-scatter-scale is-brief">(.*?)</p>', lst, re.S).group(1)
        self.assertEqual(_text(scale).replace(" ", " ").strip(),
                         "Ngưỡng chi phí 200 triệu đ ; Ngưỡng tiết kiệm/năm 300 triệu đ")
        cells = re.findall(r'<span class="vb-scatter-qcell"[^>]*>([^<]*)</span>', lst)
        self.assertEqual(cells, ["Ưu tiên", "Cân nhắc", "Tối ưu nhẹ", "Tránh"])
        heads = re.findall(r"<th[^>]*>([^<]*)</th>", lst)
        self.assertIn("Chi phí", heads)
        self.assertIn("Tiết kiệm/năm", heads)
        self.assertNotIn("(triệu đồng)", lst)
        # The tech page keeps the full axis names, bounds, dividers and the quadrant sentence.
        _to_tech(data, 5, 0)
        tech = _text(section_markup(render("tech-prd", data), "sec-business-context"))
        for s in ("Chi phí (triệu đồng) tối thiểu", "Đường chia Tiết kiệm/năm (triệu đồng)", "Góc phần tư — trên trái: Ưu tiên"):
            self.assertIn(s, tech)



@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class ReviewRound16(unittest.TestCase):
    """Final code, security and UI reviews (round 16 / board round 11), the Medium rows."""

    # S-FINAL-1, N16-4: the phone scatter drops an axis name's "(...)" only when it names the unit the values
    # carry, in one bounded pass (no unanchored whitespace regex); any other parenthetical stays on cards and key.
    def test_phone_scatter_keeps_a_non_unit_parenthetical(self):
        src = (build_templates.SRC_DIR / "parts" / "matrix-scatter" / "part.js").read_text(encoding="utf-8")
        body = src[src.index("var shortAxis"):src.index("hr.appendChild(el(\"th\", null, shortAxis")]
        self.assertNotIn("\\s*\\(", body)
        data = _load("valid_wave1_blocks.json")
        sc = next(b for b in _slide(data, 5)["blocks"] if b.get("type") == "matrix")
        sc["x_axis"]["label"] = "Chi phí (chưa gồm VAT)"
        lst = slide_markup(render("board-deck", data), 5)
        lst = lst[lst.index("vb-phone-only is-extra"):]
        self.assertIn("Chi phí (chưa gồm VAT)", re.findall(r"<th[^>]*>([^<]*)</th>", lst))
        self.assertIn("Tiết kiệm/năm", re.findall(r"<th[^>]*>([^<]*)</th>", lst))
        scale = _text(re.search(r'<p class="muted vb-scatter-scale is-brief">(.*?)</p>', lst, re.S).group(1))
        self.assertIn("Ngưỡng chi phí (chưa gồm VAT) 200", scale.replace("\u00a0", " "))
        # A label with a long whitespace run and no closing unit renders whole, at once.
        sc["x_axis"]["label"] = "Chi phí" + " " * 50000 + "(x"
        lst = slide_markup(render("board-deck", data), 5)
        self.assertIn("vb-scatter-scale", lst)


    # S-FINAL-4: a localised source heading holding regex metacharacters is compared as a literal prefix,
    # so the phone list still names the hidden shared source instead of throwing.
    def test_localised_source_label_with_brackets_renders(self):
        for label in ("Source (raw", "Source [x]"):
            data = _load("valid_wave1_blocks.json")
            data["idea"]["language"] = "en"
            data["labels"] = {"source": label}
            hbar = next(b for b in _slide(data, 8)["blocks"] if b.get("kind") == "hbar")
            hbar["source"] = "Internal report"
            refs = {str(it.get("ref")) for it in hbar.get("items", [])} | {hbar["target"]["ref"]}
            for f in data["numbers"]:
                if f["id"] in refs:
                    f["source"] = "POS warehouse"
            board = slide_markup(render("board-deck", data), 8)
            lst = board[board.index("vb-phone-only"):]
            self.assertIn('<th class="vb-shared-prov">%s</th>' % label, lst)
            cap = re.search(r'class="cap">(.*?)</(?:figcaption|p)>', lst, re.S).group(1)
            self.assertIn("figures from: POS warehouse", cap)


    # N16-1, S-FINAL-3: another figure's "12 giây" or "15%" kept by the wrap does not say the centre's "2 giây"
    # or "5%": the value line stays when the centre's own token is cut. A whole value still hides the line.
    def test_hub_core_value_needs_its_whole_token(self):
        tail = " phân bổ tự động cho cửa hàng gần nhất với khách trong thời gian dưới {{N-w2-hub-core}}"
        for lead, other, value, unit, shown in (("Mỗi đơn mất 12 giây chờ;", "12 giây", 2, "giây", "2 giây"),
                                                ("Chi phí giảm 15% mỗi tháng;", "15%", 5, "%", "5%")):
            core, text, _ = ReviewRound13._hub(lead + tail, value, unit)
            self.assertIn("…", text)
            self.assertIn(other, text)
            self.assertRegex(core, r'class="vb-hub-core-val"[^>]*>' + re.escape(shown) + "<", lead)
        core, text, _ = ReviewRound13._hub("Mỗi đơn 12 giây, dưới {{N-w2-hub-core}}")
        self.assertNotIn("vb-hub-core-val", core)


    # N16-2: the phone slope hides its provenance headings by class, so "Thay đổi" stays whether or not the
    # period column is there; both shapes keep before, after and change as the three shown headings.
    def test_phone_slope_hides_provenance_headings_by_class(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".vb-phone-only.vb-slope-doc thead th.vb-prov-col { display: none; }", html)
        self.assertNotIn("vb-slope-doc thead th:nth-last-child", html)
        data = _load("valid_wave3_blocks.json")
        for with_period in (False, True):
            if with_period:  # a figure without a period brings the period column back
                del _fig(data, "N-w3-sl-2a")["period"]
            board = render("board-deck", data)["markup"]
            doc = board[board.index("vb-slope-doc vb-phone-only"):]
            heads = re.findall(r"<th(\s[^>]*)?>(.*?)</th>", doc[:doc.index("</thead>")], re.S)
            shown = [_text(h) for c, h in heads if "vb-prov-col" not in c]
            hidden = [_text(h) for c, h in heads if "vb-prov-col" in c]
            self.assertEqual(len(shown), 4, heads)  # the metric heading is hidden by :first-child
            self.assertEqual(shown[3], "Thay đổi")
            self.assertEqual(hidden, ["Nguồn", "Kỳ"] if with_period else ["Nguồn"])


    # N16-3: a radar without max_ref still tells the phone reader its scale: the cards say the effective
    # maximum once; the wide slide keeps its ticks and adds no chip.
    def test_phone_radar_without_max_names_its_scale(self):
        data = _load("valid_wave2_blocks.json")
        block = next(b for b in _slide(data, 4)["blocks"] if b.get("type") == "radar")
        del block["max_ref"]
        radar = slide_markup(render("board-deck", data), 4)
        lst = radar[radar.index("vb-phone-only is-extra"):]
        scales = re.findall(r'<p class="muted vb-radar-scale">(.*?)</p>', lst, re.S)
        self.assertEqual(len(scales), 1, scales)
        self.assertEqual(_text(scales[0]), "Thang tối đa: 5")
        self.assertNotIn('class="vc-u"', radar[:radar.index("vb-phone-only is-extra")])  # part 1 v4: no unit line
        self.assertIn('class="vc-tk vb-radar-tick"', radar[:radar.index("vb-phone-only is-extra")])


    # UI Medium (w3-board-*-06): the bullet headline names the target the data holds; every target figure is
    # 2027-Q1, so the title says the quarter, not the year.
    def test_bullet_headline_names_the_quarter_target(self):
        data = _load("valid_wave3_blocks.json")
        title = _slide(data, 7)["title"]
        self.assertNotIn("mục tiêu năm", title)
        self.assertIn("mục tiêu quý I/2027", title)
        self.assertEqual({f["period"] for f in data["numbers"] if re.match(r"N-w3-bl-\d+t$", f["id"])}, {"2027-Q1"})

    # UI Medium (w1-board-*-04): a bubble's area is proportional to its size, so sizes 4 and 8 have radii in
    # the ratio sqrt(2), on the wide slide and in the phone pair alike.
    def test_scatter_bubble_area_follows_size(self):
        data = _load("valid_wave1_blocks.json")
        figs = {f["id"]: f for f in data["numbers"]}
        block = next(b for b in _slide(data, 5)["blocks"] if b.get("form") == "scatter")
        sizes = {it["label"]: figs[it["size_ref"]]["value"] for it in block["items"]}
        self.assertEqual(sorted(sizes.values()), [4, 8])
        small = next(k for k, v in sizes.items() if v == 4)
        big = next(k for k, v in sizes.items() if v == 8)
        slide = slide_markup(render("board-deck", data), 5)
        svgs = re.findall(r'<svg[^>]*vb-scatter-svg.*?</svg>', slide, re.S)
        self.assertTrue(svgs)
        for svg in svgs:
            radii = dict((t, float(r)) for t, r in re.findall(
                r'<g class="vb-scatter-point[^"]*"><title>([^<:]+):[^<]*</title><circle [^>]*r="([0-9.]+)"', svg))
            self.assertAlmostEqual(radii[big] / radii[small], math.sqrt(2), delta=0.01)



class ReviewRound19(unittest.TestCase):
    """Round-19 code and security re-reviews, the Medium rows."""

    @unittest.skipUnless(NODE, "node is required to run the renderers")
    def test_hub_keeps_its_value_when_an_equal_figure_survives_the_wrap(self):
        data = _load("valid_wave2_blocks.json")
        _fig(data, "N-w2-hub-n1").update(value=2, unit="giây")
        _fig(data, "N-w2-hub-n2").update(value=95, unit="%")
        hub = next(b for b in _slide(data, 5)["blocks"] if b.get("type") == "hub")
        cases = (
            ("Kiểm tra {{N-w2-hub-n1}}; phân bổ tự động cho cửa hàng gần nhất "
             "với khách trong thời gian dưới {{N-w2-hub-core}}", True, "Kiểm tra 2 giây"),
            ("Kiểm tra {{N-w2-hub-n1}}, dưới {{N-w2-hub-core}}", False, "dưới 2 giây"),
            ("Phản hồi trong {{N-w2-hub-core}}, đạt {{N-w2-hub-n2}}",
             False, "Phản hồi trong 2 giây, đạt 95%"),
            ("Mã \ue000, dưới {{N-w2-hub-core}}", False, "Mã \ue000, dưới 2 giây"),
        )
        for summary, drawn, expected in cases:
            with self.subTest(summary=summary):
                hub["core"]["summary"] = summary
                slide = slide_markup(render("board-deck", data), 5)
                markup = re.search(r'<svg[^>]*\bvb-hub-svg\b[^>]*>.*?</svg>', slide, re.S)[0]
                svg = ElementTree.fromstring(markup)
                core = svg.find(".//g[@class='vb-hub-core']")
                self.assertIsNotNone(core)
                labels = {node.get("class"): " ".join(node.itertext()) for node in core.findall("text")}
                self.assertIn(expected, labels["vb-hub-core-sub"])
                self.assertEqual(labels.get("vb-hub-core-val"), "2 giây" if drawn else None)

    @unittest.skipUnless(NODE, "node is required to run the renderers")
    def test_scatter_scales_small_bubbles_and_keeps_tiny_ones_visible(self):
        data = _load("valid_wave1_blocks.json")
        block = next(b for b in _slide(data, 5)["blocks"] if b.get("form") == "scatter")
        first, second = block["items"]
        third = dict(first, label="Thử nghiệm C", size_ref="N-w1-sc-size-c", highlight=False)
        block["items"].append(third)
        data["numbers"].append(dict(_fig(data, first["size_ref"]), id=third["size_ref"]))
        for maximum in (100, 1_000_000):
            with self.subTest(maximum=maximum):
                for item, size in zip(block["items"], (1, 3, maximum)):
                    _fig(data, item["size_ref"])["value"] = size
                slide = slide_markup(render("board-deck", data), 5)
                svgs = re.findall(r'<svg[^>]*\bvb-scatter-svg\b[^>]*>.*?</svg>', slide, re.S)
                self.assertTrue(svgs)
                for markup in svgs:
                    points = [g for g in ElementTree.fromstring(markup).findall("g")
                              if "vb-scatter-point" in g.get("class", "").split()]
                    radii = {g.findtext("title").split(":", 1)[0]: float(g.find("circle").get("r"))
                             for g in points}
                    r1, r3, rmax = (radii[item["label"]] for item in (first, second, third))
                    # Part 1 v4 (2c): the largest bubble has radius 30 (mock matrix-scatter).
                    self.assertEqual(rmax, 30)
                    self.assertEqual(r1, round(max(2, 30 * math.sqrt(1 / maximum)), 1))
                    self.assertEqual(r3, round(max(2, 30 * math.sqrt(3 / maximum)), 1))
                self.assertNotIn("vb-scatter-sizes", slide)

    @unittest.skipUnless(NODE, "node is required to run the renderers")
    def test_desktop_slope_maps_mixed_periods_in_the_caption(self):
        data = _load("valid_wave3_blocks.json")
        block = next(b for b in _slide(data, 3)["blocks"] if b.get("type") == "chart")
        first, second, third = block["items"]
        for item, start, end in zip(block["items"], (50, 35.17757, 0), (100, 80, 60)):
            _fig(data, item["from_ref"])["value"] = start
            _fig(data, item["to_ref"])["value"] = end

        def desktop():
            slide = slide_markup(render("board-deck", data), 3)
            markup = re.search(r'<figure[^>]*\bvb-slope-wrap\b[^>]*>.*?</figure>', slide, re.S)[0]
            return ElementTree.fromstring(markup)

        for mixed in (False, True):
            with self.subTest(mixed=mixed):
                if mixed:
                    _fig(data, second["from_ref"])["period"] = "2026-Q2"
                chart = desktop()
                svg = chart.find("svg")
                # Part 1 v4 (2c): a shared period is said once in the head line; a mixed column is mapped to
                # each metric under the chart.
                head = "".join(chart.find("p[@class='vc-u']").itertext())
                self.assertIn("2026-Q4", head)
                self.assertEqual("2026-Q3" in head, not mixed)
                nt = chart.find("p[@class='vc-nt']")
                note = "".join(nt.itertext()) if nt is not None else ""
                if mixed:
                    for item, period in ((first, "2026-Q3"), (second, "2026-Q2"), (third, "2026-Q3")):
                        self.assertIn(item["label"] + ": " + period, note)
                else:
                    self.assertNotIn("2026-Q3", note)
                self.assertNotIn("2026-Q4", note)
                values = [t.text for t in svg.findall("text") if "vb-slope-v" in t.get("class", "").split()]
                self.assertTrue({"50%", "35,178%", "0%"} <= set(values), values)
                labels = [t for t in svg.findall("text") if "vb-slope-v" in t.get("class", "").split()][::2]
                positions = sorted(float(t.get("y")) for t in labels)
                self.assertTrue(all(b - a >= 23.9 for a, b in zip(positions, positions[1:])), positions)

    # S21-1: two start names that share their first 23 characters stay distinct on the desktop slope, as at
    # 13c830b; the label wraps "name: value" instead of cutting the name at 24 characters.
    def test_desktop_slope_keeps_similar_names_distinct(self):
        data = _load("valid_wave3_blocks.json")
        block = next(b for b in _slide(data, 3)["blocks"] if b.get("type") == "chart")
        block["items"][0]["label"] = "Revenue per store in North"
        block["items"][1]["label"] = "Revenue per store in Northwest"
        slide = slide_markup(render("board-deck", data), 3)
        svg = re.search(r'<svg[^>]*vb-slope-svg.*?</svg>', slide, re.S).group(0)
        # Part 1 v4 (2c): the name wraps on words in its own column, never cut.
        texts = [" ".join(re.sub(r"<[^>]+>", " ", m).split())
                 for m in re.findall(r'<text[^>]*class="vc-l[b]?"[^>]*>(.*?)</text>', svg, re.S)]
        self.assertIn("Revenue per store in North", texts)
        self.assertIn("Revenue per store in Northwest", texts)
        self.assertFalse(any("…" in t for t in texts), texts)

    # N19-2, S19-1: the phone hides the radar cards' scale note only when the legend chip already gives the
    # maximum; without max_ref the note stays visible, since the phone hides the plot's ticks too.
    def test_phone_radar_scale_note_hidden_only_beside_the_chip(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        phone = html[html.index("@container slide (max-width: 680px) {"):]
        hides = [r for r in re.findall(r"([^{}]*\.vb-radar-scale[^{}]*)\{\s*display:\s*none;", phone)]
        self.assertTrue(hides)
        for rule in hides:
            for sel in rule.split(","):
                if "vb-phone-only" in sel:
                    self.assertIn(".vb-radar-scale.is-chip-dup", sel)
        data = _load("valid_wave2_blocks.json")
        radar = slide_markup(render("board-deck", data), 4)
        lst = radar[radar.index("vb-phone-only is-extra"):]
        self.assertIn('<p class="vc-u">Thang 5 điểm</p>', radar)  # part 1 v4 (2c): the unit line, not a chip
        self.assertRegex(lst, r'<p class="muted vb-radar-scale is-chip-dup">')
        block = next(b for b in _slide(data, 4)["blocks"] if b.get("type") == "radar")
        del block["max_ref"]
        radar = slide_markup(render("board-deck", data), 4)
        lst = radar[radar.index("vb-phone-only is-extra"):]
        self.assertNotIn('class="vc-u"', radar[:radar.index("vb-phone-only is-extra")])
        self.assertNotIn("is-chip-dup", lst)
        self.assertEqual(len(re.findall(r'<p class="muted vb-radar-scale">', lst)), 1)


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class TechLayoutDefects(unittest.TestCase):
    """Spec 008 T017, T018 and T026: tech table and print defects found in pull request 65."""

    @staticmethod
    def _tech_html():
        return (build_templates.OUT_DIR / "tech-prd.html").read_text(encoding="utf-8")

    # T017: when only some rows have their own source, the rows that leave it to the note keep a blank cell
    # under the source heading on a wide page, so the row background has no gap.
    def test_slope_rows_keep_every_cell_when_some_sources_differ(self):
        data = _load("valid_wave3_blocks.json")
        for fid in ("N-w3-sl-3a", "N-w3-sl-3b"):
            _fig(data, fid)["source"] = "Khảo sát riêng"
        tech = section_markup(render("tech-prd", data), "sec-non-functional")
        table = tech[tech.index("vb-slope-doc"):]
        table = table[:table.index("</table>")]
        heads = re.findall(r"<th[ >]", table)
        self.assertIn('<th class="vb-prov-col">Nguồn</th>', table)
        rows = re.findall(r"<tr[^>]*>(.*?)</tr>", table.split("<tbody>")[1], re.S)
        self.assertEqual({r.count("<td") for r in rows}, {len(heads)})
        self.assertEqual(sum('class="vb-shared-prov"' in r for r in rows), 2)
        wide = at_rule_css(self._tech_html(), "@container section (width > 560px)")
        rule = css_rules_with(wide, "td.vb-shared-prov:nth-child(5)")
        self.assertIn(".vb-slope-doc table:has(th.vb-prov-col:nth-child(5):not(.vb-shared-prov))", rule)
        self.assertIn("display: table-cell;", rule)

    # T018: in the scatter and range tables an estimate label sits on its own line under its value, as in the
    # cost bridge table, so it no longer squeezes the value columns; the board is unchanged.
    def test_scatter_and_range_labels_sit_under_their_values(self):
        data = _load("valid_wave1_blocks.json")
        _section(data, "business-context")["content"] = [copy.deepcopy(_slide(data, 5)["blocks"][0]),
                                                         copy.deepcopy(_slide(data, 7)["blocks"][0])]
        tech = section_markup(render("tech-prd", data), "sec-business-context")
        for cls in ('class="vb-scatter-doc"', 'class="chart vb-chart-doc vb-range-doc"'):
            table = tech[tech.index(cls):]
            table = table[:table.index("</table>")]
            self.assertRegex(table, r'<td class="num-cell"[^>]*><span class="fig-inline"[^>]*>[^<]*</span>'
                                    r'<span class="badge-est">')
        css = self._tech_html()
        for rule in (".vb-scatter-doc td.num-cell .badge-est { display: table; margin: 0.3em 0 0; }",
                     ".vb-range-doc td.num-cell .badge-est { display: table; margin: 0.3em 0 0; }"):
            self.assertIn(rule, css)
        self.assertNotIn("vb-range-doc", slide_markup(render("board-deck", data), 7))

    # T026 (evidence/README.md, M7): in print an option card is not split across pages, and the line that
    # holds an estimate label keeps it with its text (example 000, first section).
    def test_print_keeps_option_cards_and_their_labels_whole(self):
        tech = section_markup(render("tech-prd", json.loads(SHIPPED_EXAMPLE.read_text(encoding="utf-8"))),
                              "sec-business-context")
        self.assertRegex(tech, r'<div class="opt-line">(?:(?!</div>).)*class="badge-est"')
        rule = css_rules_with(at_rule_css(self._tech_html(), "@media print"), ".opt-line")
        self.assertIn(".opt, .opt-line { break-inside: avoid; page-break-inside: avoid; }", rule)



SAMPLE_DATA = ROOT / "src" / "templates" / "exports" / "sample-data.json"


@unittest.skipUnless(NODE, "node is required to run the renderer")
class Spec009Stage2a(unittest.TestCase):
    """Spec 009 stage 2a: nine layouts, cover and closing pages, strip dedupe, footer sources."""

    LAYOUTS = ("hero-side", "hero-full", "split-50", "top-kpi-strip", "bento", "focus-banner",
               "annotated", "title-rail", "statement")

    def _sample(self):
        return json.loads(SAMPLE_DATA.read_text(encoding="utf-8"))

    def _frames(self, result):
        return re.findall(r'<div class="frame" id="slide-([^"]+)">', result["markup"])

    # FR-011, US2 scenario 1-2: every layout name reaches the slide; an unknown one takes the default.
    def test_each_layout_names_its_slide(self):
        data = self._sample()
        for name in self.LAYOUTS + ("mystery-grid",):
            _slide(data, 4)["composition"] = name
            markup = slide_markup(render("board-deck", data), 4)
            want = name if name in self.LAYOUTS else "hero-side"
            self.assertRegex(markup, r'<section class="slide [^"]*comp-%s[ "]' % re.escape(want), name)
            self.assertIn('class="slide-body', markup, name)

    # FR-009, FR-010, D1: the cover is always first; the closing page only with board.closing; numbers count pages.
    def test_cover_always_and_closing_only_with_its_data(self):
        data = self._sample()
        self.assertIn("closing", data["board"])
        with_closing = render("board-deck", data)
        frames = self._frames(with_closing)
        self.assertEqual(frames[0], "cover")
        self.assertEqual(frames[-1], "closing")
        total = len(frames)
        for i, fid in enumerate(frames):
            self.assertIn('<span class="pageno">%02d / %02d</span>' % (i + 1, total), slide_markup(with_closing, fid), fid)
        cover = _text(slide_markup(with_closing, "cover"))
        self.assertIn(data["idea"]["title"], cover)
        self.assertIn("12/11/2026", cover)
        self.assertIn("Chưa qua kỹ thuật thẩm định", cover)
        closing = slide_markup(with_closing, "closing")
        for act in data["board"]["closing"]["actions"]:
            self.assertIn(act["what"], _text(closing))
            self.assertIn(act["owner"], _text(closing))
        del data["board"]["closing"]
        without = render("board-deck", data)
        frames = self._frames(without)
        self.assertEqual(frames[0], "cover")
        self.assertNotIn("closing", frames)
        self.assertIn('<span class="pageno">%02d / %02d</span>' % (len(frames), len(frames)),
                      slide_markup(without, frames[-1]))

    # A closing action with no date shows the gap form there; an owner is optional (spec 011 FR-021): with none on
    # any action there is no owner column, and an action without one leaves its cell empty.
    def test_closing_gap_cells(self):
        data = self._sample()
        data["board"]["closing"] = {"decision": "Duyệt", "actions": [{"what": "Chọn cửa hàng", "owner": "", "when": ""}]}
        closing = slide_markup(render("board-deck", data), "closing")
        self.assertEqual(closing.count('class="tag-gap"'), 1)
        self.assertNotIn("Người làm", closing)
        data["board"]["closing"]["actions"].append({"what": "Gửi tin", "owner": "Cửa hàng trưởng", "when": "2026-03-01"})
        closing = slide_markup(render("board-deck", data), "closing")
        self.assertEqual(closing.count('class="tag-gap"'), 1)
        self.assertIn("Người làm", closing)
        self.assertIn("Cửa hàng trưởng", closing)

    # FR-012: the strip drops a figure the body shows by id, and keeps one whose value only equals a shown one.
    def test_strip_dedupes_by_figure_id_not_value(self):
        data = self._sample()
        slide = _slide(data, 2)
        slide["composition"] = "top-kpi-strip"
        same_value = dict(_fig(data, "N-01"), id="N-90", source="Báo cáo ngành (hư cấu)")
        data["numbers"].append(same_value)
        for b in slide["blocks"]:
            if b["type"] == "figures":
                b["items"] = [{"ref": "N-01", "caption": "Đã có trong hình"}, {"ref": "N-90", "caption": "Cùng giá trị"}]
        markup = slide_markup(render("board-deck", data), 2)
        strip = markup[markup.index('class="kpi-strip"'):markup.index('class="hero"')]
        self.assertNotIn('data-figure="N-01"', strip)
        self.assertIn('data-figure="N-90"', strip)

    # Settled 11/12: a board footer names that slide's sources only; period and kind stay with each figure.
    def test_footer_names_sources_only(self):
        data = self._sample()
        result = render("board-deck", data)
        foot = slide_markup(result, 2)
        foot = foot[foot.index("<footer"):]
        line = _text(re.search(r'<p class="sources">(.*?)</p>', foot, re.S).group(1))
        self.assertIn("Báo cáo khách hàng thân thiết", line)
        for word in ("01/2026", "đo thực tế", "giả định"):
            self.assertNotIn(word, line)
        self.assertEqual(line.count("Báo cáo khách hàng thân thiết"), 1)

    # Stage 1 leftovers: no "#n" pills, no calendar numeral, no gap-sign pill, chart gaps carry the ring.
    def test_stage1_leftovers_removed(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertNotIn("vb-fit-match-pill", html)
        self.assertNotIn("cal-day", html)
        self.assertNotRegex(html, r"\.gap-sign\s*\{[^}]*border-radius")
        self.assertNotRegex(html, r"\.vb-chart-target\s*\{[^}]*risk-ink")
        for part in ("cause-whys", "hub", "stories"):
            css = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "src/templates/exports/parts" / part).glob("*.css"))
            self.assertNotRegex(css, r"border-left:\s*[2-9]px", part)


@unittest.skipUnless(NODE, "node is required to run the renderers")
class Spec009Stage2bT017(unittest.TestCase):
    """Spec 009 stage 2b, T017: hub, tree, pillars, journey and timeline drawn from their data only."""

    @staticmethod
    def _example():
        return json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))

    # Hub v2: one core and six elements draw the 7S figure, every circle joined to every other (21 lines);
    # any other count is a plain hub joined to the core only.
    def test_hub_draws_7s_only_for_one_core_and_six_elements(self):
        data = _load("valid_wave2_blocks.json")
        hub = slide_markup(render("board-deck", data), 5)
        self.assertIn('class="vb-hub-svg is-7s"', hub)
        self.assertEqual(hub.count('class="vb-hub-line is-mesh"'), 21)
        self.assertEqual(hub.count('class="vb-hub-node-dot'), 6)
        block = next(b for b in _slide(data, 5)["blocks"] if b.get("type") == "hub")
        block["nodes"] = block["nodes"][:5]
        hub = slide_markup(render("board-deck", data), 5)
        self.assertNotIn("is-7s", hub)
        self.assertNotIn("is-mesh", hub)
        self.assertEqual(len(re.findall(r'<line [^>]*class="vb-hub-line', hub)), 5)

    # Tree v3: the root's operator sits in a circle between children only when the data names one.
    def test_tree_draws_operator_only_when_the_data_has_one(self):
        data = _load("valid_wave3_blocks.json")
        block = _slide(data, 2)["blocks"][0]
        inside = [k for k in block["children"] if k.get("excluded") is not True]
        board = slide_markup(render("board-deck", data), 2)
        self.assertEqual(board.count('class="vb-tree-op is-between"'), len(inside) - 1)
        self.assertIn('<span class="vb-tree-op is-between">×</span>', board)
        del block["operator"]
        board = slide_markup(render("board-deck", data), 2)
        self.assertNotIn("is-between", board)
        sample = slide_markup(render("board-deck", self._example()), 3)
        self.assertNotIn("vb-tree-op", sample)

    # Pillars v4: four shared rows in every pillar; the priority pillar deep, one with a number soft, one
    # without a number an outline that carries its gap in the number row.
    def test_pillars_share_four_rows_and_tone_by_data(self):
        data = _load("valid_wave2_blocks.json")
        block = next(b for s in data["board"]["slides"] for b in s["blocks"] if b.get("type") == "pillars")
        n = next(s["n"] for s in data["board"]["slides"] if block in s["blocks"])
        board = slide_markup(render("board-deck", data), n)
        tones = re.findall(r'<div class="vb-pillar (is-hl|is-num|is-open)', board)
        want = ["is-hl" if it.get("highlight") is True else ("is-num" if it.get("ref") else "is-open") for it in block["items"]]
        self.assertEqual(tones, want)
        for row in ("vb-pillar-label", "vb-pillar-num", "vb-pillar-summary", "vb-pillar-points"):
            self.assertEqual(board.count('class="%s"' % row), len(block["items"]), row)
        self.assertNotIn("vb-pillar-ico", board)

    # Journey v5 B: a node carries a line icon only when its cell names a known one; an empty cell is dashed.
    def test_journey_node_icon_only_from_the_data(self):
        data = self._example()
        block = _slide(data, 5)["blocks"][0]
        board = slide_markup(render("board-deck", data), 5)
        cells = [c for ln in block["lanes"] for c in ln["cells"]]
        self.assertEqual(board.count('<span class="j-node"><svg'), sum(1 for c in cells if c.get("icon")))
        self.assertEqual(board.count(' is-empty"'), sum(1 for c in cells if c.get("empty") is True))
        for ln in block["lanes"]:
            for c in ln["cells"]:
                c.pop("icon", None)
        board = slide_markup(render("board-deck", data), 5)
        self.assertNotIn('<span class="j-node"><svg', board)
        self.assertEqual(board.count('<span class="j-node"></span>'), len(cells))

    # Timeline v4: one row per task with its bar from its start period, a diamond row per decision point
    # with a dashed line to the scale, and each gap under its bar.
    def test_gantt_rows_bars_and_milestones_follow_the_data(self):
        data = self._example()
        block = _slide(data, 9)["blocks"][0]
        board = slide_markup(render("board-deck", data), 9)
        bars = [br for ln in block["lanes"] for br in ln["bars"]]
        ranges = re.findall(r'<div class="g-bar[^"]*" title="([^"]*)"', board)
        axis = block["axis_label"]
        self.assertEqual(ranges, ["%s %d" % (axis, br["from"]) + ("–%d" % br["to"] if br["to"] > br["from"] else "") for br in bars])
        self.assertEqual(board.count('class="g-task'), len(bars) + len(block["items"]))
        self.assertEqual(board.count('<span class="g-diamond"></span>'), len([it for it in block["items"] if "at" in it]))
        self.assertEqual(board.count('class="g-mark"'), len([it for it in block["items"] if "at" in it]))
        self.assertEqual(board.count('class="g-gapnote"'), sum(1 for br in bars if br.get("gap")))
        self.assertEqual(board.count('class="g-group'), len(block["lanes"]) + 1)


@unittest.skipUnless(NODE, "node is required to run the renderers")
class Spec009Stage2bT018(unittest.TestCase):
    """Spec 009 stage 2b, T018 (first half): deadline, callout, compare, controls and list from their data only."""

    @staticmethod
    def _example():
        return json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))

    def _deadline(self, date, alone=True):
        data = self._example()
        blocks = _slide(data, 1)["blocks"]
        block = blocks[1]
        self.assertEqual(block["type"], "deadline")
        block["date"] = date
        if alone:  # the timeline beside it leaves the deadline its column alone (2c)
            self.assertEqual(blocks[2]["type"], "timeline")
            del blocks[2]
        return slide_markup(render("board-deck", data), 1)

    # 2c (afk q20261211-061450-8b39): a deadline that shares its column (the example's slide 1, beside the
    # timeline) shows its heading line only; the month sheet needs the column to itself.
    def test_deadline_beside_another_block_shows_the_line_only(self):
        board = self._deadline("2026-11-30", alone=False)
        self.assertNotIn("dl-sheet", board)
        self.assertIn('<span class="deadline-date">30/11/2026</span>', board)
        self.assertIn('<ol class="steps">', board)

    # Deadline v5: a month sheet is drawn only for a full YYYY-MM-DD date; it holds every day of that month,
    # Monday first, and fills the deadline day.
    def test_deadline_calendar_only_for_a_full_date(self):
        for date, days, offset in (("2026-11-30", 30, 6), ("2026-02-14", 28, 6), ("2024-02-29", 29, 3), ("2026-06-01", 30, 0)):
            with self.subTest(date=date):
                board = self._deadline(date)
                sheet = re.search(r'<svg [^>]*class="dl-sheet"[^>]*>(.*?)</svg>', board, re.S)
                self.assertIsNotNone(sheet)
                self.assertIn('data-days="%d"' % days, sheet.group(0))
                self.assertIn('data-offset="%d"' % offset, sheet.group(0))
                nums = re.findall(r'<text [^>]*class="dl-day[^"]*"[^>]*>(\d+)</text>', sheet.group(1))
                self.assertEqual(nums, [str(n) for n in range(1, days + 1)])
                on = re.findall(r'<text [^>]*class="dl-day is-on"[^>]*>(\d+)</text>', sheet.group(1))
                self.assertEqual(on, [str(int(date[-2:]))])
                y, m, d = date.split("-")
                self.assertIn("%s/%s/%s" % (d, m, y), _text(board))
                self.assertIn('aria-label="Lịch tháng %s/%s, hạn quyết định ngày %s/%s"' % (m, y, d, m), board)
                # Monday first: day 1 sits in column `offset` (x = 32 + 64 * offset in the sheet's own units).
                first = re.search(r'<text x="(\d+)"[^>]*class="dl-day[^"]*"[^>]*>1</text>', sheet.group(1))
                self.assertEqual(int(first.group(1)), 32 + 64 * offset)

    # A month or a quarter with no day is printed as written, with no sheet; anything else is the gap form.
    def test_deadline_without_a_day_is_printed_verbatim(self):
        for date in ("2026-11", "Q4/2026", "Quý 4/2026"):
            with self.subTest(date=date):
                board = self._deadline(date)
                self.assertNotIn("dl-sheet", board)
                self.assertIn('<span class="deadline-date">%s</span>' % date, board)
        for date in ("2026-02-30", "", "sớm"):
            with self.subTest(date=date):
                board = self._deadline(date)
                self.assertNotIn("dl-sheet", board)
                line = re.search(r'<p class="deadline-line">(.*?)</p>', board, re.S).group(1)
                self.assertIn('class="tag-gap"', line)

    # Callout v4: one box, its label and one sentence; an icon in the data is not drawn, and a risk tone
    # changes the label ink only (one soft fill for every tone).
    def test_callout_is_one_box_without_icon(self):
        data = self._example()
        block = _slide(data, 3)["blocks"][2]
        self.assertEqual((block["type"], block.get("icon")), ("callout", "shield"))
        board = slide_markup(render("board-deck", data), 3)
        box = re.search(r'<div class="callout is-risk">(.*?)</div></div></div>', board, re.S).group(1)
        self.assertNotIn("<svg", box)
        self.assertNotIn("has-ico", board)
        self.assertRegex(box, r'^<div class="callout-body"><div class="callout-label">[^<]+</div><div class="callout-text">')
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertIn(".slide .callout, .slide .callout.is-risk {", html)
        self.assertNotIn("callout-ico", html)

    # Compare v7: two groups of rows, the emphasised group marked for the circle, one row per item with its
    # figure at the row's end only when the item names one; no icon, card or arrow.
    def test_compare_draws_two_groups_of_rows(self):
        data = self._example()
        block = _slide(data, 6)["blocks"][0]
        self.assertEqual(block["form"], "cards")
        board = slide_markup(render("board-deck", data), 6)
        fig = board[board.index('<figure class="compare-wrap vb-cmp'):]
        fig = fig[:fig.index("</figure>")]
        self.assertNotIn("<svg", fig)
        self.assertNotIn("ccard", fig)
        self.assertNotIn("compare-arrow", fig)
        sides = re.findall(r'<div class="vb-cmp-side (is-in|is-out)">', fig)
        self.assertEqual(sides, ["is-in", "is-out"] if block.get("emphasis") == 0 else ["is-out", "is-in"])
        items = [it for sd in block["sides"] for it in sd["items"]]
        self.assertEqual(fig.count('<li class="vb-cmp-row">'), len(items))
        self.assertEqual(fig.count('class="vb-cmp-num"'), sum(1 for it in items if it.get("ref")))
        for it in items:
            self.assertIn(it["text"], _text(fig))
        # A side with no items, figure or caption shows the gap form in its column.
        block["sides"][1] = {"label": "Làm sau"}
        board = slide_markup(render("board-deck", data), 6)
        out = re.search(r'<div class="vb-cmp-side is-out">(.*?)</div></div>', board, re.S).group(1)
        self.assertIn('class="tag-gap"', out)

    # Controls v5: one band of layers in the data's order, numbered 1..n (a real sequence), the stop layer
    # marked only by `stop: true`; no icon in a circle and no invented threshold dots.
    def test_controls_band_follows_the_data(self):
        data = self._example()
        block = _slide(data, 8)["blocks"][1]
        self.assertEqual(block["type"], "controls")
        board = slide_markup(render("board-deck", data), 8)
        band = re.search(r'<ol class="vb-ctl-band">(.*?)</ol>', board, re.S).group(1)
        self.assertNotIn("<svg", band)
        self.assertEqual(re.findall(r'<span class="vb-ctl-n">(\d+)</span>', band),
                         [str(i + 1) for i in range(len(block["items"]))])
        kinds = re.findall(r'<li class="vb-ctl-layer ([^"]+)">', band)
        self.assertEqual([k == "is-stop" for k in kinds], [it.get("stop") is True for it in block["items"]])
        block["items"][0]["text"] = ""
        band = re.search(r'<ol class="vb-ctl-band">(.*?)</ol>', slide_markup(render("board-deck", data), 8), re.S).group(1)
        self.assertIn('<div class="vb-ctl-text"><span class="tag-gap">', band)

    # List: a blocking item comes first in its soft box with the answerer (or the gap form), an item marked
    # `blocking: false` is grey, an item with no text is the gap form; no icon or leading number. Chips are
    # plain labels, not pills.
    def test_list_rows_follow_blocking(self):
        data = self._example()
        slide = _slide(data, "appendix")
        block = slide["blocks"][0]
        self.assertEqual(block["type"], "list")
        block["items"] = [{"id": "Q-2", "text": "Ai duyệt nội dung?", "blocking": False, "icon": "chat"},
                          {"id": "Q-1", "text": "Có nối được phần mềm bán hàng không?", "blocking": True, "owner": "Trưởng nhóm kỹ thuật"},
                          {"id": "A-9", "text": ""}]
        board = slide_markup(render("board-deck", data), "appendix")
        rows = re.search(r'<ul class="vb-list-items">(.*?)</ul>', board, re.S).group(1)
        self.assertNotIn("<svg", rows)
        self.assertEqual(re.findall(r'<li class="vb-list-item([^"]*)">', rows), [" is-blocking", " is-later", ""])
        self.assertEqual(re.findall(r'<div class="vb-list-id">([^<]+)</div>', rows), ["Q-1", "Q-2", "A-9"])
        self.assertIn('<div class="vb-list-flag">Chặn tiến độ</div><div class="vb-list-owner">Người trả lời: Trưởng nhóm kỹ thuật</div>', rows)
        self.assertIn('<div class="vb-list-text"><span class="tag-gap">', rows)
        del block["items"][1]["owner"]
        rows = re.search(r'<ul class="vb-list-items">(.*?)</ul>', slide_markup(render("board-deck", data), "appendix"), re.S).group(1)
        self.assertRegex(rows, r'<div class="vb-list-side"><div class="vb-list-flag">[^<]+</div><span class="tag-gap">')
        chips = slide_markup(render("board-deck", self._example()), 7)
        self.assertIn('<ul class="vb-list-chips"><li class="vb-list-chip">', chips)
        self.assertNotIn('class="chip"><span>Quy mô', chips)


    # Options v3: the chosen option is the first, deep cell with its figure (estimate badge kept for the hatched
    # mark); options with a figure follow it. One shared scale only when every option has a numeric figure;
    # more than five options read as a compact table with no scale.
    def test_options_cells_and_scale_from_data(self):
        data = self._example()
        block = _slide(data, 4)["blocks"][0]
        self.assertEqual(block["type"], "options")
        board = slide_markup(render("board-deck", data), 4)
        self.assertEqual(re.findall(r'<li class="vb-opt-cell([^"]*)">', board), [" is-chosen", " is-wide", "", ""])
        names = re.findall(r'<div class="vb-opt-name">([^<]+)</div>', board)
        self.assertEqual(names, ["Mua công cụ có sẵn", "Tự xây", "Giữ nguyên", "Sửa quy trình"])
        self.assertRegex(board, r'<div class="vb-opt-value"><span class="vb-opt-num is-est" data-figure="N-19">4<span class="unit"> tuần</span></span><span class="sr-only">')
        self.assertNotIn("vb-opt-scale", board)
        self.assertNotIn("risk", board)
        for o, ref in zip(block["items"], ("N-19", "N-20")):
            o["ref"] = ref
        board = slide_markup(render("board-deck", data), 4)
        self.assertEqual(board.count('class="vb-opt-lane'), 4)
        self.assertEqual(board.count('class="vb-opt-scale"'), 1)
        block["items"] += [{"name": "Thuê ngoài %d" % k, "ref": "N-20"} for k in range(2)]
        board = slide_markup(render("board-deck", data), 4)
        self.assertIn('<div class="vb-opt is-compact">', board)
        self.assertNotIn("vb-opt-scale", board)
        self.assertEqual(board.count('<li class="vb-opt-cell'), 6)

    # Questions v3: one lane per answerer, the lane with a blocking question first; each lane has its count and
    # the answer-by line in the gap form (the data has no due date); labels are plain text, never pills. A
    # question without an answerer keeps its row under the gap form. Many questions: the compact register.
    def test_questions_lanes_by_answerer(self):
        data = self._example()
        slide = _slide(data, "appendix")
        block = [b for b in slide["blocks"] if b["type"] == "questions"][0]
        block["items"] = [{"id": "Q-2", "text": "Ai duyệt nội dung?", "owner": "Trưởng phòng marketing", "blocking": False},
                          {"id": "Q-1", "text": "Có nối được phần mềm bán hàng không?", "owner": "Trưởng nhóm kỹ thuật", "blocking": True},
                          {"id": "Q-3", "text": "Gửi lúc mấy giờ?", "owner": "Trưởng phòng marketing"},
                          {"id": "Q-4", "text": "Ai trả phí?"}]
        board = slide_markup(render("board-deck", data), "appendix")
        lanes = re.search(r'<ul class="vb-q-lanes">(.*)</ul></div>', board, re.S).group(1)
        self.assertEqual(re.findall(r'<li class="vb-q-lane([^"]*)">', lanes), [" is-blocking", "", ""])
        self.assertEqual(re.findall(r'<div class="vb-q-owner">([^<]+)</div>', lanes), ["Trưởng nhóm kỹ thuật", "Trưởng phòng marketing"])
        self.assertEqual(re.findall(r'<span class="vb-q-count">([^<]+)</span>', lanes), ["1 câu hỏi", "2 câu hỏi", "1 câu hỏi"])
        # No question records a due date, so no lane draws an answer-by line (spec 009 SC-004).
        self.assertNotIn("vb-q-due", lanes)
        self.assertIn('<div class="vb-q-owner"><span class="tag-gap">Chưa làm rõ: người trả lời</span></div>', lanes)
        self.assertEqual(re.findall(r'<span class="vb-q-id">([^<]+)</span>', lanes), ["Q-1", "Q-2", "Q-3", "Q-4"])
        self.assertEqual(re.findall(r'<span class="vb-q-flag">([^<]+)</span>', lanes), ["Chặn tiến độ"] + ["Không chặn tiến độ"] * 3)
        self.assertNotIn("pill", lanes)
        self.assertIn('<div class="vb-q">', board)
        block["items"].append({"id": "Q-5", "text": "Đo bằng gì?", "owner": "Kế toán"})
        self.assertIn('<div class="vb-q is-compact">', slide_markup(render("board-deck", data), "appendix"))

    # Stories v3: a field per story (the first soft accent), its priority code when the data has one, each
    # scenario a chain Given, When, Then; only the first scenario's Then is the deep block, a missing step is
    # the dashed gap box. More than three stories (or five scenarios) read as the compact list.
    def test_stories_fields_and_chains(self):
        data = self._example()
        slide = _slide(data, 4)
        story = lambda p, n: {"priority": p, "title": "Câu chuyện " + p,
                              "scenarios": [{"given": "khách mua lần đầu", "when": "đủ 30 ngày", "then": "nhận tin"}] * n}
        two = [story("P1", 2), {"title": "Nhân viên xem danh sách", "scenarios": [{"given": "mở danh sách", "when": "đầu ca", "then": None}]}]
        slide["blocks"] = [{"type": "stories", "items": two}]
        board = slide_markup(render("board-deck", data), 4)
        self.assertEqual(re.findall(r'<section class="vb-st-story([^"]*)">', board), [" is-first", ""])
        self.assertEqual(re.findall(r'<div class="vb-st-code">([^<]+)</div>', board), ["P1"])
        self.assertEqual(board.count('<li class="vb-st-chain">'), 3)
        self.assertEqual(board.count('<span class="vb-st-link"></span>'), 6)
        self.assertEqual(re.findall(r'<div class="vb-st-step is-then([^"]*)">', board), [" is-deep", "", " is-gap"])
        self.assertIn('<div class="vb-st-step is-then is-gap"><div class="vb-st-k">Thì</div><div class="vb-st-v"><span class="tag-gap">', board)
        self.assertNotIn("<svg", re.search(r'<div class="vb-st">.*', board, re.S).group(0).split("</section></div>")[0])
        slide["blocks"] = [{"type": "stories", "items": [story("P%d" % k, 1) for k in range(1, 5)]}]
        board = slide_markup(render("board-deck", data), 4)
        self.assertIn('<div class="vb-st is-compact">', board)
        self.assertNotIn("is-deep", board)

    # Defs (Fio 10/12 A): a plain list of pairs; the 112 px term track unless the longest term needs 176; from six
    # pairs two columns with rows = ceil(n / 2) (never a fixed count); a missing term or meaning is the gap form.
    def test_defs_pairs_tracks_and_columns(self):
        data = self._example()
        slide = _slide(data, 4)
        pairs = lambda n, term: [{"term": term, "meaning": "nghĩa %d" % k} for k in range(n)]
        cases = ((pairs(2, "Lần mua"), '<dl class="vb-defs">'), (pairs(2, "Cửa hàng đối chứng"), '<dl class="vb-defs is-wide-term">'),
                 (pairs(7, "Lần mua"), '<dl class="vb-defs is-two" style="--defs-rows: 4">'),
                 (pairs(9, "Lần mua"), '<dl class="vb-defs is-two" style="--defs-rows: 5">'))
        for items, head in cases:
            with self.subTest(n=len(items), term=items[0]["term"]):
                slide["blocks"] = [{"type": "defs", "items": items}]
                board = slide_markup(render("board-deck", data, styles=True), 4)
                self.assertIn(head, board)
                self.assertEqual(board.count('<div class="vb-def"><dt>'), len(items))
        slide["blocks"] = [{"type": "defs", "items": [{"term": "", "meaning": "nghĩa"}, {"term": "Lần mua"}]}]
        board = slide_markup(render("board-deck", data), 4)
        self.assertIn('<div class="vb-def"><dt><span class="tag-gap">Chưa làm rõ</span></dt><dd>nghĩa</dd></div>', board)
        self.assertIn('<div class="vb-def"><dt>Lần mua</dt><dd><span class="tag-gap">Chưa làm rõ</span></dd></div>', board)


@unittest.skipUnless(NODE, "node is required to run the renderers")
class Spec009Stage2bT019(unittest.TestCase):
    """Spec 009 stage 2b, T019: figures before/after, ratio as a precise waffle, the slide table, from data only."""

    @staticmethod
    def _example():
        return json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))

    # Figures C: a highlighted from→to pair in one unit, in the hero slot, is two columns in proportion to the
    # larger value; measured is solid, assumed dashed; kind and period come from the figures.
    def test_figures_before_after_only_for_a_highlighted_pair_in_one_unit(self):
        data = self._example()
        board = slide_markup(render("board-deck", data), 1)
        ba = re.search(r'<div class="fig-ba">.*?</div></div></div>(?=</div>)', board, re.S).group(0)
        self.assertEqual(re.findall(r'<div class="fig-ba-col (is-\w+)">', ba), ["is-measured", "is-assumed"])
        self.assertEqual(re.findall(r'style="--ba-v: ([0-9.]+)"', ba), ["0.75", "1"])
        self.assertEqual(re.findall(r'data-figure="(N-\d+)">([^<]+)<', ba), [("N-01", "18%"), ("N-02", "24%")])
        self.assertIn("đo thực tế", _text(ba))
        self.assertIn(_fig(data, "N-01")["period"], _text(ba))
        self.assertIn(_fig(data, "N-02")["period"], _text(ba))
        self.assertNotIn("18→24%", board)
        # No highlight, or two units: the pair stays one tile.
        for change in ("highlight", "unit"):
            with self.subTest(change=change):
                data = self._example()
                item = _slide(data, 1)["blocks"][0]["items"][3]
                if change == "highlight":
                    item.pop("highlight")
                else:
                    _fig(data, "N-02")["unit"] = "khách"
                board = slide_markup(render("board-deck", data), 1)
                self.assertNotIn("fig-ba", board)
                self.assertIn('class="tile-value"', board)

    # Ratio A: 100 cells; exactly the rounded value in ink (never rounded to a part); bands of rows follow `total`
    # only when it splits the ten rows evenly.
    def test_ratio_waffle_cells_and_bands(self):
        for value, total, on, bands in ((18, 5, 18, 5), (18.4, 5, 18, 5), (18.6, 2, 19, 2), (0, 10, 0, 10), (100, 5, 100, 5),
                                        (37, 4, 37, 1), (37, None, 37, 1)):
            with self.subTest(value=value, total=total):
                data = self._example()
                _fig(data, "N-01")["value"] = value
                block = _slide(data, 2)["blocks"][0]
                self.assertEqual(block["type"], "ratio")
                if total is None:
                    block.pop("total", None)
                else:
                    block["total"] = total
                board = slide_markup(render("board-deck", data), 2)
                svg = re.search(r'<svg [^>]*class="ratio-svg".*?</svg>', board, re.S).group(0)
                self.assertIn('data-on="%d"' % on, svg)
                self.assertIn('data-groups="%d"' % bands, svg)
                self.assertEqual(svg.count('class="ratio-cell is-on"'), on)
                self.assertEqual(svg.count('class="ratio-cell'), 100)
                tops = sorted({int(y) for y in re.findall(r'<rect x="0" y="(\d+)"', svg)})
                steps = [b - a for a, b in zip(tops, tops[1:])]
                self.assertEqual(steps.count(28), bands - 1)
                self.assertEqual(steps.count(20), 9 - (bands - 1))
                # The complement is drawn, never printed.
                # As a whole number: a chart tick such as "20%" elsewhere on the slide is not the complement.
                self.assertNotRegex(_text(board).replace("%d%%" % on, ""), r"(?<![\d,.])%d%%" % (100 - on))

    # Table C: a numeric column is right-aligned with a bar from 0 to its largest value; an empty cell is the gap
    # form with no bar; a column with any word draws no bar; the tech document keeps its own table.
    def test_table_bars_gaps_and_tech_grammar(self):
        data = json.loads((HERE / "fixtures" / "templates" / "blocks_gap_table.json").read_text(encoding="utf-8"))
        board = render("board-deck", data)["markup"]
        tbl = re.search(r'<div class="table-wrap vb-tbl">.*?</table>', board, re.S).group(0)
        self.assertIn('<th class="is-num" scope="col">Số khách</th>', tbl)
        self.assertEqual(re.findall(r'<td class="is-num">([^<]+)</td>', tbl), ["120", "340"])
        widths = re.findall(r'style="width: ([0-9.]+)%"', tbl)
        self.assertEqual([float(w) for w in widths], [round(120 / 340 * 100, 1), 100.0])
        self.assertIn('<td class="is-num is-gap"><span class="tag-gap">Chưa làm rõ</span></td><td class="vb-tbl-bar"></td>', tbl)
        self.assertEqual(tbl.count('<td class="is-first">'), 3)
        self.assertNotIn("vb-tbl-more", board)
        # On a slide the table's source goes to the footer, not under the table.
        self.assertIn('<p class="sources"><span class="line-label">Nguồn: </span>Số liệu giả lập</p>', board)
        self.assertNotIn('<div class="cap">', tbl)
        data["board"]["slides"][0]["blocks"][0]["rows"][1][2] = "nhiều"
        tbl = re.search(r'<div class="table-wrap vb-tbl">.*?</table>', render("board-deck", data)["markup"], re.S).group(0)
        self.assertNotIn("vb-tbl-bar", tbl)
        self.assertNotIn("is-num", tbl)
        tech = render("tech-prd", json.loads((HERE / "fixtures" / "templates" / "blocks_gap_table.json").read_text(encoding="utf-8")))["markup"]
        self.assertNotIn("vb-tbl", tech)
        self.assertIn('<div class="table-wrap"><table>', tech)

    # A long table keeps every row (code review B2 on PR 79): the deck reports a slide it cannot fit and leaves
    # no row out; test_pack's PackedBoardFitsItsFrame renders a board-only table that overflows.
    def test_table_rows_are_never_left_out(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        self.assertNotIn('hàng tiếp theo có trong bản kỹ thuật', html)
        self.assertNotRegex(html, r"rows\.slice\(0, ?7\)")


class Spec009Stage2dCarryOvers(unittest.TestCase):
    """Spec 009 stage 2d: the footer key slot and the optional block fields 2b found missing."""

    @staticmethod
    def _data(name):
        root = Path(__file__).resolve().parent.parent.parent
        path = root / "src" / "templates" / "exports" / "sample-data.json" if name == "sample" else \
            root / "scripts" / "readme_gallery_data" / f"{name}.json"
        return json.loads(path.read_text(encoding="utf-8"))

    @staticmethod
    def _foot(slide):
        m = re.search(r'<div class="foot-lines">(.*?)</div>', slide, re.S)
        return m.group(1) if m else ""

    def test_part_keys_move_to_the_footer_once(self):
        cases = [("w2", 5, ["Yếu tố cứng", "Yếu tố mềm"]), ("w3", 3, ["Nét đứt: dự kiến"]),
                 ("w3", 7, ["Ngoài dải"]), ("sample", 9, ["Hình thoi: điểm quyết định"])]
        for name, n, words in cases:
            with self.subTest(data=name, slide=n):
                slide = slide_markup(render("board-deck", self._data(name)), n)
                foot = self._foot(slide)
                self.assertEqual(foot.count('class="foot-key"'), 1)
                for w in words:
                    self.assertEqual(_text(foot).count(w), 1, w)
                self.assertNotIn("vb-foot-key", slide)
        # A part outside a slide keeps its key under the figure.
        tech = render("tech-prd", self._data("w2"))["markup"]
        self.assertNotIn('class="foot-key"', tech)

    def test_range_names_its_base_dot_in_the_footer(self):
        data = _load("valid_wave1_blocks.json")
        for n, slide in ((s["n"], s) for s in data["board"]["slides"]):
            if any(b.get("type") == "chart" and b.get("kind") == "range" and any(i.get("base_ref") for i in b.get("items", []))
                   for b in slide.get("blocks", [])):
                markup = slide_markup(render("board-deck", data), n)
                self.assertIn("Chấm: mức cơ sở", _text(self._foot(markup)))
                self.assertNotIn("cơ sở là chấm", markup)
                return
        self.skipTest("no range with a base in the fixture")

    def test_fit_zone_places_an_item(self):
        data = self._data("w3")
        fit = _slide(data, 4)["blocks"][0]
        fit["value_side"]["items"][2]["zone"] = "gains"  # "Dịch vụ" reads as products by its words
        slide = slide_markup(render("board-deck", data), 4)
        gains = re.search(r'vb-fit-zone is-gains">(.*?)</div></div>', slide, re.S).group(1)
        self.assertIn("Báo khách khi cỡ về hàng", gains)

    def test_hub_names_each_seven_s_element(self):
        board = slide_markup(render("board-deck", self._data("w2")), 5)
        self.assertEqual(re.findall(r'class="vb-hub-node-s"[^>]*>([^<]+)<', board), ["Hệ thống", "Cơ cấu", "Kỹ năng", "Nhân sự"])
        self.assertEqual(re.findall(r'class="vb-hub-core-s"[^>]*>([^<]+)<', board), ["Giá trị chung"])

    def test_pillars_total_line(self):
        board = slide_markup(render("board-deck", self._data("w2")), 7)
        line = re.search(r'<p class="vb-pillars-total">(.*?)</p>', board, re.S).group(1)
        self.assertIn('data-figure="N-w2-cost-save"', line)
        self.assertIn("lợi ích mỗi năm", _text(line))

    def test_compare_sequence_arrow(self):
        data = self._data("sample")
        board = slide_markup(render("board-deck", data), 6)
        self.assertEqual(board.count("vb-cmp-rel"), 1)
        next(b for b in _slide(data, 6)["blocks"] if b["type"] == "compare")["relation"] = "contrast"
        self.assertNotIn("vb-cmp-rel", slide_markup(render("board-deck", data), 6))

    def test_controls_threshold_dots_and_months(self):
        board = slide_markup(render("board-deck", self._data("sample")), 8)
        dots = re.search(r'<svg[^>]*class="vb-ctl-dots".*?</svg>', board, re.S).group(0)
        lit = re.search(r'<path d="([^"]*)" class="is-on"', dots).group(1)
        unlit = re.search(r'<path d="([^"]*)" class="is-off"', dots).group(1)
        self.assertEqual((lit.count("M"), unlit.count("M")), (2, 98))
        self.assertIn('aria-label="2 trên 100"', dots)
        self.assertEqual(re.findall(r'class="vb-ctl-month">([^<]+)<', board), ["Tháng 1", "Tháng 2"])
        self.assertIn("2 tháng liền", _text(board))

    def test_question_due_date_fills_the_answer_by_line(self):
        board = slide_markup(render("board-deck", self._data("sample")), "appendix")
        dues = re.findall(r'<span class="vb-q-due">(.*?)</span>(?=</div>)', board, re.S)
        self.assertIn("trả lời trước 27/11/2026", dues)
        self.assertTrue(any("tag-gap" in d for d in dues))



PRE_009 = HERE / "fixtures" / "workspace" / "pre-009-idea"
# Text-holding elements that must never render empty and visible.
_TEXT_TAGS = {"p", "li", "td", "h1", "h2", "h3", "h4", "figcaption", "dt", "dd"}
_VOID = {"br", "img", "input", "meta", "link", "hr", "col", "source", "wbr"}


class _EmptyText(HTMLParser):
    """Visible text elements (_TEXT_TAGS) that end with no text and no child element."""

    def __init__(self):
        super().__init__()
        self.stack, self.empty = [], []

    def handle_starttag(self, tag, attrs):
        if self.stack:
            self.stack[-1]["kids"] = True
        if tag not in _VOID:
            self.stack.append({"tag": tag, "attrs": dict(attrs), "kids": False, "text": ""})

    def handle_startendtag(self, tag, attrs):
        if self.stack:
            self.stack[-1]["kids"] = True

    def handle_data(self, data):
        if self.stack:
            self.stack[-1]["text"] += data

    def handle_endtag(self, tag):
        if tag in _VOID:
            return
        while self.stack:
            e = self.stack.pop()
            if self.stack:
                self.stack[-1]["text"] += e["text"]
            if e["tag"] in _TEXT_TAGS and not e["text"].strip() and not e["kids"] \
                    and e["attrs"].get("aria-hidden") != "true":
                self.empty.append((e["tag"], e["attrs"].get("class")))
            if e["tag"] == tag:
                break


class Spec009Stage2eOptionalData(unittest.TestCase):
    """Spec 009 US7: a workspace written before the feature (no section, composition, closing, name,
    publication, locator or 2d block fields) renders and packs as before; footers group sources by
    publication and the tech table shows figure names."""

    @staticmethod
    def _pre():
        return json.loads((PRE_009 / "exports" / "data.json").read_text(encoding="utf-8"))

    def test_pre_009_workspace_renders_with_no_error_and_no_empty_slot(self):  # SC-004, T036
        data = self._pre()
        gap_fields = {str(g.get("field")) for g in data["gaps"]}
        for view in ("board-deck", "tech-prd"):
            with self.subTest(view=view):
                result = render(view, data)
                markup, text = result["markup"], result["text"]
                for bad in BAD_TEXT:
                    self.assertNotIn(bad, text)
                self.assertNotIn('class="missing"', markup)
                # Every named gap is one the data records; none stands for a field the workspace could not hold.
                for field in re.findall(r'class="tag-gap">%s: ([^<]+)<' % GAP_VI, markup):
                    self.assertIn(unescape(field), gap_fields)
                parser = _EmptyText()
                parser.feed(markup)
                self.assertEqual(parser.empty, [])
                for slot in ("fig-name", "fig-code", "vb-q-due", "vb-cmp-rel", "vb-ctl-month", "layout-closing"):
                    self.assertNotIn(slot, markup)
        board = render("board-deck", data)
        # The section row keeps its height but is empty and hidden from readers when the slide names no section.
        for slide in data["board"]["slides"]:
            with self.subTest(slide=slide["n"]):
                labels = re.findall(r'<p class="slide-section"([^>]*)>(.*?)</p>', slide_markup(board, slide["n"]))
                self.assertEqual(labels, [(' aria-hidden="true"', "")])

    def test_board_footer_names_a_publication_once_with_its_locators(self):  # T035
        data = self._pre()
        for fid, loc in (("N-01", "trang 4"), ("N-11", "bảng 2"), ("N-12", "bảng 2"), ("N-26", "")):
            fig = _fig(data, fid)
            fig["publication"] = "Báo cáo khách hàng 2026"
            if loc:
                fig["locator"] = loc
        foot = Spec009Stage2dCarryOvers._foot(slide_markup(render("board-deck", data), 2))
        text = _text(foot)
        self.assertEqual(text.count("Báo cáo khách hàng 2026"), 1)
        self.assertIn("Báo cáo khách hàng 2026 (trang 4, bảng 2)", text)
        # A figure without a publication keeps its own source; one grouped under a publication drops its source.
        self.assertIn("Giám đốc bán hàng", text)
        self.assertNotIn("Đặc tả ý tưởng", text)
        self.assertNotIn("()", text)

    def test_locator_shows_only_beside_its_publication(self):
        data = self._pre()
        _fig(data, "N-01")["locator"] = "trang 4"
        text = _text(Spec009Stage2dCarryOvers._foot(slide_markup(render("board-deck", data), 2)))
        self.assertNotIn("trang 4", text)
        self.assertIn("Báo cáo khách thân thiết (hư cấu)", text)

    def test_tech_sources_group_by_publication_with_period_and_kind(self):
        data = self._pre()
        for fid in ("N-11", "N-12"):
            _fig(data, fid).update({"publication": "Báo cáo khách hàng 2026", "locator": "bảng 2"})
        markup = render("tech-prd", data)["markup"]
        lines = [_text(m) for m in re.findall(r'<p class="sources">(.*?)</p>', markup, re.S)]
        grouped = [ln for ln in lines if "Báo cáo khách hàng 2026" in ln]
        self.assertTrue(grouped)
        for ln in grouped:
            self.assertEqual(ln.count("Báo cáo khách hàng 2026"), 1)
            self.assertIn("Báo cáo khách hàng 2026 (bảng 2), 01/2026", ln)

    def test_tech_table_names_a_named_figure_once_in_its_group_row(self):  # T035, T038
        data = self._pre()
        _fig(data, "N-01")["name"] = "Tỷ lệ khách quay lại"
        markup = render("tech-prd", data)["markup"]
        table = re.search(r'<table class="figures-table">.*?</table>', markup, re.S).group(0)
        grps = [_text(g).strip() for g in re.findall(r'<tr class="fig-grp">(.*?)</tr>', table, re.S)]
        self.assertEqual(grps[0].split("  ")[0].strip().startswith("Tỷ lệ khách quay lại (%)"), True, grps[0])
        self.assertRegex(table, r'<td class="item-id"[^>]*>N-01</td>')
        self.assertRegex(table, r'<td class="item-id"[^>]*>N-02</td>')
        self.assertNotIn("Tên và mã", table)


@unittest.skipUnless(NODE, "node is required to run the renderers")
class ExampleTechOnAPhone(unittest.TestCase):
    """The worked example's tech page was wider than a 390 px phone (008 follow-ups): a bar chart's target name
    ran past the screen on one line, and an option card could not wrap its estimate badge."""

    def test_target_name_has_its_own_row_above_the_bars(self):
        # PR 80 review B1: the name sat in a fixed 2.2em band and, wrapped, ran over the first bar. It is now a
        # grid row of its own that grows with it; the bars start in the row under it.
        markup = render("tech-prd", json.loads(SHIPPED_EXAMPLE.read_text(encoding="utf-8")), styles=True)["markup"]
        bars = re.search(r'<div class="bars has-target">.*?</figure>', markup, re.S).group(0)
        self.assertNotRegex(re.search(r'<div class="bar-target-line"[^>]*>.*?</div>', bars, re.S).group(0),
                            "bar-target-label")
        label = re.search(r'<span class="bar-target-label[^"]*"[^>]*>', bars).group(0)
        self.assertRegex(label, r"--at: ?0\.\d+")
        self.assertRegex(bars, r'<div class="bar-label[^"]*" style="grid-row: ?2;')
        self.assertRegex(bars, r'<div class="bar-target" style="grid-row: ?1 / span 4"')
        shared = (build_templates.OUT_DIR / "parts" / "chart-bar.shared.css").read_text(encoding="utf-8")
        self.assertNotIn("2.2em", shared)
        self.assertRegex(shared, r"\.bar-target-label \{ grid-row: 1; grid-column: 2;")
        css = (build_templates.OUT_DIR / "parts" / "chart-bar.shared.css").read_text(encoding="utf-8")
        self.assertIn(".bar-target-label, .bar-target-label.is-far { grid-column: 2 / -1; margin: 0; "
                      "text-align: start; background: var(--surface); }", css)
        self.assertIn(".bar-value .badge-est { display: table; margin: 0.2em 0 0; }", css)

    def test_a_target_past_the_middle_names_itself_on_the_left(self):
        data = json.loads(SHIPPED_EXAMPLE.read_text(encoding="utf-8"))
        nums = {f["id"]: f for f in data["numbers"]}
        nums["N-03"]["value"] = nums["N-06"]["value"] * 0.97
        markup = render("tech-prd", data)["markup"]
        self.assertRegex(markup, r'<span class="bar-target-label is-far"')

    def test_board_hero_side_stacks_on_a_phone(self):
        # The example's board deck was 421 px wide at 390 px: hero-side kept its 2fr/1fr columns, squeezing the
        # three-layer controls band into a third of the slide.
        css = (build_templates.OUT_DIR / "parts" / "view-board.board.css").read_text(encoding="utf-8")
        narrow = at_rule_css(css, "@container slide (max-width: 680px)")
        self.assertRegex(narrow, r"\.comp-hero-side \.slide-body\.split \{ grid-template-columns: minmax\(0, 1fr\); \}")

    def test_option_cards_wrap_an_estimate_badge(self):
        css = (build_templates.OUT_DIR / "parts" / "options.tech.css").read_text(encoding="utf-8")
        self.assertIn(".opt .badge-est { max-width: 100%; white-space: normal; }", css)


class ExampleSlide3(unittest.TestCase):
    """Two older defects of the example's slide 3 (spec 009 stage 3)."""

    def test_bullet_name_on_two_lines_pushes_the_big_figure_down(self):
        board = slide_markup(render("board-deck", json.loads(SHIPPED_EXAMPLE.read_text(encoding="utf-8"))), 3)
        lab = re.search(r'<text x="0.0" y="([\d.]+)" class="vc-lb vb-bullet-label[^"]*">(.*?)</text>', board, re.S)
        lines = lab.group(2).count("<tspan")
        self.assertGreater(lines, 1)
        fig_y = float(re.search(r'<text x="0" y="([\d.]+)" class="vb-bullet-fig">', board).group(1))
        # The 40 px figure's top (baseline minus 40) stays below the name's last line (baseline plus 4).
        self.assertGreaterEqual(fig_y - 40, float(lab.group(1)) + 20 * (lines - 1) + 4)

    def test_callout_box_stays_inside_its_column(self):
        html = (build_templates.OUT_DIR / "board-deck.html").read_text(encoding="utf-8")
        rule = re.search(r"\.slide \.callout, \.slide \.callout\.is-risk \{([^}]*)\}", html).group(1)
        self.assertIn("margin: 0;", rule)
        self.assertNotIn("-4", rule)


class TechViewStage3(unittest.TestCase):
    """Spec 009 stage 3: the tech view's labels (T037) and last page (T039)."""

    def _data(self):
        return json.loads(EXAMPLE_DATA.read_text(encoding="utf-8"))

    def test_section_labels_and_based_on_names_are_vietnamese(self):  # T037, D9
        data = self._data()
        data["tech"]["sections"][0]["heading"] = "Business context"
        markup = render("tech-prd", data)["markup"]
        sec = section_markup({"markup": markup}, "sec-business-context")
        self.assertIn("<h2>Bối cảnh kinh doanh</h2>", sec)
        based = _text(re.search(r'<p class="based-on">(.*?)</p>', sec, re.S).group(1))
        self.assertIn("Vấn đề và lý do", based)
        self.assertNotIn("spec.", based)
        self.assertNotIn("Problem & Why", based)

    def test_last_page_lists_questions_then_decisions_then_the_handover(self):  # T039, FR-017
        # The shipped example: its open questions carry a blocking question and the weighed-for-you list.
        shipped = Path(__file__).resolve().parent.parent.parent / "examples" / "000-giu-chan-khach-cu" / "exports" / "data.json"
        markup = render("tech-prd", json.loads(shipped.read_text(encoding="utf-8")))["markup"]
        sec = section_markup({"markup": markup}, "sec-open-questions")
        heads = re.findall(r"<th[^>]*>([^<]*)</th>", re.search(r'<table class="doc-questions">.*?</thead>', sec, re.S).group(0))
        self.assertEqual(heads, ["Mã", "Câu hỏi", "Người trả lời", "Tiến độ"])
        self.assertRegex(sec, r'<td class="q-blocks"[^>]*>Chặn tiến độ</td>')
        self.assertLess(sec.index("doc-questions"), sec.index("doc-weighed"))
        self.assertRegex(sec, r'<li><span class="item-id">D-004</span><span class="doc-weighed-text">')
        # The board's appendix shows each weighed sentence alone and its record id beside it (spec 011 US3).
        deck = render("board-deck", json.loads(shipped.read_text(encoding="utf-8")))
        app = slide_markup(deck, "appendix")
        self.assertRegex(app, r'quét mã cuối tuần vì tăng người hỗ trợ quầy giờ cao điểm đầu thí điểm\.</div>'
                              r'<div class="vb-list-id">D-004</div>')
        self.assertNotIn("(D-004)", app)
        order =[markup.index('id="%s"' % i) for i in ("sec-open-questions", "sec-snapshot", "sec-figures")]
        self.assertEqual(order, sorted(order))
        snap = section_markup({"markup": markup}, "sec-snapshot")
        self.assertIn("<code>spec.md</code>", snap)
        self.assertNotIn('href="spec.md"', snap)


@unittest.skipUnless(NODE, "node is required to run the renderers")
class StoredAddresses(unittest.TestCase):
    """Export links show only on the hosts the stored-address policy allows (security review B3)."""

    def test_links_to_other_hosts_are_left_out_of_both_views(self):
        data = json.loads(SHIPPED_EXAMPLE.read_text(encoding="utf-8"))
        data["links"] = {"board_artifact": "https://claude.ai/public/artifacts/a1",
                         "tech_artifact": "https://claude.ai.evil.example/t",
                         "slides": "https://evil.example/docs.google.com/s",
                         "docs": "https://user@docs.google.com/document/d/1"}
        for view in ("board-deck", "tech-prd"):
            with self.subTest(view):
                markup = render(view, data)["markup"]
                hrefs = re.findall(r'href="(https:[^"]*)"', markup)
                self.assertIn("https://claude.ai/public/artifacts/a1", hrefs)
                self.assertEqual([h for h in hrefs if "evil" in h or "@" in h], [])


class DeckAloneRender(unittest.TestCase):  # spec 011 T006
    """A deck packaged without the tech document says nothing of a tech review, and every figure says what it is."""

    TECH_WORDS = ("kỹ thuật", "tech-review", "tech review", "tech team", "tech document")

    def _alone(self, language="vi"):
        data = _load("valid_deck_alone.json")
        data["idea"]["language"] = language
        for fig in data["numbers"]:
            fig["estimate"] = True  # an estimate flag means nothing without the tech document
        return data

    def test_no_text_about_a_tech_review_or_document(self):
        for language in ("vi", "en"):
            with self.subTest(language=language):
                text = _text(render("board-deck", self._alone(language))["markup"]).lower()
                for word in self.TECH_WORDS:
                    self.assertNotIn(word, text)

    def test_sources_page_lists_assumed_and_projected_figures_with_the_basis(self):
        data = self._alone()
        trace = _text(slide_markup(render("board-deck", data), "trace"))
        self.assertIn("(dự phóng; cơ sở: Chi phí thí điểm chia cho số đơn đổi trả giảm mỗi tháng)", trace)
        for fid in ("N-return-target", "N-budget", "N-payback"):
            self.assertIn(fid, trace)
        listed = trace[trace.index("Số giả định và dự phóng"):]
        self.assertNotIn("N-return-cost", listed, "a measured figure is not listed")
        self.assertNotIn("N-return-rate", listed, "a confirmed figure is not listed")

    def test_new_labels_in_both_languages(self):
        vi = _text(slide_markup(render("board-deck", self._alone()), "trace"))
        self.assertIn("người dùng xác nhận", vi.lower())
        en = _text(slide_markup(render("board-deck", self._alone("en")), "trace"))
        self.assertIn("confirmed by the user", en.lower())
        self.assertIn("(projected; basis: ", en)
        self.assertIn("Assumed and projected figures", en)

    def test_no_assumed_or_projected_figure_says_nothing_of_it(self):
        data = self._alone()
        for fig in data["numbers"]:
            fig["label"] = "measured"
            fig.pop("basis", None)
        trace = _text(slide_markup(render("board-deck", data), "trace"))
        self.assertNotIn("Số giả định và dự phóng", trace)
        self.assertNotIn("cơ sở:", trace)

    def test_with_the_tech_document_the_review_state_and_pointer_stay(self):
        board = _text(render("board-deck", _load("valid/exports/data.json"))["markup"])
        self.assertIn("Chưa qua kỹ thuật thẩm định", board)
        self.assertIn("Bảng số liệu đầy đủ nằm trong tài liệu cho đội kỹ thuật.", board)
        self.assertNotIn("Số giả định và dự phóng", board)

    def test_with_the_tech_document_only_projected_figures_are_listed(self):
        data = _load("valid/exports/data.json")
        before = _text(slide_markup(render("board-deck", data), "trace"))
        self.assertNotIn("cơ sở:", before)
        fig, other = [f for f in data["numbers"] if f["label"] == "assumed"][:2]
        fig.update(label="projected", basis="Chín tháng đầu năm")
        trace = _text(slide_markup(render("board-deck", data), "trace"))
        listed = trace[trace.index("(dự phóng; cơ sở: Chín tháng đầu năm)") - 120:]
        self.assertIn(fig["id"], listed)
        self.assertNotIn(other["id"] + ":", listed)


@unittest.skipUnless(NODE, "node is not installed; the behavioural render tests need it")
class ReviewRender(unittest.TestCase):  # spec 011 T020, contracts/review-deck.md
    """A review draws its roles in board.order, leaves out what is left out, numbers the pages as shown, and has a
    cover with the title, the period and the version, and no decision."""

    def _review(self, language="vi"):
        data = _load("valid_review/exports/data.json")
        data["idea"]["language"] = language
        return data

    def _frames(self, result):
        return re.findall(r'<div class="frame" id="slide-([^"]+)">', result["markup"])

    def test_roles_in_order_and_the_left_out_one_absent(self):
        result = render("board-deck", self._review())
        frames = self._frames(result)
        self.assertEqual(frames, ["cover", "2", "1", "3", "4", "5", "6", "7", "9", "appendix", "trace"])
        for i, fid in enumerate(frames):
            self.assertIn('<span class="pageno">%02d / %02d</span>' % (i + 1, len(frames)),
                          slide_markup(result, fid), fid)

    def test_a_review_without_order_shows_every_role(self):
        data = self._review()
        del data["board"]["order"]
        data["board"]["left_out"] = []
        frames = self._frames(render("board-deck", data))
        self.assertEqual(frames, ["cover"] + [str(n) for n in range(1, 10)] + ["appendix", "trace"])

    def test_cover_shows_title_period_and_version_and_no_decision(self):
        data = self._review()
        cover_markup = slide_markup(render("board-deck", data), "cover")
        cover = _text(cover_markup)
        self.assertIn(data["idea"]["title"], cover)
        self.assertIn("Tháng 1 đến tháng 12/2026", cover)
        self.assertIn("12/12/2026", cover)
        self.assertNotIn("cover-ask", cover_markup)
        self.assertNotIn("Quyết định cần duyệt", cover)
        self.assertNotIn("30/11/2026", cover, "real_until is not on the cover")
        data["idea"]["period"] = {"from": "2025-07", "to": "2026-06", "real_until": "2026-06-30"}
        self.assertIn("Tháng 7/2025 đến tháng 6/2026", _text(slide_markup(render("board-deck", data), "cover")))
        en = _text(slide_markup(render("board-deck", self._review("en")), "cover"))
        self.assertIn("January to December 2026", en)
        data = self._review("en")
        data["idea"]["period"] = {"from": "2025-07", "to": "2026-06", "real_until": "2026-06-30"}
        self.assertIn("July 2025 to June 2026", _text(slide_markup(render("board-deck", data), "cover")))

    def test_fallback_titles_name_the_review_roles(self):
        for language, want in (("vi", "Điều được, điều chưa được"), ("en", "What worked, what did not")):
            data = self._review(language)
            _slide(data, 5)["title"] = ""
            with self.subTest(language=language):
                self.assertIn(want, _text(slide_markup(render("board-deck", data), 5)))

    def test_pages_named_to_the_reader_follow_the_order_shown(self):
        data = self._review()
        data["gaps"] = [{"field": "Số khách của tháng 12", "slide": 1}]
        result = render("board-deck", data)
        app = _text(slide_markup(result, "appendix"))
        self.assertIn("Số khách của tháng 12 (Trang 3)", app)  # role 1 is the second slide shown
        matrix = re.search(r'<table class="trace-matrix">.*?</table>', result["markup"], re.S).group(0)
        heads = re.findall(r'<th scope="col" title="([^"]*)">([^<]*)</th>', matrix)
        self.assertEqual([h[1] for h in heads], ["2", "3", "4", "5", "6", "7", "8", "9", "PL"])
        self.assertEqual(heads[0][0], "Kết quả so với mốc so sánh")

    def test_sources_page_says_until_when_figures_are_real(self):
        data = self._review()
        self.assertIn("Số liệu thực tế tính đến 30/11/2026", _text(slide_markup(render("board-deck", data), "trace")))
        data["idea"]["period"]["real_until"] = "2026-12-31"
        self.assertNotIn("Số liệu thực tế tính đến", _text(slide_markup(render("board-deck", data), "trace")))
        en = _text(slide_markup(render("board-deck", self._review("en")), "trace"))
        self.assertIn("Figures are actual up to 30/11/2026", en)

    def test_approver_questions_are_never_drawn(self):
        data = self._review()
        markup = render("board-deck", data)["markup"]
        for q in data["board"]["questions"]:
            self.assertNotIn(q["text"], _text(markup))

    def test_a_build_deck_keeps_its_cover_with_the_decision(self):
        data = _load("valid_deck_alone.json")
        cover_markup = slide_markup(render("board-deck", data), "cover")
        self.assertIn("cover-ask", cover_markup)


if __name__ == "__main__":
    unittest.main()
