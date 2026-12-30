"""Tests for the package check (T061, SC-007): valid fixtures pass, and every
seeded fault is caught with its specific problem."""

import contextlib
import copy
import io
import json
import os
import re
import shutil
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import package_check  # noqa: E402

FIX = HERE / "fixtures" / "package"
EXAMPLE = HERE.parent.parent / "examples" / "000-giu-chan-khach-cu"

# fixture -> substrings that must each appear in some problem.
EXPECTED = {
    "invalid_missing_slide": ["missing-slide: slide 6"],
    "invalid_missing_section": ["missing-section: section ai-fit"],
    "invalid_no_traceability": ["untraceable: slide 6 has no source_fields"],
    "invalid_unknown_figure": ["unknown-figure: slide 3", "N-nope"],
    "invalid_figure_unsourced": ["figure-incomplete: N-return-rate has no source"],
    "invalid_figure_no_period": ["figure-incomplete: N-return-rate has no period"],
    "invalid_figure_no_label": ["figure-incomplete: N-return-rate label"],
    "invalid_figure_mismatch": ["figure-mismatch: slide 3 shows N-return-rate as 0.2"],
    "invalid_figure_duplicate": ["figure-mismatch: N-return-rate is defined twice"],
    "invalid_unsourced_chart": ["unsourced-chart: slide 2 block 1"],
    "invalid_chart_no_period": ["chart-no-period: slide 2 block 1"],
    "invalid_estimate_unlabelled": ["missing-estimate-label: slide 7", "N-payback"],
    "invalid_estimate_unlabelled_section": ["missing-estimate-label: section success-criteria"],
    "invalid_stale_label": ["stale-estimate-label"],
    "invalid_empty_title": ["empty-title: slide 5"],
    "invalid_two_messages": ["many-messages: slide 5"],
    "invalid_no_message": ["no-message: slide 5"],
    "invalid_unnamed_framework": ["unnamed-framework: slide 3"],
    "invalid_unnamed_framework_block": ["unnamed-framework: slide 4 block 1"],
    "invalid_public_flag": ["public-sharing: links.public"],
    "invalid_public_visibility": ["public-sharing", "visibility"],
    "invalid_bad_status": ["bad-estimate-status"],
    "invalid_missing_key": ["bad-structure: missing top-level key numbers"],
    "invalid_links_mismatch": ["links-mismatch: https://example.com/artifact/size-advice",
                               "links-mismatch: https://example.com/other"],
    "invalid_unknown_spec_id": ["untraceable: slide 2 cites FR-099"],
    "invalid_links_missing": ["links-mismatch: exports/links.md is missing"],
    "invalid_applied_card_unnamed": ["unnamed-applied-card: pre-mortem (category K)"],
    "invalid_framework_untraced": ["untraced-framework: slide 8", "pre-mortem"],
    "invalid_weighed_ref": ["unresolved-weighed-ref: weighed[0]", "D-099"],
    "invalid_wave1_matrix": [
        "bad-block: slide 4 block 1 quadrant matrix needs quadrants of length 4",
        "bad-block: slide 6 block 1 heatmap matrix needs one cell per column",
    ],
    "invalid_wave1_chart_flow": [
        "bad-block: slide 2 block 1 waterfall chart needs at least 2 items",
        "bad-block: slide 9 block 1 stage-gate flow needs at least 1 gate",
    ],
    "invalid_wave1_nested_estimate": [
        "missing-estimate-label: slide 5 block 1 shows estimate N-est-size",
        "missing-estimate-label: slide 7 block 1 shows estimate N-est-high",
    ],
    "invalid_wave2_radar_hub": [
        "bad-block: slide 4 block 1 radar needs 4 to 7 labelled axes",
        "bad-block: slide 5 block 1 hub needs 4 to 8 labelled nodes",
    ],
    "invalid_wave2_cause": [
        "bad-block: slide 2 block 1 whys cause needs 2 to 5 steps with text",
        "bad-block: slide 8 block 1 fishbone cause needs 3 to 6 branches with category and causes",
    ],
    "invalid_wave3_tree_depth": [
        "bad-block: slide 2 block 1 tree depth exceeds 3",
    ],
    "invalid_wave3_canvas_flow": [
        "bad-block: slide 5 block 1 value-chain flow needs at least 1 labelled support item",
        "bad-block: slide 6 block 1 buckets canvas needs 3 to 4 labelled columns",
    ],
    "invalid_tech_mirror_dropped_items": [
        'tech-mirror-mismatch: section business-context block 1 copies slide 2 block 1 '
        '("Cầu nối chi phí vận hành hàng năm") but items has 5 entries on the board and 3 in the tech copy; '
        'first difference at items[1]',
    ],
    "invalid_bad_projection": [
        "bad-projection: N-payback is projected and needs a basis",
        "bad-projection: N-return-cost has a basis but is not projected",
    ],
    "invalid_false_review": ["false-review: idea.estimate_status is tech-reviewed"],
    "invalid_record_id_on_slide": [
        "record-id-on-slide: slide 8 message shows D-004",
        "record-id-on-slide: slide 3 blocks[0].text shows Q-001",
        "record-id-on-slide: board.closing actions[0].what shows A-002",
    ],
    "invalid_bad_kind": ["bad-kind: idea.kind 'retro'"],
    "invalid_bad_order": ["bad-order: board.order repeats role 2", "bad-order: board.left_out[0] has no reason"],
    "invalid_bad_period": ["bad-period: idea.period.from", "bad-period: idea.period.real_until"],
    "invalid_unanswered_question": [
        "unanswered-question: AQ-1 leads to slide 8, which the deck does not show",
        "unanswered-question: AQ-2 is recorded in spec.md but not in board.questions",
    ],
}


def _fixture(name):
    folder = FIX / name
    return folder if folder.is_dir() else FIX / f"{name}.json"


