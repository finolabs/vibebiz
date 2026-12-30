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
TPL_FIX = tt.HERE / "fixtures" / "templates"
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


# ---- Retired from the a48ee14 comparison (plan, "Retirement") ----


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
    # The working page's blocks are the block files it joined (core/package.md §7 step 4).
    own = data.get("blocks") if isinstance(data, dict) else None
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


def page_parts(view, data, m):
    """Step 2: core, the blocks' lists and the view's list, in `order`, each once."""
    ids = set(m["core"]) | set(m["views"][view]["parts"])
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


def assemble(view, data_text, out=OUT):
    """Steps 1 to 4: the page for `data_text` (the text of data.json), made from parts and read back."""
    m = load_manifest(out)
    data = json.loads(data_text)
    ids = page_parts(view, data, m)
    vpart = view_part_of(view, m)
    style = "tech"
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


def _page_path(page):
    if isinstance(page, Path):
        return page
    path = TMP / ("page-%s.html" % hashlib.sha256(page.encode("utf-8")).hexdigest()[:20])
    if not path.is_file():
        path.write_text(page, encoding="utf-8")
    return path


# ---- Data under test ----

def _json(path):
    return json.loads(path.read_text(encoding="utf-8"))


# ---- Parts pages, shared by Closure, Left-out styles and Only what is used ----
_parts_pages = {}


def parts_pages():
    """(label, view, data, page text, None) for each working-page fixture in both shells, made from parts (the
    board and tech pages made from parts went with spec 013)."""
    if "all" not in _parts_pages:
        out = []
        for stage in STAGES:
            text = working_text(WORKING / stage)
            out += [(stage, v, json.loads(text), assemble(v, text), None) for v in WORKING_VIEWS]
        _parts_pages["all"] = out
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


# ---- Left-out styles ----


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


# ---- Fonts, Reference command, Drift ----


FONT_BLOCK_RE = re.compile(r"/\*! Embedded fonts.*?\*/\n?|@font-face \{[^}]*\}\n?", re.S)
# Spec 009 SC-006 (plan.md "Size budget"): the embedded fonts stay under this many bytes, and every packed view
# under its size before the redesign (research.md Baselines).
FONT_BUDGET = 120000


def font_bytes(page):
    return sum(len(m.group().encode("utf-8")) for m in FONT_BLOCK_RE.finditer(page))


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


def generated_file_problems(out=OUT):
    """Files in parts/ and shell/ that the manifest (or the framework map) does not account for, or listed files that
    differ from it."""
    m = load_manifest(out)
    # The framework map (spec 009 T025) is a build file beside the manifest, not a part.
    want = {Path("parts") / "manifest.json", Path("parts") / "framework-map.json"} | {Path(v["shell"]) for v in m["views"].values()}
    # Part guides (spec 009 FR-029) are copied for every part folder that has one, drawn or not (spec 013 FR-018).
    want |= {Path("parts") / g.parent.name / "guide.md" for g in (SRC / "parts").glob("*/guide.md")}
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
        "view-working": _part("view", ["lib-chart"], js="  var PLAIN_GAPS = 1;\n  fmtPct(PLAIN_GAPS);\n})();\n"),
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


class OnlyWhatIsUsedProofs(unittest.TestCase):
    MANIFEST = {"order": ["core", "lib-chart", "chart-bar", "chart-line", "view-working"], "core": ["core"],
                "views": {"working-page": {"parts": ["lib-chart", "view-working"], "shell": "shell/working-page.html"}},
                "variants": {"chart": "kind"}, "defaults": {"chart": "chart/bar"},
                "blocks": {"chart/bar": ["lib-chart", "chart-bar"], "chart/line": ["chart-line"]}, "parts": {}}

    def test_extra_part_on_a_page(self):
        data = {"blocks": {"cost-1": {"block": {"type": "chart", "kind": "bar"}}}}
        page = "".join("/* vibebiz part: %s */\n" % p for p in ("core", "lib-chart", "chart-bar", "chart-line", "view-working"))
        self.assertEqual(extra_parts(page, "working-page", data, self.MANIFEST), ["chart-line"])
        page = page.replace("/* vibebiz part: chart-line */\n", "")
        self.assertEqual(extra_parts(page, "working-page", data, self.MANIFEST), [])

    def test_extra_part_in_a_manifest_list(self):
        parts = _synthetic_parts()
        self.assertEqual(manifest_list_problems(self.MANIFEST, parts), [])
        m = copy.deepcopy(self.MANIFEST)
        m["blocks"]["chart/line"] = ["lib-chart", "chart-line"]
        self.assertEqual(manifest_list_problems(m, parts),
                         ["blocks chart/line: ['lib-chart', 'chart-line'], expected ['chart-line']"])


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
            bad += safety_problems(page, "%s %s" % (label, view), files=view == "working-page-files")
        self.assertEqual(bad[:30], [])


