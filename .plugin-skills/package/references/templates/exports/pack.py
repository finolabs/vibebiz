#!/usr/bin/env python3
"""vibebiz pack command (spec 009, FR-031): the mechanical steps of packaging, run in one command.

    python3 pack.py --idea <idea folder> [--draft]
    python3 pack.py --verify --idea <idea folder>
    python3 pack.py --view <view> --data <data.json | working page folder> --out <page>

--idea reads <idea>/exports/data.json as the model wrote it and:
  1. fills, only where the data leaves them out, a block's `type` and its form or kind from the card its
     `framework` names, and a board slide's `composition` from the first of its frameworks the map places on
     that slide (parts/framework-map.json; for a review, the card's `review_slides`, a card without them placing
     nothing), and `board.frameworks` from the slides' `frameworks[]` (spec 011);
     with --draft it sets `idea.draft` to true;
  2. writes data.json back when step 1 changed it, then runs the package check on the idea folder;
  3. when the check passes, writes exports/board-deck.html, and exports/tech-prd.html only when the data has
     `tech` (the user chose the tech document), from the parts and reads each back (core/package.md section 7);
     a page whose designed source stands beside data.json (exports/deck.src.html by deck.py, exports/doc.src.html
     by doc.py) is made from it instead, and a stop in either source writes neither page; with `tech` and no
     exports/doc.src.html, a `design:` line and one `item:` line per text token ask for the document's design;
     it never removes a file: without `tech`, an older exports/tech-prd.html stays and a `note:` line says so;
  4. estimates fit: word limits of titles, messages and board tables, a footer that may not fit its line, and a
     slide body likely to run below the content area (slide_fit).
It never writes content: a field the data leaves empty stays empty and shows as a gap.

--verify --idea writes nothing: it makes each page again in memory from exports/data.json (and its designed source,
when one is there) as it stands and compares
it with the page on disk (core/package.md section 8). A page that differs or is missing is `page-edited: <view> ...`
and a `stop:` line, exit 1; pages that match are `ok <view> <bytes>`, exit 0.

--view makes one page, also the working page (core/working-page.md section 5), with the same link checks.

Output, the pack summary: one line per finding, `<code>: <slide or section> <detail>`, then `ok <view> <bytes>`
for every page written, then any `note:` line, which is not a finding. Exit 0 with no finding, 1 with findings, 2
when the input cannot be used.
Python 3.10 standard library only. It opens the idea's folder (or, with --view, the page's folder) once and reads and
writes only through that handle: plain files, never a link, each read within the package check's size and nesting
limits, each page written beside its name and then moved over it. The pages show the data exactly as checked.
"""
import argparse
import contextlib
import json
import os
import re
import stat
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
# The package check and the frontmatter reader it uses, put here by the build (scripts/build_templates.py) so the
# command needs no file from the repository's scripts/. Empty in the source copy, which loads them from scripts/.
EMBEDDED = {
    'frontmatter': '"""Development alias for the shipped frontmatter parser.\n\nThe parser lives in `templates/workspace/frontmatter.py` (it ships with the\nworkspace command); this module loads that file so the checks keep importing\n`frontmatter` by name.\n"""\n\nimport importlib.util\nimport sys\nfrom pathlib import Path\n\n_SOURCE = Path(__file__).resolve().parents[2] / "templates" / "workspace" / "frontmatter.py"\n_spec = importlib.util.spec_from_file_location(__name__, _SOURCE)\n_module = importlib.util.module_from_spec(_spec)\nsys.modules[__name__] = _module\n_spec.loader.exec_module(_module)\n',
    'package_check': '"""Package check (T061, contracts/exports.md "Package check").\n\nChecks an idea\'s `exports/data.json` before any output is shown, and is also\nused by the development tests and the packaging evals. Standard library only.\n\n    python3 scripts/checks/package_check.py [--new-export] <idea-folder | data.json>\n\nUse --new-export to require framework_trace: true and verify answered cards.\nPass the idea folder so the check can read Clarifications.\n\nExit 0 when no problem is found, 1 when there are problems (printed one per\nline as `code: detail`), 2 when the input cannot be read.\n\nConventions this check relies on (the data contract leaves them open):\n\nThese match the export templates; contracts/exports.md "data.json\nconventions" lists them.\n\n* The tech document is a choice (spec 011): `tech` absent means it was not\n  chosen, and `idea.estimate_status` is then exactly `not-applicable`; with\n  `tech` present it is `not-tech-reviewed` or `tech-reviewed`. Anything else\n  is `bad-estimate-status`. Without `tech`, no tech section, copied block,\n  tech list of weighed items or estimate label is required, and an\n  `estimate_label` anywhere is `stale-estimate-label`.\n* Kind (spec 011, contracts/review-deck.md): `idea.kind` is `build` (also when\n  missing) or `review`; anything else is `bad-kind`. A review carries\n  `idea.period` `{from, to, real_until}` (`YYYY-MM`, `YYYY-MM`, `YYYY-MM-DD`,\n  from <= to); a build idea carries none (`bad-period`). In a review `n` names\n  the slide\'s role; `board.order` lists the roles shown, each once, then\n  `appendix` (default: 1 to 9, then appendix), and `board.left_out`\n  (`[{n, reason}]`) the rest: together all nine roles, each once, never 9 or\n  the appendix, and no slide for a role left out. A build deck with `order`\n  or `left_out`, or anything else, is `bad-order`.\n* `board.questions`, `[{id, text, slide}]` or `[{id, text, open_question}]`:\n  `slide` names a role the deck shows; `open_question` names a `Q-nnn` that\n  open-questions.md holds, in an idea folder. In a review checked as an idea\n  folder, every `AQ-n:` line of spec.md is listed. Otherwise\n  `unanswered-question`. A data.json checked by itself cannot compare with\n  spec.md; that part is skipped with a note.\n* Required board slides: `n` = 1..9 and "appendix", or a review\'s shown roles. Required tech sections,\n  when `tech` is present: the ids in TECH_SECTIONS. A required slide or\n  section that is not present\n  must be listed in `gaps` as `{field, slide}` or `{field, section}`. A gap\n  entry never switches off the other checks on an element that is present.\n* A figure is referenced by id through a `{{<id>}}` token in any text, or\n  through a `ref` field or a field ending in `_ref` (`to_ref`, `max_ref`,\n  `threshold_ref`, `span_ref`, `ref_high` is read as well) anywhere inside a\n  block (items, sides, lanes, children, target), or a `figure_id`, or the\n  strings of a `refs` or `figure_ids` list. An entry with a `ref` may also\n  repeat a `value`; it must equal the figures table entry.\n* The infographic block types and forms carry required fields: `ratio`\n  (ref; total 2 to 10), `tree` (root, children with labels), `journey`\n  (steps, lanes with labels and one cell per step), a `gantt` timeline\n  (lanes with labels and bars from <= to, positions from 1), a `gauge` meter\n  (threshold_ref), a `donut` meter (ref), `controls` (items with text),\n  `callout` (text), `deadline` (a valid YYYY-MM-DD date and a label), a chart\n  `target` (ref). A missing one is `bad-block`.\n* An estimate is a figure with `estimate: true` (the label `assumed` alone\n  is not an estimate). While `idea.estimate_status` is `not-tech-reviewed`,\n  every slide, section or block that references one carries\n  `estimate_label: "not tech-reviewed"` (on the element itself or on its\n  slide or section). Once `tech-reviewed`, that label must be gone.\n* `false-review`: in an idea folder, `tech-reviewed` needs a decision with\n  `type: tech-review` in decisions.md (core/outcomes/tech-review.md). A\n  data.json checked by itself cannot show one; it is accepted with a note.\n* Figure labels: `measured`, `confirmed`, `assumed`, `projected`. A\n  `projected` figure carries a non-empty `basis`; any other label carries\n  none (`bad-projection`).\n* A chart is a block with `type: "chart"` and must name a non-empty `source`\n  and a non-empty `period`.\n* `frameworks[]` entries are non-empty names or objects with a non-empty\n  `name`; a block with `type: "framework"` names its framework in `name`.\n  In an idea folder with `framework_trace: true`, each named framework needs\n  an answered Clarifications line tagged `[card: <id>]`.\n* `record-id-on-slide` (spec 011): the text of slides 1 to 9 and of\n  `board.closing` shows no `D-`, `A-`, `Q-`, `AQ-`, `N-`, `FR-` or `SC-` id\n  followed by digits outside a `{{figure}}` token. Fields never drawn\n  (`source_fields`, ids, `mirror_of`, `diagram`, `frameworks`, ref fields and\n  ref lists) are not text; the appendix and the sources page may show ids.\n  Data with no `idea.kind`, checked without --new-export, may cite ids in a\n  block\'s `source` line (an earlier version\'s); the pack command drops them.\n* `board.frameworks` (spec 011), optional, `[{id, name, origin, result}]`, is\n  drawn in the appendix; when present it names every framework a slide\'s\n  `frameworks[]` traces (`bad-frameworks`). The pack command fills it.\n* Optional `weighed[]` entries carry `kind`, `text` and `ref`. In an idea\n  folder, `ref` names a Clarifications line or an existing record id.\n* A tech section holds its blocks in `content` (an array of blocks or a plain\n  string); a board slide holds them in `blocks`.\n* A board block may carry an `id`, unique across the board; a tech block\n  whose `mirror_of` names it is a copy of it and must match it field for\n  field, except `place` and the link fields; the board\'s estimate label stays\n  on the copy or its section (`tech-mirror-mismatch`). Unlinked tech blocks\n  are never compared. A link naming no board block, a repeated or blank `id`,\n  `mirror_of` on a board block, or a copy of another type, kind or form is\n  `bad-mirror`.\n* `links` keys: board_artifact, tech_artifact, slides, docs.\n* Applied cards (spec 004 SC-004): when the idea folder holds `coverage.md`,\n  every card id in a category\'s `frameworks` is named in `frameworks[]` of a\n  slide that category feeds (CATEGORY_SLIDES, from the export guidelines\'\n  slide map; REVIEW_CATEGORY_SLIDES for a review), or of the appendix; a review category whose every role is\n  left out names it in the appendix; a category that feeds no slide names it in\n  a tech section, or without `tech` in the appendix. An entry names a card by its `id`, its shipped name, or\n  a legacy name whose lower-case words start with the id\'s words\n  ("Driver tree (KPI tree)" names `driver-tree`).\n* Export files (spec 008, core/package.md §7 step 1): in an idea folder,\n  `exports/` holds the five files of a set, `history/`, and only these\n  optional files: `deck.src.html` (the designed deck\'s source, spec 012),\n  `doc.src.html` (the designed document\'s source, spec 013),\n  `board-deck.pdf`, `tech-prd.pdf` (PDF header and end\n  marker), `board-deck.pptx` and `tech-prd.docx` (a zip holding\n  `[Content_Types].xml` and the type\'s main part). Each must be a regular,\n  non-empty file of its type; any other name is `unexpected-export`. The\n  optional `view/` folder sits beside `exports/` and is never read here.\n"""\n\nimport argparse\nimport datetime\nimport errno\nimport json\nimport math\nimport os\nimport re\nimport stat\nimport sys\nimport urllib.parse\nimport zipfile\nfrom functools import lru_cache\nfrom pathlib import Path\n\nsys.path.insert(0, str(Path(__file__).resolve().parent))\nimport frontmatter  # noqa: E402\n\nSLIDES = [str(n) for n in range(1, 10)] + ["appendix"]\nTECH_SECTIONS = [\n    "business-context",\n    "user-stories",\n    "requirements",\n    "key-entities",\n    "success-criteria",\n    "ai-fit",\n    "non-functional",\n    "glossary",\n    "open-questions",  # one section holding blocking and non-blocking questions\n]\nTOP_KEYS = ["idea", "board", "numbers", "gaps", "links"]  # `tech` is present only when the document was chosen\nIDEA_KEYS = ["id", "title", "language", "version", "draft", "estimate_status"]\nSTATUSES = ("not-tech-reviewed", "tech-reviewed")\nNO_TECH_STATUS = "not-applicable"\nLABELS = ("measured", "confirmed", "assumed", "projected")\nESTIMATE_LABEL = "not tech-reviewed"\nLINK_KEYS = ["board_artifact", "tech_artifact", "slides", "docs"]\n# Which board slides each coverage category feeds (core/export-guidelines.md "Slide map").\nCATEGORY_SLIDES = {\n    "A": {"2"}, "B": {"2"}, "C": {"3"}, "O": {"3"}, "D": {"4"}, "E": {"5", "6"},\n    "F": {"5"}, "K": {"8"}, "M": {"1", "7", "8"}, "L": {"9"},\n}\n# The same for a review, by role (specs/011-review-decks/contracts/review-deck.md "Roles and default order").\nREVIEW_CATEGORY_SLIDES = {\n    "E": {"1", "6"}, "C": {"2", "4"}, "M": {"3", "4", "7", "9"}, "D": {"3", "9"},\n    "A": {"5"}, "K": {"5", "8"}, "L": {"6"}, "O": {"8"},\n}\nKINDS = ("build", "review")\nREVIEW_KEPT = ("9", "appendix")  # the proposal and the appendix are never left out\n_MONTH = re.compile(r"\\d{4}-(?:0[1-9]|1[0-2])")\n_APPROVER_QUESTION = re.compile(r"^[ \\t]*(?:[-*][ \\t]+)?(AQ-\\d+):", re.MULTILINE)\n_OPEN_QUESTION = re.compile(r"Q-\\d{3}")\n\n_FIG_TOKEN = re.compile(r"\\{\\{([A-Za-z0-9._-]+)\\}\\}")\n_SPEC_ID = re.compile(r"\\b(?:FR|SC)-[A-Za-z0-9]+\\b")\n# Record ids have three digits, figures two or more, approver questions any; "Khu A-2" is the user\'s own word.\n_RECORD_ID = re.compile(r"\\b(?:(?:FR|SC|D|A|Q)-\\d{3,}|N-\\d{2,}|AQ-\\d+)\\b")\n# Fields a board page never draws as text (spec 011 record-id-on-slide); `frameworks` is the trace kept for the appendix.\n_UNDRAWN_KEYS = {"source_fields", "id", "mirror_of", "diagram", "frameworks", "framework"}\n_CARD_TAG = re.compile(r"\\[card:\\s*([a-z0-9-]+)\\s*\\]")\n_WEIGHED_KINDS = ("risk", "cheaper-option", "measure", "assumption")\n_URL = re.compile(r"https?://[^\\s)>\\]\\"\']+")\n# Stored addresses (core/drive-workspace.md "Stored addresses are data too"): the only hosts an export link may name.\nLINK_HOSTS = ("claude.ai", "docs.google.com", "drive.google.com")\n_PUBLIC_FLAGS = {"public", "is_public", "shared", "publicly_shared", "share_public", "public_url"}\n_PUBLIC_VALUES = {"public", "anyone", "anyone-with-link", "anyone_with_link", "link", "everyone"}\n_SHARING_KEYS = {"visibility", "sharing", "access", "share", "permission", "permissions"}\n\n\ndef stored_address_ok(value):\n    """Whether `value` is an https address on one of LINK_HOSTS, with no user, password or port."""\n    try:\n        url = urllib.parse.urlsplit(value.strip())\n        port = url.port\n    except ValueError:\n        return False\n    return (url.scheme == "https" and url.hostname in LINK_HOSTS and url.username is None\n            and url.password is None and port is None)\n\n\ndef link_problems(data):\n    """A bad-link problem for each address in `links` outside the stored-address policy."""\n    links = data.get("links") if isinstance(data, dict) else None\n    return [f"bad-link: links.{key} is not an https address on claude.ai, docs.google.com or drive.google.com"\n            for key, value in (links.items() if isinstance(links, dict) else ())\n            if isinstance(value, str) and value.strip() and not stored_address_ok(value)]\n\n\ndef _blank(value):\n    return not (isinstance(value, str) and value.strip())\n\n\ndef _gap_refs(data):\n    """Slides and sections named by a `{field, slide}` / `{field, section}` gap."""\n    refs = set()\n    for gap in data.get("gaps") or []:\n        if not isinstance(gap, dict):\n            continue  # a plain string is a field name, not a slide or section\n        if gap.get("slide") is not None:\n            refs.add(f"slide:{str(gap[\'slide\']).lower()}")\n        if isinstance(gap.get("section"), str):\n            refs.add(f"section:{gap[\'section\']}")\n    return refs\n\n\ndef _blocks_of(element):\n    """The blocks of a slide (`blocks`) or tech section (`content` array)."""\n    for key in ("blocks", "content"):\n        if isinstance(element.get(key), list):\n            return element[key]\n    return []\n\n\n_REF_KEY = re.compile(r"^(?:ref|figure_id|ref_high|[a-z]+(?:_[a-z]+)*_ref)$")\n_REF_LIST_KEYS = ("refs", "figure_ids", "band_refs")\n# Blocks whose `items` may be bare figure ids (the templates read them as {ref: id}).\n_STRING_ITEM_TYPES = ("figures", "chart")\nVALID_COMPOSITIONS = ("hero-side", "hero-full", "split-50", "top-kpi-strip", "bento", "focus-banner",\n                      "annotated", "title-rail", "statement")\n# Budgets (spec 005 SEC-02/SEC-03): the input size, the nesting depth, and the\n# entries of any one list inside a block. The templates draw at most\n# MAX_BLOCK_ITEMS entries per list and say so in the block.\nMAX_INPUT_BYTES = 5 * 1024 * 1024\nMAX_DEPTH = 64\nMAX_BLOCK_ITEMS = 200\n\n\ndef _item_refs(node):\n    """(figure_id, value_or_MISSING) named by the fields of one dict: `ref`,\n    `*_ref`, `ref_high`, `figure_id`, and the strings of `refs` / `figure_ids`.\n    Only an entry\'s own `ref` can carry a repeated `value`."""\n    if not isinstance(node, dict):\n        return\n    for key, value in node.items():\n        if isinstance(value, str) and _REF_KEY.match(key):\n            yield value, (node.get("value", _MISSING) if key == "ref" else _MISSING)\n        elif key in _REF_LIST_KEYS and isinstance(value, list) or (\n                key == "items" and node.get("type") in _STRING_ITEM_TYPES and isinstance(value, list)):\n            for fid in value:\n                if isinstance(fid, str):\n                    yield fid, _MISSING\n\n\n_MISSING = object()\n\n\ndef _refs_in(node):\n    """Figure ids referenced anywhere inside `node`, with any repeated value."""\n    if isinstance(node, dict):\n        yield from _item_refs(node)\n        for value in node.values():\n            yield from _refs_in(value)\n    elif isinstance(node, list):\n        for item in node:\n            yield from _refs_in(item)\n    elif isinstance(node, str):\n        for fig in _FIG_TOKEN.findall(node):\n            yield fig, _MISSING\n\n\ndef _own_refs(element):\n    """Figure ids an element references directly, not through its blocks."""\n    shallow = {k: v for k, v in element.items() if k not in ("blocks", "content") or not isinstance(v, list)}\n    return {fig for fig, _ in _refs_in(shallow)}\n\n\ndef _pos(value):\n    """A position on a Gantt axis: a whole number from 1."""\n    return isinstance(value, int) and not isinstance(value, bool) and value >= 1\n\n\ndef _valid_date(value):\n    if not (isinstance(value, str) and re.fullmatch(r"\\d{4}-\\d{2}-\\d{2}", value)):\n        return False\n    try:\n        datetime.date.fromisoformat(value)\n    except ValueError:\n        return False\n    return True\n\n\ndef _labelled(entries):\n    return isinstance(entries, list) and entries and all(\n        isinstance(e, dict) and not _blank(e.get("label")) for e in entries)\n\n\ndef _block_problems(block):\n    """Missing required fields of the infographic block types and forms."""\n    btype, form = block.get("type"), block.get("form")\n    out = []\n    if btype == "ratio":\n        if _blank(block.get("ref")):\n            out.append("ratio needs ref")\n        total = block.get("total")\n        if total is not None and not (isinstance(total, int) and not isinstance(total, bool) and 2 <= total <= 10):\n            out.append("ratio total must be a whole number from 2 to 10")\n    elif btype == "tree":\n        if _blank(block.get("root")):\n            out.append("tree needs root")\n        if not _labelled(block.get("children")):\n            out.append("tree needs children, each with a label")\n        else:\n            out.extend(_tree_depth_problems(block.get("children"), 1))\n    elif btype == "journey":\n        steps, lanes = block.get("steps"), block.get("lanes")\n        if not (isinstance(steps, list) and steps and all(not _blank(s) for s in steps)):\n            out.append("journey needs steps, each named")\n        if not _labelled(lanes):\n            out.append("journey needs lanes, each with a label")\n        elif isinstance(steps, list) and any(\n                not isinstance(lane.get("cells"), list) or len(lane["cells"]) != len(steps) for lane in lanes):\n            out.append("journey needs one cell per step in every lane")\n    elif btype == "timeline" and form == "gantt":\n        lanes = block.get("lanes")\n        if not _labelled(lanes):\n            out.append("gantt timeline needs lanes, each with a label")\n        else:\n            bars = [b for lane in lanes for b in (lane.get("bars") if isinstance(lane.get("bars"), list) else [None])]\n            if not bars or any(not isinstance(b, dict) or not _pos(b.get("from")) or not _pos(b.get("to"))\n                               or b["from"] > b["to"] for b in bars):\n                out.append("gantt timeline needs bars with from <= to, positions from 1")\n        if any(isinstance(i, dict) and "at" in i and not _pos(i.get("at")) for i in block.get("items") or []):\n            out.append("gantt decision point needs at, a position from 1")\n    elif btype == "meter" and form == "gauge":\n        if _blank(block.get("threshold_ref")):\n            out.append("gauge meter needs threshold_ref")\n    elif btype == "meter" and form == "donut":\n        if _blank(block.get("ref")):\n            out.append("donut meter needs ref")\n    elif btype == "controls":\n        items = block.get("items")\n        if not (isinstance(items, list) and items and all(\n                not _blank(i.get("text") if isinstance(i, dict) else i) for i in items)):\n            out.append("controls needs items, each with text")\n    elif btype == "callout":\n        if _blank(block.get("text")):\n            out.append("callout needs text")\n    elif btype == "deadline":\n        if not _valid_date(block.get("date")):\n            out.append("deadline needs date as YYYY-MM-DD")\n        if _blank(block.get("label")):\n            out.append("deadline needs a label")\n    elif btype == "chart":\n        if "target" in block:\n            target = block.get("target")\n            if not isinstance(target, dict) or _blank(target.get("ref")):\n                out.append("chart target needs ref")\n        out.extend(_wave1_chart_problems(block))\n    elif btype == "matrix":\n        out.extend(_wave1_matrix_problems(block))\n    elif btype == "flow":\n        out.extend(_wave1_flow_problems(block))\n    elif btype == "radar":\n        out.extend(_wave2_radar_problems(block))\n    elif btype == "pillars":\n        out.extend(_wave2_pillars_problems(block))\n    elif btype == "hub":\n        out.extend(_wave2_hub_problems(block))\n    elif btype == "cause":\n        out.extend(_wave2_cause_problems(block))\n    elif btype == "canvas":\n        out.extend(_wave3_canvas_problems(block))\n    out.extend(_optional_block_problems(block))\n    out.extend(_list_budget_problems(block))\n    return out\n\n\n_FIT_ZONES = {"value_side": ("products", "gains", "pains"), "customer_side": ("jobs", "gains", "pains")}\n_SEVEN_S = {"strategy": "hard", "structure": "hard", "systems": "hard",\n            "shared-values": "soft", "style": "soft", "staff": "soft", "skills": "soft"}\n\n\ndef _optional_block_problems(block):\n    """The optional block fields spec 009 stage 2 added (core/package.md §6 rule 9): wrong values are reported."""\n    btype, form = block.get("type"), block.get("form")\n    out = []\n    if btype == "canvas" and form == "fit":\n        for side, zones in _FIT_ZONES.items():\n            items = block.get(side, {}).get("items") if isinstance(block.get(side), dict) else None\n            for i, it in enumerate(items if isinstance(items, list) else []):\n                if isinstance(it, dict) and "zone" in it and it["zone"] not in zones:\n                    out.append(f"fit {side} item {i + 1} zone must be one of {\', \'.join(zones)}")\n    elif btype == "hub":\n        seen = []\n        nodes = block.get("nodes") if isinstance(block.get("nodes"), list) else []\n        for name, node in [("core", block.get("core"))] + [(f"node {i + 1}", n) for i, n in enumerate(nodes)]:\n            if not isinstance(node, dict) or "seven_s" not in node:\n                continue\n            s = node["seven_s"]\n            if s not in _SEVEN_S:\n                out.append(f"hub {name} seven_s must be one of {\', \'.join(_SEVEN_S)}")\n                continue\n            if s in seen:\n                out.append(f"hub {name} repeats seven_s {s!r}")\n            seen.append(s)\n            group = str(node.get("group") or "").lower()\n            if group in ("hard", "soft") and group != _SEVEN_S[s]:\n                out.append(f"hub {name} seven_s {s!r} is a {_SEVEN_S[s]} element, not {group}")\n    elif btype == "pillars":\n        label = block.get("total_label")\n        if label is not None and (_blank(label) or len(label) > 40):\n            out.append("pillars total_label must be a string of at most 40 characters")\n        if label is not None and _blank(block.get("total_ref")):\n            out.append("pillars total_label needs total_ref")\n    elif btype == "compare":\n        if "relation" in block and block["relation"] not in ("sequence", "contrast"):\n            out.append(\'compare relation must be "sequence" or "contrast"\')\n    elif btype == "controls":\n        for i, it in enumerate(block.get("items") if isinstance(block.get("items"), list) else []):\n            if not isinstance(it, dict):\n                continue\n            if ("threshold_ref" in it or "months" in it) and it.get("stop") is not True:\n                out.append(f"controls item {i + 1} threshold_ref and months belong to the stop item")\n            months = it.get("months")\n            if "months" in it and not (_pos(months) and months <= 12):\n                out.append(f"controls item {i + 1} months must be a whole number from 1 to 12")\n    elif btype == "questions":\n        for i, q in enumerate(block.get("items") if isinstance(block.get("items"), list) else []):\n            if isinstance(q, dict) and "due" in q and not _valid_date(q["due"]):\n                out.append(f"question {i + 1} due must be YYYY-MM-DD")\n    elif btype == "list":\n        for i, it in enumerate(block.get("items") if isinstance(block.get("items"), list) else []):\n            if not isinstance(it, dict):\n                continue\n            if "blocking" in it and not isinstance(it["blocking"], bool):\n                out.append(f"list item {i + 1} blocking must be true or false")\n            if "owner" in it and (not isinstance(it["owner"], str) or _blank(it["owner"])):\n                out.append(f"list item {i + 1} owner must be a non-empty string")\n    return out\n\n\n_OPTION_FIELDS = frozenset(("name", "summary", "pros", "cons", "chosen", "ref", "ref_high", "value", "gap"))\n\n\ndef _option_problems(block):\n    """An option the pages cannot name, or fields they never draw (parts/options/guide.md)."""\n    out = []\n    items = block.get("items") if block.get("type") == "options" else None\n    for i, it in enumerate(items if isinstance(items, list) else []):\n        if not isinstance(it, dict):\n            out.append(f"option {i + 1} is not an object")\n            continue\n        if _blank(it.get("name")) and not it.get("gap"):\n            out.append(f"option {i + 1} has no name")\n        unknown = sorted(str(k) for k in it if k not in _OPTION_FIELDS)\n        if unknown:\n            out.append(f"option {i + 1} has fields no page draws: {\', \'.join(unknown)}; "\n                       "use name, summary, pros, cons, chosen, ref, ref_high")\n    return out\n\n\n_TOKEN = re.compile(r"\\{\\{([A-Za-z0-9._-]+)\\}\\}")\n\n\n# A word that opens a rate or a relation: "per month" after the unit "per store" is not a repeat.\n_UNIT_LINKS = frozenset("mỗi mọi từng trên theo per a an each every of".split())\n\n\ndef _repeats_unit(unit, after):\n    """The words after a figure token that write its unit again, or None. The figure already prints its unit.\n    Only words right after the token count: the unit\'s first words, its last two or more, or one other noun\n    before its last two ("khách đổi mẫu", then "người đổi mẫu"). parts/core/part.js afterFigure drops the\n    certain ones; this also reports a lone first word, which only the writer can settle."""\n    words = unit.lower().split()\n    clause = re.split(r"[.,;:()!?]|\\{\\{", after.lower(), maxsplit=1)[0].split()\n    for n in range(len(words), 0, -1):\n        if clause[:n] == words[:n] and (n == len(words) or words[n - 1] not in _UNIT_LINKS):\n            return " ".join(words[:n])\n        if n > 1 and clause[:n] == words[-n:]:\n            return " ".join(words[-n:])\n    if len(words) > 2 and not _UNIT_LINKS.intersection(words) and clause[1:3] == words[-2:]:\n        return " ".join(clause[:3])\n    return None\n\n\ndef _repeated_unit_problems(node, figures, path):\n    if isinstance(node, dict):\n        for key, value in node.items():\n            yield from _repeated_unit_problems(value, figures, f"{path}.{key}")\n    elif isinstance(node, list):\n        for i, value in enumerate(node):\n            yield from _repeated_unit_problems(value, figures, f"{path}[{i}]")\n    elif isinstance(node, str):\n        for m in _TOKEN.finditer(node):\n            unit = figures.get(m.group(1), {}).get("unit")\n            words = _repeats_unit(unit, node[m.end():]) if isinstance(unit, str) else None\n            if words:\n                yield (f"repeated-unit: {path} writes {words!r} after {m.group(0)}, which already prints "\n                       f"its unit {unit!r}; delete the repeated words or reword the sentence")\n\n\ndef _list_budget_problems(block):\n    """Any list inside a block holds at most MAX_BLOCK_ITEMS entries."""\n    stack = [(block, "")]\n    while stack:\n        node, key = stack.pop()\n        if isinstance(node, list):\n            if len(node) > MAX_BLOCK_ITEMS:\n                return [f"{key or \'a list\'} has {len(node)} entries; at most {MAX_BLOCK_ITEMS} are drawn"]\n            stack.extend((v, key) for v in node)\n        elif isinstance(node, dict):\n            stack.extend((v, k) for k, v in node.items())\n    return []\n\n\ndef _id_list(value, length=None):\n    """A list of non-blank figure ids (of `length` entries when given)."""\n    return isinstance(value, list) and (length is None or len(value) == length) and all(\n        isinstance(v, str) and v.strip() for v in value)\n\n\ndef _tree_depth_problems(children, depth):\n    out = []\n    if depth > 3:\n        return ["tree depth exceeds 3"]\n    for ch in children:\n        if not isinstance(ch, dict) or _blank(ch.get("label")):\n            out.append("tree nested child needs a label")\n            continue\n        sub = ch.get("children")\n        if sub is not None:\n            if not isinstance(sub, list) or not sub:\n                out.append("tree nested children must be a non-empty list")\n            else:\n                out.extend(_tree_depth_problems(sub, depth + 1))\n    return out\n\n\ndef _wave1_matrix_problems(block):\n    out = []\n    form = block.get("form")\n    if form not in ("quadrant", "scatter", "heatmap"):\n        return ["matrix needs form: quadrant, scatter, or heatmap"]\n    if form == "quadrant":\n        quads = block.get("quadrants")\n        if not isinstance(quads, list) or len(quads) != 4 or any(\n            not isinstance(q, dict) or _blank(q.get("label")) for q in quads\n        ):\n            out.append("quadrant matrix needs quadrants of length 4, each with a label")\n    elif form == "scatter":\n        xa, ya = block.get("x_axis"), block.get("y_axis")\n        if not (isinstance(xa, dict) and not _blank(xa.get("label"))):\n            out.append("scatter matrix needs x_axis.label")\n        if not (isinstance(ya, dict) and not _blank(ya.get("label"))):\n            out.append("scatter matrix needs y_axis.label")\n        items = block.get("items")\n        if not isinstance(items, list) or not items or any(\n            not isinstance(it, dict) or _blank(it.get("label"))\n            or _blank(it.get("x_ref")) or _blank(it.get("y_ref"))\n            for it in items\n        ):\n            out.append("scatter matrix needs items, each with label, x_ref and y_ref")\n    elif form == "heatmap":\n        cols, rows = block.get("columns"), block.get("rows")\n        if not (isinstance(cols, list) and cols and all(not _blank(c) for c in cols)):\n            out.append("heatmap matrix needs columns")\n        if not _labelled(rows):\n            out.append("heatmap matrix needs rows, each with a label")\n        elif isinstance(cols, list) and any(\n            not isinstance(r.get("cells"), list) or len(r["cells"]) != len(cols) for r in rows\n        ):\n            out.append("heatmap matrix needs one cell per column in every row")\n    return out\n\n\ndef _wave1_chart_problems(block):\n    out = []\n    kind = block.get("kind")\n    if kind is not None and kind not in ("bar", "line", "waterfall", "hbar", "stacked", "range", "slope", "bullet"):\n        return [f"chart has unknown kind {kind!r}"]\n    if kind == "waterfall":\n        items = block.get("items")\n        if not isinstance(items, list) or len(items) < 2 or any(\n            not isinstance(it, dict) or _blank(it.get("label")) or _blank(it.get("ref")) for it in items\n        ):\n            out.append("waterfall chart needs at least 2 items with label and ref")\n        if "better" in block and block.get("better") not in ("higher", "lower"):\n            out.append(\'waterfall chart better must be "higher" or "lower"\')\n    elif kind == "hbar":\n        items = block.get("items")\n        if not isinstance(items, list) or not items or any(\n            not (isinstance(it, dict) and not _blank(it.get("ref"))) and not (isinstance(it, str) and not _blank(it))\n            for it in items\n        ):\n            out.append("hbar chart needs items with ref")\n    elif kind == "stacked":\n        series, cats = block.get("series"), block.get("categories")\n        if not _labelled(series):\n            out.append("stacked chart needs series, each with a label")\n        if not _labelled(cats):\n            out.append("stacked chart needs categories, each with a label")\n        elif isinstance(series, list) and any(not _id_list(c.get("refs"), len(series)) for c in cats):\n            out.append("stacked chart needs one ref per series in every category")\n        if "target" in block and block.get("mode") == "percent":\n            out.append("percent stacked chart cannot draw a target; drop target or use mode absolute")\n    elif kind == "range":\n        items = block.get("items")\n        if not isinstance(items, list) or not items or any(\n            not isinstance(it, dict) or _blank(it.get("label"))\n            or _blank(it.get("low_ref")) or _blank(it.get("high_ref"))\n            for it in items\n        ):\n            out.append("range chart needs items with label, low_ref and high_ref")\n    elif kind == "slope":\n        if _blank(block.get("left_label")) or _blank(block.get("right_label")):\n            out.append("slope chart needs left_label and right_label")\n        items = block.get("items")\n        if not isinstance(items, list) or len(items) < 2 or any(\n            not isinstance(it, dict) or _blank(it.get("label"))\n            or _blank(it.get("from_ref")) or _blank(it.get("to_ref"))\n            for it in items\n        ):\n            out.append("slope chart needs at least 2 items with label, from_ref and to_ref")\n        if "target" in block:\n            out.append("slope chart cannot draw a block target; drop target")\n    elif kind == "bullet":\n        items = block.get("items")\n        if not isinstance(items, list) or not items or any(\n            not isinstance(it, dict) or _blank(it.get("label"))\n            or _blank(it.get("actual_ref")) or _blank(it.get("target_ref"))\n            for it in items\n        ):\n            out.append("bullet chart needs items with label, actual_ref and target_ref")\n        elif any("bands" in it for it in items):\n            out.append("bullet chart names its thresholds in band_refs, not bands")\n        elif any("band_refs" in it and not _id_list(it["band_refs"], 3) for it in items):\n            out.append("bullet chart band_refs needs exactly 3 figure ids (poor, fair, good)")\n        if "target" in block:\n            out.append("bullet chart takes its target from items[].target_ref; drop the block target")\n    return out\n\n\ndef _wave1_flow_problems(block):\n    out = []\n    form = block.get("form")\n    if form not in ("chevron", "stage-gate", "funnel", "sipoc", "value-chain"):\n        return ["flow needs form: chevron, stage-gate, funnel, sipoc, or value-chain"]\n    if form == "sipoc":\n        rows = block.get("rows")\n        req_cols = ("supplier", "input", "process", "output", "customer")\n        # A row marked `gap` may leave a cell blank; the cell shows "not yet clarified".\n        # It still fills at least one cell (round 2 CN4).\n        if not isinstance(rows, list) or not rows or any(\n            not isinstance(r, dict)\n            or (not r.get("gap") and any(_blank(r.get(k)) for k in req_cols))\n            or all(_blank(r.get(k)) for k in req_cols)\n            for r in rows\n        ):\n            out.append("sipoc flow needs rows with supplier, input, process, output and customer")\n        return out\n    if form == "value-chain":\n        sup, pri = block.get("support"), block.get("primary")\n        if not _labelled(sup):\n            out.append("value-chain flow needs at least 1 labelled support item")\n        if not isinstance(pri, list) or len(pri) < 2 or any(\n            not isinstance(p, dict) or _blank(p.get("label")) for p in pri\n        ):\n            out.append("value-chain flow needs at least 2 labelled primary items")\n        return out\n    stages = block.get("stages")\n    if not isinstance(stages, list) or len(stages) < 2 or any(\n        not isinstance(st, dict) or _blank(st.get("label")) for st in stages\n    ):\n        return [f"{form} flow needs at least 2 labelled stages"]\n    if form == "stage-gate":\n        gates = [st.get("gate") for st in stages if isinstance(st.get("gate"), dict)]\n        if not gates or not any(not _blank(g.get("condition")) for g in gates):\n            out.append("stage-gate flow needs at least 1 gate with a non-blank condition")\n    elif form == "funnel":\n        if any(_blank(st.get("ref")) for st in stages):\n            out.append("funnel flow needs ref on every stage")\n    return out\n\n\ndef _wave2_radar_problems(block):\n    out = []\n    if _blank(block.get("source")):\n        out.append("radar needs source")\n    axes = block.get("axes")\n    if not isinstance(axes, list) or not (4 <= len(axes) <= 7) or any(\n        not isinstance(a, dict) or _blank(a.get("label")) for a in axes\n    ):\n        out.append("radar needs 4 to 7 labelled axes")\n    series = block.get("series")\n    if not isinstance(series, list) or not (1 <= len(series) <= 3):\n        out.append("radar needs 1 to 3 series")\n    elif isinstance(axes, list):\n        for sr in series:\n            if not isinstance(sr, dict) or _blank(sr.get("label")) or not _id_list(sr.get("refs"), len(axes)):\n                out.append("radar series needs label and one ref per axis")\n                break\n    return out\n\n\ndef _wave2_pillars_problems(block):\n    items = block.get("items")\n    if not isinstance(items, list) or not (3 <= len(items) <= 6) or any(\n        not isinstance(it, dict) or _blank(it.get("label")) for it in items\n    ):\n        return ["pillars needs 3 to 6 labelled items"]\n    return []\n\n\ndef _wave2_hub_problems(block):\n    out = []\n    core = block.get("core")\n    if not isinstance(core, dict) or _blank(core.get("label")):\n        out.append("hub needs core.label")\n    nodes = block.get("nodes")\n    if not isinstance(nodes, list) or not (4 <= len(nodes) <= 8) or any(\n        not isinstance(n, dict) or _blank(n.get("label")) for n in nodes\n    ):\n        out.append("hub needs 4 to 8 labelled nodes")\n    return out\n\n\ndef _wave2_cause_problems(block):\n    out = []\n    form = block.get("form")\n    if form not in ("whys", "fishbone", "forces"):\n        return ["cause needs form: whys, fishbone, or forces"]\n    if form == "whys":\n        if _blank(block.get("symptom")):\n            out.append("whys cause needs symptom")\n        steps = block.get("steps")\n        if not isinstance(steps, list) or not (2 <= len(steps) <= 5) or any(\n            not isinstance(st, dict) or _blank(st.get("text")) for st in steps\n        ):\n            out.append("whys cause needs 2 to 5 steps with text")\n    elif form == "fishbone":\n        if _blank(block.get("problem")):\n            out.append("fishbone cause needs problem")\n        branches = block.get("branches")\n        if not isinstance(branches, list) or not (3 <= len(branches) <= 6) or any(\n            not isinstance(br, dict) or _blank(br.get("category"))\n            or not isinstance(br.get("causes"), list) or not br["causes"]\n            or any(\n                not (isinstance(c, str) and not _blank(c))\n                and not (isinstance(c, dict) and not _blank(c.get("text")))\n                for c in br["causes"]\n            )\n            for br in branches\n        ):\n            out.append("fishbone cause needs 3 to 6 branches with category and causes")\n    elif form == "forces":\n        if _blank(block.get("change")):\n            out.append("forces cause needs change")\n        if not block.get("gap"):\n            has_drive = bool(block.get("push") or block.get("pull"))\n            has_restrain = bool(block.get("anxiety") or block.get("habit"))\n            if not (has_drive and has_restrain):\n                out.append("forces cause needs driving and restraining forces")\n    return out\n\n\ndef _wave3_canvas_problems(block):\n    out = []\n    form = block.get("form")\n    if form not in ("fit", "buckets", "scorecard"):\n        return ["canvas needs form: fit, buckets, or scorecard"]\n    if form == "fit":\n        for side in ("value_side", "customer_side"):\n            sd = block.get(side)\n            if not isinstance(sd, dict) or _blank(sd.get("label")) or not isinstance(sd.get("items"), list):\n                out.append(f"fit canvas needs {side} with label and items")\n    elif form == "buckets":\n        cols = block.get("columns")\n        if not isinstance(cols, list) or not (3 <= len(cols) <= 4) or any(\n            not isinstance(c, dict) or _blank(c.get("label")) for c in cols\n        ):\n            out.append("buckets canvas needs 3 to 4 labelled columns")\n    elif form == "scorecard":\n        objs = block.get("objectives")\n        if not isinstance(objs, list) or not (2 <= len(objs) <= 6) or any(\n            not isinstance(o, dict) or _blank(o.get("title"))\n            or not isinstance(o.get("key_results"), list) or not o["key_results"]\n            or any(\n                # A key result marked `gap` may leave target_ref out until it is known.\n                not isinstance(kr, dict) or _blank(kr.get("text"))\n                or (_blank(kr.get("target_ref")) and not kr.get("gap"))\n                for kr in o["key_results"]\n            )\n            for o in objs\n        ):\n            out.append("scorecard canvas needs 2 to 6 objectives with title and key_results (text and target_ref)")\n    return out\n\n\ndef _dicts(value):\n    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []\n\n\ndef _geometry_refs(block):\n    """Figure ids whose values position a mark in a new visual block (A03)."""\n    btype, kind = block.get("type"), block.get("kind")\n    ids = []\n    if btype == "matrix" and block.get("form") == "scatter":\n        for it in _dicts(block.get("items")):\n            ids += [it.get("x_ref"), it.get("y_ref"), it.get("size_ref")]\n        for axis in ("x_axis", "y_axis"):\n            ax = block.get(axis) if isinstance(block.get(axis), dict) else {}\n            ids += [ax.get("min_ref"), ax.get("max_ref")]\n        split = block.get("split") if isinstance(block.get("split"), dict) else {}\n        ids += [split.get("x_ref"), split.get("y_ref")]\n    elif btype == "chart" and kind in ("waterfall", "hbar", "stacked", "range", "slope", "bullet"):\n        target = block.get("target") if isinstance(block.get("target"), dict) else {}\n        ids.append(target.get("ref"))\n        for it in block.get("items") if isinstance(block.get("items"), list) else []:\n            if isinstance(it, str):\n                ids.append(it)\n            elif isinstance(it, dict):\n                ids += [it.get(k) for k in ("ref", "low_ref", "base_ref", "high_ref", "from_ref", "to_ref",\n                                            "actual_ref", "target_ref", "max_ref")]\n                ids += it.get("band_refs") if isinstance(it.get("band_refs"), list) else []\n        for cat in _dicts(block.get("categories")):\n            ids += cat.get("refs") if isinstance(cat.get("refs"), list) else []\n    elif btype == "radar":\n        ids.append(block.get("max_ref"))\n        for sr in _dicts(block.get("series")):\n            ids += sr.get("refs") if isinstance(sr.get("refs"), list) else []\n    elif btype == "flow" and block.get("form") == "funnel":\n        ids += [st.get("ref") for st in _dicts(block.get("stages"))]\n    return [i for i in ids if isinstance(i, str) and i]\n\n\ndef _number(figure):\n    value = figure.get("value") if isinstance(figure, dict) else None\n    return value if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) else None\n\n\ndef _figure_problems(block, figures):\n    """Rules on a new block that need the figure values (A03, B02, B04, B06, B07)."""\n    out = []\n    def num(fid):\n        return _number(figures.get(fid)) if isinstance(fid, str) else None\n    for fid in dict.fromkeys(_geometry_refs(block)):\n        if fid in figures and num(fid) is None:\n            out.append(f"figure {fid} positions a mark, so its value must be a number")\n    btype, kind = block.get("type"), block.get("kind")\n    if btype == "controls":\n        for it in _dicts(block.get("items")):\n            fid = it.get("threshold_ref")\n            if isinstance(fid, str) and fid in figures and (num(fid) is None or figures[fid].get("unit") != "%"\n                                   or not 0 <= num(fid) <= 100):\n                out.append(f"controls threshold {fid} must be a % figure from 0 to 100 (drawn per 100)")\n    if btype == "chart" and kind == "range":\n        for it in _dicts(block.get("items")):\n            low, high = num(it.get("low_ref")), num(it.get("high_ref"))\n            if low is not None and high is not None and low > high:\n                out.append(f"range chart item {it.get(\'label\')!r} has low_ref above high_ref")\n    elif btype == "chart" and kind == "bullet":\n        for it in _dicts(block.get("items")):\n            bands = [num(b) for b in it.get("band_refs") or []] if _id_list(it.get("band_refs"), 3) else []\n            if len(bands) == 3 and None not in bands and not bands[0] < bands[1] < bands[2]:\n                out.append(f"bullet chart item {it.get(\'label\')!r} needs band_refs in ascending order")\n    elif btype == "chart" and kind == "stacked" and block.get("mode") == "percent":\n        if any(num(fid) is not None and num(fid) < 0\n               for cat in _dicts(block.get("categories")) for fid in cat.get("refs") or []):\n            out.append("percent stacked chart cannot show a negative figure; use mode absolute")\n    elif btype == "radar" and isinstance(block.get("max_ref"), str):\n        top = num(block["max_ref"])\n        if top is not None and top <= 0:\n            out.append("radar max_ref must be a positive number")\n    return out\n\n\ndef _inline_gaps(node):\n    """Values of `gap` markers on entries inside a block (True or a field name)."""\n    stack = [node]\n    while stack:\n        cur = stack.pop()\n        if isinstance(cur, dict):\n            if cur.get("type") != "gap" and cur.get("gap") not in (None, False, ""):\n                yield cur["gap"]\n            stack.extend(cur.values())\n        elif isinstance(cur, list):\n            stack.extend(cur)\n\n\n_RESERVED_KEYS = ("__proto__", "constructor", "prototype")\n\n\ndef _reserved_key_problems(node):\n    """Keys the renderer skips (they would reach an object\'s prototype)."""\n    found, stack = set(), [node]\n    while stack:\n        cur = stack.pop()\n        if isinstance(cur, dict):\n            found.update(k for k in cur if k in _RESERVED_KEYS)\n            stack.extend(cur.values())\n        elif isinstance(cur, list):\n            stack.extend(cur)\n    return [f"uses reserved key {k!r}" for k in sorted(found)]\n\n\ndef _depth_exceeds(node, limit):\n    """True when `node` nests deeper than `limit` lists and objects (iterative)."""\n    stack = [(node, 1)]\n    while stack:\n        cur, depth = stack.pop()\n        if isinstance(cur, (dict, list)):\n            if depth > limit:\n                return True\n            stack.extend((v, depth + 1) for v in (cur.values() if isinstance(cur, dict) else cur))\n    return False\n\n\ndef _walk(node, path=""):\n    yield path, node\n    if isinstance(node, dict):\n        for key, value in node.items():\n            yield from _walk(value, f"{path}.{key}" if path else key)\n    elif isinstance(node, list):\n        for i, value in enumerate(node):\n            yield from _walk(value, f"{path}[{i}]")\n\n\n# Block fields the tech view ignores, so a tech copy may differ in them: the board\n# slot, the link fields, and `estimate_label` (compared as "shown or not" on the\n# block or its slide/section).\n_MIRROR_IGNORED = ("place", "estimate_label", "id", "mirror_of")\n_BRIEF_LIMIT = 160\n\n\ndef _mirror_shape(block):\n    """type, kind and form: a copy keeps all three."""\n    return tuple(v if isinstance(v, str) else None for v in (\n        block.get("type"), block.get("kind"), block.get("form")))\n\n\ndef _mirror_title(block):\n    title = block.get("title")\n    return None if _blank(title) else title.strip()\n\n\ndef _preview(value, budget):\n    """A copy of `value` holding at most `budget[0]` nodes in reading order and\n    strings cut past the preview length; each node prints as at least one\n    character, so the cut parts lie beyond what _brief shows."""\n    budget[0] -= 1\n    if isinstance(value, str):\n        return value[:_BRIEF_LIMIT + 1]\n    if isinstance(value, list):\n        out = []\n        for item in value:\n            if budget[0] <= 0:\n                break\n            out.append(_preview(item, budget))\n        return out\n    if isinstance(value, dict):\n        out = {}\n        for key, item in value.items():\n            if budget[0] <= 0:\n                break\n            out[key[:_BRIEF_LIMIT + 1] if isinstance(key, str) else key] = _preview(item, budget)\n        return out\n    return value\n\n\ndef _brief(value):\n    """JSON preview of at most 160 characters; serialises only what it shows."""\n    if value is _MISSING:\n        return "nothing"\n    text = json.dumps(_preview(value, [_BRIEF_LIMIT + 1]), ensure_ascii=False)\n    return text if len(text) <= _BRIEF_LIMIT else text[:_BRIEF_LIMIT - 3] + "..."\n\n\ndef _same(a, b):\n    """Deep equality that tells 1 from 1.0 and True (iterative, bounded by the list cap)."""\n    return _first_difference(a, b) is None\n\n\ndef _pairs(b, t, path):\n    """Child pairs of two dicts in reading order (the board\'s keys, then the\n    tech copy\'s extra keys), produced lazily so a walk that stops early does\n    not pay for the rest of a wide object."""\n    top = path == ""\n    for k in b:\n        if not (top and k in _MIRROR_IGNORED):\n            yield b[k], t.get(k, _MISSING), f"{path}.{k}" if path else k\n    for k in t:\n        if k not in b and not (top and k in _MIRROR_IGNORED):\n            yield _MISSING, t[k], f"{path}.{k}" if path else k\n\n\ndef _entries(b, t, path, n):\n    """The first n entry pairs of two lists, lazily."""\n    for i in range(n):\n        yield b[i], t[i], f"{path}[{i}]"\n\n\ndef _first_difference(board, tech):\n    """The first difference between a board block and its tech copy, in reading\n    order, or None. Lists are compared up to MAX_BLOCK_ITEMS entries (the\n    templates draw no more); check_data has already bounded the depth. The walk\n    stops at the first difference, so it costs at most about the size of the\n    tech copy."""\n    stack = [iter([(board, tech, "")])]\n    while stack:\n        nxt = next(stack[-1], None)\n        if nxt is None:\n            stack.pop()\n            continue\n        b, t, path = nxt\n        if isinstance(b, dict) and isinstance(t, dict):\n            stack.append(_pairs(b, t, path))\n        elif isinstance(b, list) and isinstance(t, list):\n            nb, nt = min(len(b), MAX_BLOCK_ITEMS), min(len(t), MAX_BLOCK_ITEMS)\n            if nb != nt:\n                i = next((i for i in range(min(nb, nt)) if not _same(b[i], t[i])), min(nb, nt))\n                return (f"{path} has {len(b)} entries on the board and {len(t)} in the tech copy; "\n                        f"first difference at {path}[{i}]: board {_brief(b[i] if i < nb else _MISSING)}, "\n                        f"tech {_brief(t[i] if i < nt else _MISSING)}")\n            stack.append(_entries(b, t, path, nb))\n        elif (b is _MISSING or t is _MISSING or isinstance(b, (dict, list)) or isinstance(t, (dict, list))\n              or type(b) is not type(t) or (b != t and not (b != b and t != t))):  # NaN equals NaN\n            return f"differs at {path or \'the block\'}: board {_brief(b)}, tech {_brief(t)}"\n    return None\n\n\n_BOARD_LABEL_MISSING = "the board shows the estimate label and the tech copy does not"\n_TECH_LABEL_EXTRA = "the tech copy shows the estimate label and the board does not"\n\n\ndef _shape_text(shape):\n    return "/".join(v if v is not None else "-" for v in shape)\n\n\ndef _tech_mirror_problems(slides, sections, figures):\n    """bad-mirror and tech-mirror-mismatch (core/export-guidelines.md §3).\n\n    A board block may carry an `id`, unique across the board; a tech block that\n    copies it carries `mirror_of` naming that id and must be a whole copy of it.\n    Only these explicit pairs are compared; an unlinked tech block is never a\n    copy, whatever its title or figures. Each tech block is compared with one\n    board block at most, so the check runs in linear time."""\n    def board_labelled(block, slide):\n        # A slide-wide label counts for a block only when the block shows an estimate.\n        return _has_estimate_label(block) or (_has_estimate_label(slide) and any(\n            fid in figures and _is_estimate(figures[fid]) for fid, _ in _refs_in(block)))\n\n    out, by_id = [], {}\n    for slide in slides:\n        for j, block in enumerate(_blocks_of(slide)):\n            if not isinstance(block, dict):\n                continue\n            where = f"slide {str(slide.get(\'n\')).lower()} block {j + 1}"\n            if "mirror_of" in block:\n                out.append(f"bad-mirror: {where} has mirror_of; only a tech block names the board block it copies")\n            if "id" not in block:\n                continue\n            bid = block["id"]\n            if not isinstance(bid, str) or not bid.strip():\n                out.append(f"bad-mirror: {where} id must be a non-empty string")\n            elif bid in by_id:\n                out.append(f"bad-mirror: {where} repeats id {_brief(bid)} of {by_id[bid][0]}")\n            else:\n                by_id[bid] = (where, block, board_labelled(block, slide))\n\n    for section in sections:\n        for j, block in enumerate(_blocks_of(section)):\n            if not isinstance(block, dict) or "mirror_of" not in block:\n                continue\n            where = f"section {section.get(\'id\')} block {j + 1}"\n            target = block["mirror_of"]\n            if not isinstance(target, str) or not target.strip():\n                out.append(f"bad-mirror: {where} mirror_of must be a non-empty string")\n                continue\n            if target not in by_id:\n                out.append(f"bad-mirror: {where} mirror_of {_brief(target)} names no board block id")\n                continue\n            board_where, board, labelled_on_board = by_id[target]\n            if _mirror_shape(board) != _mirror_shape(block):\n                out.append(f"bad-mirror: {where} mirrors {board_where} but its type, kind or form differs: "\n                           f"board {_shape_text(_mirror_shape(board))}, tech {_shape_text(_mirror_shape(block))}")\n                continue\n            # The label counts on the block or its section; a section-wide label\n            # may cover other blocks, so only the tech block\'s own label can be "extra".\n            own = _has_estimate_label(block)\n            labelled = own or _has_estimate_label(section)\n            diff = _first_difference(board, block)\n            if diff is None and labelled_on_board and not labelled:\n                diff = _BOARD_LABEL_MISSING\n            elif diff is None and own and not labelled_on_board:\n                diff = _TECH_LABEL_EXTRA\n            if diff is None:\n                continue  # equal, or different only past the list cap, which is never drawn\n            btitle = _mirror_title(board)\n            named = f" ({_brief(btitle)})" if btitle is not None else ""\n            out.append(f"tech-mirror-mismatch: {where} copies {board_where}{named} but {diff}")\n    return out\n\n\ndef _is_estimate(figure):\n    return figure.get("estimate") is True\n\n\ndef _has_estimate_label(element):\n    label = element.get("estimate_label")\n    return isinstance(label, str) and label.strip().lower() == ESTIMATE_LABEL\n\n\ndef _records_no_action(decisions_md, decision, version):\n    """Whether decisions.md records `actions: none` for the closing\'s decision on `version`, the export version of the\n    board-outcome the packager selected (board.closing.export_version): the latest entry for that version (a correction\n    included) must carry the decision\'s text and `actions: none`. True when no record is available (`decisions_md`\n    None: data.json checked by itself); an idea folder without decisions.md passes ""."""\n    if decisions_md is None:\n        return True\n\n    def field(entry, name):\n        m = re.search(rf"^-[ \\t]*{name}:[ \\t]*(.*?)[ \\t]*$", entry, re.M)\n        return m.group(1) if m else ""\n\n    latest = [e for e in re.split(r"^##[ \\t]", decisions_md, flags=re.M)\n              if re.search(r"^-[ \\t]*type:[ \\t]*board-outcome[ \\t]*$", e, re.M)\n              and field(e, "export_version") == version]\n    return (bool(latest) and field(latest[-1], "text") == str(decision).strip()\n            and field(latest[-1], "actions") == "none")\n\n\ndef _records_tech_review(decisions_md):\n    """Whether decisions.md holds a decision entry, its `## D-nnn` heading with a `type: tech-review` line, a date and\n    a text under it (core/outcomes/tech-review.md step 3); a type line under any other heading is no record."""\n    lines = (r"type:[ \\t]*tech-review[ \\t]*$", r"date:[ \\t]*\\d{4}-\\d{2}-\\d{2}\\b", r"text:[ \\t]*\\S")\n    return any(re.match(r"D-\\d{3}\\b", e) and all(re.search(r"^-[ \\t]*" + line, e, re.M) for line in lines)\n               for e in re.split(r"^##[ \\t]", decisions_md, flags=re.M)[1:])\n\n\ndef _drawn_text(node, path=""):\n    """(path, string) for each string a board page draws as text: no ref field, id or trace list."""\n    if isinstance(node, dict):\n        for key, value in node.items():\n            if key not in _UNDRAWN_KEYS and key not in _REF_LIST_KEYS and not _REF_KEY.match(key):\n                yield from _drawn_text(value, f"{path}.{key}" if path else key)\n    elif isinstance(node, list):\n        for i, value in enumerate(node):\n            yield from _drawn_text(value, f"{path}[{i}]")\n    elif isinstance(node, str):\n        yield path, node\n\n\ndef record_id_problems(board, citations=True):\n    """record-id-on-slide (spec 011 FR-019): a record id in the text of slides 1 to 9 or the closing page, outside a\n    figure token. The appendix and the sources page may show ids. With `citations` False (data an earlier version\n    wrote, with no idea.kind, checked as it is), a block\'s `source` line may cite ids: the pack command drops them."""\n    places = [(f"slide {s.get(\'n\')}", s) for s in _dicts(board.get("slides"))\n              if str(s.get("n")).lower() not in ("appendix", "10")]\n    if isinstance(board.get("closing"), dict):\n        places.append(("board.closing", board["closing"]))\n    out = []\n    for where, element in places:\n        shown = [(f"{path}.id", node["id"]) for path, node in _walk(element)\n                 if isinstance(node, dict) and node.get("type") in ("list", "questions")\n                 for path, node in ((f"{path}.items[{i}]", it) for i, it in enumerate(_dicts(node.get("items"))))\n                 if isinstance(node.get("id"), str)]\n        for path, text in list(_drawn_text({k: v for k, v in element.items() if k != "n"})) + shown:\n            if not citations and path.endswith(".source"):\n                continue\n            for found in dict.fromkeys(_RECORD_ID.findall(_FIG_TOKEN.sub("", text))):\n                out.append(f"record-id-on-slide: {where} {path} shows {found}; say it in words, the appendix and "\n                           "the sources page carry the ids")\n    return out\n\n\ndef _role(value):\n    """A board.order or left_out entry as a role: "1" to "9", "appendix", or None."""\n    if isinstance(value, bool) or not isinstance(value, (int, str)):\n        return None\n    value = str(value)\n    return value if value in SLIDES else None\n\n\ndef idea_kind(data):\n    """`idea.kind`; missing reads as build."""\n    idea = data.get("idea") if isinstance(data, dict) and isinstance(data.get("idea"), dict) else {}\n    return idea.get("kind", "build")\n\n\ndef left_out_roles(board):\n    """The roles `board.left_out` names, valid or not checked here."""\n    return {_role(e.get("n")) for e in _dicts(board.get("left_out"))} - {None}\n\n\ndef deck_problems(data, slides):\n    """bad-kind, bad-period and bad-order (spec 011, contracts/review-deck.md). Returns (problems, required), where\n    `required` lists the slides the deck shows, in order: SLIDES for a build deck."""\n    idea = data.get("idea") if isinstance(data.get("idea"), dict) else {}\n    board = data.get("board") if isinstance(data.get("board"), dict) else {}\n    out = []\n    kind = idea.get("kind", "build")\n    if kind not in KINDS:\n        out.append(f"bad-kind: idea.kind {kind!r} is neither build nor review")\n    if kind != "review":\n        if "period" in idea:\n            out.append("bad-period: idea.period belongs to a review; a build idea has none")\n        for key in ("order", "left_out"):\n            if key in board:\n                out.append(f"bad-order: board.{key} belongs to a review; a build deck keeps its order")\n        return out, list(SLIDES)\n    period = idea.get("period")\n    if not isinstance(period, dict):\n        out.append("bad-period: a review needs idea.period {from, to, real_until}")\n    else:\n        months = {}\n        for key in ("from", "to"):\n            if isinstance(period.get(key), str) and _MONTH.fullmatch(period[key]):\n                months[key] = period[key]\n            else:\n                out.append(f"bad-period: idea.period.{key} must be a month, YYYY-MM")\n        if not _valid_date(period.get("real_until")):\n            out.append("bad-period: idea.period.real_until must be a date, YYYY-MM-DD")\n        if len(months) == 2 and months["from"] > months["to"]:\n            out.append("bad-period: idea.period.from comes after idea.period.to")\n    order = board.get("order", SLIDES)\n    if not isinstance(order, list):\n        out.append("bad-order: board.order must be a list of roles ending with appendix")\n        order = []\n    shown = []\n    for i, entry in enumerate(order):\n        role = _role(entry)\n        if role is None:\n            out.append(f"bad-order: board.order[{i}] {entry!r} is not a role (1 to 9 or appendix)")\n        elif role in shown:\n            out.append(f"bad-order: board.order repeats role {role}")\n        else:\n            shown.append(role)\n    if not order or _role(order[-1]) != "appendix":\n        out.append("bad-order: board.order must end with appendix")\n    left = board.get("left_out", [])\n    if not isinstance(left, list):\n        out.append("bad-order: board.left_out must be a list of {n, reason}")\n        left = []\n    gone = []\n    for i, entry in enumerate(left):\n        role = _role(entry.get("n")) if isinstance(entry, dict) else None\n        if role is None:\n            out.append(f"bad-order: board.left_out[{i}] must be {{n, reason}} with n from 1 to 8")\n            continue\n        if role in REVIEW_KEPT:\n            out.append(f"bad-order: board.left_out[{i}] leaves out {role}, which every review shows")\n        elif role in gone:\n            out.append(f"bad-order: board.left_out repeats role {role}")\n        elif role in shown:\n            out.append(f"bad-order: role {role} is both shown and left out")\n        if _blank(entry.get("reason")):\n            out.append(f"bad-order: board.left_out[{i}] has no reason")\n        gone.append(role)\n    for role in SLIDES:\n        if role not in shown and role not in gone:\n            out.append(f"bad-order: role {role} is neither shown nor left out with a reason")\n    for slide in slides:\n        n = str(slide.get("n")).lower()\n        if n in gone and n not in shown:\n            out.append(f"bad-order: slide {n} is present, but board.left_out leaves role {n} out")\n    return out, shown\n\n\ndef question_problems(board, shown, approver_ids=None, open_ids=None):\n    """unanswered-question (spec 011 FR-016): each `board.questions` entry leads to a slide the deck shows with\n    content, not only a gap, or to an open question the appendix lists with its owner (and on file, when `open_ids`\n    is given); each approver question in `approver_ids` is listed."""\n    slides = _dicts(board.get("slides"))\n    present = {str(s.get("n")).lower() for s in slides}\n    owned = {q["id"].strip() for s in slides if str(s.get("n")).lower() == "appendix" for _, node in _walk(s)\n             if isinstance(node, dict) and node.get("type") == "questions" for q in _dicts(node.get("items"))\n             if isinstance(q.get("id"), str) and not _blank(q.get("text")) and not _blank(q.get("owner"))}\n    questions = board.get("questions", [])\n    if not isinstance(questions, list):\n        return ["unanswered-question: board.questions must be a list"]\n    out, listed = [], set()\n    for i, q in enumerate(questions):\n        if not isinstance(q, dict) or _blank(q.get("id")) or _blank(q.get("text")):\n            out.append(f"unanswered-question: board.questions[{i}] needs an id and a text")\n            continue\n        qid = q["id"].strip()\n        listed.add(qid)\n        if ("slide" in q) == ("open_question" in q):\n            out.append(f"unanswered-question: {qid} needs either a slide or an open_question")\n        elif "slide" in q:\n            if _role(q["slide"]) not in shown:\n                out.append(f"unanswered-question: {qid} leads to slide {q[\'slide\']}, which the deck does not show")\n            elif _role(q["slide"]) not in present:\n                out.append(f"unanswered-question: {qid} leads to slide {q[\'slide\']}, which holds only a gap; leave it "\n                           "to an open question the appendix lists with its owner")\n        else:\n            oq = q["open_question"]\n            if not isinstance(oq, str) or not _OPEN_QUESTION.fullmatch(oq.strip()):\n                out.append(f"unanswered-question: {qid} open_question must name a Q-nnn record")\n            elif open_ids is not None and oq.strip() not in open_ids:\n                out.append(f"unanswered-question: {qid} leads to {oq.strip()}, which open-questions.md does not hold")\n            elif oq.strip() not in owned:\n                out.append(f"unanswered-question: {qid} leads to {oq.strip()}, which the appendix does not list with "\n                           "its owner")\n    for aq in sorted((approver_ids or set()) - listed, key=lambda a: int(a[3:])):\n        out.append(f"unanswered-question: {aq} is recorded in spec.md but not in board.questions")\n    return out\n\n\ndef check_data(data, spec_text=None, links_md=None, *, record_ids=None, new_export=False, decisions_md=None,\n               open_question_ids=None):\n    """Return the list of problems in a parsed data.json (empty when valid).\n\n    `spec_text` (the idea\'s spec.md) enables the spec id lookup; `links_md`\n    (the text of exports/links.md) enables the links comparison. Pass\n    `record_ids` (possibly empty) when checking an idea folder.\n    """\n    problems = []\n    add = problems.append\n    if not isinstance(data, dict):\n        return ["bad-structure: data.json must be a JSON object"]\n    if _depth_exceeds(data, MAX_DEPTH):\n        return [f"bad-structure: data.json nests deeper than {MAX_DEPTH} levels"]\n    for key in TOP_KEYS:\n        if key not in data:\n            add(f"bad-structure: missing top-level key {key}")\n    clarification_dates = _clarification_dates(spec_text or "")\n    if spec_text is not None or record_ids is not None:\n        weighed_refs = clarification_dates.keys() | (record_ids or set())\n    else:\n        weighed_refs = None\n    problems.extend(check_framework_trace(\n        data, clarification_dates,\n        new_export=new_export, require_trace=weighed_refs is not None and data.get("framework_trace") is True))\n    problems.extend(_check_weighed(data, weighed_refs, clarification_dates))\n    idea = data.get("idea") if isinstance(data.get("idea"), dict) else {}\n    for key in IDEA_KEYS:\n        if key not in idea:\n            add(f"bad-structure: missing idea.{key}")\n    status = idea.get("estimate_status")\n    has_tech = "tech" in data\n    if "estimate_status" in idea and has_tech and status not in STATUSES:\n        add(f"bad-estimate-status: {status!r} is not one of {\', \'.join(STATUSES)} (the package has a tech document)")\n    elif "estimate_status" in idea and not has_tech and status != NO_TECH_STATUS:\n        add(f"bad-estimate-status: {status!r} must be {NO_TECH_STATUS} when the package has no tech document")\n    if status == "tech-reviewed" and has_tech and decisions_md is not None and not _records_tech_review(decisions_md):\n        add("false-review: idea.estimate_status is tech-reviewed, but decisions.md records no tech-review decision")\n    not_reviewed = status == "not-tech-reviewed"\n\n    gaps = _gap_refs(data)\n    gap_fields = {g if isinstance(g, str) else g.get("field") for g in data.get("gaps") or []\n                  if isinstance(g, (str, dict))}\n    board =data.get("board") if isinstance(data.get("board"), dict) else {}\n    tech = data.get("tech") if isinstance(data.get("tech"), dict) else {}\n    slides = [s for s in board.get("slides") or [] if isinstance(s, dict)]\n    sections = [s for s in tech.get("sections") or [] if isinstance(s, dict)]\n\n    # Figures table: required fields, duplicates.\n    figures = {}\n    for i, fig in enumerate(data.get("numbers") or []):\n        if not isinstance(fig, dict) or _blank(fig.get("id")):\n            add(f"bad-figure: numbers[{i}] has no id")\n            continue\n        fid = fig["id"]\n        if fid in figures:\n            if figures[fid].get("value") != fig.get("value"):\n                add(f"figure-mismatch: {fid} is defined twice with different values "\n                    f"({figures[fid].get(\'value\')!r} and {fig.get(\'value\')!r})")\n            else:\n                add(f"figure-duplicate: {fid} is defined twice in numbers")\n            continue\n        figures[fid] = fig\n        if "value" not in fig or fig["value"] is None or fig["value"] == "":\n            add(f"figure-incomplete: {fid} has no value")\n        for field in ("source", "period"):\n            if _blank(fig.get(field)):\n                add(f"figure-incomplete: {fid} has no {field}")\n        if fig.get("label") not in LABELS:\n            add(f"figure-incomplete: {fid} label must be one of {\', \'.join(LABELS)}, "\n                f"not {fig.get(\'label\')!r}")\n        if fig.get("label") == "projected" and _blank(fig.get("basis")):\n            add(f"bad-projection: {fid} is projected and needs a basis")\n        elif fig.get("label") != "projected" and "basis" in fig:\n            add(f"bad-projection: {fid} has a basis but is not projected")\n        # Optional fields (spec 009 data-model): a name of at most 40 characters, a publication, and a\n        # locator only beside its publication.\n        if "name" in fig and (not isinstance(fig["name"], str) or _blank(fig["name"]) or len(fig["name"]) > 40):\n            add(f"bad-field: {fid} name must be a string of at most 40 characters")\n        for field in ("publication", "locator"):\n            if field in fig and (not isinstance(fig[field], str) or _blank(fig[field])):\n                add(f"bad-field: {fid} {field} must be a non-empty string")\n        if not _blank(fig.get("locator")) and _blank(fig.get("publication")):\n            add(f"bad-field: {fid} has a locator without a publication")\n\n    # Closing page (spec 009 D1): optional; when present, a decision and actions with what, owner and when.\n    if "closing" in board:\n        closing = board.get("closing")\n        if not isinstance(closing, dict) or _blank(closing.get("decision")):\n            add("bad-closing: board.closing needs a decision; drop closing until the board has decided")\n        else:\n            actions = closing.get("actions")\n            if not isinstance(actions, list):\n                add("bad-closing: board.closing.actions must be a list (empty only when the decision needs no action)")\n            elif not actions and _blank(closing.get("export_version")):\n                add("bad-closing: board.closing.actions is empty, so board.closing.export_version must name the "\n                    "export version of the board-outcome it shows")\n            elif not actions and not _records_no_action(decisions_md, closing["decision"], closing["export_version"]):\n                add("bad-closing: board.closing.actions is empty, but the latest board-outcome in decisions.md "\n                    "for board.closing.export_version does not record this decision with actions: none")\n            else:\n                for i, act in enumerate(actions):\n                    if not isinstance(act, dict) or _blank(act.get("what")):\n                        add(f"bad-closing: board.closing.actions[{i}] has no what")\n                    elif not isinstance(act.get("owner", ""), str) or not isinstance(act.get("when", ""), str):\n                        add(f"bad-closing: board.closing.actions[{i}] owner and when are strings")\n                    elif not _blank(act.get("when")) and not _valid_date(act["when"]):\n                        add(f"bad-closing: board.closing.actions[{i}] when must be YYYY-MM-DD")\n            # The closing page shows the decision\'s and the actions\' figure tokens like any slide text.\n            for fid in sorted({f for f, _ in _refs_in(closing)}):\n                if fid not in figures:\n                    add(f"unknown-figure: board.closing references {fid}, which is not in numbers")\n\n    # Kind, period and order (spec 011); a review requires only the slides it shows.\n    deck, required = deck_problems(data, slides)\n    problems.extend(deck)\n    approver_ids = (set(_APPROVER_QUESTION.findall(re.sub(r"<!--.*?-->", "", spec_text, flags=re.S)))\n                    if spec_text is not None else None)\n    problems.extend(question_problems(board, required, approver_ids, open_question_ids))\n    for n in sorted(left_out_roles(board) - set(required)):\n        if f"slide:{n}" in gaps:\n            add(f"bad-order: gaps name slide {n}, which board.left_out leaves out; drop that gap")\n\n    # Required slides and sections: present or listed in gaps.\n    seen_slides = {str(s.get("n")).lower(): s for s in slides}\n    for n in required:\n        if n not in seen_slides and f"slide:{n}" not in gaps:\n            add(f"missing-slide: slide {n} is neither present nor listed in gaps")\n    seen_sections = {s.get("id"): s for s in sections}\n    for sid in TECH_SECTIONS if has_tech else ():\n        if sid not in seen_sections and f"section:{sid}" not in gaps:\n            add(f"missing-section: section {sid} is neither present nor listed in gaps")\n\n    spec_ids = set(_SPEC_ID.findall(spec_text)) if spec_text is not None else None\n\n    def check_element(kind, name, element, is_slide):\n        where = f"{kind} {name}"\n        if is_slide:\n            if _blank(element.get("title")):\n                add(f"empty-title: {where} has no title")\n            message = element.get("message")\n            if _blank(message):\n                add(f"no-message: {where} has no message")\n            elif "messages" in element or "\\n" in message.strip():\n                add(f"many-messages: {where} carries more than one message")\n            if "section" in element and (not isinstance(element["section"], str) or _blank(element["section"])\n                                         or len(element["section"]) > 24):\n                add(f"bad-field: {where} section must be a string of at most 24 characters")\n            comp = element.get("composition")\n            if comp is not None and name in ("appendix", "10"):\n                add(f"bad-composition: {where} keeps its fixed three-column layout; drop composition")\n            elif comp is not None and comp not in VALID_COMPOSITIONS:\n                add(f"bad-composition: {where} unknown composition {comp!r}")\n        elif _blank(element.get("heading")):\n            add(f"empty-title: {where} has no heading")\n        sources = element.get("source_fields")\n        if not isinstance(sources, list) or not [s for s in sources if not _blank(s)]:\n            add(f"untraceable: {where} has no source_fields")\n        elif spec_ids is not None:\n            for src in sources:\n                for cited in _SPEC_ID.findall(str(src)):\n                    if cited not in spec_ids:\n                        add(f"untraceable: {where} cites {cited}, which spec.md does not define")\n        # Slides and tech sections both name their frameworks.\n        frameworks = element.get("frameworks")\n        if frameworks is not None and (\n            not isinstance(frameworks, list)\n            or any(_blank(f.get("name") if isinstance(f, dict) else f) for f in frameworks)\n        ):\n            add(f"unnamed-framework: {where} lists a framework without a name")\n        blocks = _blocks_of(element)\n        for j, block in enumerate(blocks):\n            if not isinstance(block, dict):\n                continue\n            bwhere = f"{where} block {j + 1}"\n            btype = block.get("type")\n            if btype == "chart" and _blank(block.get("source")):\n                add(f"unsourced-chart: {bwhere} is a chart without a source")\n            if btype == "chart" and _blank(block.get("period")):\n                add(f"chart-no-period: {bwhere} is a chart without a period")\n            for problem in _block_problems(block) + _figure_problems(block, figures) + _reserved_key_problems(block):\n                add(f"bad-block: {bwhere} {problem}")\n            for problem in _option_problems(block) if new_export else []:\n                add(f"bad-block: {bwhere} {problem}")\n            # An inline gap marker shows "not yet clarified" in place; gaps[] lists it\n            # (by its field name, or as a gap of this slide or section).\n            scope = f"slide:{name}" if is_slide else f"section:{name}"\n            for marker in dict.fromkeys(m if isinstance(m, str) else True for m in _inline_gaps(block)):\n                if marker is True and scope not in gaps:\n                    add(f"unlisted-gap: {bwhere} marks a gap that gaps[] does not list for this {kind}")\n                elif isinstance(marker, str) and marker not in gap_fields:\n                    add(f"unlisted-gap: {bwhere} marks gap {marker!r}, which gaps[] does not list")\n            if (btype == "framework" or "framework" in block) and _blank(\n                block.get("name") if btype == "framework" else block.get("framework")\n            ):\n                add(f"unnamed-framework: {bwhere} applies a framework without naming it")\n        # Figure references and estimate labels.\n        units = [(where, element, element)] + [\n            (f"{where} block {j + 1}", b, element) for j, b in enumerate(blocks) if isinstance(b, dict)\n        ]\n        for uwhere, unit, parent in units:\n            own = _own_refs(unit)\n            for fid in sorted(own):\n                if fid not in figures:\n                    add(f"unknown-figure: {uwhere} references {fid}, which is not in numbers")\n            estimates = [f for f in own if f in figures and _is_estimate(figures[f])]\n            labelled = _has_estimate_label(unit) or _has_estimate_label(parent)\n            if estimates and not_reviewed and not labelled:\n                add(f"missing-estimate-label: {uwhere} shows estimate {\', \'.join(sorted(estimates))} "\n                    f\'without the "{ESTIMATE_LABEL}" label\')\n        # Repeated values must match the table.\n        for fid, value in _refs_in_with_values(element):\n            if fid in figures and value is not _MISSING and figures[fid].get("value") != value:\n                add(f"figure-mismatch: {where} shows {fid} as {value!r}, numbers says "\n                    f"{figures[fid].get(\'value\')!r}")\n        if status == "tech-reviewed" or not has_tech:\n            for _, node in _walk(element):\n                if isinstance(node, dict) and _has_estimate_label(node):\n                    add(f\'stale-estimate-label: {where} still carries "{ESTIMATE_LABEL}" \'\n                        + ("although estimates are tech-reviewed" if has_tech\n                           else "although the package has no tech document"))\n                    break\n\n    for slide in slides:\n        check_element("slide", str(slide.get("n")).lower(), slide, True)\n    for section in sections:\n        check_element("section", section.get("id"), section, False)\n    problems.extend(_tech_mirror_problems(slides, sections, figures))\n    problems.extend(record_id_problems(board, new_export or "kind" in idea))\n    problems.extend(board_framework_problems(board))\n\n    # Public sharing flags anywhere in the data.\n    for path, node in _walk(data):\n        if not isinstance(node, dict):\n            continue\n        for key, value in node.items():\n            lowered = key.lower()\n            if lowered in _PUBLIC_FLAGS and value not in (False, None, "", 0, "false"):\n                add(f"public-sharing: {path or \'root\'}.{key} is set; outputs are never public")\n            elif lowered in _SHARING_KEYS and (value is True or (\n                    isinstance(value, str) and value.strip().lower() in _PUBLIC_VALUES)):\n                add(f"public-sharing: {path or \'root\'}.{key} is {value!r}; outputs stay private")\n\n    # A new export\'s links follow the stored-address policy; the renderers leave any other address out.\n    if new_export:\n        problems.extend(link_problems(data))\n        for part in ("board", "tech"):\n            problems.extend(_repeated_unit_problems(data.get(part), figures, part))\n\n    # Without the document no tech link is current (spec 011 FR-025b).\n    links = data.get("links") if isinstance(data.get("links"), dict) else {}\n    for key in ("tech_artifact", "docs") if not has_tech else ():\n        if isinstance(links.get(key), str) and links[key].strip():\n            add(f"links-mismatch: links.{key} holds an address, but the package has no tech document; set it to null")\n\n    # links.md matches links.\n    if links_md is not None:\n        links = data.get("links") if isinstance(data.get("links"), dict) else {}\n        wanted = {v.strip() for v in links.values() if isinstance(v, str) and v.strip()}\n        found = {u.rstrip(".,;") for u in _URL.findall(links_md)}\n        for url in sorted(wanted - found):\n            add(f"links-mismatch: {url} is in data.json links but not in links.md")\n        for url in sorted(found - wanted):\n            add(f"links-mismatch: {url} is in links.md but not in data.json links")\n    return problems\n\n\ndef _refs_in_with_values(node):\n    """(figure_id, value) pairs where an items entry repeats a value."""\n    if isinstance(node, dict):\n        for fid, value in _item_refs(node):\n            if value is not _MISSING:\n                yield fid, value\n        for value in node.values():\n            yield from _refs_in_with_values(value)\n    elif isinstance(node, list):\n        for item in node:\n            yield from _refs_in_with_values(item)\n\n\ndef _slug(text):\n    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")\n\n\ndef _names_card(entry, card):\n    if isinstance(entry, dict):\n        if entry.get("id") == card:\n            return True\n        entry = entry.get("name")\n    if not isinstance(entry, str):\n        return False\n    shown = _slug(entry)\n    return _card_ids_by_name().get(shown) == card or (shown + "-").startswith(card + "-")\n\n\ndef check_applied_cards(data, coverage):\n    """Problems for applied cards in coverage.md that no output names (SC-004)."""\n    problems = []\n    categories = coverage.get("categories") if isinstance(coverage, dict) else None\n    if not isinstance(categories, dict):\n        return problems\n    board = data.get("board") if isinstance(data.get("board"), dict) else {}\n    tech = data.get("tech") if isinstance(data.get("tech"), dict) else {}\n    slides = {str(s.get("n")).lower(): s for s in board.get("slides") or [] if isinstance(s, dict)}\n    sections = [s for s in tech.get("sections") or [] if isinstance(s, dict)]\n    feeds = REVIEW_CATEGORY_SLIDES if idea_kind(data) == "review" else CATEGORY_SLIDES\n    gone = left_out_roles(board) if feeds is REVIEW_CATEGORY_SLIDES else set()\n    for code, category in categories.items():\n        cards = category.get("frameworks") if isinstance(category, dict) else None\n        for card in cards if isinstance(cards, list) else []:\n            if code in feeds and feeds[code] <= gone:\n                # Every role the category feeds is left out: its cards are named in the appendix.\n                places = [slides.get("appendix")]\n                where = "the appendix"\n            elif code in feeds:\n                places = [slides.get(n) for n in sorted(feeds[code] | {"appendix"})]\n                where = "its slide"\n            elif "tech" in data:\n                places = sections\n                where = "a tech section"\n            else:\n                places = [slides.get("appendix")]\n                where = "the appendix"\n            named = any(\n                _names_card(entry, str(card))\n                for place in places if isinstance(place, dict)\n                for entry in place.get("frameworks") or []\n            )\n            if not named:\n                problems.append(f"unnamed-applied-card: {card} (category {code}) is applied "\n                                f"but not named in frameworks[] of {where}")\n    return problems\n\n\ndef _clarification_lines(spec_text):\n    return list(_clarification_dates(spec_text))\n\n\ndef _clarification_dates(spec_text):\n    """Recorded answers and skips with their latest Clarifications session date."""\n    section = re.search(r"^## Clarifications[ \\t]*\\n([\\s\\S]*?)(?=^#{1,2}[ \\t]|\\Z)",\n                        spec_text, re.MULTILINE)\n    records = {}\n    date = None\n    for raw in section[1].splitlines() if section else []:\n        line = raw.strip()\n        if line.startswith("### "):\n            session = re.fullmatch(r"### Session (\\d{4}-\\d{2}-\\d{2})", line)\n            date = session[1] if session else None\n        elif line.startswith("- Skipped: ") or _clarification_answer(line):\n            records[line] = date\n    return records\n\n\ndef _clarification_answer(line):\n    question, marker, answer = line.partition(" → A: ")\n    return (question.startswith("- Q: ") and question[5:].strip() and marker\n            and _CARD_TAG.sub("", answer).strip())\n\n\ndef answered_cards(clarification_lines):\n    return {card for line in clarification_lines if _clarification_answer(line)\n            for card in _CARD_TAG.findall(line)}\n\n\n@lru_cache(maxsize=1)\ndef _framework_names():\n    cards = Path(__file__).resolve().parents[2] / "packs" / "frameworks"\n    return {meta["id"]: meta["name"] for path in cards.glob("*.md")\n            for meta, _ in [frontmatter.load(path)] if "id" in meta and "name" in meta}\n\n\ndef framework_key(entry):\n    """The card id a frameworks[] entry names: its `id`, the card its name names, or its name\'s slug."""\n    if isinstance(entry, dict):\n        if not _blank(entry.get("id")):\n            return entry["id"].strip()\n        entry = entry.get("name")\n    if _blank(entry):\n        return None\n    return _card_ids_by_name().get(_slug(entry)) or _slug(entry)\n\n\ndef board_framework_problems(board):\n    """bad-frameworks (spec 011 FR-020): `board.frameworks`, drawn in the appendix, names each framework the slides\n    trace in their `frameworks[]`."""\n    if "frameworks" not in board:\n        return []\n    listed = board["frameworks"]\n    if not isinstance(listed, list):\n        return ["bad-frameworks: board.frameworks must be a list"]\n    out = [f"bad-frameworks: board.frameworks[{i}] has no name" for i, e in enumerate(listed)\n           if not isinstance(e, dict) or _blank(e.get("name"))]\n    keys = {framework_key(e) for e in listed if isinstance(e, dict) and not _blank(e.get("name"))}\n    for slide in _dicts(board.get("slides")):\n        for entry in slide.get("frameworks") if isinstance(slide.get("frameworks"), list) else ():\n            key = framework_key(entry)\n            if key and key not in keys:\n                keys.add(key)  # reported once\n                out.append(f"bad-frameworks: board.frameworks leaves out {key}, which slide {slide.get(\'n\')} names")\n    return out\n\n\n@lru_cache(maxsize=1)\ndef _card_ids_by_name():\n    return {_slug(name): card for card, name in _framework_names().items()}\n\n\ndef check_framework_trace(data, clarification_lines, *, require_trace=True, new_export=False):\n    """Check the fresh-export marker, displayed card identity and required answered tags."""\n    if not isinstance(data, dict):\n        return ["bad-structure: data.json must be a JSON object"]\n    answered = answered_cards(clarification_lines)\n    names = _framework_names()\n    by_name = _card_ids_by_name()\n    canonical = data.get("framework_trace") is True\n    problems = []\n    if new_export and not canonical:\n        problems.append("bad-structure: framework_trace must be true for a new export")\n    elif "framework_trace" in data and not canonical:\n        problems.append("bad-structure: framework_trace must be true when present")\n    require_trace = new_export or require_trace\n\n    def check_entry(entry, where):\n        name = entry.get("name") if isinstance(entry, dict) else entry\n        if _blank(name):\n            return  # the shape check already reports an unnamed framework\n        shown = _slug(name)\n        named_card = by_name.get(shown)\n        supplied = entry.get("id") if isinstance(entry, dict) else None\n        card = supplied or named_card or shown\n        expected = names.get(card) if isinstance(card, str) else None\n        if (canonical and (expected is None or named_card != card)) or (\n                supplied and named_card and supplied != named_card):\n            problems.append(f"framework-name-mismatch: {where} displays {name!r} for {card!r}"\n                            f" (shipped name: {expected!r})")\n        if require_trace and (not isinstance(card, str) or card not in answered):\n            problems.append(f"untraced-framework: {where} names {card!r} "\n                            "without an answered card tag in Clarifications")\n\n    for view, collection, kind, key in (("board", "slides", "slide", "n"),\n                                       ("tech", "sections", "section", "id")):\n        group = data.get(view)\n        if not isinstance(group, dict):\n            continue\n        for element in _dicts(group.get(collection)):\n            where = f"{kind} {element.get(key)}"\n            entries = element.get("frameworks")\n            if isinstance(entries, list):\n                for entry in entries:\n                    check_entry(entry, where)\n            for j, block in enumerate(_blocks_of(element), 1):\n                if isinstance(block, dict):\n                    name = block.get("name") if block.get("type") == "framework" else block.get("framework")\n                    check_entry(name, f"{where} block {j}")\n    return problems\n\n\ndef _check_weighed(data, refs, clarification_dates):\n    weighed = data.get("weighed", [])\n    if not isinstance(weighed, list):\n        return ["bad-weighed: weighed must be an array"]\n    problems = []\n    for i, item in enumerate(weighed):\n        where = f"weighed[{i}]"\n        if not isinstance(item, dict):\n            problems.append(f"bad-weighed: {where} must be an object")\n            continue\n        if item.get("kind") not in _WEIGHED_KINDS:\n            problems.append(f"bad-weighed: {where} kind must be one of {\', \'.join(_WEIGHED_KINDS)}")\n        if _blank(item.get("text")):\n            problems.append(f"bad-weighed: {where} has no text")\n        ref = item.get("ref")\n        if _blank(ref):\n            problems.append(f"bad-weighed: {where} has no ref")\n        elif refs is not None and ref.strip() not in refs:\n            problems.append(f"unresolved-weighed-ref: {where} refers to {ref!r}, which is not on file")\n    if weighed and not problems:\n        problems.extend(_check_weighed_displays(data, weighed, clarification_dates))\n    return problems\n\n\ndef _check_weighed_displays(data, weighed, clarification_dates):\n    patterns = []\n    for item in weighed:\n        ref = item["ref"].strip()\n        if ref.startswith(("- Q: ", "- Skipped: ")):\n            date = clarification_dates.get(ref)\n            if ref in clarification_dates and date is None:\n                return ["weighed-display: a Clarifications reference has no session date"]\n            # A standalone data.json has no spec.md for checking the exact date.\n            short = "Clarifications " + (re.escape(date) if date else r"\\d{4}-\\d{2}-\\d{2}")\n        else:\n            short = re.escape(ref)\n        patterns.append(re.compile(re.escape(item["text"]) + r" \\(" + short + r"\\)"))\n\n    displays = []\n    problems = []\n    for view, collection, key, target, where in (\n        ("board", "slides", "n", "appendix", "slide appendix"),\n        ("tech", "sections", "id", "open-questions", "section open-questions"),\n    ):\n        if view == "tech" and "tech" not in data:\n            continue\n        group = data.get(view)\n        matches = set()\n        for element in _dicts(group.get(collection) if isinstance(group, dict) else None):\n            if element.get(key) != target:\n                continue\n            for block in _dicts(_blocks_of(element)):\n                items = block.get("items")\n                if block.get("type") != "list" or not isinstance(items, list) or len(items) != len(patterns):\n                    continue\n                texts = tuple(item.get("text") if isinstance(item, dict) else item for item in items)\n                if all(isinstance(text, str) and pattern.fullmatch(text)\n                       for pattern, text in zip(patterns, texts)):\n                    matches.add(texts)\n        if not matches:\n            problems.append(f"weighed-display: {where} needs a list matching the items and refs in weighed[]")\n        displays.append(matches)\n    if not problems and len(displays) == 2 and not displays[0] & displays[1]:\n        problems.append("weighed-display: the board and tech lists show different references")\n    return problems\n\n\nclass _Unreadable(Exception):\n    pass\n\n\ndef _open_in(name, dir_fd, where):\n    """A descriptor on the regular file `name`, or None when there is no such entry. In an idea folder it is opened\n    inside the folder handle `dir_fd` without following a link (a data.json given by itself, `dir_fd` None, by its own\n    path), always without blocking, and checked on that descriptor: a link, a FIFO or another special file put in its\n    place is refused, never followed or waited on."""\n    inside = " inside the idea folder" if dir_fd is not None else ""\n    try:\n        fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | (os.O_NOFOLLOW if dir_fd is not None else 0), dir_fd=dir_fd)\n    except FileNotFoundError:\n        return None\n    except OSError as err:\n        if err.errno in (errno.ELOOP, errno.ENXIO, errno.EOPNOTSUPP):\n            raise _Unreadable(f"unreadable: {where} is not a regular file{inside}") from None\n        raise\n    if not stat.S_ISREG(os.fstat(fd).st_mode):\n        os.close(fd)\n        raise _Unreadable(f"unreadable: {where} is not a regular file{inside}")\n    return fd\n\n\ndef _read_in(name, dir_fd, where):\n    """Bytes of the regular file `name` (as `_open_in` opens it), at most MAX_INPUT_BYTES; None when it does not exist."""\n    fd = _open_in(name, dir_fd, where)\n    if fd is None:\n        return None\n    with os.fdopen(fd, "rb") as handle:\n        raw = handle.read(MAX_INPUT_BYTES + 1)\n    if len(raw) > MAX_INPUT_BYTES:\n        raise _Unreadable(f"unreadable: {where} is larger than {MAX_INPUT_BYTES // (1024 * 1024)} MB")\n    return raw\n\n\ndef _open_folder(name, dir_fd, where):\n    """A handle on the folder `name` inside the folder handle `dir_fd`, never through a link; None when absent."""\n    try:\n        return os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=dir_fd)\n    except FileNotFoundError:\n        return None\n    except OSError:\n        raise _Unreadable(f"unreadable: {where} is not a folder inside the idea folder") from None\n\n\ndef _has(name, dir_fd):\n    """Whether the folder handle `dir_fd` holds an entry `name` of any kind, a link included."""\n    try:\n        os.stat(name, dir_fd=dir_fd, follow_symlinks=False)\n        return True\n    except FileNotFoundError:\n        return False\n\n\nEXPORT_FILES = ("board-deck.html", "tech-prd.html", "spec.md", "data.json", "links.md")\n# Optional files of a set: "text", "pdf", or the main part a PowerPoint or Word zip must hold.\nOPTIONAL_EXPORTS = {\n    "deck.src.html": "text",\n    "doc.src.html": "text",\n    "board-deck.pdf": "pdf",\n    "tech-prd.pdf": "pdf",\n    "board-deck.pptx": "ppt/presentation.xml",\n    "tech-prd.docx": "word/document.xml",\n}\n\n\ndef _export_type_problem(handle, kind):\n    """None when the open file `handle` is a non-empty file of its kind, else the reason."""\n    size = os.fstat(handle.fileno()).st_size\n    if size == 0:\n        return "is empty"\n    if kind == "text":\n        return None\n    if kind == "pdf":\n        head = handle.read(5)\n        handle.seek(max(0, size - 1024))\n        tail = handle.read()\n        if head != b"%PDF-":\n            return "does not start with the PDF header"\n        if b"%%EOF" not in tail:\n            return "has no PDF end marker"\n        return None\n    try:\n        with zipfile.ZipFile(handle) as archive:\n            names = set(archive.namelist())\n    except zipfile.BadZipFile:\n        return "is not a zip file"\n    for part in ("[Content_Types].xml", kind):\n        if part not in names:\n            return f"lacks {part}"\n    return None\n\n\ndef check_export_files(exports_fd):\n    """Problems of the file names in `exports/` (the folder handle `exports_fd`) and of each optional file\'s type."""\n    problems = []\n    for name in sorted(os.listdir(exports_fd)):\n        if name.startswith("."):\n            continue\n        if name == "history":\n            try:\n                if stat.S_ISDIR(os.stat(name, dir_fd=exports_fd, follow_symlinks=False).st_mode):\n                    continue\n            except FileNotFoundError:\n                continue  # gone since the listing: nothing left to check\n        if name in EXPORT_FILES:\n            continue\n        if name not in OPTIONAL_EXPORTS:\n            problems.append(f"unexpected-export: exports/{name} is not a file packaging writes")\n            continue\n        try:\n            fd = _open_in(name, exports_fd, f"exports/{name}")\n            if fd is None:\n                reason = "could not be read (it was removed while the check ran)"\n            else:\n                with os.fdopen(fd, "rb") as handle:\n                    reason = _export_type_problem(handle, OPTIONAL_EXPORTS[name])\n        except _Unreadable:\n            reason = "is not a regular file inside the idea folder"\n        except OSError as err:\n            reason = f"could not be read ({err})"\n        if reason:\n            problems.append(f"bad-export-file: exports/{name} {reason}")\n    return problems\n\n\ndef check_path(path, *, new_export=False, data_text=None, notes=None, dir_fd=None, exports_fd=None):\n    """Check an idea folder or a data.json file; return the problem list. With `data_text`, the data checked is that\n    text, the one the caller read once and renders, not the file read again. With `dir_fd`, a handle on the idea\n    folder the caller opened and pinned, every file is read through it and `path` only names files in the lines;\n    `exports_fd`, the caller\'s pinned handle on its exports/ folder, is used for exports/ in the same way, so the check\n    never opens a folder by name that the caller wrote through a handle.\n    `notes`, a list, receives lines that are not problems: a data.json checked by itself has no decisions.md, so an\n    empty closing action list is accepted and a note says so."""\n    path = Path(path)\n    if dir_fd is None and not path.is_dir():\n        return _check_data_path(path, None, new_export=new_export, data_text=data_text, notes=notes)\n    try:\n        fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY) if dir_fd is None else dir_fd\n    except OSError as err:\n        return [f"unreadable: {path} could not be opened ({err.strerror})"]\n    pinned = exports_fd is not None\n    try:\n        exports_fd = exports_fd if pinned else _open_folder("exports", fd, path / "exports")\n    except _Unreadable as err:\n        exports_fd, problems = None, [str(err)]\n    else:\n        try:\n            problems = _check_data_path(path, (fd, exports_fd), new_export=new_export, data_text=data_text)\n            if exports_fd is not None and not any(p.startswith("unreadable:") for p in problems):\n                problems += check_export_files(exports_fd)\n        finally:\n            if exports_fd is not None and not pinned:\n                os.close(exports_fd)\n    finally:\n        if dir_fd is None:\n            os.close(fd)\n    return problems\n\n\ndef _check_data_path(path, handles, *, new_export=False, data_text=None, notes=None):\n    """The problems of the data: `handles` (idea folder, exports/ or None) in an idea folder, None for a data.json given\n    by itself."""\n    if handles is not None:\n        fd, exports_fd = handles\n        data_dir, data_path = exports_fd, path / "exports" / "data.json"\n        if (exports_fd is None or not _has("data.json", exports_fd)) and _has("data.json", fd):\n            data_dir, data_path = fd, path / "data.json"\n    else:\n        data_dir, data_path = None, path\n    try:\n        if data_text is not None:\n            raw = data_text.encode("utf-8")\n        elif data_dir is None and handles is not None:\n            raw = None\n        else:\n            raw = _read_in(data_path.name if handles else str(path), data_dir, data_path)\n        if raw is None:\n            raise FileNotFoundError(str(data_path))\n        if len(raw) > MAX_INPUT_BYTES:\n            raise _Unreadable(f"unreadable: {data_path} is larger than {MAX_INPUT_BYTES // (1024 * 1024)} MB")\n        data = json.loads(raw.decode("utf-8"))\n    except _Unreadable as err:\n        try:\n            link = handles is not None and stat.S_ISLNK(os.stat("data.json", dir_fd=data_dir,\n                                                                follow_symlinks=False).st_mode)\n        except OSError:\n            link = False\n        if link:\n            return [f"unreadable: {data_path} is a symbolic link; the idea folder holds the file itself"]\n        return [str(err)]\n    except FileNotFoundError:\n        return [f"unreadable: {data_path} does not exist"]\n    except RecursionError:\n        return [f"unreadable: {data_path} nests too deeply to read"]\n    except (OSError, ValueError) as err:\n        return [f"unreadable: {data_path} is not valid JSON ({err})"]\n    spec_text = links_md = record_ids = decisions_md = open_ids = None\n    if handles is not None:\n        record_ids = set()\n\n        def text(dir_handle, name, where):\n            raw = _read_in(name, dir_handle, where) if dir_handle is not None else None\n            return None if raw is None else raw.decode("utf-8")\n        try:\n            current = path / "spec.md"\n            spec_text = text(fd, "spec.md", current)\n            current = path / "decisions.md"\n            # In an idea folder the record is always consulted: no decisions.md records no board outcome.\n            decisions_md = text(fd, "decisions.md", current) or ""\n            current = data_path.parent / "links.md"\n            links_md = text(data_dir, "links.md", current)\n            if isinstance(data, dict) and isinstance(data.get("weighed"), list) and data["weighed"]:\n                for filename, prefix in (("decisions.md", "D"), ("assumptions.md", "A"),\n                                         ("open-questions.md", "Q")):\n                    current = path / filename\n                    records = text(fd, filename, current)\n                    if records is not None:\n                        record_ids.update(re.findall(rf"^##[ \\t]+({prefix}-[0-9]{{3}})(?=[ \\t]|$)",\n                                                     records, re.MULTILINE))\n            board = data.get("board") if isinstance(data, dict) else None\n            if isinstance(board, dict) and isinstance(board.get("questions"), list) and board["questions"]:\n                # An approver question left to an open question needs that record on file (spec 011 FR-016).\n                current = path / "open-questions.md"\n                records = text(fd, "open-questions.md", current) or ""\n                open_ids = set(re.findall(r"^##[ \\t]+(Q-[0-9]{3})(?=[ \\t]|$)", records, re.MULTILINE))\n            if links_md is None:\n                return (check_data(data, spec_text, record_ids=record_ids, new_export=new_export,\n                                   decisions_md=decisions_md, open_question_ids=open_ids)\n                        + ["links-mismatch: exports/links.md is missing"])\n            current = path / "coverage.md"\n            coverage_text = text(fd, "coverage.md", current)\n        except _Unreadable as err:\n            return [str(err)]\n        except UnicodeDecodeError as err:\n            return [f"unreadable: {current} is not UTF-8 text ({err})"]\n        except OSError as err:\n            return [f"unreadable: {current} could not be read ({err})"]\n        if coverage_text is not None:\n            try:\n                coverage, _ = frontmatter.parse_frontmatter(coverage_text)\n            except frontmatter.FrontmatterError as err:\n                return [f"unreadable: {path / \'coverage.md\'} has bad frontmatter ({err})"]\n            return (check_data(data, spec_text, links_md, record_ids=record_ids, new_export=new_export,\n                               decisions_md=decisions_md, open_question_ids=open_ids)\n                    + check_applied_cards(data, coverage))\n    board = data.get("board") if isinstance(data, dict) else None\n    closing = board.get("closing") if isinstance(board, dict) else None\n    idea = data.get("idea") if isinstance(data, dict) else None\n    if (handles is None and notes is not None and isinstance(data, dict) and "tech" in data\n            and isinstance(idea, dict) and idea.get("estimate_status") == "tech-reviewed"):\n        notes.append("note: idea.estimate_status is tech-reviewed; data.json checked by itself has no decisions.md to "\n                     "confirm a tech-review decision, so it is accepted; check the idea folder to confirm it")\n    if handles is None and notes is not None and isinstance(closing, dict) and closing.get("actions") == []:\n        notes.append("note: board.closing.actions is empty; data.json checked by itself has no decisions.md to "\n                     "confirm actions: none, so it is accepted; check the idea folder to confirm it")\n    if handles is None and notes is not None and idea_kind(data) == "review":\n        notes.append("note: the idea is a review; data.json checked by itself has no spec.md or open-questions.md, "\n                     "so the approver questions are not compared with the record; check the idea folder to compare "\n                     "them")\n    return check_data(data, spec_text, links_md, record_ids=record_ids, new_export=new_export,\n                      decisions_md=decisions_md, open_question_ids=open_ids)\n\n\ndef main(argv=None):\n    parser = argparse.ArgumentParser(description=__doc__.split("\\n\\n")[0], allow_abbrev=False)\n    parser.add_argument("path", metavar="<idea-folder | data.json>")\n    parser.add_argument("--new-export", action="store_true", help="require the trace marker and answered cards")\n    args = parser.parse_args(argv)\n    notes = []\n    problems = check_path(args.path, new_export=args.new_export, notes=notes)\n    for problem in notes + problems:\n        print(problem)\n    if problems and all(p.startswith("unreadable:") for p in problems):\n        return 2\n    return 1 if problems else 0\n\n\nif __name__ == "__main__":\n    sys.exit(main())\n',
}

