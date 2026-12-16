#!/usr/bin/env python3
"""Build the export pages from the parts in src/templates/exports/parts/.

Python 3.10+ standard library only. Development-only build script; everything it writes under
templates/exports/ is tracked in git. The rules are in specs/008-artifact-first/contracts/template-parts.md.

Usage:
    python3 scripts/build_templates.py          # write the full pages, templates/exports/parts/ and shell/
    python3 scripts/build_templates.py --check  # exit 1 if a written file is missing, changed or extra
                                                # (and on a coverage gap)
    python3 scripts/build_templates.py --assemble <page> --data <data.json> --view <board-deck|tech-prd>
    python3 scripts/build_templates.py --verify-page <page> --data <data.json> --view <board-deck|tech-prd>
    python3 scripts/build_templates.py --assemble <page> --data <view folder> --view <working-page|working-page-files>
    python3 scripts/build_templates.py --fonts  # maintainer only: subset the fonts into src/.../fonts.css, then build
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src" / "templates" / "exports"
OUT_DIR = ROOT / "templates" / "exports"
PARTS = "parts"
SHELL = "shell"
MANIFEST = "manifest.json"
FRAMEWORK_MAP = "framework-map.json"
# The nine slide layouts (spec 009 data-model, `board.slides[].composition`).
LAYOUTS = ("hero-side", "hero-full", "split-50", "top-kpi-strip", "bento", "focus-banner",
           "annotated", "title-rail", "statement")

# The core part's shared styles keep their address, src/templates/exports/shared.css (contract, "Source part").
# fonts.css holds the embedded font subsets; --fonts writes it and it is tracked (spec 009 T042).
STYLE_SOURCES = {
    ("core", "shared"): ["shared.css", "fonts.css"],
}

# Embedded fonts (spec 009 FR-021, research R5): Latin and Vietnamese subsets of the OFL sources in assets/fonts/.
# IBM Plex Sans carries the Reserved Font Name "Plex", so its subset is renamed VB Sans in its name table and in CSS.
FONT_DIR = ROOT / "assets" / "fonts"
FONTS_CSS = "fonts.css"
FONT_FACES = (
    ("Be Vietnam Pro", 600, "be-vietnam-pro/BeVietnamPro-SemiBold.ttf", False),
    ("Be Vietnam Pro", 700, "be-vietnam-pro/BeVietnamPro-Bold.ttf", False),
    ("VB Sans", 400, "ibm-plex-sans/IBMPlexSans-Regular.ttf", True),
    ("VB Sans", 600, "ibm-plex-sans/IBMPlexSans-SemiBold.ttf", True),
)
FONT_UNICODES = ("U+0000-00FF,U+0102-0103,U+0110-0111,U+0128-0129,U+0131,U+0152-0153,U+0168-0169,U+01A0-01A1,"
                 "U+01AF-01B0,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,"
                 "U+1EA0-1EF9,U+2000-206F,U+20AB,U+20AC,U+2122,U+2190-2193,U+2212,U+2215,U+2264-2265,U+FEFF,U+FFFD")
# Runs in the interpreter that has fontTools (pyftsubset's own); reads the job as JSON on stdin and prints, per face,
# the flavor and the base64 bytes. WOFF2 needs the brotli module; without it the subset is WOFF (zlib).
_SUBSET_SCRIPT = r"""
import base64, io, json, sys
from fontTools import subset
from fontTools.ttLib import TTFont
job = json.load(sys.stdin)
try:
    import brotli  # noqa: F401
    flavor = "woff2"
except ImportError:
    flavor = "woff"
out = []
for face in job["faces"]:
    font = TTFont(face["path"])
    opts = subset.Options()
    opts.layout_features = ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk"]
    opts.name_IDs = ["*"]
    opts.notdef_outline = True
    opts.hinting = False
    opts.desubroutinize = True
    sub = subset.Subsetter(opts)
    sub.populate(unicodes=subset.parse_unicodes(job["unicodes"]))
    sub.subset(font)
    if face["rename"]:
        for rec in font["name"].names:
            if rec.nameID in (1, 3, 4, 6, 16, 17, 18, 21, 22):
                text = rec.toUnicode()
                new = text.replace("IBM Plex Sans", "VB Sans").replace("IBMPlexSans", "VBSans").replace("Plex", "VB")
                if new != text:
                    rec.string = new
    font.flavor = flavor
    buf = io.BytesIO()
    font.save(buf)
    out.append({"flavor": flavor, "data": base64.b64encode(buf.getvalue()).decode("ascii")})
