#!/usr/bin/env python3
"""vibebiz pack command (spec 009, FR-031): the mechanical steps of packaging, run in one command.

    python3 pack.py --idea <idea folder> [--draft]
    python3 pack.py --view <view> --data <data.json | working page folder> --out <page>

--idea reads <idea>/exports/data.json as the model wrote it and:
  1. fills, only where the data leaves them out, a block's `type` and its form or kind from the card its
     `framework` names, and a board slide's `composition` from the first of its frameworks the map places on
     that slide (parts/framework-map.json); with --draft it sets `idea.draft` to true;
  2. writes data.json back when step 1 changed it, then runs the package check on the idea folder;
  3. when the check passes, writes exports/board-deck.html and exports/tech-prd.html from the parts and reads
     each back (core/package.md section 7);
  4. estimates fit: word limits of titles, messages and board tables, and a footer that may not fit its line.
It never writes content: a field the data leaves empty stays empty and shows as a gap.

--view makes one page, also the working page (core/working-page.md section 5), with the same link checks.

Output, the pack summary: one line per finding, `<code>: <slide or section> <detail>`, then `ok <view> <bytes>`
for every page written. Exit 0 with no finding, 1 with findings, 2 when the input cannot be used.
Python 3.10 standard library only; it writes nothing outside the idea folder and the page named.
"""
import argparse
import json
import os
import re
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
# The package check and the frontmatter reader it uses, put here by the build (scripts/build_templates.py) so the
# command needs no file from the repository's scripts/. Empty in the source copy, which loads them from scripts/.
EMBEDDED = {}

VIEWS = {"board-deck": ("board", "slides"), "tech-prd": ("tech", "sections")}
WORKING = ("working-page", "working-page-files")
TOKEN_RE = re.compile(r"\{\{([A-Za-z0-9._-]+)\}\}")
BLOCK_ID_RE = re.compile(r"[a-z]+-[0-9]+")
DATA_RE = re.compile(r'<script type="application/json" id="vibebiz-data">(.*?)</script>', re.S)
# Word limits (core/export-guidelines.md "Word limits"): the hard ceilings.
TITLE_MAX, MESSAGE_MAX, TABLE_ROWS, TABLE_COLS = 20, 35, 5, 4
# Footer estimate (board.css: one 12/16 line, 1087 px beside the page number at the 1280 design): an average
# advance of 6 px a character and 30 px for each key swatch and its gap. The render measures it exactly.
FOOT_WIDTH, CHAR_PX, KEY_PX = 1087, 6.0, 30
FOOT_WORDS = {"vi": ("Nguồn", "Khung", "Ước tính chưa thẩm định"), "en": ("Source", "Frameworks", "Estimate, not tech-reviewed")}


class Stop(Exception):
    """The input cannot be used; nothing more is written."""


def safe(path):
    """The path, when neither it nor its three parent folders is a link (a link in the idea's folder could send a
    write or a read somewhere else)."""
    step = os.path.abspath(path)
    for _ in range(4):
        if os.path.islink(step) and os.path.dirname(step) != "/":
            raise Stop("a link in the idea's folder: %s" % step)
        step = os.path.dirname(step)
    return path


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    safe(path)
    if os.path.exists(path) and os.stat(path).st_nlink != 1:
        raise Stop("the page file is shared with another name: %s" % path)
    with open(path, "w", encoding="utf-8", newline="\n") as out:
        out.write(text)
    if read(path) != text:
        raise Stop("read back: %s differs from what was written" % path)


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


# ---- One page (core/package.md section 7 step 4) ----