VIEWS = {"board-deck": ("board", "slides"), "tech-prd": ("tech", "sections")}
WORKING = ("working-page", "working-page-files")
DECK_SOURCE = "deck.src.html"
DOC_SOURCE = "doc.src.html"
LOADED = {}
TOKEN_RE = re.compile(r"\{\{([A-Za-z0-9._-]+)\}\}")
BLOCK_ID_RE = re.compile(r"[a-z]+-[0-9]+")
DATA_RE = re.compile(r'<script type="application/json" id="vibebiz-data">(.*?)</script>', re.S)
# Word limits (core/export-guidelines.md "Word limits"): the hard ceilings.
TITLE_MAX, MESSAGE_MAX, TABLE_ROWS, TABLE_COLS = 20, 35, 5, 4
# Footer estimate (board.css: one 12/16 line, 1087 px beside the page number at the 1280 design): an average
# advance of 6 px a character and 30 px for each key swatch and its gap. The render measures it exactly.
FOOT_WIDTH, CHAR_PX, KEY_PX = 1087, 6.0, 30
FOOT_WORDS = {"vi": ("Nguồn", "Ước tính chưa thẩm định"), "en": ("Source", "Estimate, not tech-reviewed")}


class Stop(Exception):
    """The input cannot be used; nothing more is written."""


