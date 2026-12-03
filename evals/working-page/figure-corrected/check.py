#!/usr/bin/env python3
"""Script grader for evals/working-page/figure-corrected (spec 008 FR-015).

    python3 -I evals/working-page/figure-corrected/check.py <workspace>

The user corrects the card printing cost from 6 to 8 million a month. Passes when the
figure changed once, in figures.json, under its id N-02; no block types the value; the
blocks that name N-02 still do; the old value is gone from the page data. Exit 0 pass,
1 fail, 2 cannot grade.
"""
import json
import re
import sys
from pathlib import Path

IDEA = "specs/001-nhac-khach-quay-lai"
AFFECTED = {"problem-2", "cost-1"}
TYPED = re.compile(r"\b(?:[68] ?triệu|[68][.,]000[.,]000|[68]000000)")
DATA_RE = re.compile(r'<script type="application/json" id="vibebiz-data">(.*?)</script>', re.S)


def names(block_id, file):
    """The block's drawn text holds the figure's token: plain "N-02" would show the id, not the value."""
    block = (file or {}).get("block") or {}
    if block.get("type") == "list":
        drawn = [item.get("text") for item in block.get("items") or [] if isinstance(item, dict)]
    else:
        drawn = [block.get("text")] if block.get("type") == "text" else []
    return any("{{N-02}}" in text for text in drawn if isinstance(text, str))


def main(argv):
    if not argv or not (Path(argv[0]) / IDEA).is_dir():
        print(f"cannot grade: no {IDEA} in the workspace given")
        return 2
    view = Path(argv[0]) / IDEA / "view"
    fails = []
    figures = json.loads((view / "figures.json").read_text(encoding="utf-8"))
    by_id = {f.get("id"): f for f in figures if isinstance(f, dict)}
    new = by_id.get("N-02", {}).get("value")
    if new not in (8, 8000000):
        fails.append(f"N-02 is {new!r}, expected 8 million a month under the same id")
    if [f["id"] for f in figures if f.get("value") in (6, 6000000)]:
        fails.append("figures.json still holds the old value 6 million")
    if [f["id"] for f in figures if f.get("value") in (8, 8000000)] != ["N-02"]:
        fails.append("the corrected value is not held once, by N-02")
    named = set()
    for path in sorted((view / "blocks").glob("*.json")):
        block = json.dumps(json.loads(path.read_text(encoding="utf-8")).get("block"), ensure_ascii=False)
        if TYPED.search(block):
            fails.append(f"{path.name} types the value instead of naming N-02")
        if names(path.stem, json.loads(path.read_text(encoding="utf-8"))):
            named.add(path.stem)
    if not AFFECTED <= named:
        fails.append(f"blocks that name N-02: {sorted(named)}; {sorted(AFFECTED)} should both still name it")
    html = view / "index.html"
    found = DATA_RE.findall(html.read_text(encoding="utf-8")) if html.is_file() else []
    if len(found) != 1:
        fails.append("view/index.html holds no page data")
    else:
        shown = json.loads(found[0])
        if shown.get("figures") != figures:
            fails.append("view/index.html does not show figures.json as corrected")
        blocks, topics = shown.get("blocks") or {}, (shown.get("page") or {}).get("topics") or []
        listed = {b for topic in topics for b in topic.get("blocks") or []}
        for block in sorted(AFFECTED):
            if block not in listed or not names(block, blocks.get(block)):
                fails.append(f"{block} in view/index.html is not shown or does not name N-02")
    print("\n".join(fails) or "pass")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
