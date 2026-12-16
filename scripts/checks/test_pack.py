"""Checks for the pack command (spec 009 T029-T031: templates/exports/pack.py and the part guides).

Run: python3 -m unittest test_pack
"""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "scripts"))
import build_templates  # noqa: E402
import package_check  # noqa: E402

PACK = ROOT / "templates" / "exports" / "pack.py"
EXAMPLE = ROOT / "examples" / "000-giu-chan-khach-cu"
REVIEW_EXAMPLE = ROOT / "examples" / "000-trinh-dien-cuoi-tuan"
PRE_009 = HERE / "fixtures" / "workspace" / "pre-009-idea"
PARTS = ROOT / "src" / "templates" / "exports" / "parts"
SUMMARY_RE = re.compile(r"^(?:ok (?:board-deck|tech-prd) \d+|[a-z-]+: .+)$")
DESIGN_DECK = "design: exports/deck.src.html is not written yet"
DESIGN_DOC = "design: exports/doc.src.html is not written yet"
DATA_RE = re.compile(r'<script type="application/json" id="vibebiz-data">(.*?)</script>', re.S)
BOTH = ("deck.src.html", "doc.src.html")


def run(*args, cwd=None):
    env = {"PATH": os.pathsep.join([str(Path(sys.executable).parent), "/usr/bin", "/bin"]), "PYTHONUTF8": "1"}
    return subprocess.run([sys.executable, "-I", str(PACK), *map(str, args)], cwd=cwd, env=env,
                          capture_output=True, text=True, timeout=120)


class Idea:
    """A copy of the shipped example idea in a temporary folder, its data editable."""

    def __init__(self, edit=None, source=EXAMPLE, sources=()):
        """`sources`: the designed sources of `source` kept in the copy (from BOTH); the others are left out, so the
        command has no page to make from them (spec 013 FR-012)."""
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "idea"
        shutil.copytree(source, self.path, ignore=shutil.ignore_patterns(*(set(BOTH) - set(sources))))
        self.data_path = self.path / "exports" / "data.json"
        if edit:
            data = json.loads(self.data_path.read_text(encoding="utf-8"))
            edit(data)
            self.data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def data(self):
        return json.loads(self.data_path.read_text(encoding="utf-8"))

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.tmp.cleanup()


def slide(data, n):
    return next(s for s in data["board"]["slides"] if s["n"] == n)


def deck_alone(data):
    """The example packaged without the tech document (spec 011): no tech key, the state not-applicable, no label;
    a card named only in a tech section is named in the appendix instead."""
    appendix = next(s for s in data["board"]["slides"] if s["n"] == "appendix")
    for section in data.pop("tech")["sections"]:
        for entry in section.get("frameworks") or ():
            if entry not in appendix.setdefault("frameworks", []):
                appendix["frameworks"].append(entry)
    data["idea"]["estimate_status"] = "not-applicable"
    for key in ("tech_artifact", "docs"):
        data["links"].pop(key, None)
    stack = [data]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            node.pop("estimate_label", None)
            stack.extend(node.values())
        elif isinstance(node, list):
            stack.extend(node)


class Shipped(unittest.TestCase):
    def test_built_pack_is_the_source_with_the_checks_written_in(self):
        built = PACK.read_text(encoding="utf-8")
        self.assertEqual(built, build_templates.pack_text())
        self.assertNotIn("\nEMBEDDED = {}\n", built)
        for name in ("frontmatter", "package_check"):
            self.assertIn(repr((HERE / (name + ".py")).read_text(encoding="utf-8")), built)

    def test_every_block_part_has_a_guide_with_its_five_sections(self):
        heads = ["Shape", "Variants", "Use when", "Fallback", "Example"]
        for folder in sorted(p for p in PARTS.iterdir() if (p / "part.json").is_file()):
            if json.loads((folder / "part.json").read_text(encoding="utf-8")).get("layer") != "block":
                continue
            with self.subTest(part=folder.name):
                guide = (folder / "guide.md").read_text(encoding="utf-8")
                self.assertEqual(re.findall(r"^## (.+)$", guide, re.M), heads)
                example = json.loads(re.search(r"```json\n(.*?)\n```", guide, re.S).group(1))
                self.assertEqual(package_check._block_problems(example) + package_check._optional_block_problems(example), [])
                built = ROOT / "templates" / "exports" / "parts" / folder.name / "guide.md"
                self.assertEqual(built.read_text(encoding="utf-8"), guide)

    def test_alternatives_carry_their_recorded_cost_or_time(self):  # code review B5, rule from 5e80f3f slide 4
        guide = (PARTS / "options" / "guide.md").read_text(encoding="utf-8")
        use = re.search(r"^## Use when\n(.*?)^## ", guide, re.M | re.S).group(1)
        self.assertRegex(use, r"time or cost figure .*for (?:each|every) alternative.*`measure`.*`ref`.*`ref_high`")
        row = next(line for line in (ROOT / "core" / "export-guidelines.md").read_text(encoding="utf-8").splitlines()
                   if line.startswith("| 4 |"))
        self.assertIn("`measure`", row, "slide 4's row points to the measure rule in the options guide")