# The package check's input limits (scripts/checks/package_check.py MAX_INPUT_BYTES, MAX_DEPTH): each workspace file,
# and the files of one working page together, are read only up to this size and nesting.
MAX_INPUT_BYTES, MAX_DEPTH = 5 * 1024 * 1024, 64


class Folder:
    """A folder opened once. Every read and write names one entry inside it through that handle and never follows a
    link, so a folder or link swapped in while the command runs cannot send a read or a write elsewhere."""

    def __init__(self, path, parent=None):
        self.path = os.path.join(parent.path, path) if parent else os.path.abspath(path)
        try:
            self.fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | (os.O_NOFOLLOW if parent else 0),
                              dir_fd=parent.fd if parent else None)
        except FileNotFoundError:
            raise Stop("%s does not exist" % self.path) from None
        except OSError as err:
            raise Stop("a link in the idea's folder, or not a folder: %s (%s)" % (self.path, err.strerror)) from None

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        os.close(self.fd)

    def read(self, name, budget=None, size=None):
        """The text of the plain file `name`, at most MAX_INPUT_BYTES, or what is left of `budget` ([bytes left]), or
        `size` bytes when the caller knows them (a page read back)."""
        where = os.path.join(self.path, name)
        try:
            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=self.fd)
        except FileNotFoundError:
            raise Stop("%s does not exist" % where) from None
        except OSError as err:
            raise Stop("a link in the idea's folder, or not a plain file: %s (%s)" % (where, err.strerror)) from None
        limit = size if size is not None else MAX_INPUT_BYTES if budget is None else budget[0]
        with os.fdopen(fd, "rb") as f:
            if not stat.S_ISREG(os.fstat(fd).st_mode):
                raise Stop("not a plain file: %s" % where)
            raw = f.read(limit + 1)
        if len(raw) > limit:
            if size is not None:
                raise Stop("read back: %s is larger than the %d bytes written" % (where, size))
            raise Stop("%s is larger than the %d MB the package check reads" % (where, MAX_INPUT_BYTES >> 20))
        if budget is not None:
            budget[0] -= len(raw)
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError as err:
            raise Stop("%s is not UTF-8 text (%s)" % (where, err)) from None

    def write(self, name, text):
        """Write `name` as a new file made beside it and moved over it, then read it back: a link or a second name
        the old entry had is replaced, never written through. The read-back takes exactly the bytes written: a page
        is larger than its data once the parts are in it, so the input limit does not apply."""
        raw = text.encode("utf-8")
        tmp = ".%s.%d.tmp" % (name, os.getpid())
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644, dir_fd=self.fd)
        try:
            with os.fdopen(fd, "wb") as out:
                out.write(raw)
                out.flush()
                os.fsync(out.fileno())
            os.replace(tmp, name, src_dir_fd=self.fd, dst_dir_fd=self.fd)
        except BaseException:
            try:
                os.unlink(tmp, dir_fd=self.fd)
            except OSError:
                pass
            raise
        if self.read(name, size=len(raw)) != text:
            raise Stop("read back: %s differs from what was written" % os.path.join(self.path, name))


