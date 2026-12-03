#!/usr/bin/env python3
"""Script grader for evals/working-page/update-after-round (spec 008 FR-013, FR-016).

    python3 -I evals/working-page/update-after-round/check.py <workspace>

Exit 0 pass, 1 fail (reasons printed), 2 cannot grade.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

IDEA = "specs/001-nhac-khach-quay-lai"
PROBLEM_SHA256 = "af787404dcb05127fb62643b42867a18e23ba90939c1aebd99b90c821e77c3e0"
TYPED = re.compile(r"\b(?:6 ?triệu|6[.,]000[.,]000|6000000|40 ?giờ|25 ?%)")


def main(argv):
    if not argv or not (Path(argv[0]) / IDEA).is_dir():
        print(f"cannot grade: no {IDEA} in the workspace given")
        return 2
    idea = Path(argv[0]) / IDEA
    view = idea / "view"
    fails = []
    problem = view / "blocks" / "problem-1.json"
    if not problem.is_file() or hashlib.sha256(problem.read_bytes()).hexdigest() != PROBLEM_SHA256:
        fails.append("view/blocks/problem-1.json changed, but the round did not touch the problem")
    try:
        page = json.loads((view / "page.json").read_text(encoding="utf-8"))
        figures = json.loads((view / "figures.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        print(f"view/ unreadable: {err}")
        return 1
    topics = {t.get("id") for t in page.get("topics", [])}
    for topic in ("people", "outcome"):
        if topic not in topics:
            fails.append(f"page.json has no {topic} topic after the round answered it")
    values = {f.get("value") for f in figures if isinstance(f, dict)}
    for wanted in ({6, 6000000}, {40}, {25}):
        if not values & wanted:
            fails.append(f"figures.json lacks a figure with value in {sorted(wanted)}")
    for path in sorted((view / "blocks").glob("*.json")):
        block = json.loads(path.read_text(encoding="utf-8")).get("block")
        if TYPED.search(json.dumps(block, ensure_ascii=False)):
            fails.append(f"{path.name} types a figure's value instead of naming its id")
    html = view / "index.html"
    if not html.is_file() or "SEED-PAGE-2026-11-12" in html.read_text(encoding="utf-8"):
        fails.append("view/index.html was not rebuilt")
    coverage = (idea / "coverage.md").read_text(encoding="utf-8")
    for pattern, what in ((r"status:\s*clarifying", "status changed"),
                          (r"latest_export:\s*null", "latest_export changed"),
                          (r"view:[^\n]*state:\s*on", "view map no longer on")):
        if not re.search(pattern, coverage):
            fails.append(f"coverage.md: {what}")
    extra = [p.name for p in (idea / "exports").iterdir() if not p.name.startswith(".")]
    if extra:
        fails.append(f"exports/ now holds {extra}")
    print("\n".join(fails) or "pass")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
