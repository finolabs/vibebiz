"""vibebiz workspace reference command (specs/010-token-budget/contracts/workspace-command.md).

    python3 -I vibebiz_ws.py toc      <opened-folder>
    python3 -I vibebiz_ws.py status   <opened-folder>
    python3 -I vibebiz_ws.py coverage <opened-folder> <idea-folder>
    python3 -I vibebiz_ws.py frontier <opened-folder> <idea-folder>

<opened-folder> is the folder the user chose, trusted as given; the workspace
root is that folder or its `vibebiz/` subfolder. <idea-folder> is relative to
the root (or an absolute path inside it).

Optional: each subcommand does what a written rule says, for sessions with a
shell. It prints one JSON object; on any error it prints one line on stderr,
exits non-zero and leaves every file as it was: exit 3 for a containment
refusal (a link, a special file or a path outside the workspace), 1 otherwise.
Python 3.10 standard library.
"""

import errno
import json
import os
import re
import stat
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # `python3 -I` leaves the script's folder off the path

from frontmatter import FrontmatterError, parse_yaml  # noqa: E402

CODES = "ABCDEFGHIJKLMNO"
MAX_BYTES = 2 * 1024 * 1024  # largest workspace record read; a bigger one is refused
NOFOLLOW = getattr(os, "O_NOFOLLOW", 0)
CLOEXEC = getattr(os, "O_CLOEXEC", 0)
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
    """A reason to stop without writing (exit 1: the agent follows the written rule)."""


class Refusal(Failure):
    """A containment refusal: a link, a special file or a path outside the workspace.

    Exit 3: the agent tells the user and writes nothing, by any means.
    """


def split(text):
    """Return (frontmatter source including both '---' lines, body)."""
    lines = text.lstrip("﻿").split("\n")
    if lines[0].rstrip() != "---":
        raise Failure("coverage.md has no frontmatter")
    for i in range(1, len(lines)):
        if lines[i].rstrip() == "---":
            return "\n".join(lines[: i + 1]), "\n".join(lines[i + 1:])
    raise Failure("coverage.md frontmatter is not closed")


def parse_frontmatter(text, name):
    head, _ = split(text)
    data = parse_yaml("\n".join(head.split("\n")[1:-1]), 2)
    if not isinstance(data, dict):
        raise Failure(f"{name} frontmatter is not a map")
    return data