json.dump(out, sys.stdout)
"""


def subset_fonts(src_dir: Path = None) -> int:
    """Maintainer step: write src/templates/exports/fonts.css from the font sources. Skips, with a message and
    exit status 0, when pyftsubset (fontTools) is not installed; the tracked fonts.css stays as it is."""
    src_dir = src_dir or SRC_DIR
    tool = shutil.which("pyftsubset")
    if not tool:
        print("fonts: pyftsubset (fontTools) is not installed; skipped, the tracked fonts.css is unchanged. "
              "Maintainers: pip install fonttools brotli, then run --fonts again.", file=sys.stderr)
        return 0
    first = Path(tool).read_text(encoding="utf-8", errors="replace").splitlines()[0]
    python = first[2:].strip().split()[0] if first.startswith("#!") else sys.executable
    faces = [{"path": str(FONT_DIR / rel), "rename": rename} for _, _, rel, rename in FONT_FACES]
    missing = [f["path"] for f in faces if not Path(f["path"]).is_file()]
    if missing:
        print("fonts: source files missing (%s); skipped, the tracked fonts.css is unchanged." % ", ".join(missing),
              file=sys.stderr)
        return 0
    run = subprocess.run([python, "-I", "-c", _SUBSET_SCRIPT], input=json.dumps({"faces": faces, "unicodes": FONT_UNICODES}),
                         capture_output=True, text=True, timeout=300)
    if run.returncode != 0:
        print("fonts: the subset step failed; skipped, the tracked fonts.css is unchanged.\n" + run.stderr[-2000:],
              file=sys.stderr)
        return 1
    subsets = json.loads(run.stdout)
    rules = ["/*! Embedded fonts: Be Vietnam Pro 600/700 (SIL Open Font License 1.1) and VB Sans 400/600, a subset of "
             "IBM Plex Sans renamed under its Reserved Font Name \"Plex\" (SIL Open Font License 1.1). Latin and "
             "Vietnamese subsets; credits in THIRD_PARTY_LICENSES.md. Written by scripts/build_templates.py --fonts. */"]
    for (family, weight, _, _), sub in zip(FONT_FACES, subsets):
        rules.append('@font-face { font-family: "%s"; font-style: normal; font-weight: %d; font-display: swap; '
                     'src: url(data:font/%s;base64,%s) format("%s"); }'
                     % (family, weight, sub["flavor"], sub["data"], sub["flavor"]))
    (src_dir / FONTS_CSS).write_text("\n".join(rules) + "\n", encoding="utf-8")
    flavors = sorted({sub["flavor"] for sub in subsets})
    print("fonts: wrote %s (%d bytes, %s)%s" % (FONTS_CSS, (src_dir / FONTS_CSS).stat().st_size, "/".join(flavors),
          "" if flavors == ["woff2"] else "; WOFF2 needs the brotli module in pyftsubset's Python"), file=sys.stderr)
    return 0

VIEWS = [
    {"name": "board-deck.html", "view": "board-deck", "tpl": "board-deck.tpl.html", "part": "view-board",
     "style": "board", "root": ("board", "slides")},
    {"name": "tech-prd.html", "view": "tech-prd", "tpl": "tech-prd.tpl.html", "part": "view-tech",
     "style": "tech", "root": ("tech", "sections")},
]
# The working page (specs/008-artifact-first/plan-2-working-page.md): two shells made from one template, no full
# page. Its data is a folder (page.json, figures.json, blocks/<id>.json), joined into {"page", "figures", "blocks"}.
WORKING_TPL = "working-page.tpl.html"
WORKING_VIEWS = [
    {"view": "working-page", "part": "view-working", "style": "tech", "files": False},
    {"view": "working-page-files", "part": "view-working", "style": "tech", "files": True},
]
VIEW_BY_NAME = {v["view"]: v for v in VIEWS + WORKING_VIEWS}
BLOCK_ID_RE = re.compile(r"[a-z]+-[0-9]+")
# What differs between the two shells: the files shell may connect to its own folder, holds null in its data
# block, and its loader brings the data from that folder; the one-file shell draws its data block.
SHELL_FILL = {
    False: {"[[CONNECT]]": "",
            "[[LOADER]]": "  drawWorking(data, false);"},
    True: {"[[CONNECT]]": "; connect-src 'self'",
           "[[LOADER]]": """\
  // Several files: page.json first, then figures.json and the block files it names, all from this page's own
  // folder and never from the cache. A block id is checked before its file is asked for; a file that cannot
  // be loaded, or is not of its file's shape, leaves the rest of the page standing and says so where it belongs.
  // A read that has not answered in 15 seconds counts as failed and is called off, so one slow file holds back
  // nothing else and a late answer neither redraws the page nor keeps its request open.
  (function () {
    var get = function (name, keep, fail) {
      var stop = typeof AbortController === "function" ? new AbortController() : null;
      var over = false, timer = setTimeout(function () { over = true; if (stop) stop.abort(); fail(); }, 15000);
      var once = function (fn) { return function (v) { if (over) return; over = true; clearTimeout(timer); fn(v); }; };
      fetch(name, stop ? { cache: "no-store", signal: stop.signal } : { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; })
        .then(once(function (v) { if (v === null || keep(v) === false) fail(); }), once(function () { fail(); }));
    };
    get("page.json", function (page) {
      if (!isObj(page) || !Array.isArray(page.topics)) return false;
      var input = { page: page, figures: [], blocks: {} }, lost = false, left = 1, ids = [];
      page.topics.forEach(function (topic) {
        arr(isObj(topic) ? topic.blocks : null).forEach(function (id) {
          if (typeof id === "string" && /^[a-z]+-[0-9]+$/.test(id) && ids.indexOf(id) < 0) ids.push(id);
        });
      });
      var done = function () { left -= 1; if (!left) drawWorking(input, lost); };
      var load = function (name, keep, fail) {
        left += 1;
        get(name, function (v) { if (keep(v) === false) return false; done(); }, function () { fail(); done(); });
      };
      load("figures.json", function (v) { if (!workingFigures(v)) return false; input.figures = v; }, function () { lost = true; });
      ids.forEach(function (id) {
        load("blocks/" + id + ".json", function (v) {
          if (!workingBlock(v)) return false;
          input.blocks[id] = v;
        }, function () {});
      });
      done();
    }, function () { drawWorking(null, false); });
  })();"""},
}

LAYERS = ("core", "lib", "block", "view")
KINDS = ("js", "shared", "board", "tech")
PLACEHOLDERS = ("SHARED_CSS", "VIEW_CSS", "SAMPLE_DATA", "SHARED_JS", "VIEW_JS")
PART_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PART_FILE_RE = re.compile(r"[a-z0-9-]+(?:\.[a-z]+)?\.(?:js|css)")
PART_COMMENT_RE = re.compile(r"vibebiz part: ([a-z0-9-]+)")
DATA_SCRIPT_RE = re.compile(r'<script\s+type="application/json"\s+id="vibebiz-data">(.*?)</script>', re.DOTALL)


class PartError(ValueError):
    pass


def _read(path: Path) -> str:
    if not path.is_file():
        raise SystemExit(f"missing template source: {path}")
    return path.read_text(encoding="utf-8")


def _escape_json_for_script(raw_json: str) -> str:
    """Write every '<' as '\\u003c' so the embedded data cannot close the <script> tag early."""
    return raw_json.replace("<", "\\u003c")


# ---- Reading the JavaScript of a part ----

IDENT_RE = re.compile(r"[A-Za-z_$][\w$]*")
REGEX_AFTER_WORDS = {"return", "typeof", "in", "of", "case", "delete", "void", "throw", "new", "else", "do"}
STATEMENT_START_RE = re.compile(r"^  (?![ /}\])])\S")
REGISTER_RE = re.compile(r'^  register\("([^"]*)"', re.M)


def blank_js(src: str) -> str:
    """The code with the inside of strings, comments and regular expressions turned to spaces (lines kept)."""
    out, i, n, prev = list(src), 0, len(src), ""

    def blank(a, b):
        for k in range(a, b):
            if out[k] != "\n":
                out[k] = " "
    while i < n:
        c = src[i]
        if c in "\"'":
            j = i + 1
            while j < n and src[j] != c:
                j += 2 if src[j] == "\\" else 1
            blank(i + 1, min(j, n))
            i, prev = j + 1, '"'
        elif src.startswith("//", i):
            j = src.find("\n", i)
            j = n if j < 0 else j
            blank(i, j)
            i = j
        elif src.startswith("/*", i):
            j = src.find("*/", i + 2)
            j = n if j < 0 else j + 2
            blank(i, j)
            i = j
        elif c == "/" and (prev == "" or prev in "(,=:[!&|?{};+-*%<>~^" or prev in REGEX_AFTER_WORDS):
            j, in_class = i + 1, False
            while j < n and src[j] != "\n":
                ch = src[j]
                if ch == "\\":
                    j += 2
                    continue
                if ch == "[":
                    in_class = True
                elif ch == "]":
                    in_class = False
                elif ch == "/" and not in_class:
                    break
                j += 1
            j += 1
            while j < n and (src[j].isalnum() or src[j] == "_"):
                j += 1
            blank(i + 1, j)
            i, prev = j, "x"
        elif c.isspace():
            i += 1
        elif c.isdigit():
            m = re.compile(r"[\w.]+").match(src, i)
            i, prev = m.end(), "0"
        else:
            m = IDENT_RE.match(src, i)
            if m:
                i, prev = m.end(), m.group()
            else:
                i, prev = i + 1, c
    return "".join(out)


def _var_names(code: str, start: int) -> list:
    """Names declared by the `var` statement whose keyword ends at `start` (blanked code)."""
    names, depth, i, want = [], 0, start, True
    while i < len(code):
        c = code[i]
        if want:
            m = IDENT_RE.match(code, i)
            if m:
                names.append(m.group())
                i, want = m.end(), False
                continue
            i += 1
            continue
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
            if depth < 0:
                break
        elif depth == 0 and c == ",":
            want = True
        elif depth == 0 and c == ";":
            break
        i += 1
    return names


def statements(text: str) -> list:
    """Split a part's code into top-level statements: (text, defined names, registered key or None).
    Each statement owns the blank and comment lines right above it."""
    lines = text.split("\n")
    starts = [i for i, line in enumerate(lines) if STATEMENT_START_RE.match(line) and not line.startswith("  //")]
    begins = []
    for s in starts:
        b = s
        while b > 0 and (not lines[b - 1].strip() or lines[b - 1].startswith("  //")):
            b -= 1
        begins.append(b)
    if begins:
        begins[0] = 0
    out = []
    for k, b in enumerate(begins):
        e = begins[k + 1] if k + 1 < len(begins) else len(lines)
        chunk = "\n".join(lines[b:e])
        head = lines[starts[k]]
        names, key = [], None
        m = re.match(r"^  function ([\w$]+)\s*\(", head)
        if m:
            names = [m.group(1)]
        elif head.startswith("  var "):
            offset = sum(len(line) + 1 for line in lines[b:starts[k]])
            names = _var_names(blank_js(chunk), offset + len("  var "))
        else:
            m = re.match(r'^  register\("([^"]*)"', head)
            key = m.group(1) if m else None
        out.append((chunk, names, key))
    return out


def _local_names(code: str) -> set:
    """Names declared inside the code: nested functions, their parameters, variables and catch bindings."""
    local = set()
    for m in re.finditer(r"\bfunction\b\s*([\w$]*)\s*\(([^)]*)\)", code):
        if m.group(1):
            local.add(m.group(1))
        local.update(IDENT_RE.findall(m.group(2)))
    for m in re.finditer(r"\bvar\b", code):
        local.update(_var_names(code, m.end()))
    for m in re.finditer(r"\bcatch\s*\(\s*([\w$]+)", code):
        local.add(m.group(1))
    return local


def used_names(chunk: str, own: list) -> set:
    """Identifiers a top-level statement uses, without property names, object keys and its own local names."""
    code = blank_js(chunk)
    # The statement's own top-level names are not local ones; its parameters are.
    local = _local_names(code) - set(own)
    used = set()
    for m in IDENT_RE.finditer(code):
        a, b = m.start(), m.end()
        if a > 0 and (code[a - 1].isalnum() or code[a - 1] in "_$"):
            continue
        p = a - 1
        while p >= 0 and code[p].isspace():
            p -= 1
        before = code[p] if p >= 0 else ""
        if before == ".":
            continue
        q = b
        while q < len(code) and code[q].isspace():
            q += 1
        if code[q:q + 1] == ":" and before in ("{", ","):
            continue
        used.add(m.group())
    return used - local - set(own)


def part_names(js: str) -> tuple:
    """(defined names, registered keys, used names) of a part's code."""
    defined, keys, used = [], [], set()
    for chunk, names, key in statements(js):
        defined += names
        if key is not None:
            keys.append(key)
        used |= used_names(chunk, names)
    return defined, keys, used


