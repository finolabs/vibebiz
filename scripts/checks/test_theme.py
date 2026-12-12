"""Palette and brand-theme checks for the export templates (spec 007).

Checks that the default Finolabs palette in shared.css meets WCAG AA for text in
both views and in light, dark and print, and that the renderer derives and
nudges a brand colour from data.json "theme" until it meets AA, ignoring any
value that is not a #hex colour or a plain font name.

Run:
    python3 -m unittest discover -s scripts/checks -p 'test_theme.py' -v
"""
import colorsys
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


def _mix(a, b, t):
    """`a` moved a fraction `t` toward `b` (an opaque fill at opacity t over a)."""
    x, y = _rgb(a), _rgb(b)
    return "#" + "".join("%02x" % round(x[i] + (y[i] - x[i]) * t) for i in range(3))


# ---- Minimal CSS reader for the token blocks of shared.css ----

def _template_styles():
    """Every style source of the export templates: core's shared.css and each part's styles (spec 008)."""
    files = [SHARED_CSS] + sorted((SHARED_CSS.parent / "parts").glob("*/*.css"))
    return "".join(p.read_text(encoding="utf-8") for p in files)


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
    # Print is resolved under a dark preference too: the dark block applies first and print must reset what it sets.
    ctx = {"light": [""], "dark": ["", "@media (prefers-color-scheme: dark)"],
           "print": ["", "@media (prefers-color-scheme: dark)", "@media print"]}[mode]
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
    "target-ink": ["surface", "tint"],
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

    def test_chart_labels_and_fills_meet_aa(self):
        css = _template_styles()
        # Spec 009 2c: the funnel is bars (--mark-2, the bottleneck --accent) with values on the surface.
        for decl in ("stroke: var(--accent);\n    stroke-width: 1.5;",
                     ".vc .vb-funnel-bar { fill: var(--mark-2); }", ".vc .vb-funnel-bar.is-bn { fill: var(--accent); }"):
            self.assertIn(decl, css)
        # Stacked series whose author gave a status: label on fill.
        status = [("gap-ink", "surface"), ("risk-ink", "surface")]
        for view in ("board", "tech"):
            for mode in ("light", "dark", "print"):
                pal = palette(view, mode)
                for fill, label in status:
                    with self.subTest(view=view, mode=mode, stacked=fill):
                        self.assertGreaterEqual(contrast(pal[label], pal[fill]), AA)
                        self.assertGreaterEqual(contrast(pal[fill], pal["surface"]), 3)
                for fill in ("mark-2", "accent"):
                    with self.subTest(view=view, mode=mode, funnel=fill):
                        self.assertGreaterEqual(contrast(pal[fill], pal["surface"]), 3)
                # The bullet names its bands in ink on the band and crosses them with the dashed target.
                for band in ("band-1", "band-2", "band-3"):
                    with self.subTest(view=view, mode=mode, bullet=band):
                        name = "surface" if band == "band-1" and mode == "dark" else "ink"
                        self.assertGreaterEqual(contrast(pal[name], pal[band]), AA)
                        self.assertGreaterEqual(contrast(pal["target-ink"], pal[band]), 3)
                self.assertIn(".vc .vb-bullet-bname.is-b1 { fill: var(--surface); }", css)
                with self.subTest(view=view, mode=mode, scatter="quadrant label on frame"):
                    self.assertGreaterEqual(contrast(pal["quiet"], _mix(pal["surface"], pal["tint"], 0.45)), AA)
                fair = _mix(pal["tint"], pal["quiet"], 0.45 if mode == "dark" else 0.25)
                with self.subTest(view=view, mode=mode, bullet="target on fair band"):
                    self.assertGreaterEqual(contrast(pal["target-ink"], fair), 3)
                for name, fill in (("mark-2", pal["mark-2"]), ("above", _mix(pal["surface"], pal["accent"], 0.7))):
                    with self.subTest(view=view, mode=mode, bar=name):
                        self.assertGreaterEqual(contrast(fill, pal["surface"]), 3)

    def test_series_tones_are_one_steady_ramp_of_the_accent(self):
        # Fio 03/12/2026: series of one chart are tones of one colour, so no categorical (hue) check applies.
        # Lightest first, every fill 3:1 on the surface, neighbours a clear step apart, AA labels.
        css = _template_styles()
        for i in range(1, 6):
            self.assertIn(".vb-t%d { --tone: var(--tone-%d); --on-tone: var(--on-tone-%d); }" % (i, i, i), css)
        # Spec 009 FR-013a (part 1 v4 radar mock): the radar marks one series in the accent and draws the others
        # in --mark-2, so only the stacked segments stay tones of the accent.
        for rule in re.findall(r"\.vb-stacked-seg[^{}]*\{([^}]*)\}", _strip_comments(css)):
            self.assertNotRegex(rule, r"--(?:ink-2|mark-2|ink|accent-2)\)")
        for mode in ("light", "dark", "print"):
            pal = palette("board", mode)
            tones = [pal["tone-%d" % i] for i in range(1, 6)]
            accent_hue = colorsys.rgb_to_hls(*(c / 255 for c in _rgb(pal["accent"])))[0] * 360
            for i, tone in enumerate(tones, 1):
                with self.subTest(mode=mode, tone=i):
                    self.assertGreaterEqual(contrast(tone, pal["surface"]), 3)
                    self.assertGreaterEqual(contrast(pal["on-tone-%d" % i], tone), AA)
                    self.assertLess(abs(colorsys.rgb_to_hls(*(c / 255 for c in _rgb(tone)))[0] * 360 - accent_hue), 10)
            for a, b in zip(tones, tones[1:]):
                with self.subTest(mode=mode, pair=(a, b)):
                    self.assertGreater(_lum(a), _lum(b))
                    self.assertGreaterEqual(contrast(a, b), 1.25)
            # A radar line, marked (accent) or not (--mark-2), crosses the one highlighted fill at 3:1 or more.
            self.assertRegex(css, r"\.vb-radar-poly\.is-hl \{[^}]*fill-opacity: 0\.06;")
            for line in (pal["accent"], pal["mark-2"]):
                with self.subTest(mode=mode, radar=line):
                    self.assertGreaterEqual(contrast(line, _mix(pal["surface"], pal["accent"], 0.06)), 3)

    def test_bar_target_line_stays_visible_on_every_fill_it_crosses(self):
        # A single colour cannot reach 3:1 against the dark surface and both above-target fills, so the
        # dash carries a surface edge on each side (UI r6, Fio 02/12/2026: keep the 70% fill). Spec 009 2c:
        # a target is never red; it is the dashed --target-ink, held to text contrast in TEXT_PAIRS.
        css = _strip_comments(_template_styles())
        rule = re.search(r"\.bar-target-line \{([^}]*)\}", css).group(1)
        self.assertIn("border-left: 2px dashed var(--target-ink)", rule)
        self.assertNotRegex(css, r"\.bar-target-label \{[^}]*risk-ink")
        self.assertIn("box-shadow: -2px 0 0 var(--surface), 2px 0 0 var(--surface)", rule)
        for view in ("board", "tech"):
            for mode in ("light", "dark", "print"):
                pal = palette(view, mode)
                crossed = {"highlighted": pal["accent"], "above": _mix(pal["surface"], pal["accent"], 0.7)}
                with self.subTest(view=view, mode=mode, pair="dash on surface"):
                    self.assertGreaterEqual(contrast(pal["target-ink"], pal["surface"]), 3)
                for name, fill in crossed.items():
                    with self.subTest(view=view, mode=mode, pair="edge on " + name):
                        self.assertGreaterEqual(contrast(pal["surface"], fill), 3)

    def test_ratio_waffle_cells_part_at_text_contrast(self):
        # 2c: the measured ink cells sit next to the rest; ink-2 on the full accent was 1.5:1 (1.1:1 dark).
        css = _strip_comments(_template_styles())
        self.assertIn(".ratio-cell { fill: var(--accent-soft); }", css)
        self.assertIn(".ratio-cell.is-on { fill: var(--ink-2); }", css)
        for view in ("board", "tech"):
            for mode in ("light", "dark", "print"):
                pal = palette(view, mode)
                with self.subTest(view=view, mode=mode):
                    self.assertGreaterEqual(contrast(pal["ink-2"], pal["accent-soft"]), 4.5)

    def test_board_is_violet_and_tech_is_mint(self):
        self.assertEqual(palette("board", "light")["accent"].upper(), "#793CA5")
        self.assertEqual(palette("tech", "light")["accent"].upper(), "#156B58")
        self.assertEqual(palette("board", "dark")["accent"].upper(), "#E1CAF5")  # violet-200: ΔE 15 floor (11/12)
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

