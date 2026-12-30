"""Rule trace check (spec 010, FR-016, SC-007, research R-06).

Diffs the guidance tree (`src/skills/`, `core/`, `packs/framework-index.md`,
`docs/`) against the baseline commit and fails when:

1. a non-blank line of a baseline file is found nowhere in the current
   guidance tree (whitespace-normalised), spec 009's tree still had it (009's
   own rewrite is not this spec's cut), and no row of
   `specs/010-token-budget/rule-trace.md` covers it;
2. a row of kind `judgement` has the disposition `removed` or `replaced`;
3. a `moved` row's first `new` reference names no current file or heading;
4. a `superseded` row's `new` names no requirement of an approved spec that
   replaced the rule (`spec 014 FR-###`), or one that spec does not define
   (spec 014 research R9);
5. a row's disposition is not one of the known outcomes.

`CallerConditionTests` pins callers whose trigger or pointer a review found
narrowed or stale (PR 81).

A row covers a line through its `old` cell: `file:N`, `file:N-M`, `file §S`
(the section whose heading starts with `S.` or `§S`) or `file "Heading"` (the
section under that heading), each naming the file as it was at the baseline.
Several references may share one cell, separated by `;`.
"""

import re
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASELINE = "9b6c009"
SPEC_009 = "d4fdbeee"  # spec 009's head; 010 is rebased onto it
TRACE = ROOT / "specs" / "010-token-budget" / "rule-trace.md"
SUPERSEDING_SPECS = {"014": ROOT / "specs" / "014-strategy-consultant" / "spec.md"}
DISPOSITIONS = {"kept", "moved", "merged", "replaced", "removed", "superseded"}
TREE = ("src/skills", "core", "packs/framework-index.md", "docs")

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
REF_RE = re.compile(
    r"`?(?P<file>[\w./-]+\.md)`?\s*(?::(?P<a>\d+)(?:-(?P<b>\d+))?|\s+§\s*(?P<sec>[\w.]+)|\s+\"(?P<head>[^\"]+)\")?")

SUPERSEDED_BY_RE = re.compile(r"\bspec (?P<spec>\d{3}) (?P<ids>FR-\d+(?:(?:, | and )FR-\d+)*)")


def norm(line):
    return " ".join(line.split())


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True,
                          capture_output=True, text=True).stdout


def baseline_files():
    out = git("ls-tree", "-r", "--name-only", BASELINE, "--", *TREE)
    return [p for p in out.splitlines() if p.endswith(".md")]


def tree_lines(commit):
    out = git("ls-tree", "-r", "--name-only", commit, "--", *TREE)
    lines = set()
    for p in out.splitlines():
        if p.endswith(".md"):
            lines.update(norm(l) for l in git("show", f"{commit}:{p}").splitlines())
    return lines


def current_lines():
    lines = set()
    for top in TREE:
        base = ROOT / top
        paths = [base] if base.is_file() else base.rglob("*.md")
        for p in paths:
            lines.update(norm(l) for l in p.read_text(encoding="utf-8").splitlines())
    return lines


def headings(lines):
    """(index, level, text) of each Markdown heading outside code fences."""
    fenced = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        h = None if fenced else HEADING_RE.match(line)
        if h:
            yield i, len(h.group(1)), h.group(2)


def section_span(lines, match):
    """1-based inclusive span of the section whose heading satisfies match."""
    heads = list(headings(lines))
    for k, (i, level, text) in enumerate(heads):
        if match(text):
            end = next((j for j, lv, _ in heads[k + 1:] if lv <= level), len(lines))
            return i + 1, end
    return None


def trace_rows(text):
    rows = []
    for line in text.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or cells[0] == "old":
            continue
        rows.append(dict(zip(("old", "rule", "disposition", "new", "kind", "covered_by"), cells)))
    return rows