# ---- Parts ----

def _style_text(files: list, src_dir: Path) -> str:
    texts = [_read(src_dir / name) for name in files]
    return "\n".join(t.rstrip("\n") for t in texts if t.strip()) + "\n"


CSS_COMMENT_RE = re.compile(r"[ \t]*/\*(?!!).*?\*/[ \t]*\n?", re.S)


def strip_css_comments(css: str) -> str:
    """Drop style comments and indentation from the built parts; a /*! comment (the palette's source line) ships."""
    return re.sub(r"(?m)^[ \t]+", "", CSS_COMMENT_RE.sub("", css))


def load_parts(src_dir: Path = SRC_DIR) -> dict:
    """Every part under src_dir/parts: {id: {"layer", "draws", "needs", "files": {kind: text}}}."""
    root = src_dir / PARTS
    if not root.is_dir():
        raise SystemExit(f"missing template source: {root}")
    parts = {}
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        meta = json.loads(_read(folder / "part.json"))
        files = {}
        if (folder / "part.js").is_file():
            files["js"] = _read(folder / "part.js")
        for kind in KINDS[1:]:
            if (folder / f"{kind}.css").is_file():
                files[kind] = _read(folder / f"{kind}.css")
        for (pid, kind), names in STYLE_SOURCES.items():
            if pid == folder.name:
                files[kind] = _style_text(names, src_dir)
        for kind in KINDS[1:]:
            if kind in files:
                files[kind] = strip_css_comments(files[kind])
        parts[folder.name] = {"layer": meta.get("layer"), "draws": list(meta.get("draws", [])),
                              "needs": list(meta.get("needs", [])), "files": files}
    return parts