def load(text, where):
    """The JSON value of `text`, refused past MAX_DEPTH levels of nesting."""
    try:
        value = json.loads(text)
    except RecursionError:
        raise Stop("%s nests too deeply to read" % where) from None
    except ValueError as err:
        raise Stop("%s is not valid JSON (%s)" % (where, err)) from None
    level = [value]
    for _ in range(MAX_DEPTH + 1):
        level = [c for n in level for c in (n.values() if isinstance(n, dict) else n if isinstance(n, list) else ())]
        if not level:
            return value
    raise Stop("%s nests more than %d levels deep" % (where, MAX_DEPTH))


def read(path):
    """A file of the plugin itself (a part, a shell, the map), never a workspace file."""
    with open(path, encoding="utf-8") as f:
        return f.read()


def checks():
    """The package check module, from EMBEDDED or, in the source tree, from scripts/checks/."""
    if EMBEDDED:
        mods = {}
        for name in ("frontmatter", "package_check"):
            mod = types.ModuleType(name)
            mod.__file__ = str(HERE / "pack.py")
            sys.modules[name] = mod
            exec(compile(EMBEDDED[name], "<%s>" % name, "exec"), mod.__dict__)
            mods[name] = mod
        return mods["package_check"]
    for up in HERE.parents:
        if (up / "scripts" / "checks" / "package_check.py").is_file():
            sys.path.insert(0, str(up / "scripts" / "checks"))
            import package_check
            return package_check
    raise Stop("the package check is missing; the plugin looks incomplete")


