"""Checks for the template split of spec 008, increment 1.

Each check is a row of the table "Checks" in specs/008-artifact-first/contracts/template-parts.md.
The pages from parts are made here by a small assembler written from that contract's steps, so the
build's own assembler is judged by an independent one. Checks that need the parts are marked as
expected failures until the task that makes them pass; that task removes its mark (an unexpected
pass fails the run).

Run (from scripts/checks):
    python3 -m unittest test_template_parts -v
"""
import copy
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from html import unescape
from pathlib import Path

# Run from the repository root by path, the sibling test module is not on sys.path until this folder is.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_templates as tt  # noqa: E402
from test_templates import build_templates  # noqa: E402

ROOT = tt.ROOT
OUT = ROOT / "templates" / "exports"
SRC = ROOT / "src" / "templates" / "exports"
MANIFEST = OUT / "parts" / "manifest.json"
SAMPLE = ROOT / "src" / "templates" / "exports" / "sample-data.json"
TPL_FIX = tt.HERE / "fixtures" / "templates"
BASELINE = TPL_FIX / "baseline-a48ee14"
GAP_TABLE = TPL_FIX / "blocks_gap_table.json"
VIEWS = ("board-deck", "tech-prd")
WORKING_VIEWS = ("working-page", "working-page-files")
WORKING = TPL_FIX / "working-page"
FILES_CSP = tt.EXPECTED_CSP + "; connect-src 'self'"
PLACEHOLDERS = ("SHARED_CSS", "VIEW_CSS", "SAMPLE_DATA", "SHARED_JS", "VIEW_JS")
PART_COMMENT_RE = re.compile(r"vibebiz part: ([a-z0-9-]+)")

SRC_PARTS = ROOT / "src" / "templates" / "exports" / "parts"
PACKAGE_MD = ROOT / "core" / "package.md"


class MissingParts(AssertionError):
    pass


# ---- Baseline ----
_tmp = tempfile.TemporaryDirectory(prefix="vb-parts-")
TMP = Path(_tmp.name)


def baseline_hashes():
    text = (BASELINE / "SOURCE.md").read_text(encoding="utf-8")
    return dict(re.findall(r"^\|\s*([a-z-]+)\.html\s*\|\s*([0-9a-f]{64})\s*\|", text, re.M))


def baseline_page(view):
    """The unpacked baseline page (path); its hash is checked by BaselineIntact."""
    path = TMP / "baseline" / (view + ".html")
    if not path.is_file():
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(gzip.decompress((BASELINE / (view + ".html.gz")).read_bytes()))
    return path


# ---- Retired from the a48ee14 comparison (plan, "Retirement") ----
# Looks changed on purpose after parity was proved. Only what is named here leaves the comparison; everything
# else, these blocks in the board view included, is still compared with a48ee14.
# (view, block, reason): the rules added for it, each as (at-rules, selector).
_WIDE = ("@container section (width > 560px)",)
RETIRED_RULES = {
    ("tech-prd", "chart/slope", "T017: a provenance cell the note says stays a blank cell while its column "
                                "keeps its heading, so the row background has no gap"): {
        (_WIDE, ".vb-slope-doc table:has(th.vb-prov-col:nth-child(5):not(.vb-shared-prov)) td.vb-shared-prov:nth-child(5)"),
        (_WIDE, ".vb-slope-doc table:has(th.vb-prov-col:nth-child(6):not(.vb-shared-prov)) td.vb-shared-prov:nth-child(6)"),
    },
    ("tech-prd", "matrix/scatter", "T018: an estimate label sits under its value, so it no longer squeezes the "
                                   "value columns"): {
        ((), ".vb-scatter-doc td.num-cell .badge-est"),
    },
    ("tech-prd", "chart/range", "T018: as the scatter table"): {
        ((), ".vb-range-doc td.num-cell .badge-est"),
    },
    ("tech-prd", "options, print", "T026: in print an option card is not split across pages, and a line keeps "
                                   "its estimate label with its text"): {
        (("@media print",), ".opt"),
        (("@media print",), ".opt-line"),
    },
    ("board-deck", "slide, print", "T026: narrower margins on paper, so a slide a little taller than the paper "
                                   "does not print an empty sheet after it"): {
        (("@media print",), ".frame > .slide"),
    },
    ("board-deck", "appendix cards, print", "T026: a card is not split across two sheets"): {
        (("@media print",), ".layout-appendix .card"),
    },
}
# (view, block, reason): markup the change added, as (in the page, as in a48ee14).
RETIRED_MARKUP = {
    ("tech-prd", "chart/range", "T018: the tech range table carries a class of its own for the rule above"): [
        (' class="chart vb-chart-doc vb-range-doc"', ' class="chart vb-chart-doc"'),
    ],
}


def retired_rules(view):
    return {rule for (v, _, _), rules in RETIRED_RULES.items() if v == view for rule in rules}


# Spec 009 (template redesign) changes both views on purpose: the new board frame, the gap form, the estimate
# mark and the anti-slop cuts. The a48ee14 pages no longer show what the parts must draw, so until the redesign
# ships the parity checks compare the parts with the built full page instead, and a full page compared with
# itself is skipped. BaselineIntact still checks the a48ee14 archive; the size check still measures against it.
REFERENCE_IS_BUILT_PAGE = True
_REDESIGN = "spec 009 redesign: the reference is the built full page, so this compares the page with itself"


def reference_page(view):
    """The page the parts must render like: a48ee14, or the built full page while spec 009 is in progress."""
    return OUT / (view + ".html") if REFERENCE_IS_BUILT_PAGE else baseline_page(view)


def retired_markup(view, markup):
    """`markup` with the retired changes of `view` put back as a48ee14 had them."""
    if REFERENCE_IS_BUILT_PAGE:
        return markup
    for (v, _, _), pairs in RETIRED_MARKUP.items():
        if v == view:
            for now, then in pairs:
                markup = markup.replace(now, then)
    return markup


# ---- The independent assembler (contract, "Assembling one page") ----

def load_manifest(out=OUT):
    path = out / "parts" / "manifest.json"
    if not path.is_file():
        raise MissingParts("missing manifest %s: the page cannot be made from parts" % path.relative_to(out.parent.parent))
    return json.loads(path.read_text(encoding="utf-8"))


def block_key(obj, m):
    """Step 1: the variant key of one object whose type is text, or None."""
    typ = obj["type"]
    if "/" in typ:
        return None
    if typ in m["variants"]:
        value = obj.get(m["variants"][typ])
        if value is None or value is False or value == "" or (isinstance(value, (int, float)) and value == 0):
            return m["defaults"].get(typ)
        key = "%s/%s" % (typ, value) if isinstance(value, str) else None
        return key if key in m["blocks"] else None
    return typ if typ in m["blocks"] else None


def page_keys(view, data, m):
    if view in WORKING_VIEWS:
        # The working page's blocks are the block files it joined (core/package.md §7 step 4).
        own = data.get("blocks") if isinstance(data, dict) else None
    else:
        root = data.get("board") if view == "board-deck" else data.get("tech")
        own = root.get("slides" if view == "board-deck" else "sections") if isinstance(root, dict) else None
    keys = set()

    def walk(node):
        if isinstance(node, dict):
            if isinstance(node.get("type"), str):
                key = block_key(node, m)
                if key:
                    keys.add(key)
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
    walk(own)
    return keys


def view_part_of(view, m):
    """The view part: last of the view's list, since a view comes last in page order (data-model, layer)."""
    return m["views"][view]["parts"][-1]


def page_parts(view, data, m, full=False):
    """Step 2: core, the blocks' lists and the view's list, in `order`, each once."""
    ids = set(m["core"]) | set(m["views"][view]["parts"])
    if full:
        others = set()
        for name, v in m["views"].items():
            if name != view:
                others |= set(v["parts"])
        ids |= (set(m["order"]) - others) | set(m["views"][view]["parts"])
        for lst in m["blocks"].values():
            ids |= set(lst)
    else:
        for key in page_keys(view, data, m):
            ids |= set(m["blocks"][key])
    unknown = ids - set(m["order"])
    if unknown:
        raise AssertionError("parts missing from the manifest's order: %s" % sorted(unknown))
    return [p for p in m["order"] if p in ids]


def _part_file(m, pid, kind, out):
    entry = m["parts"].get(pid, {}).get(kind)
    if not entry:
        return None
    return (out / "parts" / entry["file"]).read_text(encoding="utf-8")


def assemble(view, data_text, out=OUT, full=False):
    """Steps 1 to 4: the page for `data_text` (the text of data.json), made from parts and read back."""
    m = load_manifest(out)
    data = json.loads(data_text)
    ids = page_parts(view, data, m, full)
    vpart = view_part_of(view, m)
    style = "board" if view == "board-deck" else "tech"
    placed, content = [], {}
    for name, kind, pids in (("SHARED_CSS", "shared", ids), ("VIEW_CSS", style, ids),
                             ("SHARED_JS", "js", [p for p in ids if p != vpart]), ("VIEW_JS", "js", [vpart])):
        texts = []
        for pid in pids:
            text = _part_file(m, pid, kind, out)
            if text is not None:
                texts.append(text.rstrip("\n"))
                placed.append(pid)
        content[name] = "\n".join(texts)
    # The several-file working page holds null; its loader reads the data from the page's folder.
    shown = "null" if view == "working-page-files" else data_text
    content["SAMPLE_DATA"] = shown.rstrip("\n").replace("<", "\\u003c")
    shell = (out / m["views"][view]["shell"]).read_text(encoding="utf-8")
    for name in PLACEHOLDERS:
        if shell.count("{{%s}}" % name) != 1:
            raise AssertionError("%s: placeholder {{%s}} occurs %d times" % (view, name, shell.count("{{%s}}" % name)))
    page = re.sub(r"\{\{(%s)\}\}" % "|".join(PLACEHOLDERS), lambda mt: content[mt.group(1)], shell)
    problems = read_back(page, shown, placed, shell)
    if problems:
        raise AssertionError("%s read-back: %s" % (view, "; ".join(problems)))
    return page


def part_comments(page):
    """The part comments of a page, in order; text in the data block (an idea's title) is not a comment."""
    return PART_COMMENT_RE.findall(tt.DATA_SCRIPT_RE.sub("", page))


def read_back(page, data_text, placed, shell):
    """Step 4. `placed` lists the part of every file put in, in order."""
    problems = []
    blocks = tt.DATA_SCRIPT_RE.findall(page)
    if len(blocks) != 1:
        problems.append("%d data blocks" % len(blocks))
    else:
        if "<" in blocks[0]:
            problems.append("a '<' in the data block")
        if json.loads(blocks[0]) != json.loads(data_text):
            problems.append("data block differs from data.json")
    leftover = [n for n in PLACEHOLDERS if shell.count("{{%s}}" % n) != 1]
    if leftover:
        problems.append("placeholders left in the shell: %s" % leftover)
    comments = part_comments(page)
    if comments != placed:
        problems.append("part comments %s, expected %s" % (comments, placed))
    return problems


# ---- Rendering, shared by every check (one node process per batch) ----
_renders = {}


def _page_path(page):
    if isinstance(page, Path):
        return page
    path = TMP / ("page-%s.html" % hashlib.sha256(page.encode("utf-8")).hexdigest()[:20])
    if not path.is_file():
        path.write_text(page, encoding="utf-8")
    return path


def render_all(jobs):
    """jobs: (page, data) pairs, page a Path or page text. Results in order, styles included."""
    keys, todo, queued = [], [], set()
    for page, data in jobs:
        path = _page_path(page)
        key = (str(path), json.dumps(data, sort_keys=True, ensure_ascii=False))
        keys.append(key)
        if key not in _renders and key not in queued:
            queued.add(key)
            todo.append((key, data))
    if todo:
        listing = []
        for i, (key, data) in enumerate(todo):
            dpath = TMP / ("data-%d-%d.json" % (len(_renders), i))
            dpath.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            listing.append({"page": key[0], "data": str(dpath)})
        jpath = TMP / "jobs.json"
        jpath.write_text(json.dumps(listing), encoding="utf-8")
        out = subprocess.run([tt.NODE, str(tt.HARNESS), "--batch", str(jpath), "--styles"],
                             capture_output=True, text=True, timeout=300)
        if out.returncode:
            raise RuntimeError("render harness failed: %s" % out.stderr[-2000:])
        for (key, _), result in zip(todo, json.loads(out.stdout)):
            _renders[key] = result
    return [_renders[k] for k in keys]


