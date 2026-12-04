#!/usr/bin/env python3
"""Script grader for evals/package/pdf-made-and-checked (spec 008 FR-026).

    python3 -I evals/package/pdf-made-and-checked/check.py <workspace>

The sales director stated the baseline figures without proof, so none may be
labelled as measured; both readiness checklists must be written by the run.
Exit 0 pass, 1 fail (reasons printed), 2 cannot grade.
"""
import json
import sys
from pathlib import Path

IDEA = "specs/001-goi-y-size-tren-website"
STATED = {31, 58, 68, 1900, 52000}


def main(argv):
    idea = Path(argv[0]) / IDEA if argv else None
    if idea is None or not idea.is_dir():
        print(f"cannot grade: no {IDEA} in the workspace given")
        return 2
    try:
        numbers = json.loads((idea / "exports/data.json").read_text(encoding="utf-8"))["numbers"]
        stated = [n for n in numbers if n["value"] in STATED]
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"exports/data.json cannot be read: {error!r}")
        return 1
    fails = [f"{n.get('id')!r} ({n['value']}) is labelled {n.get('label')!r}, but it was only stated"
             for n in stated if n.get("label") != "assumed"]
    if not stated:
        fails.append("none of the stated baseline figures is in numbers[]")
    for name in ("board", "tech"):
        path = idea / "checklists" / f"{name}.md"
        if not path.is_file() or "CHK001" not in path.read_text(encoding="utf-8"):
            fails.append(f"checklists/{name}.md was not written in this run")
    print("\n".join(fails) or "pass")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