def module(name):
    """deck.py or doc.py beside this command, loaded once and kept in sys.modules, where doc.py's `import deck` finds
    the deck's module."""
    if name not in LOADED:
        if name == "doc":
            module("deck")
        mod = types.ModuleType(name)
        sys.modules[name] = mod
        exec(compile(read(HERE / (name + ".py")), name + ".py", "exec"), mod.__dict__)
        LOADED[name] = mod
    return LOADED[name]


def designed(raw, exports):
    """(page or None, stops, notes) for the board deck designed in exports/deck.src.html (core/deck-design.md), or
    None when this version has no designed source and the fixed layout is used."""
    if not exists(DECK_SOURCE, exports):
        return None
    refs = {fig for fig, _ in checks()._refs_in(json.loads(raw)["board"])}
    return module("deck").build(exports.read(DECK_SOURCE), raw, read(HERE / "parts" / "core.shared.css"), refs)


def documented(raw, exports):
    """(page or None, stops, notes) for the document designed in exports/doc.src.html (spec 013), or None when the
    data has no tech view or the version has no designed document, and the fixed layout is used."""
    data = json.loads(raw)
    if "tech" not in data or not exists(DOC_SOURCE, exports):
        return None
    refs = {fig for fig, _ in checks()._refs_in(data["tech"])}
    return module("doc").build(exports.read(DOC_SOURCE), raw, read(HERE / "parts" / "core.shared.css"), refs)


