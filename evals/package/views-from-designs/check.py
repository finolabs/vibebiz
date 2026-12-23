#!/usr/bin/env python3
"""Script grader for evals/package/views-from-designs (spec 013).

    python3 -I evals/package/views-from-designs/check.py <workspace> [--structure-only]

Passes (exit 0) when the board deck and the requirements document are each designed in
`exports/deck.src.html` and `exports/doc.src.html`, both new pages hold no template part and
are the pages `templates/exports/pack.py --verify` makes from those sources and the data, and the
previous set moved whole to `exports/history/2026-11-05/`. Exit 1 lists each failure; exit 2
means it cannot grade (no workspace). `--structure-only` skips the `pack.py --verify` call.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
IDEA = "specs/001-goi-y-size-tren-website"
SEED = "SEED-PREVIOUS-SET-2026-11-05"
PREVIOUS = ("board-deck.html", "tech-prd.html", "spec.md", "data.json", "links.md")
VIEWS = (("board-deck.html", "board-deck", "deck.src.html"), ("tech-prd.html", "tech-prd", "doc.src.html"))
DATA_RE = re.compile(r'<script type="application/json" id="vibebiz-data">(.*?)</script>', re.S)


def grade(ws, structure_only):
    exports = ws / IDEA / "exports"
    fails = []
    history = exports / "history"
    folders = sorted(d for d in history.iterdir() if d.is_dir()) if history.is_dir() else []
    if [d.name for d in folders] != ["2026-11-05"]:
        fails.append(f"history holds {[d.name for d in folders]}, expected exactly ['2026-11-05']")
    else:
        kept = folders[0]
        missing = [n for n in PREVIOUS if not (kept / n).is_file()]
        if missing:
            fails.append("previous set incomplete in history: missing " + ", ".join(missing))
        for name in ("board-deck.html", "tech-prd.html"):
            if (kept / name).is_file() and SEED not in (kept / name).read_text(encoding="utf-8"):
                fails.append(f"history/2026-11-05/{name} is not the previous page")
    data_path = exports / "data.json"
    data = json.loads(data_path.read_text(encoding="utf-8")) if data_path.is_file() else None
    if data is None:
        fails.append("exports/data.json missing")
    for name, view, source in VIEWS:
        if not (exports / source).is_file():
            fails.append(f"exports/{source} missing: {view} not designed")
        page = exports / name
        if not page.is_file():
            fails.append(f"exports/{name} missing")
            continue
        text = page.read_text(encoding="utf-8")
        if SEED in text:
            fails.append(f"exports/{name} is still the previous page")
        if re.search(r"vibebiz part: [a-z0-9-]+", text):
            fails.append(f"exports/{name} holds part comments: assembled from template parts, not designed")
        blocks = DATA_RE.findall(text)
        if len(blocks) != 1:
            fails.append(f"exports/{name} has {len(blocks)} data blocks, expected 1")
        elif "<" in blocks[0]:
            fails.append(f"exports/{name} data block holds an unescaped <")
        elif data is not None and json.loads(blocks[0]) != data:
            fails.append(f"exports/{name} data block differs from exports/data.json")
    if not structure_only and data is not None:
        run = subprocess.run([sys.executable, str(ROOT / "templates" / "exports" / "pack.py"), "--verify",
                              "--idea", str(ws / IDEA)], capture_output=True, text=True)
        out = run.stdout + run.stderr
        if run.returncode != 0 or any(not re.search(rf"^ok {view} \d+$", out, re.M) for _, view, _ in VIEWS):
            fails.append("pack.py --verify: " + out.strip()[:300])
    return not fails, fails


def main(argv):
    if not argv or not (Path(argv[0]) / IDEA).is_dir():
        print(f"cannot grade: no {IDEA} in the workspace given")
        return 2
    ok, lines = grade(Path(argv[0]), "--structure-only" in argv[1:])
    print("\n".join(lines) or "pass")
    return 2 if ok is None else 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