class ValidFixtures(unittest.TestCase):
    def test_valid_folder_has_no_problems(self):
        self.assertEqual(package_check.check_path(FIX / "valid"), [])

    def test_framework_trace_is_required_only_for_marked_packages(self):
        folder = FIX / "invalid_framework_untraced"
        data = json.loads((folder / "exports" / "data.json").read_text(encoding="utf-8"))
        spec = (folder / "spec.md").read_text(encoding="utf-8")
        data.pop("framework_trace", None)
        self.assertEqual(package_check.check_data(data, spec), [])
        data["framework_trace"] = True
        self.assertTrue(any(p.startswith("untraced-framework:") for p in package_check.check_data(data, spec)))

    def test_new_export_cli_requires_the_trace_marker_and_answered_cards(self):
        marker_error = "bad-structure: framework_trace must be true for a new export"

        def cli(*args):
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = package_check.main(list(args))
            return code, output.getvalue().splitlines()

        legacy = str(FIX / "valid")
        self.assertEqual(cli(legacy), (0, []))
        # The legacy fixture's example.com link is outside the stored-address policy a new export follows.
        self.assertEqual(cli("--new-export", legacy), (1, [marker_error, "bad-link: links.board_artifact is not an "
                                                           "https address on claude.ai, docs.google.com or "
                                                           "drive.google.com"]))
        self.assertEqual(cli("--new-export", str(EXAMPLE)), (0, []))
        code, problems = cli("--new-export", str(FIX / "invalid_framework_untraced"))
        self.assertEqual(code, 1)
        self.assertTrue(any(p.startswith("untraced-framework:") for p in problems), problems)

        data = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        for marker in (False, 1, "true"):
            data["framework_trace"] = marker
            self.assertIn(marker_error, package_check.check_data(data, new_export=True))

    def test_new_export_reports_a_unit_written_again_after_its_figure(self):
        # Install test 12/12/2026: "{{N-14}} tuần" printed "8 tuần thử nhỏ tuần" on nearly every slide.
        data = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        data["numbers"].append({"id": "N-r", "value": 220, "unit": "lượt mua mỗi tháng", "source": "Sổ",
                                "period": "11/2026", "label": "measured"})
        slide = data["board"]["slides"][0]

        def repeated(message):
            slide["message"] = message
            return [p for p in package_check.check_data(data, new_export=True) if p.startswith("repeated-unit:")]

        for bad in ("Mất {{N-r}} lượt mua vì hết size", "Mất {{N-r}} mỗi tháng", "Mất {{N-r}} lượt, chưa kiểm"):
            self.assertEqual(len(repeated(bad)), 1, bad)
            self.assertIn("board.slides[0].message", repeated(bad)[0])
        for good in ("Mất {{N-r}} vì hết size", "Mất {{N-r}}. Mỗi tháng xem lại", "Mất {{N-r}}",
                     "Mất {{N-r}} nếu họp mỗi tháng", "Mất {{N-r}} khách cũ mỗi tháng"):
            self.assertEqual(repeated(good), [], good)
        for unit, after, count in (("per store", "per month", 0), ("mỗi cửa hàng", "mỗi tuần", 0),
                                   ("size mỗi cửa hàng", "tại cửa hàng lớn", 0), ("% giảm", "% so với đối chứng", 1),
                                   ("khách đổi mẫu", "người đổi mẫu", 1), ("orders per store", "orders per month", 1)):
            data["numbers"][-1]["unit"] = unit
            self.assertEqual(len(repeated("Mất {{N-r}} " + after)), count, (unit, after))
        data["numbers"][-1]["unit"] = "lượt mua mỗi tháng"
        slide["message"] = "Mất {{N-r}} lượt mua"
        self.assertFalse(any(p.startswith("repeated-unit:") for p in package_check.check_data(data)))

    def test_new_export_reports_an_option_the_page_cannot_name(self):
        # Install test 12/12/2026: `label`, `effect`, `cost` drew four options named "Chưa làm rõ".
        data = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        options = next(b for s in data["board"]["slides"] for b in s.get("blocks", []) if b.get("type") == "options")
        first = options["items"][0]
        first["label"] = first.pop("name")
        first["cost"] = "Không phát sinh"
        problems = [p for p in package_check.check_data(data, new_export=True) if "option 1" in p]
        self.assertTrue(any("has no name" in p for p in problems), problems)
        self.assertTrue(any("cost, label" in p for p in problems), problems)
        options["items"].append("Mua")
        self.assertTrue(any("option %d is not an object" % len(options["items"]) in p
                            for p in package_check.check_data(data, new_export=True)))
        options["items"].pop()
        first.pop("label"), first.pop("cost")
        first["gap"] = True
        self.assertFalse([p for p in package_check.check_data(data, new_export=True) if "option 1" in p])

    def test_framework_display_name_must_match_the_card_id(self):
        data = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        spec = (EXAMPLE / "spec.md").read_text(encoding="utf-8")
        data["board"]["slides"][0]["frameworks"].append({"id": "five-whys", "name": "SWOT"})
        self.assertTrue(any(p.startswith("framework-name-mismatch: slide 1") and "SWOT" in p
                            for p in package_check.check_data(data, spec)))

    def test_marked_package_requires_the_shipped_display_name(self):
        folder = FIX / "invalid_framework_untraced"
        data = json.loads((folder / "exports" / "data.json").read_text(encoding="utf-8"))
        spec = "## Clarifications\n- Q: Why? → A: Missed delivery. [card: pre-mortem]\n"
        self.assertEqual(package_check.check_data(data, spec), [])
        slide = next(slide for slide in data["board"]["slides"] if slide["frameworks"])
        slide["frameworks"][0]["name"] = "Invented method"
        self.assertTrue(any(p.startswith("framework-name-mismatch:") for p in package_check.check_data(data, spec)))

    def test_board_frameworks_list_every_framework_the_slides_name(self):  # spec 011 FR-020
        data = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        named = {e["id"] for s in data["board"]["slides"] for e in s["frameworks"]}
        data["board"]["frameworks"] = [{"id": card, "name": "x", "origin": "y"} for card in sorted(named)]
        self.assertEqual([p for p in package_check.check_data(data) if p.startswith("bad-frameworks")], [])
        data["board"]["frameworks"] = [e for e in data["board"]["frameworks"] if e["id"] != "pre-mortem"]
        data["board"]["frameworks"].append({"origin": "Gary Klein"})
        problems = package_check.check_data(data)
        self.assertIn("bad-frameworks: board.frameworks leaves out pre-mortem, which slide 8 names", problems)
        self.assertTrue(any(p.startswith(f"bad-frameworks: board.frameworks[{len(named) - 1}] has no name")
                            for p in problems), problems)

    def test_plan_rows_and_closing_actions_need_no_owner(self):  # spec 011 FR-021
        data = json.loads((FIX / "valid_deck_alone.json").read_text(encoding="utf-8"))
        data["board"]["closing"] = {"decision": "Duyệt", "actions": [{"what": "Chọn cửa hàng", "when": "2026-03-01"}]}
        next(s for s in data["board"]["slides"] if s["n"] == 9)["blocks"] = [
            {"type": "timeline", "form": "steps", "items": [{"when": "Tuần 1", "what": "Chọn cửa hàng"}]}]
        self.assertEqual(package_check.check_data(data), [])
        data["board"]["closing"]["actions"][0]["owner"] = 7
        self.assertTrue(any(p.startswith("bad-closing:") for p in package_check.check_data(data)))

    def test_both_views_display_the_weighed_items_and_refs(self):
        data = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        appendix = next(s for s in data["board"]["slides"] if s["n"] == "appendix")
        questions = next(s for s in data["tech"]["sections"] if s["id"] == "open-questions")
        board_list = next(b for b in appendix["blocks"] if b.get("id") == "weighed-for-you")
        tech_list = next(b for b in questions["content"] if b.get("mirror_of") == "weighed-for-you")
        self.assertEqual(package_check.check_data(data), [])

        board_list["items"][0] = data["weighed"][0]["text"] + " (D-999)"
        tech_list["items"][0] = board_list["items"][0]
        self.assertTrue(any(p.startswith("weighed-display: slide appendix") for p in package_check.check_data(data)))
        self.assertTrue(any(p.startswith("weighed-display: section open-questions") for p in package_check.check_data(data)))

        appendix["blocks"].remove(board_list)
        questions["content"].remove(tech_list)
        self.assertEqual(sum(p.startswith("weighed-display:") for p in package_check.check_data(data)), 2)

    def test_weighed_lists_show_the_clarification_date_instead_of_the_raw_line(self):
        data = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        data.pop("framework_trace", None)  # this test checks the weighed display only
        line = "- Skipped: Could the handover happen at noon?"
        spec = f"## Clarifications\n### Session 2026-12-01\n{line}\n"
        refs = {item["ref"] for item in data["weighed"][1:]}
        first = data["weighed"][0]
        first["ref"] = line
        blocks = data["board"]["slides"][-1]["blocks"] + data["tech"]["sections"][-1]["content"]
        displays = [b for b in blocks if b.get("id") == "weighed-for-you" or b.get("mirror_of") == "weighed-for-you"]
        for display in displays:
            display["items"][0] = f"{first['text']} (Clarifications 2026-12-01)"
        self.assertEqual(package_check.check_data(data, spec, record_ids=refs), [])
        for display in displays:
            display["items"][0] = f"{first['text']} ({line})"
        self.assertEqual(sum(p.startswith("weighed-display:") for p in
                             package_check.check_data(data, spec, record_ids=refs)), 2)

    def test_applied_cards_named_where_their_category_feeds(self):
        # Spec 004 SC-004: four applied cards in coverage.md, each named on its slide.
        self.assertEqual(package_check.check_path(FIX / "valid_applied_cards_named"), [])

    def test_shipped_name_only_counts_as_an_applied_card(self):
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp) / "idea"
            shutil.copytree(EXAMPLE, idea)
            data_path = idea / "exports" / "data.json"
            data = json.loads(data_path.read_text(encoding="utf-8"))
            for slide in data["board"]["slides"]:
                slide["frameworks"] = ["5 Whys" if isinstance(entry, dict) and entry.get("id") == "five-whys"
                                       else entry for entry in slide["frameworks"]]
            data_path.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(package_check.check_path(idea), [])

    def test_valid_wave1_blocks_has_no_problems(self):
        self.assertEqual(package_check.check_path(FIX / "valid_wave1_blocks.json"), [])

    def test_valid_wave2_blocks_has_no_problems(self):
        self.assertEqual(package_check.check_path(FIX / "valid_wave2_blocks.json"), [])

    def test_valid_wave3_blocks_has_no_problems(self):
        self.assertEqual(package_check.check_path(FIX / "valid_wave3_blocks.json"), [])

    def test_example_folder_passes_package_check(self):
        example = HERE.parent.parent / "examples" / "000-giu-chan-khach-cu"
        self.assertEqual(package_check.check_path(example), [])

    def test_review_example_passes_package_check_as_a_new_export(self):  # spec 011 T031
        review = HERE.parent.parent / "examples" / "000-trinh-dien-cuoi-tuan"
        self.assertEqual(package_check.check_path(review), [])
        self.assertEqual(package_check.check_path(review, new_export=True), [])

    def test_hbar_accepts_bare_string_figure_ids(self):
        data = json.loads((FIX / "valid_wave1_blocks.json").read_text(encoding="utf-8"))
        slide8 = next(s for s in data["board"]["slides"] if s["n"] == 8)
        slide8["blocks"][0]["items"] = [it["ref"] for it in slide8["blocks"][0]["items"]]
        self.assertEqual(package_check.check_data(data), [])

    def test_unknown_chart_kind_and_invalid_scorecard_and_fishbone_caught(self):
        d1 = json.loads((FIX / "valid_wave1_blocks.json").read_text(encoding="utf-8"))
        d1["board"]["slides"][1]["blocks"][0]["kind"] = "pie3d"
        self.assertTrue(any("chart has unknown kind 'pie3d'" in p for p in package_check.check_data(d1)))

        d2 = json.loads((FIX / "valid_wave2_blocks.json").read_text(encoding="utf-8"))
        d2["board"]["slides"][7]["blocks"][0]["branches"][0]["causes"] = [""]
        self.assertTrue(any("fishbone cause needs 3 to 6 branches" in p for p in package_check.check_data(d2)))

        d3 = json.loads((FIX / "valid_wave3_blocks.json").read_text(encoding="utf-8"))
        d3["board"]["slides"][0]["blocks"][0]["objectives"][0]["key_results"][0]["target_ref"] = ""
        self.assertTrue(any("scorecard canvas needs 2 to 6 objectives" in p for p in package_check.check_data(d3)))

    def test_gap_listed_omission_is_valid(self):
        self.assertEqual(package_check.check_path(FIX / "valid_gap_listed.json"), [])

    def test_gap_section_names_its_spec_heading(self):
        # core/package.md section 6 rule 6: a gap-only section names where it would be filled from.
        self.assertEqual(package_check.check_path(FIX / "valid_gap_section.json"), [])

    def test_gap_section_with_empty_sources_is_untraceable(self):
        # The shape T053 produced: guards the valid case above.
        data = json.loads((FIX / "valid_gap_section.json").read_text())
        for section in data["tech"]["sections"]:
            if section["id"] == "key-entities":
                section["source_fields"] = []
        self.assertIn("untraceable: section key-entities has no source_fields",
                      package_check.check_data(data))

    def test_tech_reviewed_without_labels_is_valid(self):
        self.assertEqual(package_check.check_path(FIX / "valid_tech_reviewed.json"), [])

    def test_gap_slide_needs_no_content(self):
        # Without the gaps entry the same data is invalid (guards the valid case above).
        data = json.loads((FIX / "valid_gap_listed.json").read_text())
        data["gaps"] = []
        self.assertTrue(any(p.startswith("missing-slide: slide 6") for p in package_check.check_data(data)))


class TemplateForms(unittest.TestCase):
    def _data(self):
        return json.loads((FIX / "valid" / "exports" / "data.json").read_text())

    def test_assumed_label_alone_is_not_an_estimate(self):
        data = self._data()
        for fig in data["numbers"]:
            fig.pop("estimate", None)
        for slide in data["board"]["slides"]:
            slide.pop("estimate_label", None)
        for sec in data["tech"]["sections"]:
            sec.pop("estimate_label", None)
        self.assertEqual(package_check.check_data(data), [])

    def test_field_gap_does_not_switch_off_checks_on_present_slide(self):
        data = self._data()
        data["gaps"] = [{"field": "scope", "slide": 5}]
        data["board"]["slides"][4]["title"] = ""
        self.assertTrue(any(p.startswith("empty-title: slide 5") for p in package_check.check_data(data)))

    def test_section_content_blocks_are_checked(self):
        data = self._data()
        sec = data["tech"]["sections"][1]
        sec["content"] = [{"type": "chart", "source": "", "period": "", "items": []}]
        codes = [p.split(":")[0] for p in package_check.check_data(data)]
        self.assertIn("unsourced-chart", codes)
        self.assertIn("chart-no-period", codes)

    def test_framework_object_needs_a_name(self):
        data = self._data()
        data["board"]["slides"][2]["frameworks"] = [{"id": "x", "name": ""}]
        self.assertTrue(any(p.startswith("unnamed-framework: slide 3") for p in package_check.check_data(data)))




def _template_data(name):
    """The fictional sample the fixed `name` page carried; both pages carried the same one, kept as a fixture when
    spec 013 removed the pages."""
    return json.loads((HERE / "fixtures" / "templates" / "sample-data.json").read_text(encoding="utf-8"))


def _block(data, slide, btype):
    """The first block of `btype` on board slide `slide`."""
    s = next(s for s in data["board"]["slides"] if str(s["n"]) == str(slide))
    return next(b for b in s["blocks"] if b["type"] == btype)


class TemplateSamples(unittest.TestCase):
    """The fictional sample the export templates carried passes the check."""

    def test_board_deck_sample_is_valid(self):
        self.assertEqual(package_check.check_data(_template_data("board-deck.html")), [])

    def test_tech_prd_sample_is_valid(self):
        self.assertEqual(package_check.check_data(_template_data("tech-prd.html")), [])

    def test_sample_uses_every_infographic_block(self):
        data = _template_data("board-deck.html")
        blocks = [b for s in data["board"]["slides"] for b in s["blocks"]]
        kinds = {(b["type"], b.get("form")) for b in blocks}
        for kind in [("ratio", None), ("tree", None), ("journey", None), ("callout", None),
                     ("controls", None), ("deadline", None), ("timeline", "gantt"), ("timeline", "steps"),
                     ("meter", "gauge"), ("meter", "donut"), ("compare", "bars"), ("compare", "cards")]:
            self.assertIn(kind, kinds)
        self.assertTrue(any(b["type"] == "chart" and "target" in b for b in blocks))