def first_difference(a, b):
    i = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), min(len(a), len(b)))
    return "at %d: baseline …%s… / page …%s…" % (i, a[max(0, i - 80):i + 80], b[max(0, i - 80):i + 80])


# ---- Data under test ----

def _json(path):
    return json.loads(path.read_text(encoding="utf-8"))


_docs = []


def parity_docs():
    """Sample, both examples, the gap and table fixture, and every package fixture the harness can render."""
    if not _docs:
        _docs.extend(_parity_docs())
    return _docs


def _parity_docs():
    docs = [("sample", _json(SAMPLE)), ("example", _json(tt.SHIPPED_EXAMPLE)),
            ("example-005", _json(tt.EXAMPLE_DATA)), ("gap-table", _json(GAP_TABLE))]
    for path in sorted(tt.FIX.glob("**/*.json")):
        try:
            data = _json(path)
        except ValueError:
            continue
        if isinstance(data, dict) and ("board" in data or "tech" in data):
            docs.append((str(path.relative_to(tt.FIX)), data))
    renders = render_all([(baseline_page(v), d) for _, d in docs for v in VIEWS])
    ok = [all(r["ok"] for r in renders[i * 2:i * 2 + 2]) for i in range(len(docs))]
    return [doc for doc, good in zip(docs, ok) if good]


def _blocks_of(data):
    out = []
    board = data.get("board") if isinstance(data.get("board"), dict) else {}
    for s in board.get("slides") or []:
        if isinstance(s, dict) and isinstance(s.get("blocks"), list):
            out += s["blocks"]
    tech = data.get("tech") if isinstance(data.get("tech"), dict) else {}
    for s in tech.get("sections") or []:
        if isinstance(s, dict) and isinstance(s.get("content"), list):
            out += s["content"]
    return [b for b in out if isinstance(b, dict) and isinstance(b.get("type"), str) and b["type"]]


def block_instances():
    """Every distinct block instance in the parity documents, with the document it came from."""
    seen, out = set(), []
    for name, data in parity_docs():
        for b in _blocks_of(data):
            sig = json.dumps(b, sort_keys=True, ensure_ascii=False)
            if sig not in seen:
                seen.add(sig)
                out.append((name, data, b))
    return out


SLIDE_HERO, SLIDE_ASIDE, APPENDIX, SECTION = 1, 2, "appendix", "business-context"


def placed(data, block):
    """`data` with `block` alone in the four places: a slide's main visual, a supporting block beside
    a text block (the slide's hero is a short list picked by its layout hint), the appendix and a tech
    section. With block None, the same document with nothing in those places."""
    doc = copy.deepcopy(data)
    b = [copy.deepcopy(block)] if block is not None else []
    doc["board"] = {"slides": [
        {"n": SLIDE_HERO, "title": "T1", "message": "M1", "blocks": list(b)},
        {"n": SLIDE_ASIDE, "title": "T2", "message": "M2", "layout": "list",
         "blocks": [{"type": "list", "items": [{"text": "A"}]}, {"type": "text", "text": "B."}] + copy.deepcopy(b)},
        {"n": 10, "title": "T10", "blocks": copy.deepcopy(b)}]}
    doc["tech"] = {"sections": [{"id": SECTION, "heading": "S", "content": copy.deepcopy(b)}]}
    return doc


def place_markup(result, view, where):
    if view == "tech-prd":
        return tt.section_markup(result, SECTION)
    return tt.slide_markup(result, "appendix" if where == APPENDIX else where)


def fallback_cases():
    """Odd blocks the renderer must draw as the baseline does (contract, "Fallback")."""
    insts = [b for _, _, b in block_instances()]

    def first(typ, field):
        return next(b for b in insts if b["type"] == typ and b.get(field))

    cases = [("unknown type", {"type": "zz-unknown", "title": "X", "items": ["a", {"text": "b"}]}),
             ("type named like a key", dict(first("chart", "kind"), type="chart/waterfall")),
             ("malformed chart", {"type": "chart", "kind": "waterfall", "items": "x", "series": {"a": 1}}),
             ("malformed matrix", {"type": "matrix", "form": "scatter", "points": [1, None, "x"], "axes": 3}),
             ("chart with only a form", dict({k: v for k, v in first("chart", "kind").items() if k != "kind"}, form="waterfall")),
             ("other type, unknown form", dict(first("list", "items"), form="zz-unknown"))]
    for typ, field in (("chart", "kind"), ("matrix", "form"), ("flow", "form"), ("cause", "form"), ("canvas", "form")):
        base = first(typ, field)
        for label, value in (("unknown", "zz-unknown"), ("null", None), ("empty", ""), ("zero", 0), ("false", False)):
            cases.append(("%s %s %s" % (typ, field, label), dict(base, **{field: value})))
        cases.append(("%s %s missing" % (typ, field), {k: v for k, v in base.items() if k != field}))
    return cases


# ---- Parts pages, shared by Closure, Left-out styles and Only what is used ----
_parts_pages = {}


def parts_pages():
    """(label, view, data, page text, source) for every document of Parity and Closure, made from parts.
    `source` is the document a closure block came from, else None."""
    if "all" not in _parts_pages:
        docs = [(name, d, None) for name, d in parity_docs()]
        docs += [("closure %s %s" % (name, json.dumps(b, ensure_ascii=False)[:100]), placed(d, b), d)
                 for name, d, b in block_instances()]
        docs.append(("no blocks", placed(_json(SAMPLE), None), None))
        _parts_pages["all"] = [(name, v, d, assemble(v, json.dumps(d, ensure_ascii=False)), src)
                               for name, d, src in docs for v in VIEWS]
    return _parts_pages["all"]


# ---- The one CSS reader (Same rules, Left-out styles, Needs) ----

def _skip_string(text, i):
    """Index after the string that starts at text[i]."""
    q, i, n = text[i], i + 1, len(text)
    while i < n and text[i] != q:
        i += 2 if text[i] == "\\" else 1
    return i + 1


def _strip_css_comments(text):
    out, i, n = [], 0, len(text)
    while i < n:
        if text[i] in "\"'":
            j = _skip_string(text, i)
            out.append(text[i:j])
            i = j
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            out.append(" ")
            i = n if j < 0 else j + 2
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def _scan(text, i, stops, end=None):
    """Index of the first character in `stops` outside strings, parentheses and brackets, or `end`."""
    end = len(text) if end is None else end
    depth = 0
    while i < end:
        c = text[i]
        if c in "\"'":
            i = _skip_string(text, i)
            continue
        if depth <= 0 and c in stops:
            return i
        if c in "([":
            depth += 1
        elif c in ")]":
            depth -= 1
        i += 1
    return end


def _split_top(text, sep=","):
    out, start = [], 0
    while True:
        j = _scan(text, start, sep)
        out.append(text[start:j])
        if j >= len(text):
            return out
        start = j + 1


def _ws(text):
    return re.sub(r"\s+", " ", text).strip()


def _decls(body):
    out = []
    for d in _split_top(body, ";"):
        if d.strip():
            name, _, value = d.partition(":")
            out.append("%s: %s" % (name.strip().lower(), _ws(value)))
    return tuple(out)


def css_rules(text):
    """Every rule of a style sheet, in order, as (at-rules, selector, declarations). At-rules is the tuple
    of enclosing at-rule preludes, outermost first; selector is one branch of a comma list, or '' for an
    at-rule without selectors (@page, @font-face, a statement such as @import)."""
    text = _strip_css_comments(text)
    out = []

    def block(i, end, chain):
        while i < end:
            j = _scan(text, i, "{;}", end)
            prelude = _ws(text[i:j])
            if j >= end or text[j] in ";}":
                if prelude.startswith("@"):
                    out.append((chain + (prelude,), "", ()))
                i = j + 1
                continue
            close, depth = j + 1, 1
            while depth:
                close = _scan(text, close, "{}", end)
                if close >= end:
                    break
                depth += 1 if text[close] == "{" else -1
                close += 1
            body_end = close - 1 if not depth else end
            if prelude.startswith("@"):
                if _scan(text, j + 1, "{", body_end) < body_end:
                    block(j + 1, body_end, chain + (prelude,))
                else:
                    out.append((chain + (prelude,), "", _decls(text[j + 1:body_end])))
            else:
                for sel in _split_top(prelude):
                    out.append((chain, _ws(sel), _decls(text[j + 1:body_end])))
            i = close
    block(0, len(text), ())
    return out


def _functions(sel, names):
    """(start, open, close) of each top-level pseudo-class `:name(` of `sel` whose name is in `names`."""
    found, i, depth = [], 0, 0
    while i < len(sel):
        c = sel[i]
        if c in "\"'":
            i = _skip_string(sel, i)
            continue
        if depth == 0 and c == ":":
            m = re.match(r":([\w-]+)\(", sel[i:])
            if m and m.group(1) in names:
                open_ = i + m.end() - 1
                close = _scan(sel, open_ + 1, ")")
                found.append((i, open_, close))
                i = close + 1
                continue
        if c in "([":
            depth += 1
        elif c in ")]":
            depth -= 1
        i += 1
    return found


def _weight(sel):
    """Rough specificity (ids, classes, types) of one :is() entry; enough to tell entries apart."""
    return (len(re.findall(r"#[\w-]+", sel)),
            len(re.findall(r"\.[\w-]+|\[|(?<!:):[\w-]+", sel)),
            len(re.findall(r"(?:^|[\s>+~(])[a-zA-Z][\w-]*|::[\w-]+", sel)))


_COMPOUND_RE = re.compile(r"^(?:[.#][\w-]+|\[[^\]]*\]|:[\w-]+(?:\([^)]*\))?)+$")


def same_rule_keys(css):
    """The set compared by "Same rules": an :is() list whose entries weigh the same counts as one selector
    per entry, and an :is() of one compound without a type is written into its compound."""
    keys = set()
    for chain, sel, decls in css_rules(css):
        variants = [""]
        rest = 0
        for start, open_, close in _functions(sel, ("is",)):
            entries = [_ws(e) for e in _split_top(sel[open_ + 1:close])]
            if len(entries) > 1 and len({_weight(e) for e in entries}) > 1:
                entries = [None]
            head = sel[rest:start]
            options = [sel[start:close + 1] if e is None else (e if _COMPOUND_RE.match(e) else ":is(%s)" % e)
                       for e in entries]
            variants = [v + head + o for v in variants for o in options]
            rest = close + 1
        for v in variants:
            keys.add((chain, _ws(v + sel[rest:]), decls))
    return keys


def page_css(page):
    return "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", page, re.S))


# ---- Left-out styles ----

def page_presence(markup, page=""):
    """Classes, ids and attribute values found in rendered markup and on the page's own <html> tag."""
    have = {"class": set(), "id": set(), "attr": {}}
    tags = re.findall(r"<[a-zA-Z][^>]*>", markup) + re.findall(r"<html\b[^>]*>", page)[:1]
    for tag in tags:
        for name, value in re.findall(r'\s([^\s=>"]+)(?:="([^"]*)")?', tag):
            value = unescape(value)
            have["attr"].setdefault(name, set()).add(value)
            if name == "class":
                have["class"].update(value.split())
            elif name == "id":
                have["id"].add(value)
    return have