class PackIdea(unittest.TestCase):
    def test_example_packs_with_a_summary_and_its_designed_pages(self):
        with Idea(sources=BOTH) as idea:
            before = idea.data_path.read_text(encoding="utf-8")
            r = run("--idea", idea.path)
            lines = r.stdout.splitlines()
            self.assertTrue(all(SUMMARY_RE.match(line) for line in lines), lines)
            self.assertEqual([line.split()[1] for line in lines if line.startswith("ok ")], ["board-deck", "tech-prd"])
            self.assertEqual(r.returncode, 0, lines)
            self.assertFalse([line for line in lines if line.startswith(("design:", "item:", "fit:", "map:"))], lines)
            self.assertEqual(idea.data_path.read_text(encoding="utf-8"), before, "nothing left to fill: data unchanged")
            for view in ("board-deck", "tech-prd"):
                page = (idea.path / "exports" / (view + ".html")).read_text(encoding="utf-8")
                self.assertNotIn("vibebiz part:", page, "a designed page, never the fixed layout")
                self.assertIn("ok %s %d" % (view, len(page.encode("utf-8"))), lines)

    def test_without_a_source_no_page_is_written_and_both_are_named(self):  # spec 013 FR-012
        with Idea() as idea:
            exports = idea.path / "exports"
            before = {n: (exports / n).read_bytes() for n in ("board-deck.html", "tech-prd.html")}
            r = run("--idea", idea.path)
            lines = r.stdout.splitlines()
            self.assertEqual(r.returncode, 0, lines)
            self.assertEqual(lines[:2], [DESIGN_DECK, DESIGN_DOC], lines)
            items = [line for line in lines[2:] if line.startswith("item: {{")]
            self.assertTrue(items)
            self.assertEqual(lines[2:], items, "nothing but the design lines and the document's items")
            self.assertEqual({n: (exports / n).read_bytes() for n in before}, before,
                             "older pages are neither removed nor rewritten")
        # Wrong input next to it: no older page, and still none is written.
        with Idea() as idea:
            for name in ("board-deck.html", "tech-prd.html"):
                (idea.path / "exports" / name).unlink()
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertNotIn("ok ", r.stdout)
            self.assertFalse(list((idea.path / "exports").glob("*.html")))

    def test_one_source_makes_its_page_and_names_the_other(self):  # spec 013 FR-012
        with Idea(sources=("deck.src.html",)) as idea:
            old = (idea.path / "exports" / "tech-prd.html").read_bytes()
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("ok board-deck", r.stdout)
            self.assertNotIn("ok tech-prd", r.stdout)
            self.assertIn(DESIGN_DOC + "\n", r.stdout)
            self.assertNotIn(DESIGN_DECK, r.stdout)
            self.assertRegex(r.stdout, r"(?m)^item: \{\{")
            self.assertEqual((idea.path / "exports" / "tech-prd.html").read_bytes(), old)
        with Idea(sources=("doc.src.html",)) as idea:
            old = (idea.path / "exports" / "board-deck.html").read_bytes()
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("ok tech-prd", r.stdout)
            self.assertNotIn("ok board-deck", r.stdout)
            self.assertIn(DESIGN_DECK + "\n", r.stdout)
            self.assertNotIn(DESIGN_DOC, r.stdout)
            self.assertNotRegex(r.stdout, r"(?m)^item: ")
            self.assertEqual((idea.path / "exports" / "board-deck.html").read_bytes(), old)

    def test_a_board_only_idea_is_never_asked_for_a_document(self):  # spec 013 FR-012
        with Idea(deck_alone) as idea:
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn(DESIGN_DECK, r.stdout)
            self.assertNotIn(DESIGN_DOC, r.stdout)
            self.assertNotRegex(r.stdout, r"(?m)^item: ")

    def test_deck_alone_writes_only_the_board_and_keeps_an_older_tech_page(self):  # spec 011 T005
        with Idea(deck_alone, sources=BOTH) as idea:
            old = idea.path / "exports" / "tech-prd.html"
            before = old.read_bytes()
            r = run("--idea", idea.path)
            lines = r.stdout.splitlines()
            self.assertTrue(all(SUMMARY_RE.match(line) for line in lines), lines)
            self.assertEqual([line.split()[1] for line in lines if line.startswith("ok ")], ["board-deck"], lines)
            self.assertIn("note: exports/tech-prd.html is left over from an earlier package; "
                          "this package made no tech document", lines)
            self.assertEqual(old.read_bytes(), before, "the older page is neither removed nor rewritten")
            self.assertEqual(r.returncode, 1 if any(not line.startswith(("ok ", "note: ")) for line in lines) else 0)

    def test_deck_alone_without_an_older_tech_page_says_nothing_of_it(self):  # spec 011 T005
        with Idea(deck_alone, sources=BOTH) as idea:
            (idea.path / "exports" / "tech-prd.html").unlink()
            r = run("--idea", idea.path)
            self.assertIn("ok board-deck", r.stdout)
            self.assertNotIn("tech-prd", r.stdout)
            self.assertFalse((idea.path / "exports" / "tech-prd.html").exists())

    def test_workspace_written_before_spec_009_packs_without_findings(self):  # SC-004, T036; spec 013 FR-013
        with Idea(source=PRE_009) as idea:
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            lines = r.stdout.splitlines()
            self.assertEqual(lines[:2], [DESIGN_DECK, DESIGN_DOC], lines)
            self.assertTrue(all(line.startswith("item: ") for line in lines[2:]), lines)

    def test_board_frameworks_come_from_the_slides_with_their_origins(self):  # spec 011 FR-020
        with Idea(lambda data: data["board"].pop("frameworks")) as idea:
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            data = idea.data()
            frameworks = data["board"]["frameworks"]
            ids = [f["id"] for f in frameworks]
            self.assertEqual(ids[:3], ["test-and-control-pilot", "five-whys", "jobs-to-be-done"])
            self.assertEqual(ids[-1], "assumption-map")
            self.assertEqual(len(ids), len(set(ids)))
            pre_mortem = next(f for f in frameworks if f["id"] == "pre-mortem")
            self.assertEqual((pre_mortem["name"], pre_mortem["origin"]), ("Pre-mortem", "Gary Klein"))
            self.assertEqual(pre_mortem["result"], slide(data, 8)["frameworks"][0]["result"])
            self.assertTrue(slide(data, 8)["frameworks"])  # the trace stays on the slide

        def written(data):
            data["board"]["frameworks"] = [{"id": e["id"], "name": e["name"], "origin": "Ghi tay"}
                                           for s in data["board"]["slides"] for e in s["frameworks"]]
        with Idea(written) as idea:
            run("--idea", idea.path)
            self.assertEqual({f["origin"] for f in idea.data()["board"]["frameworks"]}, {"Ghi tay"})

    def test_review_fixture_packs_its_board_alone(self):  # spec 011 T018
        with Idea(source=HERE / "fixtures" / "package" / "valid_review") as idea:
            before = idea.data()
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertEqual(r.stdout.splitlines(), [DESIGN_DECK], "a review has no document to ask for")
            self.assertEqual(slide(idea.data(), 9).get("composition"), slide(before, 9).get("composition"))

    def test_left_out_type_and_form_come_from_the_map_and_no_layout_is_filled(self):  # spec 013 FR-013
        def leave_out(data):
            s = slide(data, 2)
            del s["composition"]
            s.pop("layout", None)
            whys = next(b for b in s["blocks"] if b.get("type") == "cause" and b.get("form") == "whys")
            copies = [b for sec in data["tech"]["sections"] if isinstance(sec.get("content"), list)
                      for b in sec["content"] if b.get("mirror_of") and b.get("mirror_of") == whys.get("id")]
            for block in [whys] + copies:
                del block["type"], block["form"]
                block["framework"] = "5 Whys"  # the card's shipped name, as the block displays it
        with Idea(leave_out) as idea:
            r = run("--idea", idea.path)
            data = idea.data()
            s = slide(data, 2)
            self.assertNotIn("composition", s)
            self.assertNotIn("layout", s)
            whys = next(b for b in s["blocks"] if b.get("framework") == "5 Whys")
            self.assertEqual((whys["type"], whys["form"]), ("cause", "whys"))
            self.assertEqual([b for b in s["blocks"] if b.get("type") == "chart"][0].get("kind"), "line",
                             "a block the model typed keeps its own kind")
            self.assertEqual(slide(data, 3)["composition"], "hero-side", "a composition the model wrote stays")
            self.assertFalse(re.findall(r"(?m)^(?:stop|fit|map):.*$", r.stdout), r.stdout)

    def test_unknown_card_on_an_untyped_block_is_a_map_finding(self):
        def unknown(data):
            slide(data, 2)["blocks"].append({"framework": "no-such-card", "text": "x"})
        with Idea(unknown) as idea:
            r = run("--idea", idea.path)
            self.assertRegex(r.stdout, r"(?m)^map: slide 2 'no-such-card' has no framework-map entry")

    def test_draft_marks_the_set(self):
        with Idea() as idea:
            run("--idea", idea.path, "--draft")
            self.assertIs(idea.data()["idea"]["draft"], True)

    def test_a_failing_check_writes_no_page(self):
        def break_it(data):
            slide(data, 3)["title"] = ""
        with Idea(break_it) as idea:
            for view in ("board-deck", "tech-prd"):
                (idea.path / "exports" / (view + ".html")).unlink()
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 1)
            self.assertIn("stop: data.json fails the package check; no page written", r.stdout)
            self.assertNotIn("ok ", r.stdout)
            self.assertFalse((idea.path / "exports" / "board-deck.html").exists())

    def test_missing_links_file_waits_for_section_10(self):
        with Idea(sources=BOTH) as idea:
            (idea.path / "exports" / "links.md").unlink()
            r = run("--idea", idea.path)
            self.assertIn("links: exports/links.md is not written yet", r.stdout)
            self.assertNotIn("links-mismatch", r.stdout)
            self.assertIn("ok tech-prd", r.stdout)

    def test_a_link_in_the_idea_folder_stops_before_any_write(self):
        with Idea() as idea:
            real = idea.path.parent / "elsewhere.json"
            shutil.move(idea.data_path, real)
            idea.data_path.symlink_to(real)
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 2)
            self.assertIn("a link in the idea's folder", r.stdout)

    def test_a_page_hard_linked_elsewhere_is_replaced_not_written_through(self):  # security B1
        with Idea(sources=BOTH) as idea:
            outside = idea.path.parent / "outside.html"
            outside.write_text("someone else's file\n", encoding="utf-8")
            board = idea.path / "exports" / "board-deck.html"
            board.unlink()
            os.link(outside, board)
            r = run("--idea", idea.path)
            self.assertIn(r.returncode, (0, 1), r.stdout)
            self.assertEqual(outside.read_text(encoding="utf-8"), "someone else's file\n")
            self.assertIn("ok board-deck", r.stdout)
            self.assertEqual(os.stat(board).st_nlink, 1)

    def test_a_linked_exports_folder_stops_before_any_write(self):  # security B1
        with Idea() as idea:
            outside = idea.path.parent / "outside"
            shutil.move(idea.path / "exports", outside)
            (idea.path / "exports").symlink_to(outside)
            before = sorted(p.name for p in outside.iterdir())
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 2, r.stdout)
            self.assertIn("a link in the idea's folder", r.stdout)
            self.assertEqual(sorted(p.name for p in outside.iterdir()), before)

    def test_runs_from_the_built_package_skill(self):
        shipped = ROOT / ".plugin-skills" / "package" / "references" / "templates" / "exports" / "pack.py"
        self.assertEqual(shipped.read_text(encoding="utf-8"), PACK.read_text(encoding="utf-8"))


