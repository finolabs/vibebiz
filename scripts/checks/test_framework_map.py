"""Checks for the routing map between framework cards (spec 004 FR-017).

Run: python3 scripts/checks/test_framework_map.py -v
"""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import framework_map as fm  # noqa: E402


def card(cid: str, needs="[]", feeds="[]", instead="[]", revisit="[]") -> str:
    return (f"---\nid: {cid}\nname: {cid.title()}\nlens: outcome\nfills: [C]\ncore: false\n"
            f"diagram_type: none\norigin: test\nneeds: {needs}\nfeeds: {feeds}\ninstead_of: {instead}\nrevisit_when: {revisit}\n---\n\n# x\n")


class MapFixtures(unittest.TestCase):
    def folder(self, files: dict[str, str]) -> Path:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        for cid, text in files.items():
            (tmp / f"{cid}.md").write_text(text, encoding="utf-8")
        return tmp

    def test_valid_set_passes(self):
        d = self.folder({
            "a": card("a", feeds="\n  - to: b\n    passes: the root cause", instead="[c]", revisit="[C, board-changes]"),
            "b": card("b", needs="[a]"),
            "c": card("c", instead="[a]"),
        })
        self.assertEqual(fm.check(d), [])

    def test_missing_target(self):
        d = self.folder({"a": card("a", needs="[ghost]")})
        self.assertTrue(any("'ghost'" in p for p in fm.check(d)))

    def test_one_sided_instead_of(self):
        d = self.folder({"a": card("a", instead="[b]"), "b": card("b")})
        self.assertTrue(any("both sides" in p for p in fm.check(d)))

    def test_needs_cycle(self):
        d = self.folder({"a": card("a", needs="[b]"), "b": card("b", needs="[a]")})
        self.assertTrue(any("needs cycle" in p for p in fm.check(d)))

    def test_bad_revisit_value(self):
        d = self.folder({"a": card("a", revisit="[Z]")})
        self.assertTrue(any("revisit_when 'Z'" in p for p in fm.check(d)))

    def test_index_lists_cards_by_category_and_lens(self):
        d = self.folder({
            "a": card("a", feeds="\n  - to: b\n    passes: the root cause", instead="[c]"),
            "b": card("b", needs="[a]"),
            "c": card("c", instead="[a]").replace("lens: outcome", "lens: plan"),
        })
        text = fm.render_index(d)
        self.assertIn("| C | outcome | a, b |", text)
        self.assertIn("| C | plan | c |", text)
        self.assertIn("| a | outcome | C | — | c | b | — |", text)
        self.assertIn("| b | outcome | C | a | — | — | a (the root cause) |", text)

    def test_missing_link_key(self):
        d = self.folder({"a": card("a").replace("revisit_when: []\n", "")})
        self.assertTrue(any("missing link key 'revisit_when'" in p for p in fm.check(d)))


class Repository(unittest.TestCase):
    def test_shipped_map_is_valid(self):
        self.assertEqual(fm.check(), [])

    def test_doc_is_current(self):
        self.assertTrue(fm.DOC.is_file(), "run framework_map.py render")
        self.assertEqual(fm.DOC.read_text(encoding="utf-8"), fm.render(), "stale docs/framework-map.md; run framework_map.py render")

    def test_index_is_current(self):
        self.assertTrue(fm.INDEX.is_file(), "run framework_map.py render")
        self.assertEqual(fm.INDEX.read_text(encoding="utf-8"), fm.render_index(), "stale packs/framework-index.md; run framework_map.py render")

    def test_index_carries_generated_selection(self):
        """Spec 010 T008: the index's "Selection" table equals build_indexes.py's output."""
        sys.path.insert(0, str(HERE.parent))
        import build_indexes as bi
        text = fm.INDEX.read_text(encoding="utf-8")
        self.assertIn(bi.SELECTION_BEGIN, text, "no Selection table; run scripts/build_indexes.py")
        block = text[text.index(bi.SELECTION_BEGIN):text.index(bi.SELECTION_END) + len(bi.SELECTION_END)]
        self.assertEqual(block.splitlines(), bi.selection_table(), "stale Selection table; run scripts/build_indexes.py")