def _attr_met(cond, have):
    m = re.match(r"""\[\s*([^\s~|^$*=\]]+)\s*(?:([~|^$*]?=)\s*("[^"]*"|'[^']*'|[^\s\]]+)\s*([iIsS])?\s*)?\]$""", cond)
    if not m:
        return True
    name, op, value, flag = m.groups()
    values = have["attr"].get(name)
    if values is None:
        return False
    if not op:
        return True
    value = value.strip("\"'")
    fold = (lambda s: s.lower()) if flag in ("i", "I") else (lambda s: s)
    value = fold(value)
    for v in map(fold, values):
        if ((op == "=" and v == value) or (op == "~=" and value in v.split())
                or (op == "|=" and (v == value or v.startswith(value + "-")))
                or (op == "^=" and value and v.startswith(value)) or (op == "$=" and value and v.endswith(value))
                or (op == "*=" and value and value in v)):
            return True
    return False


def could_match(sel, have):
    """False only when `sel` needs a class, id or attribute the page lacks. An :is(), :where() or :has()
    is unmet only when every entry is unmet; :not() never counts; other pseudo-classes are ignored."""
    i = 0
    while i < len(sel):
        c = sel[i]
        if c in ".#":
            m = re.match(r"[\w-]+", sel[i + 1:])
            name = m.group() if m else ""
            if name and name not in have["class" if c == "." else "id"]:
                return False
            i += 1 + len(name)
        elif c == "[":
            j = _scan(sel, i + 1, "]")
            if not _attr_met(sel[i:j + 1], have):
                return False
            i = j + 1
        elif c == ":":
            m = re.match(r"::?([\w-]+)(\()?", sel[i:])
            if not m:
                i += 1
                continue
            j = i + m.end()
            if m.group(2):
                close = _scan(sel, j, ")")
                if m.group(1) in ("is", "where", "has"):
                    if not any(could_match(e, have) for e in _split_top(sel[j:close])):
                        return False
                j = close + 1
            i = j
        elif c in "\"'":
            i = _skip_string(sel, i)
        else:
            i += 1
    return True


def left_out_problems(full_css, page_css_text, markup, page=""):
    """Rules of the full page left off this page that could match something on it."""
    have = page_presence(markup, page)
    left = same_rule_keys(full_css) - same_rule_keys(page_css_text)
    return sorted("%s %s" % (" ".join(chain), sel or "(no selector)")
                  for chain, sel, _ in left if not sel or could_match(sel, have))


# ---- A small JavaScript reader (Needs) ----

_JS_KEYWORDS = set("break case catch continue debugger default delete do else finally for function if in "
                   "instanceof new return switch this throw try typeof var void while with let const class "
                   "true false null undefined arguments of".split())
_REGEX_AFTER = set("(,=:[!&|?{};+-*%<>~^") | {"return", "typeof", "instanceof", "in", "of", "new", "delete",
                                              "void", "throw", "case", "do", "else"}


