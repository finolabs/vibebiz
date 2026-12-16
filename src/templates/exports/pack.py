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
EMBEDDED = {}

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
