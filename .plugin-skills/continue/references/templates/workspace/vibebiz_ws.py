"""vibebiz workspace reference command (specs/010-token-budget/contracts/workspace-command.md).

    python3 -I vibebiz_ws.py toc      <workspace-root>
    python3 -I vibebiz_ws.py status   <workspace-root>
    python3 -I vibebiz_ws.py coverage <workspace-root> <idea-folder>
    python3 -I vibebiz_ws.py frontier <workspace-root> <idea-folder>

Optional: each subcommand does what a written rule says, for sessions with a
shell. It prints one JSON object; on any error it prints one line on stderr,
exits non-zero and leaves every file as it was. Python 3.10 standard library.
"""

import json
import os
import re
import sys
import tempfile
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # `python3 -I` leaves the script's folder off the path

from frontmatter import FrontmatterError, parse_yaml  # noqa: E402

CODES = "ABCDEFGHIJKLMNO"
FOLDER = re.compile(r"^(\d{3})-(.+)$")
BLOCK = re.compile(r'(<script type="application/json" id="vibebiz-data">)([\s\S]*?)(</script>)')
KEPT_HOSTS = {"claude.ai", "docs.google.com", "drive.google.com"}
LINK_LINE = re.compile(r"^\s*[-*]?\s*(.+?)\s*:\s*(https://\S+)\s*$")
LABELS = {
    "vi": {"board": "Bản trình bày cho ban lãnh đạo", "tech": "Tài liệu cho đội kỹ thuật",
           "page": "Trang ý tưởng (đang làm)", "repair": "Bản ghi tiến độ của ý tưởng cần sửa lại"},
    "en": {"board": "Board deck", "tech": "Tech document",
           "page": "Idea page (in progress)", "repair": "The idea's coverage record needs repair"},
}


# The status skill's words (status SKILL "Status words", "Estimate words"); a check keeps them in sync.
WORDS = {
    "vi": {"clarifying": "Đang làm rõ", "ready": "Sẵn sàng đóng gói", "packaged": "Đã đóng gói",
           "presented": "Đã trình ban lãnh đạo", "approved": "Được duyệt", "rejected": "Không được duyệt",
           "needs-changes": "Cần chỉnh sửa", "not-tech-reviewed": "Chưa qua kỹ thuật thẩm định",
           "tech-reviewed": "Đã qua kỹ thuật thẩm định"},
    "en": {"clarifying": "clarifying", "ready": "ready to package", "packaged": "packaged",
           "presented": "presented to the board", "approved": "approved", "rejected": "rejected",
           "needs-changes": "needs changes", "not-tech-reviewed": "not tech-reviewed",
           "tech-reviewed": "tech-reviewed"},
}


class Failure(Exception):
    """A reason to stop without writing."""


def split(text):
    """Return (frontmatter source including both '---' lines, body)."""
    lines = text.lstrip("﻿").split("\n")
    if lines[0].rstrip() != "---":
        raise Failure("coverage.md has no frontmatter")
    for i in range(1, len(lines)):
        if lines[i].rstrip() == "---":
            return "\n".join(lines[: i + 1]), "\n".join(lines[i + 1:])
    raise Failure("coverage.md frontmatter is not closed")


def read_frontmatter(path):
    head, _ = split(path.read_text(encoding="utf-8"))
    data = parse_yaml("\n".join(head.split("\n")[1:-1]), 2)
    if not isinstance(data, dict):
        raise Failure(f"{path.name} frontmatter is not a map")
    return data


def write_atomic(path, text):
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def workspace(root):
    root = Path(root)
    if not root.is_dir() or not any((root / n).exists() for n in ("index.html", "constitution.md", "specs")):
        raise Failure(f"{root} is not a vibebiz workspace")
    return root


def folders(root, sub):
    base = root / sub
    if not base.is_dir():
        return []
    return [p for p in sorted(base.iterdir()) if p.is_dir() and FOLDER.match(p.name)]


def categories(meta):
    cats = meta.get("categories")
    if not isinstance(cats, dict):
        raise Failure("coverage.md has no categories map")
    return {code: cats.get(code) if isinstance(cats.get(code), dict) else {} for code in CODES}


def kept(url):
    try:
        return urlsplit(url).scheme == "https" and urlsplit(url).hostname in KEPT_HOSTS
    except ValueError:
        return False