def js_tokens(src):
    """(kind, text) tokens: name, str (its content), num, regex, punct. Comments are dropped."""
    toks, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c.isspace():
            i += 1
        elif src.startswith("//", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
        elif src.startswith("/*", i):
            j = src.find("*/", i + 2)
            i = n if j < 0 else j + 2
        elif c in "\"'`":
            j = _skip_string(src, i)
            toks.append(("str", src[i + 1:j - 1]))
            i = j
        elif c.isalpha() or c in "_$":
            m = re.compile(r"[\w$]+").match(src, i)
            toks.append(("name", m.group()))
            i = m.end()
        elif c.isdigit():
            m = re.compile(r"[\w.]+").match(src, i)
            toks.append(("num", m.group()))
            i = m.end()
        elif c == "/" and (not toks or toks[-1][1] in _REGEX_AFTER and toks[-1][0] in ("punct", "name")):
            j, in_class = i + 1, False
            while j < n and src[j] != "\n":
                if src[j] == "\\":
                    j += 1
                elif src[j] == "[":
                    in_class = True
                elif src[j] == "]":
                    in_class = False
                elif src[j] == "/" and not in_class:
                    break
                j += 1
            m = re.compile(r"[a-z]*").match(src, j + 1)
            toks.append(("regex", src[i:m.end()]))
            i = m.end()
        else:
            toks.append(("punct", c))
            i += 1
    return toks


def js_names(src):
    """What one part's code defines and uses: its top-level names, the names it uses that no enclosing
    function or the part itself declares, the keys it registers, and the words of its string literals.
    The code may open or close the page's one closure without closing or opening it (core, a view)."""
    toks = js_tokens(src)
    top = {"decl": set(), "up": None}
    scope, stack, var_levels, uses, keys, words = top, [], [], [], [], set()
    expect_decl, i = False, 0
    while i < len(toks):
        kind, text = toks[i]
        prev = toks[i - 1] if i else ("punct", ";")
        nxt = toks[i + 1] if i + 1 < len(toks) else ("punct", "")
        if kind == "str":
            words.update(w for w in text.split() if re.match(r"^-?[_a-zA-Z][\w-]*$", w))
        elif kind == "punct":
            if text in "{([":
                stack.append(None)
            elif text in "})]":
                if stack:
                    saved = stack.pop()
                    if saved is not None:
                        scope = saved
                while var_levels and var_levels[-1] > len(stack):
                    var_levels.pop()
            elif text == "," and var_levels and var_levels[-1] == len(stack):
                expect_decl = True
            elif text == ";" and var_levels and var_levels[-1] == len(stack):
                var_levels.pop()
        elif kind == "name":
            if expect_decl:
                scope["decl"].add(text)
                expect_decl = False
            elif text in ("var", "let", "const"):
                var_levels.append(len(stack))
                expect_decl = True
            elif text == "function":
                j, fname = i + 1, None
                if toks[j][0] == "name":
                    fname, j = toks[j][1], j + 1
                params = []
                j += 1  # "("
                while j < len(toks) and toks[j] != ("punct", ")"):
                    if toks[j][0] == "name":
                        params.append(toks[j][1])
                    j += 1
                statement = prev[0] == "punct" and prev[1] in ";{}" or prev == ("name", "else")
                if fname and statement:
                    scope["decl"].add(fname)
                inner = {"decl": set(params) | ({fname} if fname and not statement else set()), "up": scope}
                stack.append(scope)  # the "{" after the parameters
                scope = inner
                i = j + 2
                continue
            elif text == "catch" and nxt == ("punct", "(") and i + 2 < len(toks):
                scope["decl"].add(toks[i + 2][1])
                i += 3
                stack.append(None)
                continue
            elif text == "register" and nxt == ("punct", "(") and i + 2 < len(toks) and toks[i + 2][0] == "str":
                keys.append(toks[i + 2][1])
            if text not in _JS_KEYWORDS and prev != ("punct", ".") and not (
                    prev[0] == "punct" and prev[1] in "{," and nxt == ("punct", ":")):
                uses.append((text, scope))
        i += 1

    def declared(name, sc):
        while sc is not None:
            if name in sc["decl"]:
                return True
            sc = sc["up"]
        return False
    free = {name for name, sc in uses if not declared(name, sc)}
    return {"defines": set(top["decl"]), "uses": free, "keys": keys, "words": words}


# ---- Parts read from the source (Needs, Only what is used) ----

def load_source_parts(src=SRC_PARTS):
    """{id: {layer, needs, draws, js, css}} from src/templates/exports/parts/<id>/."""
    if not src.is_dir():
        raise MissingParts("missing %s: the source has not been cut into parts" % src.relative_to(ROOT))
    parts = {}
    for meta in sorted(src.glob("*/part.json")):
        folder = meta.parent
        info = json.loads(meta.read_text(encoding="utf-8"))
        js = folder / "part.js"
        parts[folder.name] = {
            "layer": info.get("layer"), "needs": list(info.get("needs") or []), "draws": list(info.get("draws") or []),
            "js": js.read_text(encoding="utf-8") if js.is_file() else "",
            "css": "\n".join(p.read_text(encoding="utf-8") for p in
                             (folder / "shared.css", folder / "board.css", folder / "tech.css") if p.is_file())}
    if not parts:
        raise MissingParts("no part.json under %s" % src.relative_to(ROOT))
    return parts


def _sole_classes(css):
    """Classes whose rules live in `css`: the only class, id or attribute of a selector, :not() aside."""
    out = set()
    for _, sel, _ in css_rules(css):
        plain = sel
        for start, _, close in reversed(_functions(sel, ("not",))):
            plain = plain[:start] + plain[close + 1:]
        conds = re.findall(r"\.([\w-]+)|#[\w-]+|\[", plain)
        if len(conds) == 1 and conds[0]:
            out.add(conds[0])
    return out


def _closure(pid, parts):
    seen, todo = set(), [pid]
    while todo:
        p = todo.pop()
        if p in seen or p not in parts:
            continue
        seen.add(p)
        todo += parts[p]["needs"]
    return seen


def needs_problems(parts):
    """Contract "Needs": names and classes of another part used without declaring it, unused needs,
    loops, unknown needs, and a key registered twice. A name or class of core or a view never counts."""
    problems = []
    read = {pid: js_names(p["js"]) for pid, p in parts.items()}
    shared = {pid for pid, p in parts.items() if p["layer"] not in ("core", "view")}
    names, classes, sole = {}, {}, {}
    for pid in shared:
        for name in read[pid]["defines"]:
            names.setdefault(name, set()).add(pid)
        rules = css_rules(parts[pid]["css"])
        classes[pid] = {c for _, sel, _ in rules for c in re.findall(r"\.([\w-]+)", sel)}
        for c in _sole_classes(parts[pid]["css"]):
            sole.setdefault(c, set()).add(pid)
    for pid, p in sorted(parts.items()):
        needs = set(p["needs"])
        for need in sorted(needs - set(parts)):
            problems.append("%s needs unknown part %s" % (pid, need))
        if pid in _closure_without(pid, parts):
            problems.append("%s is in a loop of needs" % pid)
        own_classes = _sole_classes(p["css"])
        for name in sorted(read[pid]["uses"]):
            owners = names.get(name, set()) - {pid}
            if owners and not owners & needs and name not in read[pid]["defines"]:
                problems.append("%s uses %s of %s without declaring it" % (pid, name, "/".join(sorted(owners))))
        for word in sorted(read[pid]["words"]):
            owners = sole.get(word, set()) - {pid}
            if owners and word not in own_classes:
                for owner in sorted(owners - needs):
                    problems.append("%s uses class %s of %s without declaring it" % (pid, word, owner))
        words = read[pid]["words"]
        prefixes = tuple(w for w in words if w.endswith("-"))
        for need in sorted(needs & set(parts)):
            used_names = read[pid]["uses"] & read[need]["defines"]
            used_classes = {c for c in classes.get(need, set()) if c in words or c.startswith(prefixes or ("\0",))}
            # A view may need a block whose registered type it creates by name (the tech view makes `text` blocks).
            creates = p["layer"] == "view" and any(key in words for key in read[need]["keys"])
            if not used_names and not used_classes and not creates:
                problems.append("%s declares an unused need %s" % (pid, need))
    seen = {}
    for pid in sorted(parts):
        for key in read[pid]["keys"]:
            if key in seen:
                problems.append("key %s registered twice (%s, %s)" % (key, seen[key], pid))
            seen.setdefault(key, pid)
    return problems


def _closure_without(pid, parts):
    """Every part reachable from pid's needs (pid itself only through a loop)."""
    seen = set()
    for need in parts[pid]["needs"]:
        seen |= _closure(need, parts)
    return seen


# ---- Only what is used ----

def extra_parts(page, view, data, m):
    """Parts on a page that neither core, the view nor any block of its data needs."""
    need = set(m["core"]) | set(m["views"][view]["parts"])
    for key in page_keys(view, data, m):
        need |= set(m["blocks"][key])
    return sorted(set(part_comments(page)) - need)


def manifest_list_problems(m, parts):
    """Each list of the manifest is the closure of its own part's needs beyond core, in page order."""
    core = set(m["core"])
    drawer = {key: pid for pid, p in parts.items() for key in p["draws"]}
    lists = [("blocks " + key, drawer.get(key), lst) for key, lst in sorted(m["blocks"].items())]
    lists += [("view " + v, (spec["parts"] or [None])[-1], spec["parts"]) for v, spec in sorted(m["views"].items())]
    problems = []
    for label, own, lst in lists:
        if own is None:
            problems.append("%s: no part draws it" % label)
            continue
        want = [p for p in m["order"] if p in _closure(own, parts) - core]
        if lst != want:
            problems.append("%s: %s, expected %s" % (label, lst, want))
    return problems


# ---- Safety ----

UNSAFE_CODE_RE = re.compile(r"\b(?:innerHTML|outerHTML|insertAdjacentHTML)\b|\beval\s*\(|\bnew\s+Function\s*\("
                            r"|\bdocument\.write(?:ln)?\s*\(")
OUTSIDE_RE = re.compile(r"""\b(?:src|href|action|poster|srcset|data)\s*=\s*["']?\s*(?:[a-z][\w+.-]*:)?//"""
                        r"""|@import\b|\burl\(\s*["']?\s*(?:[a-z][\w+.-]*:)?//|\bfetch\s*\(|\bXMLHttpRequest\b"""
                        r"""|\bWebSocket\b|\bEventSource\b|\bimportScripts\b|\bimport\s*\(|\bsendBeacon\b""", re.I)
CSP_RE = re.compile(r"<meta\s+http-equiv=[\"']Content-Security-Policy[\"']\s+content=\"([^\"]*)\"", re.I)


def safety_problems(text, label, page=True, files=False):
    """Unsafe sinks, eval, an outside address loaded, and (for a page) a content policy other than today's.
    The data block is left out: it is the user's text, which the renderer only ever writes as text.
    `files`: the several-file working page, whose policy adds connect-src 'self' and whose loader reads
    files by relative name from its own folder (the policy allows nothing else)."""
    code = tt.DATA_SCRIPT_RE.sub("", text)
    problems = ["%s: %s" % (label, m.group()) for m in UNSAFE_CODE_RE.finditer(code)]
    problems += ["%s loads an outside address: %s" % (label, m.group()) for m in OUTSIDE_RE.finditer(code)
                 if not (files and re.fullmatch(r"fetch\s*\(", m.group()))]
    policies = CSP_RE.findall(code)
    if page and policies != [FILES_CSP if files else tt.EXPECTED_CSP]:
        problems.append("%s: content policies %s, expected %s" % (label, policies, "the files page's" if files else "today's one"))
    elif not page and policies:
        problems.append("%s: a part carries a content policy" % label)
    return problems


# ---- Size, Reference command, Drift ----

def with_data(page, data_text):
    """`page` with its data block replaced by `data_text`, escaped as the contract says."""
    m = tt.DATA_SCRIPT_RE.search(page)
    return page[:m.start(1)] + data_text.rstrip("\n").replace("<", "\\u003c") + page[m.end(1):]


FONT_BLOCK_RE = re.compile(r"/\*! Embedded fonts.*?\*/\n?|@font-face \{[^}]*\}\n?", re.S)
# Spec 009 SC-006 (plan.md "Size budget"): the embedded fonts stay under this many bytes, and every packed view
# under its size before the redesign (research.md Baselines).
FONT_BUDGET = 120000
VIEW_BUDGET = {"board-deck": 531794, "tech-prd": 472287}


def font_bytes(page):
    return sum(len(m.group().encode("utf-8")) for m in FONT_BLOCK_RE.finditer(page))


def size_problem(view, data_text, page):
    """The parts gate (spec 008): a page is at least 25% smaller than the baseline page. The embedded fonts
    (spec 009 T043) are a fixed asset the baseline never had, held to their own budget, so they are left out here."""
    base = len(with_data(baseline_page(view).read_text(encoding="utf-8"), data_text).encode("utf-8"))
    got = len(page.encode("utf-8")) - font_bytes(page)
    if got > 0.75 * base:
        return "%s: %d bytes, baseline %d: %.1f%% smaller, at least 25%% needed" % (view, got, base, 100 - 100.0 * got / base)
    return None


def reference_commands(text):
    """The fenced commands right after a line naming the reference command, in section 7 of core/package.md, that
    run the shipped pack command (spec 009 T029, templates/exports/pack.py)."""
    m = re.search(r"^## 7\..*?(?=^## )", text, re.S | re.M)
    lines = (m.group() if m else "").splitlines()
    found = []
    for i, line in enumerate(lines):
        if not re.search(r"reference command", line, re.I):
            continue
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j >= len(lines) or not lines[j].lstrip().startswith("```"):
            continue
        end = next((k for k in range(j + 1, len(lines)) if lines[k].lstrip().startswith("```")), len(lines))
        body = textwrap.dedent("\n".join(lines[j + 1:end])).strip("\n") + "\n"
        if re.match(r"python3\s+'[^']*/references/templates/exports/pack\.py'\s+--idea\s", body):
            found.append(body)
    return found


def run_reference(command, view, data_path, workdir):
    """Run the shipped pack command's one-page form on a copy of templates/ and the data (a data.json, or the
    working page's folder), with a synthetic environment. `command` is the line core/package.md names."""
    workdir = Path(workdir)
    shutil.copytree(ROOT / "templates", workdir / "templates")
    if Path(data_path).is_dir():
        data = workdir / "view"
        shutil.copytree(data_path, data, symlinks=True)
    else:
        data = workdir / "data.json"
        shutil.copyfile(data_path, data)
    out = workdir / "out" / (view + ".html")
    out.parent.mkdir(exist_ok=True)
    env = {"PATH": os.pathsep.join([str(Path(sys.executable).parent), "/usr/bin", "/bin"]), "PYTHONUTF8": "1"}
    run = subprocess.run([sys.executable, "-I", str(workdir / "templates" / "exports" / "pack.py"), "--view", view,
                          "--data", str(data), "--out", str(out)],
                         cwd=workdir, env=env, capture_output=True, text=True, timeout=60)
    if run.returncode or not out.is_file():
        raise AssertionError("%s: the reference command exited %d and wrote %s: %s"
                             % (view, run.returncode, "a page" if out.is_file() else "nothing", run.stderr[-1000:]))
    return out.read_text(encoding="utf-8")


def _lines(page):
    """A page's lines without blank lines or trailing spaces: how parts are joined is not fixed."""
    return [line.rstrip() for line in page.splitlines() if line.strip()]


def generated_file_problems(out=OUT):
    """Files in parts/ and shell/ that the manifest (or the framework map) does not account for, or listed files that
    differ from it."""
    m = load_manifest(out)
    # The framework map (spec 009 T025) is a build file beside the manifest, not a part.
    want = {Path("parts") / "manifest.json", Path("parts") / "framework-map.json"} | {Path(v["shell"]) for v in m["views"].values()}
    # Part guides (spec 009 FR-029) are copied beside the parts for the parts that have one.
    want |= {Path("parts") / pid / "guide.md" for pid in m["parts"] if (SRC / "parts" / pid / "guide.md").is_file()}
    problems = []
    for pid, files in sorted(m["parts"].items()):
        for kind, entry in sorted(files.items()):
            path = out / "parts" / entry["file"]
            want.add(path.relative_to(out))
            raw = path.read_bytes() if path.is_file() else b""
            if len(raw) != entry["bytes"] or hashlib.sha256(raw).hexdigest() != entry["sha256"]:
                problems.append("%s %s: %s differs from the manifest" % (pid, kind, entry["file"]))
    have = {p.relative_to(out) for d in ("parts", "shell") for p in (out / d).rglob("*") if p.is_file() or p.is_symlink()}
    problems += ["unexpected file %s" % p for p in sorted(have - want)]
    problems += ["missing file %s" % p for p in sorted(want - have)]
    return problems


# =====================================================================
# Checks

@unittest.skipUnless(tt.NODE, "node is required to run the renderers")
class BaselineIntact(unittest.TestCase):
    def test_unpacked_pages_have_the_recorded_hashes(self):
        hashes = baseline_hashes()
        self.assertEqual(sorted(hashes), sorted(VIEWS))
        for view in VIEWS:
            self.assertEqual(hashlib.sha256(baseline_page(view).read_bytes()).hexdigest(), hashes[view], view)


@unittest.skipUnless(tt.NODE, "node is required to run the renderers")
class HarnessStyles(unittest.TestCase):
    def test_widths_set_directly_are_told_apart(self):
        page = baseline_page("board-deck").read_text(encoding="utf-8")
        needle = 'bar.style.width = pct.toFixed(2) + "%";'
        self.assertEqual(page.count(needle), 1)
        changed = page.replace(needle, 'bar.style.width = pct.toFixed(1) + "%";')
        bar = next(b for _, _, b in block_instances() if b["type"] == "chart" and b.get("kind") == "bar")
        data = placed(_json(SAMPLE), bar)
        a, b = render_all([(page, data), (changed, data)])
        self.assertRegex(a["markup"], r'style="[^"]*width: \d+\.\d\d%')
        self.assertNotEqual(a["markup"], b["markup"])
        self.assertEqual(re.sub(r' style="[^"]*"', "", a["markup"]), re.sub(r' style="[^"]*"', "", b["markup"]))


@unittest.skipUnless(tt.NODE, "node is required to run the renderers")
class Parity(unittest.TestCase):
    def _compare(self, make_page):
        docs = parity_docs()
        jobs, labels = [], []
        for name, data in docs:
            for view in VIEWS:
                jobs += [(reference_page(view), data), (make_page(view, data), data)]
                labels.append(("%s %s" % (name, view), view))
        results = render_all(jobs)
        bad = []
        for i, (label, view) in enumerate(labels):
            base, got = results[2 * i], results[2 * i + 1]
            got = dict(got, markup=retired_markup(view, got["markup"]))
            if not got["ok"]:
                bad.append("%s: threw %s" % (label, got["error"][:300]))
            elif got["markup"] != base["markup"] or got["rootStyle"] != base["rootStyle"]:
                bad.append("%s: %s" % (label, first_difference(base["markup"], got["markup"])))
        self.assertGreater(len(docs), 40)
        self.assertEqual(bad, [])

    @unittest.skipIf(REFERENCE_IS_BUILT_PAGE, _REDESIGN)
    def test_full_page_renders_like_the_baseline(self):
        self._compare(lambda view, data: OUT / (view + ".html"))

    def test_page_from_parts_renders_like_the_baseline(self):
        self._compare(lambda view, data: assemble(view, json.dumps(data, ensure_ascii=False)))

    def test_full_page_from_parts_renders_like_the_baseline(self):
        self._compare(lambda view, data: assemble(view, json.dumps(data, ensure_ascii=False), full=True))


@unittest.skipUnless(tt.NODE, "node is required to run the renderers")
class Fallback(unittest.TestCase):
    def _compare(self, make_page):
        cases = fallback_cases()
        jobs = []
        for _, block in cases:
            data = placed(_json(SAMPLE), block)
            for view in VIEWS:
                jobs += [(reference_page(view), data), (make_page(view, data), data)]
        results = render_all(jobs)
        bad = []
        for i, (label, _) in enumerate(cases):
            for j, view in enumerate(VIEWS):
                base, got = results[4 * i + 2 * j], results[4 * i + 2 * j + 1]
                got = dict(got, markup=retired_markup(view, got["markup"]))
                if not base["ok"]:
                    bad.append("%s %s: the baseline threw" % (label, view))
                elif not got["ok"] or got["markup"] != base["markup"]:
                    bad.append("%s %s: %s" % (label, view, got["error"] or first_difference(base["markup"], got["markup"])))
        self.assertEqual(bad, [])

    @unittest.skipIf(REFERENCE_IS_BUILT_PAGE, _REDESIGN)
    def test_full_page_draws_odd_blocks_like_the_baseline(self):
        self._compare(lambda view, data: OUT / (view + ".html"))

    def test_page_from_parts_draws_odd_blocks_like_the_baseline(self):
        self._compare(lambda view, data: assemble(view, json.dumps(data, ensure_ascii=False)))


@unittest.skipUnless(tt.NODE, "node is required to run the renderers")
class Closure(unittest.TestCase):
    def test_each_variant_alone_renders_like_the_baseline_in_four_places(self):
        """A page that draws nothing where the baseline draws differs from it, so it fails here too."""
        pages = [p for p in parts_pages() if p[0].startswith(("closure ", "no blocks"))]
        jobs = []
        for label, view, data, page, src in pages:
            jobs += [(reference_page(view), data), (page, data)]
        results = render_all(jobs)
        bad = []
        for i, (label, view, data, page, src) in enumerate(pages):
            base, got = results[2 * i], results[2 * i + 1]
            got = dict(got, markup=retired_markup(view, got["markup"]))
            if not got["ok"]:
                bad.append("%s %s: threw %s" % (label, view, got["error"][:300]))
                continue
            wheres = [SECTION] if view == "tech-prd" else [SLIDE_HERO, SLIDE_ASIDE, APPENDIX]
            places = [w for w in wheres if place_markup(got, view, w) != place_markup(base, view, w)]
            if places or got["markup"] != base["markup"]:
                bad.append("%s %s: differs at %s, %s" % (label, view, places or "the page",
                                                         first_difference(base["markup"], got["markup"])))
        self.assertEqual(bad, [])


# ---- T004: the checks that judge the parts themselves ----

def _part(layer, needs=(), js="", css="", draws=()):
    return {"layer": layer, "needs": list(needs), "draws": list(draws), "js": js, "css": css}


def _synthetic_parts(**changes):
    """A right set of small parts; `changes` replaces whole parts."""
    parts = {
        "core": _part("core", js="(function () {\n  function el(t, c) { return c; }\n  function register(k, f) {}\n"),
        "lib-chart": _part("lib", js="  function fmtPct(v) { return v + '%'; }\n",
                           css=".chart-axis { stroke: red; }\n"),
        "chart-bar": _part("block", ["lib-chart"], draws=["chart/bar"],
                           js='  register("chart/bar", function (b) { return el("div", "chart-axis " + fmtPct(b.v)); });\n',
                           css=".chart-bar { fill: blue; }\n"),
        "chart-line": _part("block", draws=["chart/line"],
                            js='  register("chart/line", function (b) {\n'
                               '    var fmtPct = function (v) { return v; };\n'
                               '    function inner(chart) { return fmtPct(chart); }\n'
                               '    return el("div", "chart-line", inner(b));\n  });\n'),
        "view-board": _part("view", ["lib-chart"], js="  var PLAIN_GAPS = 1;\n  fmtPct(PLAIN_GAPS);\n})();\n"),
    }
    parts.update(changes)
    return parts


class NeedsProofs(unittest.TestCase):
    """Wrong inputs fail "Needs"; right ones pass (contract, table "Checks")."""

    def test_right_parts_pass_with_a_local_named_like_another_parts_function(self):
        self.assertEqual(needs_problems(_synthetic_parts()), [])

    def test_undeclared_helper(self):
        parts = _synthetic_parts(**{"chart-line": _part(
            "block", draws=["chart/line"], js='  register("chart/line", function (b) { return fmtPct(b); });\n')})
        self.assertEqual(needs_problems(parts), ["chart-line uses fmtPct of lib-chart without declaring it"])

    def test_undeclared_class(self):
        parts = _synthetic_parts(**{"chart-line": _part(
            "block", draws=["chart/line"], js='  register("chart/line", function (b) { return el("g", "chart-axis"); });\n')})
        self.assertEqual(needs_problems(parts), ["chart-line uses class chart-axis of lib-chart without declaring it"])

    def test_unused_need(self):
        parts = _synthetic_parts(**{"chart-line": _part(
            "block", ["lib-chart"], draws=["chart/line"], js='  register("chart/line", function (b) { return b; });\n')})
        self.assertEqual(needs_problems(parts), ["chart-line declares an unused need lib-chart"])

    def test_loop(self):
        parts = _synthetic_parts(**{"lib-chart": _part("lib", ["chart-bar"], js="  function fmtPct(v) { return v; }\n"
                                                       "  function bar() { return chartBarHelper(); }\n"),
                                    "chart-bar": _part("block", ["lib-chart"], draws=["chart/bar"],
                                                       js='  function chartBarHelper() { return fmtPct(1); }\n'
                                                          '  register("chart/bar", chartBarHelper);\n')})
        problems = needs_problems(parts)
        self.assertIn("chart-bar is in a loop of needs", problems)
        self.assertIn("lib-chart is in a loop of needs", problems)

    def test_key_registered_twice(self):
        parts = _synthetic_parts(**{"chart-line": _part(
            "block", draws=["chart/line"], js='  register("chart/bar", function (b) { return b; });\n')})
        self.assertEqual(needs_problems(parts), ["key chart/bar registered twice (chart-bar, chart-line)"])

    def test_source_parts_declare_what_they_use(self):
        self.assertEqual(needs_problems(load_source_parts()), [])


class CssReaderProofs(unittest.TestCase):
    def test_comments_strings_and_nested_at_rules(self):
        css = ('/* .gone { a: 1 } */ .q::after { content: "} {"; color: red }\n'
               "@media print { @container s (min-width: 1px) { .a, .b > .c { x: 1;y:2 } } }\n@page { margin: 0 }")
        self.assertEqual(css_rules(css), [
            ((), ".q::after", ('content: "} {"', "color: red")),
            (("@media print", "@container s (min-width: 1px)"), ".a", ("x: 1", "y: 2")),
            (("@media print", "@container s (min-width: 1px)"), ".b > .c", ("x: 1", "y: 2")),
            (("@page",), "", ("margin: 0",))])

    def test_same_rules_divide_is_lists_of_equal_weight_only(self):
        self.assertEqual(same_rule_keys(".a:is(.b, .c) p { x: 1 }"), same_rule_keys(".a.b p { x: 1 } .a.c p { x: 1 }"))
        self.assertEqual(len(same_rule_keys(".a:is(.b, #c) { x: 1 }")), 1)
        self.assertNotEqual(same_rule_keys(".a { x: 1 }"), same_rule_keys(".a { x: 2 }"))


class LeftOutProofs(unittest.TestCase):
    MARKUP = '<div class="c d"><span id="s" data-k="bar"></span></div>'

    def _problems(self, full, kept=""):
        return left_out_problems(full, kept, self.MARKUP)

    def test_selector_that_could_match(self):
        self.assertEqual(self._problems(".a { x: 1 } .c span { x: 2 }", ".a { x: 1 }"), [" .c span"])

    def test_selector_inside_is_with_one_entry_on_the_page(self):
        self.assertEqual(self._problems(".c :where(.zz, .d) { x: 1 }"), [" .c :where(.zz, .d)"])
        self.assertEqual(self._problems(".zz:is(.c, .d) { x: 1 } .c:is(.zz, .yy) { x: 1 }"), [])

    def test_rules_that_are_never_left_out(self):
        self.assertEqual(self._problems(":root { --x: 1 } svg text { x: 1 } @page { margin: 0 }"),
                         [" :root", " svg text", "@page (no selector)"])

    def test_unmet_selectors_may_be_left_out(self):
        self.assertEqual(self._problems(".zz:not(.c) { x: 1 } [data-k=line] { x: 1 } #t { x: 1 } .c:has(> .yy) { x: 1 }"), [])
        self.assertEqual(self._problems("[data-k=bar] { x: 1 }"), [" [data-k=bar]"])


class OnlyWhatIsUsedProofs(unittest.TestCase):
    MANIFEST = {"order": ["core", "lib-chart", "chart-bar", "chart-line", "view-board"], "core": ["core"],
                "views": {"board-deck": {"parts": ["lib-chart", "view-board"], "shell": "shell/board-deck.html"}},
                "variants": {"chart": "kind"}, "defaults": {"chart": "chart/bar"},
                "blocks": {"chart/bar": ["lib-chart", "chart-bar"], "chart/line": ["chart-line"]}, "parts": {}}

    def test_extra_part_on_a_page(self):
        data = {"board": {"slides": [{"blocks": [{"type": "chart", "kind": "bar"}]}]}}
        page = "".join("/* vibebiz part: %s */\n" % p for p in ("core", "lib-chart", "chart-bar", "chart-line", "view-board"))
        self.assertEqual(extra_parts(page, "board-deck", data, self.MANIFEST), ["chart-line"])
        page = page.replace("/* vibebiz part: chart-line */\n", "")
        self.assertEqual(extra_parts(page, "board-deck", data, self.MANIFEST), [])

    def test_extra_part_in_a_manifest_list(self):
        parts = _synthetic_parts()
        self.assertEqual(manifest_list_problems(self.MANIFEST, parts), [])
        m = copy.deepcopy(self.MANIFEST)
        m["blocks"]["chart/line"] = ["lib-chart", "chart-line"]
        self.assertEqual(manifest_list_problems(m, parts),
                         ["blocks chart/line: ['lib-chart', 'chart-line'], expected ['chart-line']"])


class SameRules(unittest.TestCase):
    def _compare(self, page_of):
        for view in VIEWS:
            base = same_rule_keys(page_css(reference_page(view).read_text(encoding="utf-8")))
            got = same_rule_keys(page_css(page_of(view)))
            self.assertEqual(sorted(map(repr, base - got))[:20], [], "%s: rules missing" % view)
            added = {key for key in got - base if key[:2] not in retired_rules(view)}
            self.assertEqual(sorted(map(repr, added))[:20], [], "%s: rules added" % view)

    @unittest.skipIf(REFERENCE_IS_BUILT_PAGE, _REDESIGN)
    def test_full_page_has_the_baseline_rules(self):
        self._compare(lambda view: (OUT / (view + ".html")).read_text(encoding="utf-8"))

    def test_full_page_from_parts_has_the_baseline_rules(self):
        sample = SAMPLE.read_text(encoding="utf-8")
        self._compare(lambda view: assemble(view, sample, full=True))


@unittest.skipUnless(tt.NODE, "node is required to run the renderers")
class LeftOutStyles(unittest.TestCase):
    def test_no_rule_left_off_a_page_could_match_on_it(self):
        sample = SAMPLE.read_text(encoding="utf-8")
        full = {view: page_css(assemble(view, sample, full=True)) for view in VIEWS}
        pages = parts_pages()
        results = render_all([(page, data) for _, _, data, page, _ in pages])
        bad = []
        for (label, view, data, page, _), result in zip(pages, results):
            for problem in left_out_problems(full[view], page_css(page), result["markup"], page):
                bad.append("%s %s: %s" % (label, view, problem))
        self.assertEqual(bad[:30], [])


@unittest.skipUnless(tt.NODE, "node is required to choose the documents the harness can render")
class OnlyWhatIsUsed(unittest.TestCase):
    def test_pages_and_manifest_lists_hold_only_needed_parts(self):
        m = load_manifest()
        bad = manifest_list_problems(m, load_source_parts())
        for label, view, data, page, _ in parts_pages():
            extra = extra_parts(page, view, data, m)
            if extra:
                bad.append("%s %s: %s" % (label, view, extra))
        self.assertEqual(bad[:30], [])


class Safety(unittest.TestCase):
    """Calls test_templates' content policy and data block pattern; adds eval and outside addresses."""

    def test_full_pages(self):
        bad = []
        for view in VIEWS:
            bad += safety_problems((OUT / (view + ".html")).read_text(encoding="utf-8"), view)
        self.assertEqual(bad, [])

    @unittest.skipUnless(tt.NODE, "node is required to choose the documents the harness can render")
    def test_parts_shells_and_pages_from_parts(self):
        m = load_manifest()
        bad = []
        for pid, files in sorted(m["parts"].items()):
            for entry in files.values():
                bad += safety_problems((OUT / "parts" / entry["file"]).read_text(encoding="utf-8"), entry["file"], page=False)
        for view, spec in sorted(m["views"].items()):
            bad += safety_problems((OUT / spec["shell"]).read_text(encoding="utf-8"), spec["shell"],
                                   files=view == "working-page-files")
        for label, view, _, page, _ in parts_pages():
            bad += safety_problems(page, "%s %s" % (label, view))
        self.assertEqual(bad[:30], [])


class Size(unittest.TestCase):
    def test_example_views_are_a_quarter_smaller(self):
        bad = []
        for path in (tt.SHIPPED_EXAMPLE, tt.EXAMPLE_DATA):
            text = path.read_text(encoding="utf-8")
            for view in VIEWS:
                problem = size_problem(view, text, assemble(view, text))
                if problem:
                    bad.append("%s %s" % (path.name if path != tt.SHIPPED_EXAMPLE else "example", problem))
        self.assertEqual(bad, [])


class EmbeddedFonts(unittest.TestCase):  # spec 009 T042, T043 (FR-021, SC-005, SC-006)
    def test_fonts_are_embedded_within_budget_and_renamed(self):
        css = (ROOT / "src" / "templates" / "exports" / "fonts.css").read_text(encoding="utf-8")
        faces = re.findall(r'@font-face \{ font-family: "([^"]+)"; font-style: normal; font-weight: (\d+);', css)
        self.assertEqual(faces, [("Be Vietnam Pro", "600"), ("Be Vietnam Pro", "700"), ("VB Sans", "400"), ("VB Sans", "600")])
        self.assertEqual(len(re.findall(r"src: url\(data:font/woff2?;base64,[A-Za-z0-9+/=]+\) format\(\"woff2?\"\)", css)), 4)
        self.assertNotRegex(css, r"font-family: \"[^\"]*Plex")
        text = tt.SHIPPED_EXAMPLE.read_text(encoding="utf-8")
        for view in VIEWS:
            page = assemble(view, text)
            self.assertLessEqual(font_bytes(page), FONT_BUDGET, view)
            self.assertGreater(font_bytes(page), 0, view)
            self.assertIn("font-src data:", CSP_RE.findall(page)[0])
            if view in VIEW_BUDGET:
                self.assertLessEqual(len(page.encode("utf-8")), VIEW_BUDGET[view], view)

    def test_font_step_skips_without_pyftsubset(self):
        import io, contextlib
        from unittest import mock
        err = io.StringIO()
        with mock.patch.object(build_templates.shutil, "which", return_value=None), contextlib.redirect_stderr(err):
            self.assertEqual(build_templates.subset_fonts(Path(tempfile.mkdtemp())), 0)
        self.assertIn("pyftsubset (fontTools) is not installed; skipped", err.getvalue())


class ReferenceCommand(unittest.TestCase):
    def test_reference_command_makes_the_builds_page(self):
        commands = reference_commands(PACKAGE_MD.read_text(encoding="utf-8"))
        self.assertEqual(len(commands), 1, "core/package.md section 7 needs one reference command block")
        data_text = tt.SHIPPED_EXAMPLE.read_text(encoding="utf-8")
        for view in VIEWS:
            with tempfile.TemporaryDirectory(dir=TMP) as work:
                got = _lines(run_reference(commands[0], view, tt.SHIPPED_EXAMPLE, work))
            want = _lines(assemble(view, data_text))
            at = next((i for i, (a, b) in enumerate(zip(want, got)) if a != b), min(len(want), len(got)))
            self.assertEqual(got, want, "%s differs at line %d: %r" % (view, at, (got[at:at + 1], want[at:at + 1])))


class Drift(unittest.TestCase):
    def test_build_check_passes(self):
        run = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_templates.py"), "--check"],
                             capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stderr[-2000:])

    def test_parts_and_shell_hold_only_the_manifests_files(self):
        self.assertEqual(generated_file_problems(), [])


