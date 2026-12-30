"""Workspace layout and naming check (T013, contracts/workspace-files.md)."""

import json
import re
import shutil
import sys
import tempfile
import unicodedata
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

from frontmatter import FrontmatterError, load  # noqa: E402

VALID = HERE / "fixtures" / "workspace" / "valid"

WORKSPACE_FILES = ("index.html", "constitution.md")
IDEA_FILES = (
    "spec.md", "coverage.md", "plan.md", "decisions.md", "assumptions.md",
    "open-questions.md", "glossary.md", "checklists/board.md", "checklists/tech.md",
)
# Spec 014: the current view of the owner's decision; test_advice.py reads its content.
OPTIONAL_IDEA_FILES = ("advice.md",)
IDEA_DIRS = ("checklists", "diagrams", "exports")
CHECKLISTS = ("board.md", "tech.md")
EXPORT_FILES = ("board-deck.html", "tech-prd.html", "spec.md", "data.json", "links.md")
# Spec 008: files packaging adds only for a format the user chose (core/package.md §9a, §9b);
# package_check.py checks their type.
OPTIONAL_EXPORT_FILES = ("deck.src.html", "doc.src.html", "board-deck.pdf", "tech-prd.pdf", "board-deck.pptx", "tech-prd.docx")
# Drive mode (specs/002-drive-workspace/data-model.md "Drive workspace"): index.json replaces index.html,
# and the two HTML views are never written to Drive.
DRIVE_WORKSPACE_FILES = ("index.json", "constitution.md")
DRIVE_EXPORT_FILES = ("spec.md", "data.json", "links.md", "deck.src.html", "doc.src.html")
GDOC_SUFFIX = ".gdoc"
DUP_RE = re.compile(r"\.dup-[A-Za-z0-9_-]+$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FOLDER_RE = re.compile(r"^(\d+)-(.*)$")
DIAGRAM_RE = re.compile(r"^(\d{2})-(.+)\.(brief\.md|html|svg)$")
HISTORY_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})(?:-([2-9]|[1-9]\d+))?$")


def _ignored(name):
    return name.startswith(".")


def slug_problems(slug, where):
    """Return the naming problems of a slug (empty list = valid)."""
    if not slug:
        return [f"{where}: slug is empty"]
    problems = []
    if any(ord(ch) > 127 for ch in slug):
        stripped = unicodedata.normalize("NFD", slug)
        if any(unicodedata.category(ch) == "Mn" for ch in stripped) or "đ" in slug.lower():
            problems.append(f"{where}: slug {slug!r} contains diacritics")
        else:
            problems.append(f"{where}: slug {slug!r} contains non-ASCII characters")
    if slug != slug.lower():
        problems.append(f"{where}: slug {slug!r} must be lowercase")
    if re.search(r"[\s_]", slug):
        problems.append(f"{where}: slug {slug!r} must be hyphenated (no spaces or underscores)")
    if not problems and not SLUG_RE.match(slug):
        problems.append(f"{where}: slug {slug!r} must be lowercase letters and digits joined by single hyphens")
    return problems


def _check_diagrams(folder, rel):
    problems = []
    for entry in sorted(folder.iterdir()):
        if _ignored(entry.name):
            continue
        where = f"{rel}/{entry.name}"
        m = DIAGRAM_RE.match(entry.name)
        if entry.is_dir() or not m:
            problems.append(f"{where}: diagram files must be named NN-<name>.brief.md, .html or .svg")
            continue
        problems += slug_problems(m.group(2), where)
    return problems


def _check_export_set(folder, rel, drive=False):
    allowed = DRIVE_EXPORT_FILES if drive else EXPORT_FILES + OPTIONAL_EXPORT_FILES
    problems = []
    for entry in sorted(folder.iterdir()):
        if _ignored(entry.name) or (entry.name == "history" and entry.is_dir() and rel.endswith("exports")):
            continue
        if entry.is_dir() or entry.name not in allowed:
            problems.append(f"{rel}/{entry.name}: unexpected export file (allowed: {', '.join(allowed)})")
    return problems


def _check_exports(folder, rel, drive=False):
    problems = _check_export_set(folder, rel, drive)
    history = folder / "history"
    if history.is_dir():
        for entry in sorted(history.iterdir()):
            if _ignored(entry.name):
                continue
            where = f"{rel}/history/{entry.name}"
            m = HISTORY_RE.match(entry.name)
            valid_date = bool(m) and 1 <= int(m.group(2)) <= 12 and 1 <= int(m.group(3)) <= 31
            if not entry.is_dir() or not valid_date:
                problems.append(f"{where}: history folders must be named YYYY-MM-DD or YYYY-MM-DD-N")
                continue
            problems += _check_export_set(entry, where, drive)
    return problems


