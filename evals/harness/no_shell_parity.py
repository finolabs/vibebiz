"""Parity check for a session without a shell (spec 010 SC-005, eval index/no-shell-session).

    python3 -I evals/harness/no_shell_parity.py <workspace folder the run left>

Copies the workspace, runs templates/workspace/vibebiz_ws.py toc and coverage
on the copy, and compares what the command writes with what the session wrote
by the rules: the table-of-contents data (the workspace's `updated` date aside)
and each idea's coverage.md. Prints each difference; exits 1 when there is one.
"""

import difflib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "templates" / "workspace" / "vibebiz_ws.py"
BLOCK = re.compile(r'id="vibebiz-data">([\s\S]*?)</script>')


def data(index):
    block = json.loads(BLOCK.search(index.read_text(encoding="utf-8")).group(1))
    block["workspace"].pop("updated", None)
    return block


def run(*args):
    done = subprocess.run([sys.executable, "-I", str(COMMAND), *map(str, args)], capture_output=True, text=True)
    if done.returncode:
        raise SystemExit(f"vibebiz_ws {args[0]} failed: {done.stderr.strip()}")


def main(workspace):
    workspace = Path(workspace)
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "ws"
        shutil.copytree(workspace, copy)
        ideas = sorted(p for p in (copy / "specs").iterdir() if p.is_dir() and (p / "coverage.md").is_file())
        for idea in ideas:
            run("coverage", copy, idea)
        run("toc", copy)
        for idea in ideas:
            ours = (workspace / "specs" / idea.name / "coverage.md").read_text(encoding="utf-8").splitlines()
            theirs = (idea / "coverage.md").read_text(encoding="utf-8").splitlines()
            if ours != theirs:
                problems += [f"specs/{idea.name}/coverage.md:"] + list(difflib.unified_diff(ours, theirs, "session", "command", lineterm=""))
        if data(workspace / "index.html") != data(copy / "index.html"):
            a = json.dumps(data(workspace / "index.html"), ensure_ascii=False, indent=2).splitlines()
            b = json.dumps(data(copy / "index.html"), ensure_ascii=False, indent=2).splitlines()
            problems += ["index.html data:"] + list(difflib.unified_diff(a, b, "session", "command", lineterm=""))
    print("\n".join(problems) if problems else "parity: the session's files match the command's")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