class ShippedExamples(unittest.TestCase):  # spec 011 T031: the committed pages are what their data makes
    def test_committed_pages_match_their_data(self):
        for example, views in ((EXAMPLE, ["board-deck", "tech-prd"]), (REVIEW_EXAMPLE, ["board-deck"])):
            with self.subTest(example=example.name):
                r = run("--verify", "--idea", example)
                self.assertEqual(r.returncode, 0, r.stdout)
                self.assertEqual([line.split()[1] for line in r.stdout.splitlines()], views)

    def test_review_example_packs_with_no_finding_and_no_tech_page(self):
        with Idea(source=REVIEW_EXAMPLE, sources=BOTH) as idea:
            before = idea.data_path.read_text(encoding="utf-8")
            r = run("--idea", idea.path)
            lines = r.stdout.splitlines()
            self.assertEqual(r.returncode, 0, lines)
            self.assertEqual([line.split()[1] for line in lines if line.startswith("ok ")], ["board-deck"], lines)
            self.assertFalse(any(line.startswith(("stop:", "fit:", "design:")) for line in lines), lines)
            self.assertEqual(idea.data_path.read_text(encoding="utf-8"), before, "nothing left to fill")
            self.assertFalse((idea.path / "exports" / "tech-prd.html").exists())


class VerifyPages(unittest.TestCase):  # spec 011 T028, FR-028: --verify finds a page edited after packaging
    def snapshot(self, idea):
        return {p.name: p.read_bytes() for p in (idea.path / "exports").iterdir() if p.is_file()}

    def test_pages_as_packaged_pass_and_nothing_is_written(self):
        with Idea(sources=BOTH) as idea:
            run("--idea", idea.path)
            before = self.snapshot(idea)
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            lines = r.stdout.splitlines()
            self.assertTrue(all(SUMMARY_RE.match(line) for line in lines), lines)
            self.assertEqual([line.split()[1] for line in lines], ["board-deck", "tech-prd"])
            self.assertEqual(self.snapshot(idea), before)

    def test_a_page_edited_by_hand_stops_with_page_edited(self):
        with Idea(sources=BOTH) as idea:
            run("--idea", idea.path)
            board = idea.path / "exports" / "board-deck.html"
            board.write_text(board.read_text(encoding="utf-8").replace("</body>", "<p>sửa tay</p></body>"),
                             encoding="utf-8")
            before = self.snapshot(idea)
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertRegex(r.stdout, r"(?m)^page-edited: board-deck ")
            self.assertNotRegex(r.stdout, r"(?m)^page-edited: tech-prd")
            self.assertRegex(r.stdout, r"(?m)^stop: ")
            self.assertEqual(self.snapshot(idea), before, "--verify writes nothing")

    def test_data_changed_after_packaging_stops_with_page_edited(self):
        with Idea(sources=BOTH) as idea:
            run("--idea", idea.path)
            data = idea.data()
            data["idea"]["title"] += " Thêm"
            idea.data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertRegex(r.stdout, r"(?m)^page-edited: board-deck ")

    def test_a_missing_page_stops_with_page_edited(self):
        with Idea(sources=BOTH) as idea:
            run("--idea", idea.path)
            (idea.path / "exports" / "tech-prd.html").unlink()
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertRegex(r.stdout, r"(?m)^page-edited: tech-prd ")

    def test_a_missing_source_is_a_finding(self):  # spec 013 FR-012
        for missing in BOTH:
            with self.subTest(missing=missing), Idea(sources=BOTH) as idea:
                run("--idea", idea.path)
                (idea.path / "exports" / missing).unlink()
                before = self.snapshot(idea)
                r = run("--verify", "--idea", idea.path)
                self.assertEqual(r.returncode, 1, r.stdout)
                self.assertIn("design: exports/%s is not written yet\n" % missing, r.stdout)
                self.assertRegex(r.stdout, r"(?m)^stop: ")
                self.assertNotRegex(r.stdout, r"(?m)^item: ")
                self.assertEqual(self.snapshot(idea), before, "--verify writes nothing")

    def test_deck_alone_checks_only_the_board(self):  # spec 013: its document is never asked for
        with Idea(deck_alone, sources=("deck.src.html",)) as idea:
            (idea.path / "exports" / "tech-prd.html").unlink()
            run("--idea", idea.path)
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertEqual([line.split()[1] for line in r.stdout.splitlines()], ["board-deck"])

    def test_an_earlier_version_packs_without_its_record_ids_on_show(self):  # code review B1, FR-030; spec 013
        with Idea(source=PRE_009) as idea:
            self.assertIn("D-003", json.dumps(slide(idea.data(), 8)["blocks"], ensure_ascii=False))
            self.assertEqual(run("--idea", idea.path).returncode, 0)
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn(DESIGN_DECK, r.stdout)
            self.assertNotIn("D-003", json.dumps(slide(idea.data(), 8)["blocks"], ensure_ascii=False))
            self.assertTrue(slide(idea.data(), 8)["source_fields"], "the trace fields stay")

    def test_data_with_no_board_view_fails_verify(self):  # code review B7, FR-028
        with Idea() as idea:
            run("--idea", idea.path)
            idea.data_path.write_text("{}\n", encoding="utf-8")
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 2, r.stdout)
            self.assertRegex(r.stdout, r"(?m)^stop: .*board")

    def test_verify_needs_the_idea_and_takes_no_other_option(self):
        for args in (("--verify",), ("--verify", "--draft", "--idea", "x"),
                     ("--verify", "--view", "board-deck", "--data", "x", "--out", "y")):
            with self.subTest(args=args):
                self.assertEqual(run(*args).returncode, 2)