class InfographicBlocks(unittest.TestCase):
    """Each new block type: required fields, figure refs and estimate labels."""

    def setUp(self):
        self.data = _template_data("board-deck.html")

    def problems(self):
        return package_check.check_data(self.data)

    def assertCaught(self, needle):
        problems = self.problems()
        self.assertTrue(any(needle in p for p in problems), f"no problem containing {needle!r}; got {problems}")

    def test_ratio_needs_ref_and_a_sane_total(self):
        _block(self.data, 2, "ratio")["total"] = 12
        self.assertCaught("bad-block: slide 2 block 1 ratio total")
        del _block(self.data, 2, "ratio")["ref"]
        self.assertCaught("bad-block: slide 2 block 1 ratio needs ref")

    def test_tree_needs_root_and_labelled_children(self):
        tree = _block(self.data, 3, "tree")
        tree["root"] = ""
        tree["children"][1]["label"] = ""
        self.assertCaught("tree needs root")
        self.assertCaught("tree needs children")

    def test_tree_child_range_must_name_known_figures(self):
        _block(self.data, 3, "tree")["children"][0]["to_ref"] = "N-nope"
        self.assertCaught("unknown-figure: slide 3 block 2 references N-nope")

    def test_journey_needs_one_cell_per_step(self):
        _block(self.data, 5, "journey")["lanes"][0]["cells"].pop()
        self.assertCaught("bad-block: slide 5 block 1 journey needs one cell per step")

    def test_gantt_bars_need_ordered_positions(self):
        gantt = _block(self.data, 9, "timeline")
        gantt["lanes"][0]["bars"][0].update({"from": 6, "to": 2})
        gantt["items"][0]["at"] = 0
        self.assertCaught("gantt timeline needs bars with from <= to")
        self.assertCaught("gantt decision point needs at")

    def test_gantt_needs_lanes(self):
        _block(self.data, 9, "timeline")["lanes"] = []
        self.assertCaught("gantt timeline needs lanes")

    def test_gantt_span_and_lane_refs_must_exist(self):
        gantt = _block(self.data, 9, "timeline")
        gantt["span_ref"] = "N-span"
        gantt["lanes"][1]["ref"] = "N-lane"
        self.assertCaught("unknown-figure: slide 9 block 1 references N-lane")
        self.assertCaught("unknown-figure: slide 9 block 1 references N-span")

    def test_gauge_needs_a_known_threshold(self):
        gauge = _block(self.data, 8, "meter")
        gauge["threshold_ref"] = "N-nope"
        self.assertCaught("unknown-figure: slide 8 block 1 references N-nope")
        del gauge["threshold_ref"]
        self.assertCaught("bad-block: slide 8 block 1 gauge meter needs threshold_ref")

    def test_donut_needs_ref(self):
        del _block(self.data, "appendix", "meter")["ref"]
        self.assertCaught("bad-block: slide appendix block 3 donut meter needs ref")

    def test_controls_callout_and_deadline_fields(self):
        _block(self.data, 8, "controls")["items"][1]["text"] = ""
        _block(self.data, 3, "callout")["text"] = " "
        _block(self.data, 1, "deadline").update({"date": "2026-02-30", "label": ""})
        self.assertCaught("controls needs items, each with text")
        self.assertCaught("callout needs text")
        self.assertCaught("deadline needs date as YYYY-MM-DD")
        self.assertCaught("deadline needs a label")

    def test_chart_target_needs_a_known_ref(self):
        chart = _block(self.data, 7, "chart")
        chart["target"] = {"label": "Chi phí"}
        self.assertCaught("bad-block: slide 7 block 1 chart target needs ref")
        chart["target"] = {"ref": "N-nope"}
        self.assertCaught("unknown-figure: slide 7 block 1 references N-nope")

    def test_target_figure_needs_source_period_and_label(self):
        fig = next(f for f in self.data["numbers"] if f["id"] == "N-03")
        fig["period"] = ""
        self.assertCaught("figure-incomplete: N-03 has no period")

    def test_compare_side_and_card_refs_must_exist(self):
        _block(self.data, 3, "compare")["sides"][0]["ref"] = "N-side"
        _block(self.data, 6, "compare")["sides"][0]["items"][0]["ref"] = "N-card"
        self.assertCaught("unknown-figure: slide 3 block 1 references N-side")
        self.assertCaught("unknown-figure: slide 6 block 1 references N-card")

    def test_estimate_in_option_measure_needs_the_label(self):
        slide = next(s for s in self.data["board"]["slides"] if s["n"] == 4)
        slide.pop("estimate_label")
        _block(self.data, 4, "options").pop("estimate_label")
        self.assertCaught("missing-estimate-label: slide 4 block 1 shows estimate N-19, N-20, N-21")

    def test_estimate_as_chart_target_needs_the_label(self):
        slide = next(s for s in self.data["board"]["slides"] if s["n"] == 7)
        slide.pop("estimate_label")
        chart = _block(self.data, 7, "chart")
        chart.pop("estimate_label")
        chart["items"] = [{"ref": "N-11"}]
        self.assertCaught("missing-estimate-label: slide 7 block 1 shows estimate N-03")

    def test_repeated_value_on_a_ref_must_match(self):
        _block(self.data, 3, "compare")["sides"][1]["value"] = 30
        self.assertCaught("figure-mismatch: slide 3 shows N-02 as 30")

    def test_figure_id_lists_are_checked(self):
        slide = next(s for s in self.data["board"]["slides"] if s["n"] == 6)
        slide["blocks"].append({"type": "figures", "figure_ids": ["N-24", "N-gone"]})
        self.assertCaught("unknown-figure: slide 6 block 2 references N-gone")

    def test_bare_figure_ids_in_items_are_checked(self):
        slide = next(s for s in self.data["board"]["slides"] if s["n"] == 6)
        slide["blocks"].append({"type": "figures", "items": ["N-24", "N-gone"]})
        self.assertCaught("unknown-figure: slide 6 block 2 references N-gone")

    def test_same_id_twice_with_the_same_value_is_caught(self):
        self.data["numbers"].append(dict(self.data["numbers"][0], source=""))
        self.assertCaught("figure-duplicate: %s is defined twice" % self.data["numbers"][0]["id"])

    def test_sharing_key_set_to_true_is_caught(self):
        self.data["links"]["visibility"] = True
        self.assertCaught("public-sharing: links.visibility")

    def test_tech_section_framework_needs_a_name(self):
        section = self.data["tech"]["sections"][0]
        section["frameworks"] = [{"id": "fw", "name": ""}]
        self.assertCaught("unnamed-framework")

    def test_old_data_without_new_blocks_stays_valid(self):
        # Unknown optional fields are not required: plain blocks keep passing.
        for slide in self.data["board"]["slides"]:
            for b in slide["blocks"]:
                b.pop("form", None)
                b.pop("target", None)
        self.assertNotIn("bad-block", " ".join(self.problems()))


def _wave(n):
    return json.loads((FIX / f"valid_wave{n}_blocks.json").read_text(encoding="utf-8"))


def _board_block(data, n, index=0):
    return next(s for s in data["board"]["slides"] if str(s["n"]) == str(n))["blocks"][index]


def _figure(data, fid):
    return next(f for f in data["numbers"] if f["id"] == fid)