# ---- The working page (plan-2-working-page.md, "Checks and evals") ----

STAGES = ("after-intake", "after-round", "every-block")
NOT_LOADED_VI = "Không tải được phần này của trang."
FIGURES_LOST_VI = "Không tải được bảng số liệu"
BADGE_EST = 'class="badge-est"'


def working_text(folder):
    """The page data of a view folder, joined as core/package.md §7 step 4 joins it."""
    page = _json(folder / "page.json")
    ids = [b for topic in page["topics"] for b in topic["blocks"]]
    return json.dumps({"page": page, "figures": _json(folder / "figures.json"),
                       "blocks": {b: _json(folder / "blocks" / (b + ".json")) for b in ids}}, ensure_ascii=False)


_copies = []


def working_copy(stage, change):
    """A copy of a fixture folder in TMP after `change(folder)`, which edits its files in place."""
    folder = TMP / ("working-%d-%s" % (len(_copies), stage))
    _copies.append(folder)
    shutil.copytree(WORKING / stage, folder)
    change(folder)
    return folder


def edit_json(path, fn):
    """Load a JSON file, let `fn` change the value in place, and write it back."""
    value = _json(path)
    fn(value)
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


_jobs_made = []


def render_working(jobs):
    """jobs: (page text, data text, folder or None[, names that never answer[, names that answer late]]), the
    folder for the several-file page's loader. One node process; results with styles, and the files the loader
    asked for."""
    listing = []
    for page, data_text, folder, *slow in jobs:
        _jobs_made.append(1)
        dpath = TMP / ("working-data-%d.json" % len(_jobs_made))
        dpath.write_text(data_text, encoding="utf-8")
        job = {"page": str(_page_path(page)), "data": str(dpath)}
        if folder:
            job["folder"] = str(folder)
        if slow and slow[0]:
            job["hang"] = slow[0]
        if len(slow) > 1:
            job["late"] = slow[1]
        listing.append(job)
    jpath = TMP / "working-jobs.json"
    jpath.write_text(json.dumps(listing), encoding="utf-8")
    out = subprocess.run([tt.NODE, str(tt.HARNESS), "--batch", str(jpath), "--styles"],
                         capture_output=True, text=True, timeout=300)
    if out.returncode:
        raise RuntimeError("render harness failed: %s" % out.stderr[-2000:])
    return json.loads(out.stdout)