def check_idea_folder(path, example=False, rel=None, drive=False):
    """Return the problems of one idea (or example) folder."""
    path = Path(path)
    rel = rel or path.name
    problems = []
    m = FOLDER_RE.match(path.name)
    if not m or len(m.group(1)) != 3:
        problems.append(f"{rel}: folder must be named NNN-<slug> with a three-digit number")
        return problems
    number, slug = m.group(1), m.group(2)
    if example and number != "000":
        problems.append(f"{rel}: example folders must be numbered 000 (examples are excluded from numbering)")
    if not example and number == "000":
        problems.append(f"{rel}: 000 is reserved for examples; ideas start at 001")
    problems += slug_problems(slug, rel)

    for name in IDEA_FILES:
        if not (path / name).is_file():
            problems.append(f"{rel}: missing {name}")
    for entry in sorted(path.iterdir()):
        if _ignored(entry.name):
            continue
        where = f"{rel}/{entry.name}"
        if entry.is_dir():
            if entry.name == "view" and not drive:
                continue  # spec 008: the optional working page, derived and never read as facts
            if entry.name not in IDEA_DIRS:
                problems.append(f"{where}: unexpected folder")
            elif entry.name == "checklists":
                for sub in sorted(entry.iterdir()):
                    if not _ignored(sub.name) and sub.name not in CHECKLISTS:
                        problems.append(f"{where}/{sub.name}: unexpected checklist (allowed: {', '.join(CHECKLISTS)})")
            elif entry.name == "diagrams":
                problems += _check_diagrams(entry, where)
            else:
                problems += _check_exports(entry, where, drive)
        elif entry.name not in IDEA_FILES + OPTIONAL_IDEA_FILES:
            problems.append(f"{where}: unexpected file")

    cov = path / "coverage.md"
    if cov.is_file():
        try:
            data, _ = load(cov)
        except FrontmatterError as exc:
            problems.append(f"{rel}/coverage.md: {exc}")
        else:
            if str(data.get("id")) != number:
                problems.append(f"{rel}/coverage.md: id {data.get('id')!r} does not match the folder number {number}")
            if data.get("slug") != slug:
                problems.append(f"{rel}/coverage.md: slug {data.get('slug')!r} does not match the folder slug {slug!r}")
            if data.get("advice_file", "vibebiz") != "vibebiz":  # spec 014: vibebiz created the folder's advice.md
                problems.append(f"{rel}/coverage.md: advice_file {data['advice_file']!r} must be vibebiz")
    return problems


def check_workspace(path, drive=False):
    """Return the problems of a vibebiz workspace (empty list = pass).

    With drive=True, `path` is a Drive workspace as the fake Drive mirrors it (evals/fake-drive, `tree/`):
    Drive-mode names apply, and a duplicate title (`.dup-<id>`) or a file stored as a Google type (`.gdoc`)
    is reported.
    """
    root = Path(path)
    if not root.is_dir():
        return [f"{root}: workspace folder does not exist"]
    problems = []
    if drive:
        for entry in sorted(root.rglob("*")):
            rel = entry.relative_to(root).as_posix()
            if DUP_RE.search(entry.name):
                problems.append(f"{rel}: duplicate title in one Drive folder")
            elif entry.name.endswith(GDOC_SUFFIX):
                problems.append(f"{rel}: stored as a Google type, not a plain file")
        if (root / "index.html").exists():
            problems.append("index.html: not written in Drive mode (index.json replaces it)")
    for name in (DRIVE_WORKSPACE_FILES if drive else WORKSPACE_FILES):
        if not (root / name).is_file():
            problems.append(f"missing {name}")

    specs = root / "specs"
    if specs.is_dir():
        numbers = {}
        for entry in sorted(specs.iterdir()):
            if _ignored(entry.name):
                continue
            rel = f"specs/{entry.name}"
            if not entry.is_dir():
                problems.append(f"{rel}: unexpected file; specs/ holds only idea folders")
                continue
            problems += check_idea_folder(entry, rel=rel, drive=drive)
            m = FOLDER_RE.match(entry.name)
            if m and len(m.group(1)) == 3:
                if m.group(1) in numbers:
                    problems.append(f"{rel}: number {m.group(1)} is already used by specs/{numbers[m.group(1)]}")
                else:
                    numbers[m.group(1)] = entry.name
    elif specs.exists():
        problems.append("specs: must be a folder")

    examples = root / "examples"
    if examples.is_dir():
        for entry in sorted(examples.iterdir()):
            if _ignored(entry.name):
                continue
            rel = f"examples/{entry.name}"
            if not entry.is_dir():
                problems.append(f"{rel}: unexpected file; examples/ holds only example folders")
                continue
            problems += check_idea_folder(entry, example=True, rel=rel)
    return problems