class ReviewRound1(unittest.TestCase):
    """Spec 005 review round 1: each rule fails on the data that broke a view."""

    def assertProblem(self, data, needle, **kw):
        problems = package_check.check_data(data, **kw)
        self.assertTrue(any(needle in p for p in problems), f"no problem containing {needle!r}; got {problems}")

    def test_stacked_and_radar_refs_need_an_id_in_every_slot(self):  # A02, B03
        d1 = _wave(1)
        _board_block(d1, 7, 1)["categories"][0]["refs"] = [None, None]
        self.assertProblem(d1, "stacked chart needs one ref per series")
        d2 = _wave(2)
        _board_block(d2, 4)["series"][0]["refs"][1] = None
        self.assertProblem(d2, "radar series needs label and one ref per axis")

    def test_bullet_thresholds_live_in_three_ascending_band_refs(self):  # A02, B06, SEC-04
        d = _wave(3)
        item = _board_block(d, 7)["items"][0]
        item["band_refs"] = item["band_refs"][:2]
        self.assertProblem(d, "band_refs needs exactly 3 figure ids")
        item["bands"] = ["N-unknown", "N-w3-bl-1o", "N-w3-bl-1g"]
        del item["band_refs"]
        self.assertProblem(d, "names its thresholds in band_refs, not bands")
        d = _wave(3)
        item = _board_block(d, 7)["items"][0]
        item["band_refs"] = list(reversed(item["band_refs"]))
        self.assertProblem(d, "needs band_refs in ascending order")

    def test_a_plotted_figure_must_be_a_number(self):  # A03
        d = _wave(1)
        _figure(d, _board_block(d, 5)["items"][0]["x_ref"])["value"] = "110"
        self.assertProblem(d, "positions a mark, so its value must be a number")

    def test_inline_gap_must_be_listed_in_gaps(self):  # A04
        d = _wave(1)
        d["gaps"] = [g for g in d["gaps"] if g.get("slide") != 4]
        self.assertProblem(d, "unlisted-gap: slide 4 block 1")
        d = _wave(3)
        d["gaps"] = []
        self.assertProblem(d, "unlisted-gap: slide 6 block 1 marks gap 'API đối tác ngoài chưa chốt'")

    def test_explicit_gaps_may_replace_required_slots(self):  # A04, SEC-06, B10
        d = _wave(3)
        kr = _board_block(d, 1)["objectives"][0]["key_results"][1]
        del kr["target_ref"]
        kr["gap"] = True
        row = _board_block(d, 8)["rows"][0]
        row["output"] = ""
        row["gap"] = True
        # The tech copies carry the same gaps (tech-mirror-mismatch otherwise).
        _tech_block(d, "success-criteria", 1)["objectives"][0]["key_results"][1] = dict(kr)
        _tech_block(d, "key-entities")["rows"][0] = dict(row)
        d["gaps"] += [{"field": "Mục tiêu điểm hài lòng", "slide": 1}, {"field": "Đầu ra đồng bộ", "slide": 8},
                      {"field": "Mục tiêu điểm hài lòng", "section": "success-criteria"},
                      {"field": "Đầu ra đồng bộ", "section": "key-entities"}]
        self.assertEqual(package_check.check_data(d), [])
        del row["gap"]
        self.assertProblem(d, "sipoc flow needs rows with supplier")

    def test_sipoc_gap_row_still_needs_one_cell(self):  # round 2 CN4
        d = _wave(3)
        rows = _board_block(d, 8)["rows"]
        rows[0] = {"gap": True}
        d["gaps"] += [{"field": "Hàng SIPOC", "slide": 8}]
        self.assertProblem(d, "slide 8 block 1 sipoc flow needs rows with supplier")

    def test_reserved_keys_in_blocks_are_rejected(self):  # round 2 CN1
        d = _wave(1)
        _board_block(d, 7, 1)["__proto__"] = {"target": {"ref": "N-w1-st-1a", "label": "x"}}
        self.assertProblem(d, "bad-block: slide 7 block 2 uses reserved key '__proto__'")
        d = _wave(1)
        _board_block(d, 7, 1)["series"][0]["constructor"] = "x"
        self.assertProblem(d, "bad-block: slide 7 block 2 uses reserved key 'constructor'")

    def test_range_low_above_high_is_rejected(self):  # B04
        d = _wave(1)
        item = _board_block(d, 7)["items"][0]
        _figure(d, item["low_ref"])["value"] = _figure(d, item["high_ref"])["value"] + 1
        self.assertProblem(d, "has low_ref above high_ref")

    def test_radar_maximum_must_be_positive(self):  # B07
        d = _wave(2)
        _figure(d, _board_block(d, 4)["max_ref"])["value"] = 0
        self.assertProblem(d, "radar max_ref must be a positive number")

    def test_targets_the_chart_cannot_draw_are_rejected(self):  # B08
        target = {"ref": "N-w3-bl-1t", "label": "Mục tiêu"}
        d = _wave(3)
        _board_block(d, 3)["target"] = dict(target)
        _board_block(d, 7)["target"] = dict(target)
        self.assertProblem(d, "slope chart cannot draw a block target")
        self.assertProblem(d, "bullet chart takes its target from items[].target_ref")
        d = _wave(1)
        block = _board_block(d, 7, 1)
        block["mode"] = "percent"
        block["target"] = {"ref": block["categories"][0]["refs"][0], "label": "Mục tiêu"}
        self.assertProblem(d, "percent stacked chart cannot draw a target")

    def test_waterfall_better_is_higher_or_lower(self):  # Fio 03/12/2026
        def problems(better):
            d = _wave(1)
            for block in (_board_block(d, 2), _tech_block(d, "business-context")):
                block["better"] = better  # the tech copy carries it too, so only the field is judged
            return package_check.check_data(d)
        for better in ("higher", "lower"):
            self.assertEqual(problems(better), [], better)
        for better in ("Lower", "", None, ["lower"], True, 1, {"lower": True}):
            with self.subTest(better=better):
                self.assertEqual(sorted(problems(better)), [
                    'bad-block: section business-context block 1 waterfall chart better must be "higher" or "lower"',
                    'bad-block: slide 2 block 1 waterfall chart better must be "higher" or "lower"'])

    def test_percent_stacked_rejects_a_negative_share(self):  # B02
        d = _wave(1)
        block = _board_block(d, 7, 1)
        block["mode"] = "percent"
        _figure(d, block["categories"][0]["refs"][0])["value"] = -40
        self.assertProblem(d, "percent stacked chart cannot show a negative figure")

    def test_layout_and_composition_are_ignored(self):  # spec 013 FR-013
        plain = package_check.check_data(_wave(1))
        for value in ("hero-side", "mystery-grid", "", 7, None, ["bento"], {"x": 1}):
            d = _wave(1)
            for slide in d["board"]["slides"]:
                slide["layout"] = slide["composition"] = value
            for section in d["tech"]["sections"]:
                section["layout"] = section["composition"] = value
            self.assertEqual(package_check.check_data(d), plain, repr(value))
        self.assertEqual(package_check.check_path(FIX / "valid_old_layout_fields.json"), [])
        # Wrong input next to it: the same data with a fact broken is still caught.
        d = _wave(1)
        d["board"]["slides"][1]["composition"] = "mystery-grid"
        d["board"]["slides"][1]["title"] = ""
        self.assertProblem(d, "empty-title: slide")

    def test_closing_needs_a_decision_and_actions_with_what(self):  # spec 009 FR-010
        d = _wave(1)
        d["board"]["closing"] = {"decision": "Duyệt", "actions": [{"what": "Chọn cửa hàng", "owner": "", "when": ""}]}
        self.assertFalse([p for p in package_check.check_data(d) if "bad-closing" in p])
        d["board"]["closing"] = {"decision": "", "actions": []}
        self.assertProblem(d, "bad-closing: board.closing needs a decision")
        d["board"]["closing"] = {"decision": "Duyệt", "actions": "gọi điện"}
        self.assertProblem(d, "bad-closing: board.closing.actions must be a list")
        d["board"]["closing"] = {"decision": "Duyệt", "actions": [{"owner": "Ai đó"}]}
        self.assertProblem(d, "bad-closing: board.closing.actions[0] has no what")

    def test_closing_action_dates(self):  # spec 009 data-model
        d = _wave(1)
        d["board"]["closing"] = {"decision": "Duyệt", "actions": [{"what": "Chọn cửa hàng", "owner": "Giám đốc", "when": "10/12"}]}
        self.assertProblem(d, "bad-closing: board.closing.actions[0] when must be YYYY-MM-DD")
        d["board"]["closing"]["actions"][0]["when"] = "2027-01-10"
        self.assertFalse([p for p in package_check.check_data(d) if "bad-closing" in p])

    def test_closing_figure_references_exist(self):  # code review B3
        d = _wave(1)
        d["board"]["closing"] = {"decision": "Duyệt thí điểm {{N-nope}}",
                                 "actions": [{"what": "Đạt {{N-gone}}", "owner": "", "when": ""}]}
        self.assertProblem(d, "unknown-figure: board.closing references N-nope, which is not in numbers")
        self.assertProblem(d, "unknown-figure: board.closing references N-gone, which is not in numbers")

    def test_closing_without_actions_needs_the_recorded_none(self):  # code review B3
        d = _wave(1)
        d["board"]["closing"] = {"decision": "Ban lãnh đạo không duyệt", "export_version": "2026-11-10", "actions": []}
        self.assertProblem(d, "bad-closing: board.closing.actions is empty, but the latest board-outcome in "
                              "decisions.md for board.closing.export_version does not record this decision with "
                              "actions: none", decisions_md="")
        recorded = ("## D-009 — Ban lãnh đạo không duyệt\n\n- type: board-outcome\n- text: Ban lãnh đạo không duyệt\n"
                    "- export_version: 2026-11-10\n- actions: none\n")
        self.assertFalse([p for p in package_check.check_data(d, decisions_md=recorded) if "bad-closing" in p])
        listed = recorded.replace("- actions: none", "- actions:\n  - Gọi lại | Giám đốc | 2027-01-10")
        self.assertProblem(d, "bad-closing: board.closing.actions is empty", decisions_md=listed)

    def test_closing_no_action_matches_the_selected_export_version(self):  # PR 79 code review B2, re-review 1
        # Two versions share the decision's wording with different actions: the closing names the one it shows.
        record = ("## D-009 — Duyệt bản 10/11\n\n- type: board-outcome\n- text: Duyệt thí điểm\n"
                  "- export_version: 2026-11-10\n- actions: none\n\n"
                  "## D-010 — Duyệt bản 01/12\n\n- type: board-outcome\n- text: Duyệt thí điểm\n"
                  "- export_version: 2026-12-01\n- actions:\n  - Gọi lại | Giám đốc | 2027-01-10\n")
        d = _wave(1)
        d["board"]["closing"] = {"decision": "Duyệt thí điểm", "export_version": "2026-11-10", "actions": []}
        self.assertFalse([p for p in package_check.check_data(d, decisions_md=record) if "bad-closing" in p])
        d["board"]["closing"]["export_version"] = "2026-12-01"
        self.assertProblem(d, "bad-closing: board.closing.actions is empty", decisions_md=record)
        corrected = record + ("\n## D-011 — Sửa D-010\n\n- type: board-outcome\n- text: Duyệt thí điểm\n"
                              "- export_version: 2026-12-01\n- supersedes: D-010\n- actions: none\n")
        self.assertFalse([p for p in package_check.check_data(d, decisions_md=corrected) if "bad-closing" in p])
        del d["board"]["closing"]["export_version"]
        self.assertProblem(d, "bad-closing: board.closing.actions is empty, so board.closing.export_version must "
                              "name the export version", decisions_md=corrected)

    def test_closing_no_action_alone_is_accepted_with_a_note(self):  # PR 79 code review B2
        d = _wave(1)
        d["board"]["closing"] = {"decision": "Không duyệt", "export_version": "2026-11-10", "actions": []}
        self.assertFalse([p for p in package_check.check_data(d) if "bad-closing" in p])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            path.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            notes = []
            problems = package_check.check_path(path, notes=notes)
            self.assertFalse([p for p in problems if "bad-closing" in p], problems)
            self.assertEqual(len(notes), 1, notes)
            self.assertTrue(notes[0].startswith("note: board.closing.actions is empty;"), notes)

    def test_slide_section_at_most_24_characters(self):  # spec 009 T027
        d = _wave(1)
        slide = next(s for s in d["board"]["slides"] if s["n"] == 2)
        slide["section"] = "Giải pháp đề xuất"
        self.assertFalse([p for p in package_check.check_data(d) if "bad-field" in p])
        slide["section"] = "Một phần câu chuyện có tên quá dài"
        self.assertProblem(d, "bad-field: slide 2 section must be a string of at most 24 characters")

    def test_figure_name_publication_and_locator(self):  # spec 009 T027
        d = _wave(1)
        fig = d["numbers"][0]
        fig.update({"name": "Tỷ lệ khách quay lại", "publication": "Báo cáo bán lẻ 2026", "locator": "trang 22"})
        self.assertFalse([p for p in package_check.check_data(d) if "bad-field" in p])
        fig["name"] = "x" * 41
        self.assertProblem(d, f"bad-field: {fig['id']} name must be a string of at most 40 characters")
        fig["name"] = "Tỷ lệ khách quay lại"
        del fig["publication"]
        self.assertProblem(d, f"bad-field: {fig['id']} has a locator without a publication")
        fig["publication"] = 3
        self.assertProblem(d, f"bad-field: {fig['id']} publication must be a non-empty string")

    def test_gallery_data_keeps_links_a_view_would_show(self):  # views drop and --view refuses any other host
        gallery = HERE.parent / "readme_gallery_data"
        for name in ("w1.json", "w2.json", "w3.json"):
            data = json.loads((gallery / name).read_text(encoding="utf-8"))
            self.assertEqual(package_check.link_problems(data), [], name)

    def test_optional_block_fields(self):  # spec 009 2d carry-overs, core/package.md §6 rule 9
        gallery = HERE.parent / "readme_gallery_data"
        for name in ("w2.json", "w3.json"):
            self.assertEqual(package_check.check_data(json.loads((gallery / name).read_text(encoding="utf-8"))), [], name)

        def blocks(data, btype):
            return [b for s in data["board"]["slides"] for b in s.get("blocks", []) if b.get("type") == btype]

        def problems_after(data, change):
            change(data)
            return [p for p in package_check.check_data(data) if p.startswith("bad-block")]

        w2 = lambda: json.loads((gallery / "w2.json").read_text(encoding="utf-8"))
        w3 = lambda: json.loads((gallery / "w3.json").read_text(encoding="utf-8"))
        sample = lambda: _template_data("board-deck.html")
        cases = [
            (w3, lambda d: blocks(d, "canvas")[1]["value_side"]["items"][0].update(zone="jobs"),
             "fit value_side item 1 zone must be one of products, gains, pains"),
            (w2, lambda d: blocks(d, "hub")[0]["nodes"][1].update(seven_s="systems"), "hub node 2 repeats seven_s 'systems'"),
            (w2, lambda d: blocks(d, "hub")[0]["nodes"][1].update(seven_s="skills"),
             "hub node 2 seven_s 'skills' is a soft element, not hard"),
            (w2, lambda d: blocks(d, "hub")[0]["core"].update(seven_s="vision"), "hub core seven_s must be one of"),
            (w2, lambda d: blocks(d, "pillars")[1].pop("total_ref"), "pillars total_label needs total_ref"),
            (w2, lambda d: blocks(d, "pillars")[1].update(total_label="x" * 41), "pillars total_label must be a string of at most 40"),
            (w2, lambda d: blocks(d, "list")[-1]["items"][0].update(blocking="có"), "list item 1 blocking must be true or false"),
            (w2, lambda d: blocks(d, "list")[-1]["items"][0].update(owner=""), "list item 1 owner must be a non-empty string"),
            (sample, lambda d: [b for b in blocks(d, "compare") if b.get("form") == "cards"][0].update(relation="then"),
             'compare relation must be "sequence" or "contrast"'),
            (sample, lambda d: blocks(d, "controls")[0]["items"][-1].update(months=0), "months must be a whole number from 1 to 12"),
            (sample, lambda d: blocks(d, "controls")[0]["items"][0].update(months=2), "controls item 1 threshold_ref and months belong to the stop item"),
            (sample, lambda d: blocks(d, "controls")[0]["items"][-1].update(threshold_ref="N-24"), "must be a % figure from 0 to 100"),
            (sample, lambda d: blocks(d, "questions")[0]["items"][0].update(due="27/11/2026"), "question 1 due must be YYYY-MM-DD"),
        ]
        for load, change, needle in cases:
            with self.subTest(needle=needle):
                found = problems_after(load(), change)
                self.assertTrue(any(needle in p for p in found), f"no problem containing {needle!r}; got {found}")

    def test_lists_in_a_block_are_capped(self):  # SEC-03
        d = _wave(1)
        block = _board_block(d, 5)
        block["items"] = [dict(block["items"][0]) for _ in range(package_check.MAX_BLOCK_ITEMS + 1)]
        self.assertProblem(d, "items has 201 entries; at most 200 are drawn")

    def test_depth_and_size_budgets_give_a_problem_line(self):  # SEC-02
        d = _wave(3)
        node = _board_block(d, 2)["children"][0]
        for _ in range(package_check.MAX_DEPTH + 5):
            node["children"] = [{"label": "x"}]
            node = node["children"][0]
        self.assertEqual(package_check.check_data(d), [f"bad-structure: data.json nests deeper than {package_check.MAX_DEPTH} levels"])
        with tempfile.TemporaryDirectory() as tmp:
            deep = Path(tmp) / "deep.json"
            deep.write_text("[" * 200000 + "]" * 200000, encoding="utf-8")
            problems = package_check.check_path(deep)
            self.assertEqual(len(problems), 1)
            self.assertTrue(problems[0].startswith("unreadable:") or problems[0].startswith("bad-structure:"), problems)
            big = Path(tmp) / "big.json"
            big.write_text(" " * (package_check.MAX_INPUT_BYTES + 1), encoding="utf-8")
            self.assertIn("is larger than 5 MB", package_check.check_path(big)[0])

    def test_idea_folder_data_json_may_not_be_a_symlink(self):  # SEC-08
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp) / "idea"
            (idea / "exports").mkdir(parents=True)
            (idea / "exports" / "data.json").symlink_to(FIX / "valid_wave1_blocks.json")
            self.assertIn("is a symbolic link", package_check.check_path(idea)[0])

    def test_idea_folder_files_stay_inside_and_regular(self):  # round 2 SN3
        with tempfile.TemporaryDirectory() as tmp:
            outside = Path(tmp) / "outside"
            outside.mkdir()
            (outside / "data.json").write_text((FIX / "valid_wave1_blocks.json").read_text(encoding="utf-8"), encoding="utf-8")
            idea = Path(tmp) / "idea"
            idea.mkdir()
            (idea / "exports").symlink_to(outside, target_is_directory=True)
            self.assertEqual(package_check.check_path(idea),
                             [f"unreadable: {idea / 'exports'} is not a folder inside the idea folder"])
        names = (("spec.md", "spec.md"), ("links.md", "exports/links.md"), ("coverage.md", "coverage.md"))
        for name, rel in names:
            with self.subTest(file=name), tempfile.TemporaryDirectory() as tmp:
                idea = Path(tmp) / "idea"
                (idea / "exports").mkdir(parents=True)
                (idea / "exports" / "data.json").write_text(
                    (FIX / "valid_wave1_blocks.json").read_text(encoding="utf-8"), encoding="utf-8")
                (idea / "exports" / "links.md").write_text("", encoding="utf-8")
                (idea / rel).unlink(missing_ok=True)
                (idea / rel).symlink_to("/dev/zero")
                self.assertEqual(package_check.check_path(idea),
                                 [f"unreadable: {idea / rel} is not a regular file inside the idea folder"])
                (idea / rel).unlink()
                big = Path(tmp) / f"big-{name}"
                big.write_text(" " * (package_check.MAX_INPUT_BYTES + 1), encoding="utf-8")
                (idea / rel).symlink_to(big)
                self.assertEqual(package_check.check_path(idea),
                                 [f"unreadable: {idea / rel} is not a regular file inside the idea folder"])
                (idea / rel).unlink()
                (idea / rel).write_text(" " * (package_check.MAX_INPUT_BYTES + 1), encoding="utf-8")
                self.assertEqual(package_check.check_path(idea), [f"unreadable: {idea / rel} is larger than 5 MB"])

    def test_a_record_swapped_for_a_fifo_does_not_block(self):  # PR 79 security B2
        import threading
        import unittest.mock
        for rel in ("decisions.md", "spec.md", "exports/links.md", "coverage.md"):
            with self.subTest(file=rel), tempfile.TemporaryDirectory() as tmp:
                idea = Path(tmp) / "idea"
                shutil.copytree(EXAMPLE, idea)
                (idea / rel).unlink(missing_ok=True)
                os.mkfifo(idea / rel)
                found = []
                # The record passed a pathname check and became a FIFO before it was opened: the check that saw a
                # regular file stands in for that moment.
                with unittest.mock.patch.object(Path, "is_file", return_value=True):
                    worker = threading.Thread(target=lambda: found.append(package_check.check_path(idea)), daemon=True)
                    worker.start()
                    worker.join(10)
                if worker.is_alive():
                    try:  # release the blocked reader
                        os.close(os.open(idea / rel, os.O_WRONLY | os.O_NONBLOCK))
                    except OSError:
                        pass
                    self.fail(f"the check blocked on {rel}")
                self.assertEqual(found[0], [f"unreadable: {idea / rel} is not a regular file inside the idea folder"])

    # Round 3 R3-2: a file that is not UTF-8, or cannot be opened, gives a problem line, not a traceback.
    def test_idea_folder_files_that_fail_to_decode_or_open_are_reported(self):
        names = (("spec.md", "spec.md"), ("links.md", "exports/links.md"), ("coverage.md", "coverage.md"))
        for name, rel in names:
            with self.subTest(file=name), tempfile.TemporaryDirectory() as tmp:
                idea = Path(tmp) / "idea"
                (idea / "exports").mkdir(parents=True)
                (idea / "exports" / "data.json").write_text(
                    (FIX / "valid_wave1_blocks.json").read_text(encoding="utf-8"), encoding="utf-8")
                (idea / "exports" / "links.md").write_text("", encoding="utf-8")
                (idea / rel).write_bytes("# Đà Lạt".encode("cp1258", errors="replace"))
                problems = package_check.check_path(idea)
                self.assertEqual(len(problems), 1)
                self.assertTrue(problems[0].startswith(f"unreadable: {idea / rel} is not UTF-8 text"), problems)
                (idea / rel).write_text("", encoding="utf-8")
                (idea / rel).chmod(0)
                try:
                    problems = package_check.check_path(idea)
                finally:
                    (idea / rel).chmod(0o600)
                self.assertEqual(len(problems), 1)
                self.assertTrue(problems[0].startswith(f"unreadable: {idea / rel} could not be read"), problems)

    def test_legacy_package_stays_valid(self):  # G1, FR-014
        self.assertEqual(package_check.check_path(FIX / "valid_legacy_compat.json"), [])

    def test_unknown_type_passes_and_unknown_form_kind_are_named(self):  # G1, SEC-07; spec 013 FR-013
        problems = package_check.check_path(FIX / "valid_unknown_fallbacks.json")
        self.assertEqual(sorted(problems), sorted([
            "bad-block: slide 4 block 3 flow needs form: chevron, stage-gate, funnel, sipoc, or value-chain",
            "bad-block: slide 7 block 3 chart has unknown kind 'pie3d'",
        ]))