def _closure(pid: str, parts: dict, trail=()) -> set:
    if pid in trail:
        raise PartError("needs loop: " + " -> ".join(trail + (pid,)))
    out = {pid}
    for need in parts[pid]["needs"]:
        out |= _closure(need, parts, trail + (pid,))
    return out


def validate(parts: dict) -> list:
    """The build's own rules on parts; an empty list when they hold."""
    problems = []
    view_parts = {v["part"] for v in VIEW_BY_NAME.values()}
    for pid, p in parts.items():
        if not PART_ID_RE.match(pid):
            problems.append(f"{pid}: a part id holds only lowercase letters, digits and hyphens")
        if p["layer"] not in LAYERS:
            problems.append(f"{pid}: unknown layer {p['layer']!r}")
        if not p["files"]:
            problems.append(f"{pid}: no file")
        if p["draws"] and p["layer"] != "block":
            problems.append(f"{pid}: only a block draws")
        for need in p["needs"]:
            if need not in parts:
                problems.append(f"{pid}: unknown need {need}")
            elif parts[need]["layer"] == "core":
                problems.append(f"{pid}: core is never listed as a need")
            elif parts[need]["layer"] == "view" and p["layer"] == "block":
                problems.append(f"{pid}: a block never needs a view ({need})")
    for v in VIEW_BY_NAME.values():
        if parts.get(v["part"], {}).get("layer") != "view":
            problems.append(f"{v['part']}: missing view part")
    if problems:
        return problems
    for pid in parts:
        try:
            _closure(pid, parts)
        except PartError as err:
            problems.append(f"{pid}: {err}")
            return problems

    drawn, defined, info = {}, {}, {}
    for pid, p in parts.items():
        for key in p["draws"]:
            if key in drawn:
                problems.append(f"key {key} drawn by {drawn[key]} and {pid}")
            drawn[key] = pid
        names, keys, used = part_names(p["files"].get("js", ""))
        info[pid] = used - set(names)
        for key in sorted(set(keys)):
            if keys.count(key) > 1:
                problems.append(f"{pid}: registers {key} twice")
        if sorted(set(keys)) != sorted(set(p["draws"])):
            for key in sorted(set(p["draws"]) - set(keys)):
                problems.append(f"{pid}: draws {key} but does not register it")
            for key in sorted(set(keys) - set(p["draws"])):
                problems.append(f"{pid}: registers {key} but does not list it under draws")
        for name in names:
            # Two views never share a page, so each may define the same name (PLAIN_GAPS).
            if name in defined and defined[name] != pid and not {defined[name], pid} <= view_parts:
                problems.append(f"top-level name {name} defined in {defined[name]} and {pid}")
            defined.setdefault(name, pid)
    in_every_view = {n for n in defined if all(n in part_names(parts[v]["files"].get("js", ""))[0] for v in view_parts)}
    for pid, used in info.items():
        for name in sorted(used & defined.keys()):
            owner = defined[name]
            if owner == pid or parts[owner]["layer"] == "core":
                continue
            if parts[pid]["layer"] == "core" and owner in view_parts and name in in_every_view:
                continue
            if owner not in parts[pid]["needs"]:
                problems.append(f"{pid}: uses {name} from {owner} without declaring the need")
    return problems


