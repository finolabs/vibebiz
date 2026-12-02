"""Palette and brand-theme checks for the export templates (spec 007).

Checks that the default Finolabs palette in shared.css meets WCAG AA for text in
both views and in light, dark and print, and that the renderer derives and
nudges a brand colour from data.json "theme" until it meets AA, ignoring any
value that is not a #hex colour or a plain font name.

Run:
    python3 -m unittest discover -s scripts/checks -p 'test_theme.py' -v
"""
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_templates  # noqa: E402

NODE = shutil.which("node")
HARNESS = HERE / "render_harness.js"
SHARED_CSS = ROOT / "src" / "templates" / "exports" / "shared.css"
SAMPLE = ROOT / "src" / "templates" / "exports" / "sample-data.json"
AA = 4.5


# ---- Colour maths (WCAG 2.x relative luminance) ----

def _rgb(hex_color):
    h = hex_color.lstrip("#")
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h[:3])
    h = h[:6]
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _lum(hex_color):
    def lin(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in _rgb(hex_color))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = _lum(a), _lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# ---- Minimal CSS reader for the token blocks of shared.css ----

def _strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def _rules(css):
    """Yield (context, selector, body) for top-level rules and rules inside @media."""
    i, n = 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            return
        head = css[i:j].strip()
        depth, k = 1, j + 1
        while depth and k < n:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        body = css[j + 1:k - 1]
        if head.startswith("@media"):
            for _, sel, inner in _rules(body):
                yield head, sel, inner
        else:
            yield "", head, body
        i = k


def _decls(body):
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"(--[\w-]+)\s*:\s*([^;]+);", body)}


def tokens(view, mode):
    css = _strip_comments(SHARED_CSS.read_text(encoding="utf-8"))
    ctx = {"light": [""], "dark": ["", "@media (prefers-color-scheme: dark)"], "print": ["", "@media print"]}[mode]
    sels = [":root"] + ([':root[data-view="tech"]'] if view == "tech" else [])
    out = {}
    for c in ctx:
        for sel in sels:
            for rc, rs, body in _rules(css):
                if rc == c and rs == sel:
                    out.update(_decls(body))
    return out


def resolve(toks, value, depth=0):
    value = value.strip()
    m = re.fullmatch(r"var\(\s*(--[\w-]+)\s*(?:,\s*(.*))?\)", value, re.S)
    if not m or depth > 10:
        return value
    name, fallback = m.group(1), m.group(2)
    if name in toks:
        return resolve(toks, toks[name], depth + 1)
    return resolve(toks, fallback, depth + 1) if fallback else value


def palette(view, mode):
    toks = tokens(view, mode)
    return {k[2:]: resolve(toks, v) for k, v in toks.items()}


# Text token -> backgrounds it is drawn on.
TEXT_PAIRS = {
    "ink": ["surface", "tint", "canvas", "accent-soft", "risk-soft"],
    "ink-2": ["surface", "tint", "accent-soft"],
    "quiet": ["surface", "tint", "canvas", "accent-soft"],
    "accent": ["surface", "tint", "canvas", "accent-soft"],
    "gap-ink": ["surface", "tint"],
    "est-ink": ["surface", "tint"],
    "bad-ink": ["surface", "tint"],
    "risk-ink": ["surface", "tint", "risk-soft"],
    "on-accent": ["accent", "accent-2"],
}


class DefaultPalette(unittest.TestCase):
    def test_every_text_pair_meets_aa(self):
        for view in ("board", "tech"):
            for mode in ("light", "dark", "print"):
                pal = palette(view, mode)
                for fg, bgs in TEXT_PAIRS.items():
                    for bg in bgs:
                        with self.subTest(view=view, mode=mode, fg=fg, bg=bg):
                            self.assertRegex(pal.get(fg, ""), r"^#[0-9A-Fa-f]{6}$")
                            self.assertRegex(pal.get(bg, ""), r"^#[0-9A-Fa-f]{6}$")
                            self.assertGreaterEqual(contrast(pal[fg], pal[bg]), AA)

    def test_board_is_violet_and_tech_is_mint(self):
        self.assertEqual(palette("board", "light")["accent"].upper(), "#793CA5")
        self.assertEqual(palette("tech", "light")["accent"].upper(), "#156B58")
        self.assertEqual(palette("board", "dark")["accent"].upper(), "#C9A8E5")
        self.assertEqual(palette("tech", "dark")["accent"].upper(), "#7FE2CE")

    def test_source_line_names_the_design_system(self):
        css = SHARED_CSS.read_text(encoding="utf-8")
        self.assertIn("Finolabs design system", css)
        self.assertNotIn("#0b6e66", css.lower())

    def test_templates_declare_their_view(self):
        for name, view in (("board-deck.tpl.html", "board"), ("tech-prd.tpl.html", "tech")):
            tpl = (ROOT / "src" / "templates" / "exports" / name).read_text(encoding="utf-8")
            self.assertIn('<html lang="vi" data-view="%s">' % view, tpl)


