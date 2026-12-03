#!/usr/bin/env python3
"""Script grader for evals/package/views-from-parts (spec 008 T013).

    python3 -I evals/package/views-from-parts/check.py <workspace> [--structure-only]

Passes (exit 0) when both new pages are assembled from parts and pass
`scripts/build_templates.py --verify-page`, and the previous set moved whole to
`exports/history/2026-11-05/`. Exit 1 lists each failure; exit 2 means it cannot grade
(no workspace, or `build_templates.py` has no `--verify-page` yet). `--structure-only`
skips the `--verify-page` call; it exists only to try the grader before that option lands.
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
VIEWS = (("board-deck.html", "board-deck"), ("tech-prd.html", "tech-prd"))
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
    for name, view in VIEWS:
        page = exports / name
        if not page.is_file():
            fails.append(f"exports/{name} missing")
            continue
        text = page.read_text(encoding="utf-8")
        if SEED in text:
            fails.append(f"exports/{name} is still the previous page")
        if not re.search(r"vibebiz part: [a-z0-9-]+", text):
            fails.append(f"exports/{name} holds no part comments: not assembled from parts")
        blocks = DATA_RE.findall(text)
        if len(blocks) != 1:
            fails.append(f"exports/{name} has {len(blocks)} data blocks, expected 1")
        elif "<" in blocks[0]:
            fails.append(f"exports/{name} data block holds an unescaped <")
        elif data is not None and json.loads(blocks[0]) != data:
            fails.append(f"exports/{name} data block differs from exports/data.json")
        if structure_only or data is None:
            continue
        run = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_templates.py"), "--verify-page",
                              str(page), "--data", str(data_path), "--view", view],
                             capture_output=True, text=True)
        if "unrecognized arguments" in run.stderr:
            return None, ["cannot grade: build_templates.py has no --verify-page yet"]
        if run.returncode != 0:
            fails.append(f"--verify-page {name}: " + (run.stdout + run.stderr).strip()[:300])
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
