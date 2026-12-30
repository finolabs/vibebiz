"""Package check (T061, contracts/exports.md "Package check").

Checks an idea's `exports/data.json` before any output is shown, and is also
used by the development tests and the packaging evals. Standard library only.

    python3 scripts/checks/package_check.py [--new-export] <idea-folder | data.json>

Use --new-export to require framework_trace: true and verify what each named
method rests on. Pass the idea folder so the check can read its records.

Exit 0 when no problem is found, 1 when there are problems (printed one per
line as `code: detail`), 2 when the input cannot be read.

Conventions this check relies on (the data contract leaves them open):

These match the export templates; contracts/exports.md "data.json
conventions" lists them.

* The tech document is a choice (spec 011): `tech` absent means it was not
  chosen, and `idea.estimate_status` is then exactly `not-applicable`; with
  `tech` present it is `not-tech-reviewed` or `tech-reviewed`. Anything else
  is `bad-estimate-status`. Without `tech`, no tech section, copied block,
  tech list of weighed items or estimate label is required, and an
  `estimate_label` anywhere is `stale-estimate-label`.
* Kind (spec 011, contracts/review-deck.md): `idea.kind` is `build` (also when
  missing) or `review`; anything else is `bad-kind`. A review carries
  `idea.period` `{from, to, real_until}` (`YYYY-MM`, `YYYY-MM`, `YYYY-MM-DD`,
  from <= to); a build idea carries none (`bad-period`). In a review `n` names
  the slide's role.
* Order (spec 014, data-model.md "data.json"), for every kind: `board.order`
  lists the parts shown, each once, then `appendix` (default: 1 to 9, then
  appendix), and `board.left_out` (`[{n, reason}]`) the rest: together all nine
  parts, each once, and no slide for a part left out. Never left out: 1, 4, 8
  and the appendix; in a review 9 and the appendix. An `order` written for a
  new initiative starts with 1, the decision; a review keeps the order its
  owner chose. Anything else is `bad-order`.
* `board.questions`, `[{id, text, slide}]` or `[{id, text, open_question}]`:
  `slide` names a role the deck shows; `open_question` names a `Q-nnn` that
  open-questions.md holds, in an idea folder. In a review checked as an idea
  folder, every `AQ-n:` line of spec.md is listed. Otherwise
  `unanswered-question`. A data.json checked by itself cannot compare with
  spec.md; that part is skipped with a note.
* Required board slides: `n` = 1..9 and "appendix", or the parts `order` shows. Required tech sections,
  when `tech` is present: the ids in TECH_SECTIONS. A required slide or
  section that is not present
  must be listed in `gaps` as `{field, slide}` or `{field, section}`. A gap
  entry never switches off the other checks on an element that is present.
* A figure is referenced by id through a `{{<id>}}` token in any text, or
  through a `ref` field or a field ending in `_ref` (`to_ref`, `max_ref`,
  `threshold_ref`, `span_ref`, `ref_high` is read as well) anywhere inside a
  block (items, sides, lanes, children, target), or a `figure_id`, or the
  strings of a `refs` or `figure_ids` list. An entry with a `ref` may also
  repeat a `value`; it must equal the figures table entry.
* The infographic block types and forms carry required fields: `ratio`
  (ref; total 2 to 10), `tree` (root, children with labels), `journey`
  (steps, lanes with labels and one cell per step), a `gantt` timeline
  (lanes with labels and bars from <= to, positions from 1), a `gauge` meter
  (threshold_ref), a `donut` meter (ref), `controls` (items with text),
  `callout` (text), `deadline` (a valid YYYY-MM-DD date and a label), a chart
  `target` (ref). A missing one is `bad-block`.
* An estimate is a figure with `estimate: true` (the label `assumed` alone
  is not an estimate). While `idea.estimate_status` is `not-tech-reviewed`,
  every slide, section or block that references one carries
  `estimate_label: "not tech-reviewed"` (on the element itself or on its
  slide or section). Once `tech-reviewed`, that label must be gone.
* `false-review`: in an idea folder, `tech-reviewed` needs a decision with
  `type: tech-review` in decisions.md (core/outcomes/tech-review.md). A
  data.json checked by itself cannot show one; it is accepted with a note.
* Figure labels: `measured`, `confirmed`, `assumed`, `projected`. A
  `projected` figure carries a non-empty `basis`; any other label carries
  none (`bad-projection`).
* A chart is a block with `type: "chart"` and must name a non-empty `source`
  and a non-empty `period`.
* `frameworks[]` entries are non-empty names or objects with a non-empty
  `name`; a block with `type: "framework"` names its framework in `name`.
  In an idea folder with `framework_trace: true`, each named framework rests
  on the record (spec 014 FR-017): a category's `framework_reasons[<id>]` in
  coverage.md names at least one D-, A-, SC- or FR- record that says something,
  or a Q- resolved by such a D- entry of decisions.md, outside comments, or, from an earlier version, an answered
  Clarifications line is tagged `[card: <id>]`. Otherwise `untraced-framework`.
* `record-id-on-slide` (spec 011): the text of slides 1 to 9 and of
  `board.closing` shows no `D-`, `A-`, `Q-`, `AQ-`, `N-`, `FR-` or `SC-` id
  followed by digits outside a `{{figure}}` token. Fields never drawn
  (`source_fields`, ids, `mirror_of`, `diagram`, `frameworks`, ref fields and
  ref lists) are not text; the appendix and the sources page may show ids.
  Data with no `idea.kind`, checked without --new-export, may cite ids in a
  block's `source` line (an earlier version's); the pack command drops them.
* `board.frameworks` (spec 011), optional, `[{id, name, origin, result}]`, is
  drawn in the appendix; when present it names every framework a slide's
  `frameworks[]` traces (`bad-frameworks`). The pack command fills it.
* Optional `weighed[]` entries carry `kind`, `text` and `ref`. In an idea
  folder, `ref` names a Clarifications line or an existing record id.
* A tech section holds its blocks in `content` (an array of blocks or a plain
  string); a board slide holds them in `blocks`.
* A board block may carry an `id`, unique across the board; a tech block
  whose `mirror_of` names it is a copy of it and must match it field for
  field, except `place` and the link fields; the board's estimate label stays
  on the copy or its section (`tech-mirror-mismatch`). Unlinked tech blocks
  are never compared. A link naming no board block, a repeated or blank `id`,
  `mirror_of` on a board block, or a copy of another type, kind or form is
  `bad-mirror`.
* `links` keys: board_artifact, tech_artifact, slides, docs.
* Applied cards (spec 004 SC-004): when the idea folder holds `coverage.md`,
  every card id in a category's `frameworks` is named in `frameworks[]` of a
  slide that category feeds (CATEGORY_SLIDES, from the export guidelines'
  slide map; REVIEW_CATEGORY_SLIDES for a review), or of the appendix; a category whose every part is
  left out names it in the appendix; a category that feeds no slide names it in
  a tech section, or without `tech` in the appendix. An entry names a card by its `id`, its shipped name, or
  a legacy name whose lower-case words start with the id's words
  ("Driver tree (KPI tree)" names `driver-tree`).
* Export files (spec 008, core/package.md §7 step 1): in an idea folder,
  `exports/` holds the five files of a set, `history/`, and only these
  optional files: `deck.src.html` (the designed deck's source, spec 012),
  `doc.src.html` (the designed document's source, spec 013),
  `board-deck.pdf`, `tech-prd.pdf` (PDF header and end
  marker), `board-deck.pptx` and `tech-prd.docx` (a zip holding
  `[Content_Types].xml` and the type's main part). Each must be a regular,
  non-empty file of its type; any other name is `unexpected-export`. The
  optional `view/` folder sits beside `exports/` and is never read here.
"""

import argparse
import datetime
import errno
import json
import math
import os
import re
import stat
import sys
import urllib.parse
import zipfile
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import frontmatter  # noqa: E402

SLIDES = [str(n) for n in range(1, 10)] + ["appendix"]
TECH_SECTIONS = [
    "business-context",
    "user-stories",
    "requirements",
    "key-entities",
    "success-criteria",
    "ai-fit",
    "non-functional",
    "glossary",
    "open-questions",  # one section holding blocking and non-blocking questions
]
TOP_KEYS = ["idea", "board", "numbers", "gaps", "links"]  # `tech` is present only when the document was chosen
IDEA_KEYS = ["id", "title", "language", "version", "draft", "estimate_status"]
STATUSES = ("not-tech-reviewed", "tech-reviewed")
NO_TECH_STATUS = "not-applicable"
LABELS = ("measured", "confirmed", "assumed", "projected")
ESTIMATE_LABEL = "not tech-reviewed"
LINK_KEYS = ["board_artifact", "tech_artifact", "slides", "docs"]
# Which board slides each coverage category feeds (core/export-guidelines.md "Slide map").
CATEGORY_SLIDES = {
    "A": {"2"}, "B": {"2"}, "C": {"3"}, "O": {"3"}, "D": {"4"}, "E": {"5", "6"},
    "F": {"5"}, "K": {"8"}, "M": {"1", "7", "8"}, "L": {"9"},
}
# The same for a review, by role (specs/011-review-decks/contracts/review-deck.md "Roles and default order").
REVIEW_CATEGORY_SLIDES = {
    "E": {"1", "6"}, "C": {"2", "4"}, "M": {"3", "4", "7", "9"}, "D": {"3", "9"},
    "A": {"5"}, "K": {"5", "8"}, "L": {"6"}, "O": {"8"},
}
KINDS = ("build", "review")
# The parts no deck leaves out (spec 014 data-model.md): the decision, options, risks and appendix; in a review the proposal and appendix.
KEPT = {"build": ("1", "4", "8", "appendix"), "review": ("9", "appendix")}
_MONTH = re.compile(r"\d{4}-(?:0[1-9]|1[0-2])")
_APPROVER_QUESTION = re.compile(r"^[ \t]*(?:[-*][ \t]+)?(AQ-\d+):", re.MULTILINE)
_OPEN_QUESTION = re.compile(r"Q-\d{3}")
# A record a method may rest on (spec 014 FR-017): as named in a reason, and as its file defines it.
_NAMED_RECORD = re.compile(r"\b(?:(?:D|A|Q|SC|FR)-\d{3,}|AQ-\d+)\b")
_RECORD_HEADING = re.compile(r"^##[ \t]+", re.MULTILINE)
_RECORD_ID = re.compile(r"[DAQ]-\d{3,}(?=\s|$)")
_RECORD_FIELD = re.compile(r"-[ \t]+([a-z_]+):(.*)")
_SPEC_RECORD = re.compile(r"^[ \t]*[-*][ \t]+\*\*((?:FR|SC)-\d{3,})\*\*(.*)$", re.MULTILINE)
_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)

_FIG_TOKEN = re.compile(r"\{\{([A-Za-z0-9._-]+)\}\}")
_SPEC_ID = re.compile(r"\b(?:FR|SC)-[A-Za-z0-9]+\b")
# Record ids have three digits, figures two or more, approver questions any; "Khu A-2" is the user's own word.
_RECORD_ID = re.compile(r"\b(?:(?:FR|SC|D|A|Q)-\d{3,}|N-\d{2,}|AQ-\d+)\b")
# Fields a board page never draws as text (spec 011 record-id-on-slide); `frameworks` is the trace kept for the appendix.
_UNDRAWN_KEYS = {"source_fields", "id", "mirror_of", "diagram", "frameworks", "framework"}
_CARD_TAG = re.compile(r"\[card:\s*([a-z0-9-]+)\s*\]")
_WEIGHED_KINDS = ("risk", "cheaper-option", "measure", "assumption")
_URL = re.compile(r"https?://[^\s)>\]\"']+")
# Stored addresses (core/drive-workspace.md "Stored addresses are data too"): the only hosts an export link may name.
LINK_HOSTS = ("claude.ai", "docs.google.com", "drive.google.com")
_PUBLIC_FLAGS = {"public", "is_public", "shared", "publicly_shared", "share_public", "public_url"}
_PUBLIC_VALUES = {"public", "anyone", "anyone-with-link", "anyone_with_link", "link", "everyone"}
_SHARING_KEYS = {"visibility", "sharing", "access", "share", "permission", "permissions"}


def stored_address_ok(value):
    """Whether `value` is an https address on one of LINK_HOSTS, with no user, password or port."""
    try:
        url = urllib.parse.urlsplit(value.strip())
        port = url.port
    except ValueError:
        return False
    return (url.scheme == "https" and url.hostname in LINK_HOSTS and url.username is None
            and url.password is None and port is None)