# ---- Renderer: brand theme from data.json ----

def render_props(theme):
    data = json.loads(SAMPLE.read_text(encoding="utf-8"))
    data["theme"] = theme
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False)
        path = handle.name
    try:
        out = subprocess.run([NODE, str(HARNESS), str(build_templates.OUT_DIR / "tech-prd.html"), path, "--styles"],
                             capture_output=True, text=True, timeout=120)
    finally:
        os.unlink(path)
    result = json.loads(out.stdout)
    if not result["ok"]:
        raise AssertionError("renderer threw: %s" % result["error"])
    return result.get("rootStyle", {})


DEFAULT_BG = {"light": {"surface": "#FFFFFF", "tint": "#F7F7FB"}, "dark": {"surface": "#15141A", "tint": "#1F1E24"}}


@unittest.skipUnless(NODE, "node is required to run the template renderer")
class BrandTheme(unittest.TestCase):
    def assert_readable(self, props, mode, given=None):
        given = given or {}
        bg = dict(DEFAULT_BG[mode])
        for key in ("surface", "tint"):
            if key in given:
                bg[key] = given[key]
        accent = props["--brand-accent-%s" % mode]
        soft = props["--brand-accent-soft-%s" % mode]
        accent2 = props["--brand-accent-2-%s" % mode]
        on = props["--brand-on-accent-%s" % mode]
        for name, fg in (("accent", accent), ("accent_2", accent2)):
            for bname, b in (("surface", bg["surface"]), ("tint", bg["tint"]), ("accent_soft", soft)):
                with self.subTest(mode=mode, fg=name, bg=bname):
                    self.assertGreaterEqual(contrast(fg, b), AA)
        for name, b in (("accent", accent), ("accent_2", accent2)):
            with self.subTest(mode=mode, fg="on_accent", bg=name):
                self.assertGreaterEqual(contrast(on, b), AA)
        for key in ("ink", "quiet"):
            prop = "--brand-%s-%s" % (key, mode)
            if prop in props:
                for bname, b in (("surface", bg["surface"]), ("tint", bg["tint"]), ("accent_soft", soft)):
                    with self.subTest(mode=mode, fg=key, bg=bname):
                        self.assertGreaterEqual(contrast(props[prop], b), AA)

    def test_bad_seeds_are_nudged_to_aa(self):
        for seed in ("#FFF59D", "#FAFAFA", "#050505", "#1F3A93", "#7FE2CE", "#FF0000", "#ff0"):
            with self.subTest(seed=seed):
                props = render_props({"source": "constitution", "light": {"accent": seed}, "dark": {"accent": seed}})
                self.assert_readable(props, "light")
                self.assert_readable(props, "dark")

    def test_a_readable_seed_is_kept_as_given(self):
        props = render_props({"light": {"accent": "#1F3A93"}, "dark": {"accent": "#9DB4FF"}})
        self.assertEqual(props["--brand-accent-light"].upper(), "#1F3A93")
        self.assertEqual(props["--brand-accent-dark"].upper(), "#9DB4FF")

    def test_a_full_profile_is_checked_too(self):
        light = {"accent": "#A0D8EF", "accent_soft": "#EAF6FB", "ink": "#777777", "quiet": "#AAAAAA",
                 "surface": "#FFFFFF", "canvas": "#F3F3F3", "rule": "#DDDDDD", "mark": "#BBBBBB"}
        dark = {"accent": "#203040", "surface": "#101010"}
        props = render_props({"source": "diagram-design", "light": light, "dark": dark})
        self.assertEqual(props["--brand-accent-soft-light"].upper(), "#EAF6FB")
        self.assertEqual(props["--brand-canvas-light"].upper(), "#F3F3F3")
        self.assert_readable(props, "light", light)
        self.assert_readable(props, "dark", {"surface": "#101010", "tint": "#1F1E24"})

    def test_values_that_are_not_hex_or_plain_fonts_are_ignored(self):
        bad = ["red;}", "url(x)", "#12", "#1F3A93;background:url(x)", "expression(1)", "", 42, None]
        for value in bad:
            with self.subTest(value=value):
                props = render_props({"light": {"accent": value, "ink": value}, "dark": {"accent": value},
                                      "fonts": {"display": value, "text": "Inter;}"}})
                self.assertFalse(any(k.startswith("--brand-") for k in props), props)

    def test_fonts_are_applied_when_plain(self):
        props = render_props({"fonts": {"display": "Be Vietnam Pro", "text": "Inter, sans-serif"}})
        self.assertEqual(props.get("--brand-font-display"), "Be Vietnam Pro")
        self.assertEqual(props.get("--brand-font-text"), "Inter, sans-serif")

    def test_no_theme_sets_nothing(self):
        data = copy.deepcopy({})
        props = render_props(data)
        self.assertFalse(any(k.startswith("--brand-") for k in props))


if __name__ == "__main__":
    unittest.main()
