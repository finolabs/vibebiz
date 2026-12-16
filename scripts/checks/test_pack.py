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


def run(*args, cwd=None):
    env = {"PATH": os.pathsep.join([str(Path(sys.executable).parent), "/usr/bin", "/bin"]), "PYTHONUTF8": "1"}
    return subprocess.run([sys.executable, "-I", str(PACK), *map(str, args)], cwd=cwd, env=env,
                          capture_output=True, text=True, timeout=120)


class Idea:
    """A copy of the shipped example idea in a temporary folder, its data editable."""

    def __init__(self, edit=None, source=EXAMPLE):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "idea"
        # The fixed layout is under test here; test_deck covers the designed deck.
        shutil.copytree(source, self.path, ignore=shutil.ignore_patterns("deck.src.html", "doc.src.html"))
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
    def test_example_packs_with_a_summary_and_the_builds_pages(self):
        with Idea() as idea:
            before = idea.data_path.read_text(encoding="utf-8")
            r = run("--idea", idea.path)
            lines = r.stdout.splitlines()
            self.assertTrue(all(SUMMARY_RE.match(line) for line in lines), lines)
            self.assertEqual([line.split()[1] for line in lines if line.startswith("ok ")], ["board-deck", "tech-prd"])
            self.assertEqual(r.returncode, 1 if any(not line.startswith(("ok ", "design: ", "item: ")) for line in lines) else 0)
            self.assertEqual(idea.data_path.read_text(encoding="utf-8"), before, "nothing left to fill: data unchanged")
            for view in ("board-deck", "tech-prd"):
                page = (idea.path / "exports" / (view + ".html")).read_text(encoding="utf-8")
                self.assertEqual(page, build_templates.assemble(view, before))
                self.assertIn("ok %s %d" % (view, len(page.encode("utf-8"))), lines)

    def test_deck_alone_writes_only_the_board_and_keeps_an_older_tech_page(self):  # spec 011 T005
        with Idea(deck_alone) as idea:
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
        with Idea(deck_alone) as idea:
            (idea.path / "exports" / "tech-prd.html").unlink()
            r = run("--idea", idea.path)
            self.assertIn("ok board-deck", r.stdout)
            self.assertNotIn("tech-prd", r.stdout)
            self.assertFalse((idea.path / "exports" / "tech-prd.html").exists())

    def test_footer_that_may_not_fit_is_in_the_summary(self):
        def long_sources(data):
            figs = [f["id"] for f in data["numbers"]][:6]
            for i, fid in enumerate(figs):
                next(f for f in data["numbers"] if f["id"] == fid)["source"] = "Báo cáo nội bộ số %d về khách hàng thân thiết" % i
            slide(data, 4)["message"] = " ".join("{{%s}}" % f for f in figs)
        with Idea(long_sources) as idea:
            r = run("--idea", idea.path)
            self.assertRegex(r.stdout, r"(?m)^fit: slide 4 footer may run past its one line, about \d+ px over")
            self.assertIn("ok board-deck", r.stdout, "a fit finding still writes the pages")

    def test_sources_of_one_publication_count_once_in_the_footer_fit(self):  # spec 009 T035
        def one_publication(data):
            figs = [f["id"] for f in data["numbers"]][:6]
            for i, fid in enumerate(figs):
                next(f for f in data["numbers"] if f["id"] == fid).update({
                    "source": "Báo cáo nội bộ số %d về khách hàng thân thiết" % i,
                    "publication": "Báo cáo khách hàng 2026", "locator": "trang %d" % (i // 3 + 1)})
            slide(data, 4)["message"] = " ".join("{{%s}}" % f for f in figs)
        with Idea(one_publication) as idea:
            r = run("--idea", idea.path)
            self.assertNotRegex(r.stdout, r"(?m)^fit: slide 4 footer")

    def test_workspace_written_before_spec_009_packs_without_findings(self):  # SC-004, T036
        with Idea(source=PRE_009) as idea:
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            lines = r.stdout.splitlines()
            self.assertEqual([line.split()[1] for line in lines if line.startswith("ok ")], ["board-deck", "tech-prd"])
            self.assertTrue(all(line.startswith(("ok ", "design: ", "item: ")) for line in lines), lines)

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

    def test_left_out_type_form_and_composition_come_from_the_map(self):
        def leave_out(data):
            s = slide(data, 2)
            del s["composition"]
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
            # 5 Whys' title-rail holds two blocks and this slide has three: the next card, Jobs to be done, fits.
            self.assertEqual(s["composition"], "split-50")
            whys = next(b for b in s["blocks"] if b.get("framework") == "5 Whys")
            self.assertEqual((whys["type"], whys["form"]), ("cause", "whys"))
            self.assertEqual([b for b in s["blocks"] if b.get("type") == "chart"][0].get("kind"), "line",
                             "a block the model typed keeps its own kind")
            self.assertNotIn("stop:", r.stdout)
            self.assertIn("ok board-deck", r.stdout)
            self.assertEqual(slide(data, 3)["composition"], "hero-side", "a composition the model wrote stays")

    def test_composition_comes_only_from_a_card_whose_layout_fits_the_blocks(self):  # SC-004
        def leave_out(data):
            for n in (1, 2, 4):
                del slide(data, n)["composition"]
            # Slide 2 with the trend chart moved off it: two blocks, which 5 Whys' title-rail holds.
            two = slide(data, 2)
            two["blocks"] = [b for b in two["blocks"] if b.get("type") != "chart"]
        with Idea(leave_out) as idea:
            run("--idea", idea.path)
            data = idea.data()
            self.assertEqual(slide(data, 2)["composition"], "title-rail")
            # Slide 1 has no slope chart, the block Test and control pilot's annotated layout is drawn for; slide 4
            # has only the options block, with nothing for bento's side column: both follow their hero.
            self.assertNotIn("composition", slide(data, 1))
            self.assertNotIn("composition", slide(data, 4))

    def test_a_review_places_cards_by_role(self):  # spec 011 T021
        def edit(data):
            four = slide(data, 4)
            del four["composition"]
            # cost-of-inaction sits on build slide 4 but not on review role 4; smart is on review role 4.
            four["frameworks"] = [{"id": "cost-of-inaction", "name": "Cost of inaction"},
                                  {"id": "smart", "name": "SMART goals"}]
            four["blocks"] = [{"type": "chart", "kind": "waterfall", "source": "x", "period": "2026",
                               "items": [{"ref": "N-17", "caption": "a"}, {"ref": "N-19", "caption": "b"}]},
                              {"type": "chart", "kind": "bullet", "source": "x", "period": "2026",
                               "items": [{"label": "c", "actual_ref": "N-15", "target_ref": "N-16"}]}]
            five = slide(data, 5)
            del five["composition"]
            # swot has no review role: it falls back to the appendix and lays out nothing on a review slide.
            five["frameworks"] = [{"id": "swot", "name": "SWOT"}]
            five["blocks"].append({"type": "matrix", "form": "quadrant", "quadrants": ["a", "b", "c", "d"]})
            five["blocks"].append({"type": "text", "text": "e"})
        with Idea(edit, source=HERE / "fixtures" / "package" / "valid_review") as idea:
            run("--idea", idea.path)
            data = idea.data()
            self.assertEqual(slide(data, 4)["composition"], "hero-side")
            self.assertNotIn("composition", slide(data, 5))

    def test_review_fixture_packs_its_board_alone(self):  # spec 011 T018
        with Idea(source=HERE / "fixtures" / "package" / "valid_review") as idea:
            r = run("--idea", idea.path)
            self.assertNotIn("stop:", r.stdout)
            self.assertEqual([line.split()[1] for line in r.stdout.splitlines() if line.startswith("ok ")],
                             ["board-deck"])
            # The proposal shows its options beside the deadline, never stacked over it (T022).
            self.assertEqual(slide(idea.data(), 9)["composition"], "hero-side")
            self.assertNotIn("fit:", r.stdout)

    def test_slide_likely_to_overflow_is_in_the_summary(self):
        def crowd(data):
            two = slide(data, 2)
            two["composition"] = "hero-side"
            for b in two["blocks"]:
                b.pop("place", None)
                if b.get("type") == "cause" and b.get("form") == "forces":
                    b["place"] = "hero"  # both causes stacked in the hero column, 492 px before fitting
        with Idea(crowd) as idea:
            r = run("--idea", idea.path)
            self.assertRegex(r.stdout, r"(?m)^fit: slide 2 body may run below the content area \(y 304 to 648\), "
                                       r"about \d+ px too tall at 80% type")
            self.assertNotRegex(r.stdout, r"(?m)^fit: slide [013-9] body")
            self.assertIn("ok board-deck", r.stdout, "a fit finding still writes the pages")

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
        with Idea() as idea:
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
        with Idea() as idea:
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
        with Idea(source=REVIEW_EXAMPLE) as idea:
            before = idea.data_path.read_text(encoding="utf-8")
            r = run("--idea", idea.path)
            lines = r.stdout.splitlines()
            self.assertEqual(r.returncode, 0, lines)
            self.assertEqual([line.split()[1] for line in lines], ["board-deck"], lines)
            self.assertFalse(any(line.startswith(("stop:", "fit:")) for line in lines), lines)
            self.assertEqual(idea.data_path.read_text(encoding="utf-8"), before, "nothing left to fill")
            self.assertFalse((idea.path / "exports" / "tech-prd.html").exists())


class VerifyPages(unittest.TestCase):  # spec 011 T028, FR-028: --verify finds a page edited after packaging
    def snapshot(self, idea):
        return {p.name: p.read_bytes() for p in (idea.path / "exports").iterdir() if p.is_file()}

    def test_pages_as_packaged_pass_and_nothing_is_written(self):
        with Idea() as idea:
            run("--idea", idea.path)
            before = self.snapshot(idea)
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            lines = r.stdout.splitlines()
            self.assertTrue(all(SUMMARY_RE.match(line) for line in lines), lines)
            self.assertEqual([line.split()[1] for line in lines], ["board-deck", "tech-prd"])
            self.assertEqual(self.snapshot(idea), before)

    def test_a_page_edited_by_hand_stops_with_page_edited(self):
        with Idea() as idea:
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
        with Idea() as idea:
            run("--idea", idea.path)
            data = idea.data()
            slide(data, 3)["message"] += " Thêm."
            idea.data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertRegex(r.stdout, r"(?m)^page-edited: board-deck ")

    def test_a_missing_page_stops_with_page_edited(self):
        with Idea() as idea:
            run("--idea", idea.path)
            (idea.path / "exports" / "tech-prd.html").unlink()
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertRegex(r.stdout, r"(?m)^page-edited: tech-prd ")

    def test_deck_alone_checks_only_the_board(self):
        with Idea(deck_alone) as idea:
            (idea.path / "exports" / "tech-prd.html").unlink()
            run("--idea", idea.path)
            r = run("--verify", "--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertEqual([line.split()[1] for line in r.stdout.splitlines()], ["board-deck"])

    def test_an_earlier_version_packs_and_verifies_without_its_record_ids_on_show(self):  # code review B1, FR-030
        with Idea(source=PRE_009) as idea:
            self.assertEqual(run("--idea", idea.path).returncode, 0)
            self.assertEqual(run("--verify", "--idea", idea.path).returncode, 0)
            page = (idea.path / "exports" / "board-deck.html").read_text(encoding="utf-8")
            self.assertNotIn("Cost &amp; Risk, D-003", page)
            self.assertNotIn("Cost & Risk, D-003", page)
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
        with Idea(untyped) as idea:
            # The scratch copy: the idea's files as the step lists them, the new data.json in its exports folder.
            (idea.path / "exports" / "board-deck.html").unlink()
            fill = {"<scratch idea folder>": idea.path, "<data.json>": idea.data_path,
                    "<page>": idea.path / "exports" / "board-deck.html", "<view>": "board-deck"}
            args = shlex.split(command)[2:]
            args = [str(fill.get(a, a)) for a in args]
            r = run(*args)
            manifest = json.loads((ROOT / "templates" / "exports" / "parts" / "manifest.json").read_text(encoding="utf-8"))
            page = (idea.path / "exports" / "board-deck.html").read_text(encoding="utf-8")
            self.assertIn("vibebiz part: %s" % manifest["blocks"]["cause/whys"][-1], page, r.stdout)
            whys = next(b for b in slide(idea.data(), 2)["blocks"] if b.get("framework") == "5 Whys")
            self.assertEqual((whys.get("type"), whys.get("form")), ("cause", "whys"), "the Drive copy is the filled data")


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
        with Idea() as idea:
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
        with Idea() as idea:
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
                self.assertEqual(page, build_templates.assemble(view, checked), view)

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


NODE = shutil.which("node")
CDP =os.environ.get("FNL_CHROMIUM_CDP", "http://127.0.0.1:9223")


def _chromium():
    """Whether the shared Chromium answers; the grid check never launches a browser of its own."""
    import urllib.request
    try:
        with urllib.request.urlopen(CDP + "/json/version", timeout=3) as res:
            return res.status == 200
    except OSError:
        return False


@unittest.skipUnless(NODE and _chromium(), "the grid check needs node and the shared Chromium (FNL_CHROMIUM_CDP)")
class PackedBoardFitsItsFrame(unittest.TestCase):
    """The board deck pack writes renders every slide in its 720 px frame (SC-004; grid_check.js frame checks)."""

    def _frame_errors(self, idea):
        page = idea.path / "exports" / "board-deck.html"
        r = subprocess.run([NODE, str(HERE / "grid_check.js"), str(page), str(idea.data_path), "--tmp", idea.tmp.name],
                           capture_output=True, text=True, timeout=180)
        result = json.loads(r.stdout)
        self.assertNotIn("error", result)
        return [(s["id"], f["check"], f["error"]) for s in result["slides"] for f in s["frame"]]

    def test_workspace_written_before_spec_009_packs_to_a_board_with_no_frame_error(self):  # SC-004, T036
        with Idea(source=PRE_009) as idea:
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertEqual(self._frame_errors(idea), [])

    def test_a_board_only_table_that_overflows_keeps_every_row_and_is_reported(self):  # code review B2
        long = "Cửa hàng ở khu dân cư đông, khách quen mua lại sau ba mươi ngày, nhân viên nhắc qua ứng dụng chat"

        def crowd(data):
            s = slide(data, 4)
            s["blocks"].append({"type": "table", "title": "So sánh chi tiết", "columns": ["Phương án", "Chi phí",
                                "Thời gian", "Ghi chú"],
                                "rows": [["Phương án %d" % i, long, long, long] for i in range(1, 6)]})
        with Idea(crowd) as idea:
            run("--idea", idea.path)
            errors = [(s, c, e) for s, c, e in self._frame_errors(idea) if s == "slide-4"]
            self.assertFalse([e for _, c, e in errors if "rows hidden" in e], "no row of a board table is left out")
            self.assertIn(("slide-4", "body", "overfull: the body runs below the content box"), errors)

    def test_shipped_example_board_has_no_frame_error(self):
        with Idea() as idea:
            r = run("--idea", idea.path)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertEqual(self._frame_errors(idea), [])


if __name__ == "__main__":
    unittest.main()
