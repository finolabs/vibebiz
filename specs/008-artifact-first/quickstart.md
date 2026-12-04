# Quickstart: checking increment 1

Run from the repository root. Check `uptime` first; run no tests while a review or a delegated run is active, and at most two test modules in one command.

1. **Generated files match the source**

   ```bash
   python3 scripts/build_templates.py --check
   ```

2. **Pages from parts match the baseline** ([contract](contracts/template-parts.md) "Checks")

   ```bash
   python3 scripts/checks/test_template_parts.py
   ```

   Expected: all pass, none skipped. A skip means Node is missing: that is blocked, not passed.

3. **Earlier template rules still hold**

   ```bash
   python3 scripts/checks/test_templates.py
   ```

   ```bash
   python3 scripts/checks/test_theme.py
   ```

4. **The plugin ships parts, and the skills are fresh**

   ```bash
   python3 scripts/checks/test_build.py
   ```

   Expected: each built skill holds `references/templates/exports/shell/` and `parts/`, and no full page under `references/templates/exports/`.

5. **The example still passes the package check**

   ```bash
   python3 scripts/checks/package_check.py examples/000-giu-chan-khach-cu
   ```

6. **Looks the same** (M6): run the script in `evidence/` as its header says, on the shared Chromium. Expected: every page and mode has 0 differing styles, boxes and pixels.

7. **A real agent packages with parts**: build the plugin first (`python3 scripts/build_plugin.py`), then run `evals/package/views-from-parts/` through `claude -p` with Bash, as `evals/README.md` "Permission and shell cases" describes, and check the two pages with `python3 scripts/build_templates.py --verify-page`. Then `views-no-artifact`, for its closing message. Paid runs: start them only with Fio's yes to that step.