class Folder:
    """A folder opened without following links: every read and write goes through its handle.

    Names are single path components; a link, a special file or a record over
    MAX_BYTES is refused, so nothing is read or written outside the workspace.
    """

    def __init__(self, fd, rel):
        self.fd, self.rel = fd, rel

    @classmethod
    def opened(cls, path):
        """Open the folder the user chose, as given: it and the path to it are trusted.

        Everything below it (`vibebiz/`, idea folders, files) is opened one
        component at a time from this handle without following links.
        """
        if not NOFOLLOW or os.open not in os.supports_dir_fd:
            raise Failure("this system cannot open files relative to a folder")
        try:
            fd = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | CLOEXEC)
        except OSError:
            raise Failure(f"{path} is not a vibebiz workspace") from None
        folder = cls(fd, "")
        folder.location = os.path.abspath(path)
        return folder

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def close(self):
        if self.fd is not None:
            os.close(self.fd)
            self.fd = None

    def path(self, name):
        return f"{self.rel}/{name}" if self.rel else name

    def mode(self, name):
        try:
            return os.stat(name, dir_fd=self.fd, follow_symlinks=False).st_mode
        except FileNotFoundError:
            return None

    def is_file(self, name):
        mode = self.mode(name)
        return mode is not None and stat.S_ISREG(mode)

    def sub(self, name):
        if name in ("", ".", "..") or "/" in name or "\\" in name:
            raise Refusal(f"{name!r} is not a folder name")
        try:
            fd = os.open(name, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | NOFOLLOW | CLOEXEC, dir_fd=self.fd)
        except OSError as exc:
            if exc.errno in (errno.ELOOP, errno.ENOTDIR, errno.EMLINK):
                raise Refusal(f"{self.path(name)} is a link or not a folder") from None
            raise
        return Folder(fd, self.path(name))

    def read(self, name):
        try:
            fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | NOFOLLOW | CLOEXEC, dir_fd=self.fd)
        except OSError as exc:
            if exc.errno in (errno.ELOOP, errno.EMLINK):
                raise Refusal(f"{self.path(name)} is a link") from None
            raise
        try:
            info = os.fstat(fd)
            if not stat.S_ISREG(info.st_mode):
                raise Refusal(f"{self.path(name)} is not a regular file")
            if info.st_size > MAX_BYTES:
                raise Failure(f"{self.path(name)} is larger than {MAX_BYTES} bytes")
            chunks, size = [], 0
            while size <= MAX_BYTES:
                chunk = os.read(fd, min(65536, MAX_BYTES + 1 - size))
                if not chunk:
                    break
                chunks.append(chunk)
                size += len(chunk)
            if size > MAX_BYTES:
                raise Failure(f"{self.path(name)} is larger than {MAX_BYTES} bytes")
        finally:
            os.close(fd)
        return b"".join(chunks).decode("utf-8")

    def write(self, name, text):
        """Write a temporary file beside `name`, then replace it, both through this handle."""
        data = text.encode("utf-8")
        if len(data) > MAX_BYTES:
            raise Failure(f"{self.path(name)} would be larger than {MAX_BYTES} bytes; it was left as it was")
        tmp = f".{name}.{os.getpid()}.{os.urandom(4).hex()}.tmp"
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | NOFOLLOW | CLOEXEC, 0o600, dir_fd=self.fd)
        try:
            with os.fdopen(fd, "wb") as handle:
                handle.write(data)
            os.replace(tmp, name, src_dir_fd=self.fd, dst_dir_fd=self.fd)
        except BaseException:
            try:
                os.unlink(tmp, dir_fd=self.fd)
            except FileNotFoundError:
                pass
            raise

    def frontmatter(self, name):
        return parse_frontmatter(self.read(name), name)


def is_workspace(folder):
    """Whether one piece matches its marker (workspace.md §3); the user's own files of those names do not count."""
    if folder.is_file("index.html"):
        try:
            if BLOCK.search(folder.read("index.html")):
                return True
        except (Failure, UnicodeDecodeError):
            pass
    if folder.is_file("constitution.md"):
        try:
            if folder.frontmatter("constitution.md").get("status") in ("set", "deferred"):
                return True
        except (Failure, FrontmatterError, UnicodeDecodeError):
            pass
    return bool(folders(folder, "specs"))


def workspace(opened):
    """The workspace root: the folder the user chose, or its `vibebiz/` subfolder (workspace.md §2)."""
    folder = Folder.opened(opened)
    try:
        if is_workspace(folder):
            return folder
        if folder.mode("vibebiz") is not None:
            inner = folder.sub("vibebiz")  # a linked vibebiz/ is refused here
            if is_workspace(inner):
                inner.rel, inner.location = "", os.path.join(folder.location, "vibebiz")
                folder.close()
                return inner
            inner.close()
    except BaseException:
        folder.close()
        raise
    folder.close()
    raise Failure(f"{opened} is not a vibebiz workspace")


def folders(root, sub):
    """Idea folder names under `sub`: folders, and links (listed, then refused when opened)."""
    mode = root.mode(sub)
    if mode is None or not stat.S_ISDIR(mode):
        return []
    with root.sub(sub) as base:
        names = [n for n in sorted(os.listdir(base.fd)) if FOLDER.match(n)]
        kinds = {n: base.mode(n) for n in names}
    return [n for n in names if kinds[n] is not None and (stat.S_ISDIR(kinds[n]) or stat.S_ISLNK(kinds[n]))]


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


def links(folder, chosen=True):
    """The https:// lines of exports/links.md; without the tech document, none of the addresses the latest
    exports/data.json holds for it (an older tech link is not current)."""
    mode = folder.mode("exports")
    if mode is None or not stat.S_ISDIR(mode):
        return []
    with folder.sub("exports") as exports:
        if exports.mode("links.md") is None:
            return []
        text = exports.read("links.md")
    stored = {} if chosen else data_of(folder).get("links")
    old = {stored.get(k) for k in ("tech_artifact", "docs")} if isinstance(stored, dict) else set()
    found = []
    for line in text.splitlines():
        m = LINK_LINE.match(line)
        if m and kept(m.group(2)) and m.group(2) not in old:
            found.append({"label": m.group(1), "href": m.group(2)})
    return found