def _rename(rel_from, rel_to):
    def apply(ws):
        (ws / rel_to).parent.mkdir(parents=True, exist_ok=True)
        (ws / rel_from).rename(ws / rel_to)
    return apply


def _add(rel, text="x\n"):
    def apply(ws):
        (ws / rel).parent.mkdir(parents=True, exist_ok=True)
        (ws / rel).write_text(text, encoding="utf-8")
    return apply


def _remove(rel):
    return lambda ws: (ws / rel).unlink()


IDEA1 = "specs/001-nhac-khach-cu-quay-lai"

# Invalid fixtures: one change to a copy of fixtures/workspace/valid, and the problem it must raise.
INVALID = {
    "missing index": (_remove("index.html"), "missing index.html"),
    "missing record": (_remove(f"{IDEA1}/plan.md"), f"{IDEA1}: missing plan.md"),
    "uppercase slug": (
        _rename(IDEA1, "specs/001-Nhac-Khach-Cu-Quay-Lai"),
        "slug 'Nhac-Khach-Cu-Quay-Lai' must be lowercase",
    ),
    "diacritics": (_rename(IDEA1, "specs/001-nhắc-khách-cũ"), "slug 'nhắc-khách-cũ' contains diacritics"),
    "underscores": (_rename(IDEA1, "specs/001-nhac_khach"), "slug 'nhac_khach' must be hyphenated"),
    "two-digit number": (_rename(IDEA1, "specs/01-nhac-khach-cu-quay-lai"), "folder must be named NNN-<slug>"),
    "duplicate number": (
        _rename("specs/002-bao-cao-ban-hang-tuan", "specs/001-bao-cao-ban-hang-tuan"),
        "number 001 is already used",
    ),
    "idea numbered 000": (
        _rename("specs/002-bao-cao-ban-hang-tuan", "specs/000-bao-cao-ban-hang-tuan"),
        "000 is reserved for examples",
    ),
    "numbered example": (
        _rename("examples/000-xep-ca-nhan-vien", "examples/003-xep-ca-nhan-vien"),
        "example folders must be numbered 000",
    ),
    "non-English file name": (_rename(f"{IDEA1}/plan.md", f"{IDEA1}/ke-hoach.md"), f"{IDEA1}/ke-hoach.md: unexpected file"),
    "unexpected export": (_add(f"{IDEA1}/exports/deck.pdf"), "exports/deck.pdf: unexpected export file"),
    "bad history folder": (
        _rename(f"{IDEA1}/exports/history/2026-11-10", f"{IDEA1}/exports/history/12-11-2026"),
        "history folders must be named YYYY-MM-DD",
    ),
    "bad diagram name": (
        _rename(f"{IDEA1}/diagrams/01-customer-journey.svg", f"{IDEA1}/diagrams/journey.svg"),
        "diagram files must be named NN-<name>",
    ),
    "coverage id mismatch": (
        _rename("specs/002-bao-cao-ban-hang-tuan", "specs/003-bao-cao-ban-hang-tuan"),
        "id '002' does not match the folder number 003",
    ),
    "stray file in specs": (_add("specs/notes.md"), "specs/notes.md: unexpected file"),
}


class Slugs(unittest.TestCase):
    def test_valid(self):
        for slug in ("win-back", "nhac-khach-cu-quay-lai", "a1-b2"):
            self.assertEqual(slug_problems(slug, "x"), [], slug)

    def test_invalid(self):
        cases = {
            "Win-Back": "must be lowercase",
            "đặt-hàng": "contains diacritics",
            "win back": "must be hyphenated",
            "win--back": "single hyphens",
            "-win": "single hyphens",
            "": "slug is empty",
        }
        for slug, fragment in cases.items():
            with self.subTest(slug):
                self.assertTrue(any(fragment in p for p in slug_problems(slug, "x")), slug_problems(slug, "x"))


