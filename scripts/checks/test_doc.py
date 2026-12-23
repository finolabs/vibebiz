"""Checks for the designed requirements document (spec 013: templates/exports/doc.py run by pack.py).

Run: python3 -m unittest test_doc
"""

from __future__ import annotations

import base64
import hashlib
import json
import re
import shutil
import subprocess
import sys
import unittest

from test_deck import EXPORTS, LABEL, SLOT, drawn, source as deck_source
from test_pack import Idea, deck_alone, run

# The text tokens of the example's document sections, in the order the command lists them.
TOKENS = ["US-1.title", "US-1.why", "US-1.1.given", "US-1.1.when", "US-1.1.then", "US-1.2.given", "US-1.2.when",
          "US-1.2.then", "US-2.title", "US-2.1.given", "US-2.1.when", "US-2.1.then", "FR-001", "FR-002", "FR-003",
          "E-1.term", "E-1.meaning", "E-2.term", "E-2.meaning", "SC-001", "SC-002", "NF-1", "T-1.term", "T-1.meaning",
          "T-2.term", "T-2.meaning", "Q-001", "Q-001.owner", "Q-002", "Q-002.owner"]
# The figures inside those recorded texts.
INSIDE = ("N-02", "N-10", "N-24", "N-26")
SOURCE = "doc.src.html"
STOP = "stop: exports/doc.src.html cannot be made into the tech document; no page written"


def mentioned(data):
    return sorted(set(re.findall(r"\b(?:FR|SC|A|Q|D)-\d+\b", json.dumps(data["tech"], ensure_ascii=False))))


def doc(data, body="", tokens=TOKENS, ids=None, style="body{font-size:16px}", nav=None, figures=INSIDE):
    """A source holding every section of the data, every token in `requirements`, and `body` after them."""
    numbers = {n["id"]: n for n in data["numbers"]}
    sections = [s["id"] for s in data["tech"]["sections"]]
    links = "".join('<a href="#%s">%s</a>' % (i, i) for i in (sections if nav is None else nav))
    held = "".join("<p>{{%s}}</p>" % t for t in tokens)
    shown = "<p>%s</p>" % " ".join(mentioned(data) if ids is None else ids)
    values = " ".join(drawn(numbers[f]) for f in figures)
    parts = []
    for sid in sections:
        inner = held + shown + body + SLOT if sid == "requirements" else "<h2>%s</h2>" % sid
        drawn_attr = ' data-drawn="%s"' % values if sid == "requirements" else ""
        parts.append('<section class="doc-section" id="%s"%s>%s</section>' % (sid, drawn_attr, inner))
    return (f"<!-- plan: one column -->\n<style>{style}</style>\n"
            f'<header class="doc-head"><h1>Tài liệu yêu cầu</h1></header>\n<nav class="doc-nav">{links}</nav>\n'
            + "\n".join(parts) + "\n")