class EmbeddedFonts(unittest.TestCase):  # spec 009 T042, T043 (FR-021, SC-005, SC-006)
    def test_fonts_are_embedded_within_budget_and_renamed(self):
        css = (ROOT / "src" / "templates" / "exports" / "fonts.css").read_text(encoding="utf-8")
        faces = re.findall(r'@font-face \{ font-family: "([^"]+)"; font-style: normal; font-weight: (\d+);', css)
        self.assertEqual(faces, [("Be Vietnam Pro", "600"), ("Be Vietnam Pro", "700"), ("VB Sans", "400"), ("VB Sans", "600")])
        self.assertEqual(len(re.findall(r"src: url\(data:font/woff2?;base64,[A-Za-z0-9+/=]+\) format\(\"woff2?\"\)", css)), 4)
        self.assertNotRegex(css, r"font-family: \"[^\"]*Plex")
        # The fixed views went with spec 013; the working page carries the same fonts.
        text = working_text(WORKING / "every-block")
        for view in WORKING_VIEWS:
            page = assemble(view, text)
            self.assertLessEqual(font_bytes(page), FONT_BUDGET, view)
            self.assertGreater(font_bytes(page), 0, view)
            self.assertIn("font-src data:", CSP_RE.findall(page)[0])

    def test_font_step_skips_without_pyftsubset(self):
        import io, contextlib
        from unittest import mock
        err = io.StringIO()
        with mock.patch.object(build_templates.shutil, "which", return_value=None), contextlib.redirect_stderr(err):
            self.assertEqual(build_templates.subset_fonts(Path(tempfile.mkdtemp())), 0)
        self.assertIn("pyftsubset (fontTools) is not installed; skipped", err.getvalue())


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

    def test_assembly_by_hand_leaves_the_data_out_of_a_several_files_page(self):
        guide = (ROOT / "core" / "package-branches.md").read_text(encoding="utf-8")
        steps = guide.split("\n## 7a. ", 1)[1].split("\n## ", 1)[0].splitlines()
        fill = next(l for l in steps if l.startswith("3. **Fill the shell**"))
        back = next(l for l in steps if l.startswith("**Read back.**"))
        self.assertRegex(fill, r"`SAMPLE_DATA` with the text `null` for `working-page-files`[^.]+"
                               r"for `working-page` with the text of the page's data")
        self.assertRegex(back, r"it holds `null` for `working-page-files`, and for `working-page` it parses as JSON and equals the page's data")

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