def _comment(pid: str, kind: str) -> str:
    return f"  // vibebiz part: {pid}" if kind == "js" else f"/* vibebiz part: {pid} */"


def _file_name(pid: str, kind: str) -> str:
    return f"{pid}.js" if kind == "js" else f"{pid}.{kind}.css"


def _js_object(code: str, name: str) -> dict:
    m = re.search(r"\bvar " + name + r" = \{([^}]*)\};", code)
    if not m:
        raise PartError(f"core: no `var {name} = {{...}};`")
    return dict(re.findall(r'([\w$]+): "([^"]*)"', m.group(1)))


def generate(src_dir: Path = SRC_DIR) -> tuple:
    """(manifest, {path under templates/exports: text}) for the parts and shells; raises PartError on a fault."""
    parts = load_parts(src_dir)
    problems = validate(parts)
    if problems:
        raise PartError("\n".join(problems))
    rank = {layer: i for i, layer in enumerate(LAYERS)}
    order = sorted(parts, key=lambda pid: (rank[parts[pid]["layer"]], pid))
    core = [pid for pid in order if parts[pid]["layer"] == "core"]

    def listed(pid):
        ids = _closure(pid, parts)
        return [p for p in order if p in ids and p not in core]

    files, entries = {}, {}
    for pid in order:
        entry = {}
        for kind in KINDS:
            if kind in parts[pid]["files"]:
                text = _comment(pid, kind) + "\n" + parts[pid]["files"][kind].rstrip("\n") + "\n"
                name = _file_name(pid, kind)
                files[f"{PARTS}/{name}"] = text
                raw = text.encode("utf-8")
                entry["shared" if kind == "shared" else kind] = {
                    "file": name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}
        entries[pid] = entry
    core_js = "\n".join(parts[pid]["files"].get("js", "") for pid in core)
    manifest = {
        "order": order,
        "core": core,
        "views": {v["view"]: {"parts": listed(v["part"]), "shell": f"{SHELL}/{v['view']}.html"}
                  for v in VIEWS + WORKING_VIEWS},
        "variants": _js_object(core_js, "VARIANTS"),
        "blocks": {key: listed(pid) for pid in order for key in sorted(parts[pid]["draws"])},
        "defaults": _js_object(core_js, "DEFAULTS"),
        "parts": entries,
    }
    manifest["blocks"] = dict(sorted(manifest["blocks"].items()))
    shells = {}
    for v in VIEWS + WORKING_VIEWS:
        tpl = v.get("tpl", WORKING_TPL)
        shell = _read(src_dir / tpl)
        if tpl == WORKING_TPL:
            for marker, text in SHELL_FILL[v["files"]].items():
                if shell.count(marker) != 1:
                    raise PartError(f"{tpl}: {marker} occurs {shell.count(marker)} times, expected 1")
                shell = shell.replace(marker, text)
        for name in PLACEHOLDERS:
            count = shell.count("{{" + name + "}}")
            if count != 1:
                raise PartError(f"{tpl}: placeholder {{{{{name}}}}} occurs {count} times, expected 1")
        shells[f"{SHELL}/{v['view']}.html"] = shell
    # `build`: one value that changes whenever a shell or a part file changes, so a page shown earlier can tell
    # it is out of date: the SHA-256 of the shells' hashes (in `views` order), then the part files' hashes (in
    # `order`, each part's files in manifest order), one per line.
    hashes = [hashlib.sha256(shells[spec["shell"]].encode("utf-8")).hexdigest() for spec in manifest["views"].values()]
    hashes += [entry["sha256"] for pid in order for entry in entries[pid].values()]
    manifest["build"] = hashlib.sha256("\n".join(hashes).encode("ascii")).hexdigest()
    files[f"{PARTS}/{MANIFEST}"] = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    files[f"{PARTS}/{FRAMEWORK_MAP}"] = framework_map_text(src_dir, manifest)
    files.update(shells)
    return manifest, files


def framework_map_text(src_dir: Path, manifest: dict) -> str:
    """The framework map (spec 009 data-model), copied as it is once every entry names a registered block key and
    one of the nine layouts; scripts/checks/test_framework_map.py checks it against the card ids."""
    raw = _read(src_dir / PARTS / FRAMEWORK_MAP)
    try:
        entries = json.loads(raw)
    except ValueError as err:
        raise PartError(f"{FRAMEWORK_MAP}: {err}") from err
    if not isinstance(entries, dict):
        raise PartError(f"{FRAMEWORK_MAP}: an object of card ids")
    problems = []
    for cid, entry in entries.items():
        # `review_slides` (spec 011), optional: the review roles the card lays out.
        if not isinstance(entry, dict) or sorted(k for k in entry if k != "review_slides") != [
                "block", "composition", "slides", "tech"]:
            problems.append(f"{FRAMEWORK_MAP}: {cid} needs exactly block, composition, slides and tech, "
                            "and may add review_slides")
            continue
        roles = entry.get("review_slides", [])
        if not (isinstance(roles, list) and all(isinstance(n, int) and not isinstance(n, bool) and 1 <= n <= 9
                                                for n in roles)):
            problems.append(f"{FRAMEWORK_MAP}: {cid} review_slides must list roles from 1 to 9")
        if entry["block"] not in manifest["blocks"]:
            problems.append(f"{FRAMEWORK_MAP}: {cid} names unregistered block {entry['block']!r}")
        if entry["composition"] not in LAYOUTS:
            problems.append(f"{FRAMEWORK_MAP}: {cid} names unknown composition {entry['composition']!r}")
    if problems:
        raise PartError("\n".join(problems))
    return raw


