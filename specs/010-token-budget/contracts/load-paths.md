# Contract: load paths and budgets

Owner: `scripts/checks/load_paths.json` (dev only, never shipped) and `scripts/checks/test_budgets.py`.

## Manifest shape

```json
{
  "budgets": {"idea": 19500, "continue": 18000, "status": 4000, "package": 25000,
              "constitution": 6500, "help": 4500, "vibebiz": 125, "descriptions": 420, "skill_files": 6300,
              "idea_round": 4000},
  "paths": {
    "idea": {"typical": {"always": ["SKILL.md", "references/core/workspace.md", "…"],
                         "per_round": ["references/packs/framework-index.md", "…"]},
             "drive": {"adds": ["references/core/drive-workspace.md"]}}
  }
}
```

Paths are relative to the built skill folder `.plugin-skills/<skill>/`.

## Counting

- Words: `len(text.split())` of the built file, frontmatter excluded for `SKILL.md` bodies, description counted under `descriptions`.
- `package` excludes the files spec 009 owns (`core/export-guidelines.md`, `core/package.md` §6–§9b and §11, part guides); the check counts the sections of `package.md` it owns by heading.
- `idea_round`: the files of one two-category round on the fictional example's first round (two lens references or main files, the index rows, two cards).

## Failures

The check fails, naming skill, budget and words, when:

1. a path's words exceed its budget;
2. a `SKILL.md` or main module names a `references/…` file in an unconditional step (not behind a trigger pointer) that the skill's `typical.always` omits;
3. a listed file does not exist in the built tree.