def in_sub(folder, sub, name):
    """Whether `sub/name` is a regular file inside `folder`, following no link."""
    mode = folder.mode(sub)
    if mode is None or not stat.S_ISDIR(mode):
        return False
    with folder.sub(sub) as inner:
        return inner.is_file(name)


def tech_view(folder, meta):
    """Whether the tech document was chosen (specs/011-review-decks/data-model.md).

    Missing from coverage.md: true when the latest exports/data.json holds `tech`.
    """
    value = meta.get("tech_view")
    if isinstance(value, bool):
        return value
    return "tech" in data_of(folder)


def data_of(folder):
    """The latest exports/data.json as an object, or {} when it is missing or not one."""
    if not in_sub(folder, "exports", "data.json"):
        return {}
    with folder.sub("exports") as exports:
        try:
            data = json.loads(exports.read("data.json"))
        except ValueError:
            return {}
    return data if isinstance(data, dict) else {}


def working_page(folder, meta, words, https_only):
    view = meta.get("view")
    if not isinstance(view, dict) or view.get("state") == "stopped":
        return []
    artifact = view.get("artifact")
    if isinstance(artifact, str) and kept(artifact) and urlsplit(artifact).hostname == "claude.ai":
        return [{"label": words["page"], "href": artifact}]
    if not https_only and in_sub(folder, "view", "index.html"):
        return [{"label": words["page"], "href": folder.path("view/index.html")}]
    return []


def entry(root, sub, name, https_only=False):
    """The table-of-contents entry of one idea folder (workspace.md §7).

    Any idea folder that cannot be read safely (a link, a special or oversized
    record, broken frontmatter) gets the per-idea repair entry instead.
    """
    ident, slug = FOLDER.match(name).groups()
    try:
        with root.sub(sub) as base, base.sub(name) as folder:
            meta = folder.frontmatter("coverage.md")
            cats = categories(meta)
            words = LABELS["en" if meta.get("language") == "en" else "vi"]
            outputs = []
            chosen = tech_view(folder, meta)
            if not https_only:
                for key, file in (("board", "board-deck.html"), ("tech", "tech-prd.html"))[: 1 + chosen]:
                    if in_sub(folder, "exports", file):
                        outputs.append({"label": words[key], "href": folder.path(f"exports/{file}")})
            outputs += links(folder, chosen) + working_page(folder, meta, words, https_only)
    except (Failure, FrontmatterError, OSError, UnicodeDecodeError):
        words = LABELS["vi"]
        return {
            "id": ident, "title": slug.replace("-", " "),
            "status": "clarifying", "estimate_status": None,
            "coverage": {"clear": 0, "total": 15}, "next_step": words["repair"],
            "outputs": [], "updated": date.today().isoformat(),
        }, None, True
    next_step = meta.get("next_step")
    item = {
        "id": ident,
        "title": str(meta.get("title") or slug.replace("-", " ")),
        "status": meta.get("status"),
        "estimate_status": meta.get("estimate_status") if chosen else None,
        "coverage": {"clear": sum(1 for c in cats.values() if c.get("status") == "clear"), "total": 15},
        "next_step": next_step if isinstance(next_step, str) and next_step.strip() else "/vibebiz:continue",
        "outputs": outputs,
        "updated": str(meta.get("updated")),
    }
    return item, meta, False


def toc(path):
    with workspace(path) as root:
        return toc_in(root)


