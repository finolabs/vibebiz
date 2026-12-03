# Baseline pages for the template split (spec 008, increment 1)

The two export pages as built at commit `a48ee1475799e727f05dee9abe4bd08ddc3cd40e` (a48ee14, merge of pull request 67), the last commit that changed `src/templates/exports/` or `templates/exports/` on `origin/main` when this baseline was cut (03/12/2026). `scripts/checks/test_template_parts.py` unpacks them, checks the hashes below, and compares every page made from parts against them.

Made with:

```sh
git show a48ee14:templates/exports/board-deck.html | gzip -9 -n > board-deck.html.gz
git show a48ee14:templates/exports/tech-prd.html | gzip -9 -n > tech-prd.html.gz
```

`-n` leaves out the name and timestamp, so the archives are the same on every run.

| Page | SHA-256 of the unpacked file |
|---|---|
| board-deck.html | 12a93ffd41e6c7b57d4d0d0537f4fe0823361d704217d495ca9840a6e6a1e177 |
| tech-prd.html | 6b042dc669ef38d928c9a732599345632aec12d95ba41104d42fe6554a298cbd |

## Rules (`specs/008-artifact-first/plan.md`, "Keeping the a48ee14 baseline")

- **Replace**: when `main` changes a template before the split lands, the change is brought into the parts, the baseline is cut again at that `main` commit in a commit that does nothing else, and this file and the folder name record the new commit. The baseline is never regenerated from the branch's own build.
- **Retire**: as FR-003 says, when a later change alters a block's look on purpose. That change records it and removes this fixture or replaces the affected comparison.
