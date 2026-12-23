"""Checks for the designed board deck (spec 012: templates/exports/deck.py run by pack.py).

Run: python3 -m unittest test_deck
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
from pathlib import Path

from test_pack import Idea, deck_alone, run

EXPORTS = Path(__file__).resolve().parents[2] / "templates" / "exports"
LABEL = "Ước tính chưa qua kỹ thuật thẩm định."
SLOT = '<span class="estimate"></span>'


def drawn(figure):
    unit = figure["unit"]
    return "%s=%s%s%s" % (figure["id"], json.dumps(figure["value"]), "" if unit == "%" else " ", unit)


def source(body, values="", style=".slide h2{font-size:46px}"):
    return (f"<!-- 1 | plan -->\n<style>{style}</style>\n"
            f'<section class="slide" id="slide-1" data-drawn="{values}"><h2>{body}</h2>'
            f'<footer class="foot"><span>Nguồn. {SLOT}</span><span class="page"></span></footer></section>\n')


def build_page(text, figure, language):
    """(page, stops, notes) from deck.build, for one figure of the board data in `language`."""
    sys.path.insert(0, str(EXPORTS))
    try:
        import deck
    finally:
        sys.path.pop(0)
    raw = json.dumps({"idea": {"title": "x", "language": language}, "numbers": [figure]})
    return deck.build(text, raw, "", [figure["id"]])


class Designed(unittest.TestCase):
    def pack(self, idea, text, *extra):
        (idea.path / "exports" / "deck.src.html").write_text(text, encoding="utf-8")
        result = run("--idea", idea.path, *extra)
        page = idea.path / "exports" / "board-deck.html"
        return result, page.read_text(encoding="utf-8") if page.is_file() else ""

    def test_figures_come_from_the_data(self):
        with Idea(sources=("doc.src.html",)) as idea:  # --verify asks for both sources (spec 013 FR-012)
            figure = next(n for n in idea.data()["numbers"] if n["unit"] == "%")
            result, page = self.pack(idea, source("Khách {{%s}} quay lại" % figure["id"], drawn(figure)))
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("%s%% quay lại" % str(figure["value"]).replace(".", ","), page)
            self.assertIn('<span class="page">1</span>', page)
            self.assertIn("@font-face", page)
            self.assertNotIn("plan -->", page)
            block = re.search(r'id="vibebiz-data">(.*?)</script>', page, re.S)[1]
            self.assertEqual(json.loads(block), idea.data())
            self.assertEqual(run("--verify", "--idea", idea.path).returncode, 0)

    def test_a_figure_that_does_not_exist_stops(self):
        with Idea() as idea:
            before = (idea.path / "exports" / "board-deck.html").read_bytes()
            result, _ = self.pack(idea, source("{{N-999}}"))
            self.assertEqual(result.returncode, 1)
            self.assertIn("deck-figure: slide 1 N-999", result.stdout)
            self.assertEqual((idea.path / "exports" / "board-deck.html").read_bytes(), before, "no page written")

    def test_scripts_and_outside_addresses_stop(self):
        for bad in ("<script>1</script>", '<img src="https://example.test/a.png">', "<img src=//example.test/a.png>",
                    '<a href="javascript:1">x</a>', '<b onclick="x()">x</b>', '<meta http-equiv="refresh" content="0">',
                    '<i style="background:url(https://example.test/a)">x</i>'):
            with self.subTest(bad), Idea() as idea:
                result, _ = self.pack(idea, source(bad))
                self.assertEqual(result.returncode, 1)
                self.assertIn("deck-outside", result.stdout)
        with Idea() as idea:
            good = '<svg><defs><pattern id="p"/></defs><rect fill="url(#p)"/><use href="#p"/></svg>'
            self.assertEqual(self.pack(idea, source(good))[0].returncode, 0)

    def test_markup_a_browser_reads_differently_is_written_again_or_stops(self):
        for bad in ("<a href='&#106;avascript:1'>x</a>", '<svg><use href="&#104;ttps://example.test/a"/></svg>',
                    '<b style="background:u\\72l(https://example.test/a)">x</b>', "<b/onclick=1>x</b>",
                    '<svg><animate/></svg>', "</div></section><p>x</p><section><div>"):
            with self.subTest(bad), Idea() as idea:
                self.assertEqual(self.pack(idea, source(bad))[0].returncode, 1)
        with Idea() as idea:
            result, page = self.pack(idea, source("1 < 2 &lt;b&gt;"))
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("1 &lt; 2 &lt;b&gt;", page)

    def test_a_figure_stays_text(self):
        with Idea() as idea:
            figure = idea.data()["numbers"][0]
            result, _ = self.pack(idea, source("<b class={{%s}}>x</b>" % figure["id"], drawn(figure)))
            self.assertIn("deck-token: slide 1 <b> has a figure in class", result.stdout)

    def test_only_the_page_s_own_script_may_run(self):
        with Idea() as idea:
            _, page = self.pack(idea, source("Một"))
            policy = re.search(r"script-src ([^;]+);", page)[1]
            script = re.search(r"<script>(.*?)</script>", page, re.S)[1]
            digest = base64.b64encode(hashlib.sha256(script.encode("utf-8")).digest()).decode()
            self.assertEqual(policy, f"'sha256-{digest}'")

    def test_the_page_check_defines_every_function_it_calls(self):
        sys.path.insert(0, str(EXPORTS))
        try:
            import deck
        finally:
            sys.path.pop(0)
        script = deck.SCRIPT
        called = set(re.findall(r"(?<![.\w])([a-z]\w*)\(", script))
        params = re.findall(r"function \w*\(([^)]*)\)", script)
        known = set(re.findall(r"function (\w+)\(", script)) | {"function", "for", "if", "while", "return", "catch"}
        known |= set(",".join(params).split(","))
        browser = {"addEventListener", "getComputedStyle", "parseFloat"}
        self.assertEqual(called - known - browser, set())

    def test_the_deck_scrolls_freely_and_presenting_is_turned_on(self):
        with Idea() as idea:
            _, page = self.pack(idea, source("Một") + source("Hai").split("</style>")[1])
            self.assertNotIn("scroll-snap", page)
            self.assertNotIn("scrollbar-width:none", page)
            bar = re.search(r'<div class="deck-bar"><button type="button"[^>]*>Trình chiếu</button></div>', page)
            self.assertIsNotNone(bar)
            self.assertLess(bar.start(), page.index('class="frame"'), "the line stands above the first slide")
            self.assertNotRegex(page, r"<[^>]+\son[a-z]+=", "no inline handler")
            self.assertRegex(page, r"@media print\{[^\n]*\.deck-bar\{display:none\}")
            self.assertRegex(page, r"\.deck-bar button\{[^}]*font:[^}]*1[4-9]px")
            self.assertIn(".deck-bar button:focus-visible{outline:", page)
            # The frames fill the window's width at --z = innerWidth / 1280; the bar keeps 16 px from each edge.
            rule = re.search(r"\.deck-bar\{([^}]*)\}", page)[1]
            self.assertIn("margin:0 auto", rule)
            self.assertIn("max-width:calc(100% - 32px)", rule)
            self.assertNotRegex(page, r"@media print\{[^\n]*presenting", "printing ignores presenting")
        sys.path.insert(0, str(EXPORTS))
        try:
            import deck
        finally:
            sys.path.pop(0)
        raw = json.dumps({"idea": {"title": "x", "language": "en"}, "numbers": []})
        self.assertIn(">Present</button>", deck.build(source("One"), raw, "", [])[0])

    @unittest.skipUnless(shutil.which("node"), "needs Node")
    def test_keys_while_presenting(self):
        probe = self.functions("keys") + """