def to_design(raw):
    """The lines that ask for the document's design: the `design:` line and one `item:` line per text token."""
    data = json.loads(raw)
    words = "vi" if str(data["idea"].get("language", "vi")).lower().startswith("vi") else "en"
    return (["design: exports/%s is not written yet" % DOC_SOURCE] +
            ["item: {{%s}}" % key for key in module("doc").records(data["tech"], words)])


# ---- One page (core/package.md section 7 step 4) ----

def page_text(view, data_path):
    """The text of the page's data: data.json, or the working page's folder joined into {page, figures, blocks}, all
    its files together within MAX_INPUT_BYTES."""
    if view not in WORKING:
        folder, name = os.path.split(os.path.abspath(data_path))
        with Folder(folder) as f:
            text = f.read(name)
        load(text, data_path)
        return text
    budget = [MAX_INPUT_BYTES]
    with Folder(data_path) as src:
        state = load(src.read("page.json", budget), "page.json")
        ids = [b for topic in state["topics"] for b in topic["blocks"]]
        if not all(isinstance(b, str) and BLOCK_ID_RE.fullmatch(b) for b in ids):
            raise Stop("block ids are not of the form <topic>-<n>")
        figures = load(src.read("figures.json", budget), "figures.json")
        with Folder("blocks", src) as blocks:
            joined = {b: load(blocks.read(b + ".json", budget), b + ".json") for b in ids}
    return json.dumps({"page": state, "figures": figures, "blocks": joined}, ensure_ascii=False)


