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
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

import test_templates as tt
from test_templates import build_templates

ROOT = tt.ROOT
OUT = ROOT / "templates" / "exports"
MANIFEST = OUT / "parts" / "manifest.json"
SAMPLE = ROOT / "src" / "templates" / "exports" / "sample-data.json"
TPL_FIX = tt.HERE / "fixtures" / "templates"
BASELINE = TPL_FIX / "baseline-a48ee14"
GAP_TABLE = TPL_FIX / "blocks_gap_table.json"
VIEWS = ("board-deck", "tech-prd")
PLACEHOLDERS = ("SHARED_CSS", "VIEW_CSS", "SAMPLE_DATA", "SHARED_JS", "VIEW_JS")
PART_COMMENT_RE = re.compile(r"vibebiz part: ([a-z0-9-]+)")

# ---- Expected-failure marks, one per later task ----
# Set to False to see every pending check fail with its own reason (it should name the missing manifest).
MARKS_ON = True


def pending(task, why):
    def mark(fn):
        if not MARKS_ON:
            return fn
        fn.__doc__ = "[expected failure until %s: %s] %s" % (task, why, fn.__doc__ or "")
        return unittest.expectedFailure(fn)
    return mark


T007 = pending("T007", "no parts, shells or manifest yet")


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
    content["SAMPLE_DATA"] = data_text.rstrip("\n").replace("<", "\\u003c")
    shell = (out / m["views"][view]["shell"]).read_text(encoding="utf-8")
    for name in PLACEHOLDERS:
        if shell.count("{{%s}}" % name) != 1:
            raise AssertionError("%s: placeholder {{%s}} occurs %d times" % (view, name, shell.count("{{%s}}" % name)))
    page = re.sub(r"\{\{(%s)\}\}" % "|".join(PLACEHOLDERS), lambda mt: content[mt.group(1)], shell)
    problems = read_back(page, data_text, placed, shell)
    if problems:
        raise AssertionError("%s read-back: %s" % (view, "; ".join(problems)))
    return page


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
    comments = PART_COMMENT_RE.findall(page)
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
                jobs += [(baseline_page(view), data), (make_page(view, data), data)]
                labels.append("%s %s" % (name, view))
        results = render_all(jobs)
        bad = []
        for i, label in enumerate(labels):
            base, got = results[2 * i], results[2 * i + 1]
            if not got["ok"]:
                bad.append("%s: threw %s" % (label, got["error"][:300]))
            elif got["markup"] != base["markup"] or got["rootStyle"] != base["rootStyle"]:
                bad.append("%s: %s" % (label, first_difference(base["markup"], got["markup"])))
        self.assertGreater(len(docs), 40)
        self.assertEqual(bad, [])

    def test_full_page_renders_like_the_baseline(self):
        self._compare(lambda view, data: OUT / (view + ".html"))

    @T007
    def test_page_from_parts_renders_like_the_baseline(self):
        self._compare(lambda view, data: assemble(view, json.dumps(data, ensure_ascii=False)))

    @T007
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
                jobs += [(baseline_page(view), data), (make_page(view, data), data)]
        results = render_all(jobs)
        bad = []
        for i, (label, _) in enumerate(cases):
            for j, view in enumerate(VIEWS):
                base, got = results[4 * i + 2 * j], results[4 * i + 2 * j + 1]
                if not base["ok"]:
                    bad.append("%s %s: the baseline threw" % (label, view))
                elif not got["ok"] or got["markup"] != base["markup"]:
                    bad.append("%s %s: %s" % (label, view, got["error"] or first_difference(base["markup"], got["markup"])))
        self.assertEqual(bad, [])

    def test_full_page_draws_odd_blocks_like_the_baseline(self):
        self._compare(lambda view, data: OUT / (view + ".html"))

    @T007
    def test_page_from_parts_draws_odd_blocks_like_the_baseline(self):
        self._compare(lambda view, data: assemble(view, json.dumps(data, ensure_ascii=False)))


@unittest.skipUnless(tt.NODE, "node is required to run the renderers")
class Closure(unittest.TestCase):
    @T007
    def test_each_variant_alone_renders_like_the_baseline_in_four_places(self):
        """A page that draws nothing where the baseline draws differs from it, so it fails here too."""
        pages = [p for p in parts_pages() if p[0].startswith(("closure ", "no blocks"))]
        jobs = []
        for label, view, data, page, src in pages:
            jobs += [(baseline_page(view), data), (page, data)]
        results = render_all(jobs)
        bad = []
        for i, (label, view, data, page, src) in enumerate(pages):
            base, got = results[2 * i], results[2 * i + 1]
            if not got["ok"]:
                bad.append("%s %s: threw %s" % (label, view, got["error"][:300]))
                continue
            wheres = [SECTION] if view == "tech-prd" else [SLIDE_HERO, SLIDE_ASIDE, APPENDIX]
            places = [w for w in wheres if place_markup(got, view, w) != place_markup(base, view, w)]
            if places or got["markup"] != base["markup"]:
                bad.append("%s %s: differs at %s, %s" % (label, view, places or "the page",
                                                         first_difference(base["markup"], got["markup"])))
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