console.log(JSON.stringify([
  step('ArrowRight', 1, 4), step(' ', 3, 4), step('PageDown', 0, 4), step('ArrowDown', 0, 4),
  step('ArrowLeft', 0, 4), step('PageUp', 2, 4), step('ArrowUp', 2, 4), step('Home', 2, 4), step('End', 0, 4),
  step('Escape', 2, 4), step('a', 2, 4),
  nearest([[-500, 220], [240, 960], [980, 1700]], 400), nearest([[-900, -180], [-120, 600]], 400)]));"""
        self.assertEqual(self.node(probe), [2, 3, 1, 1, 0, 1, 1, 0, 3, -1, None, 1, 1])

    @unittest.skipUnless(shutil.which("node"), "needs Node")
    def test_a_connector_through_a_shape_or_a_word_is_found(self):
        probe = self.functions("crossing") + """
function diamond(x, y) { return Math.abs(x - 100) / 40 + Math.abs(y - 100) / 30 <= 1; }
function run(x0, y0, x1, y1, hidden) {
  var p = [], n = 100;
  for (var i = 0; i <= n; i++) { var x = x0 + (x1 - x0) * i / n, y = y0 + (y1 - y0) * i / n;
    p.push([x, y, !(hidden && hidden(x, y))]); }
  return p; }
