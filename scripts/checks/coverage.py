#!/usr/bin/env python3
"""Coverage check (spec 009, FR-027a, SC-011, research R4): every template element has a case in the guidance.

Lists each registered block key, the nine layouts, the cover and closing pages, the optional fields and the new
tech-view and working-page elements, with the case in the packaging guidance that makes the agent produce it,
and reports the ones without a case:

- a block key: a guide beside its part (src/templates/exports/parts/<part>/guide.md) and either a row of the
  framework map (core/export-guidelines.md) or a "When to use" section in that guide;
- a layout: a framework-map row or a rule in the guidance naming it;
- the cover or closing page: a rule in the guidance naming it;
- an optional field: a line in core/package.md §6 naming it;
- a new tech or working element: a rule in the guidance naming it.

Python 3.10+ standard library only. Development-only; never shipped.

Usage:
    python3 scripts/checks/coverage.py            # print every element and its case; exit 1 on any gap
    python3 scripts/checks/coverage.py --gaps     # print the gaps only

The build runs it from `build_templates.py --check`; it blocks the build only once `GATE` in build_templates.py
is turned on (stage 2 of spec 009). Until then its gaps are expected and reported, not failed.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# Spec 009 data-model "exports/data.json additions" and FR-011: the approved layouts, pages and fields.
LAYOUTS = ["hero-side", "bento", "hero-full", "top-kpi-strip", "focus-banner", "split-50",
           "annotated", "title-rail", "statement"]
PAGES = {"cover": r"\bcover (page|slide)\b|\btrang bìa\b", "closing": r"`board\.closing`"}
FIELDS = ["board.slides[].section", "board.closing", "numbers[].name", "numbers[].publication", "numbers[].locator"]
# New tech-view and working-page elements (User Stories 3 and 4); stage 3 of spec 009 adds their names here.
NEW_ELEMENTS: list[str] = []

GUIDANCE = ["core/export-guidelines.md", "core/package.md"]
MAP_FILE = "core/export-guidelines.md"
PACKAGE_FILE = "core/package.md"
FIELDS_SECTION = "## 6."

_TYPE_RE = re.compile(r'`([a-z][a-z-]*)`(?:\s*\(`(?:form|kind):\s*"([a-z][a-z-]*)"`\))?')


def _read(root: Path, rel: str) -> str:
    path = root / rel
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def map_rows(text: str) -> list[dict]:
    """The framework map's rows: id, block cell and layout cell. A row is a table line whose second cell is a
    backticked framework id and whose fifth cell names a composition."""
    rows = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5 or not cells[0].isdigit():
            continue
        rows.append({"id": cells[1].strip("`"), "block": cells[3], "layout": cells[4]})
    return rows


def keys_named(cell: str, manifest: dict) -> set[str]:
    """The block keys a map cell names, by the manifest's variant rule."""
    out = set()
    blocks = manifest.get("blocks", {})
    variants = manifest.get("variants", {})
    defaults = manifest.get("defaults", {})
    for typ, value in _TYPE_RE.findall(cell):
        if value and f"{typ}/{value}" in blocks:
            out.add(f"{typ}/{value}")
        elif typ in variants and typ in defaults:
            out.add(defaults[typ])
        elif typ in blocks:
            out.add(typ)
    return out


def _section(text: str, heading: str) -> str:
    """The text of the `## N.` section that starts with `heading`, up to the next `## ` heading."""
    at = text.find("\n" + heading)
    if at < 0:
        return ""
    end = text.find("\n## ", at + 1)
    return text[at:end if end >= 0 else len(text)]


def _has_use(guide: str) -> bool:
    use = re.search(r"^#+\s*When to use\s*$(.*?)(?=^#|\Z)", guide, re.M | re.S | re.I)
    return bool(use and use.group(1).strip())


def report(root: Path = ROOT) -> dict:
    """Every element with its case or None: {"blocks": {key: case}, "layouts": ..., "pages": ..., ...}."""
    manifest_path = root / "templates" / "exports" / "parts" / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.is_file() else {}
    guidance = "\n".join(_read(root, rel) for rel in GUIDANCE)
    rows = map_rows(_read(root, MAP_FILE))
    fields_text = _section(_read(root, PACKAGE_FILE), FIELDS_SECTION)
    out: dict[str, dict[str, str | None]] = {"blocks": {}, "layouts": {}, "pages": {}, "fields": {}, "elements": {}}

    for key, parts in sorted(manifest.get("blocks", {}).items()):
        part = parts[-1] if parts else key.replace("/", "-")
        guide_rel = f"src/templates/exports/parts/{part}/guide.md"
        guide = _read(root, guide_rel)
        mapped = [r["id"] for r in rows if key in keys_named(r["block"], manifest)]
        if not guide:
            out["blocks"][key] = None
        elif mapped:
            out["blocks"][key] = f"{guide_rel}; map: {', '.join(mapped)}"
        elif _has_use(guide):
            out["blocks"][key] = f"{guide_rel}: When to use"
        else:
            out["blocks"][key] = None

    for name in LAYOUTS:
        mapped = [r["id"] for r in rows if f"`{name}`" in r["layout"]]
        if mapped:
            out["layouts"][name] = "map: " + ", ".join(mapped)
        else:
            out["layouts"][name] = "rule" if f"`{name}`" in guidance else None

    for page, pattern in PAGES.items():
        out["pages"][page] = "rule" if re.search(pattern, guidance, re.I) else None

    for field in FIELDS:
        out["fields"][field] = "package §6" if f"`{field}`" in fields_text else None

    for name in NEW_ELEMENTS:
        out["elements"][name] = "rule" if f"`{name}`" in guidance else None
    return out


def gaps(rep: dict) -> list[str]:
    return [f"{kind[:-1]} {name}: no case in the guidance"
            for kind, items in rep.items() for name, case in items.items() if case is None]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Check that every template element has a case in the guidance.")
    parser.add_argument("--gaps", action="store_true", help="Print the gaps only.")
    args = parser.parse_args(argv)
    rep = report()
    if not args.gaps:
        for kind, items in rep.items():
            for name, case in items.items():
                print(f"{kind[:-1]} {name}: {case or 'GAP'}")
    found = gaps(rep)
    for g in found:
        print(f"coverage: {g}", file=sys.stderr)
    total = sum(len(v) for v in rep.values())
    print(f"coverage: {total - len(found)} of {total} elements have a case; {len(found)} gaps", file=sys.stderr)
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