def covered_spans(rows, baseline_text):
    """Map baseline file -> list of (start, end) line spans the trace covers."""
    spans = {}
    for row in rows:
        for part in row["old"].split(";"):
            m = REF_RE.search(part.strip())
            if not m:
                continue
            f = m.group("file")
            if f not in baseline_text:
                continue
            lines = baseline_text[f]
            if m.group("a"):
                a = int(m.group("a"))
                span = (a, int(m.group("b") or a))
            elif m.group("sec"):
                sec = m.group("sec").rstrip(".")
                span = section_span(lines, lambda h, s=sec: re.match(
                    rf"(§\s*)?{re.escape(s)}[.\s]", h + " ") is not None)
            elif m.group("head"):
                head = m.group("head").lower()
                span = section_span(lines, lambda h, s=head: s in h.lower())
            else:
                span = (1, len(lines))
            if span:
                spans.setdefault(f, []).append(span)
    return spans


def untraced(rows):
    baseline_text = {f: git("show", f"{BASELINE}:{f}").splitlines() for f in baseline_files()}
    spans = covered_spans(rows, baseline_text)
    now = current_lines()
    kept_by_009 = tree_lines(SPEC_009)
    missing = []
    for f, lines in baseline_text.items():
        for n, line in enumerate(lines, 1):
            if not line.strip() or norm(line) in now or norm(line) not in kept_by_009:
                continue
            if any(a <= n <= b for a, b in spans.get(f, [])):
                continue
            missing.append(f"{f}:{n}: {line.strip()[:80]}")
    return missing


def moved_without_destination(rows):
    """`moved` rows whose first `new` reference names no current file or heading."""
    bad = []
    for row in rows:
        if row["disposition"].lower() != "moved":
            continue
        m = REF_RE.search(row["new"])
        path = ROOT / m.group("file") if m else None
        if not path or not path.is_file():
            bad.append(f"{row['old']}: no destination file in {row['new'][:60]!r}")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        if m.group("head"):
            head = m.group("head").lower()
            found = section_span(lines, lambda h, s=head: s in h.lower())
        elif m.group("sec"):
            sec = m.group("sec").rstrip(".")
            found = section_span(lines, lambda h, s=sec: re.match(
                rf"(§\s*)?{re.escape(s)}[.\s]", h + " ") is not None)
        else:
            found = True
        if not found:
            bad.append(f"{row['old']}: {m.group(0)} names no heading")
    return bad


def judgement_cut(rows):
    return [r["old"] for r in rows
            if r["kind"].lower() == "judgement" and r["disposition"].lower() in ("removed", "replaced")]


def approved_requirements(spec_text):
    """Ids of the requirements a spec defines; empty while Fio has not approved it."""
    if not re.search(r"^\*\*Status\*\*: Approved by Fio\b", spec_text, re.M):
        return set()
    return set(re.findall(r"^- \*\*(FR-\d+)\*\*:", spec_text, re.M))


def superseded_without_requirement(rows):
    """`superseded` rows that name no requirement of a superseding spec, or an unknown one."""
    bad = []
    for row in rows:
        if row["disposition"].lower() != "superseded":
            continue
        named = [(m.group("spec"), fr) for m in SUPERSEDED_BY_RE.finditer(row["new"])
                 if m.group("spec") in SUPERSEDING_SPECS for fr in re.findall(r"FR-\d+", m.group("ids"))]
        if not named:
            bad.append(f"{row['old']}: names no requirement")
        for spec, fr in named:
            if fr not in approved_requirements(SUPERSEDING_SPECS[spec].read_text(encoding="utf-8")):
                bad.append(f"{row['old']}: {fr} is not in spec {spec}")
    return bad