class DrivePath(unittest.TestCase):
    """core/package/drive-mode.md step 3: the Drive path runs the same preparation and checks (code review B1)."""

    def test_documented_drive_command_fills_the_map_and_checks_before_the_drive_write(self):
        text = (ROOT / "core" / "package" / "drive-mode.md").read_text(encoding="utf-8")
        step = re.search(r"^3\. \*\*No HTML in Drive\*\*.*$", text, re.M).group()
        command = re.search(r"`(python3 '…/references/templates/exports/pack\.py' [^`]+)`", step).group(1)

        def untyped(data):
            whys = next(b for b in slide(data, 2)["blocks"] if b.get("type") == "cause" and b.get("form") == "whys")
            for block in [whys] + [b for sec in data["tech"]["sections"] if isinstance(sec.get("content"), list)
                                   for b in sec["content"] if b.get("mirror_of") and b.get("title") == whys.get("title")]:
                del block["type"], block["form"]
                block["framework"] = "5 Whys"
        for sources in ((), ("deck.src.html",)):
            with self.subTest(sources=sources), Idea(untyped, sources=sources) as idea:
                # The scratch copy: the idea's files as the step lists them, the new data.json in its exports folder.
                (idea.path / "exports" / "board-deck.html").unlink()
                fill = {"<scratch idea folder>": idea.path, "<data.json>": idea.data_path,
                        "<page>": idea.path / "exports" / "board-deck.html", "<view>": "board-deck"}
                args = shlex.split(command)[2:]
                args = [str(fill.get(a, a)) for a in args]
                r = run(*args)
                whys = next(b for b in slide(idea.data(), 2)["blocks"] if b.get("framework") == "5 Whys")
                self.assertEqual((whys.get("type"), whys.get("form")), ("cause", "whys"), "the Drive copy is the filled data")
                # spec 013 FR-012: the same rule as any pack, a page only from its source.
                self.assertEqual((idea.path / "exports" / "board-deck.html").exists(), bool(sources), r.stdout)
                self.assertEqual(DESIGN_DECK in r.stdout, not sources, r.stdout)