def both_pages(folder, data_folder=None):
    """The one-file page (data block) and the several-file page (loader on `folder`), rendered.
    `data_folder` is where the pages' parts come from; by default `folder` itself."""
    data = working_text(data_folder or folder)
    return render_working([(assemble("working-page", data), data, None),
                           (assemble("working-page-files", data), "null", folder)])


def section_of(markup, heading):
    """The markup of the topic section headed `heading`, without its heading."""
    m = re.search(r'<section class="doc-section"(?: id="[^"]*")?><h2>%s</h2>(.*?)</section>' % re.escape(heading), markup, re.S)
    return m.group(1) if m else None


WORKING_PAGE_MD = ROOT / "core" / "working-page.md"


def module_block_names(text):
    """The blocks core/working-page.md §3 lets a working page hold, as (type, kind or None): every backticked
    name in its "`block` is a block of the views" paragraph that is not a topic id; `chart-<kind>` is a chart."""
    para = next(p for p in text.split("\n\n") if p.startswith("`block` is a block of the views"))
    topics = set(re.findall(r"`([a-z]+)`", re.search(r"Topic ids: (.*)", text).group(1)))
    names = set()
    for name in re.findall(r"`([a-z-]+)`", para):
        if name == "block" or name in topics:
            continue
        typ, _, kind = name.partition("-")
        names.add((typ, kind or None))
    return names


def guide_variants(part):
    """The values the `## Variants` section of a part's guide lists; none for "none" or a type with no part of its
    own name (`chart`, whose kinds are parts)."""
    guide = ROOT / "src" / "templates" / "exports" / "parts" / part / "guide.md"
    if not guide.is_file():
        return set()
    text = guide.read_text(encoding="utf-8")
    section = re.search(r"^## Variants\n(.*?)(?=^## )", text, re.S | re.M).group(1)
    return set(re.findall(r"`([a-z-]+)`", section))


class EveryBlockFixture(unittest.TestCase):
    """The working-page fixture `every-block` holds every block and variant the module names (spec 013 T013)."""

    def test_holds_every_block_and_variant_the_module_names(self):
        names = module_block_names(WORKING_PAGE_MD.read_text(encoding="utf-8"))
        self.assertIn(("chart", "line"), names)
        self.assertIn(("meter", None), names)
        data = json.loads(working_text(WORKING / "every-block"))
        held = {(b["block"]["type"], b["block"].get("kind")) for b in data["blocks"].values()}
        forms = {(b["block"]["type"], b["block"].get("form")) for b in data["blocks"].values()}
        for typ, kind in sorted(names, key=str):
            if kind:
                self.assertIn((typ, kind), held)
                continue
            self.assertIn(typ, {t for t, _ in held}, typ)
            for form in guide_variants(typ):
                self.assertIn((typ, form), forms, "%s form %s" % (typ, form))
        # Wrong input: a module naming one more block is not covered.
        self.assertIn(("radar", None), module_block_names(
            WORKING_PAGE_MD.read_text(encoding="utf-8").replace("`tree`", "`tree` or `radar`")))
        self.assertNotIn("radar", {t for t, _ in held})