def _tech_block(data, sid, index=0):
    return next(s for s in data["tech"]["sections"] if s["id"] == sid)["content"][index]


class TechMirror(unittest.TestCase):
    """A tech block whose `mirror_of` names a board block's `id` is a whole copy of it."""

    W1 = 'section business-context block 1 copies slide 2 block 1 ("Cầu nối chi phí vận hành hàng năm") but '

    def mirror_problems(self, data, code="tech-mirror-mismatch:"):
        return [p for p in package_check.check_data(data) if p.startswith(code)]

    def test_dropped_items_fixture_reports_only_the_mirror(self):
        problems = package_check.check_path(_fixture("invalid_tech_mirror_dropped_items"))
        self.assertEqual(problems, [
            "tech-mirror-mismatch: " + self.W1 + "items has 5 entries on the board and 3 in the tech copy; "
            'first difference at items[1]: board {"label": "Phí tích hợp", "ref": "N-w1-wf-add", "role": "delta", '
            '"sign": 1}, tech {"label": "Tiết kiệm hoàn hàng", "ref": "N-w1-wf-save1", "role": "delta", "sign": -1, '
            '"highlight": true}'])

    def test_changed_ref_is_a_mismatch(self):
        d = _wave(1)
        _tech_block(d, "business-context")["items"][3]["ref"] = "N-w1-wf-save1"
        self.assertEqual(self.mirror_problems(d), [
            "tech-mirror-mismatch: " + self.W1 + 'differs at items[3].ref: board "N-w1-wf-save2", tech "N-w1-wf-save1"'])

    def test_reordered_items_are_a_mismatch(self):
        d = _wave(1)
        items = _tech_block(d, "business-context")["items"]
        items[1], items[2] = items[2], items[1]
        self.assertEqual(self.mirror_problems(d), [
            "tech-mirror-mismatch: " + self.W1 + 'differs at items[1].label: board "Phí tích hợp", tech "Tiết kiệm hoàn hàng"'])

    def test_extra_item_sign_and_gap_marker_are_mismatches(self):
        d = _wave(1)
        _tech_block(d, "business-context")["items"].append({"label": "Thêm", "ref": "N-w1-wf-add"})
        self.assertIn("items has 5 entries on the board and 6 in the tech copy; first difference at items[5]: "
                      'board nothing, tech {"label": "Thêm", "ref": "N-w1-wf-add"}', self.mirror_problems(d)[0])
        d = _wave(1)
        _tech_block(d, "business-context")["items"][1]["sign"] = -1
        self.assertIn("differs at items[1].sign: board 1, tech -1", self.mirror_problems(d)[0])
        d = _wave(3)
        _board_block(d, 2)["children"][0]["gap"] = True
        self.assertIn("differs at children[0].gap: board true, tech nothing", self.mirror_problems(d)[0])

    def test_estimate_label_must_match_where_it_is_carried(self):
        d = _wave(1)
        _tech_block(d, "business-context").pop("estimate_label")
        self.assertEqual(self.mirror_problems(d), [])  # the section still carries it
        next(s for s in d["tech"]["sections"] if s["id"] == "business-context").pop("estimate_label")
        self.assertEqual([p.split(" but ")[1] for p in self.mirror_problems(d)],
                         ["the board shows the estimate label and the tech copy does not"])
        d = _wave(1)
        _board_block(d, 2).pop("estimate_label")
        next(s for s in d["board"]["slides"] if str(s["n"]) == "2").pop("estimate_label", None)
        self.assertEqual([p.split(" but ")[1] for p in self.mirror_problems(d)],
                         ["the tech copy shows the estimate label and the board does not"])

    def test_presentation_and_link_fields_are_not_compared(self):
        d = _wave(1)
        self.assertEqual(_board_block(d, 2)["id"], _tech_block(d, "business-context")["mirror_of"])
        _board_block(d, 2)["place"] = "hero"
        _tech_block(d, "business-context")["id"] = "tech-only"
        self.assertEqual(self.mirror_problems(d), [])

    # Round 7: only an explicit link makes a copy; a renamed linked copy is still one.
    def test_linked_copy_with_dropped_items_fails(self):
        d = _wave(1)
        tech = _tech_block(d, "business-context")
        tech["title"] = "Một bảng khác"
        del tech["items"][1:3]
        self.assertEqual(self.mirror_problems(d), [
            "tech-mirror-mismatch: " + self.W1 + 'differs at title: board "Cầu nối chi phí vận hành hàng năm", '
            'tech "Một bảng khác"'])
        tech["title"] = _board_block(d, 2)["title"]
        self.assertIn("items has 5 entries on the board and 3 in the tech copy", self.mirror_problems(d)[0])

    def test_unlinked_tech_blocks_are_never_compared(self):
        d = _wave(1)
        tech = _tech_block(d, "business-context")
        tech.pop("mirror_of")
        del tech["items"][1:3]  # same title, type and refs it contains: still another block
        self.assertEqual(self.mirror_problems(d), [])
        tech["title"], tech["items"] = "Một bảng khác", [{"label": "Khác", "ref": "N-w1-cost-s2"}]
        self.assertEqual(self.mirror_problems(d), [])

    def test_subset_superset_and_drill_down_without_a_link_pass(self):
        d = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        content = next(s for s in d["tech"]["sections"] if s["id"] == "success-criteria")["content"]
        board_bar = _board_block(d, 7)
        drill = copy.deepcopy(board_bar)
        drill.pop("id", None)
        drill["items"] = drill["items"][:2]  # same title, two of the board's three bars
        content += [{"type": "figures", "items": [{"ref": "N-01"}]},
                    {"type": "figures", "items": [{"ref": f["id"]} for f in d["numbers"]]},
                    drill]
        self.assertEqual([p for p in package_check.check_data(d) if "mirror" in p], [])

    def test_bad_links_are_reported(self):
        def bad(d):
            return self.mirror_problems(d, "bad-mirror:") + self.mirror_problems(d)
        d = _wave(1)
        _tech_block(d, "business-context")["mirror_of"] = "nope"
        self.assertEqual(bad(d), ['bad-mirror: section business-context block 1 mirror_of "nope" '
                                  "names no board block id"])
        d = _wave(1)
        _board_block(d, 4)["id"] = _board_block(d, 2)["id"]
        self.assertEqual(bad(d), ['bad-mirror: slide 4 block 1 repeats id "s2-waterfall" of slide 2 block 1'])
        d = _wave(1)
        _tech_block(d, "business-context")["kind"] = "bar"
        self.assertEqual(bad(d), ["bad-mirror: section business-context block 1 mirrors slide 2 block 1 but its "
                                  "type, kind or form differs: board chart/waterfall/-, tech chart/bar/-"])
        d = _wave(1)
        _board_block(d, 4)["mirror_of"] = "s2-waterfall"
        self.assertEqual(bad(d), ["bad-mirror: slide 4 block 1 has mirror_of; only a tech block names "
                                  "the board block it copies"])
        d = _wave(1)
        _board_block(d, 6)["id"] = " "
        _tech_block(d, "requirements")["mirror_of"] = ["s6-heatmap"]
        self.assertEqual(bad(d), ["bad-mirror: slide 6 block 1 id must be a non-empty string",
                                  "bad-mirror: section requirements block 1 mirror_of must be a non-empty string"])

    def test_example_line_chart_copy_keeps_title_and_target(self):
        d = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        self.assertEqual(self.mirror_problems(d), [])
        tech = _tech_block(d, "business-context", 1)
        tech.pop("target")
        tech["title"] = "Tỷ lệ khách quay lại trong 90 ngày, theo tháng"
        self.assertEqual(self.mirror_problems(d), [
            'tech-mirror-mismatch: section business-context block 2 copies slide 2 block 3 ("Tỷ lệ quay lại trong '
            '90 ngày, theo tháng") but differs at title: board "Tỷ lệ quay lại trong 90 ngày, theo tháng", '
            'tech "Tỷ lệ khách quay lại trong 90 ngày, theo tháng"'])
        tech["title"] = "Tỷ lệ quay lại trong 90 ngày, theo tháng"
        self.assertIn('differs at target: board {"ref": "N-02", "label": "Mục tiêu"}, tech nothing',
                      self.mirror_problems(d)[0])

    # N10: a slide-wide label counts for a board block only when the block shows an estimate.
    def test_slide_label_counts_only_for_a_block_with_an_estimate(self):
        d = _wave(1)
        slide = next(s for s in d["board"]["slides"] if str(s["n"]) == "8")
        slide["estimate_label"] = "not tech-reviewed"
        slide["blocks"][0]["id"] = "s8-hbar"
        hbar = copy.deepcopy(slide["blocks"][0])
        self.assertFalse(any(package_check._is_estimate(f) for f in d["numbers"]
                             if f["id"] in {fid for fid, _ in package_check._refs_in(hbar)}))
        hbar["mirror_of"] = hbar.pop("id")
        next(s for s in d["tech"]["sections"] if s["id"] == "ai-fit")["content"] = [hbar]
        self.assertEqual(self.mirror_problems(d), [])
        d = _wave(1)  # a block that does show an estimate still needs the label on its copy
        _board_block(d, 2).pop("estimate_label")
        next(s for s in d["board"]["slides"] if str(s["n"]) == "2")["estimate_label"] = "not tech-reviewed"
        _tech_block(d, "business-context").pop("estimate_label")
        next(s for s in d["tech"]["sections"] if s["id"] == "business-context").pop("estimate_label")
        self.assertEqual([p.split(" but ")[1] for p in self.mirror_problems(d)],
                         ["the board shows the estimate label and the tech copy does not"])

    # R6-1 / R7-1: linked pairs only, so the check runs in linear time.
    def test_linked_pairs_are_checked_in_linear_time(self):
        n = 200
        def blocks(key, last):
            return [{"type": "chart", "kind": "bar", "title": "Cùng tiêu đề", key: f"b{i}",
                     "items": [{"ref": f"N-{k}"} for k in range(n - 1)] + [{"ref": last}]} for i in range(n)]
        slides = [{"n": 1, "blocks": blocks("id", "N-board")}]
        sections = [{"id": "s", "content": blocks("mirror_of", "N-tech")}]
        start = time.perf_counter()
        problems = package_check._tech_mirror_problems(slides, sections, {})
        self.assertLess(time.perf_counter() - start, 2.0)
        self.assertEqual(len(problems), n)
        self.assertIn(f"section s block {n} copies slide 1 block {n} (", problems[-1])
        self.assertTrue(problems[0].endswith(f'differs at items[{n - 1}].ref: board "N-board", tech "N-tech"'))

    # R7-2: a large board block copied by many small linked tech blocks.
    def test_many_small_copies_of_a_large_block_are_fast(self):
        cases = {
            "list": ({"type": "x", "id": "a", "items": [{"label": f"mục {i}"} for i in range(40000)]},
                     "differs at items: board [{"),
            "object": ({"type": "x", "id": "a", "items": {f"k{i}": i for i in range(40000)}},
                       "differs at items: board {"),
            "string": ({"type": "x", "id": "a", "items": "chữ " * 250000}, 'differs at items: board "chữ'),
        }
        for name, (board, expected) in cases.items():
            with self.subTest(name):
                sections = [{"id": "s", "content": [{"type": "x", "mirror_of": "a"} for _ in range(4000)]}]
                start = time.perf_counter()
                problems = package_check._tech_mirror_problems([{"n": 1, "blocks": [board]}], sections, {})
                self.assertLess(time.perf_counter() - start, 2.0)
                self.assertEqual(len(problems), 4000)
                self.assertIn(expected, problems[0])
                self.assertLess(len(problems[0]), 400)
                self.assertTrue(problems[0].endswith('..., tech nothing'))
        # A wide object compared key by key stops at the first difference.
        board = {"type": "x", "id": "a", "wide": {f"k{i}": i for i in range(40000)}}
        tech = {"type": "x", "mirror_of": "a", "wide": {"k0": -1}}
        start = time.perf_counter()
        problems = package_check._tech_mirror_problems(
            [{"n": 1, "blocks": [board]}], [{"id": "s", "content": [dict(tech) for _ in range(4000)]}], {})
        self.assertLess(time.perf_counter() - start, 2.0)
        self.assertTrue(problems[0].endswith("differs at wide.k0: board 0, tech -1"))

    def test_brief_previews_small_values_whole(self):
        self.assertEqual(package_check._brief({"a": [1, "x"], "b": None}), '{"a": [1, "x"], "b": null}')
        self.assertEqual(package_check._brief(float("nan")), "NaN")
        long = package_check._brief(list(range(1000)))
        self.assertEqual(len(long), 160)
        self.assertEqual(long, json.dumps(list(range(1000)))[:157] + "...")

    def test_identical_nan_is_equal(self):
        nan = float("nan")
        self.assertIsNone(package_check._first_difference({"x": [nan]}, {"x": [nan]}))
        board = {"type": "chart", "kind": "bar", "title": "T", "id": "a", "x": nan, "items": [{"ref": "N-1"}]}
        tech = {k: v for k, v in board.items() if k != "id"}
        tech["mirror_of"] = "a"
        self.assertEqual(package_check._tech_mirror_problems(
            [{"n": 1, "blocks": [board]}], [{"id": "s", "content": [tech]}], {}), [])

    def test_comparison_is_bounded_by_the_list_cap(self):
        d = _wave(1)
        board, tech = _board_block(d, 2), _tech_block(d, "business-context")
        board["items"] = [dict(board["items"][0]) for _ in range(package_check.MAX_BLOCK_ITEMS + 5)]
        tech["items"] = [dict(board["items"][0]) for _ in range(package_check.MAX_BLOCK_ITEMS)]
        tech["items"] += [{"label": "khác"}] * 5  # past the cap: never drawn, never compared
        self.assertEqual(self.mirror_problems(d), [])