def render_props(theme, view="tech"):
    data = json.loads(SAMPLE.read_text(encoding="utf-8"))
    data["theme"] = theme
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False)
        path = handle.name
    try:
        out = subprocess.run([NODE, str(HARNESS), str(build_templates.OUT_DIR / ("tech-prd.html" if view == "tech" else "board-deck.html")), path, "--styles"],
                             capture_output=True, text=True, timeout=120)
    finally:
        os.unlink(path)
    result = json.loads(out.stdout)
    if not result["ok"]:
        raise AssertionError("renderer threw: %s" % result["error"])
    return result.get("rootStyle", {})


DEFAULT_BG = {"light": {"surface": "#FFFFFF", "tint": "#F7F7FB"}, "dark": {"surface": "#15141A", "tint": "#1F1E24"}}
VIEW_SOFT = {"board": {"light": "#F0E1FD", "dark": "#2A1E3A"}, "tech": {"light": "#D9F6EE", "dark": "#263537"}}
FONT_STACK = 'system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif'



@unittest.skipUnless(NODE, "node is required to run the template renderer")
class BrandTheme(unittest.TestCase):
    def assert_readable(self, props, mode, given=None, view="tech"):
        given = given or {}
        bg = dict(DEFAULT_BG[mode])
        bg["surface"] = props.get("--brand-surface-%s" % mode, bg["surface"])
        soft = props.get("--brand-accent-soft-%s" % mode, VIEW_SOFT[view][mode])
        bgs = [("surface", bg["surface"]), ("tint", bg["tint"]), ("accent_soft", soft)]
        if "--brand-canvas-%s" % mode in props:
            bgs.append(("canvas", props["--brand-canvas-%s" % mode]))
        for key in ("accent", "accent-2", "ink", "quiet"):
            prop = "--brand-%s-%s" % (key, mode)
            if prop in props:
                for bname, b in bgs:
                    with self.subTest(mode=mode, fg=key, bg=bname):
                        self.assertGreaterEqual(contrast(props[prop], b), AA)
        if "--brand-accent-%s" % mode in props:
            accent, accent2 = props["--brand-accent-%s" % mode], props["--brand-accent-2-%s" % mode]
            on = props["--brand-on-accent-%s" % mode]
            for name, b in (("accent", accent), ("accent_2", accent2), ("stage_85", _mix(bg["surface"], accent, 0.85))):
                with self.subTest(mode=mode, fg="on_accent", bg=name):
                    self.assertGreaterEqual(contrast(on, b), AA)

    def test_bad_seeds_are_nudged_to_aa(self):
        for seed in ("#FFF59D", "#FAFAFA", "#050505", "#1F3A93", "#7FE2CE", "#FF0000", "#ff0"):
            with self.subTest(seed=seed):
                props = render_props({"source": "constitution", "light": {"accent": seed}, "dark": {"accent": seed}})
                self.assert_readable(props, "light")
                self.assert_readable(props, "dark")

    def test_a_brand_colour_gives_its_own_series_tones(self):
        surface = {"light": "#FFFFFF", "dark": "#15141A"}
        for seed in ("#FFF59D", "#FAFAFA", "#050505", "#1F3A93", "#7FE2CE", "#FF0000"):
            props = render_props({"light": {"accent": seed}, "dark": {"accent": seed}}, view="board")
            for mode in ("light", "dark"):
                tones = [props["--brand-tone-%d-%s" % (i, mode)] for i in range(1, 6)]
                with self.subTest(seed=seed, mode=mode, tones=tones):
                    for i, tone in enumerate(tones, 1):
                        self.assertGreaterEqual(contrast(tone, surface[mode]), 3)
                        self.assertGreaterEqual(contrast(props["--brand-on-tone-%d-%s" % (i, mode)], tone), AA)
                    for a, b in zip(tones, tones[1:]):
                        self.assertGreater(_lum(a), _lum(b))
                        self.assertGreaterEqual(contrast(a, b), 1.2)

    def test_tone_labels_reach_aa_on_a_dark_profile_surface(self):
        # Round 7: on this surface one tone read 4.43:1 in white and 4.48:1 in the dark canvas colour.
        props = render_props({"dark": {"accent": "#9DB4FF", "surface": "#201E24"}}, view="board")
        self.assertEqual(props["--brand-surface-dark"].upper(), "#201E24")
        for i in range(1, 6):
            with self.subTest(tone=i):
                self.assertGreaterEqual(contrast(props["--brand-on-tone-%d-dark" % i], props["--brand-tone-%d-dark" % i]), AA)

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
        self.assert_readable(props, "dark")

    def test_values_that_are_not_hex_or_plain_fonts_are_ignored(self):
        bad = ["red;}", "url(x)", "#12", "#1F3A93;background:url(x)", "expression(1)", "", 42, None]
        for value in bad:
            with self.subTest(value=value):
                props = render_props({"light": {"accent": value, "ink": value}, "dark": {"accent": value},
                                      "fonts": {"display": value, "text": "Inter;}"}})
                self.assertFalse(any(k.startswith("--brand-") for k in props), props)

    def test_fonts_are_applied_when_plain(self):
        props = render_props({"fonts": {"display": "Be Vietnam Pro", "text": "Inter, sans-serif"}})
        self.assertEqual(props.get("--brand-font-display"), "Be Vietnam Pro, " + FONT_STACK)
        self.assertEqual(props.get("--brand-font-text"), "Inter, sans-serif, " + FONT_STACK)

    def test_repeated_spaces_in_an_unquoted_font_are_collapsed(self):
        props = render_props({"fonts": {"display": "Noto  Sans"}})
        self.assertEqual(props.get("--brand-font-display"), "Noto Sans, " + FONT_STACK)

    def test_backgrounds_the_default_text_cannot_use_are_dropped(self):
        # A dark surface or soft in light mode leaves no readable foreground: it falls back.
        cases = [{"surface": "#111111", "ink": "#777777"},
                 {"accent": "#1F3A93", "accent_soft": "#15141A"},
                 {"canvas": "#202020", "quiet": "#999999"}]
        for light in cases:
            for view in ("board", "tech"):
                with self.subTest(light=light, view=view):
                    props = render_props({"source": "diagram-design", "light": light}, view)
                    for key in ("surface", "accent-soft", "canvas"):
                        given = light.get(key.replace("-", "_"))
                        if given:
                            self.assertNotEqual(props.get("--brand-%s-light" % key, "").upper(), given)
                    self.assert_readable(props, "light", view=view)

    def test_a_partial_profile_is_checked_on_the_view_default_soft(self):
        for view in ("board", "tech"):
            with self.subTest(view=view):
                props = render_props({"light": {"ink": "#6C6C6C"}, "dark": {"quiet": "#8A8A8A"}}, view)
                self.assert_readable(props, "light", view=view)
                self.assert_readable(props, "dark", view=view)

    def test_font_lists_keep_the_system_stack(self):
        props = render_props({"fonts": {"display": '"Be Vietnam Pro", Inter', "text": "Inter"}})
        self.assertEqual(props.get("--brand-font-display"), '"Be Vietnam Pro", Inter, ' + FONT_STACK)
        self.assertEqual(props.get("--brand-font-text"), "Inter, " + FONT_STACK)
        props = render_props({"fonts": {"display": '"Acme, Sans", Arial'}})
        self.assertEqual(props.get("--brand-font-display"), '"Acme, Sans", Arial, ' + FONT_STACK)
        for bad in (",,,", "Inter,", ' "Inter', "a'b\"c", "Inter, , Arial", '"Acme, Sans', '"Acme", Sans"'):
            with self.subTest(font=bad):
                props = render_props({"fonts": {"display": bad}})
                self.assertNotIn("--brand-font-display", props)

    def test_hostile_values_never_reach_a_property(self):
        bad = ["#1F3A93\n", "\uff031F3A93", "#" + "A" * 300, "#1f3a93 ", ["#1F3A93"], {"x": "#1F3A93"}, True]
        for value in bad:
            with self.subTest(value=value):
                props = render_props({"light": {"accent": value}, "fonts": {"display": value},
                                      "__proto__": {"accent": "#1F3A93"}})
                self.assertFalse(any(k.startswith("--brand-") for k in props), props)
        props = render_props({"light": {"accent": "#1F3A93", "__proto__": "#FF0000", "logo": "#FF0000"}})
        self.assertFalse(any("proto" in k or "logo" in k for k in props), props)
        for font in ("Inter;}", "url(x)", "@import x", "Inter\\", "expression(1)", "A" * 201):
            with self.subTest(font=font):
                self.assertNotIn("--brand-font-text", render_props({"fonts": {"text": font}}))

    def test_no_theme_sets_nothing(self):
        data = copy.deepcopy({})
        props = render_props(data)
        self.assertFalse(any(k.startswith("--brand-") for k in props))


if __name__ == "__main__":
    unittest.main()