# ---- Assembling a page (contract, "Assembling one page") ----

def block_key(obj: dict, m: dict):
    """Step 1: the variant key of one object whose type is text, or None."""
    typ = obj["type"]
    if "/" in typ:
        return None
    if typ in m["variants"]:
        value = obj.get(m["variants"][typ])
        if value is None or value is False or value == "" or (isinstance(value, (int, float)) and value == 0):
            return m["defaults"].get(typ)
        key = f"{typ}/{value}" if isinstance(value, str) else None
        return key if key in m["blocks"] else None
    return typ if typ in m["blocks"] else None


def page_parts(view: str, data, m: dict, full: bool = False) -> list:
    """Step 2: core, the lists of the blocks in the view's own data and the view's list, in `order`."""
    ids = set(m["core"]) | set(m["views"][view]["parts"])
    if full:
        for lst in m["blocks"].values():
            ids |= set(lst)
    else:
        if "root" in VIEW_BY_NAME[view]:
            field, own_field = VIEW_BY_NAME[view]["root"]
            root = data.get(field) if isinstance(data, dict) else None
            stack = [root.get(own_field)] if isinstance(root, dict) else []
        else:
            stack = [data.get("blocks")] if isinstance(data, dict) else []
        while stack:
            node = stack.pop()
            if isinstance(node, dict):
                if isinstance(node.get("type"), str):
                    key = block_key(node, m)
                    if key:
                        ids |= set(m["blocks"][key])
                stack.extend(node.values())
            elif isinstance(node, list):
                stack.extend(node)
    return [p for p in m["order"] if p in ids]


def _placed(view: str, ids: list, m: dict) -> list:
    """(placeholder, part, file) for every file of the page, in page order."""
    vpart = m["views"][view]["parts"][-1]
    style = VIEW_BY_NAME[view]["style"]
    out = []
    for name, kind, pids in (("SHARED_CSS", "shared", ids), ("VIEW_CSS", style, ids),
                             ("SHARED_JS", "js", [p for p in ids if p != vpart]), ("VIEW_JS", "js", [vpart])):
        for pid in pids:
            entry = m["parts"].get(pid, {}).get(kind)
            if entry:
                out.append((name, pid, entry["file"]))
    return out


def _assemble(view: str, data_text: str, m: dict, read, full: bool = False) -> str:
    ids = page_parts(view, json.loads(data_text), m, full)
    content = {name: [] for name in PLACEHOLDERS}
    for name, _, file in _placed(view, ids, m):
        content[name].append(read(f"{PARTS}/{file}").rstrip("\n"))
    content = {name: "\n".join(texts) for name, texts in content.items()}
    content["SAMPLE_DATA"] = _escape_json_for_script(_shown(view, data_text).rstrip("\n"))
    shell = read(m["views"][view]["shell"])
    for name in PLACEHOLDERS:
        if shell.count("{{" + name + "}}") != 1:
            raise PartError(f"{view}: placeholder {{{{{name}}}}} occurs {shell.count('{{' + name + '}}')} times")
    # One pass over the shell only, so text inside a part or the data is never taken for a placeholder.
    return re.sub(r"\{\{(" + "|".join(PLACEHOLDERS) + r")\}\}", lambda mt: content[mt.group(1)], shell)


def _shown(view: str, data_text: str) -> str:
    """The text of the page's data block: the data, or null on the several-file working page."""
    return "null" if VIEW_BY_NAME[view].get("files") else data_text


def _canonical(text: str) -> str:
    return json.dumps(json.loads(text), ensure_ascii=False, sort_keys=True)


def working_data(folder: Path) -> str:
    """The working page's data from its folder, joined as core/package.md §7 step 4 joins it:
    {"page", "figures", "blocks"} with the block files page.json names, in topic order."""
    folder = Path(folder)
    page = json.loads(_read(folder / "page.json"))
    ids = [b for topic in page["topics"] for b in topic["blocks"]]
    bad = [b for b in ids if not (isinstance(b, str) and BLOCK_ID_RE.fullmatch(b))]
    if bad:
        raise PartError(f"{folder}: block ids not of the form <topic>-<n>: {bad}")
    return json.dumps({"page": page, "figures": json.loads(_read(folder / "figures.json")),
                       "blocks": {b: json.loads(_read(folder / "blocks" / (b + ".json"))) for b in ids}},
                      ensure_ascii=False)


def _data_text(view: str, data: Path) -> str:
    """The data argument of the command form: a data.json, or the working page's folder."""
    return working_data(data) if "root" not in VIEW_BY_NAME[view] else data.read_text(encoding="utf-8")


