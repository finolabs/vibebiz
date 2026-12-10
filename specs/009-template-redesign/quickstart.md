# Quickstart: validating the template redesign

**Feature**: `009-template-redesign` | **Plan**: [plan.md](plan.md)

Tests run only through the repository's heavy-job lock (`heavy_run.py`), at load average 30 or less, at most two modules per command. Renders use the shared Chromium at `127.0.0.1:9223`, never a new browser.

## At the end, once (one pull request)

1. `python3 scripts/build_templates.py --check` and `python3 scripts/build_plugin.py` with no drift.
2. The test modules the change touches (for example `scripts/checks/test_templates.py`, `test_template_parts.py`).
3. Render the example idea and `scripts/readme_gallery_data/w1|w2|w3.json`; compare each changed part with its mock side by side ([contracts/frame-and-parts.md](contracts/frame-and-parts.md)).
4. Code, security and `ui-review-gate` reviews on the one pull request.

## Scenario checks (run once at the end)

| Stage | Scenario | Expected |
| --- | --- | --- |
| 1 | Grid and footer check on the example and gallery sets | 100% of non-exempt text tops on the 8 px grid; every footer one line (SC-002) |
| 1 | Contrast snippet | every pair ≥ 4.5:1, or 3:1 large/graphics (SC-003) |
| 2 | Package a workspace written before this feature | zero errors, zero empty slots (SC-004) |
| 2 | Coverage check | lists every part, variant, layout, page, field with its case; fails on a gap (SC-011) |
| 2 | Package the example in a fresh Claude Code session with the built plugin, with a shell | mapped part and layout on 100% of framework slides; closing page when the decision is recorded (SC-008); packaging tokens ≤ half the baseline (SC-010) |
| 2 | Same, no shell (file tools only) | only the guides of used parts opened; export-path words always loaded ≤ half of 10,471 (SC-009) |
| 2 | Packaging evals | strategic checks pass at the baseline rate (SC-012) |
| 3 | Open the three views offline on a machine without the fonts | approved typefaces, zero network requests (SC-005); view sizes within the plan's budget (SC-006) |
| 4 | README pair | one image per approved part and layout, matching a fresh render (SC-007) |