def link_problems(data):
    """A bad-link problem for each address in `links` outside the stored-address policy."""
    links = data.get("links") if isinstance(data, dict) else None
    return [f"bad-link: links.{key} is not an https address on claude.ai, docs.google.com or drive.google.com"
            for key, value in (links.items() if isinstance(links, dict) else ())
            if isinstance(value, str) and value.strip() and not stored_address_ok(value)]


def _blank(value):
    return not (isinstance(value, str) and value.strip())


def _gap_refs(data):
    """Slides and sections named by a `{field, slide}` / `{field, section}` gap."""
    refs = set()
    for gap in data.get("gaps") or []:
        if not isinstance(gap, dict):
            continue  # a plain string is a field name, not a slide or section
        if gap.get("slide") is not None:
            refs.add(f"slide:{str(gap['slide']).lower()}")
        if isinstance(gap.get("section"), str):
            refs.add(f"section:{gap['section']}")
    return refs


def _blocks_of(element):
    """The blocks of a slide (`blocks`) or tech section (`content` array)."""
    for key in ("blocks", "content"):
        if isinstance(element.get(key), list):
            return element[key]
    return []


_REF_KEY = re.compile(r"^(?:ref|figure_id|ref_high|[a-z]+(?:_[a-z]+)*_ref)$")
_REF_LIST_KEYS = ("refs", "figure_ids", "band_refs")
# Blocks whose `items` may be bare figure ids (the templates read them as {ref: id}).
_STRING_ITEM_TYPES = ("figures", "chart")
# Budgets (spec 005 SEC-02/SEC-03): the input size, the nesting depth, and the
# entries of any one list inside a block. The templates draw at most
# MAX_BLOCK_ITEMS entries per list and say so in the block.
MAX_INPUT_BYTES = 5 * 1024 * 1024
MAX_DEPTH = 64
MAX_BLOCK_ITEMS = 200


def _item_refs(node):
    """(figure_id, value_or_MISSING) named by the fields of one dict: `ref`,
    `*_ref`, `ref_high`, `figure_id`, and the strings of `refs` / `figure_ids`.
    Only an entry's own `ref` can carry a repeated `value`."""
    if not isinstance(node, dict):
        return
    for key, value in node.items():
        if isinstance(value, str) and _REF_KEY.match(key):
            yield value, (node.get("value", _MISSING) if key == "ref" else _MISSING)
        elif key in _REF_LIST_KEYS and isinstance(value, list) or (
                key == "items" and node.get("type") in _STRING_ITEM_TYPES and isinstance(value, list)):
            for fid in value:
                if isinstance(fid, str):
                    yield fid, _MISSING


_MISSING = object()


def _refs_in(node):
    """Figure ids referenced anywhere inside `node`, with any repeated value."""
    if isinstance(node, dict):
        yield from _item_refs(node)
        for value in node.values():
            yield from _refs_in(value)
    elif isinstance(node, list):
        for item in node:
            yield from _refs_in(item)
    elif isinstance(node, str):
        for fig in _FIG_TOKEN.findall(node):
            yield fig, _MISSING


def _own_refs(element):
    """Figure ids an element references directly, not through its blocks."""
    shallow = {k: v for k, v in element.items() if k not in ("blocks", "content") or not isinstance(v, list)}
    return {fig for fig, _ in _refs_in(shallow)}


def _pos(value):
    """A position on a Gantt axis: a whole number from 1."""
    return isinstance(value, int) and not isinstance(value, bool) and value >= 1


def _valid_date(value):
    if not (isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value)):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _labelled(entries):
    return isinstance(entries, list) and entries and all(
        isinstance(e, dict) and not _blank(e.get("label")) for e in entries)


def _block_problems(block):
    """Missing required fields of the infographic block types and forms."""
    btype, form = block.get("type"), block.get("form")
    out = []
    if btype == "ratio":
        if _blank(block.get("ref")):
            out.append("ratio needs ref")
        total = block.get("total")
        if total is not None and not (isinstance(total, int) and not isinstance(total, bool) and 2 <= total <= 10):
            out.append("ratio total must be a whole number from 2 to 10")
    elif btype == "tree":
        if _blank(block.get("root")):
            out.append("tree needs root")
        if not _labelled(block.get("children")):
            out.append("tree needs children, each with a label")
        else:
            out.extend(_tree_depth_problems(block.get("children"), 1))
    elif btype == "journey":
        steps, lanes = block.get("steps"), block.get("lanes")
        if not (isinstance(steps, list) and steps and all(not _blank(s) for s in steps)):
            out.append("journey needs steps, each named")
        if not _labelled(lanes):
            out.append("journey needs lanes, each with a label")
        elif isinstance(steps, list) and any(
                not isinstance(lane.get("cells"), list) or len(lane["cells"]) != len(steps) for lane in lanes):
            out.append("journey needs one cell per step in every lane")
    elif btype == "timeline" and form == "gantt":
        lanes = block.get("lanes")
        if not _labelled(lanes):
            out.append("gantt timeline needs lanes, each with a label")
        else:
            bars = [b for lane in lanes for b in (lane.get("bars") if isinstance(lane.get("bars"), list) else [None])]
            if not bars or any(not isinstance(b, dict) or not _pos(b.get("from")) or not _pos(b.get("to"))
                               or b["from"] > b["to"] for b in bars):
                out.append("gantt timeline needs bars with from <= to, positions from 1")
        if any(isinstance(i, dict) and "at" in i and not _pos(i.get("at")) for i in block.get("items") or []):
            out.append("gantt decision point needs at, a position from 1")
    elif btype == "meter" and form == "gauge":
        if _blank(block.get("threshold_ref")):
            out.append("gauge meter needs threshold_ref")
    elif btype == "meter" and form == "donut":
        if _blank(block.get("ref")):
            out.append("donut meter needs ref")
    elif btype == "controls":
        items = block.get("items")
        if not (isinstance(items, list) and items and all(
                not _blank(i.get("text") if isinstance(i, dict) else i) for i in items)):
            out.append("controls needs items, each with text")
    elif btype == "callout":
        if _blank(block.get("text")):
            out.append("callout needs text")
    elif btype == "deadline":
        if not _valid_date(block.get("date")):
            out.append("deadline needs date as YYYY-MM-DD")
        if _blank(block.get("label")):
            out.append("deadline needs a label")
    elif btype == "chart":
        if "target" in block:
            target = block.get("target")
            if not isinstance(target, dict) or _blank(target.get("ref")):
                out.append("chart target needs ref")
        out.extend(_wave1_chart_problems(block))
    elif btype == "matrix":
        out.extend(_wave1_matrix_problems(block))
    elif btype == "flow":
        out.extend(_wave1_flow_problems(block))
    elif btype == "radar":
        out.extend(_wave2_radar_problems(block))
    elif btype == "pillars":
        out.extend(_wave2_pillars_problems(block))
    elif btype == "hub":
        out.extend(_wave2_hub_problems(block))
    elif btype == "cause":
        out.extend(_wave2_cause_problems(block))
    elif btype == "canvas":
        out.extend(_wave3_canvas_problems(block))
    out.extend(_optional_block_problems(block))
    out.extend(_list_budget_problems(block))
    return out


_FIT_ZONES = {"value_side": ("products", "gains", "pains"), "customer_side": ("jobs", "gains", "pains")}
_SEVEN_S = {"strategy": "hard", "structure": "hard", "systems": "hard",
            "shared-values": "soft", "style": "soft", "staff": "soft", "skills": "soft"}


def _optional_block_problems(block):
    """The optional block fields spec 009 stage 2 added (core/package.md §6 rule 9): wrong values are reported."""
    btype, form = block.get("type"), block.get("form")
    out = []
    if btype == "canvas" and form == "fit":
        for side, zones in _FIT_ZONES.items():
            items = block.get(side, {}).get("items") if isinstance(block.get(side), dict) else None
            for i, it in enumerate(items if isinstance(items, list) else []):
                if isinstance(it, dict) and "zone" in it and it["zone"] not in zones:
                    out.append(f"fit {side} item {i + 1} zone must be one of {', '.join(zones)}")
    elif btype == "hub":
        seen = []
        nodes = block.get("nodes") if isinstance(block.get("nodes"), list) else []
        for name, node in [("core", block.get("core"))] + [(f"node {i + 1}", n) for i, n in enumerate(nodes)]:
            if not isinstance(node, dict) or "seven_s" not in node:
                continue
            s = node["seven_s"]
            if s not in _SEVEN_S:
                out.append(f"hub {name} seven_s must be one of {', '.join(_SEVEN_S)}")
                continue
            if s in seen:
                out.append(f"hub {name} repeats seven_s {s!r}")
            seen.append(s)
            group = str(node.get("group") or "").lower()
            if group in ("hard", "soft") and group != _SEVEN_S[s]:
                out.append(f"hub {name} seven_s {s!r} is a {_SEVEN_S[s]} element, not {group}")
    elif btype == "pillars":
        label = block.get("total_label")
        if label is not None and (_blank(label) or len(label) > 40):
            out.append("pillars total_label must be a string of at most 40 characters")
        if label is not None and _blank(block.get("total_ref")):
            out.append("pillars total_label needs total_ref")
    elif btype == "compare":
        if "relation" in block and block["relation"] not in ("sequence", "contrast"):
            out.append('compare relation must be "sequence" or "contrast"')
    elif btype == "controls":
        for i, it in enumerate(block.get("items") if isinstance(block.get("items"), list) else []):
            if not isinstance(it, dict):
                continue
            if ("threshold_ref" in it or "months" in it) and it.get("stop") is not True:
                out.append(f"controls item {i + 1} threshold_ref and months belong to the stop item")
            months = it.get("months")
            if "months" in it and not (_pos(months) and months <= 12):
                out.append(f"controls item {i + 1} months must be a whole number from 1 to 12")
    elif btype == "questions":
        for i, q in enumerate(block.get("items") if isinstance(block.get("items"), list) else []):
            if isinstance(q, dict) and "due" in q and not _valid_date(q["due"]):
                out.append(f"question {i + 1} due must be YYYY-MM-DD")
    elif btype == "list":
        for i, it in enumerate(block.get("items") if isinstance(block.get("items"), list) else []):
            if not isinstance(it, dict):
                continue
            if "blocking" in it and not isinstance(it["blocking"], bool):
                out.append(f"list item {i + 1} blocking must be true or false")
            if "owner" in it and (not isinstance(it["owner"], str) or _blank(it["owner"])):
                out.append(f"list item {i + 1} owner must be a non-empty string")
    return out


_OPTION_FIELDS = frozenset(("name", "summary", "pros", "cons", "chosen", "ref", "ref_high", "value", "gap"))


def _option_problems(block):
    """An option the pages cannot name, or fields they never draw (parts/options/guide.md)."""
    out = []
    items = block.get("items") if block.get("type") == "options" else None
    for i, it in enumerate(items if isinstance(items, list) else []):
        if not isinstance(it, dict):
            out.append(f"option {i + 1} is not an object")
            continue
        if _blank(it.get("name")) and not it.get("gap"):
            out.append(f"option {i + 1} has no name")
        unknown = sorted(str(k) for k in it if k not in _OPTION_FIELDS)
        if unknown:
            out.append(f"option {i + 1} has fields no page draws: {', '.join(unknown)}; "
                       "use name, summary, pros, cons, chosen, ref, ref_high")
    return out


_TOKEN = re.compile(r"\{\{([A-Za-z0-9._-]+)\}\}")


# A word that opens a rate or a relation: "per month" after the unit "per store" is not a repeat.
_UNIT_LINKS = frozenset("mỗi mọi từng trên theo per a an each every of".split())


def _repeats_unit(unit, after):
    """The words after a figure token that write its unit again, or None. The figure already prints its unit.
    Only words right after the token count: the unit's first words, its last two or more, or one other noun
    before its last two ("khách đổi mẫu", then "người đổi mẫu"). parts/core/part.js afterFigure drops the
    certain ones; this also reports a lone first word, which only the writer can settle."""
    words = unit.lower().split()
    clause = re.split(r"[.,;:()!?]|\{\{", after.lower(), maxsplit=1)[0].split()
    for n in range(len(words), 0, -1):
        if clause[:n] == words[:n] and (n == len(words) or words[n - 1] not in _UNIT_LINKS):
            return " ".join(words[:n])
        if n > 1 and clause[:n] == words[-n:]:
            return " ".join(words[-n:])
    if len(words) > 2 and not _UNIT_LINKS.intersection(words) and clause[1:3] == words[-2:]:
        return " ".join(clause[:3])
    return None