class VisualMap(unittest.TestCase):
    """The framework → block and layout map the pack command reads (spec 009 T024, T025, FR-027)."""

    @classmethod
    def setUpClass(cls):
        import importlib.util
        import json
        spec = importlib.util.spec_from_file_location("vibebiz_build_templates", fm.REPO / "scripts" / "build_templates.py")
        cls.build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.build)
        cls.src = cls.build.SRC_DIR / "parts" / "framework-map.json"
        cls.entries = json.loads(cls.src.read_text(encoding="utf-8"))
        cls.manifest, cls.files = cls.build.generate()

    def test_one_entry_per_card(self):
        cards = sorted(p.stem for p in fm.CARDS_DIR.glob("*.md"))
        self.assertEqual(len(cards), 41)
        self.assertEqual(sorted(self.entries), cards)

    def test_entries_name_registered_blocks_and_known_layouts(self):
        sections = ("business-context", "user-stories", "requirements", "key-entities", "success-criteria",
                    "ai-fit", "non-functional", "glossary", "open-questions", "assumptions")
        for cid, entry in self.entries.items():
            with self.subTest(card=cid):
                self.assertEqual(sorted(k for k in entry if k != "review_slides"),
                                 ["block", "composition", "slides", "tech"])
                self.assertIn(entry["block"], self.manifest["blocks"])
                self.assertIn(entry["composition"], self.build.LAYOUTS)
                self.assertIn(entry["tech"], sections)
                for key in ("slides", "review_slides"):
                    self.assertTrue(all(isinstance(n, int) and 1 <= n <= 9 for n in entry.get(key, [])))

    def test_review_slides_follow_the_categories_each_card_fills(self):  # spec 011 research R8, T021
        import package_check
        fills = {"A": ["five-whys", "fishbone", "issue-tree"], "C": ["driver-tree", "leading-lagging", "smart"],
                 "D": ["cost-of-inaction", "build-buy-partner-roi"], "K": ["pre-mortem", "assumption-map"],
                 "L": ["raci", "adkar"], "M": ["tco", "npv"], "O": ["smart", "okr"]}
        want = {}
        for code, cards in fills.items():
            for cid in cards:
                want.setdefault(cid, set()).update(int(n) for n in package_check.REVIEW_CATEGORY_SLIDES[code])
        got = {cid: set(e["review_slides"]) for cid, e in self.entries.items() if "review_slides" in e}
        self.assertEqual(got, want)
        self.assertTrue(all(e["review_slides"] == sorted(e["review_slides"]) for e in self.entries.values()
                            if "review_slides" in e))

    def test_all_nine_layouts_are_reachable(self):
        self.assertEqual(len(self.build.LAYOUTS), 9)
        self.assertEqual({e["composition"] for e in self.entries.values()}, set(self.build.LAYOUTS))

    def test_guidance_map_matches_the_map_file(self):
        """The short map in core/export-guidelines.md (the no-shell path, T032) says what the map file says."""
        import re
        text = (fm.REPO / "core" / "export-guidelines.md").read_text(encoding="utf-8")
        listed = {}
        for block, rest in re.findall(r"^- `([a-z/-]+)`: (`.+)$", text, re.M):
            for cid, layout, slides, tech in re.findall(r"`([a-z0-9-]+)` ([a-z0-9-]+), ([0-9 ]+|no slide), ([a-z-]+)", rest):
                listed[cid] = {"block": block, "composition": layout, "tech": tech,
                               "slides": [] if slides == "no slide" else [int(n) for n in slides.split()]}
        # Review roles (spec 011) are not in the short map yet; the review guidance (stage 4) carries them.
        self.assertEqual(listed, {cid: {k: v for k, v in e.items() if k != "review_slides"}
                                  for cid, e in self.entries.items()})

    def test_build_copies_the_map(self):
        self.assertEqual(self.files["parts/framework-map.json"], self.src.read_text(encoding="utf-8"))

    def test_build_refuses_an_unknown_block_or_layout(self):
        import json
        bad = dict(self.entries)
        bad["swot"] = {"block": "matrix/nope", "composition": "poster", "slides": [4], "tech": "business-context"}
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "parts").mkdir()
        (tmp / "parts" / "framework-map.json").write_text(json.dumps(bad), encoding="utf-8")
        with self.assertRaises(self.build.PartError) as err:
            self.build.framework_map_text(tmp, self.manifest)
        self.assertIn("swot names unregistered block 'matrix/nope'", str(err.exception))
        self.assertIn("swot names unknown composition 'poster'", str(err.exception))


if __name__ == "__main__":
    unittest.main()