class InvalidFixtures(unittest.TestCase):
    def test_every_invalid_fixture_has_an_expectation(self):
        on_disk = {p.stem if p.suffix == ".json" else p.name
                   for p in FIX.iterdir() if p.name.startswith("invalid_")}
        self.assertEqual(on_disk, set(EXPECTED))

    def test_each_seeded_fault_is_caught(self):
        for name, needles in EXPECTED.items():
            with self.subTest(fixture=name):
                problems = package_check.check_path(_fixture(name))
                self.assertTrue(problems, f"{name}: nothing caught")
                for needle in needles:
                    self.assertTrue(any(needle in p for p in problems),
                                    f"{name}: no problem containing {needle!r}; got {problems}")

    def test_single_fault_fixtures_report_only_their_fault(self):
        # A fixture seeds one fault, so unrelated rules must stay quiet.
        problems = package_check.check_path(_fixture("invalid_unsourced_chart"))
        self.assertEqual([p.split(":")[0] for p in problems], ["unsourced-chart"])
        problems = package_check.check_path(_fixture("invalid_chart_no_period"))
        self.assertEqual([p.split(":")[0] for p in problems], ["chart-no-period"])
        problems = package_check.check_path(_fixture("invalid_estimate_unlabelled"))
        self.assertEqual([p.split(":")[0] for p in problems], ["missing-estimate-label"])
        # Ids in source_fields and on the appendix are not slide text (spec 011 FR-019).
        problems = package_check.check_path(_fixture("invalid_record_id_on_slide"))
        self.assertEqual([p.split(":")[0] for p in problems], ["record-id-on-slide"] * 3)

    def test_an_earlier_version_may_cite_records_in_a_source_line(self):  # code review B1, FR-030
        pre = HERE / "fixtures" / "workspace" / "pre-009-idea"
        self.assertEqual(package_check.check_path(pre), [])
        problems = package_check.check_path(pre, new_export=True)
        self.assertEqual([p.split(":")[0] for p in problems], ["record-id-on-slide"] * 2, problems)
        self.assertTrue(all("source" in p for p in problems), problems)

    def test_a_place_or_product_code_is_not_a_record_id(self):
        board = {"slides": [{"n": 2, "title": "Khu A-2 và mẫu D-15 bán chậm nhất"}]}
        self.assertEqual(package_check.record_id_problems(board), [])


class Cli(unittest.TestCase):
    def _run(self, arg):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = package_check.main([str(arg)])
        return code, out.getvalue()

    def test_exit_zero_on_valid_folder_and_file(self):
        self.assertEqual(self._run(FIX / "valid")[0], 0)
        self.assertEqual(self._run(FIX / "valid" / "exports" / "data.json")[0], 0)

    def test_exit_one_and_prints_problems(self):
        code, out = self._run(_fixture("invalid_unsourced_chart"))
        self.assertEqual(code, 1)
        self.assertIn("unsourced-chart", out)

    def test_exit_two_when_unreadable(self):
        self.assertEqual(self._run(FIX / "does-not-exist")[0], 2)


def _zip(path, names):
    import zipfile
    with zipfile.ZipFile(path, "w") as archive:
        for name in names:
            archive.writestr(name, "<x/>")


_PDF = b"%PDF-1.7\n1 0 obj <<>> endobj\ntrailer <<>>\n%%EOF\n"