class Fixtures(unittest.TestCase):
    def test_valid_workspace_passes(self):
        self.assertEqual(check_workspace(VALID), [])

    def test_invalid_workspaces_report_the_problem(self):
        for name, (mutate, fragment) in INVALID.items():
            with self.subTest(name), tempfile.TemporaryDirectory() as tmp:
                ws = Path(tmp) / "ws"
                shutil.copytree(VALID, ws)
                mutate(ws)
                problems = check_workspace(ws)
                self.assertTrue(any(fragment in p for p in problems), problems)

    def test_optional_exports_and_view_folder_pass(self):  # spec 008
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp) / "ws"
            shutil.copytree(VALID, ws)
            for name in OPTIONAL_EXPORT_FILES:
                _add(f"{IDEA1}/exports/{name}")(ws)
                _add(f"{IDEA1}/exports/history/2026-11-10/{name}")(ws)
            _add(f"{IDEA1}/view/page.json", "{}")(ws)
            _add(f"{IDEA1}/view/blocks/problem-1.json", "{}")(ws)
            self.assertEqual(check_workspace(ws), [])

    def test_optional_advice_passes(self):  # spec 014: a file older versions can ignore
        for drive in (False, True):
            with self.subTest(drive=drive), tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp) / IDEA1.split("/")[1]
                shutil.copytree(VALID / IDEA1, folder, ignore=shutil.ignore_patterns("exports") if drive else None)
                self.assertEqual(check_idea_folder(folder, drive=drive), [])
                # A file vibebiz has no record of is no problem to repair, whatever its layout: vibebiz leaves it alone.
                for file in ("foreign/advice.md", "provisional.md"):
                    shutil.copy(HERE / "fixtures" / "advice" / file, folder / "advice.md")
                    self.assertEqual(check_idea_folder(folder, drive=drive), [])
                coverage = folder / "coverage.md"
                text = coverage.read_text(encoding="utf-8")
                for value, problems in (("vibebiz", []), ("có", [f"{folder.name}/coverage.md: advice_file 'có' must be vibebiz"])):
                    coverage.write_text(text.replace("\n---\n", f"\nadvice_file: {value}\n---\n", 1), encoding="utf-8")
                    self.assertEqual(check_idea_folder(folder, drive=drive), problems)
                coverage.write_text(text, encoding="utf-8")
                (folder / "advice-2.md").write_text("x\n", encoding="utf-8")
                self.assertEqual(check_idea_folder(folder, drive=drive), [f"{folder.name}/advice-2.md: unexpected file"])


class DriveLayout(unittest.TestCase):
    """T025: the Drive-layout check on a fake-Drive mirror (spec 002)."""

    def _tree(self, mode):
        sys.path.insert(0, str(ROOT / "evals" / "fake-drive"))
        import fixtures  # noqa: E402
        import server  # noqa: E402
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp)
        state = tmp / ".fake-drive"
        state.mkdir()
        (state / "drive.json").write_text(json.dumps(fixtures.build(mode)), encoding="utf-8")
        server.Drive(str(state))  # loading saves and mirrors the live files under tree/
        return state / "tree" / "vibebiz", server, state

    def test_fixture_workspace_passes(self):
        ws, _, _ = self._tree("one-workspace")
        self.assertEqual(check_workspace(ws, drive=True), [])

    def test_google_type_reported(self):
        ws, _, _ = self._tree("converted-file")
        self.assertTrue(any("stored as a Google type" in p for p in check_workspace(ws, drive=True)))

    def test_duplicate_title_reported(self):
        ws, server, state = self._tree("one-workspace")
        drive = server.Drive(str(state))
        root = next(f["id"] for f in drive.files.values() if f["title"] == "vibebiz")
        server.call_tool(str(state), "create_file", {"title": "constitution.md", "parentId": root,
                                                      "contentMimeType": "text/markdown", "textContent": "x",
                                                      "disableConversionToGoogleType": True})
        self.assertTrue(any("duplicate title" in p for p in check_workspace(ws, drive=True)))

    def test_html_views_and_index_html_reported(self):
        ws, _, _ = self._tree("one-workspace")
        (ws / "index.html").write_text("x", encoding="utf-8")
        idea = next((ws / "specs").iterdir())
        (idea / "exports").mkdir(exist_ok=True)
        (idea / "exports" / "board-deck.html").write_text("x", encoding="utf-8")
        problems = check_workspace(ws, drive=True)
        self.assertIn("index.html: not written in Drive mode (index.json replaces it)", problems)
        self.assertTrue(any("board-deck.html: unexpected export file" in p for p in problems))


class RepositoryContent(unittest.TestCase):
    def test_examples(self):
        folders = [p for p in sorted((ROOT / "examples").glob("*")) if p.is_dir() and not _ignored(p.name)]
        if not folders:
            self.skipTest("examples/ has no idea yet")
        for folder in folders:
            with self.subTest(folder.name):
                self.assertEqual(check_idea_folder(folder, example=True, rel=f"examples/{folder.name}"), [])


if __name__ == "__main__":
    unittest.main()
