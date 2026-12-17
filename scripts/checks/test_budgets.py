"""Token budget check (spec 010, FR-017, contracts/load-paths.md).

Counts the guidance words each entry skill loads, from the built tree
`.plugin-skills/` and the manifest `load_paths.json`, and fails when:

1. a path's words exceed its budget (each skill's typical `always` path, one
   interview round, all seven descriptions and `SKILL.md` files);
2. a `SKILL.md` or a module on a typical path names a `references/...` file in
   an unconditional load step (not a trigger pointer or a lookup table row)
   that the skill's typical path omits;
3. a listed file does not exist in the built tree.

Words are `len(text.split())`, as specs/010-token-budget/baseline.md counts
them. Run `python3 scripts/checks/test_budgets.py --report` for the table.
"""

import json
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BUILT = ROOT / ".plugin-skills"
MANIFEST = HERE / "load_paths.json"
SKILLS = ("idea", "continue", "status", "package", "constitution", "help", "vibebiz")

REF_RE = re.compile(r"references/[A-Za-z0-9_./-]+\.(?:md|html|json)")
LOAD_VERB_RE = re.compile(r"\b(load|loads|read|reads|follow|open|opens|apply)\b", re.I)
CONDITION_RE = re.compile(
    r"^(\*\*)?(when|if|in drive mode|without|unless|only|for a|on a|where)\b", re.I)
SECTION_RE = re.compile(r"^## (\d+[a-z]?)\. ", re.M)


def manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def split_skill(text):
    """Return (description, body) of a SKILL.md."""
    _, front, body = text.split("---", 2)
    m = re.search(r"^description:\s*(.*)$", front, re.M)
    desc = m.group(1).strip().strip("'\"") if m else ""
    return desc, body


def file_words(skill_dir, entry):
    path, _, spec = entry.partition("#")
    text = (skill_dir / path).read_text(encoding="utf-8")
    if path == "SKILL.md":
        return len(split_skill(text)[1].split())
    if spec.startswith("sections="):
        wanted = set(spec.split("=", 1)[1].split(","))
        parts = SECTION_RE.split(text)
        words = len(parts[0].split())
        for num, body in zip(parts[1::2], parts[2::2]):
            if num in wanted:
                words += len(body.split()) + 2
        return words
    if spec.startswith("heading="):
        title = spec.split("=", 1)[1]
        lines = text.splitlines()
        start = next(i for i, l in enumerate(lines) if re.match(r"^#{1,6}\s+" + re.escape(title) + r"\s*$", l))
        level = len(lines[start]) - len(lines[start].lstrip("#"))
        end = next((i for i in range(start + 1, len(lines))
                    if re.match(r"^(#{1,6})\s", lines[i]) and len(re.match(r"^(#+)", lines[i]).group(1)) <= level),
                   len(lines))
        return len(" ".join(lines[start:end]).split())
    return len(text.split())


def path_words(skill, files):
    skill_dir = BUILT / skill
    return sum(file_words(skill_dir, f) for f in files)


def measures():
    """Yield (name, words, budget) for every budgeted item."""
    m = manifest()
    budgets = m["budgets"]
    for skill in SKILLS:
        typical = m["paths"][skill]["typical"]
        yield skill, path_words(skill, typical["always"]), budgets[skill]
    idea = m["paths"]["idea"]["typical"]
    yield "idea_round", path_words("idea", idea["per_round"]), budgets["idea_round"]
    desc_total = files_total = 0
    for skill in SKILLS:
        desc, body = split_skill((BUILT / skill / "SKILL.md").read_text(encoding="utf-8"))
        desc_total += len(desc.split())
        files_total += len(desc.split()) + len(body.split())
    yield "descriptions", desc_total, budgets["descriptions"]
    yield "skill_files", files_total, budgets["skill_files"]


def unconditional_refs(text):
    """References named in a load step that is not behind a trigger."""
    found = set()
    for line in text.splitlines():
        stripped = re.sub(r"^\s*(?:[-*>]\s+|\d+\.\s+)?", "", line)
        if not REF_RE.search(line) or stripped.startswith("|"):
            continue
        if CONDITION_RE.match(stripped) or not LOAD_VERB_RE.search(line):
            continue
        found.update(REF_RE.findall(line))
    return found


def undeclared_loads(skill):
    m = manifest()["paths"][skill]["typical"]
    declared = {f.partition("#")[0] for f in m["always"] + m.get("per_round", [])}
    skill_dir = BUILT / skill
    problems = []
    for entry in m["always"]:
        path, _, spec = entry.partition("#")
        if not (path == "SKILL.md" or path.startswith("references/core/")):
            continue
        target = skill_dir / path
        if not target.exists():
            continue
        text = target.read_text(encoding="utf-8")
        if path == "SKILL.md":
            text = split_skill(text)[1]
        if spec.startswith("sections="):  # only the sections the typical path counts
            wanted = set(spec.split("=", 1)[1].split(","))
            parts = SECTION_RE.split(text)
            text = parts[0] + "".join(body for num, body in zip(parts[1::2], parts[2::2]) if num in wanted)
        for ref in sorted(unconditional_refs(text)):
            if ref not in declared and ref != path:
                problems.append(f"{skill}: {path} loads {ref} unconditionally; typical path omits it")
    return problems


class BudgetTests(unittest.TestCase):
    def test_listed_files_exist(self):
        missing = []
        for skill, branches in manifest()["paths"].items():
            for branch, spec in branches.items():
                for key in ("always", "per_round", "adds"):
                    for entry in spec.get(key, []):
                        if not (BUILT / skill / entry.partition("#")[0]).exists():
                            missing.append(f"{skill}/{branch}: {entry}")
        self.assertEqual(missing, [], "listed files missing from the built tree")

    def test_within_budget(self):
        over = [f"{name}: {words} words, budget {budget}"
                for name, words, budget in measures() if words > budget]
        self.assertEqual(over, [], "over budget")

    def test_unconditional_loads_declared(self):
        problems = [p for skill in SKILLS for p in undeclared_loads(skill)]
        self.assertEqual(problems, [], "undeclared unconditional loads")


def report():
    print(f"{'item':<14}{'words':>8}{'budget':>8}  result")
    for name, words, budget in measures():
        print(f"{name:<14}{words:>8}{budget:>8}  {'ok' if words <= budget else 'OVER'}")


if __name__ == "__main__":
    if "--report" in sys.argv:
        report()
        sys.exit(0)
    unittest.main()