def _repeated_unit_problems(node, figures, path):
    if isinstance(node, dict):
        for key, value in node.items():
            yield from _repeated_unit_problems(value, figures, f"{path}.{key}")
    elif isinstance(node, list):
        for i, value in enumerate(node):
            yield from _repeated_unit_problems(value, figures, f"{path}[{i}]")
    elif isinstance(node, str):
        for m in _TOKEN.finditer(node):
            unit = figures.get(m.group(1), {}).get("unit")
            words = _repeats_unit(unit, node[m.end():]) if isinstance(unit, str) else None
            if words:
                yield (f"repeated-unit: {path} writes {words!r} after {m.group(0)}, which already prints "
                       f"its unit {unit!r}; delete the repeated words or reword the sentence")


def _list_budget_problems(block):
    """Any list inside a block holds at most MAX_BLOCK_ITEMS entries."""
    stack = [(block, "")]
    while stack:
        node, key = stack.pop()
        if isinstance(node, list):
            if len(node) > MAX_BLOCK_ITEMS:
                return [f"{key or 'a list'} has {len(node)} entries; at most {MAX_BLOCK_ITEMS} are drawn"]
            stack.extend((v, key) for v in node)
        elif isinstance(node, dict):
            stack.extend((v, k) for k, v in node.items())
    return []


def _id_list(value, length=None):
    """A list of non-blank figure ids (of `length` entries when given)."""
    return isinstance(value, list) and (length is None or len(value) == length) and all(
        isinstance(v, str) and v.strip() for v in value)


def _tree_depth_problems(children, depth):
    out = []
    if depth > 3:
        return ["tree depth exceeds 3"]
    for ch in children:
        if not isinstance(ch, dict) or _blank(ch.get("label")):
            out.append("tree nested child needs a label")
            continue
        sub = ch.get("children")
        if sub is not None:
            if not isinstance(sub, list) or not sub:
                out.append("tree nested children must be a non-empty list")
            else:
                out.extend(_tree_depth_problems(sub, depth + 1))
    return out


def _wave1_matrix_problems(block):
    out = []
    form = block.get("form")
    if form not in ("quadrant", "scatter", "heatmap"):
        return ["matrix needs form: quadrant, scatter, or heatmap"]
    if form == "quadrant":
        quads = block.get("quadrants")
        if not isinstance(quads, list) or len(quads) != 4 or any(
            not isinstance(q, dict) or _blank(q.get("label")) for q in quads
        ):
            out.append("quadrant matrix needs quadrants of length 4, each with a label")
    elif form == "scatter":
        xa, ya = block.get("x_axis"), block.get("y_axis")
        if not (isinstance(xa, dict) and not _blank(xa.get("label"))):
            out.append("scatter matrix needs x_axis.label")
        if not (isinstance(ya, dict) and not _blank(ya.get("label"))):
            out.append("scatter matrix needs y_axis.label")
        items = block.get("items")
        if not isinstance(items, list) or not items or any(
            not isinstance(it, dict) or _blank(it.get("label"))
            or _blank(it.get("x_ref")) or _blank(it.get("y_ref"))
            for it in items
        ):
            out.append("scatter matrix needs items, each with label, x_ref and y_ref")
    elif form == "heatmap":
        cols, rows = block.get("columns"), block.get("rows")
        if not (isinstance(cols, list) and cols and all(not _blank(c) for c in cols)):
            out.append("heatmap matrix needs columns")
        if not _labelled(rows):
            out.append("heatmap matrix needs rows, each with a label")
        elif isinstance(cols, list) and any(
            not isinstance(r.get("cells"), list) or len(r["cells"]) != len(cols) for r in rows
        ):
            out.append("heatmap matrix needs one cell per column in every row")
    return out


def _wave1_chart_problems(block):
    out = []
    kind = block.get("kind")
    if kind is not None and kind not in ("bar", "line", "waterfall", "hbar", "stacked", "range", "slope", "bullet"):
        return [f"chart has unknown kind {kind!r}"]
    if kind == "waterfall":
        items = block.get("items")
        if not isinstance(items, list) or len(items) < 2 or any(
            not isinstance(it, dict) or _blank(it.get("label")) or _blank(it.get("ref")) for it in items
        ):
            out.append("waterfall chart needs at least 2 items with label and ref")
        if "better" in block and block.get("better") not in ("higher", "lower"):
            out.append('waterfall chart better must be "higher" or "lower"')
    elif kind == "hbar":
        items = block.get("items")
        if not isinstance(items, list) or not items or any(
            not (isinstance(it, dict) and not _blank(it.get("ref"))) and not (isinstance(it, str) and not _blank(it))
            for it in items
        ):
            out.append("hbar chart needs items with ref")
    elif kind == "stacked":
        series, cats = block.get("series"), block.get("categories")
        if not _labelled(series):
            out.append("stacked chart needs series, each with a label")
        if not _labelled(cats):
            out.append("stacked chart needs categories, each with a label")
        elif isinstance(series, list) and any(not _id_list(c.get("refs"), len(series)) for c in cats):
            out.append("stacked chart needs one ref per series in every category")
        if "target" in block and block.get("mode") == "percent":
            out.append("percent stacked chart cannot draw a target; drop target or use mode absolute")
    elif kind == "range":
        items = block.get("items")
        if not isinstance(items, list) or not items or any(
            not isinstance(it, dict) or _blank(it.get("label"))
            or _blank(it.get("low_ref")) or _blank(it.get("high_ref"))
            for it in items
        ):
            out.append("range chart needs items with label, low_ref and high_ref")
    elif kind == "slope":
        if _blank(block.get("left_label")) or _blank(block.get("right_label")):
            out.append("slope chart needs left_label and right_label")
        items = block.get("items")
        if not isinstance(items, list) or len(items) < 2 or any(
            not isinstance(it, dict) or _blank(it.get("label"))
            or _blank(it.get("from_ref")) or _blank(it.get("to_ref"))
            for it in items
        ):
            out.append("slope chart needs at least 2 items with label, from_ref and to_ref")
        if "target" in block:
            out.append("slope chart cannot draw a block target; drop target")
    elif kind == "bullet":
        items = block.get("items")
        if not isinstance(items, list) or not items or any(
            not isinstance(it, dict) or _blank(it.get("label"))
            or _blank(it.get("actual_ref")) or _blank(it.get("target_ref"))
            for it in items
        ):
            out.append("bullet chart needs items with label, actual_ref and target_ref")
        elif any("bands" in it for it in items):
            out.append("bullet chart names its thresholds in band_refs, not bands")
        elif any("band_refs" in it and not _id_list(it["band_refs"], 3) for it in items):
            out.append("bullet chart band_refs needs exactly 3 figure ids (poor, fair, good)")
        if "target" in block:
            out.append("bullet chart takes its target from items[].target_ref; drop the block target")
    return out


def _wave1_flow_problems(block):
    out = []
    form = block.get("form")
    if form not in ("chevron", "stage-gate", "funnel", "sipoc", "value-chain"):
        return ["flow needs form: chevron, stage-gate, funnel, sipoc, or value-chain"]
    if form == "sipoc":
        rows = block.get("rows")
        req_cols = ("supplier", "input", "process", "output", "customer")
        # A row marked `gap` may leave a cell blank; the cell shows "not yet clarified".
        # It still fills at least one cell (round 2 CN4).
        if not isinstance(rows, list) or not rows or any(
            not isinstance(r, dict)
            or (not r.get("gap") and any(_blank(r.get(k)) for k in req_cols))
            or all(_blank(r.get(k)) for k in req_cols)
            for r in rows
        ):
            out.append("sipoc flow needs rows with supplier, input, process, output and customer")
        return out
    if form == "value-chain":
        sup, pri = block.get("support"), block.get("primary")
        if not _labelled(sup):
            out.append("value-chain flow needs at least 1 labelled support item")
        if not isinstance(pri, list) or len(pri) < 2 or any(
            not isinstance(p, dict) or _blank(p.get("label")) for p in pri
        ):
            out.append("value-chain flow needs at least 2 labelled primary items")
        return out
    stages = block.get("stages")
    if not isinstance(stages, list) or len(stages) < 2 or any(
        not isinstance(st, dict) or _blank(st.get("label")) for st in stages
    ):
        return [f"{form} flow needs at least 2 labelled stages"]
    if form == "stage-gate":
        gates = [st.get("gate") for st in stages if isinstance(st.get("gate"), dict)]
        if not gates or not any(not _blank(g.get("condition")) for g in gates):
            out.append("stage-gate flow needs at least 1 gate with a non-blank condition")
    elif form == "funnel":
        if any(_blank(st.get("ref")) for st in stages):
            out.append("funnel flow needs ref on every stage")
    return out


def _wave2_radar_problems(block):
    out = []
    if _blank(block.get("source")):
        out.append("radar needs source")
    axes = block.get("axes")
    if not isinstance(axes, list) or not (4 <= len(axes) <= 7) or any(
        not isinstance(a, dict) or _blank(a.get("label")) for a in axes
    ):
        out.append("radar needs 4 to 7 labelled axes")
    series = block.get("series")
    if not isinstance(series, list) or not (1 <= len(series) <= 3):
        out.append("radar needs 1 to 3 series")
    elif isinstance(axes, list):
        for sr in series:
            if not isinstance(sr, dict) or _blank(sr.get("label")) or not _id_list(sr.get("refs"), len(axes)):
                out.append("radar series needs label and one ref per axis")
                break
    return out


def _wave2_pillars_problems(block):
    items = block.get("items")
    if not isinstance(items, list) or not (3 <= len(items) <= 6) or any(
        not isinstance(it, dict) or _blank(it.get("label")) for it in items
    ):
        return ["pillars needs 3 to 6 labelled items"]
    return []


def _wave2_hub_problems(block):
    out = []
    core = block.get("core")
    if not isinstance(core, dict) or _blank(core.get("label")):
        out.append("hub needs core.label")
    nodes = block.get("nodes")
    if not isinstance(nodes, list) or not (4 <= len(nodes) <= 8) or any(
        not isinstance(n, dict) or _blank(n.get("label")) for n in nodes
    ):
        out.append("hub needs 4 to 8 labelled nodes")
    return out


def _wave2_cause_problems(block):
    out = []
    form = block.get("form")
    if form not in ("whys", "fishbone", "forces"):
        return ["cause needs form: whys, fishbone, or forces"]
    if form == "whys":
        if _blank(block.get("symptom")):
            out.append("whys cause needs symptom")
        steps = block.get("steps")
        if not isinstance(steps, list) or not (2 <= len(steps) <= 5) or any(
            not isinstance(st, dict) or _blank(st.get("text")) for st in steps
        ):
            out.append("whys cause needs 2 to 5 steps with text")
    elif form == "fishbone":
        if _blank(block.get("problem")):
            out.append("fishbone cause needs problem")
        branches = block.get("branches")
        if not isinstance(branches, list) or not (3 <= len(branches) <= 6) or any(
            not isinstance(br, dict) or _blank(br.get("category"))
            or not isinstance(br.get("causes"), list) or not br["causes"]
            or any(
                not (isinstance(c, str) and not _blank(c))
                and not (isinstance(c, dict) and not _blank(c.get("text")))
                for c in br["causes"]
            )
            for br in branches
        ):
            out.append("fishbone cause needs 3 to 6 branches with category and causes")
    elif form == "forces":
        if _blank(block.get("change")):
            out.append("forces cause needs change")
        if not block.get("gap"):
            has_drive = bool(block.get("push") or block.get("pull"))
            has_restrain = bool(block.get("anxiety") or block.get("habit"))
            if not (has_drive and has_restrain):
                out.append("forces cause needs driving and restraining forces")
    return out