class Designed(unittest.TestCase):
    def pack(self, idea, text, *extra):
        (idea.path / "exports" / SOURCE).write_text(text, encoding="utf-8")
        result = run("--idea", idea.path, *extra)
        page = idea.path / "exports" / "tech-prd.html"
        return result, page.read_text(encoding="utf-8") if page.is_file() else ""

    def stops(self, idea, text, line):
        before = {n: (idea.path / "exports" / n).read_bytes() for n in ("board-deck.html", "tech-prd.html")}
        result, _ = self.pack(idea, text)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn(line, result.stdout)
        self.assertIn(STOP, result.stdout)
        for name, old in before.items():
            self.assertEqual((idea.path / "exports" / name).read_bytes(), old, "no page written: " + name)

    def test_without_a_source_the_items_are_listed_and_no_document_made(self):  # spec 013 FR-012
        with Idea() as idea:
            page = idea.path / "exports" / "tech-prd.html"
            before = page.read_bytes()
            result = run("--idea", idea.path)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("design: exports/doc.src.html is not written yet\n", result.stdout)
            self.assertEqual(re.findall(r"^item: \{\{(.+)\}\}$", result.stdout, re.M), TOKENS)
            self.assertNotIn("ok tech-prd", result.stdout)
            self.assertEqual(page.read_bytes(), before, "an older page is neither removed nor rewritten")

    def test_text_and_figures_come_from_the_data(self):
        with Idea(sources=("deck.src.html",)) as idea:  # --verify asks for both sources (spec 013 FR-012)
            data = idea.data()
            result, page = self.pack(idea, doc(data))
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertNotIn("design: exports/doc.src.html", result.stdout)
            self.assertIn("<p>Hệ thống phải bỏ qua khách đã hủy nhận tin.</p>", page)
            self.assertIn("<p>Khách mua lần đầu nhận lời nhắc sau 30 ngày</p>", page)
            self.assertIn("<p>Trưởng phòng marketing</p>", page)
            self.assertIn("<p>Khoảng 40 nhân viên dùng trên điện thoại tại 6 cửa hàng.</p>", page)
            self.assertNotIn("{{", page.split('id="vibebiz-data"')[0])
            self.assertNotIn("plan: one column", page)
            self.assertNotIn('class="frame"', page)
            self.assertIn("@font-face", page)
            self.assertIn("size:A4", page)
            self.assertIn("counter(page)", page)
            block = re.search(r'id="vibebiz-data">(.*?)</script>', page, re.S)[1]
            self.assertEqual(json.loads(block), idea.data())
            policy = re.search(r"script-src ([^;]+);", page)[1]
            script = re.search(r"<script>(.*?)</script>", page, re.S)[1]
            digest = base64.b64encode(hashlib.sha256(script.encode("utf-8")).digest()).decode()
            self.assertEqual(policy, f"'sha256-{digest}'")
            self.assertIn("docCheck", script)
            self.assertEqual(run("--verify", "--idea", idea.path).returncode, 0)

    def test_recorded_text_is_escaped_and_a_user_owner_named(self):
        def edit(data):
            section = next(s for s in data["tech"]["sections"] if s["id"] == "open-questions")
            question = next(b for b in section["content"] if b["type"] == "questions")["items"][1]
            question["owner"] = "user"
            section = next(s for s in data["tech"]["sections"] if s["id"] == "requirements")
            section["content"][0]["items"][0]["text"] = "Gửi khi 1 < 2 <i>x</i>"
        with Idea(edit) as idea:
            result, page = self.pack(idea, doc(idea.data()))
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("<p>chủ ý tưởng</p>", page)
            self.assertIn("<p>Gửi khi 1 &lt; 2 &lt;i&gt;x&lt;/i&gt;</p>", page)

    def test_a_file_name_is_listed_and_an_id_is_not(self):  # spec 013 FR-026
        def edit(data):
            section = next(s for s in data["tech"]["sections"] if s["id"] == "requirements")
            section["content"][0]["items"][0]["text"] = "Ghi lại trong decisions.md"
        with Idea(edit) as idea:
            result, _ = self.pack(idea, doc(idea.data(), body="<p>Xem D-001 và spec.md</p>"))
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertEqual(re.findall(r"^note: internal name.*$", result.stdout, re.M),
                             ["note: internal name, section requirements: decisions.md, spec.md"])

    def test_a_missing_item_stops(self):
        with Idea() as idea:
            data = idea.data()
            self.stops(idea, doc(data, tokens=[t for t in TOKENS if t != "FR-002"]), "doc-missing: {{FR-002}}")
            self.stops(idea, doc(data, tokens=[t for t in TOKENS if t != "Q-001.owner"]), "doc-missing: {{Q-001.owner}}")
            self.stops(idea, doc(data, ids=[i for i in mentioned(data) if i != "SC-002"]), "doc-missing: SC-002")

    def test_an_id_only_in_the_trace_is_not_required_on_the_page(self):
        def trace(data):
            data["tech"]["sections"][0]["source_fields"] = ["FR-004"]
        with Idea(trace) as idea:
            data = idea.data()
            ids = [i for i in mentioned(data) if i != "FR-004"]
            result, _ = self.pack(idea, doc(data, ids=ids))
            self.assertNotIn("doc-missing", result.stdout)
            self.assertEqual(result.returncode, 0, result.stdout)

    def test_an_item_no_one_sees_is_missing(self):
        with Idea() as idea:
            text = doc(idea.data(), tokens=[t for t in TOKENS if t != "FR-002"],
                       body="<svg><title>{{FR-002}}</title></svg>")
            self.stops(idea, text, "doc-missing: {{FR-002}}")

    def test_sections_and_their_contents_stop(self):
        with Idea() as idea:
            data = idea.data()
            sections = [s["id"] for s in data["tech"]["sections"]]
            self.stops(idea, doc(data, nav=[s for s in sections if s != "glossary"]), "doc-section: glossary")
            twice = doc(data).replace('<section class="doc-section" id="glossary">',
                                      '<section id="glossary"></section><section class="doc-section" id="glossary">')
            self.stops(idea, twice, "doc-section: glossary")
            gone = re.sub(r'<section class="doc-section" id="glossary">.*?</section>', "", doc(data))
            self.stops(idea, gone, "doc-section: glossary")
            own = doc(data, body='<p><a href="#extra">x</a></p>') + '<section id="extra"><h2>Thêm</h2></section>\n'
            self.assertEqual(self.pack(idea, own)[0].returncode, 0)

    def test_scripts_outside_addresses_and_broken_links_stop(self):
        for bad in ("<script>1</script>", '<a href="https://example.test/a">x</a>', '<img src="x.png">',
                    '<i style="background:url(https://example.test/a)">x</i>'):
            with self.subTest(bad), Idea() as idea:
                self.stops(idea, doc(idea.data(), body=bad), "doc-outside")
        with Idea() as idea:
            self.stops(idea, doc(idea.data(), body='<a href="#nowhere">x</a>'), "doc-markup: ")

    def test_figures_follow_the_deck_s_rules(self):
        with Idea() as idea:
            data = idea.data()
            self.stops(idea, doc(data, body="{{N-999}}"), "doc-figure: ")
            self.stops(idea, doc(data, body="{{N-budget}}"), "doc-figure: ")  # spec 013 C2: any id of the checker's rule
            self.stops(idea, doc(data, figures=INSIDE[1:]), "doc-drawn: ")
            self.stops(idea, doc(data, style='h2::after{content:"14%"}'), "doc-token: the style")
            self.stops(idea, doc(data, body="<b class={{N-01}}>x</b>"), "doc-token: ")

    def test_a_dotted_figure_id_fills_and_an_unknown_one_stops(self):  # spec 013 C2: the checker's grammar has dots
        def edit(data):
            base = next(n for n in data["numbers"] if n["id"] == "N-02")
            figure = {k: v for k, v in base.items() if k != "estimate"}
            figure.update(id="N-budget.2026", value=1200, unit="triệu")
            data["numbers"].append(figure)
        with Idea(edit) as idea:
            data = idea.data()
            text = doc(data, body="<p>{{N-budget.2026}}</p>", figures=INSIDE + ("N-budget.2026",))
            result, page = self.pack(idea, text)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("1.200 triệu", page)
            self.stops(idea, doc(data, body="<p>{{N-budget.2027}}</p>"), "doc-token: ")

    def test_an_estimate_carries_its_label(self):
        with Idea() as idea:
            data = idea.data()
            estimate = next(n for n in data["numbers"] if n.get("estimate") is True)
            text = doc(data, body="<p>{{%s}}</p>" % estimate["id"], figures=INSIDE + (estimate["id"],))
            result, page = self.pack(idea, text)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertEqual(page.count(LABEL), 1)
            self.stops(idea, text.replace(SLOT, ""), "doc-label: ")

    def test_a_draft_is_marked_on_screen_once_and_on_every_sheet(self):
        with Idea() as idea:
            _, page = self.pack(idea, doc(idea.data()), "--draft")
            self.assertEqual(page.count('class="draft-mark"'), 1)
            self.assertRegex(page, r'@top-[a-z-]+\{content:"Bản nháp"')

    def test_a_page_edited_by_hand_is_found(self):
        with Idea() as idea:
            _, page = self.pack(idea, doc(idea.data()))
            (idea.path / "exports" / "tech-prd.html").write_text(page.replace("Tài liệu", "Tai lieu"), encoding="utf-8")
            result = run("--verify", "--idea", idea.path)
            self.assertEqual(result.returncode, 1)
            self.assertIn("page-edited: tech-prd", result.stdout)

    def test_one_view_takes_the_design(self):
        with Idea() as idea:
            _, page = self.pack(idea, doc(idea.data()))
            out = idea.path / "again.html"
            result = run("--view", "tech-prd", "--data", idea.data_path, "--out", out)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(out.read_text(encoding="utf-8"), page)

    def test_a_stop_in_the_deck_writes_neither_page(self):
        with Idea() as idea:
            (idea.path / "exports" / "deck.src.html").write_text(deck_source("{{N-999}}"), encoding="utf-8")
            before = (idea.path / "exports" / "tech-prd.html").read_bytes()
            result, _ = self.pack(idea, doc(idea.data()))
            self.assertEqual(result.returncode, 1)
            self.assertIn("stop: exports/deck.src.html", result.stdout)
            self.assertEqual((idea.path / "exports" / "tech-prd.html").read_bytes(), before)

    def test_without_tech_the_source_is_not_used(self):
        with Idea() as idea:
            text = doc(idea.data())
        with Idea(deck_alone) as idea:
            result, _ = self.pack(idea, text)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertNotIn("item:", result.stdout)
            self.assertNotIn("doc-", result.stdout)