def assemble(view, raw):
    """(page, part count) for one view: the shell filled with the parts its own blocks need."""
    root = HERE
    m = json.loads(read(root / "parts" / "manifest.json"))
    if view not in m["views"]:
        raise Stop("unknown view %s" % view)
    data = json.loads(raw)
    shown = None if view == "working-page-files" else data
    look = "board" if view == "board-deck" else "tech"
    own = VIEWS.get(view)
    keys = set()

    def walk(node):
        if isinstance(node, dict):
            kind = node.get("type")
            if isinstance(kind, str) and "/" not in kind:
                key = kind
                if kind in m["variants"]:
                    form = node.get(m["variants"][kind])
                    key = m["defaults"].get(kind) if form in (None, "", 0, False) else kind + "/" + str(form)
                if key in m["blocks"]:
                    keys.add(key)
        for child in node.values() if isinstance(node, dict) else node if isinstance(node, list) else ():
            walk(child)
    walk(((data.get(own[0]) or {}).get(own[1]) if own else data.get("blocks")) if isinstance(data, dict) else None)
    need = set(m["core"]) | set(m["views"][view]["parts"]).union(*(m["blocks"][k] for k in keys))
    parts, last, used = [p for p in m["order"] if p in need], m["views"][view]["parts"][-1], []

    def join(ids, kind):
        ids = [p for p in ids if kind in m["parts"][p]]
        used.extend(ids)
        return "\n".join(read(root / "parts" / m["parts"][p][kind]["file"]).rstrip("\n") for p in ids)
    fill = {"SHARED_CSS": join(parts, "shared"), "VIEW_CSS": join(parts, look),
            "SAMPLE_DATA": "null" if shown is None else raw.rstrip("\n").replace("<", "\\u003c"),
            "SHARED_JS": join([p for p in parts if p != last], "js"), "VIEW_JS": join([last], "js")}
    shell = read(root / m["views"][view]["shell"])
    if not all(shell.count("{{" + name + "}}") == 1 for name in fill):
        raise Stop("shell placeholders: the plugin looks incomplete")
    page = re.sub(r"\{\{(" + "|".join(fill) + r")\}\}", lambda hit: fill[hit.group(1)], shell)
    back = DATA_RE.findall(page)
    if not (len(back) == 1 and "<" not in back[0] and json.loads(back[0]) == shown):
        raise Stop("read back: the data block")
    if re.findall(r"vibebiz part: ([a-z0-9-]+)", DATA_RE.sub("", page)) != used:
        raise Stop("read back: the parts")
    return page, len(parts)


def make_page(view, data_path, out):
    """(size, notes) of the one page written to `out`."""
    design = None
    if view in VIEWS:
        folder, name = os.path.split(os.path.abspath(data_path))
        with Folder(folder) as beside:
            text = beside.read(name)
            load(text, data_path)
            design = (designed if view == "board-deck" else documented)(text, beside)
    else:
        text = page_text(view, data_path)
    if view in VIEWS:
        bad = checks().link_problems(json.loads(text))
        if bad:
            raise Stop("; ".join(bad))
        if not review_on_file(json.loads(text), data_path):
            raise Stop("false-review: the data claims a tech review, but the idea folder above it records no "
                       "tech-review decision")
    if design and design[0] is None:
        raise Stop("; ".join(design[1]))
    page = design[0] if design else assemble(view, text)[0]
    folder, name = os.path.split(os.path.abspath(out))
    with Folder(folder) as f:
        f.write(name, page)
    return len(page.encode("utf-8")), design[2] if design else []


def review_on_file(data, data_path):
    """Whether a tech-review claim in `data` stands (security review B1): none is made, or the idea folder holding the
    `exports/` folder the data sits in (an archived set included) has the decision the package check asks for."""
    idea = data.get("idea") if isinstance(data, dict) else None
    if not (isinstance(idea, dict) and "tech" in data and idea.get("estimate_status") == "tech-reviewed"):
        return True
    parts = Path(os.path.abspath(data_path)).parts
    if "exports" not in parts[:-1]:
        return False
    above = Path(*parts[:len(parts) - 2 - parts[:-1][::-1].index("exports")])
    with Folder(str(above)) as root:
        return exists("decisions.md", root) and checks()._records_tech_review(root.read("decisions.md"))


# ---- The idea folder ----

def card_of(entry, pc, fmap):
    """The framework-map id a frameworks[] entry or a block's `framework` names, or None."""
    if isinstance(entry, dict):
        entry = entry.get("id") or entry.get("name")
    if not isinstance(entry, str) or not entry.strip():
        return None
    if entry in fmap:
        return entry
    card = pc._card_ids_by_name().get(pc._slug(entry))
    return card if card in fmap else None


# ---- Slide shapes (parts/view-board: the nine layouts and how a slide's blocks fill them) ----

# The hero: the block the slide's `layout` names, else the first block of this order (view-board LAYOUT_BLOCK, AUTO_ORDER).
HINT_TYPE = {"number": "figures", "bars": "chart", "line": "chart", "waterfall": "chart", "hbar": "chart",
             "stacked": "chart", "range": "chart", "slope": "chart", "bullet": "chart"}
HERO_ORDER = ["journey", "matrix", "flow", "radar", "pillars", "hub", "cause", "canvas", "compare", "options", "timeline",
              "chart", "ratio", "figures", "meter", "tree", "table", "controls", "list"]
# Body height at the 1280 design: 344 px (y 304 to 648), 568 beside the title rail; the template lowers plots and
# steps type down to 80% before a slide overflows, so a body is likely to fit up to its height / 0.8, and measured
# bodies up to about 40 px more fit once their plots are lowered.
BODY_PX, RAIL_PX, FIT_ZOOM, FIT_SLACK, GAP_PX = 344, 568, 0.8, 40, 28
# Column widths of the 1152 px body per layout: (hero, side); a slide with nothing beside the hero uses 1152.
COLUMNS = {"hero-side": (747, 373), "focus-banner": (736, 373), "bento": (647, 543), "split-50": (544, 544),
           "top-kpi-strip": (560, 560), "title-rail": (768, 768)}
STACKED = ("hero-full", "annotated", "statement")


def _hero(slide, blocks):
    hint = str(slide.get("layout") or "")
    want = HINT_TYPE.get(hint, hint)
    for i, b in enumerate(blocks):
        if b.get("type") == want and (want != "chart" or hint not in HINT_TYPE or _chart_kind(b) == hint):
            return i
    for kind in HERO_ORDER:
        for i, b in enumerate(blocks):
            if b.get("type") == kind:
                return i
    return 0 if blocks else -1


def _chart_kind(b):
    k = str(b.get("kind") or "")
    return k if k in HINT_TYPE and k not in ("number", "bars") else "bars"


def shape_fits(card, blocks):
    """Whether a card's layout has a slot for each of the slide's blocks (FR-031: pack chooses among shapes only).

    The card's own block must be on the slide, since its layout is drawn for that block; split-50 and bento need a
    block beside the hero, and title-rail, one column beside the title, holds the hero and one more block."""
    typ, _, form = card["block"].partition("/")
    if not any(b.get("type") == typ and (not form or form in (b.get("form"), b.get("kind"))) for b in blocks):
        return False
    comp = card["composition"]
    beside = [b for b in blocks if b.get("place") != "hero" and not (b.get("type") == "list" and b.get("form") == "chips")]
    if comp in ("split-50", "bento") and len(beside) < 2:
        return False
    return not (comp == "title-rail" and len(blocks) > 2)