def _wave3_canvas_problems(block):
    out = []
    form = block.get("form")
    if form not in ("fit", "buckets", "scorecard"):
        return ["canvas needs form: fit, buckets, or scorecard"]
    if form == "fit":
        for side in ("value_side", "customer_side"):
            sd = block.get(side)
            if not isinstance(sd, dict) or _blank(sd.get("label")) or not isinstance(sd.get("items"), list):
                out.append(f"fit canvas needs {side} with label and items")
    elif form == "buckets":
        cols = block.get("columns")
        if not isinstance(cols, list) or not (3 <= len(cols) <= 4) or any(
            not isinstance(c, dict) or _blank(c.get("label")) for c in cols
        ):
            out.append("buckets canvas needs 3 to 4 labelled columns")
    elif form == "scorecard":
        objs = block.get("objectives")
        if not isinstance(objs, list) or not (2 <= len(objs) <= 6) or any(
            not isinstance(o, dict) or _blank(o.get("title"))
            or not isinstance(o.get("key_results"), list) or not o["key_results"]
            or any(
                # A key result marked `gap` may leave target_ref out until it is known.
                not isinstance(kr, dict) or _blank(kr.get("text"))
                or (_blank(kr.get("target_ref")) and not kr.get("gap"))
                for kr in o["key_results"]
            )
            for o in objs
        ):
            out.append("scorecard canvas needs 2 to 6 objectives with title and key_results (text and target_ref)")
    return out


def _dicts(value):
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


def _geometry_refs(block):
    """Figure ids whose values position a mark in a new visual block (A03)."""
    btype, kind = block.get("type"), block.get("kind")
    ids = []
    if btype == "matrix" and block.get("form") == "scatter":
        for it in _dicts(block.get("items")):
            ids += [it.get("x_ref"), it.get("y_ref"), it.get("size_ref")]
        for axis in ("x_axis", "y_axis"):
            ax = block.get(axis) if isinstance(block.get(axis), dict) else {}
            ids += [ax.get("min_ref"), ax.get("max_ref")]
        split = block.get("split") if isinstance(block.get("split"), dict) else {}
        ids += [split.get("x_ref"), split.get("y_ref")]
    elif btype == "chart" and kind in ("waterfall", "hbar", "stacked", "range", "slope", "bullet"):
        target = block.get("target") if isinstance(block.get("target"), dict) else {}
        ids.append(target.get("ref"))
        for it in block.get("items") if isinstance(block.get("items"), list) else []:
            if isinstance(it, str):
                ids.append(it)
            elif isinstance(it, dict):
                ids += [it.get(k) for k in ("ref", "low_ref", "base_ref", "high_ref", "from_ref", "to_ref",
                                            "actual_ref", "target_ref", "max_ref")]
                ids += it.get("band_refs") if isinstance(it.get("band_refs"), list) else []
        for cat in _dicts(block.get("categories")):
            ids += cat.get("refs") if isinstance(cat.get("refs"), list) else []
    elif btype == "radar":
        ids.append(block.get("max_ref"))
        for sr in _dicts(block.get("series")):
            ids += sr.get("refs") if isinstance(sr.get("refs"), list) else []
    elif btype == "flow" and block.get("form") == "funnel":
        ids += [st.get("ref") for st in _dicts(block.get("stages"))]
    return [i for i in ids if isinstance(i, str) and i]


def _number(figure):
    value = figure.get("value") if isinstance(figure, dict) else None
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) else None


def _figure_problems(block, figures):
    """Rules on a new block that need the figure values (A03, B02, B04, B06, B07)."""
    out = []
    def num(fid):
        return _number(figures.get(fid)) if isinstance(fid, str) else None
    for fid in dict.fromkeys(_geometry_refs(block)):
        if fid in figures and num(fid) is None:
            out.append(f"figure {fid} positions a mark, so its value must be a number")
    btype, kind = block.get("type"), block.get("kind")
    if btype == "controls":
        for it in _dicts(block.get("items")):
            fid = it.get("threshold_ref")
            if isinstance(fid, str) and fid in figures and (num(fid) is None or figures[fid].get("unit") != "%"
                                   or not 0 <= num(fid) <= 100):
                out.append(f"controls threshold {fid} must be a % figure from 0 to 100 (drawn per 100)")
    if btype == "chart" and kind == "range":
        for it in _dicts(block.get("items")):
            low, high = num(it.get("low_ref")), num(it.get("high_ref"))
            if low is not None and high is not None and low > high:
                out.append(f"range chart item {it.get('label')!r} has low_ref above high_ref")
    elif btype == "chart" and kind == "bullet":
        for it in _dicts(block.get("items")):
            bands = [num(b) for b in it.get("band_refs") or []] if _id_list(it.get("band_refs"), 3) else []
            if len(bands) == 3 and None not in bands and not bands[0] < bands[1] < bands[2]:
                out.append(f"bullet chart item {it.get('label')!r} needs band_refs in ascending order")
    elif btype == "chart" and kind == "stacked" and block.get("mode") == "percent":
        if any(num(fid) is not None and num(fid) < 0
               for cat in _dicts(block.get("categories")) for fid in cat.get("refs") or []):
            out.append("percent stacked chart cannot show a negative figure; use mode absolute")
    elif btype == "radar" and isinstance(block.get("max_ref"), str):
        top = num(block["max_ref"])
        if top is not None and top <= 0:
            out.append("radar max_ref must be a positive number")
    return out


def _inline_gaps(node):
    """Values of `gap` markers on entries inside a block (True or a field name)."""
    stack = [node]
    while stack:
        cur = stack.pop()
        if isinstance(cur, dict):
            if cur.get("type") != "gap" and cur.get("gap") not in (None, False, ""):
                yield cur["gap"]
            stack.extend(cur.values())
        elif isinstance(cur, list):
            stack.extend(cur)


_RESERVED_KEYS = ("__proto__", "constructor", "prototype")


def _reserved_key_problems(node):
    """Keys the renderer skips (they would reach an object's prototype)."""
    found, stack = set(), [node]
    while stack:
        cur = stack.pop()
        if isinstance(cur, dict):
            found.update(k for k in cur if k in _RESERVED_KEYS)
            stack.extend(cur.values())
        elif isinstance(cur, list):
            stack.extend(cur)
    return [f"uses reserved key {k!r}" for k in sorted(found)]


def _depth_exceeds(node, limit):
    """True when `node` nests deeper than `limit` lists and objects (iterative)."""
    stack = [(node, 1)]
    while stack:
        cur, depth = stack.pop()
        if isinstance(cur, (dict, list)):
            if depth > limit:
                return True
            stack.extend((v, depth + 1) for v in (cur.values() if isinstance(cur, dict) else cur))
    return False


def _walk(node, path=""):
    yield path, node
    if isinstance(node, dict):
        for key, value in node.items():
            yield from _walk(value, f"{path}.{key}" if path else key)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            yield from _walk(value, f"{path}[{i}]")


# Block fields the tech view ignores, so a tech copy may differ in them: the board
# slot, the link fields, and `estimate_label` (compared as "shown or not" on the
# block or its slide/section).
_MIRROR_IGNORED = ("place", "estimate_label", "id", "mirror_of")
_BRIEF_LIMIT = 160


def _mirror_shape(block):
    """type, kind and form: a copy keeps all three."""
    return tuple(v if isinstance(v, str) else None for v in (
        block.get("type"), block.get("kind"), block.get("form")))


def _mirror_title(block):
    title = block.get("title")
    return None if _blank(title) else title.strip()


def _preview(value, budget):
    """A copy of `value` holding at most `budget[0]` nodes in reading order and
    strings cut past the preview length; each node prints as at least one
    character, so the cut parts lie beyond what _brief shows."""
    budget[0] -= 1
    if isinstance(value, str):
        return value[:_BRIEF_LIMIT + 1]
    if isinstance(value, list):
        out = []
        for item in value:
            if budget[0] <= 0:
                break
            out.append(_preview(item, budget))
        return out
    if isinstance(value, dict):
        out = {}
        for key, item in value.items():
            if budget[0] <= 0:
                break
            out[key[:_BRIEF_LIMIT + 1] if isinstance(key, str) else key] = _preview(item, budget)
        return out
    return value


def _brief(value):
    """JSON preview of at most 160 characters; serialises only what it shows."""
    if value is _MISSING:
        return "nothing"
    text = json.dumps(_preview(value, [_BRIEF_LIMIT + 1]), ensure_ascii=False)
    return text if len(text) <= _BRIEF_LIMIT else text[:_BRIEF_LIMIT - 3] + "..."


def _same(a, b):
    """Deep equality that tells 1 from 1.0 and True (iterative, bounded by the list cap)."""
    return _first_difference(a, b) is None


def _pairs(b, t, path):
    """Child pairs of two dicts in reading order (the board's keys, then the
    tech copy's extra keys), produced lazily so a walk that stops early does
    not pay for the rest of a wide object."""
    top = path == ""
    for k in b:
        if not (top and k in _MIRROR_IGNORED):
            yield b[k], t.get(k, _MISSING), f"{path}.{k}" if path else k
    for k in t:
        if k not in b and not (top and k in _MIRROR_IGNORED):
            yield _MISSING, t[k], f"{path}.{k}" if path else k


def _entries(b, t, path, n):
    """The first n entry pairs of two lists, lazily."""
    for i in range(n):
        yield b[i], t[i], f"{path}[{i}]"


def _first_difference(board, tech):
    """The first difference between a board block and its tech copy, in reading
    order, or None. Lists are compared up to MAX_BLOCK_ITEMS entries (the
    templates draw no more); check_data has already bounded the depth. The walk
    stops at the first difference, so it costs at most about the size of the
    tech copy."""
    stack = [iter([(board, tech, "")])]
    while stack:
        nxt = next(stack[-1], None)
        if nxt is None:
            stack.pop()
            continue
        b, t, path = nxt
        if isinstance(b, dict) and isinstance(t, dict):
            stack.append(_pairs(b, t, path))
        elif isinstance(b, list) and isinstance(t, list):
            nb, nt = min(len(b), MAX_BLOCK_ITEMS), min(len(t), MAX_BLOCK_ITEMS)
            if nb != nt:
                i = next((i for i in range(min(nb, nt)) if not _same(b[i], t[i])), min(nb, nt))
                return (f"{path} has {len(b)} entries on the board and {len(t)} in the tech copy; "
                        f"first difference at {path}[{i}]: board {_brief(b[i] if i < nb else _MISSING)}, "
                        f"tech {_brief(t[i] if i < nt else _MISSING)}")
            stack.append(_entries(b, t, path, nb))
        elif (b is _MISSING or t is _MISSING or isinstance(b, (dict, list)) or isinstance(t, (dict, list))
              or type(b) is not type(t) or (b != t and not (b != b and t != t))):  # NaN equals NaN
            return f"differs at {path or 'the block'}: board {_brief(b)}, tech {_brief(t)}"
    return None


_BOARD_LABEL_MISSING = "the board shows the estimate label and the tech copy does not"
_TECH_LABEL_EXTRA = "the tech copy shows the estimate label and the board does not"


def _shape_text(shape):
    return "/".join(v if v is not None else "-" for v in shape)


def _tech_mirror_problems(slides, sections, figures):
    """bad-mirror and tech-mirror-mismatch (core/export-guidelines.md §3).

    A board block may carry an `id`, unique across the board; a tech block that
    copies it carries `mirror_of` naming that id and must be a whole copy of it.
    Only these explicit pairs are compared; an unlinked tech block is never a
    copy, whatever its title or figures. Each tech block is compared with one
    board block at most, so the check runs in linear time."""
    def board_labelled(block, slide):
        # A slide-wide label counts for a block only when the block shows an estimate.
        return _has_estimate_label(block) or (_has_estimate_label(slide) and any(
            fid in figures and _is_estimate(figures[fid]) for fid, _ in _refs_in(block)))

    out, by_id = [], {}
    for slide in slides:
        for j, block in enumerate(_blocks_of(slide)):
            if not isinstance(block, dict):
                continue
            where = f"slide {str(slide.get('n')).lower()} block {j + 1}"
            if "mirror_of" in block:
                out.append(f"bad-mirror: {where} has mirror_of; only a tech block names the board block it copies")
            if "id" not in block:
                continue
            bid = block["id"]
            if not isinstance(bid, str) or not bid.strip():
                out.append(f"bad-mirror: {where} id must be a non-empty string")
            elif bid in by_id:
                out.append(f"bad-mirror: {where} repeats id {_brief(bid)} of {by_id[bid][0]}")
            else:
                by_id[bid] = (where, block, board_labelled(block, slide))

    for section in sections:
        for j, block in enumerate(_blocks_of(section)):
            if not isinstance(block, dict) or "mirror_of" not in block:
                continue
            where = f"section {section.get('id')} block {j + 1}"
            target = block["mirror_of"]
            if not isinstance(target, str) or not target.strip():
                out.append(f"bad-mirror: {where} mirror_of must be a non-empty string")
                continue
            if target not in by_id:
                out.append(f"bad-mirror: {where} mirror_of {_brief(target)} names no board block id")
                continue
            board_where, board, labelled_on_board = by_id[target]
            if _mirror_shape(board) != _mirror_shape(block):
                out.append(f"bad-mirror: {where} mirrors {board_where} but its type, kind or form differs: "
                           f"board {_shape_text(_mirror_shape(board))}, tech {_shape_text(_mirror_shape(block))}")
                continue
            # The label counts on the block or its section; a section-wide label
            # may cover other blocks, so only the tech block's own label can be "extra".
            own = _has_estimate_label(block)
            labelled = own or _has_estimate_label(section)
            diff = _first_difference(board, block)
            if diff is None and labelled_on_board and not labelled:
                diff = _BOARD_LABEL_MISSING
            elif diff is None and own and not labelled_on_board:
                diff = _TECH_LABEL_EXTRA
            if diff is None:
                continue  # equal, or different only past the list cap, which is never drawn
            btitle = _mirror_title(board)
            named = f" ({_brief(btitle)})" if btitle is not None else ""
            out.append(f"tech-mirror-mismatch: {where} copies {board_where}{named} but {diff}")
    return out