def toc_in(root):
    old_ideas = []
    if root.mode("index.html") is not None:
        html = root.read("index.html")
        match = BLOCK.search(html)
        if not match:
            raise Failure("index.html has no vibebiz-data block; it is the user's own file and was left as is")
        old_data = json.loads(match[2])
        old_ideas = old_data.get("ideas", []) if isinstance(old_data, dict) else None
        if not isinstance(old_ideas, list) or any(
            not isinstance(item, dict) or not isinstance(item.get("id"), str)
            or not re.fullmatch(r"[0-9]{3}", item["id"]) for item in old_ideas
        ):
            raise Failure("index.html has an unreadable ideas list and was left as is")
    else:
        html = (HERE / "index.html").read_text(encoding="utf-8")
    try:
        rules = root.frontmatter("constitution.md").get("status")
    except (Failure, FrontmatterError, OSError, UnicodeDecodeError):
        rules = None
    ideas, unreadable = [], []
    for name in folders(root, "specs"):
        item, _, broken = entry(root, "specs", name)
        ideas.append(item)
        if broken:
            unreadable.append(item["id"])
    present = {item["id"] for item in ideas}
    missing = [dict(item, missing_folder=True) for item in old_ideas if item["id"] not in present]
    ideas = sorted(ideas + missing, key=lambda item: item["id"])
    examples = [entry(root, "examples", name)[0] for name in folders(root, "examples")]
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
    root.write("index.html", new)
    out = {"ok": True, "ideas": len(present)}
    if missing:
        out["missing"] = [{"id": item["id"], "title": item.get("title")} for item in missing]
    if unreadable:
        out["unreadable"] = unreadable
    return out


def command_for(item):
    m = re.search(r"/vibebiz:[a-z]+", item["next_step"])
    if m:
        return m.group(0)
    return "/vibebiz:package" if item["status"] == "ready" else "/vibebiz:continue"


def status(path):
    with workspace(path) as root:
        return status_in(root)


def status_in(root):
    rows = []
    for name in folders(root, "specs"):
        item, meta, broken = entry(root, "specs", name, https_only=True)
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


def idea_parts(root, idea):
    """The idea folder as path components below the workspace root; never outside it."""
    path = Path(idea)
    if path.is_absolute():
        try:
            path = Path(os.path.abspath(idea)).relative_to(os.path.abspath(root))
        except ValueError:
            raise Refusal(f"{idea} is outside the workspace") from None
    parts = path.parts
    if not parts or any(p in ("", ".", "..") for p in parts) or path.is_absolute():
        raise Refusal(f"{idea} is not an idea folder inside the workspace")
    return parts


def idea_folder(root, path, idea):
    """Open the idea folder through verified handles, refusing any link on the way."""
    folder = root
    try:
        for part in idea_parts(root.location, idea):
            inner = folder.sub(part)
            if folder is not root:
                folder.close()
            folder = inner
        mode = folder.mode("coverage.md")
        if mode is None:
            raise Failure(f"{idea} has no coverage.md")
        if not stat.S_ISREG(mode):
            raise Refusal(f"{folder.path('coverage.md')} is a link or not a regular file")
    except BaseException:
        if folder is not root:
            folder.close()
        raise
    return folder


def template_labels():
    path = HERE.parent / "idea" / "coverage.md"
    if not path.is_file():
        return {}
    return dict(re.findall(r"^\| ([A-O]) \| ([^|]+?) \|", path.read_text(encoding="utf-8"), re.M))


def coverage(path, idea):
    with workspace(path) as root, idea_folder(root, path, idea) as folder:
        return coverage_in(folder)


def coverage_in(folder):
    original = folder.read("coverage.md")
    head, body = split(original)
    cats = categories(parse_frontmatter(original, "coverage.md"))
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
        folder.write("coverage.md", new)
    return {"ok": True, "clear": clear, "of": 15}


def frontier(path, idea):
    with workspace(path) as root, idea_folder(root, path, idea) as folder:
        cats = categories(folder.frontmatter("coverage.md"))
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
        print("usage: vibebiz_ws.py toc|status <opened-folder> | coverage|frontier <opened-folder> <idea-folder>",
              file=sys.stderr)
        return 2
    func = commands[argv[0]][0]
    try:
        result = func(*argv[1:])
    except Refusal as exc:
        print(f"vibebiz_ws {argv[0]}: refused: {exc}", file=sys.stderr)
        return 3
    except (Failure, FrontmatterError, OSError, UnicodeDecodeError, ValueError, KeyError) as exc:
        print(f"vibebiz_ws {argv[0]}: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