class RuleTraceTests(unittest.TestCase):
    def setUp(self):
        self.rows = trace_rows(TRACE.read_text(encoding="utf-8"))

    def test_every_removed_line_traced(self):
        missing = untraced(self.rows)
        self.assertEqual(missing, [], f"{len(missing)} untraced removed lines")

    def test_no_judgement_removed_or_replaced(self):
        self.assertEqual(judgement_cut(self.rows), [], "judgement rows removed or replaced")

    def test_moved_rows_name_an_existing_destination(self):
        self.assertEqual(moved_without_destination(self.rows), [])

    def test_superseded_rows_name_an_approved_requirement(self):
        self.assertEqual(superseded_without_requirement(self.rows), [])

    def test_superseded_needs_an_existing_requirement(self):
        def row(new, kind="judgement", disposition="superseded"):
            return trace_rows(f"| core/a.md:1 | a rule | {disposition} | {new} | {kind} | uncovered |")

        for good in ("spec 014 FR-015", "spec 014 FR-014, FR-025: no fixed order", "by spec 014 FR-016 and FR-025"):
            with self.subTest(good):
                self.assertEqual(superseded_without_requirement(row(good)), [])
                self.assertEqual(judgement_cut(row(good)), [])
        for bad, reason in {
            "no longer needed": "names no requirement",
            "spec 014": "names no requirement",
            "FR-015": "names no requirement",
            "spec 013 FR-015": "names no requirement",
            "spec 014 FR-0155": "FR-0155 is not in spec 014",
            "spec 014 SC-001": "names no requirement",
            "spec 014 FR-999": "FR-999 is not in spec 014",
            "spec 014 FR-015, FR-999": "FR-999 is not in spec 014",
        }.items():
            with self.subTest(bad):
                self.assertEqual(superseded_without_requirement(row(bad)), [f"core/a.md:1: {reason}"])
        # A mechanical row needs its requirement too.
        self.assertEqual(superseded_without_requirement(row("no-op", kind="mechanical")),
                         ["core/a.md:1: names no requirement"])
        # The new outcome opens no other door: a judgement row is still never removed or replaced.
        for cut in ("removed", "replaced"):
            self.assertEqual(judgement_cut(row("spec 014 FR-015", disposition=cut)), ["core/a.md:1"])

    def test_a_requirement_counts_only_in_an_approved_spec(self):
        line = "- **FR-001**: vibebiz MUST ask. See FR-002.\n"
        self.assertEqual(approved_requirements("**Status**: Approved by Fio on 2026-12-30\n" + line), {"FR-001"})
        self.assertEqual(approved_requirements("**Status**: Draft\n" + line), set())

    def test_every_outcome_is_known(self):
        # A misspelt outcome would pass every rule above.
        self.assertEqual({r["disposition"].lower() for r in self.rows} - DISPOSITIONS, set())

    def test_section_reference_resolves(self):
        text = ["# T", "## 1. One", "a", "```", "## not a heading", "```", "## 2. Two", "b"]
        self.assertEqual(section_span(text, lambda h: h.startswith("1.")), (2, 6))
        self.assertEqual(section_span(text, lambda h: h.startswith("2.")), (7, 8))


class CallerConditionTests(unittest.TestCase):
    """Callers of moved rules keep every trigger and point at the moved text."""

    def read(self, rel):
        return (ROOT / rel).read_text(encoding="utf-8")

    def test_know_how_keeps_the_changeable_cause_stop(self):
        # No card is needed (spec 014 FR-015), so the know-how carries the stop itself.
        self.assertIn("Stop when the cause is something the business can change",
                      self.read("core/lenses/problem-framing.md"))

    def test_router_budget_pointer_carries_both_triggers(self):
        line = next(l for l in self.read("core/router.md").splitlines()
                    if "references/core/router/budget.md" in l)
        self.assertIn("next multiple", line)
        self.assertIn("only answers waiting on someone else are left", line)
        self.assertIn("not ready", line)

    def test_package_points_at_the_moved_steps(self):
        package = self.read("core/package.md")
        self.assertIn('`references/core/workspace/storage-drive-or-none.md` '
                      '"Connecting Google on this host"', package)
        self.assertIn("**Connecting Google on this host.**",
                      self.read("core/workspace/storage-drive-or-none.md"))
        self.assertIn("`references/core/working-page/first-page.md` step 5", package)
        self.assertRegex(self.read("core/working-page/first-page.md"), r"(?m)^5\. ")
        self.assertNotIn('workspace.md` §1, "Connecting Google', package)
        self.assertNotIn("working-page.md` §4 step 5", package)


if __name__ == "__main__":
    if "--list" in sys.argv:
        for line in untraced(trace_rows(TRACE.read_text(encoding="utf-8"))):
            print(line)
        sys.exit(0)
    unittest.main()