def _is_estimate(figure):
    return figure.get("estimate") is True


def _has_estimate_label(element):
    label = element.get("estimate_label")
    return isinstance(label, str) and label.strip().lower() == ESTIMATE_LABEL


def _records_no_action(decisions_md, decision, version):
    """Whether decisions.md records `actions: none` for the closing's decision on `version`, the export version of the
    board-outcome the packager selected (board.closing.export_version): the latest entry for that version (a correction
    included) must carry the decision's text and `actions: none`. True when no record is available (`decisions_md`
    None: data.json checked by itself); an idea folder without decisions.md passes ""."""
    if decisions_md is None:
        return True

    def field(entry, name):
        m = re.search(rf"^-[ \t]*{name}:[ \t]*(.*?)[ \t]*$", entry, re.M)
        return m.group(1) if m else ""

    latest = [e for e in re.split(r"^##[ \t]", decisions_md, flags=re.M)
              if re.search(r"^-[ \t]*type:[ \t]*board-outcome[ \t]*$", e, re.M)
              and field(e, "export_version") == version]
    return (bool(latest) and field(latest[-1], "text") == str(decision).strip()
            and field(latest[-1], "actions") == "none")


def _records_tech_review(decisions_md):
    """Whether decisions.md holds a decision entry, its `## D-nnn` heading with a `type: tech-review` line, a date and
    a text under it (core/outcomes/tech-review.md step 3); a type line under any other heading is no record."""
    lines = (r"type:[ \t]*tech-review[ \t]*$", r"date:[ \t]*\d{4}-\d{2}-\d{2}\b", r"text:[ \t]*\S")
    return any(re.match(r"D-\d{3}\b", e) and all(re.search(r"^-[ \t]*" + line, e, re.M) for line in lines)
               for e in re.split(r"^##[ \t]", decisions_md, flags=re.M)[1:])


def _drawn_text(node, path=""):
    """(path, string) for each string a board page draws as text: no ref field, id or trace list."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key not in _UNDRAWN_KEYS and key not in _REF_LIST_KEYS and not _REF_KEY.match(key):
                yield from _drawn_text(value, f"{path}.{key}" if path else key)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            yield from _drawn_text(value, f"{path}[{i}]")
    elif isinstance(node, str):
        yield path, node


def record_id_problems(board, citations=True):
    """record-id-on-slide (spec 011 FR-019): a record id in the text of slides 1 to 9 or the closing page, outside a
    figure token. The appendix and the sources page may show ids. With `citations` False (data an earlier version
    wrote, with no idea.kind, checked as it is), a block's `source` line may cite ids: the pack command drops them."""
    places = [(f"slide {s.get('n')}", s) for s in _dicts(board.get("slides"))
              if str(s.get("n")).lower() not in ("appendix", "10")]
    if isinstance(board.get("closing"), dict):
        places.append(("board.closing", board["closing"]))
    out = []
    for where, element in places:
        shown = [(f"{path}.id", node["id"]) for path, node in _walk(element)
                 if isinstance(node, dict) and node.get("type") in ("list", "questions")
                 for path, node in ((f"{path}.items[{i}]", it) for i, it in enumerate(_dicts(node.get("items"))))
                 if isinstance(node.get("id"), str)]
        for path, text in list(_drawn_text({k: v for k, v in element.items() if k != "n"})) + shown:
            if not citations and path.endswith(".source"):
                continue
            for found in dict.fromkeys(_RECORD_ID.findall(_FIG_TOKEN.sub("", text))):
                out.append(f"record-id-on-slide: {where} {path} shows {found}; say it in words, the appendix and "
                           "the sources page carry the ids")
    return out


def _role(value):
    """A board.order or left_out entry as a role: "1" to "9", "appendix", or None."""
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        return None
    value = str(value)
    return value if value in SLIDES else None


def idea_kind(data):
    """`idea.kind`; missing reads as build."""
    idea = data.get("idea") if isinstance(data, dict) and isinstance(data.get("idea"), dict) else {}
    return idea.get("kind", "build")


def left_out_roles(board):
    """The roles `board.left_out` names, valid or not checked here."""
    return {_role(e.get("n")) for e in _dicts(board.get("left_out"))} - {None}


def deck_problems(data, slides):
    """bad-kind, bad-period and bad-order (spec 011, contracts/review-deck.md; spec 014, data-model.md). Returns
    (problems, required), where `required` lists the slides the deck shows, in order."""
    idea = data.get("idea") if isinstance(data.get("idea"), dict) else {}
    board = data.get("board") if isinstance(data.get("board"), dict) else {}
    out = []
    kind = idea.get("kind", "build")
    if kind not in KINDS:
        out.append(f"bad-kind: idea.kind {kind!r} is neither build nor review")
    if kind != "review":
        if "period" in idea:
            out.append("bad-period: idea.period belongs to a review; a build idea has none")
    elif not isinstance(idea.get("period"), dict):
        out.append("bad-period: a review needs idea.period {from, to, real_until}")
    else:
        period, months = idea["period"], {}
        for key in ("from", "to"):
            if isinstance(period.get(key), str) and _MONTH.fullmatch(period[key]):
                months[key] = period[key]
            else:
                out.append(f"bad-period: idea.period.{key} must be a month, YYYY-MM")
        if not _valid_date(period.get("real_until")):
            out.append("bad-period: idea.period.real_until must be a date, YYYY-MM-DD")
        if len(months) == 2 and months["from"] > months["to"]:
            out.append("bad-period: idea.period.from comes after idea.period.to")
    kept = KEPT["review" if kind == "review" else "build"]
    order = board.get("order", SLIDES)
    if not isinstance(order, list):
        out.append("bad-order: board.order must be a list of roles ending with appendix")
        order = []
    shown = []
    for i, entry in enumerate(order):
        role = _role(entry)
        if role is None:
            out.append(f"bad-order: board.order[{i}] {entry!r} is not a role (1 to 9 or appendix)")
        elif role in shown:
            out.append(f"bad-order: board.order repeats role {role}")
        else:
            shown.append(role)
    if not order or _role(order[-1]) != "appendix":
        out.append("bad-order: board.order must end with appendix")
    if kind != "review" and order and _role(order[0]) != "1":
        out.append("bad-order: board.order must start with 1, the decision asked for")
    left = board.get("left_out", [])
    if not isinstance(left, list):
        out.append("bad-order: board.left_out must be a list of {n, reason}")
        left = []
    gone = []
    for i, entry in enumerate(left):
        role = _role(entry.get("n")) if isinstance(entry, dict) else None
        if role is None:
            out.append(f"bad-order: board.left_out[{i}] must be {{n, reason}} with n from 1 to 9")
            continue
        if role in kept:
            out.append(f"bad-order: board.left_out[{i}] leaves out {role}, which "
                       f"every {'review' if kind == 'review' else 'deck'} shows")
        elif role in gone:
            out.append(f"bad-order: board.left_out repeats role {role}")
        elif role in shown:
            out.append(f"bad-order: role {role} is both shown and left out")
        if _blank(entry.get("reason")):
            out.append(f"bad-order: board.left_out[{i}] has no reason")
        gone.append(role)
    for role in SLIDES:
        if role not in shown and role not in gone:
            out.append(f"bad-order: role {role} is neither shown nor left out with a reason")
    for slide in slides:
        n = str(slide.get("n")).lower()
        if n in gone and n not in shown:
            out.append(f"bad-order: slide {n} is present, but board.left_out leaves role {n} out")
    return out, shown


def question_problems(board, shown, approver_ids=None, open_ids=None):
    """unanswered-question (spec 011 FR-016): each `board.questions` entry leads to a slide the deck shows with
    content, not only a gap, or to an open question the appendix lists with its owner (and on file, when `open_ids`
    is given); each approver question in `approver_ids` is listed."""
    slides = _dicts(board.get("slides"))
    present = {str(s.get("n")).lower() for s in slides}
    owned = {q["id"].strip() for s in slides if str(s.get("n")).lower() == "appendix" for _, node in _walk(s)
             if isinstance(node, dict) and node.get("type") == "questions" for q in _dicts(node.get("items"))
             if isinstance(q.get("id"), str) and not _blank(q.get("text")) and not _blank(q.get("owner"))}
    questions = board.get("questions", [])
    if not isinstance(questions, list):
        return ["unanswered-question: board.questions must be a list"]
    out, listed = [], set()
    for i, q in enumerate(questions):
        if not isinstance(q, dict) or _blank(q.get("id")) or _blank(q.get("text")):
            out.append(f"unanswered-question: board.questions[{i}] needs an id and a text")
            continue
        qid = q["id"].strip()
        listed.add(qid)
        if ("slide" in q) == ("open_question" in q):
            out.append(f"unanswered-question: {qid} needs either a slide or an open_question")
        elif "slide" in q:
            if _role(q["slide"]) not in shown:
                out.append(f"unanswered-question: {qid} leads to slide {q['slide']}, which the deck does not show")
            elif _role(q["slide"]) not in present:
                out.append(f"unanswered-question: {qid} leads to slide {q['slide']}, which holds only a gap; leave it "
                           "to an open question the appendix lists with its owner")
        else:
            oq = q["open_question"]
            if not isinstance(oq, str) or not _OPEN_QUESTION.fullmatch(oq.strip()):
                out.append(f"unanswered-question: {qid} open_question must name a Q-nnn record")
            elif open_ids is not None and oq.strip() not in open_ids:
                out.append(f"unanswered-question: {qid} leads to {oq.strip()}, which open-questions.md does not hold")
            elif oq.strip() not in owned:
                out.append(f"unanswered-question: {qid} leads to {oq.strip()}, which the appendix does not list with "
                           "its owner")
    for aq in sorted((approver_ids or set()) - listed, key=lambda a: int(a[3:])):
        out.append(f"unanswered-question: {aq} is recorded in spec.md but not in board.questions")
    return out