@unittest.skipUnless(tt.NODE, "node is required to run the renderers")
class CoreGuardsOnTheWorkingPage(unittest.TestCase):
    """Guards on core rendering that the fixed board and tech pages carried in test_templates.py, moved to the
    working page when those pages went (spec 013 FR-016, US4)."""

    def _render(self, blocks, figures=()):
        """The one-file working page of `after-round` with cost-1 holding blocks[0] and any more blocks after it
        in the same topic, and `figures` added to its figures."""
        def change(folder):
            edit_json(folder / "figures.json", lambda fs: fs.extend(figures))
            ids = ["cost-1"] + ["cost-%d" % (i + 2) for i in range(len(blocks) - 1)]
            for bid, block in zip(ids, blocks):
                (folder / "blocks" / (bid + ".json")).write_text(json.dumps(
                    {"id": bid, "topic": "cost", "block": block, "from": []}, ensure_ascii=False), encoding="utf-8")
            edit_json(folder / "page.json", lambda p: next(
                tp for tp in p["topics"] if "cost-1" in tp["blocks"]).update(blocks=ids))
        text = working_text(working_copy("after-round", change))
        r, = render_working([(assemble("working-page", text), text, None)])
        self.assertTrue(r["ok"], r["error"])
        for bad in tt.BAD_TEXT:
            self.assertNotIn(bad, r["text"])
        return r

    def test_a_block_whose_drawing_went_keeps_its_words_and_figures(self):  # US4 scenario 2
        blocks = [
            {"type": "matrix", "form": "quadrant", "title": "Ma trận thí điểm",
             "quadrants": [{"label": "Làm ngay", "items": [{"text": "Nhắn khách cũ", "ref": "N-01"}]},
                           {"label": "Để sau", "items": ["Mở thêm kênh"]}, {"label": "Bỏ"}, {"label": "Xem lại"}]},
            {"type": "chart", "kind": "stacked", "title": "Cơ cấu chi phí", "source": "Kế hoạch", "period": "Q1",
             "series": [{"label": "Phí công cụ"}], "categories": [{"label": "Thí điểm", "refs": ["N-03"]}]},
            {"type": "radar", "title": "Sức ép cạnh tranh", "axes": [{"label": "Khách"}, {"label": "Đối thủ"}],
             "series": [{"label": "Hiện tại", "refs": ["N-01", "N-02"]}]},
        ]
        text = self._render(blocks)["text"]
        for want in ("Ma trận thí điểm", "Làm ngay", "Nhắn khách cũ", "18%", "Mở thêm kênh", "Xem lại",
                     "Cơ cấu chi phí", "Phí công cụ", "Thí điểm", "180.000.000 đ", "Sức ép cạnh tranh", "Đối thủ",
                     "24%"):
            self.assertIn(want, text)

    def test_a_block_drawn_as_words_keeps_its_axis_words(self):
        blocks = [
            {"type": "matrix", "form": "quadrant", "title": "Ưu tiên",
             "x_axis": {"label": "Công sức", "low": "Ít công", "high": "Nhiều công"},
             "quadrants": [{"label": "Làm ngay"}, {"label": "Để sau"}, {"label": "Bỏ"}, {"label": "Xem lại"}]},
            {"type": "matrix", "form": "quadrant", "title": "Rủi ro", "x_axis": {"low": "Hiếm khi", "high": "Thường xuyên"},
             "quadrants": [{"label": "Theo dõi"}, {"label": "Chặn"}, {"label": "Chấp nhận"}, {"label": "Giảm"}]},
        ]
        r = self._render(blocks)
        for want in ("Công sức", "Ít công", "Nhiều công", "Hiếm khi", "Thường xuyên"):
            self.assertIn(want, r["text"])
        drawn = r["markup"][r["markup"].index('class="vb-fallback"'):r["markup"].index('id="sec-open"')]
        self.assertNotIn("tag-gap", drawn)

    def test_an_older_block_keeps_its_array_rows_and_a_caption_only_item_its_label(self):  # spec 013 C3
        blocks = [
            {"type": "ledger", "title": "Chi phí cũ", "rows": [["Phần mềm", "{{N-01}}"]]},
            {"type": "chart", "kind": "hbar", "source": "Chấm điểm RICE", "period": "2026",
             "items": [{"caption": "Nhắc mua lại", "ref": "N-01"}]},
        ]
        r = self._render(blocks)
        for want in ("Phần mềm", "18%", "Nhắc mua lại", "Chấm điểm RICE"):
            self.assertIn(want, r["text"])

    def test_a_unit_written_after_its_figure_prints_once(self):
        cases = (("tuần thử nhỏ", " tuần, chưa rõ", "220 tuần thử nhỏ, chưa rõ"),
                 ("lượt mua mỗi tháng", " mỗi tháng.", "220 lượt mua mỗi tháng."),
                 ("%", "% khách", "220% khách"),
                 ("đôi", " đôi", "220 đôi"),
                 ("per store", " per month", "220 per store per month"),
                 ("khách hỏi", " khách mới", "220 khách hỏi khách mới"))
        # A working page figure always has a unit (figures.json), so the board's unitless case has no place here.
        for unit, after, expected in cases:
            with self.subTest(unit=unit, after=after):
                figure = {"id": "N-09", "name": "Số lặp", "value": 220, "unit": unit, "source": "Sổ",
                          "period": "11/2026", "label": "measured"}
                r = self._render([{"type": "text", "text": "Mất {{N-09}}%s" % after}], [figure])
                text = " ".join(unescape(re.sub(r"<[^>]+>", " ", r["markup"])).replace("\u00a0", " ").split())
                self.assertIn("Mất " + re.sub(r"([,.])$", r"\1", expected), re.sub(r" ([,.])", r"\1", text))

    def test_lists_are_capped_with_a_note_and_a_proto_key_is_ignored(self):
        items = ["Mục %d" % i for i in range(5000)]
        bar = {"type": "chart", "kind": "bar", "title": "T", "source": "Sổ", "period": "Q1",
               "items": [{"ref": "N-01", "caption": "A"}],
               "__proto__": {"target": {"ref": "N-02", "label": "Mục tiêu lén"}}}
        r = self._render([{"type": "list", "items": items}, bar])
        self.assertIn("Chỉ hiện 200 mục đầu", r["text"])
        self.assertIn("Mục 199", r["text"])
        self.assertNotIn("Mục 200 ", r["text"])
        self.assertNotIn("Mục tiêu lén", r["text"])

    def test_a_journey_heading_shows_the_exact_amount(self):
        figure = {"id": "N-09", "name": "Giá", "value": 1049999, "unit": "đ", "source": "Bảng giá",
                  "period": "11/2026", "label": "measured"}
        journey = {"type": "journey", "steps": ["Mua", "Sau {{N-09}}"],
                   "lanes": [{"label": "Khách", "cells": ["Mua lần đầu", "Quay lại"]}]}
        r = self._render([journey], [figure])
        headings = [unescape(re.sub(r"<[^>]+>", " ", h)) for h in re.findall(r"<th(?:\s[^>]*)?>(.*?)</th>", r["markup"], re.S)]
        self.assertTrue(any("1.049.999" in h for h in headings), headings)
        self.assertFalse(any("1 triệu" in h for h in headings), headings)


if __name__ == "__main__":
    unittest.main()