def page_text(view, data_path):
    """The text of the page's data: data.json, or the working page's folder joined into {page, figures, blocks}."""
    if view not in WORKING:
        return read(safe(data_path))
    src = str(data_path)
    state = json.loads(read(safe(os.path.join(src, "page.json"))))
    ids = [b for topic in state["topics"] for b in topic["blocks"]]
    if not all(isinstance(b, str) and BLOCK_ID_RE.fullmatch(b) for b in ids):
        raise Stop("block ids are not of the form <topic>-<n>")
    return json.dumps({"page": state, "figures": json.loads(read(safe(os.path.join(src, "figures.json")))),
                       "blocks": {b: json.loads(read(safe(os.path.join(src, "blocks", b + ".json")))) for b in ids}},
                      ensure_ascii=False)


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
    page, _ = assemble(view, page_text(view, data_path))
    write(out, page)
    return len(page.encode("utf-8"))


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
    """Fill left-out type, form or kind, and composition, from the map. Returns (changed, findings)."""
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
        where = "slide %s" % slide.get("n")
        for block in slide.get("blocks") or () if isinstance(slide.get("blocks"), list) else ():
            fill_block(block, where)
        if slide.get("n") == "appendix" or "composition" in slide:
            continue
        cards = [c for c in (card_of(e, pc, fmap) for e in slide.get("frameworks") or ()
                             if isinstance(slide.get("frameworks"), list)) if c]
        named = [e for e in slide.get("frameworks") or () if card_of(e, pc, fmap) is None] \
            if isinstance(slide.get("frameworks"), list) else []
        here = [c for c in cards if slide.get("n") in fmap[c]["slides"]] or cards
        if here:
            slide["composition"] = fmap[here[0]]["composition"]
            changed = True
        elif named:
            found.append("map: %s %r has no framework-map entry; the layout follows the hero" % (where, _name(named[0])))
    for section in tech if isinstance(tech, list) else ():
        if isinstance(section, dict) and isinstance(section.get("content"), list):
            for block in section["content"]:
                fill_block(block, "section %s" % section.get("id"))
    return changed, found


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
    pending = idea.get("estimate_status") != "tech-reviewed"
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
        names = [str(_name(e)) for e in slide.get("frameworks") or () if _name(e)] \
            if isinstance(slide.get("frameworks"), list) else []
        line = ""
        if sources:
            line = words[0] + ": " + "; ".join(sources)
        if names:
            line += ("; " if line else "") + words[1] + ": " + "; ".join(names)
        px = len(line) * CHAR_PX
        if pending and any((figures.get(fid) or {}).get("estimate") is True for fid in refs):
            px += len(words[2]) * CHAR_PX + KEY_PX
        if px > FOOT_WIDTH:
            found.append("fit: %s footer may run past its one line, about %d px over; shorten a source or group "
                         "sources by publication" % (where, px - FOOT_WIDTH))
    return found


def pack(idea, draft=False):
    """The summary lines and the exit code for one idea folder."""
    idea = os.path.abspath(idea)
    exports = os.path.join(idea, "exports")
    data_path = os.path.join(exports, "data.json")
    safe(data_path)
    if not os.path.isfile(data_path):
        raise Stop("%s does not exist; write data.json first" % data_path)
    try:
        data = json.loads(read(data_path))
    except ValueError as err:
        raise Stop("data.json is not valid JSON (%s)" % err) from err
    if not isinstance(data, dict):
        raise Stop("data.json is not an object")
    pc = checks()
    fmap = json.loads(read(HERE / "parts" / "framework-map.json"))
    variants = json.loads(read(HERE / "parts" / "manifest.json"))["variants"]
    changed, found = fill_from_map(data, pc, fmap, variants)
    if draft and isinstance(data.get("idea"), dict) and data["idea"].get("draft") is not True:
        data["idea"]["draft"] = True
        changed = True
    if changed:
        write(data_path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    problems = pc.check_path(idea, new_export=True)
    waiting = "links-mismatch: exports/links.md is missing"
    if waiting in problems and not os.path.exists(os.path.join(exports, "links.md")):
        problems = [p for p in problems if p != waiting]
        found.append("links: exports/links.md is not written yet; run pack again after section 10 writes it")
    found += problems + fit(data, pc)
    lines = list(found)
    if problems:
        lines.append("stop: data.json fails the package check; no page written")
        return lines, 1
    for view in VIEWS:
        size = make_page(view, data_path, os.path.join(exports, view + ".html"))
        lines.append("ok %s %d" % (view, size))
    return lines, 1 if found else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="vibebiz pack command", allow_abbrev=False)
    parser.add_argument("--idea", help="the idea folder: map, check, write both views, estimate fit")
    parser.add_argument("--draft", action="store_true", help="mark the set as a draft")
    parser.add_argument("--view", help="make one page: board-deck, tech-prd, working-page or working-page-files")
    parser.add_argument("--data", help="with --view: the data.json, or the working page's folder")
    parser.add_argument("--out", help="with --view: the page to write")
    args = parser.parse_args(argv)
    try:
        if args.view:
            if not (args.data and args.out) or args.idea:
                parser.error("--view needs --data and --out, and no --idea")
            print("ok %s %d" % (args.view, make_page(args.view, args.data, args.out)))
            return 0
        if not args.idea:
            parser.error("give --idea, or --view with --data and --out")
        lines, code = pack(args.idea, args.draft)
    except (Stop, OSError, ValueError, KeyError) as err:
        print("stop: %s" % err)
        print("stop: %s" % err, file=sys.stderr)
        return 2
    print("\n".join(lines))
    return code


if __name__ == "__main__":
    sys.exit(main())