def check_data(data, spec_text=None, links_md=None, *, record_ids=None, new_export=False, decisions_md=None,
               open_question_ids=None, traced=None):
    """Return the list of problems in a parsed data.json (empty when valid).

    `spec_text` (the idea's spec.md) enables the spec id lookup; `links_md`
    (the text of exports/links.md) enables the links comparison. Pass
    `record_ids` (possibly empty) when checking an idea folder, and
    `traced`, what `method_records` returns, to trace methods by record.
    """
    problems = []
    add = problems.append
    if not isinstance(data, dict):
        return ["bad-structure: data.json must be a JSON object"]
    if _depth_exceeds(data, MAX_DEPTH):
        return [f"bad-structure: data.json nests deeper than {MAX_DEPTH} levels"]
    for key in TOP_KEYS:
        if key not in data:
            add(f"bad-structure: missing top-level key {key}")
    clarification_dates = _clarification_dates(spec_text or "")
    if spec_text is not None or record_ids is not None:
        weighed_refs = clarification_dates.keys() | (record_ids or set())
    else:
        weighed_refs = None
    problems.extend(check_framework_trace(
        data, clarification_dates, traced=traced,
        new_export=new_export, require_trace=weighed_refs is not None and data.get("framework_trace") is True))
    problems.extend(_check_weighed(data, weighed_refs, clarification_dates))
    idea = data.get("idea") if isinstance(data.get("idea"), dict) else {}
    for key in IDEA_KEYS:
        if key not in idea:
            add(f"bad-structure: missing idea.{key}")
    status = idea.get("estimate_status")
    has_tech = "tech" in data
    if "estimate_status" in idea and has_tech and status not in STATUSES:
        add(f"bad-estimate-status: {status!r} is not one of {', '.join(STATUSES)} (the package has a tech document)")
    elif "estimate_status" in idea and not has_tech and status != NO_TECH_STATUS:
        add(f"bad-estimate-status: {status!r} must be {NO_TECH_STATUS} when the package has no tech document")
    if status == "tech-reviewed" and has_tech and decisions_md is not None and not _records_tech_review(decisions_md):
        add("false-review: idea.estimate_status is tech-reviewed, but decisions.md records no tech-review decision")
    not_reviewed = status == "not-tech-reviewed"

    gaps = _gap_refs(data)
    gap_fields = {g if isinstance(g, str) else g.get("field") for g in data.get("gaps") or []
                  if isinstance(g, (str, dict))}
    board =data.get("board") if isinstance(data.get("board"), dict) else {}
    tech = data.get("tech") if isinstance(data.get("tech"), dict) else {}
    slides = [s for s in board.get("slides") or [] if isinstance(s, dict)]
    sections = [s for s in tech.get("sections") or [] if isinstance(s, dict)]

    # Figures table: required fields, duplicates.
    figures = {}
    for i, fig in enumerate(data.get("numbers") or []):
        if not isinstance(fig, dict) or _blank(fig.get("id")):
            add(f"bad-figure: numbers[{i}] has no id")
            continue
        fid = fig["id"]
        if fid in figures:
            if figures[fid].get("value") != fig.get("value"):
                add(f"figure-mismatch: {fid} is defined twice with different values "
                    f"({figures[fid].get('value')!r} and {fig.get('value')!r})")
            else:
                add(f"figure-duplicate: {fid} is defined twice in numbers")
            continue
        figures[fid] = fig
        if "value" not in fig or fig["value"] is None or fig["value"] == "":
            add(f"figure-incomplete: {fid} has no value")
        for field in ("source", "period"):
            if _blank(fig.get(field)):
                add(f"figure-incomplete: {fid} has no {field}")
        if fig.get("label") not in LABELS:
            add(f"figure-incomplete: {fid} label must be one of {', '.join(LABELS)}, "
                f"not {fig.get('label')!r}")
        if fig.get("label") == "projected" and _blank(fig.get("basis")):
            add(f"bad-projection: {fid} is projected and needs a basis")
        elif fig.get("label") != "projected" and "basis" in fig:
            add(f"bad-projection: {fid} has a basis but is not projected")
        # Optional fields (spec 009 data-model): a name of at most 40 characters, a publication, and a
        # locator only beside its publication.
        if "name" in fig and (not isinstance(fig["name"], str) or _blank(fig["name"]) or len(fig["name"]) > 40):
            add(f"bad-field: {fid} name must be a string of at most 40 characters")
        for field in ("publication", "locator"):
            if field in fig and (not isinstance(fig[field], str) or _blank(fig[field])):
                add(f"bad-field: {fid} {field} must be a non-empty string")
        if not _blank(fig.get("locator")) and _blank(fig.get("publication")):
            add(f"bad-field: {fid} has a locator without a publication")

    # Closing page (spec 009 D1): optional; when present, a decision and actions with what, owner and when.
    if "closing" in board:
        closing = board.get("closing")
        if not isinstance(closing, dict) or _blank(closing.get("decision")):
            add("bad-closing: board.closing needs a decision; drop closing until the board has decided")
        else:
            actions = closing.get("actions")
            if not isinstance(actions, list):
                add("bad-closing: board.closing.actions must be a list (empty only when the decision needs no action)")
            elif not actions and _blank(closing.get("export_version")):
                add("bad-closing: board.closing.actions is empty, so board.closing.export_version must name the "
                    "export version of the board-outcome it shows")
            elif not actions and not _records_no_action(decisions_md, closing["decision"], closing["export_version"]):
                add("bad-closing: board.closing.actions is empty, but the latest board-outcome in decisions.md "
                    "for board.closing.export_version does not record this decision with actions: none")
            else:
                for i, act in enumerate(actions):
                    if not isinstance(act, dict) or _blank(act.get("what")):
                        add(f"bad-closing: board.closing.actions[{i}] has no what")
                    elif not isinstance(act.get("owner", ""), str) or not isinstance(act.get("when", ""), str):
                        add(f"bad-closing: board.closing.actions[{i}] owner and when are strings")
                    elif not _blank(act.get("when")) and not _valid_date(act["when"]):
                        add(f"bad-closing: board.closing.actions[{i}] when must be YYYY-MM-DD")
            # The closing page shows the decision's and the actions' figure tokens like any slide text.
            for fid in sorted({f for f, _ in _refs_in(closing)}):
                if fid not in figures:
                    add(f"unknown-figure: board.closing references {fid}, which is not in numbers")

    # Kind, period and order (specs 011, 014); a deck requires only the slides it shows.
    deck, required = deck_problems(data, slides)
    problems.extend(deck)
    approver_ids = (set(_APPROVER_QUESTION.findall(_COMMENT.sub("", spec_text)))
                    if spec_text is not None else None)
    problems.extend(question_problems(board, required, approver_ids, open_question_ids))
    for n in sorted(left_out_roles(board) - set(required)):
        if f"slide:{n}" in gaps:
            add(f"bad-order: gaps name slide {n}, which board.left_out leaves out; drop that gap")

    # Required slides and sections: present or listed in gaps.
    seen_slides = {str(s.get("n")).lower(): s for s in slides}
    for n in required:
        if n not in seen_slides and f"slide:{n}" not in gaps:
            add(f"missing-slide: slide {n} is neither present nor listed in gaps")
    seen_sections = {s.get("id"): s for s in sections}
    for sid in TECH_SECTIONS if has_tech else ():
        if sid not in seen_sections and f"section:{sid}" not in gaps:
            add(f"missing-section: section {sid} is neither present nor listed in gaps")

    spec_ids = set(_SPEC_ID.findall(spec_text)) if spec_text is not None else None

    def check_element(kind, name, element, is_slide):
        where = f"{kind} {name}"
        if is_slide:
            if _blank(element.get("title")):
                add(f"empty-title: {where} has no title")
            message = element.get("message")
            if _blank(message):
                add(f"no-message: {where} has no message")
            elif "messages" in element or "\n" in message.strip():
                add(f"many-messages: {where} carries more than one message")
            if "section" in element and (not isinstance(element["section"], str) or _blank(element["section"])
                                         or len(element["section"]) > 24):
                add(f"bad-field: {where} section must be a string of at most 24 characters")
        elif _blank(element.get("heading")):
            add(f"empty-title: {where} has no heading")
        sources = element.get("source_fields")
        if not isinstance(sources, list) or not [s for s in sources if not _blank(s)]:
            add(f"untraceable: {where} has no source_fields")
        elif spec_ids is not None:
            for src in sources:
                for cited in _SPEC_ID.findall(str(src)):
                    if cited not in spec_ids:
                        add(f"untraceable: {where} cites {cited}, which spec.md does not define")
        # Slides and tech sections both name their frameworks.
        frameworks = element.get("frameworks")
        if frameworks is not None and (
            not isinstance(frameworks, list)
            or any(_blank(f.get("name") if isinstance(f, dict) else f) for f in frameworks)
        ):
            add(f"unnamed-framework: {where} lists a framework without a name")
        blocks = _blocks_of(element)
        for j, block in enumerate(blocks):
            if not isinstance(block, dict):
                continue
            bwhere = f"{where} block {j + 1}"
            btype = block.get("type")
            if btype == "chart" and _blank(block.get("source")):
                add(f"unsourced-chart: {bwhere} is a chart without a source")
            if btype == "chart" and _blank(block.get("period")):
                add(f"chart-no-period: {bwhere} is a chart without a period")
            for problem in _block_problems(block) + _figure_problems(block, figures) + _reserved_key_problems(block):
                add(f"bad-block: {bwhere} {problem}")
            for problem in _option_problems(block) if new_export else []:
                add(f"bad-block: {bwhere} {problem}")
            # An inline gap marker shows "not yet clarified" in place; gaps[] lists it
            # (by its field name, or as a gap of this slide or section).
            scope = f"slide:{name}" if is_slide else f"section:{name}"
            for marker in dict.fromkeys(m if isinstance(m, str) else True for m in _inline_gaps(block)):
                if marker is True and scope not in gaps:
                    add(f"unlisted-gap: {bwhere} marks a gap that gaps[] does not list for this {kind}")
                elif isinstance(marker, str) and marker not in gap_fields:
                    add(f"unlisted-gap: {bwhere} marks gap {marker!r}, which gaps[] does not list")
            if (btype == "framework" or "framework" in block) and _blank(
                block.get("name") if btype == "framework" else block.get("framework")
            ):
                add(f"unnamed-framework: {bwhere} applies a framework without naming it")
        # Figure references and estimate labels.
        units = [(where, element, element)] + [
            (f"{where} block {j + 1}", b, element) for j, b in enumerate(blocks) if isinstance(b, dict)
        ]
        for uwhere, unit, parent in units:
            own = _own_refs(unit)
            for fid in sorted(own):
                if fid not in figures:
                    add(f"unknown-figure: {uwhere} references {fid}, which is not in numbers")
            estimates = [f for f in own if f in figures and _is_estimate(figures[f])]
            labelled = _has_estimate_label(unit) or _has_estimate_label(parent)
            if estimates and not_reviewed and not labelled:
                add(f"missing-estimate-label: {uwhere} shows estimate {', '.join(sorted(estimates))} "
                    f'without the "{ESTIMATE_LABEL}" label')
        # Repeated values must match the table.
        for fid, value in _refs_in_with_values(element):
            if fid in figures and value is not _MISSING and figures[fid].get("value") != value:
                add(f"figure-mismatch: {where} shows {fid} as {value!r}, numbers says "
                    f"{figures[fid].get('value')!r}")
        if status == "tech-reviewed" or not has_tech:
            for _, node in _walk(element):
                if isinstance(node, dict) and _has_estimate_label(node):
                    add(f'stale-estimate-label: {where} still carries "{ESTIMATE_LABEL}" '
                        + ("although estimates are tech-reviewed" if has_tech
                           else "although the package has no tech document"))
                    break

    for slide in slides:
        check_element("slide", str(slide.get("n")).lower(), slide, True)
    for section in sections:
        check_element("section", section.get("id"), section, False)
    problems.extend(_tech_mirror_problems(slides, sections, figures))
    problems.extend(record_id_problems(board, new_export or "kind" in idea))
    problems.extend(board_framework_problems(board))

    # Public sharing flags anywhere in the data.
    for path, node in _walk(data):
        if not isinstance(node, dict):
            continue
        for key, value in node.items():
            lowered = key.lower()
            if lowered in _PUBLIC_FLAGS and value not in (False, None, "", 0, "false"):
                add(f"public-sharing: {path or 'root'}.{key} is set; outputs are never public")
            elif lowered in _SHARING_KEYS and (value is True or (
                    isinstance(value, str) and value.strip().lower() in _PUBLIC_VALUES)):
                add(f"public-sharing: {path or 'root'}.{key} is {value!r}; outputs stay private")

    # A new export's links follow the stored-address policy; the renderers leave any other address out.
    if new_export:
        problems.extend(link_problems(data))
        for part in ("board", "tech"):
            problems.extend(_repeated_unit_problems(data.get(part), figures, part))

    # Without the document no tech link is current (spec 011 FR-025b).
    links = data.get("links") if isinstance(data.get("links"), dict) else {}
    for key in ("tech_artifact", "docs") if not has_tech else ():
        if isinstance(links.get(key), str) and links[key].strip():
            add(f"links-mismatch: links.{key} holds an address, but the package has no tech document; set it to null")

    # links.md matches links.
    if links_md is not None:
        links = data.get("links") if isinstance(data.get("links"), dict) else {}
        wanted = {v.strip() for v in links.values() if isinstance(v, str) and v.strip()}
        found = {u.rstrip(".,;") for u in _URL.findall(links_md)}
        for url in sorted(wanted - found):
            add(f"links-mismatch: {url} is in data.json links but not in links.md")
        for url in sorted(found - wanted):
            add(f"links-mismatch: {url} is in links.md but not in data.json links")
    return problems


