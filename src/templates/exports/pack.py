#!/usr/bin/env python3
"""vibebiz pack command (spec 009, FR-031): the mechanical steps of packaging, run in one command.

    python3 pack.py --idea <idea folder> [--draft]
    python3 pack.py --verify --idea <idea folder>
    python3 pack.py --view <view> --data <data.json | working page folder> --out <page>

--idea reads <idea>/exports/data.json as the model wrote it and:
  1. fills, only where the data leaves them out, a block's `type` and its form or kind from the card its
     `framework` names (parts/framework-map.json), and `board.frameworks` from the slides' `frameworks[]` (spec 011);
     with --draft it sets `idea.draft` to true; `layout` and `composition` are left as they are (spec 013 FR-013);
  2. writes data.json back when step 1 changed it, then runs the package check on the idea folder;
  3. when the check passes, makes exports/board-deck.html from exports/deck.src.html (deck.py), and, only when the
     data has `tech` (the user chose the tech document), exports/tech-prd.html from exports/doc.src.html (doc.py),
     and reads each back (core/package.md section 7); a stop in either source writes neither page. A page whose
     source is missing is not written: a `design:` line names the source, and for the document one `item:` line per
     text token follows (spec 013 FR-012); these lines are not findings. It never removes a file: an older page
     stays, and without `tech` an older exports/tech-prd.html stays and a `note:` line says so.
It never writes content: a field the data leaves empty stays empty and shows as a gap.

--verify --idea writes nothing: it makes each page again in memory from exports/data.json and its designed source as
they stand and compares it with the page on disk (core/package.md section 8). A page that differs or is missing is
`page-edited: <view> ...`, a missing source is its `design:` line, and either ends with a `stop:` line, exit 1; pages
that match are `ok <view> <bytes>`, exit 0.

--view makes one page, also the working page (core/working-page.md section 5), with the same link checks; the board
deck and the tech document only from their source beside the data, else a `design:` line, nothing written, exit 1.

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
BLOCK_ID_RE = re.compile(r"[a-z]+-[0-9]+")
DATA_RE = re.compile(r'<script type="application/json" id="vibebiz-data">(.*?)</script>', re.S)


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
    None when that source is not written yet."""
    if not exists(DECK_SOURCE, exports):
        return None
    refs = {fig for fig, _ in checks()._refs_in(json.loads(raw)["board"])}
    return module("deck").build(exports.read(DECK_SOURCE), raw, read(HERE / "parts" / "core.shared.css"), refs)


def documented(raw, exports):
    """(page or None, stops, notes) for the document designed in exports/doc.src.html (spec 013), or None when the
    data has no tech view or that source is not written yet."""
    data = json.loads(raw)
    if "tech" not in data or not exists(DOC_SOURCE, exports):
        return None
    refs = {fig for fig, _ in checks()._refs_in(data["tech"])}
    return module("doc").build(exports.read(DOC_SOURCE), raw, read(HERE / "parts" / "core.shared.css"), refs)


def to_design(raw, source, items=True):
    """The lines that ask for the design of the page made from `source`: its `design:` line and, for the document
    and when `items`, one `item:` line per text token it must place."""
    lines = ["design: exports/%s is not written yet" % source]
    if source == DOC_SOURCE and items:
        data = json.loads(raw)
        words = "vi" if str(data["idea"].get("language", "vi")).lower().startswith("vi") else "en"
        lines += ["item: {{%s}}" % key for key in module("doc").records(data["tech"], words)]
    return lines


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
    """(size, notes) of the one page written to `out`; size None when the page's designed source is not written
    yet, nothing is written, and notes are its `design:` line."""
    design = None
    if view in VIEWS:
        folder, name = os.path.split(os.path.abspath(data_path))
        with Folder(folder) as beside:
            text = beside.read(name)
            data = load(text, data_path)
            if not isinstance(data, dict) or VIEWS[view][0] not in data:
                raise Stop("data.json has no %s view, so there is no %s page to make" % (VIEWS[view][0], view))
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
        if design is None:
            return None, to_design(text, DECK_SOURCE if view == "board-deck" else DOC_SOURCE, items=False)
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


def fill_from_map(data, pc, fmap, variants):
    """Fill a block's left-out type, and form or kind, from the map. Returns (changed, findings)."""
    changed, found = False, []
    board = (data.get("board") or {}).get("slides") if isinstance(data.get("board"), dict) else None
    tech = (data.get("tech") or {}).get("sections") if isinstance(data.get("tech"), dict) else None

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
        for block in slide.get("blocks") or () if isinstance(slide.get("blocks"), list) else ():
            fill_block(block, "slide %s" % slide.get("n"))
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
        name = view + ".html"
        if design is None:
            lines += to_design(text, DECK_SOURCE if view == "board-deck" else DOC_SOURCE, items=False)
            edited = True
            continue
        page = design[0]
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
        lines.append("stop: a page differs from what exports/data.json and its source in exports/ make, or its source "
                     "is not written yet; record the change in the idea's files and package again")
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
    found += problems + (design[1] if design else []) + (document[1] if document else [])
    lines = list(found)
    if problems:
        lines.append("stop: data.json fails the package check; no page written")
        return lines, 1
    sources = ((design, DECK_SOURCE, "board deck"), (document, DOC_SOURCE, "tech document"))
    for made, _, _ in sources:
        lines += made[2] if made else []
    # A page whose source is not written yet is asked for, not made (spec 013 FR-012); asking is not a finding.
    if not design:
        lines += to_design(text, DECK_SOURCE)
    if "tech" in data and not document:
        lines += to_design(text, DOC_SOURCE)
    stopped = [(source, what) for made, source, what in sources if made and made[0] is None]
    if stopped:
        lines += ["stop: exports/%s cannot be made into the %s; no page written" % s for s in stopped]
        return lines, 1
    for view, made in (("board-deck", design), ("tech-prd", document)):
        if made:
            exports.write(view + ".html", made[0])
            lines.append("ok %s %d" % (view, len(made[0].encode("utf-8"))))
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
            if size is None:
                print("\n".join(notes))
                return 1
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