def _reader(out_dir: Path):
    return lambda rel: (out_dir / rel).read_text(encoding="utf-8")


def load_manifest(out_dir: Path = OUT_DIR) -> dict:
    return json.loads((out_dir / PARTS / MANIFEST).read_text(encoding="utf-8"))


def assemble(view: str, data_text: str, out_dir: Path = OUT_DIR, full: bool = False) -> str:
    """The page of `view` for the text of a data.json (or of working_data()), from the written parts, read back."""
    m = load_manifest(out_dir)
    page = _assemble(view, data_text, m, _reader(out_dir), full)
    problems = verify_page(page, data_text, view, out_dir, full)
    if problems:
        raise PartError(f"{view} read-back: " + "; ".join(problems))
    return page


def verify_page(page: str, data_text: str, view: str, out_dir: Path = OUT_DIR, full: bool = False) -> list:
    """Step 4, the read-back: the reasons a page is wrong for this data, or an empty list."""
    m = load_manifest(out_dir)
    read = _reader(out_dir)
    problems = []
    blocks = DATA_SCRIPT_RE.findall(page)
    if len(blocks) != 1:
        problems.append(f"{len(blocks)} data blocks, expected 1")
    else:
        if "<" in blocks[0]:
            problems.append("a '<' in the data block")
        try:
            # Compared as text: in Python true == 1, but the pages tell them apart.
            if _canonical(blocks[0]) != _canonical(_shown(view, data_text)):
                problems.append("the data block differs from the page's data")
        except ValueError as err:
            problems.append(f"the data block is not JSON: {err}")
    placed = _placed(view, page_parts(view, json.loads(data_text), m, full), m)
    rest = DATA_SCRIPT_RE.sub("", page, count=1)
    comments = PART_COMMENT_RE.findall(rest)
    expected = [pid for _, pid, _ in placed]
    if comments != expected:
        problems.append(f"part comments {comments}, expected {expected}")
    for _, pid, file in placed:
        text = read(f"{PARTS}/{file}").rstrip("\n")
        if text not in rest:
            problems.append(f"{file} is not on the page as written")
        rest = rest.replace(text, "", 1)
    left = [name for name in PLACEHOLDERS if "{{" + name + "}}" in rest]
    if left:
        problems.append(f"placeholders left: {left}")
    return problems


# ---- Full pages and the written files ----

def render_view(view: dict, src_dir: Path = SRC_DIR) -> str:
    """The full page of `view` (an entry of VIEWS): every part, with the sample data."""
    manifest, files = generate(src_dir)
    return _assemble(view["view"], _read(src_dir / "sample-data.json"), manifest, files.__getitem__, full=True)


# The pack command (spec 009 T029-T030): shipped beside the parts with the package check and the frontmatter
# reader it needs written into it, because the plugin carries templates/ but never scripts/.
PACK = "pack.py"
DECK = "deck.py"  # the designed board deck, run by pack.py (spec 012)
DOC = "doc.py"  # the designed document, run by pack.py with deck.py (spec 013)
PACK_EMBED_RE = re.compile(r"^EMBEDDED = \{\}$", re.M)
CHECKS_DIR = ROOT / "scripts" / "checks"


def pack_text(src_dir: Path = SRC_DIR, checks_dir: Path = CHECKS_DIR) -> str:
    """templates/exports/pack.py: the source command with EMBEDDED holding the two check modules' text."""
    src = _read(src_dir / PACK)
    if len(PACK_EMBED_RE.findall(src)) != 1:
        raise PartError(f"{PACK}: needs exactly one line 'EMBEDDED = {{}}'")
    embedded = "EMBEDDED = {\n" + "".join(
        f"    {name!r}: {_read(checks_dir / (name + '.py'))!r},\n" for name in ("frontmatter", "package_check")) + "}"
    return PACK_EMBED_RE.sub(lambda _: embedded, src, count=1)


def guide_files(src_dir: Path = SRC_DIR) -> dict:
    """parts/<part>/guide.md for every part that has one (spec 009 FR-029): copied as written."""
    return {f"{PARTS}/{p.parent.name}/guide.md": _read(p) for p in sorted((src_dir / PARTS).glob("*/guide.md"))}


def expected_files(src_dir: Path = SRC_DIR) -> dict:
    manifest, files = generate(src_dir)
    for view in VIEWS:
        files[view["name"]] = _assemble(view["view"], _read(src_dir / "sample-data.json"), manifest,
                                        files.__getitem__, full=True)
    files.update(guide_files(src_dir))
    if (src_dir / PACK).is_file():
        files[PACK] = pack_text(src_dir)
    for name in (DECK, DOC):
        if (src_dir / name).is_file():
            files[name] = _read(src_dir / name)
    return files


def _owned(out_dir: Path) -> set:
    """Files the build wrote under parts/ and shell/ (by name), as they are now."""
    return {p.relative_to(out_dir).as_posix() for sub in (PARTS, SHELL) if (out_dir / sub).is_dir()
            for p in (out_dir / sub).rglob("*") if p.is_file() or p.is_symlink()}


# The working-page test fixtures record the manifest's `build` their page was shown with (core/working-page.md
# §5); the full build keeps that value current, so a fixture never reads as a page made from older parts.
WORKING_FIXTURES = ROOT / "scripts" / "checks" / "fixtures" / "templates" / "working-page"
FIXTURE_BUILD_RE = re.compile(r'^(  "build": )"[0-9a-f]{64}"', re.M)