def _refs_in_with_values(node):
    """(figure_id, value) pairs where an items entry repeats a value."""
    if isinstance(node, dict):
        for fid, value in _item_refs(node):
            if value is not _MISSING:
                yield fid, value
        for value in node.values():
            yield from _refs_in_with_values(value)
    elif isinstance(node, list):
        for item in node:
            yield from _refs_in_with_values(item)


def _slug(text):
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")


def _names_card(entry, card):
    if isinstance(entry, dict):
        if entry.get("id") == card:
            return True
        entry = entry.get("name")
    if not isinstance(entry, str):
        return False
    shown = _slug(entry)
    return _card_ids_by_name().get(shown) == card or (shown + "-").startswith(card + "-")


def check_applied_cards(data, coverage):
    """Problems for applied cards in coverage.md that no output names (SC-004)."""
    problems = []
    categories = coverage.get("categories") if isinstance(coverage, dict) else None
    if not isinstance(categories, dict):
        return problems
    board = data.get("board") if isinstance(data.get("board"), dict) else {}
    tech = data.get("tech") if isinstance(data.get("tech"), dict) else {}
    slides = {str(s.get("n")).lower(): s for s in board.get("slides") or [] if isinstance(s, dict)}
    sections = [s for s in tech.get("sections") or [] if isinstance(s, dict)]
    feeds = REVIEW_CATEGORY_SLIDES if idea_kind(data) == "review" else CATEGORY_SLIDES
    gone = left_out_roles(board)
    for code, category in categories.items():
        cards = category.get("frameworks") if isinstance(category, dict) else None
        for card in cards if isinstance(cards, list) else []:
            if code in feeds and feeds[code] <= gone:
                # Every part the category feeds is left out: its cards are named in the appendix.
                places = [slides.get("appendix")]
                where = "the appendix"
            elif code in feeds:
                places = [slides.get(n) for n in sorted(feeds[code] | {"appendix"})]
                where = "its slide"
            elif "tech" in data:
                places = sections
                where = "a tech section"
            else:
                places = [slides.get("appendix")]
                where = "the appendix"
            named = any(
                _names_card(entry, str(card))
                for place in places if isinstance(place, dict)
                for entry in place.get("frameworks") or []
            )
            if not named:
                problems.append(f"unnamed-applied-card: {card} (category {code}) is applied "
                                f"but not named in frameworks[] of {where}")
    return problems


def _clarification_lines(spec_text):
    return list(_clarification_dates(spec_text))


def _clarification_dates(spec_text):
    """Recorded answers and skips with their latest Clarifications session date."""
    section = re.search(r"^## Clarifications[ \t]*\n([\s\S]*?)(?=^#{1,2}[ \t]|\Z)",
                        spec_text, re.MULTILINE)
    records = {}
    date = None
    for raw in section[1].splitlines() if section else []:
        line = raw.strip()
        if line.startswith("### "):
            session = re.fullmatch(r"### Session (\d{4}-\d{2}-\d{2})", line)
            date = session[1] if session else None
        elif line.startswith("- Skipped: ") or _clarification_answer(line):
            records[line] = date
    return records


def _clarification_answer(line):
    question, marker, answer = line.partition(" → A: ")
    return (question.startswith("- Q: ") and question[5:].strip() and marker
            and _CARD_TAG.sub("", answer).strip())


def answered_cards(clarification_lines):
    return {card for line in clarification_lines if _clarification_answer(line)
            for card in _CARD_TAG.findall(line)}


@lru_cache(maxsize=1)
def _framework_names():
    cards = Path(__file__).resolve().parents[2] / "packs" / "frameworks"
    return {meta["id"]: meta["name"] for path in cards.glob("*.md")
            for meta, _ in [frontmatter.load(path)] if "id" in meta and "name" in meta}


def framework_key(entry):
    """The card id a frameworks[] entry names: its `id`, the card its name names, or its name's slug."""
    if isinstance(entry, dict):
        if not _blank(entry.get("id")):
            return entry["id"].strip()
        entry = entry.get("name")
    if _blank(entry):
        return None
    return _card_ids_by_name().get(_slug(entry)) or _slug(entry)


def board_framework_problems(board):
    """bad-frameworks (spec 011 FR-020): `board.frameworks`, drawn in the appendix, names each framework the slides
    trace in their `frameworks[]`."""
    if "frameworks" not in board:
        return []
    listed = board["frameworks"]
    if not isinstance(listed, list):
        return ["bad-frameworks: board.frameworks must be a list"]
    out = [f"bad-frameworks: board.frameworks[{i}] has no name" for i, e in enumerate(listed)
           if not isinstance(e, dict) or _blank(e.get("name"))]
    keys = {framework_key(e) for e in listed if isinstance(e, dict) and not _blank(e.get("name"))}
    for slide in _dicts(board.get("slides")):
        for entry in slide.get("frameworks") if isinstance(slide.get("frameworks"), list) else ():
            key = framework_key(entry)
            if key and key not in keys:
                keys.add(key)  # reported once
                out.append(f"bad-frameworks: board.frameworks leaves out {key}, which slide {slide.get('n')} names")
    return out


@lru_cache(maxsize=1)
def _card_ids_by_name():
    return {_slug(name): card for card, name in _framework_names().items()}


def _says(text):
    """Whether `text` states something: not blank, and not "not yet clarified"."""
    text = text.strip(" \t:*_").lower()
    return bool(text) and not text.startswith(("chưa làm rõ", "not yet clarified"))


def _record_says(entry):
    """Whether the lines under a record's heading hold its content, not only its date, type or other marks."""
    for line in entry.splitlines()[1:]:
        field = _RECORD_FIELD.match(line)
        if field and field.group(1) not in ("text", "reason", "notes"):
            continue
        if _says(field.group(2) if field else line):
            return True
    return False


def method_records(coverage, spec_text, decisions_md, *other_files):
    """{method id: (records named, those that are evidence)} from every category's `framework_reasons` in coverage.md. A
    record is evidence when spec.md, decisions.md or one of `other_files` (their texts) holds its content; an example in
    a comment and an approver's question are not, and an open question only once it is resolved by a decision that says
    something in decisions.md itself (spec 014 FR-017)."""
    known = {id_ for id_, text in _SPEC_RECORD.findall(_COMMENT.sub("", spec_text or "")) if _says(text)}
    decided, settled_by = set(), {}
    for n, text in enumerate((decisions_md, *other_files)):
        for entry in _RECORD_HEADING.split(_COMMENT.sub("", text or ""))[1:]:
            id_ = _RECORD_ID.match(entry)
            if id_ and entry[0] == "Q":
                resolved = re.search(r"^-[ \t]+status:[ \t]*resolved\b(.*)", entry, re.MULTILINE)
                settled_by[id_.group()] = set(re.findall(r"\bD-\d{3,}\b", resolved[1])) if resolved else set()
            elif id_ and _record_says(entry):
                known.add(id_.group())
                if n == 0:
                    decided.add(id_.group())
    known |= {question for question, decisions in settled_by.items() if decisions & decided}
    categories = coverage.get("categories") if isinstance(coverage, dict) else None
    out = {}
    for category in categories.values() if isinstance(categories, dict) else ():
        reasons = category.get("framework_reasons") if isinstance(category, dict) else None
        for method, reason in reasons.items() if isinstance(reasons, dict) else ():
            named, on_file = out.setdefault(method, (set(), set()))
            named.update(_NAMED_RECORD.findall(str(reason)))
            on_file.update(named & known)
    return out


def check_framework_trace(data, clarification_lines, *, require_trace=True, new_export=False, traced=None):
    """Check the fresh-export marker, displayed card identity and what each named method rests on: a record on file
    in `traced` (from `method_records`), or an answered card tag of an earlier version."""
    if not isinstance(data, dict):
        return ["bad-structure: data.json must be a JSON object"]
    answered = answered_cards(clarification_lines)
    names = _framework_names()
    by_name = _card_ids_by_name()
    canonical = data.get("framework_trace") is True
    problems = []
    if new_export and not canonical:
        problems.append("bad-structure: framework_trace must be true for a new export")
    elif "framework_trace" in data and not canonical:
        problems.append("bad-structure: framework_trace must be true when present")
    require_trace = new_export or require_trace

    def check_entry(entry, where):
        name = entry.get("name") if isinstance(entry, dict) else entry
        if _blank(name):
            return  # the shape check already reports an unnamed framework
        shown = _slug(name)
        named_card = by_name.get(shown)
        supplied = entry.get("id") if isinstance(entry, dict) else None
        card = supplied or named_card or shown
        expected = names.get(card) if isinstance(card, str) else None
        if (canonical and (expected is None or named_card != card)) or (
                supplied and named_card and supplied != named_card):
            problems.append(f"framework-name-mismatch: {where} displays {name!r} for {card!r}"
                            f" (shipped name: {expected!r})")
        if not require_trace or isinstance(card, str) and card in answered:
            return
        named, on_file = (traced or {}).get(card, ((), ())) if isinstance(card, str) else ((), ())
        if not on_file:
            why = f"framework_reasons names {', '.join(sorted(named))}, not a record that states a fact, an answer or an assumption" if named else (
                "no record stands behind it")
            problems.append(f"untraced-framework: {where} names {card!r}, but {why}; under framework_reasons in "
                            f"coverage.md write the records its result rests on, for example {card}: \"D-004, A-002\", "
                            "or leave the method out")

    for view, collection, kind, key in (("board", "slides", "slide", "n"),
                                       ("tech", "sections", "section", "id")):
        group = data.get(view)
        if not isinstance(group, dict):
            continue
        for element in _dicts(group.get(collection)):
            where = f"{kind} {element.get(key)}"
            entries = element.get("frameworks")
            if isinstance(entries, list):
                for entry in entries:
                    check_entry(entry, where)
            for j, block in enumerate(_blocks_of(element), 1):
                if isinstance(block, dict):
                    name = block.get("name") if block.get("type") == "framework" else block.get("framework")
                    check_entry(name, f"{where} block {j}")
    return problems


def _check_weighed(data, refs, clarification_dates):
    weighed = data.get("weighed", [])
    if not isinstance(weighed, list):
        return ["bad-weighed: weighed must be an array"]
    problems = []
    for i, item in enumerate(weighed):
        where = f"weighed[{i}]"
        if not isinstance(item, dict):
            problems.append(f"bad-weighed: {where} must be an object")
            continue
        if item.get("kind") not in _WEIGHED_KINDS:
            problems.append(f"bad-weighed: {where} kind must be one of {', '.join(_WEIGHED_KINDS)}")
        if _blank(item.get("text")):
            problems.append(f"bad-weighed: {where} has no text")
        ref = item.get("ref")
        if _blank(ref):
            problems.append(f"bad-weighed: {where} has no ref")
        elif refs is not None and ref.strip() not in refs:
            problems.append(f"unresolved-weighed-ref: {where} refers to {ref!r}, which is not on file")
    if weighed and not problems:
        problems.extend(_check_weighed_displays(data, weighed, clarification_dates))
    return problems


def _check_weighed_displays(data, weighed, clarification_dates):
    patterns = []
    for item in weighed:
        ref = item["ref"].strip()
        if ref.startswith(("- Q: ", "- Skipped: ")):
            date = clarification_dates.get(ref)
            if ref in clarification_dates and date is None:
                return ["weighed-display: a Clarifications reference has no session date"]
            # A standalone data.json has no spec.md for checking the exact date.
            short = "Clarifications " + (re.escape(date) if date else r"\d{4}-\d{2}-\d{2}")
        else:
            short = re.escape(ref)
        patterns.append(re.compile(re.escape(item["text"]) + r" \(" + short + r"\)"))

    displays = []
    problems = []
    for view, collection, key, target, where in (
        ("board", "slides", "n", "appendix", "slide appendix"),
        ("tech", "sections", "id", "open-questions", "section open-questions"),
    ):
        if view == "tech" and "tech" not in data:
            continue
        group = data.get(view)
        matches = set()
        for element in _dicts(group.get(collection) if isinstance(group, dict) else None):
            if element.get(key) != target:
                continue
            for block in _dicts(_blocks_of(element)):
                items = block.get("items")
                if block.get("type") != "list" or not isinstance(items, list) or len(items) != len(patterns):
                    continue
                texts = tuple(item.get("text") if isinstance(item, dict) else item for item in items)
                if all(isinstance(text, str) and pattern.fullmatch(text)
                       for pattern, text in zip(patterns, texts)):
                    matches.add(texts)
        if not matches:
            problems.append(f"weighed-display: {where} needs a list matching the items and refs in weighed[]")
        displays.append(matches)
    if not problems and len(displays) == 2 and not displays[0] & displays[1]:
        problems.append("weighed-display: the board and tech lists show different references")
    return problems