class PageScript(unittest.TestCase):
    def script(self):
        sys.path.insert(0, str(EXPORTS))
        try:
            import doc as module
        finally:
            sys.path.pop(0)
        return module.SCRIPT

    def test_the_page_check_defines_every_function_it_calls(self):
        script = self.script()
        called = set(re.findall(r"(?<![.\w])([a-z]\w*)\(", script))
        params = re.findall(r"function \w*\(([^)]*)\)", script)
        known = set(re.findall(r"function (\w+)\(", script)) | {"function", "for", "if", "while", "return"}
        known |= set(",".join(params).split(","))
        browser = {"addEventListener", "getComputedStyle", "parseFloat"}
        self.assertEqual(called - known - browser, set())

    @unittest.skipUnless(shutil.which("node"), "needs Node")
    def test_figures_are_measured_on_their_right_edges(self):
        functions = re.search(r"(// figures:.*?)\n// end figures", self.script(), re.S)[1]
        probe = functions + """
console.log(JSON.stringify([
  ragged([100, 100.4, 99.8]), ragged([100, 96, 100]),
  mostly(['12', '1.250 đ', '—', '14%']), mostly(['Có', 'Không', '12']), mostly(['12'])]));"""
        out = subprocess.run(["node", "-e", probe], capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout), [False, True, True, False, False])

    @unittest.skipUnless(shutil.which("node"), "needs Node")
    def test_a_wide_element_is_named_by_its_id_or_class(self):
        named = re.search(r"^function named\(e\)\{.*\}$", self.script(), re.M)[0]

        def element(tag, ident, cls, svg):
            # An SVG element's className is an object (SVGAnimatedString); its class attribute is the text.
            name = "{baseVal: %s}" % json.dumps(cls) if svg else json.dumps(cls)
            return ("{tagName: %s, id: %s, className: %s, getAttribute: function(a){return a === 'class' ? %s : null;}}"
                    % (json.dumps(tag), json.dumps(ident), name, json.dumps(cls or None)))
        probe = named + "\nconsole.log(JSON.stringify([%s]));" % ", ".join("named(%s)" % element(*e) for e in (
            ("svg", "", "flow wide", True), ("svg", "map", "", True), ("svg", "", "", True), ("TABLE", "", "costs", False)))
        out = subprocess.run(["node", "-e", probe], capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout), ["svg.flow.wide", "svg#map", "svg", "table.costs"])


if __name__ == "__main__":
    unittest.main()