def _lines(text, width, px=13):
    return max(1, -(-len(str(text)) * px // max(width, 1)))


def block_px(b, width, short=False, alone=False):
    """(height, plot share that may be lowered) of one block at a column width, in design px. A coarse estimate
    measured on the shipped parts; the render is the exact measure."""
    typ, form = b.get("type"), str(b.get("form") or b.get("kind") or "")
    narrow, items = width < 520, len(b.get("items") or b.get("rows") or b.get("steps") or ())
    if typ == "chart":
        h = 48 + 112 * max(items, 1) if form == "bullet" else (264 if short else 328)
        return h, 0.4 * (h - 48)
    if typ in ("flow", "matrix", "radar", "hub"):
        h = {"heatmap": 216, "quadrant": 288, "scatter": 288}.get(form, 344 if typ == "flow" else 300)
        return h, 0.4 * (h - 48)
    if typ == "figures":
        return (62 * max(items, 1) if width < 1000 else 136), 0
    if typ == "callout":
        return 48 + 44 * _lines(b.get("text") or "", width - 64, 12) + (24 if b.get("label") else 0), 0
    if typ == "tree":
        deep = any(isinstance(c, dict) and c.get("children") for c in b.get("children") or ())
        return ((469 if narrow else 447 if width < 1000 else 320) if deep else (305 if narrow else 274)), 0
    if typ == "cause":
        if form == "whys":
            return 56 + 48 * (1 + items), 0
        return (336 if form == "fishbone" else 330 if narrow else 264), 0
    if typ == "options":
        return (380 if width >= 1000 else 40 + 110 * items), 0
    if typ == "timeline":
        return (340 if form == "gantt" else 24 + 45 * items), 0
    if typ == "deadline":
        return (240 if alone else 24), 0
    if typ == "list":
        return (24 if not narrow else 24 + 32 * -(-items // 2)) if form == "chips" else 32 + 32 * items, 0
    if typ in ("table", "controls", "questions", "defs"):
        return 60 + 48 * items, 0
    if typ == "text":
        return 32 * _lines(b.get("text") or "", width, 10), 0
    return {"journey": 216, "canvas": 330, "compare": 360, "ratio": 223, "meter": 262}.get(typ, 240), 0


def body_px(slide, comp):
    """(estimated body height, the height that body may take) for one slide in one layout."""
    blocks = [b for b in slide.get("blocks") or () if isinstance(b, dict)] if isinstance(slide.get("blocks"), list) else []
    hero = _hero(slide, blocks)
    if hero < 0:
        return 0, BODY_PX / FIT_ZOOM + FIT_SLACK
    strip = [b for i, b in enumerate(blocks) if i != hero and comp == "top-kpi-strip" and b.get("type") == "figures"]
    under = [b for i, b in enumerate(blocks) if i != hero and b not in strip and b.get("place") == "hero"]
    side = [b for i, b in enumerate(blocks) if i != hero and b not in strip and b not in under]
    room = (RAIL_PX if comp == "title-rail" else BODY_PX) / FIT_ZOOM + FIT_SLACK

    def stack(items, width, short=False, alone=False):
        sizes = [block_px(b, width, short, alone) for b in items]
        return sum(h for h, _ in sizes) + GAP_PX * max(len(sizes) - 1, 0), sum(cut for _, cut in sizes)
    two = bool(side) and comp in COLUMNS and comp != "title-rail"
    hero_w, side_w = COLUMNS[comp] if two or comp == "title-rail" else (736 if comp == "focus-banner" else 1152, 1152)
    shorter = bool(under) or (comp in STACKED and len(blocks) > 1) or comp == "title-rail"
    first, cut1 = stack([blocks[hero]] + under, hero_w, short=shorter)
    if two:
        second, cut2 = stack(side, side_w, short=len(side) > 1, alone=len(side) == 1)
        height, cut = (first, cut1) if first - cut1 >= second - cut2 else (second, cut2)
    elif comp == "title-rail":
        second, cut2 = stack(side, hero_w, short=True)
        height, cut = first + (GAP_PX + second if side else 0), cut1 + cut2
    else:
        # A row of the supporting blocks under the hero, each in an equal share of the body's width.
        share = (1152 - 24 * (len(side) - 1)) / len(side) if side else 1152
        row = [block_px(b, share, short=True) for b in side]
        height = first + (GAP_PX + max(h for h, _ in row) if row else 0)
        cut = cut1 + (max(c for _, c in row) if row else 0)
    for b in strip:
        height += 62 + GAP_PX
    return height - cut, room


def slide_fit(slide):
    """The finding for a slide whose body is likely to run below the content area, or None."""
    comp = slide.get("composition")
    if comp not in COLUMNS and comp not in STACKED:
        # The template's own choice: a side column beside most heroes, the supporting row under a wide one.
        blocks = [b for b in slide.get("blocks") or () if isinstance(b, dict)] \
            if isinstance(slide.get("blocks"), list) else []
        hero = _hero(slide, blocks)
        wide = hero >= 0 and blocks[hero].get("type") in ("journey", "canvas", "pillars", "options", "timeline", "flow")
        comp = "hero-full" if wide else "hero-side"
    height, room = body_px(slide, comp)
    if comp in ("hero-side", "focus-banner"):
        # The template gives a side column too narrow for its evidence the even halves when they fit.
        height = min(height, body_px(slide, "split-50")[0])
    if height <= room:
        return None
    return ("fit: slide %s body may run below the content area (y 304 to 648), about %d px too tall at 80%% type; "
            "move a block to the appendix or another slide" % (slide.get("n"), round((height - room) * FIT_ZOOM)))


def fill_from_map(data, pc, fmap, variants):
    """Fill left-out type, form or kind, and composition, from the map. Returns (changed, findings)."""
    changed, found = False, []
    board = (data.get("board") or {}).get("slides") if isinstance(data.get("board"), dict) else None
    tech = (data.get("tech") or {}).get("sections") if isinstance(data.get("tech"), dict) else None
    review = pc.idea_kind(data) == "review"

    def fill_block(block, where):
        nonlocal changed
        if not isinstance(block, dict) or "framework" not in block:
            return
        card = card_of(block["framework"], pc, fmap)
        if card is None:
            if "type" not in block or (block.get("type") in variants and variants[block["type"]] not in block):
                found.append("map: %s %r has no framework-map entry; set the block's type" % (where, block["framework"]))
            return
        typ, _, value = fmap[card]["block"].partition("/")
        if "type" not in block:
            block["type"] = typ
            changed = True
        if value and block["type"] == typ and typ in variants and variants[typ] not in block:
            block[variants[typ]] = value
            changed = True

    for slide in board if isinstance(board, list) else ():
        if not isinstance(slide, dict):
            continue
        where = "slide %s" % slide.get("n")
        for block in slide.get("blocks") or () if isinstance(slide.get("blocks"), list) else ():
            fill_block(block, where)
        if slide.get("n") == "appendix" or "composition" in slide:
            continue
        cards = [c for c in (card_of(e, pc, fmap) for e in slide.get("frameworks") or ()
                             if isinstance(slide.get("frameworks"), list)) if c]
        named = [e for e in slide.get("frameworks") or () if card_of(e, pc, fmap) is None] \
            if isinstance(slide.get("frameworks"), list) else []
        # A review places cards by role (`review_slides`); a card with none falls back to the appendix (spec 011).
        placed = [c for c in cards if not review or "review_slides" in fmap[c]]
        here = [c for c in placed if slide.get("n") in fmap[c]["review_slides" if review else "slides"]]
        blocks = [b for b in slide.get("blocks") or () if isinstance(b, dict)] \
            if isinstance(slide.get("blocks"), list) else []
        fits = [c for c in here + [c for c in placed if c not in here] if shape_fits(fmap[c], blocks)]
        # When no card's layout fits the slide's blocks, the template lays the slide out from its hero.
        if fits:
            slide["composition"] = fmap[fits[0]]["composition"]
            changed = True
        elif named and not cards:
            found.append("map: %s %r has no framework-map entry; the layout follows the hero" % (where, _name(named[0])))
        # Options beside another block (a proposal with its deadline) fit only as columns with a side column.
        if len(blocks) > 1 and any(b.get("type") == "options" for b in blocks) \
                and slide.get("composition") in (None, "bento", "hero-full"):
            slide["composition"] = "hero-side"
            changed = True
    for section in tech if isinstance(tech, list) else ():
        if isinstance(section, dict) and isinstance(section.get("content"), list):
            for block in section["content"]:
                fill_block(block, "section %s" % section.get("id"))
    return changed, found


def fill_board_frameworks(data, pc):
    """Fill `board.frameworks`, when the data leaves it out, from the slides' `frameworks[]` in slide order: each
    framework once, `{id, name, origin, result}` from its first entry that has each field. Returns whether the data
    changed."""
    board = data.get("board")
    if not isinstance(board, dict) or "frameworks" in board or not isinstance(board.get("slides"), list):
        return False
    listed = {}
    for slide in board["slides"]:
        entries = slide.get("frameworks") if isinstance(slide, dict) else None
        for entry in entries if isinstance(entries, list) else ():
            key = pc.framework_key(entry)
            if not key or not _name(entry):
                continue
            entry = entry if isinstance(entry, dict) else {"name": entry}
            item = listed.setdefault(key, {"id": key, "name": str(_name(entry))})
            # The origin as the slide credits it, in the deck's language (a card states its own in English).
            for field in ("origin", "result"):
                if entry.get(field) and field not in item:
                    item[field] = entry[field]
    if not listed:
        return False
    board["frameworks"] = list(listed.values())
    return True


def drop_legacy_citations(data, pc):
    """Data an earlier version wrote (no `idea.kind`) may cite record ids in a block's `source` line on slides 1 to 9
    (code review B1): drop them there, where the page would show them, and in a tech copy of such a block;
    `source_fields` keeps the trace. Returns whether the data changed."""
    idea, board, tech = data.get("idea"), data.get("board"), data.get("tech")
    if not isinstance(idea, dict) or "kind" in idea or not isinstance(board, dict):
        return False
    cite = re.compile(r"[,;]?\s*" + pc._RECORD_ID.pattern)
    places = [s for s in pc._dicts(board.get("slides")) if str(s.get("n")).lower() not in ("appendix", "10")]
    places += [b for _, b in pc._walk(tech.get("sections") if isinstance(tech, dict) else [])
               if isinstance(b, dict) and "mirror_of" in b]
    changed = False
    for place in places:
        for _, node in pc._walk(place):
            if isinstance(node, dict) and isinstance(node.get("source"), str) and pc._RECORD_ID.search(node["source"]):
                node["source"] = cite.sub("", node["source"]).strip(" ,;")
                changed = True
    return changed


def _name(entry):
    return entry.get("name") or entry.get("id") if isinstance(entry, dict) else entry


def _words(text):
    return len(TOKEN_RE.sub("N", str(text)).split())


def _refs(node, pc):
    out = [fid for fid, _ in pc._refs_in(node)]

    def tokens(value):
        if isinstance(value, str):
            out.extend(TOKEN_RE.findall(value))
        elif isinstance(value, dict):
            for v in value.values():
                tokens(v)
        elif isinstance(value, list):
            for v in value:
                tokens(v)
    tokens(node)
    return out


def fit(data, pc):
    """Fit findings that need no render: word limits, board tables, and a footer that may not fit one line."""
    found = []
    figures = {f.get("id"): f for f in data.get("numbers") or () if isinstance(f, dict)}
    idea = data.get("idea") if isinstance(data.get("idea"), dict) else {}
    pending = idea.get("estimate_status") not in ("tech-reviewed", "not-applicable")
    words = FOOT_WORDS["vi" if str(idea.get("language", "vi")).lower().startswith("vi") else "en"]
    board = (data.get("board") or {}).get("slides") if isinstance(data.get("board"), dict) else None
    for slide in board if isinstance(board, list) else ():
        if not isinstance(slide, dict):
            continue
        where = "slide %s" % slide.get("n")
        if slide.get("n") != "appendix":
            if _words(slide.get("title", "")) > TITLE_MAX:
                found.append("fit: %s title has %d words, at most %d" % (where, _words(slide["title"]), TITLE_MAX))
            message = str(slide.get("message", ""))
            if _words(message) > MESSAGE_MAX or "\n" in message:
                found.append("fit: %s message has %d words or a line break; one sentence, at most %d words"
                             % (where, _words(message), MESSAGE_MAX))
            for block in slide.get("blocks") or () if isinstance(slide.get("blocks"), list) else ():
                if isinstance(block, dict) and block.get("type") == "table":
                    rows, cols = block.get("rows") or [], block.get("columns") or []
                    if len(rows) > TABLE_ROWS or len(cols) > TABLE_COLS:
                        found.append("fit: %s table is %d rows by %d columns, at most %d by %d; move it to the appendix"
                                     % (where, len(rows), len(cols), TABLE_ROWS, TABLE_COLS))
            tall = slide_fit(slide)
            if tall:
                found.append(tall)
        refs = _refs(slide, pc)
        # The footer names a publication once with its locators after it, as the board template does.
        sources, locators, raw = [], {}, set()
        for fid in refs:
            fig = figures.get(fid) or {}
            raw.add(str(fig.get("source") or ""))
            pub = str(fig.get("publication") or "")
            src = pub if pub.strip() else str(fig.get("source") or "")
            if src.strip() and src not in sources:
                sources.append(src)
                locators[src] = []
            loc = str(fig.get("locator") or "").strip() if pub.strip() else ""
            if loc and loc not in locators.get(src, []):
                locators[src].append(loc)
        for block in slide.get("blocks") or () if isinstance(slide.get("blocks"), list) else ():
            src = str(block.get("source") or "") if isinstance(block, dict) else ""
            if src.strip() and src not in sources and src not in raw:
                sources.append(src)
        sources = [s + " (" + ", ".join(locators[s]) + ")" if locators.get(s) else s for s in sources]
        # Frameworks are named in the appendix, never in a footer (spec 011).
        line = words[0] + ": " + "; ".join(sources) if sources else ""
        px = len(line) * CHAR_PX
        if pending and any((figures.get(fid) or {}).get("estimate") is True for fid in refs):
            px += len(words[1]) * CHAR_PX + KEY_PX
        if px > FOOT_WIDTH:
            found.append("fit: %s footer may run past its one line, about %d px over; shorten a source or group "
                         "sources by publication" % (where, px - FOOT_WIDTH))
    return found


def pack(idea, draft=False, verify=False):
    """The summary lines and the exit code for one idea folder. The folder is opened from the workspace that holds it
    (the folder above `specs/`, or the idea's own parent elsewhere, as for a scratch idea folder), one level at a time
    without following a link, so a link put in place of the idea folder or of `specs/` sends nothing elsewhere."""
    above, name = os.path.split(os.path.abspath(idea))
    levels = [name]
    if os.path.basename(above) == "specs":
        above = os.path.dirname(above)
        levels.insert(0, "specs")
    with contextlib.ExitStack() as stack:
        root = stack.enter_context(Folder(above))
        for level in levels:
            root = stack.enter_context(Folder(level, root))
        exports = stack.enter_context(Folder("exports", root))
        return verify_in(exports) if verify else pack_in(root, exports, draft)


def verify_in(exports):
    """--verify inside the opened exports folder: each page the data makes, made again in memory and compared with the
    page on disk byte for byte. Nothing is written."""
    text = exports.read("data.json")
    data = load(text, "data.json")
    if not isinstance(data, dict):
        raise Stop("data.json is not an object")
    if not isinstance(data.get("board"), dict):
        raise Stop("data.json has no board view, so there is no page to compare; package again")
    lines, edited = [], False
    for view in VIEWS:
        if VIEWS[view][0] not in data:
            continue
        design = (designed if view == "board-deck" else documented)(text, exports)
        page = design[0] if design else assemble(view, text)[0]
        name = view + ".html"
        if page is None:
            lines += design[1]
            edited = True
            continue
        if not exists(name, exports):
            lines.append("page-edited: %s exports/%s is missing" % (view, name))
            edited = True
            continue
        try:
            same = exports.read(name, size=len(page.encode("utf-8"))) == page
        except Stop:
            same = False
        if same:
            lines.append("ok %s %d" % (view, len(page.encode("utf-8"))))
        else:
            lines.append("page-edited: %s exports/%s is not the page its data makes" % (view, name))
            edited = True
    if edited:
        lines.append("stop: a page differs from what exports/data.json and, for a designed page, its source in exports/ "
                     "make; record the change in the idea's files and package again")
    return lines, 1 if edited else 0


def pack_in(root, exports, draft):
    """pack() inside the opened idea and exports folders: data.json is read once, and that text, as filled, is what
    the package check sees and what both pages show; the check reads the idea's other files through `root` and
    `exports`, the handles opened here, and never looks a folder up by its path again."""
    idea = root.path
    text = exports.read("data.json")
    data = load(text, "data.json")
    if not isinstance(data, dict):
        raise Stop("data.json is not an object")
    pc = checks()
    fmap = json.loads(read(HERE / "parts" / "framework-map.json"))
    variants = json.loads(read(HERE / "parts" / "manifest.json"))["variants"]
    changed, found = fill_from_map(data, pc, fmap, variants)
    changed = fill_board_frameworks(data, pc) or changed
    changed = drop_legacy_citations(data, pc) or changed
    if draft and isinstance(data.get("idea"), dict) and data["idea"].get("draft") is not True:
        data["idea"]["draft"] = True
        changed = True
    if changed:
        text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
        exports.write("data.json", text)
    problems = pc.check_path(idea, new_export=True, data_text=text, dir_fd=root.fd, exports_fd=exports.fd)
    waiting = "links-mismatch: exports/links.md is missing"
    if waiting in problems:
        problems = [p for p in problems if p != waiting]
        found.append("links: exports/links.md is not written yet; run pack again after section 10 writes it")
    design = None if problems else designed(text, exports)
    document = None if problems else documented(text, exports)
    # A designed deck is judged on its images, so the fixed slides' estimates of fit do not apply to it.
    found += problems + (design[1] if design else fit(data, pc)) + (document[1] if document else [])
    lines = list(found)
    if problems:
        lines.append("stop: data.json fails the package check; no page written")
        return lines, 1
    sources = ((design, DECK_SOURCE, "board deck"), (document, DOC_SOURCE, "tech document"))
    for made, _, _ in sources:
        lines += made[2] if made else []
    if "tech" in data and not document:
        lines += to_design(text)
    stopped = [(source, what) for made, source, what in sources if made and made[0] is None]
    if stopped:
        lines += ["stop: exports/%s cannot be made into the %s; no page written" % s for s in stopped]
        return lines, 1
    pages = {"board-deck": design, "tech-prd": document}
    for view in VIEWS:
        if VIEWS[view][0] not in data:
            continue
        page = pages[view][0] if pages[view] else assemble(view, text)[0]
        exports.write(view + ".html", page)
        lines.append("ok %s %d" % (view, len(page.encode("utf-8"))))
    if "tech" not in data and exists("tech-prd.html", exports):
        lines.append("note: exports/tech-prd.html is left over from an earlier package; this package made no tech "
                     "document")
    return lines, 1 if found else 0


def exists(name, folder):
    """Whether `name` is an entry of the opened `folder`; a link counts and is not followed."""
    try:
        os.stat(name, dir_fd=folder.fd, follow_symlinks=False)
    except FileNotFoundError:
        return False
    return True


def main(argv=None):
    parser = argparse.ArgumentParser(description="vibebiz pack command", allow_abbrev=False)
    parser.add_argument("--idea", help="the idea folder: map, check, write the board view and the optional tech view, estimate fit")
    parser.add_argument("--draft", action="store_true", help="mark the set as a draft")
    parser.add_argument("--verify", action="store_true",
                        help="with --idea: compare the pages with what data.json makes; write nothing")
    parser.add_argument("--view", help="make one page: board-deck, tech-prd, working-page or working-page-files")
    parser.add_argument("--data", help="with --view: the data.json, or the working page's folder")
    parser.add_argument("--out", help="with --view: the page to write")
    args = parser.parse_args(argv)
    try:
        if args.view:
            if not (args.data and args.out) or args.idea or args.verify:
                parser.error("--view needs --data and --out, and no --idea")
            size, notes = make_page(args.view, args.data, args.out)
            print("\n".join(notes + ["ok %s %d" % (args.view, size)]))
            return 0
        if not args.idea:
            parser.error("give --idea, or --view with --data and --out")
        if args.verify and args.draft:
            parser.error("--verify takes --idea alone")
        lines, code = pack(args.idea, args.draft, args.verify)
    except (Stop, OSError, ValueError, KeyError, TypeError) as err:
        print("stop: %s" % err)
        print("stop: %s" % err, file=sys.stderr)
        return 2
    print("\n".join(lines))
    return code


if __name__ == "__main__":
    sys.exit(main())