def built_pack():
    """The built pack command as a module in this process, the check modules it puts in sys.modules restored after."""
    import importlib.util
    saved = {name: sys.modules.get(name) for name in ("frontmatter", "package_check")}
    spec = importlib.util.spec_from_file_location("built_pack", PACK)
    mod = importlib.util.module_from_spec(spec)
    # No __pycache__ beside the shipped command: templates/ must stay the build's exact output.
    write, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = write
    pc = mod.checks()
    for name, old in saved.items():
        if old is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = old
    mod.checks = lambda: pc
    return mod, pc


class Proxy:
    def __init__(self, target, **over):
        self._target, self._over = target, over

    def __getattr__(self, name):
        return self._over.get(name) or getattr(self._target, name)


class PackWhileTheFolderChanges(unittest.TestCase):
    """Entries swapped while pack runs (security review B1, B2): deterministic hooks stand in for the other writer."""

    def test_a_folder_swapped_after_the_check_gets_no_write_outside(self):  # security B1
        mod, _ = built_pack()
        with Idea(sources=BOTH) as idea:
            exports, outside = idea.path / "exports", idea.path.parent / "outside"
            outside.mkdir()
            real_stat, real_replace, swapped = os.stat, os.replace, []

            def swap(path):
                if not swapped and str(path).endswith("board-deck.html"):
                    swapped.append(True)
                    os.rename(exports, idea.path / "moved")
                    os.symlink(outside, exports)

            def stat(path, *a, **kw):
                swap(path)
                return real_stat(path, *a, **kw)

            def replace(src, dst, *a, **kw):
                swap(dst)
                return real_replace(src, dst, *a, **kw)
            with unittest.mock.patch.object(os, "stat", stat), unittest.mock.patch.object(os, "replace", replace):
                try:
                    mod.pack(str(idea.path))
                except mod.Stop:
                    pass
            self.assertTrue(swapped, "the swap ran while a page was being written")
            self.assertEqual(list(outside.iterdir()), [])

    def test_the_pages_carry_the_data_that_passed_the_check(self):  # security B2
        mod, pc = built_pack()
        with Idea(sources=BOTH) as idea:
            checked = idea.data_path.read_text(encoding="utf-8")

            def check_then_swap(*a, **kw):
                problems = pc.check_path(*a, **kw)
                swapped = json.loads(checked)
                slide(swapped, 3)["title"] = "<swapped after the check>"
                idea.data_path.write_text(json.dumps(swapped, ensure_ascii=False), encoding="utf-8")
                return problems
            mod.checks = lambda: Proxy(pc, check_path=check_then_swap)
            mod.pack(str(idea.path))
            for view in ("board-deck", "tech-prd"):
                page = (idea.path / "exports" / (view + ".html")).read_text(encoding="utf-8")
                self.assertEqual(json.loads(DATA_RE.search(page).group(1)), json.loads(checked), view)

    def test_an_idea_folder_given_as_a_link_is_refused(self):  # PR 79 security B1
        mod, _ = built_pack()
        with Idea() as idea:
            link = idea.path.parent / "linked"
            link.symlink_to(idea.path, target_is_directory=True)
            before = {p.name: p.read_bytes() for p in (idea.path / "exports").iterdir() if p.is_file()}
            with self.assertRaises(mod.Stop):
                mod.pack(str(link))
            self.assertEqual({p.name: p.read_bytes() for p in (idea.path / "exports").iterdir() if p.is_file()}, before)

    def test_the_check_reads_the_pinned_folder_not_the_path_again(self):  # PR 79 security B1
        mod, _ = built_pack()
        with Idea() as idea:
            moved = idea.path.parent / "moved"
            with mod.Folder(str(idea.path)) as root, mod.Folder("exports", root) as exports:
                os.rename(idea.path, moved)
                shutil.copytree(moved, idea.path)
                (idea.path / "coverage.md").write_text("---\nbroken: [\n---\n", encoding="utf-8")
                (idea.path / "exports" / "links.md").unlink()
                lines, _ = mod.pack_in(root, exports, False)
            self.assertFalse([line for line in lines if line.startswith(("unreadable", "stop", "links"))], lines)
            self.assertTrue((moved / "exports" / "board-deck.html").exists())

    def test_the_check_reads_the_pinned_exports_folder(self):  # PR 79 re-review 1, security 3
        mod, _ = built_pack()
        with Idea() as idea:
            exports_path, moved = idea.path / "exports", idea.path / "moved-exports"
            with mod.Folder(str(idea.path)) as root, mod.Folder("exports", root) as exports:
                os.rename(exports_path, moved)
                shutil.copytree(moved, exports_path)
                (exports_path / "links.md").unlink()
                (exports_path / "stray.txt").write_text("x", encoding="utf-8")
                lines, _ = mod.pack_in(root, exports, False)
            self.assertFalse([line for line in lines if line.startswith(("unreadable", "stop", "links",
                                                                         "unexpected-export"))], lines)
            self.assertTrue((moved / "board-deck.html").exists())

    def test_a_page_larger_than_the_input_limit_reads_back(self):  # PR 79 code review B3
        mod, _ = built_pack()
        with tempfile.TemporaryDirectory() as tmp:
            page = "<p>" + "x" * (mod.MAX_INPUT_BYTES + 1024) + "</p>"
            with mod.Folder(tmp) as folder:
                folder.write("board-deck.html", page)
            self.assertEqual((Path(tmp) / "board-deck.html").read_text(encoding="utf-8"), page)