def links(folder):
    path = folder / "exports" / "links.md"
    if not path.is_file():
        return []
    found = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = LINK_LINE.match(line)
        if m and kept(m.group(2)):
            found.append({"label": m.group(1), "href": m.group(2)})
    return found


def working_page(root, folder, meta, words, https_only):
    view = meta.get("view")
    if not isinstance(view, dict) or view.get("state") == "stopped":
        return []
    artifact = view.get("artifact")
    if isinstance(artifact, str) and kept(artifact) and urlsplit(artifact).hostname == "claude.ai":
        return [{"label": words["page"], "href": artifact}]
    if not https_only and (folder / "view" / "index.html").is_file():
        return [{"label": words["page"], "href": (folder / "view" / "index.html").relative_to(root).as_posix()}]
    return []


def entry(root, folder, https_only=False):
    """The table-of-contents entry of one idea folder (workspace.md §7)."""
    ident = FOLDER.match(folder.name).group(1)
    try:
        meta = read_frontmatter(folder / "coverage.md")
        cats = categories(meta)
    except (Failure, FrontmatterError, OSError, UnicodeDecodeError):
        words = LABELS["vi"]
        return {
            "id": ident, "title": FOLDER.match(folder.name).group(2).replace("-", " "),
            "status": "clarifying", "estimate_status": "not-tech-reviewed",
            "coverage": {"clear": 0, "total": 15}, "next_step": words["repair"],
            "outputs": [], "updated": date.today().isoformat(),
        }, None, True
    words = LABELS["en" if meta.get("language") == "en" else "vi"]
    outputs = []
    if not https_only:
        for key, name in (("board", "board-deck.html"), ("tech", "tech-prd.html")):
            if (folder / "exports" / name).is_file():
                outputs.append({"label": words[key], "href": (folder / "exports" / name).relative_to(root).as_posix()})
    outputs += links(folder) + working_page(root, folder, meta, words, https_only)
    next_step = meta.get("next_step")
    item = {
        "id": ident,
        "title": str(meta.get("title") or FOLDER.match(folder.name).group(2).replace("-", " ")),
        "status": meta.get("status"),
        "estimate_status": meta.get("estimate_status"),
        "coverage": {"clear": sum(1 for c in cats.values() if c.get("status") == "clear"), "total": 15},
        "next_step": next_step if isinstance(next_step, str) and next_step.strip() else "/vibebiz:continue",
        "outputs": outputs,
        "updated": str(meta.get("updated")),
    }
    return item, meta, False