var label = {l: 90, r: 130, t: 92, b: 108}, panel = {l: 0, r: 300, t: 0, b: 200};
function box(b) { return function (x, y) { return within(b, x, y); }; }
console.log(JSON.stringify([
  crosses(run(0, 100, 200, 100), diamond, 3),
  crosses(run(0, 100, 100, 100), diamond, 3),
  crosses(run(0, 100, 60, 100), diamond, 3),
  crosses(run(40, 75, 80, 75), diamond, 3),
  crosses(run(40, 75, 80, 75), box({l: 60, r: 140, t: 70, b: 130}), 3),
  crosses(run(60, 100, 160, 100, box(label)), box(label), 0),
  crosses(run(60, 100, 160, 100), box(label), 0),
  crosses(run(10, 100, 200, 100), box(panel), 3)]));"""
        self.assertEqual(self.node(probe), [True, True, False, False, True, False, True, False])

    def test_both_checks_look_for_crossings(self):
        sys.path.insert(0, str(EXPORTS))
        try:
            import deck
            import doc
        finally:
            sys.path.pop(0)
        self.assertIn("crossings(s,k)", deck.DECK_CHECK)
        self.assertIn("crossings(s,1)", doc.CHECK)
        self.assertIn("' crossing: '", deck.SHARED_SCRIPT)

    def functions(self, name):
        sys.path.insert(0, str(EXPORTS))
        try:
            import deck
        finally:
            sys.path.pop(0)
        return re.search(r"(// %s:.*?)\n// end %s" % (name, name), deck.SCRIPT, re.S)[1]

    def node(self, probe):
        out = subprocess.run(["node", "-e", probe], capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    def test_a_value_changed_since_the_slide_was_drawn_stops(self):
        with Idea() as idea:
            figure = next(n for n in idea.data()["numbers"] if n["unit"] == "%")
            text = source("{{%s}}" % figure["id"])
            self.assertIn("deck-drawn: slide 1 prints figures its data-drawn does not list: " + drawn(figure),
                          self.pack(idea, text)[0].stdout)
            old = source("Gấp đôi", drawn({**figure, "value": 99}))
            self.assertIn("deck-stale: slide 1 was drawn from %s=99" % figure["id"], self.pack(idea, old)[0].stdout)
            unit = source("Gấp đôi", drawn({**figure, "unit": "‰"}))
            self.assertIn("deck-stale: slide 1 was drawn from %s=" % figure["id"], self.pack(idea, unit)[0].stdout)

    def test_a_value_that_becomes_text_is_stale(self):
        with Idea() as idea:
            data = idea.data()
            figure = {**next(n for n in data["numbers"] if n["unit"] == "%"), "id": "N-90"}
            data["numbers"].append(figure)
            old = source("{{%s|v}}%%" % figure["id"], drawn(figure))
            figure.update(value="%s%%" % figure["value"], unit="")
            (idea.path / "exports" / "data.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertIn("deck-stale: slide 1 was drawn from %s=" % figure["id"], self.pack(idea, old)[0].stdout)

    def test_a_figure_in_a_shape_definition_stops(self):
        with Idea() as idea:
            figure = next(n for n in idea.data()["numbers"] if n["unit"] == "%")
            body = '<svg><defs><text id="rate">{{%s}}</text></defs><use href="#rate"/></svg>' % figure["id"]
            self.assertIn("deck-token: slide 1 has %s in a shape definition" % figure["id"],
                          self.pack(idea, source(body, drawn(figure)))[0].stdout)
            shown = '<svg><text id="rate">{{%s}}</text></svg><svg><use href="#rate"/></svg>' % figure["id"]
            self.assertIn("deck-markup: slide 1 has <use> of #rate", self.pack(idea, source(shown, drawn(figure)))[0].stdout)

    def test_words_in_the_style_stop(self):
        for bad in ('"{\\\n{N-999}}"', '"{" "{N-999}}"', '"14%"', "attr(id)", "var(--words)"):
            with self.subTest(bad), Idea() as idea:
                result, _ = self.pack(idea, source("Một", style="h2::after{content:%s}" % bad))
                self.assertEqual(result.returncode, 1)
                self.assertIn("deck-token: the style", result.stdout)
        for good in ('""', "''", "none", '"•"', '"\\2022"'):
            with self.subTest(good), Idea() as idea:
                style = "h2::after{content:%s;color:red}h2{align-content:center;justify-content:space-between}" % good
                self.assertEqual(self.pack(idea, source("Một", style=style))[0].returncode, 0)

    def test_a_figure_no_one_sees_is_not_printed(self):
        with Idea() as idea:
            figure = next(n for n in idea.data()["numbers"] if n["unit"] == "%")
            hidden = "<svg><title>{{%s}}</title></svg>" % figure["id"]
            result, _ = self.pack(idea, source(hidden))
            self.assertRegex(result.stdout, r"note: left out.*\b%s\b" % figure["id"])
            result, _ = self.pack(idea, source(hidden, drawn(figure)))
            self.assertIn("note: drawn only, slide 1 names but does not print: " + figure["id"], result.stdout)

    def test_a_figure_in_the_style_stops(self):
        with Idea() as idea:
            result, _ = self.pack(idea, source("Một", style='h2::after{content:"{{N-999}}"}'))
            self.assertIn("deck-token: the style holds a figure", result.stdout)

    def test_a_rounded_value_is_listed(self):
        sys.path.insert(0, str(EXPORTS))
        try:
            import deck
        finally:
            sys.path.pop(0)
        raw = json.dumps({"idea": {"title": "x"}, "numbers": [{"id": "N-1", "value": 10.125, "unit": "%"}]})
        page, stops, notes = deck.build(source("{{N-1}}", "N-1=10.125%"), raw, "", ["N-1", "N-2"])
        self.assertEqual(stops, [])
        self.assertIn("10,13%", page)
        self.assertEqual(notes, ["note: rounded, slide 1 N-1 prints as 10,13",
                                 "note: left out, figures of the board data neither printed nor in a data-drawn: N-2"])

    def test_a_figure_id_with_a_name_renders(self):  # spec 013 C2: the checker's id rule
        page, stops, _ = build_page(source("{{N-budget}}", "N-budget=40000"),
                                    {"id": "N-budget", "value": 40000, "unit": ""}, "vi")
        self.assertEqual(stops, [])
        self.assertIn("40.000", page)

    def test_a_figure_prints_with_the_separators_of_its_language(self):  # spec 013 C2: en-US is English
        page, stops, _ = build_page(source("{{N-1}}", "N-1=40000"), {"id": "N-1", "value": 40000, "unit": ""}, "en-US")
        self.assertEqual(stops, [])
        self.assertIn("40,000", page)

    def test_a_text_value_keeps_its_unit_unless_the_token_asks_for_the_value(self):  # spec 013 C2
        values = "N-1='xem' tuần"
        page, stops, _ = build_page(source("{{N-1}}|{{N-1|v}}", values), {"id": "N-1", "value": "xem", "unit": "tuần"},
                                    "vi")
        self.assertEqual(stops, [])
        self.assertIn("xem tuần|xem", page)

    def test_an_internal_name_on_a_slide_is_listed(self):  # spec 013 FR-026
        sys.path.insert(0, str(EXPORTS))
        try:
            import deck
        finally:
            sys.path.pop(0)
        raw = json.dumps({"idea": {"title": "x"}, "numbers": [{"id": "N-1", "value": "xem assumptions.md", "unit": ""}]})
        page, stops, notes = deck.build(source("Chốt D-003, COVID-19, {{N-1}}", "N-1='xem assumptions.md'"), raw, "",
                                        ["N-1"])
        self.assertEqual(stops, [])
        self.assertEqual([n for n in notes if n.startswith("note: internal name")],
                         ["note: internal name, slide 1: D-003, assumptions.md"])

    def test_typed_and_left_out_figures_are_listed(self):
        with Idea() as idea:
            result, _ = self.pack(idea, source("Tăng 37 cửa hàng từ 01–06/2026, quý 2"))
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertRegex(result.stdout, r"note: typed digits, slide 1: 37 cửa\n")
            self.assertIn("note: left out", result.stdout)

    def test_an_estimate_carries_its_label_with_the_document(self):
        with Idea() as idea:
            figure = next(n for n in idea.data()["numbers"] if n.get("estimate") is True)
            text = source("{{%s}}" % figure["id"], drawn(figure))
            result, page = self.pack(idea, text)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertEqual(page.count(LABEL), 1)
            self.assertIn("deck-label: slide 1 shows %s" % figure["id"],
                          self.pack(idea, text.replace(SLOT, ""))[0].stdout)
            self.assertIn("deck-label: slide 1 types", self.pack(idea, text.replace("Nguồn.", LABEL))[0].stdout)
        with Idea(deck_alone) as idea:
            result, page = self.pack(idea, text)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertNotIn(LABEL, page, "no document, no label")

    def test_one_view_from_a_version_takes_its_design(self):
        with Idea() as idea:
            _, page = self.pack(idea, source("Một"))
            out = idea.path / "again.html"
            result = run("--view", "board-deck", "--data", idea.data_path, "--out", out)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("note: left out", result.stdout)
            self.assertEqual(out.read_text(encoding="utf-8"), page)

    def test_a_styled_page_number_is_still_filled(self):
        with Idea() as idea:
            text = source("Một").replace('<span class="page">', '<span class="page" style="color:#fff">')
            self.assertIn('style="color:#fff">1</span>', self.pack(idea, text)[1])

    def test_a_draft_is_marked_on_every_slide(self):
        with Idea() as idea:
            text = source("Một") + source("Hai").split("</style>")[1]
            _, page = self.pack(idea, text, "--draft")
            self.assertEqual(len(re.findall(r'<span class="draft-mark" style="[^"]*!important[^"]*">Bản nháp</span>', page)), 2)

    def test_a_page_edited_by_hand_is_found(self):
        with Idea() as idea:
            _, page = self.pack(idea, source("Một"))
            (idea.path / "exports" / "board-deck.html").write_text(page.replace("Một", "Hai"), encoding="utf-8")
            result = run("--verify", "--idea", idea.path)
            self.assertEqual(result.returncode, 1)
            self.assertIn("page-edited: board-deck", result.stdout)

    def test_the_title_cannot_leave_its_element(self):
        def edit(data):
            data["idea"]["title"] = "</title><b>x"
        with Idea(edit) as idea:
            result, page = self.pack(idea, source("Một"))
            if result.returncode == 0:
                self.assertNotIn("</title><b>", page)

    def test_without_a_source_no_deck_is_made(self):  # spec 013 FR-012
        with Idea() as idea:
            page = idea.path / "exports" / "board-deck.html"
            before = page.read_bytes()
            result = run("--idea", idea.path)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("design: exports/deck.src.html is not written yet\n", result.stdout)
            self.assertNotIn("ok board-deck", result.stdout)
            self.assertEqual(page.read_bytes(), before, "an older page is neither removed nor rewritten")


if __name__ == "__main__":
    unittest.main()
