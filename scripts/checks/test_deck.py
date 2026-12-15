"""Checks for the designed board deck (spec 012: templates/exports/deck.py run by pack.py).

Run: python3 -m unittest test_deck
"""

from __future__ import annotations

import json
import re
import unittest

from test_pack import Idea, deck_alone, run

LABEL = "Ước tính chưa qua đội kỹ thuật thẩm định."


def source(body, style=".slide h2{font-size:46px}"):
    return (f"<!-- 1 | plan -->\n<style>{style}</style>\n"
            f'<section class="slide" id="slide-1"><h2>{body}</h2>'
            f'<footer class="foot"><span>{LABEL}</span><span class="page"></span></footer></section>\n')


class Designed(unittest.TestCase):
    def pack(self, idea, text, *extra):
        (idea.path / "exports" / "deck.src.html").write_text(text, encoding="utf-8")
        result = run("--idea", idea.path, *extra)
        page = idea.path / "exports" / "board-deck.html"
        return result, page.read_text(encoding="utf-8") if page.is_file() else ""

    def test_figures_come_from_the_data(self):
        with Idea() as idea:
            figure = next(n for n in idea.data()["numbers"] if n["unit"] == "%")
            result, page = self.pack(idea, source("Khách {{%s}} quay lại" % figure["id"]))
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

    def test_typed_and_left_out_figures_are_listed(self):
        with Idea() as idea:
            result, _ = self.pack(idea, source("Tăng 37 cửa hàng từ 01–06/2026, quý 2"))
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertRegex(result.stdout, r"note: typed digits, slide 1: 37 cửa\n")
            self.assertIn("note: left out", result.stdout)

    def test_an_estimate_carries_its_label_with_the_document(self):
        with Idea() as idea:
            figure = next(n["id"] for n in idea.data()["numbers"] if n.get("estimate") is True)
            text = source("{{%s}}" % figure)
            self.assertEqual(self.pack(idea, text)[0].returncode, 0)
            result, _ = self.pack(idea, text.replace(LABEL, "Nguồn"))
            self.assertIn("deck-label: slide 1 prints %s" % figure, result.stdout)
        with Idea(deck_alone) as idea:
            self.assertEqual(self.pack(idea, text.replace(LABEL, "Nguồn"))[0].returncode, 0, "no document, no label")

    def test_one_view_from_a_version_takes_its_design(self):
        with Idea() as idea:
            _, page = self.pack(idea, source("Một"))
            out = idea.path / "again.html"
            result = run("--view", "board-deck", "--data", idea.data_path, "--out", out)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(out.read_text(encoding="utf-8"), page)

    def test_a_styled_page_number_is_still_filled(self):
        with Idea() as idea:
            text = source("Một").replace('<span class="page">', '<span class="page" style="color:#fff">')
            self.assertIn('style="color:#fff">1</span>', self.pack(idea, text)[1])

    def test_a_draft_is_marked_on_every_slide(self):
        with Idea() as idea:
            text = source("Một") + source("Hai").split("</style>")[1]
            _, page = self.pack(idea, text, "--draft")
            self.assertEqual(page.count('<span class="draft-mark">Bản nháp</span>'), 2)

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

    def test_without_a_source_the_fixed_layout_is_made(self):
        with Idea() as idea:
            self.assertEqual(run("--idea", idea.path).returncode, 0)
            page = (idea.path / "exports" / "board-deck.html").read_text(encoding="utf-8")
            self.assertIn("vibebiz part:", page)


if __name__ == "__main__":
    unittest.main()