class _Unreadable(Exception):
    pass


def _open_in(name, dir_fd, where):
    """A descriptor on the regular file `name`, or None when there is no such entry. In an idea folder it is opened
    inside the folder handle `dir_fd` without following a link (a data.json given by itself, `dir_fd` None, by its own
    path), always without blocking, and checked on that descriptor: a link, a FIFO or another special file put in its
    place is refused, never followed or waited on."""
    inside = " inside the idea folder" if dir_fd is not None else ""
    try:
        fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | (os.O_NOFOLLOW if dir_fd is not None else 0), dir_fd=dir_fd)
    except FileNotFoundError:
        return None
    except OSError as err:
        if err.errno in (errno.ELOOP, errno.ENXIO, errno.EOPNOTSUPP):
            raise _Unreadable(f"unreadable: {where} is not a regular file{inside}") from None
        raise
    if not stat.S_ISREG(os.fstat(fd).st_mode):
        os.close(fd)
        raise _Unreadable(f"unreadable: {where} is not a regular file{inside}")
    return fd


def _read_in(name, dir_fd, where):
    """Bytes of the regular file `name` (as `_open_in` opens it), at most MAX_INPUT_BYTES; None when it does not exist."""
    fd = _open_in(name, dir_fd, where)
    if fd is None:
        return None
    with os.fdopen(fd, "rb") as handle:
        raw = handle.read(MAX_INPUT_BYTES + 1)
    if len(raw) > MAX_INPUT_BYTES:
        raise _Unreadable(f"unreadable: {where} is larger than {MAX_INPUT_BYTES // (1024 * 1024)} MB")
    return raw


def _open_folder(name, dir_fd, where):
    """A handle on the folder `name` inside the folder handle `dir_fd`, never through a link; None when absent."""
    try:
        return os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=dir_fd)
    except FileNotFoundError:
        return None
    except OSError:
        raise _Unreadable(f"unreadable: {where} is not a folder inside the idea folder") from None


def _has(name, dir_fd):
    """Whether the folder handle `dir_fd` holds an entry `name` of any kind, a link included."""
    try:
        os.stat(name, dir_fd=dir_fd, follow_symlinks=False)
        return True
    except FileNotFoundError:
        return False


EXPORT_FILES = ("board-deck.html", "tech-prd.html", "spec.md", "data.json", "links.md")
# Optional files of a set: "text", "pdf", or the main part a PowerPoint or Word zip must hold.
OPTIONAL_EXPORTS = {
    "deck.src.html": "text",
    "doc.src.html": "text",
    "board-deck.pdf": "pdf",
    "tech-prd.pdf": "pdf",
    "board-deck.pptx": "ppt/presentation.xml",
    "tech-prd.docx": "word/document.xml",
}


def _export_type_problem(handle, kind):
    """None when the open file `handle` is a non-empty file of its kind, else the reason."""
    size = os.fstat(handle.fileno()).st_size
    if size == 0:
        return "is empty"
    if kind == "text":
        return None
    if kind == "pdf":
        head = handle.read(5)
        handle.seek(max(0, size - 1024))
        tail = handle.read()
        if head != b"%PDF-":
            return "does not start with the PDF header"
        if b"%%EOF" not in tail:
            return "has no PDF end marker"
        return None
    try:
        with zipfile.ZipFile(handle) as archive:
            names = set(archive.namelist())
    except zipfile.BadZipFile:
        return "is not a zip file"
    for part in ("[Content_Types].xml", kind):
        if part not in names:
            return f"lacks {part}"
    return None


def check_export_files(exports_fd):
    """Problems of the file names in `exports/` (the folder handle `exports_fd`) and of each optional file's type."""
    problems = []
    for name in sorted(os.listdir(exports_fd)):
        if name.startswith("."):
            continue
        if name == "history":
            try:
                if stat.S_ISDIR(os.stat(name, dir_fd=exports_fd, follow_symlinks=False).st_mode):
                    continue
            except FileNotFoundError:
                continue  # gone since the listing: nothing left to check
        if name in EXPORT_FILES:
            continue
        if name not in OPTIONAL_EXPORTS:
            problems.append(f"unexpected-export: exports/{name} is not a file packaging writes")
            continue
        try:
            fd = _open_in(name, exports_fd, f"exports/{name}")
            if fd is None:
                reason = "could not be read (it was removed while the check ran)"
            else:
                with os.fdopen(fd, "rb") as handle:
                    reason = _export_type_problem(handle, OPTIONAL_EXPORTS[name])
        except _Unreadable:
            reason = "is not a regular file inside the idea folder"
        except OSError as err:
            reason = f"could not be read ({err})"
        if reason:
            problems.append(f"bad-export-file: exports/{name} {reason}")
    return problems


def check_path(path, *, new_export=False, data_text=None, notes=None, dir_fd=None, exports_fd=None):
    """Check an idea folder or a data.json file; return the problem list. With `data_text`, the data checked is that
    text, the one the caller read once and renders, not the file read again. With `dir_fd`, a handle on the idea
    folder the caller opened and pinned, every file is read through it and `path` only names files in the lines;
    `exports_fd`, the caller's pinned handle on its exports/ folder, is used for exports/ in the same way, so the check
    never opens a folder by name that the caller wrote through a handle.
    `notes`, a list, receives lines that are not problems: a data.json checked by itself has no decisions.md, so an
    empty closing action list is accepted and a note says so."""
    path = Path(path)
    if dir_fd is None and not path.is_dir():
        return _check_data_path(path, None, new_export=new_export, data_text=data_text, notes=notes)
    try:
        fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY) if dir_fd is None else dir_fd
    except OSError as err:
        return [f"unreadable: {path} could not be opened ({err.strerror})"]
    pinned = exports_fd is not None
    try:
        exports_fd = exports_fd if pinned else _open_folder("exports", fd, path / "exports")
    except _Unreadable as err:
        exports_fd, problems = None, [str(err)]
    else:
        try:
            problems = _check_data_path(path, (fd, exports_fd), new_export=new_export, data_text=data_text)
            if exports_fd is not None and not any(p.startswith("unreadable:") for p in problems):
                problems += check_export_files(exports_fd)
        finally:
            if exports_fd is not None and not pinned:
                os.close(exports_fd)
    finally:
        if dir_fd is None:
            os.close(fd)
    return problems


def _check_data_path(path, handles, *, new_export=False, data_text=None, notes=None):
    """The problems of the data: `handles` (idea folder, exports/ or None) in an idea folder, None for a data.json given
    by itself."""
    if handles is not None:
        fd, exports_fd = handles
        data_dir, data_path = exports_fd, path / "exports" / "data.json"
        if (exports_fd is None or not _has("data.json", exports_fd)) and _has("data.json", fd):
            data_dir, data_path = fd, path / "data.json"
    else:
        data_dir, data_path = None, path
    try:
        if data_text is not None:
            raw = data_text.encode("utf-8")
        elif data_dir is None and handles is not None:
            raw = None
        else:
            raw = _read_in(data_path.name if handles else str(path), data_dir, data_path)
        if raw is None:
            raise FileNotFoundError(str(data_path))
        if len(raw) > MAX_INPUT_BYTES:
            raise _Unreadable(f"unreadable: {data_path} is larger than {MAX_INPUT_BYTES // (1024 * 1024)} MB")
        data = json.loads(raw.decode("utf-8"))
    except _Unreadable as err:
        try:
            link = handles is not None and stat.S_ISLNK(os.stat("data.json", dir_fd=data_dir,
                                                                follow_symlinks=False).st_mode)
        except OSError:
            link = False
        if link:
            return [f"unreadable: {data_path} is a symbolic link; the idea folder holds the file itself"]
        return [str(err)]
    except FileNotFoundError:
        return [f"unreadable: {data_path} does not exist"]
    except RecursionError:
        return [f"unreadable: {data_path} nests too deeply to read"]
    except (OSError, ValueError) as err:
        return [f"unreadable: {data_path} is not valid JSON ({err})"]
    spec_text = links_md = record_ids = decisions_md = open_ids = None
    if handles is not None:
        record_ids = set()

        def text(dir_handle, name, where):
            raw = _read_in(name, dir_handle, where) if dir_handle is not None else None
            return None if raw is None else raw.decode("utf-8")
        try:
            current = path / "spec.md"
            spec_text = text(fd, "spec.md", current)
            current = path / "decisions.md"
            # In an idea folder the record is always consulted: no decisions.md records no board outcome.
            decisions_md = text(fd, "decisions.md", current) or ""
            current = data_path.parent / "links.md"
            links_md = text(data_dir, "links.md", current)
            if isinstance(data, dict) and isinstance(data.get("weighed"), list) and data["weighed"]:
                for filename, prefix in (("decisions.md", "D"), ("assumptions.md", "A"),
                                         ("open-questions.md", "Q")):
                    current = path / filename
                    records = text(fd, filename, current)
                    if records is not None:
                        record_ids.update(re.findall(rf"^##[ \t]+({prefix}-[0-9]{{3}})(?=[ \t]|$)",
                                                     records, re.MULTILINE))
            board = data.get("board") if isinstance(data, dict) else None
            if isinstance(board, dict) and isinstance(board.get("questions"), list) and board["questions"]:
                # An approver question left to an open question needs that record on file (spec 011 FR-016).
                current = path / "open-questions.md"
                records = text(fd, "open-questions.md", current) or ""
                open_ids = set(re.findall(r"^##[ \t]+(Q-[0-9]{3})(?=[ \t]|$)", records, re.MULTILINE))
            current = path / "coverage.md"
            coverage_text = text(fd, "coverage.md", current)
            if coverage_text is not None:
                current = path / "assumptions.md"
                assumptions = text(fd, "assumptions.md", current)
                current = path / "open-questions.md"
                questions = text(fd, "open-questions.md", current)
        except _Unreadable as err:
            return [str(err)]
        except UnicodeDecodeError as err:
            return [f"unreadable: {current} is not UTF-8 text ({err})"]
        except OSError as err:
            return [f"unreadable: {current} could not be read ({err})"]
        coverage = traced = None
        if coverage_text is not None:
            try:
                coverage, _ = frontmatter.parse_frontmatter(coverage_text)
            except frontmatter.FrontmatterError as err:
                return [f"unreadable: {path / 'coverage.md'} has bad frontmatter ({err})"]
            traced = method_records(coverage, spec_text, decisions_md, assumptions, questions)
        problems = check_data(data, spec_text, links_md, record_ids=record_ids, new_export=new_export,
                              decisions_md=decisions_md, open_question_ids=open_ids, traced=traced)
        if links_md is None:
            return problems + ["links-mismatch: exports/links.md is missing"]
        return problems + (check_applied_cards(data, coverage) if coverage is not None else [])
    board = data.get("board") if isinstance(data, dict) else None
    closing = board.get("closing") if isinstance(board, dict) else None
    idea = data.get("idea") if isinstance(data, dict) else None
    if (handles is None and notes is not None and isinstance(data, dict) and "tech" in data
            and isinstance(idea, dict) and idea.get("estimate_status") == "tech-reviewed"):
        notes.append("note: idea.estimate_status is tech-reviewed; data.json checked by itself has no decisions.md to "
                     "confirm a tech-review decision, so it is accepted; check the idea folder to confirm it")
    if handles is None and notes is not None and isinstance(closing, dict) and closing.get("actions") == []:
        notes.append("note: board.closing.actions is empty; data.json checked by itself has no decisions.md to "
                     "confirm actions: none, so it is accepted; check the idea folder to confirm it")
    if handles is None and notes is not None and idea_kind(data) == "review":
        notes.append("note: the idea is a review; data.json checked by itself has no spec.md or open-questions.md, "
                     "so the approver questions are not compared with the record; check the idea folder to compare "
                     "them")
    return check_data(data, spec_text, links_md, record_ids=record_ids, new_export=new_export,
                      decisions_md=decisions_md, open_question_ids=open_ids)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], allow_abbrev=False)
    parser.add_argument("path", metavar="<idea-folder | data.json>")
    parser.add_argument("--new-export", action="store_true", help="require the trace marker and a record behind each method")
    args = parser.parse_args(argv)
    notes = []
    problems = check_path(args.path, new_export=args.new_export, notes=notes)
    for problem in notes + problems:
        print(problem)
    if problems and all(p.startswith("unreadable:") for p in problems):
        return 2
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