class ExportFiles(unittest.TestCase):
    """Spec 008: the four optional export files, their type, and unknown names."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.idea = Path(self._tmp.name) / "idea"
        shutil.copytree(FIX / "valid", self.idea)
        self.exports = self.idea / "exports"

    def tearDown(self):
        self._tmp.cleanup()

    def _codes(self):
        return [p for p in package_check.check_path(self.idea) if p.split(":")[0] in ("unexpected-export", "bad-export-file")]

    def test_the_four_optional_files_of_their_type_pass(self):
        (self.exports / "board-deck.pdf").write_bytes(_PDF)
        (self.exports / "tech-prd.pdf").write_bytes(_PDF)
        _zip(self.exports / "board-deck.pptx", ["[Content_Types].xml", "ppt/presentation.xml"])
        _zip(self.exports / "tech-prd.docx", ["[Content_Types].xml", "word/document.xml"])
        (self.exports / "history" / "2026-11-05").mkdir(parents=True)
        self.assertEqual(package_check.check_path(self.idea), [])

    def test_view_folder_beside_exports_is_accepted(self):
        (self.idea / "view" / "blocks").mkdir(parents=True)
        (self.idea / "view" / "page.json").write_text("{}", encoding="utf-8")
        self.assertEqual(package_check.check_path(self.idea), [])

    def test_unknown_export_name_is_refused(self):
        for name in ("deck.pdf", "board-deck.docx", "tech-prd.pptx", "board-deck.PDF"):
            with self.subTest(name=name):
                (self.exports / name).write_bytes(_PDF)
                self.assertEqual(self._codes(), [f"unexpected-export: exports/{name} is not a file packaging writes"])
                (self.exports / name).unlink()

    def test_defective_optional_files_are_named(self):
        cases = {
            "board-deck.pdf": (b"", "is empty"),
            "tech-prd.pdf": (b"<html>not a pdf</html>", "does not start with the PDF header"),
        }
        for name, (raw, reason) in cases.items():
            with self.subTest(name=name):
                (self.exports / name).write_bytes(raw)
                self.assertEqual(self._codes(), [f"bad-export-file: exports/{name} {reason}"])
                (self.exports / name).unlink()
        with self.subTest("cut-off pdf"):
            (self.exports / "board-deck.pdf").write_bytes(_PDF[:-7])
            self.assertEqual(self._codes(), ["bad-export-file: exports/board-deck.pdf has no PDF end marker"])
            (self.exports / "board-deck.pdf").unlink()
        with self.subTest("pptx as text"):
            (self.exports / "board-deck.pptx").write_text("slides", encoding="utf-8")
            self.assertEqual(self._codes(), ["bad-export-file: exports/board-deck.pptx is not a zip file"])
            (self.exports / "board-deck.pptx").unlink()
        with self.subTest("docx named pptx"):
            _zip(self.exports / "board-deck.pptx", ["[Content_Types].xml", "word/document.xml"])
            self.assertEqual(self._codes(), ["bad-export-file: exports/board-deck.pptx lacks ppt/presentation.xml"])
            (self.exports / "board-deck.pptx").unlink()
        with self.subTest("docx without content types"):
            _zip(self.exports / "tech-prd.docx", ["word/document.xml"])
            self.assertEqual(self._codes(), ["bad-export-file: exports/tech-prd.docx lacks [Content_Types].xml"])

    def test_optional_file_may_not_be_a_symlink_or_folder(self):
        outside = Path(self._tmp.name) / "outside.pdf"
        outside.write_bytes(_PDF)
        (self.exports / "board-deck.pdf").symlink_to(outside)
        (self.exports / "tech-prd.pdf").mkdir()
        self.assertEqual(self._codes(), [
            "bad-export-file: exports/board-deck.pdf is not a regular file inside the idea folder",
            "bad-export-file: exports/tech-prd.pdf is not a regular file inside the idea folder",
        ])

    def test_entries_gone_after_the_listing_are_reported(self):  # PR 79 re-review 1, code 2
        import unittest.mock
        real = os.listdir

        def listing(*a, **kw):  # the folder as it was listed, before history and a PDF were removed
            return real(*a, **kw) + ["history", "board-deck.pdf"]
        with unittest.mock.patch.object(package_check.os, "listdir", listing):
            self.assertEqual(self._codes(), ["bad-export-file: exports/board-deck.pdf could not be read "
                                             "(it was removed while the check ran)"])

    def test_cli_exits_one_on_a_bad_export_file(self):
        (self.exports / "board-deck.pdf").write_bytes(b"")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(package_check.main([str(self.idea)]), 1)
        self.assertIn("bad-export-file", out.getvalue())


class DeckAlone(unittest.TestCase):  # spec 011 T003, T004
    def _alone(self):
        return json.loads((FIX / "valid_deck_alone.json").read_text(encoding="utf-8"))

    def test_deck_without_tech_is_valid(self):
        self.assertEqual(package_check.check_path(FIX / "valid_deck_alone.json"), [])

    def test_deck_alone_needs_not_applicable(self):
        for status in ("not-tech-reviewed", "tech-reviewed", None):
            data = self._alone()
            data["idea"]["estimate_status"] = status
            with self.subTest(status=status):
                self.assertTrue(any(p.startswith("bad-estimate-status:") for p in package_check.check_data(data)))

    def test_not_applicable_with_tech_is_refused(self):
        data = json.loads((FIX / "valid" / "exports" / "data.json").read_text(encoding="utf-8"))
        data["idea"]["estimate_status"] = "not-applicable"
        self.assertTrue(any(p.startswith("bad-estimate-status:") for p in package_check.check_data(data)))

    def test_deck_alone_refuses_an_estimate_label(self):
        data = self._alone()
        data["board"]["slides"][0]["estimate_label"] = "not tech-reviewed"
        self.assertTrue(any(p.startswith("stale-estimate-label:") and "no tech document" in p
                            for p in package_check.check_data(data)))

    def test_deck_alone_needs_no_sections_and_no_estimate_label(self):
        data = self._alone()
        for fig in data["numbers"]:
            fig["estimate"] = True
        self.assertEqual(package_check.check_data(data), [])

    def test_tech_present_keeps_its_section_check(self):
        data = json.loads((FIX / "valid" / "exports" / "data.json").read_text(encoding="utf-8"))
        data["tech"]["sections"] = data["tech"]["sections"][1:]
        self.assertTrue(any(p.startswith("missing-section:") for p in package_check.check_data(data)))

    def test_every_label_is_accepted_and_others_refused(self):
        for label in ("measured", "confirmed", "assumed"):
            data = self._alone()
            data["numbers"][0]["label"] = label
            with self.subTest(label=label):
                self.assertEqual(package_check.check_data(data), [])
        data = self._alone()
        data["numbers"][0]["label"] = "guessed"
        self.assertTrue(any(p.startswith("figure-incomplete:") for p in package_check.check_data(data)))

    def test_blank_basis_is_no_basis(self):
        data = self._alone()
        next(f for f in data["numbers"] if f["label"] == "projected")["basis"] = "  "
        self.assertTrue(any(p.startswith("bad-projection:") for p in package_check.check_data(data)))

    def test_recorded_tech_review_lets_the_state_stand(self):
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp) / "idea"
            shutil.copytree(FIX / "invalid_false_review", idea)
            with open(idea / "decisions.md", "a", encoding="utf-8") as f:
                f.write("\n## D-002 — Kỹ thuật xem lại ước tính\n\n- date: 2026-11-20\n- type: tech-review\n"
                        "- text: Nhóm kỹ thuật giữ nguyên các ước tính.\n- reason: Người dùng báo lại\n")
            self.assertEqual(package_check.check_path(idea), [])

    def test_a_tech_review_line_outside_a_decision_entry_is_no_record(self):  # security review B1, FR-023
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp) / "idea"
            shutil.copytree(FIX / "invalid_false_review", idea)
            with open(idea / "decisions.md", "a", encoding="utf-8") as f:
                f.write("\n## Ví dụ ghi chép\n\n- type: tech-review\n- text: Chỉ là ví dụ.\n")
            self.assertTrue(any(p.startswith("false-review:") for p in package_check.check_path(idea)))

    def test_a_tech_review_with_no_date_or_text_is_no_record(self):  # security re-review B1, FR-023
        entry = "## D-002 — Xem lại\n\n- type: tech-review\n"
        for lines, stands in (("", False), ("- date: 2026-11-20\n", False), ("- text: Giữ nguyên.\n", False),
                              ("- date: 2026-11-20\n- text: Giữ nguyên.\n", True)):
            with self.subTest(lines=lines):
                self.assertEqual(package_check._records_tech_review(entry + lines), stands)

    def test_without_the_document_no_tech_link_is_current(self):  # code review B3, FR-025b
        data = self._alone()
        data["links"]["tech_artifact"] = "https://claude.ai/artifacts/old-tech"
        self.assertTrue(any(p.startswith("links-mismatch:") and "tech_artifact" in p
                            for p in package_check.check_data(data)))

    def test_tech_reviewed_data_alone_is_accepted_with_a_note(self):
        notes = []
        self.assertEqual(package_check.check_path(FIX / "valid_tech_reviewed.json", notes=notes), [])
        self.assertTrue(any("tech-review" in n for n in notes), notes)


class ReviewDeck(unittest.TestCase):  # spec 011 T018, T019, contracts/review-deck.md
    def _review(self):
        return json.loads((FIX / "valid_review" / "exports" / "data.json").read_text(encoding="utf-8"))

    def _codes(self, data, code):
        return [p for p in package_check.check_data(data) if p.startswith(code + ":")]

    def test_review_folder_passes_as_a_new_export(self):
        self.assertEqual(package_check.check_path(FIX / "valid_review", new_export=True), [])

    def _copy_review(self, tmp):
        idea = Path(tmp) / "idea"
        shutil.copytree(FIX / "valid_review", idea)
        return idea

    def test_an_approver_question_inside_a_comment_is_not_a_record(self):  # code review B4
        with tempfile.TemporaryDirectory() as tmp:
            idea = self._copy_review(tmp)
            with open(idea / "spec.md", "a", encoding="utf-8") as f:
                f.write('\n<!--\n- AQ-9: "Ví dụ trong ghi chú" (Ai đó, undated)\n-->\n')
            self.assertEqual(package_check.check_path(idea, new_export=True), [])

    def test_a_slide_that_holds_only_a_gap_answers_no_question(self):  # code review B4, FR-016
        data = self._review()
        data["board"]["slides"] = [s for s in data["board"]["slides"] if s["n"] != 4]
        data["gaps"] = [{"field": "Lợi nhuận thu về", "slide": 4}]
        problems = self._codes(data, "unanswered-question")
        self.assertTrue(any("AQ-1" in p for p in problems), problems)

    def test_an_open_question_needs_its_row_text_and_owner_in_the_appendix(self):  # code review B4, FR-016
        for field in ("owner", "text"):
            with self.subTest(field=field):
                data = self._review()
                appendix = next(s for s in data["board"]["slides"] if s["n"] == "appendix")
                next(b for b in appendix["blocks"] if b["type"] == "questions")["items"][0][field] = ""
                problems = self._codes(data, "unanswered-question")
                self.assertTrue(any("AQ-2" in p and "Q-001" in p for p in problems), problems)

    def test_a_gap_on_a_left_out_role_is_refused(self):  # code review B5, FR-017
        data = self._review()
        data["gaps"] = [{"field": "Mốc xem lại", "slide": 8}]
        self.assertTrue(any("slide 8" in p for p in self._codes(data, "bad-order")), self._codes(data, "bad-order"))

    def test_ids_a_list_or_question_row_shows_are_checked(self):  # code review B6, FR-019
        data = self._review()
        slide = next(s for s in data["board"]["slides"] if s["n"] == 5)
        slide["blocks"].append({"type": "list", "items": [{"id": "D-001", "text": "Giữ đội đứng quầy"}]})
        slide["blocks"].append({"type": "questions", "items": [{"id": "Q-002", "text": "Ai trực?", "owner": "Cửa hàng"}]})
        problems = self._codes(data, "record-id-on-slide")
        self.assertEqual(sorted(p.split(" shows ")[1].split(";")[0] for p in problems), ["D-001", "Q-002"], problems)
        self.assertEqual(self._codes(self._review(), "record-id-on-slide"), [], "the appendix may show ids")

    def test_missing_kind_reads_as_build(self):
        data = json.loads((FIX / "valid_deck_alone.json").read_text(encoding="utf-8"))
        data["idea"]["kind"] = "build"
        self.assertEqual(package_check.check_data(data), [])

    def test_build_refuses_a_period(self):
        data = json.loads((FIX / "valid_deck_alone.json").read_text(encoding="utf-8"))
        data["idea"]["period"] = {"from": "2026-01", "to": "2026-12", "real_until": "2026-12-31"}
        problems = package_check.check_data(data)
        self.assertTrue(any(p.startswith("bad-period:") and "build" in p for p in problems), problems)

    def test_a_review_keeps_the_order_its_owner_chose(self):  # spec 014: a review behaves as before
        data = self._review()
        self.assertNotEqual(data["board"]["order"][0], 9)
        self.assertEqual(self._codes(data, "bad-order"), [])
        # Parts 1 and 4 are plain roles in a review: each may be left out with its reason.
        for role in (1, 4):
            data = self._review()
            data["board"]["order"].remove(role)
            data["board"]["left_out"].append({"n": role, "reason": "Chủ ý tưởng bỏ trang này"})
            data["board"]["slides"] = [s for s in data["board"]["slides"] if s["n"] != role]
            data["board"].pop("questions")
            with self.subTest(role=role):
                self.assertEqual(self._codes(data, "bad-order"), [])

    def test_review_needs_a_period(self):
        data = self._review()
        del data["idea"]["period"]
        self.assertTrue(self._codes(data, "bad-period"))
        data["idea"]["period"] = {"from": "2026-12", "to": "2026-01", "real_until": "2026-11-30"}
        self.assertTrue(self._codes(data, "bad-period"))

    def test_without_order_a_review_shows_every_role(self):
        data = self._review()
        del data["board"]["order"]
        # Role 8 is then shown, so it cannot also be left out, and its slide is missing.
        self.assertTrue(self._codes(data, "bad-order"))
        data["board"]["left_out"] = []
        self.assertTrue(any("slide 8" in p for p in self._codes(data, "missing-slide")))

    def test_order_must_account_for_every_role(self):
        for order, left in (([1, 2, 3, 4, 5, 6, 7, 9, "appendix"], []),            # 8 neither shown nor left out
                            ([1, 2, 3, 4, 5, 6, 7, 8, 9, "appendix"], [{"n": 8, "reason": "x"}]),  # 8 both
                            ([1, 2, 3, 4, 5, 6, 7, 8, "appendix"], [{"n": 9, "reason": "x"}]),     # proposal left out
                            ([1, 2, 3, 4, 5, 6, 7, 9], [{"n": 8, "reason": "x"}]),                  # no appendix
                            ([1, 2, 3, 4, 5, 6, 7, 9, "appendix", 10], [{"n": 8, "reason": "x"}]),  # unknown role
                            ([1, 2, 3, 4, 5, 6, 7, 9, "appendix"], [{"n": "appendix", "reason": "x"}])):
            data = self._review()
            data["board"]["order"], data["board"]["left_out"] = order, left
            with self.subTest(order=order, left=left):
                self.assertTrue(self._codes(data, "bad-order"))

    def test_a_slide_for_a_left_out_role_is_refused(self):
        data = self._review()
        extra = copy.deepcopy(data["board"]["slides"][0])
        extra["n"] = 8
        data["board"]["slides"].append(extra)
        self.assertTrue(any("slide 8" in p for p in self._codes(data, "bad-order")))

    def test_questions_take_one_of_two_forms(self):
        for entry in ({"id": "AQ-1", "text": "x"}, {"id": "AQ-1", "text": "x", "slide": 4, "open_question": "Q-001"},
                      {"id": "", "text": "x", "slide": 4}, {"id": "AQ-1", "text": " ", "slide": 4}):
            data = self._review()
            data["board"]["questions"] = [entry]
            with self.subTest(entry=entry):
                self.assertTrue(self._codes(data, "unanswered-question"))

    def test_a_question_on_a_left_out_slide_is_unanswered_in_data_alone(self):
        data = self._review()
        data["board"]["questions"][0]["slide"] = 8
        self.assertTrue(any("AQ-1" in p for p in self._codes(data, "unanswered-question")))

    def test_open_question_must_be_on_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp) / "idea"
            shutil.copytree(FIX / "valid_review", idea)
            data = json.loads((idea / "exports" / "data.json").read_text(encoding="utf-8"))
            data["board"]["questions"][1]["open_question"] = "Q-009"
            (idea / "exports" / "data.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            problems = package_check.check_path(idea)
            self.assertTrue(any(p.startswith("unanswered-question:") and "Q-009" in p for p in problems), problems)

    def test_a_build_deck_answers_recorded_approver_questions_too(self):
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp) / "idea"
            shutil.copytree(EXAMPLE, idea)
            spec = idea / "spec.md"
            spec.write_text(spec.read_text(encoding="utf-8") + '\n- AQ-1: "Bao giờ hoàn vốn?" (giám đốc, undated)\n',
                            encoding="utf-8")
            problems = package_check.check_path(idea)
            self.assertIn("unanswered-question: AQ-1 is recorded in spec.md but not in board.questions", problems)

    def test_data_alone_skips_the_spec_comparison_with_a_note(self):
        notes = []
        path = FIX / "valid_review" / "exports" / "data.json"
        data = self._review()
        data["board"]["questions"] = data["board"]["questions"][:1]
        with tempfile.TemporaryDirectory() as tmp:
            alone = Path(tmp) / "data.json"
            alone.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertEqual(package_check.check_path(alone, notes=notes), [])
        self.assertTrue(any("approver questions" in n for n in notes), notes)
        self.assertEqual(package_check.check_path(path, notes=[]), [])

    def test_review_cards_follow_the_review_map(self):
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp) / "idea"
            shutil.copytree(FIX / "valid_review", idea)
            data = json.loads((idea / "exports" / "data.json").read_text(encoding="utf-8"))
            appendix = next(s for s in data["board"]["slides"] if s["n"] == "appendix")
            appendix["frameworks"] = []  # okr fills O, whose only role (8) is left out
            data["board"]["frameworks"] = [f for f in data["board"]["frameworks"] if f["id"] != "okr"]
            (idea / "exports" / "data.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            problems = package_check.check_path(idea)
            self.assertIn("unnamed-applied-card: okr (category O) is applied but not named in frameworks[] of "
                          "the appendix", problems)

    def test_review_category_map_lives_beside_the_build_one(self):
        self.assertEqual(package_check.REVIEW_CATEGORY_SLIDES, {
            "E": {"1", "6"}, "C": {"2", "4"}, "M": {"3", "4", "7", "9"}, "D": {"3", "9"},
            "A": {"5"}, "K": {"5", "8"}, "L": {"6"}, "O": {"8"}})


class DeckOrder(unittest.TestCase):  # spec 014 T015, data-model.md "data.json"
    """A new initiative's deck follows its argument: the decision first; the options, risks and appendix always shown."""

    def _data(self, order=None, left_out=()):
        data = json.loads((FIX / "valid_deck_alone.json").read_text(encoding="utf-8"))
        if order is not None:
            data["board"]["order"] = order
        if left_out:
            data["board"]["left_out"] = [{"n": n, "reason": "Không ảnh hưởng quyết định này"} for n in left_out]
        gone = {str(n) for n in left_out}
        data["board"]["slides"] = [s for s in data["board"]["slides"] if str(s["n"]) not in gone]
        return data

    def _order_problems(self, data):
        return [p for p in package_check.check_data(data) if p.startswith("bad-order:")]

    def test_no_order_keeps_the_nine_parts(self):
        self.assertEqual(package_check.check_data(self._data()), [])
        missing = self._data()
        missing["board"]["slides"] = [s for s in missing["board"]["slides"] if s["n"] != 6]
        self.assertTrue(any(p.startswith("missing-slide: slide 6") for p in package_check.check_data(missing)))

    def test_an_order_and_parts_left_out_pass(self):
        self.assertEqual(package_check.check_data(self._data([1, 8, 4, 2, 3, 5, 6, 7, 9, "appendix"])), [])
        self.assertEqual(package_check.check_data(self._data([1, 4, 2, 3, 5, 7, 8, "appendix"], [6, 9])), [])
        data = self._data([1, 4, 2, 3, 5, 7, 8, "appendix"], [6, 9])
        data["idea"]["kind"] = "build"
        self.assertEqual(package_check.check_data(data), [])

    def test_each_part_the_board_always_sees(self):
        parts = [1, 2, 3, 4, 5, 6, 7, 8, 9, "appendix"]
        for part in (1, 4, 8, "appendix"):
            with self.subTest(part=part):
                problems = self._order_problems(self._data([p for p in parts if p != part], [part]))
                self.assertTrue(any(f"leaves out {part}" in p for p in problems), problems)

    def test_the_decision_opens_a_written_order(self):
        problems = self._order_problems(self._data([2, 1, 3, 4, 5, 6, 7, 8, 9, "appendix"]))
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("must start with 1", problems[0])

    def test_every_part_is_shown_or_left_out_with_a_reason(self):
        problems = self._order_problems(self._data([1, 2, 3, 4, 5, 6, 7, 8, "appendix"]))
        self.assertTrue(any("role 9 is neither shown nor left out" in p for p in problems), problems)
        data = self._data([1, 2, 3, 4, 5, 6, 7, 8, "appendix"], [9])
        data["board"]["left_out"][0]["reason"] = " "
        self.assertTrue(any("has no reason" in p for p in self._order_problems(data)))

    def test_a_method_on_a_part_left_out_is_named_in_the_appendix(self):
        coverage = {"categories": {"L": {"frameworks": ["adkar"]}}}
        data = self._data([1, 2, 3, 4, 5, 6, 7, 8, "appendix"], [9])
        self.assertTrue(any(p.startswith("unnamed-applied-card: adkar") and p.endswith("the appendix")
                            for p in package_check.check_applied_cards(data, coverage)))
        next(s for s in data["board"]["slides"] if s["n"] == "appendix")["frameworks"] = [{"id": "adkar", "name": "ADKAR"}]
        self.assertEqual(package_check.check_applied_cards(data, coverage), [])