def toc(root):
    root = workspace(root)
    index = root / "index.html"
    if index.is_file():
        html = index.read_text(encoding="utf-8")
        if not BLOCK.search(html):
            raise Failure("index.html has no vibebiz-data block; it is the user's own file and was left as is")
    else:
        html = (HERE / "index.html").read_text(encoding="utf-8")
    try:
        rules = read_frontmatter(root / "constitution.md").get("status")
    except (Failure, FrontmatterError, OSError, UnicodeDecodeError):
        rules = None
    ideas, unreadable = [], []
    for folder in folders(root, "specs"):
        item, _, broken = entry(root, folder)
        ideas.append(item)
        if broken:
            unreadable.append(item["id"])
    examples = [entry(root, folder)[0] for folder in folders(root, "examples")]
    data = {
        "workspace": {"updated": date.today().isoformat(),
                      "ground_rules_status": rules if rules in ("set", "deferred") else "deferred"},
        "ideas": ideas,
        "examples": examples,
    }
    text = json.dumps(data, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    match = BLOCK.search(html)
    new = html[: match.start(2)] + "\n" + text + "\n" + html[match.end(2):]
    back = BLOCK.findall(new)
    if len(back) != 1 or "<" in back[0][1] or json.loads(back[0][1]) != data:
        raise Failure("the rebuilt block did not read back")
    write_atomic(index, new)
    out = {"ok": True, "ideas": len(ideas)}
    if unreadable:
        out["unreadable"] = unreadable
    return out


def command_for(item):
    m = re.search(r"/vibebiz:[a-z]+", item["next_step"])
    if m:
        return m.group(0)
    return "/vibebiz:package" if item["status"] == "ready" else "/vibebiz:continue"


def status(root):
    root = workspace(root)
    rows = []
    for folder in folders(root, "specs"):
        item, meta, broken = entry(root, folder, https_only=True)
        rows.append({
            "id": item["id"], "title": item["title"],
            "language": (meta or {}).get("language", "vi"),
            "status": item["status"], "estimate_status": item["estimate_status"],
            "words": {lang: [w.get(item["status"]), w.get(item["estimate_status"])] for lang, w in WORDS.items()},
            "clear": item["coverage"]["clear"], "of": 15,
            "next_step": item["next_step"], "command": command_for(item),
            "links": item["outputs"], "updated": item["updated"], "unreadable": broken,
        })
    return {"ok": True, "rows": rows}


def idea_folder(root, idea):
    folder = Path(idea) if Path(idea).is_absolute() else workspace(root) / idea
    if not (folder / "coverage.md").is_file():
        raise Failure(f"{idea} has no coverage.md")
    return folder


def template_labels():
    path = HERE.parent / "idea" / "coverage.md"
    if not path.is_file():
        return {}
    return dict(re.findall(r"^\| ([A-O]) \| ([^|]+?) \|", path.read_text(encoding="utf-8"), re.M))


def coverage(root, idea):
    path = idea_folder(root, idea) / "coverage.md"
    original = path.read_text(encoding="utf-8")
    head, body = split(original)
    cats = categories(read_frontmatter(path))
    lines = body.split("\n")
    start = next((i for i, line in enumerate(lines) if re.match(r"^\| A \|", line)), None)
    labels = template_labels()
    if start is not None:
        top = start
        while top > 0 and lines[top - 1].startswith("|"):
            top -= 1
        end = start
        while end < len(lines) and lines[end].startswith("|"):
            end += 1
        for line in lines[top:end]:
            m = re.match(r"^\| ([A-O]) \| ([^|]+?) \|", line)
            if m:
                labels[m.group(1)] = m.group(2)
        table_head = lines[top:start]
    else:
        top = end = len(lines)
        table_head = ["| Code | Category | Status | Reason (when deferred) | Updated |", "|---|---|---|---|---|"]
    rows = []
    for code in CODES:
        cat = cats[code]
        state = cat.get("status") or "missing"
        reason = str(cat.get("reason") or "").replace("|", "\\|") if state == "deferred" else ""
        rows.append(f"| {code} | {labels.get(code, code)} | {state} | {reason} | {cat.get('updated') or ''} |".replace("|  |", "| |"))
    clear = sum(1 for c in cats.values() if c.get("status") == "clear")
    after = lines[end:]
    count = next((i for i, line in enumerate(after) if re.match(r"^\*\*[^*]+\*\*:\s*\d+\D+15\s*$", line)), None)
    if count is not None:
        after[count] = re.sub(r"(:\s*)\d+", rf"\g<1>{clear}", after[count], count=1)
    else:
        after = ["", f"**Clear**: {clear} of 15"] + after
    before = lines[:top]
    if start is None:
        while before and not before[-1].strip():
            before.pop()
        before += [""]
    new = head + "\n" + "\n".join(before + table_head + rows + after)
    if start is None and not new.endswith("\n"):
        new += "\n"
    if new != original:
        write_atomic(path, new)
    return {"ok": True, "clear": clear, "of": 15}


def frontier(root, idea):
    path = idea_folder(root, idea) / "coverage.md"
    cats = categories(read_frontmatter(path))
    prereq = json.loads((HERE / "prerequisites.json").read_text(encoding="utf-8"))
    state = {code: cats[code].get("status") or "missing" for code in CODES}
    settled = {code for code, s in state.items() if s in ("clear", "deferred")}
    ready, pending = [], []
    for code in CODES:
        if state[code] not in ("missing", "partial"):
            continue
        open_prereqs = [p for p in prereq[code] if p not in settled]
        if not open_prereqs:
            ready.append({"code": code, "status": state[code]})
        elif all(state[p] == "partial" for p in open_prereqs):
            pending.append({"code": code, "status": state[code], "waits_on": open_prereqs})
    return {"ok": True, "frontier": ready, "pending": pending}


def main(argv):
    commands = {"toc": (toc, 1), "status": (status, 1), "coverage": (coverage, 2), "frontier": (frontier, 2)}
    if not argv or argv[0] not in commands or len(argv) - 1 != commands[argv[0]][1]:
        print("usage: vibebiz_ws.py toc|status <root> | coverage|frontier <root> <idea-folder>", file=sys.stderr)
        return 2
    func = commands[argv[0]][0]
    try:
        result = func(*argv[1:])
    except (Failure, FrontmatterError, OSError, UnicodeDecodeError, ValueError, KeyError) as exc:
        print(f"vibebiz_ws {argv[0]}: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