def fixture_builds(manifest_text: str) -> dict:
    """Each working-page fixture's page.json, by path, with its `build` set to this manifest's."""
    build = json.loads(manifest_text)["build"]
    out = {}
    for page in sorted(WORKING_FIXTURES.glob("*/page.json")):
        text = page.read_text(encoding="utf-8")
        out[page] = FIXTURE_BUILD_RE.sub(lambda m: f'{m.group(1)}"{build}"', text)
    return out


def template_drift(src_dir: Path = SRC_DIR, out_dir: Path = OUT_DIR) -> list:
    """Every written file that is missing or changed, and every extra file under parts/ and shell/."""
    want = expected_files(src_dir)
    problems = []
    if out_dir == OUT_DIR:
        problems += [f"changed: {page.relative_to(ROOT)} (build)"
                     for page, text in fixture_builds(want[f"{PARTS}/{MANIFEST}"]).items()
                     if page.read_text(encoding="utf-8") != text]
    for rel, text in want.items():
        target = out_dir / rel
        if not target.is_file():
            problems.append(f"missing: templates/exports/{rel}")
        elif target.read_text(encoding="utf-8") != text:
            problems.append(f"changed: templates/exports/{rel}")
    problems += [f"extra: templates/exports/{rel}" for rel in sorted(_owned(out_dir) - want.keys())]
    return problems


def _previous_files(out_dir: Path) -> set:
    """Files the previous build listed in its manifest, the only ones it may remove: plain part file names only."""
    path = out_dir / PARTS / MANIFEST
    if not path.is_file() or path.is_symlink():
        return set()
    try:
        m = json.loads(path.read_text(encoding="utf-8"))
        return {f"{PARTS}/{e['file']}" for entry in m.get("parts", {}).values() for e in entry.values()
                if PART_FILE_RE.fullmatch(e["file"])}
    except (ValueError, AttributeError, KeyError, TypeError):
        return set()


def write_templates(src_dir: Path = SRC_DIR, out_dir: Path = OUT_DIR) -> None:
    for folder in (out_dir, out_dir / PARTS, out_dir / SHELL):
        if folder.is_symlink():
            raise ValueError(f"{folder} is a symbolic link; refusing to write through it")
    files = expected_files(src_dir)
    stale = _previous_files(out_dir) - files.keys()
    for rel, text in files.items():
        target = out_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        # Write the regular file itself: never follow a symlink out of out_dir.
        if target.is_symlink():
            target.unlink()
        target.write_text(text, encoding="utf-8")
    for rel in sorted(stale):
        target = out_dir / rel
        if target.is_file() or target.is_symlink():
            target.unlink()
    if out_dir == OUT_DIR:
        for page, text in fixture_builds(files[f"{PARTS}/{MANIFEST}"]).items():
            if page.read_text(encoding="utf-8") != text:
                page.write_text(text, encoding="utf-8")


# The coverage check (scripts/checks/coverage.py, spec 009 FR-027a) runs with --check and blocks the build on any
# gap: every part has its guide and every layout, page and field its case (turned on in spec 009 stage 2).
COVERAGE_GATE = True


def coverage_gaps() -> list[str]:
    """The coverage check's gaps (scripts/checks/coverage.py)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("vibebiz_coverage", ROOT / "scripts" / "checks" / "coverage.py")
    check = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check)
    return check.gaps(check.report(ROOT))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Build the export pages from src/templates/exports/parts/.")
    parser.add_argument("--check", action="store_true", help="Fail if templates/exports/ differs from a fresh build.")
    parser.add_argument("--assemble", type=Path, metavar="PAGE", help="Write the page for --data and --view to PAGE.")
    parser.add_argument("--verify-page", type=Path, metavar="PAGE", help="Read back PAGE against --data and --view.")
    parser.add_argument("--data", type=Path, help="The data.json the page is for, or the working page's folder.")
    parser.add_argument("--view", choices=sorted(VIEW_BY_NAME), help="The view of the page.")
    parser.add_argument("--fonts", action="store_true",
                        help="Maintainer only: subset the fonts into src/templates/exports/fonts.css, then build.")
    args = parser.parse_args(argv)

    try:
        if args.assemble or args.verify_page:
            if not args.data or not args.view:
                parser.error("--assemble and --verify-page need --data and --view")
            data_text = _data_text(args.view, args.data)
            if args.verify_page:
                problems = verify_page(args.verify_page.read_text(encoding="utf-8"), data_text, args.view)
                for p in problems:
                    print(f"{args.verify_page}: {p}", file=sys.stderr)
                return 1 if problems else 0
            if args.assemble.is_symlink():
                raise ValueError(f"{args.assemble} is a symbolic link; refusing to write through it")
            args.assemble.write_text(assemble(args.view, data_text), encoding="utf-8")
            return 0
        if args.check:
            problems = template_drift()
            for p in problems:
                print(p, file=sys.stderr)
            cover_gaps = coverage_gaps()
            if COVERAGE_GATE:
                for g in cover_gaps:
                    print(f"coverage: {g}", file=sys.stderr)
                problems = problems + cover_gaps
            elif cover_gaps:
                print(f"coverage: {len(cover_gaps)} gaps, expected until spec 009 stage 2 turns COVERAGE_GATE on "
                      f"(python3 scripts/checks/coverage.py --gaps lists them)", file=sys.stderr)
            return 1 if problems else 0
        if args.fonts:
            status = subset_fonts()
            if status:
                return status
        write_templates()
    except (ValueError, OSError) as err:
        print(err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