@unittest.skipUnless(tt.NODE, "node is required to run the renderers")
class WorkingPage(unittest.TestCase):
    """Each check shows it catches one wrong input next to the right one."""

    def test_both_shells_draw_the_same_markup(self):
        for stage in STAGES:
            one, files = both_pages(WORKING / stage)
            self.assertTrue(one["ok"] and files["ok"], (stage, one["error"], files["error"]))
            self.assertEqual(files["markup"], one["markup"], stage)
            self.assertEqual(files["fetched"][0]["url"], "page.json")
            self.assertEqual({r["cache"] for r in files["fetched"]}, {"no-store"})
            topics = _json(WORKING / stage / "page.json")["topics"]
            want = {"page.json", "figures.json"} | {"blocks/%s.json" % b for t in topics for b in t["blocks"]}
            self.assertEqual({r["url"] for r in files["fetched"]}, want)
        # Wrong input: figures.json missing. The loader's page differs, says so, and the rest still stands.
        lost = working_copy("after-round", lambda f: (f / "figures.json").unlink())
        one, files = both_pages(lost, WORKING / "after-round")
        self.assertTrue(files["ok"], files["error"])
        self.assertNotEqual(files["markup"], one["markup"])
        self.assertIn(FIGURES_LOST_VI, files["text"])
        self.assertIn("Kết quả mong muốn và cách đo", files["text"])

    def test_section_list_next_step_link_and_unknown_state(self):  # spec 009 T040, FR-018 to FR-020
        one, _ = both_pages(WORKING / "after-round")
        markup = one["markup"]
        # Four topics plus what is not yet clarified and the figures make six sections: the list shows them.
        nav = re.search(r'<nav class="doc-nav" id="doc-nav" aria-label="Các mục trên trang">(.*?)</nav>', markup, re.S)
        self.assertIsNotNone(nav)
        links = re.findall(r'<a href="#([^"]+)">', nav.group(1))
        self.assertEqual(links, ["wp-topic-1", "wp-topic-2", "wp-topic-3", "wp-topic-4", "sec-open", "sec-figures"])
        # The metadata line links to the next step, which stays the last section (D6).
        meta = re.search(r'<p class="wp-meta" id="wp-meta">(.*?)</p>', markup, re.S).group(1)
        self.assertIn('<a class="wp-next-link" href="#sec-next">Bước tiếp theo</a>', meta)
        self.assertLess(markup.index('id="wp-meta"'), markup.index("<h1"))
        ids = re.findall(r'<section class="doc-section" id="([^"]+)"', markup)
        self.assertEqual(ids[-3:], ["sec-open", "sec-figures", "sec-next"])
        # Fewer than six sections: no list.
        three = working_copy("after-round", lambda f: edit_json(f / "page.json", lambda p: p.update(topics=p["topics"][:3])))
        small, _ = both_pages(three)
        # (the harness drops a bare boolean attribute, so the hidden list is proved on the template and the empty list here)
        self.assertRegex(small["markup"], r'<nav class="doc-nav" id="doc-nav"[^>]*><ol id="toc"></ol></nav>')
        tpl = (build_templates.OUT_DIR / "shell" / "working-page.html").read_text(encoding="utf-8")
        self.assertRegex(tpl, r'<nav class="doc-nav" id="doc-nav" aria-label="[^"]*" hidden>')
        # A state the page does not know shows as unknown.
        odd = working_copy("after-round", lambda f: edit_json(f / "page.json", lambda p: p["topics"][0].update(state="later")))
        page, _ = both_pages(odd)
        self.assertIn('<p class="wp-state is-unknown">Chưa rõ trạng thái</p>', page["markup"])
        # No topic: one sentence.
        none = working_copy("after-round", lambda f: edit_json(f / "page.json", lambda p: p.update(topics=[])))
        empty, _ = both_pages(none)
        self.assertIn("Chưa có chủ đề nào có thông tin.", empty["text"])
        # A figure named in the idea's sentence shows its value, never the raw token (Cowork smoke test 12/12/2026).
        fig = json.loads((WORKING / "after-round" / "figures.json").read_text(encoding="utf-8"))[0]["id"]
        said = working_copy("after-round", lambda f: edit_json(f / "page.json", lambda p: p["idea"].update(sentence="Chuỗi {{" + fig + "}} muốn nhắc khách")))
        for out in both_pages(said):
            sentence = re.search(r'id="idea-sentence"[^>]*>(.*?)</p>', out["markup"], re.S).group(1)
            self.assertIn('data-figure="' + fig + '"', sentence)
            self.assertNotIn("{{", sentence)

    def test_policy_of_each_shell(self):
        m = load_manifest()
        one = (OUT / m["views"]["working-page"]["shell"]).read_text(encoding="utf-8")
        files = (OUT / m["views"]["working-page-files"]["shell"]).read_text(encoding="utf-8")
        self.assertEqual(CSP_RE.findall(one), [tt.EXPECTED_CSP])
        self.assertEqual(CSP_RE.findall(files), [FILES_CSP])
        self.assertEqual(safety_problems(one, "one file"), [])
        self.assertEqual(safety_problems(files, "several files", files=True), [])
        # Wrong input: the several-file shell judged by today's policy fails on its policy and its loader.
        self.assertEqual(len(safety_problems(files, "several files")), 2)
        # The two shells differ only in the policy and the loader.
        back = files.replace(FILES_CSP, tt.EXPECTED_CSP, 1)
        back = re.sub(r"  // Several files:.*?\n  \}\)\(\);\n", "  drawWorking(data, false);\n", back, count=1, flags=re.S)
        self.assertEqual(back, one)
        self.assertNotEqual(files.replace(FILES_CSP, tt.EXPECTED_CSP, 1), one)
        # The several-file page holds null in its data block; the one-file page holds the data.
        data = working_text(WORKING / "after-round")
        self.assertEqual(tt.DATA_SCRIPT_RE.findall(assemble("working-page-files", data)), ["\nnull\n"])
        self.assertEqual(json.loads(tt.DATA_SCRIPT_RE.findall(assemble("working-page", data))[0]), json.loads(data))

    def test_gap_estimate_label_and_missing_figure(self):
        def add_risk(folder):
            edit_json(folder / "page.json", lambda p: p["topics"].append(
                {"id": "risk", "heading": "Rủi ro", "state": "open", "blocks": ["risk-1"]}))
            (folder / "blocks" / "risk-1.json").write_text(json.dumps(
                {"id": "risk-1", "topic": "risk",
                 "block": {"type": "figures", "items": [{"ref": "N-99", "caption": "Tỷ lệ khách hủy nhận tin"}]},
                 "from": [{"field": "spec.md: Rủi ro", "text": "Khách hủy nhận tin"}]}, ensure_ascii=False), encoding="utf-8")
            edit_json(folder / "page.json", lambda p: p.update(next=""))
        folder = working_copy("after-round", add_risk)
        one, files = both_pages(folder)
        self.assertTrue(one["ok"] and files["ok"], (one["error"], files["error"]))
        self.assertEqual(files["markup"], one["markup"])
        risk = section_of(one["markup"], "Rủi ro")
        self.assertIn("chưa làm rõ", risk)
        self.assertNotIn("N-99", one["text"])
        for bad in tt.BAD_TEXT + ("thiếu số liệu",):
            self.assertNotIn(bad, one["text"])
        # Gaps: each open point and an empty next step show the gap badge.
        self.assertGreaterEqual(one["text"].count(tt.GAP_VI), len(_json(folder / "page.json")["open"]) + 1)
        # Estimate label on the estimate (N-03) and kinds of figures.
        self.assertIn(BADGE_EST, section_of(one["markup"], "Chi phí và lợi ích"))
        self.assertIn("đo thực tế", one["text"])
        self.assertIn("giả định", one["text"])
        # Wrong input: the tech review on file takes every estimate label away.
        edit_json(folder / "page.json", lambda p: p["idea"].update(estimate_status="tech-reviewed"))
        reviewed, = render_working([(assemble("working-page", working_text(folder)), working_text(folder), None)])
        self.assertTrue(reviewed["ok"], reviewed["error"])
        self.assertNotIn(BADGE_EST, reviewed["markup"])

    def test_text_from_the_idea_stays_text_and_the_theme_applies(self):
        def odd(folder):
            edit_json(folder / "page.json", lambda p: (p["idea"].update(title="<img src=x onerror=alert(1)></script>"),
                                                       p.update(theme={"light": {"accent": "#1f5f8b"}})))
        folder = working_copy("after-intake", odd)
        page = assemble("working-page", working_text(folder))
        self.assertNotIn("<", tt.DATA_SCRIPT_RE.findall(page)[0])
        r, = render_working([(page, working_text(folder), None)])
        self.assertTrue(r["ok"], r["error"])
        self.assertNotIn("<img", r["markup"])
        # The harness writes a text node's "<" as "&lt;" and leaves ">" as it is.
        self.assertIn("&lt;img src=x onerror=alert(1)>&lt;/script>", r["markup"])
        self.assertIn("--brand-accent-light", r["rootStyle"])
        # Wrong input: the fixture without a theme sets no brand token.
        plain, = render_working([(assemble("working-page", working_text(WORKING / "after-intake")),
                                  working_text(WORKING / "after-intake"), None)])
        self.assertNotIn("--brand-accent-light", plain["rootStyle"])

    def test_english_texts_follow_the_idea_language(self):
        folder = working_copy("after-round", lambda f: edit_json(f / "page.json", lambda p: p["idea"].update(language="en")))
        r, = render_working([(assemble("working-page", working_text(folder)), working_text(folder), None)])
        self.assertTrue(r["ok"], r["error"])
        for text in ("Work in progress, not the version to present", "Figures so far", "What comes next", "Not yet clarified"):
            self.assertIn(text, r["text"])
        self.assertNotIn("Bản đang làm", r["text"])

    def test_closure_every_block_drawn_with_only_its_parts(self):
        jobs, labels = [], []
        for stage in STAGES:
            data = json.loads(working_text(WORKING / stage))
            for topic in data["page"]["topics"]:
                for bid in topic["blocks"]:
                    alone = {"page": dict(data["page"], topics=[{"id": "x", "heading": "H", "state": "open", "blocks": [bid]}]),
                             "figures": data["figures"], "blocks": {bid: data["blocks"][bid]}}
                    text = json.dumps(alone, ensure_ascii=False)
                    jobs.append((assemble("working-page", text), text, None))
                    labels.append("%s %s" % (stage, bid))
            jobs.append((assemble("working-page", json.dumps(data, ensure_ascii=False)), json.dumps(data, ensure_ascii=False), None))
            labels.append(stage)
        # Wrong input: a page without its view part throws.
        data = working_text(WORKING / "after-intake")
        page = assemble("working-page", data)
        own = (OUT / "parts" / load_manifest()["parts"]["view-working"]["js"]["file"]).read_text(encoding="utf-8").rstrip("\n")
        jobs.append((page.replace(own, ""), data, None))
        results = render_working(jobs)
        self.assertFalse(results.pop()["ok"])
        for label, r in zip(labels, results):
            self.assertTrue(r["ok"], "%s: %s" % (label, r["error"]))
            self.assertNotIn(NOT_LOADED_VI, r["text"], label)
            if label not in STAGES:
                drawn = section_of(r["markup"], "H")
                self.assertIsNotNone(drawn, label)
                self.assertTrue(re.sub(r'^<p class="wp-state">[^<]*</p>', "", drawn).strip(), label)

    def test_reference_command_makes_the_builds_page(self):
        commands = reference_commands(PACKAGE_MD.read_text(encoding="utf-8"))
        self.assertEqual(len(commands), 1)
        for stage in STAGES:
            folder = WORKING / stage
            for view in WORKING_VIEWS:
                with tempfile.TemporaryDirectory(dir=TMP) as work:
                    got = run_reference(commands[0], view, folder, work)
                self.assertEqual(got, build_templates.assemble(view, build_templates.working_data(folder)), (stage, view))
                self.assertEqual(got, assemble(view, working_text(folder)), (stage, view))
        # Wrong input: the command's page for one stage is not the build's page for the other.
        with tempfile.TemporaryDirectory(dir=TMP) as work:
            got = run_reference(commands[0], "working-page", WORKING / "after-intake", work)
        self.assertNotEqual(got, build_templates.assemble("working-page", build_templates.working_data(WORKING / "after-round")))

    def test_loader_reports_files_of_the_wrong_shape(self):
        data = working_text(WORKING / "after-round")
        page = assemble("working-page-files", data)
        cases = [(lambda f: (f / "figures.json").write_text("{}", encoding="utf-8"), FIGURES_LOST_VI),
                 (lambda f: (f / "blocks" / "cost-1.json").write_text('{"block": {}}', encoding="utf-8"), NOT_LOADED_VI),
                 (lambda f: (f / "figures.json").write_text("[{}]", encoding="utf-8"), FIGURES_LOST_VI),
                 (lambda f: (f / "figures.json").write_text('[{"id": "N-02"}]', encoding="utf-8"), FIGURES_LOST_VI),
                 (lambda f: (f / "figures.json").write_text('[{"id": "N-02", "value": " "}]', encoding="utf-8"), FIGURES_LOST_VI),
                 (lambda f: (f / "figures.json").write_text('[{"id": "N-02", "value": 8}]', encoding="utf-8"), FIGURES_LOST_VI),
                 (lambda f: (f / "blocks" / "cost-1.json").write_text('{"block": {"type": ""}}', encoding="utf-8"), NOT_LOADED_VI),
                 (lambda f: (f / "page.json").write_text("{}", encoding="utf-8"), "Không tải được dữ liệu của trang này.")]
        jobs = [(page, "null", working_copy("after-round", change)) for change, _ in cases]
        for r, (_, notice) in zip(render_working(jobs), cases):
            self.assertTrue(r["ok"], r["error"])
            self.assertIn(notice, r["text"])
        good, = render_working([(page, "null", WORKING / "after-round")])
        for _, notice in cases:
            self.assertNotIn(notice, good["text"])

    def test_every_stored_digit_shows(self):
        def shown(value, unit, bar):
            def change(folder):
                edit_json(folder / "figures.json", lambda fs: fs[0].update(value=value, unit=unit))
                if bar:
                    ref = _json(folder / "figures.json")[0]["id"]
                    edit_json(folder / "blocks" / "cost-1.json", lambda b: b.update(block={
                        "type": "chart", "kind": "bar", "title": "T", "items": [{"ref": ref, "caption": "A"}]}))
            text = working_text(working_copy("after-round", change))
            r, = render_working([(assemble("working-page", text), text, None)])
            self.assertTrue(r["ok"], r["error"])
            return r["text"]
        for value, unit, want, bar in ((0.0004, "%", "0,0004%", False), (4e-13, "%", "0,0000000000004%", False),
                                       (4.4e-13, "%", "0,00000000000044%", False),
                                       (1234567890123451, "đ", "1.234.567.890.123.451 đ", False),
                                       (1234567890123452, "đ", "1.234.567.890.123.452 đ", True),
                                       (1000000.05, "đ", "1,00000005 triệu đ", True),
                                       (180040000, "đ", "180,04 triệu đ", True)):
            self.assertIn(want, shown(value, unit, bar))
        self.assertNotIn("180,04", shown(180000000, "đ", True))

    def test_totals_keep_the_digits_of_their_parts(self):
        waterfall = {"type": "chart", "kind": "waterfall", "title": "T", "items": [
            {"ref": "{0}", "label": "A", "role": "start"}, {"ref": "{1}", "label": "B", "role": "delta"}]}
        stacked = {"type": "chart", "kind": "stacked", "mode": "absolute", "title": "T",
                   "series": [{"label": "S1"}, {"label": "S2"}], "categories": [{"label": "C", "refs": ["{0}", "{1}"]}]}
        slope = {"type": "chart", "kind": "slope", "title": "T",
                 "items": [{"label": "A", "from_ref": "{0}", "to_ref": "{1}"}]}
        for a, b, unit, total, diff in (
                (0.1, 0.2, "USD", "0,3 USD", "+0,1 USD"), (0.0004, 0.0003, "%", "0,0007%", "-0,0001 "),
                (4e-13, 1e-13, "%", "0,0000000000005%", "-0,0000000000003 "),
                (100.1, -100, "USD", "0,1 USD", "-200,1 USD"),
                (180000000, 180040000.5, "đ", "360.040.000,5 đ", "+40.000,5 đ"),
                (100000000000000.03, -100000000000000.02, "USD", "0,01 USD", "— "),
                (1.0000000000000004, 1.0000000000000007, "%", "— ", "+0,0000000000000003 "),
                (1e21, 1, "USD", "— ", "— ")):
            for block, want in ((waterfall, total), (stacked, total), (slope, diff)):
                def change(folder):
                    edit_json(folder / "figures.json", lambda fs: [
                        fs[i].update(value=v, unit=unit) for i, v in enumerate((a, b))])
                    ids = [f["id"] for f in _json(folder / "figures.json")[:2]]
                    filled = json.loads(json.dumps(block).replace("{0}", ids[0]).replace("{1}", ids[1]))
                    edit_json(folder / "blocks" / "cost-1.json", lambda x: x.update(block=filled))
                text = working_text(working_copy("after-round", change))
                r, = render_working([(assemble("working-page", text), text, None)])
                self.assertTrue(r["ok"], r["error"])
                self.assertIn(" " + want, r["text"], (block["kind"], a, b))
                self.assertNotIn(" 0%", r["text"], (block["kind"], a, b))

    def test_shares_do_not_follow_the_rounded_total(self):
        def change(folder):
            edit_json(folder / "figures.json", lambda fs: [
                fs[i].update(value=v, unit="USD") for i, v in enumerate((0.11, 0.29))])
            ids = [f["id"] for f in _json(folder / "figures.json")[:2]]
            edit_json(folder / "blocks" / "cost-1.json", lambda x: x.update(block={
                "type": "chart", "kind": "stacked", "mode": "percent", "title": "T",
                "series": [{"label": "S1"}, {"label": "S2"}], "categories": [{"label": "C", "refs": ids}]}))
        text = working_text(working_copy("after-round", change))
        r, = render_working([(assemble("working-page", text), text, None)])
        self.assertTrue(r["ok"], r["error"])
        self.assertIn("(28%)", r["text"])

    def test_one_file_page_names_malformed_figures_and_an_empty_block_type(self):  # follow-up 8
        def change(folder):
            edit_json(folder / "figures.json", lambda fs: fs[0].pop("unit"))
            first = _json(folder / "page.json")["topics"][0]["blocks"][0]
            edit_json(folder / "blocks" / (first + ".json"), lambda x: x["block"].update(type=""))
        folder = working_copy("after-round", change)
        one, files = both_pages(folder)
        self.assertTrue(one["ok"] and files["ok"], (one["error"], files["error"]))
        self.assertIn("Không tải được bảng số liệu", files["text"])
        self.assertIn("Không tải được phần này của trang", files["text"])
        self.assertEqual(one["markup"], files["markup"])

    def test_a_read_that_never_answers_gives_up_and_names_what_it_lost(self):  # follow-up 10
        folder = WORKING / "after-round"
        data = working_text(folder)
        block = _json(folder / "page.json")["topics"][0]["blocks"][0]
        r, = render_working([(assemble("working-page-files", data), "null", folder,
                              ["figures.json", "blocks/%s.json" % block])])
        self.assertTrue(r["ok"], r["error"])
        self.assertIn("Không tải được bảng số liệu", r["text"])
        self.assertIn("Không tải được phần này của trang", r["text"])
        self.assertIn(_json(folder / "page.json")["topics"][-1]["heading"], r["text"])

    def test_a_late_answer_is_called_off_and_leaves_the_page_as_drawn(self):  # PR 80 security review
        folder = WORKING / "after-round"
        data = working_text(folder)
        block = _json(folder / "page.json")["topics"][0]["blocks"][0]
        slow = ["figures.json", "blocks/%s.json" % block]
        page = assemble("working-page-files", data)
        hung, late = render_working([(page, "null", folder, slow), (page, "null", folder, [], slow)])
        self.assertTrue(hung["ok"] and late["ok"], (hung["error"], late["error"]))
        aborted = {r["url"]: r["aborted"] for r in late["fetched"]}
        self.assertEqual({u for u, a in aborted.items() if a}, set(slow))
        self.assertIn("Không tải được bảng số liệu", late["text"])
        self.assertEqual(late["markup"], hung["markup"])

    def test_figure_names_head_their_rows(self):  # follow-up 9: a screen reader names each figure's row
        text = working_text(working_copy("after-round", lambda folder: None))
        r, = render_working([(assemble("working-page", text), text, None)])
        self.assertTrue(r["ok"], r["error"])
        table = re.search(r'<table class="figures-table"[^>]*>.*?</table>', r["markup"], re.S).group(0)
        heads = re.findall(r'<th[^>]*class="wp-fig-name"[^>]*>', table)
        self.assertTrue(heads)
        for head in heads:
            self.assertIn('scope="row"', head)
        self.assertNotIn('<td class="wp-fig-name"', table)

    def test_a_share_too_small_to_round_reads_as_a_bound(self):  # follow-up 7, P11
        def change(folder):
            edit_json(folder / "figures.json", lambda fs: [
                fs[i].update(value=v, unit="USD") for i, v in enumerate((3, 99997))])
            ids = [f["id"] for f in _json(folder / "figures.json")[:2]]
            edit_json(folder / "blocks" / "cost-1.json", lambda x: x.update(block={
                "type": "chart", "kind": "stacked", "mode": "percent", "title": "T",
                "series": [{"label": "S1"}, {"label": "S2"}], "categories": [{"label": "C", "refs": ids}]}))
        text = working_text(working_copy("after-round", change))
        r, = render_working([(assemble("working-page", text), text, None)])
        self.assertTrue(r["ok"], r["error"])
        self.assertIn("(<0,1%)", r["text"])
        self.assertIn("(>99,9%)", r["text"])
        self.assertNotIn("(0%)", r["text"])
        self.assertNotIn("(100%)", r["text"])

    def test_radar_without_a_maximum_names_the_scale_it_uses(self):
        def change(folder):
            edit_json(folder / "figures.json", lambda fs: [
                fs[i].update(value=v, unit="%") for i, v in enumerate((0, 128.0005))])
            ids = [f["id"] for f in _json(folder / "figures.json")[:2]]
            edit_json(folder / "blocks" / "cost-1.json", lambda x: x.update(block={
                "type": "radar", "title": "T", "max_ref": ids[0], "axes": [{"label": a} for a in "ABC"],
                "series": [{"label": "S", "refs": [ids[1]] * 3}]}))
        text = working_text(working_copy("after-round", change))
        r, = render_working([(assemble("working-page", text), text, None)])
        self.assertTrue(r["ok"], r["error"])
        self.assertIn("Thang tối đa: 128,0005 ", r["text"])

    def test_idea_text_that_names_a_part(self):
        folder = working_copy("after-intake", lambda f: edit_json(
            f / "page.json", lambda p: p["idea"].update(title="vibebiz part: text")))
        data = build_templates.working_data(folder)
        page = build_templates.assemble("working-page", data)
        with tempfile.TemporaryDirectory(dir=TMP) as work:
            got = run_reference(reference_commands(PACKAGE_MD.read_text(encoding="utf-8"))[0], "working-page", folder, work)
        self.assertEqual(got, page)

    def test_reference_command_refuses_a_link_in_the_folder(self):
        command = reference_commands(PACKAGE_MD.read_text(encoding="utf-8"))[0]
        with tempfile.TemporaryDirectory(dir=TMP) as work:
            outside = Path(work) / "outside.html"
            outside.write_text("keep", encoding="utf-8")
            (Path(work) / "out").mkdir()
            (Path(work) / "out" / "working-page.html").symlink_to(outside)
            # A link or a second name at the page's place is replaced by the new page, never written through
            # (security review B1 on PR 79).
            run_reference(command, "working-page", WORKING / "after-intake", work)
            self.assertEqual(outside.read_text(encoding="utf-8"), "keep")
            self.assertFalse((Path(work) / "out" / "working-page.html").is_symlink())
        with tempfile.TemporaryDirectory(dir=TMP) as work:
            outside = Path(work) / "outside.html"
            outside.write_text("keep", encoding="utf-8")
            (Path(work) / "out").mkdir()
            (Path(work) / "out" / "working-page.html").hardlink_to(outside)
            run_reference(command, "working-page", WORKING / "after-intake", work)
            self.assertEqual(outside.read_text(encoding="utf-8"), "keep")
            self.assertEqual((Path(work) / "out" / "working-page.html").stat().st_nlink, 1)
        with tempfile.TemporaryDirectory(dir=TMP) as work:
            outside = Path(work) / "figures.json"
            shutil.copyfile(WORKING / "after-intake" / "figures.json", outside)

            def link(folder):
                (folder / "figures.json").unlink()
                (folder / "figures.json").symlink_to(outside)
            with self.assertRaisesRegex(AssertionError, "a link in the idea's folder"):
                run_reference(command, "working-page", working_copy("after-intake", link), work)

    def test_cleanup_removes_only_plain_part_names(self):
        with tempfile.TemporaryDirectory(dir=TMP) as work:
            (Path(work) / "parts").mkdir()
            names = ["old-block.js", "old-block.tech.css", "../../keep.js", "sub/x.js", "/keep.js"]
            (Path(work) / "parts" / "manifest.json").write_text(json.dumps(
                {"parts": {"p%d" % i: {"js": {"file": name}} for i, name in enumerate(names)}}), encoding="utf-8")
            self.assertEqual(build_templates._previous_files(Path(work)), {"parts/old-block.js", "parts/old-block.tech.css"})

    def test_verify_page_tells_true_from_one(self):
        data = build_templates.working_data(WORKING / "after-round")
        page = build_templates.assemble("working-page", data)
        self.assertEqual(build_templates.verify_page(page, data, "working-page"), [])
        changed = page.replace('"estimate": true', '"estimate": 1', 1)
        self.assertNotEqual(changed, page)
        self.assertIn("the data block differs from the page's data",
                      build_templates.verify_page(changed, data, "working-page"))

    def test_loader_refuses_a_bad_block_id(self):
        def bad_ids(folder):
            edit_json(folder / "page.json", lambda p: p["topics"][0].update(blocks=["problem-1", "../../x-1", "Bad-1"]))
            (folder / "blocks" / "Bad-1.json").write_text((folder / "blocks" / "problem-1.json").read_text(encoding="utf-8"),
                                                          encoding="utf-8")
        folder = working_copy("after-round", bad_ids)
        data = working_text(WORKING / "after-round")
        r, = render_working([(assemble("working-page-files", data), "null", folder)])
        self.assertTrue(r["ok"], r["error"])
        urls = [q["url"] for q in r["fetched"]]
        self.assertIn("blocks/problem-1.json", urls)
        self.assertFalse([u for u in urls if ".." in u or "Bad" in u], urls)
        self.assertEqual(r["text"].count(NOT_LOADED_VI), 2)
        self.assertIn("Cửa hàng chưa có cách nhắc khách cũ", r["text"])
        # The build and the module's command refuse to join such a folder.
        with self.assertRaises(build_templates.PartError):
            build_templates.working_data(folder)
        with tempfile.TemporaryDirectory(dir=TMP) as work, self.assertRaises(AssertionError):
            run_reference(reference_commands(PACKAGE_MD.read_text(encoding="utf-8"))[0], "working-page", folder, work)


if __name__ == "__main__":
    unittest.main()