class PackBoundedInput(unittest.TestCase):
    """Workspace input is read only as plain files, within the check's size and depth limits (security B4)."""

    def _working(self, tmp):
        folder = Path(tmp) / "work"
        (folder / "blocks").mkdir(parents=True)
        (folder / "page.json").write_text(json.dumps({"topics": [{"id": "a", "blocks": ["a-1"]}]}), encoding="utf-8")
        (folder / "figures.json").write_text("[]", encoding="utf-8")
        (folder / "blocks" / "a-1.json").write_text(json.dumps({"type": "text", "text": "x"}), encoding="utf-8")
        return folder

    def test_a_special_file_in_the_working_folder_does_not_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self._working(tmp)
            (folder / "blocks" / "a-1.json").unlink()
            os.mkfifo(folder / "blocks" / "a-1.json")
            env = {"PATH": os.pathsep.join([str(Path(sys.executable).parent), "/usr/bin", "/bin"]), "PYTHONUTF8": "1"}
            try:
                r = subprocess.run([sys.executable, "-I", str(PACK), "--view", "working-page", "--data", str(folder),
                                    "--out", str(Path(tmp) / "page.html")], env=env, capture_output=True, text=True,
                                   timeout=20)
            except subprocess.TimeoutExpired:
                self.fail("pack blocked on a special file")
            self.assertEqual(r.returncode, 2, r.stdout)
            self.assertIn("not a plain file", r.stdout)

    def test_working_page_input_is_bounded_in_total(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self._working(tmp)
            pad = "x" * (3 * 1024 * 1024)
            (folder / "figures.json").write_text(json.dumps([{"id": "f1", "note": pad}]), encoding="utf-8")
            (folder / "blocks" / "a-1.json").write_text(json.dumps({"type": "text", "text": pad}), encoding="utf-8")
            r = run("--view", "working-page", "--data", folder, "--out", Path(tmp) / "page.html")
            self.assertEqual(r.returncode, 2, r.stdout)
            self.assertIn("larger than", r.stdout)
            self.assertFalse((Path(tmp) / "page.html").exists())

    def test_an_oversized_or_too_deep_data_file_is_refused_before_rendering(self):
        with Idea() as idea, tempfile.TemporaryDirectory() as tmp:
            data = idea.data()
            for name, edit in (("big", lambda d: d["idea"].update(note="x" * (6 * 1024 * 1024))),
                               ("deep", lambda d: d["idea"].update(note=json.loads("[" * 80 + "]" * 80)))):
                with self.subTest(name):
                    copy = json.loads(json.dumps(data))
                    edit(copy)
                    path = Path(tmp) / (name + ".json")
                    path.write_text(json.dumps(copy), encoding="utf-8")
                    r = run("--view", "board-deck", "--data", path, "--out", Path(tmp) / (name + ".html"))
                    self.assertEqual(r.returncode, 2, r.stdout)
                    self.assertFalse((Path(tmp) / (name + ".html")).exists())


class ViewReviewClaim(unittest.TestCase):  # security review B1, FR-023: an archived set reissued keeps no false claim
    ENTRY = ("\n## D-090 — Kỹ thuật xem lại ước tính\n\n- date: 2026-11-20\n- type: tech-review\n"
             "- text: Nhóm kỹ thuật giữ nguyên các ước tính.\n- reason: Người dùng báo lại\n")

    def archived(self, idea, decision):
        data = idea.data()
        data["idea"]["estimate_status"] = "tech-reviewed"
        old = idea.path / "exports" / "history" / "2026-11-01"
        old.mkdir(parents=True)
        (old / "data.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        shutil.copy(EXAMPLE / "exports" / "doc.src.html", old / "doc.src.html")
        with open(idea.path / "decisions.md", "a", encoding="utf-8") as f:
            f.write(decision)
        return run("--view", "tech-prd", "--data", old / "data.json", "--out", idea.path / "scratch.html")

    def test_a_claim_with_no_decision_entry_is_refused(self):
        with Idea() as idea:
            r = self.archived(idea, "\n## Ví dụ ghi chép\n\n- type: tech-review\n")
            self.assertEqual(r.returncode, 2, r.stdout)
            self.assertIn("false-review", r.stdout)
            self.assertFalse((idea.path / "scratch.html").exists())

    def test_a_claim_with_its_decision_is_reissued(self):
        with Idea() as idea:
            r = self.archived(idea, self.ENTRY)
            self.assertEqual(r.returncode, 0, r.stdout)


class PackStoredAddresses(unittest.TestCase):
    """Export links follow the stored-address policy in every path (security B3)."""

    def test_view_refuses_a_link_to_another_host(self):
        with Idea() as idea, tempfile.TemporaryDirectory() as tmp:
            data = idea.data()
            data["links"]["board_artifact"] = "https://claude.ai.evil.example/a"
            path = Path(tmp) / "data.json"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            r = run("--view", "board-deck", "--data", path, "--out", Path(tmp) / "board.html")
            self.assertEqual(r.returncode, 2, r.stdout)
            self.assertIn("bad-link: links.board_artifact", r.stdout)
            self.assertFalse((Path(tmp) / "board.html").exists())

    def test_idea_reports_a_link_to_another_host(self):
        def evil(data):
            data["links"]["docs"] = "https://docs.google.com.evil.example/d"
        with Idea(evil) as idea:
            r = run("--idea", idea.path)
            self.assertIn("bad-link: links.docs", r.stdout)
            self.assertNotIn("ok board-deck", r.stdout)


class ViewNeedsItsSource(unittest.TestCase):  # spec 013 FR-012: --view makes a page only from its source
    def test_a_view_without_its_source_writes_nothing(self):
        for view, source in (("board-deck", "deck.src.html"), ("tech-prd", "doc.src.html")):
            with self.subTest(view=view), Idea() as idea:
                out = idea.path / "scratch.html"
                r = run("--view", view, "--data", idea.data_path, "--out", out)
                self.assertEqual(r.returncode, 1, r.stdout)
                self.assertIn("design: exports/%s is not written yet\n" % source, r.stdout)
                self.assertNotIn("ok ", r.stdout)
                self.assertFalse(out.exists())
            # Wrong input next to it: with the source beside the data, the page is made.
            with self.subTest(view=view, source=True), Idea(sources=(source,)) as idea:
                out = idea.path / "scratch.html"
                r = run("--view", view, "--data", idea.data_path, "--out", out)
                self.assertEqual(r.returncode, 0, r.stdout)
                self.assertRegex(r.stdout, r"(?m)^ok %s \d+$" % view)
                self.assertTrue(out.exists())

    def test_a_document_view_of_a_board_only_idea_is_refused(self):
        with Idea(deck_alone, sources=BOTH) as idea:
            out = idea.path / "scratch.html"
            r = run("--view", "tech-prd", "--data", idea.data_path, "--out", out)
            self.assertEqual(r.returncode, 2, r.stdout)
            self.assertRegex(r.stdout, r"(?m)^stop: .*no tech")
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