class MethodTrace(unittest.TestCase):  # spec 014 FR-017, research R6
    """A method named in an output rests on a record on file, or on the answered card tag of an earlier version."""

    def _idea(self, tmp, reason=None, tag=False, files=None, links=True):
        idea = Path(tmp) / "idea"
        shutil.copytree(FIX / "invalid_framework_untraced", idea)
        spec = "## Clarifications\n### Session 2026-12-01\n- Q: Vì sao có thể hỏng? → A: Giao chậm.%s\n" % (
            " [card: pre-mortem]" if tag else "")
        spec += "## Requirements\n- **FR-001**: Nhắc nhân viên\n## Success Criteria\n- **SC-001**: Giảm đơn trễ\n"
        (idea / "spec.md").write_text(spec, encoding="utf-8")
        for name, text in (files or {}).items():
            (idea / name).write_text(text, encoding="utf-8")
        if reason is not None:
            (idea / "coverage.md").write_text(
                "---\ncategories:\n  K:\n    status: clear\n    frameworks: [pre-mortem]\n"
                "    framework_reasons:\n      pre-mortem: %s\n---\n" % reason, encoding="utf-8")
        if not links:
            (idea / "exports" / "links.md").unlink()
        return idea

    def _untraced(self, **kwargs):
        with tempfile.TemporaryDirectory() as tmp:
            return [p for p in package_check.check_path(self._idea(tmp, **kwargs)) if p.startswith("untraced-framework:")]

    def test_the_answered_tag_of_an_earlier_version_passes(self):
        self.assertEqual(self._untraced(tag=True), [])
        self.assertEqual(self._untraced(tag=True, reason='"fits the open risk category"'), [])

    def test_a_reason_naming_a_record_on_file_passes(self):
        heading = "---\nidea: x\n---\n\n## %s — Giao chậm\n\n- text: Khách bỏ vì giao chậm.\n"
        resolved = heading % "Q-001" + "- status: resolved (D-004)\n"
        for record, files in (("D-004", {"decisions.md": heading % "D-004"}), ("A-002", {"assumptions.md": heading % "A-002"}),
                              ("Q-001", {"open-questions.md": resolved, "decisions.md": heading % "D-004"}), ("SC-001", {}), ("FR-001", {}),
                              # What an owner typed by hand, and a reason without a text, say something too.
                              ("D-005", {"decisions.md": "## D-005 — Giao chậm\nKhách bỏ vì giao chậm.\n"}),
                              ("D-006", {"decisions.md": "## D-006 — Giao chậm\n- type: dismissed-risk\n- reason: Chấp nhận.\n"})):
            with self.subTest(record=record):
                self.assertEqual(self._untraced(reason=f'"{record}"', files=files), [])
        # One record on file is enough, in a sentence or a list too.
        files = {"decisions.md": heading % "D-004"}
        self.assertEqual(self._untraced(reason='"rests on D-004 and A-099"', files=files), [])
        self.assertEqual(self._untraced(reason="[A-099, D-004]", files=files), [])

    def test_an_empty_record_or_a_question_is_no_evidence(self):
        entry = "## %s — Giao chậm\n\n"
        for record, files in (
                ("D-004", {"decisions.md": entry % "D-004"}),
                ("D-004", {"decisions.md": entry % "D-004" + "- date: 2026-12-01\n- type: answer\n- text:\n"
                                           + "\n## D-005 — Khác\n- text: Khác.\n"}),
                ("A-002", {"assumptions.md": entry % "A-002" + "- text: chưa làm rõ, chờ Q-003\n- tested: no\n"}),
                ("Q-001", {"open-questions.md": entry % "Q-001" + "- text: Ai giao?\n- status: open\n"}),
                ("Q-001", {"open-questions.md": entry % "Q-001" + "- text: Ai giao?\n"}),
                # A resolved question holds only the question: its answer is the decision it names.
                ("Q-001", {"open-questions.md": entry % "Q-001" + "- text: Ai giao?\n- status: resolved\n"}),
                ("Q-001", {"open-questions.md": entry % "Q-001" + "- text: Ai giao?\n- status: resolved (D-004)\n"}),
                ("Q-001", {"open-questions.md": entry % "Q-001" + "- text: Ai giao?\n- status: resolved (D-004)\n",
                           "decisions.md": entry % "D-004" + "- type: answer\n- text: chưa làm rõ\n\n## D-005 — Khác\n- text: Khác.\n"}),
                # The decision stands in decisions.md; its id heading an entry of another file answers nothing.
                ("Q-001", {"open-questions.md": entry % "Q-001" + "- text: Ai giao?\n- status: resolved (D-004)\n",
                           "assumptions.md": entry % "D-004" + "- text: Kho giao.\n"}),
                ("Q-001", {"open-questions.md": entry % "Q-001" + "- text: Ai giao?\n- status: resolved (D-004)\n\n"
                                                + entry % "D-004" + "- text: Kho giao.\n"}),
                ("FR-002", {}), ("SC-002", {})):
            with self.subTest(record=record, files=files):
                with tempfile.TemporaryDirectory() as tmp:
                    idea = self._idea(tmp, reason=f'"{record}"', files=files)
                    with open(idea / "spec.md", "a", encoding="utf-8") as f:
                        f.write("- **FR-002**:\n- **SC-002**: chưa làm rõ\n")
                    problems = [p for p in package_check.check_path(idea) if p.startswith("untraced-framework:")]
                self.assertTrue(problems)
                self.assertIn(record, problems[0])

    def test_an_approver_question_alone_is_no_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            idea = self._idea(tmp, reason='"AQ-1"')
            with open(idea / "spec.md", "a", encoding="utf-8") as f:
                f.write('## Problem & Why\nAQ-1: "Bao giờ thu hồi vốn?" (giám đốc, undated)\n')
            self.assertTrue([p for p in package_check.check_path(idea) if p.startswith("untraced-framework:")])

    def test_a_reason_with_no_record_on_file_says_what_to_write(self):
        commented = {"decisions.md": "<!--\n## D-004 — mẫu\n-->\n"}
        for reason, files in (('"fits the open risk category"', None), ('"D-099"', None), ('"D-004"', commented),
                              ("null", None), (None, None)):
            with self.subTest(reason=reason, files=files):
                problems = self._untraced(reason=reason, files=files)
                self.assertTrue(problems)
                self.assertIn("framework_reasons", problems[0])
                self.assertIn("pre-mortem", problems[0])
        self.assertIn("D-099", self._untraced(reason='"D-099"')[0])

    def test_the_trace_is_read_before_links_md_exists(self):
        # The first pack run comes before links.md is written (core/package.md §7 step 4, §10).
        files = {"decisions.md": "## D-004 — Giao chậm\n- text: Giao chậm.\n"}
        self.assertEqual(self._untraced(reason='"D-004"', files=files, links=False), [])


class StoredAddresses(unittest.TestCase):
    """A new export's links name only the hosts the stored-address policy allows (security review B3)."""

    def test_new_export_flags_a_link_to_another_host(self):
        data = json.loads((EXAMPLE / "exports" / "data.json").read_text(encoding="utf-8"))
        data["links"]["board_artifact"] = "https://claude.ai.evil.example/a"
        data["links"]["slides"] = "https://docs.google.com/presentation/d/1"
        problems = package_check.check_data(data, new_export=True)
        self.assertIn("bad-link: links.board_artifact is not an https address on claude.ai, docs.google.com "
                      "or drive.google.com", problems)
        self.assertEqual([p for p in problems if "links.slides" in p], [])

    def test_check_path_validates_the_text_it_is_given(self):  # security B2: one snapshot checked and rendered
        with tempfile.TemporaryDirectory() as tmp:
            idea = Path(tmp) / "idea"
            shutil.copytree(EXAMPLE, idea)
            data = json.loads((idea / "exports" / "data.json").read_text(encoding="utf-8"))
            data["board"]["slides"][2]["title"] = ""
            problems = package_check.check_path(idea, new_export=True,
                                                data_text=json.dumps(data, ensure_ascii=False))
            self.assertTrue([p for p in problems if p.startswith("empty-title:")], problems)


if __name__ == "__main__":
    unittest.main()
