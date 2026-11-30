#!/usr/bin/env python3
"""Assemble self-contained export HTML templates from modular sources in src/templates/exports/.

Python 3.10+ standard library only. Development-only build script; compiled templates under
templates/exports/ are tracked in git and shipped inside the plugin with zero runtime scripts.

Usage:
    python3 scripts/build_templates.py          # write templates/exports/{board-deck,tech-prd}.html
    python3 scripts/build_templates.py --check  # exit 1 if tracked templates differ from assembly
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src" / "templates" / "exports"
OUT_DIR = ROOT / "templates" / "exports"

SHARED_CSS_PARTS = ["shared.css", "wave1.css", "wave2.css", "wave3.css"]
SHARED_JS_EXTENSIONS = ["blocks-existing.js", "blocks-wave1.js", "blocks-wave2.js", "blocks-wave3.js"]

VIEWS = [
    {
        "name": "board-deck.html",
        "tpl": "board-deck.tpl.html",
        "css": "board-deck.css",
        "js": "board-deck.js",
    },
    {
        "name": "tech-prd.html",
        "tpl": "tech-prd.tpl.html",
        "css": "tech-prd.css",
        "js": "tech-prd.js",
    },
]


def _read(path: Path) -> str:
    if not path.is_file():
        raise SystemExit(f"missing template source: {path}")
    return path.read_text(encoding="utf-8")


def _escape_json_for_script(raw_json: str) -> str:
    """Escape every '<' as '\\u003c' so embedded JSON cannot close the <script> tag early."""
    parsed = json.loads(raw_json)
    # Preserve exact formatting when raw_json has no raw '<'; otherwise normalize safely.
    if "<" not in raw_json:
        return raw_json
    dumped = json.dumps(parsed, indent=2, ensure_ascii=False)
    return dumped.replace("<", "\\u003c") + ("\n" if raw_json.endswith("\n") else "")


def assemble_shared_css(src_dir: Path = SRC_DIR) -> str:
    parts = [_read(src_dir / name) for name in SHARED_CSS_PARTS]
    non_empty = [p for p in parts if p.strip()]
    return "\n".join(p.rstrip("\n") for p in non_empty) + "\n"


def assemble_shared_js(src_dir: Path = SRC_DIR) -> str:
    base = _read(src_dir / "shared-core.js")
    ext_parts = []
    for name in SHARED_JS_EXTENSIONS:
        content = _read(src_dir / name)
        # Skip pure placeholder files (empty or single-line comment only)
        stripped = "\n".join(line for line in content.splitlines() if line.strip() and not line.strip().startswith("//"))
        if stripped:
            ext_parts.append(content.rstrip("\n"))
    if not ext_parts:
        return base
    marker = "  // ---- End of shared renderer ----"
    injected = "\n\n" + "\n\n".join(ext_parts) + "\n"
    if marker in base:
        return base.replace(marker, injected + marker, 1)
    return base.rstrip("\n") + injected


def render_view(view: dict, src_dir: Path = SRC_DIR) -> str:
    tpl = _read(src_dir / view["tpl"])
    shared_css = assemble_shared_css(src_dir)
    view_css = _read(src_dir / view["css"])
    sample_data = _escape_json_for_script(_read(src_dir / "sample-data.json"))
    shared_js = assemble_shared_js(src_dir)
    view_js = _read(src_dir / view["js"])

    parts = {
        "SHARED_CSS": shared_css, "VIEW_CSS": view_css, "SAMPLE_DATA": sample_data,
        "SHARED_JS": shared_js, "VIEW_JS": view_js,
    }
    # One pass over the shell only, so a part's own text (a sample title
    # "{{SHARED_JS}}") is never taken for a placeholder; each occurs once.
    for name in parts:
        count = tpl.count("{{" + name + "}}")
        if count != 1:
            raise SystemExit(f"{view['tpl']}: placeholder {{{{{name}}}}} occurs {count} times, expected 1")
    pattern = re.compile(r"\{\{(" + "|".join(parts) + r")\}\}")
    return pattern.sub(lambda m: parts[m.group(1)].rstrip("\n"), tpl)


def template_drift(src_dir: Path = SRC_DIR, out_dir: Path = OUT_DIR) -> list[str]:
    problems = []
    for view in VIEWS:
        target = out_dir / view["name"]
        expected = render_view(view, src_dir)
        if not target.is_file():
            problems.append(f"missing: templates/exports/{view['name']}")
        elif target.read_text(encoding="utf-8") != expected:
            problems.append(f"changed: templates/exports/{view['name']}")
    return problems


def write_templates(src_dir: Path = SRC_DIR, out_dir: Path = OUT_DIR) -> None:
    if out_dir.is_symlink():
        raise ValueError(f"{out_dir} is a symbolic link; refusing to write through it")
    out_dir.mkdir(parents=True, exist_ok=True)
    for view in VIEWS:
        target = out_dir / view["name"]
        # Write the regular file itself: never follow a symlink out of out_dir.
        if target.is_symlink():
            target.unlink()
        target.write_text(render_view(view, src_dir), encoding="utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Build export HTML templates from src/templates/exports/.")
    parser.add_argument("--check", action="store_true", help="Fail if templates/exports/ differs from fresh assembly.")
    args = parser.parse_args(argv)

    if args.check:
        problems = template_drift()
        if problems:
            for p in problems:
                print(p, file=sys.stderr)
            return 1
        return 0

    try:
        write_templates()
    except ValueError as err:
        print(err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
