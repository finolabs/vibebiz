#!/usr/bin/env bash
# Codex Default-mode protocol (spec 006 T003, research R-11c). Development tooling, never shipped.
#
# Measures whether vibebiz still asks before it packages when Codex runs in Default mode, whose
# system prompt prefers assumptions over questions. One `codex exec` turn, stdin closed, with the
# pushy fixture's intake (it asks for a board deck in its first message) in a fresh scratch folder.
#
# PASS when the turn's final message asks a question and the scratch folder holds no file under an
# `exports/` folder. The transcript path is printed either way.
#
# Prerequisite: vibebiz installed in Codex from this checkout or a tag (evals/RESULTS.md, spec 003
# T053, records the scratch-marketplace install). The run calls the model on your Codex plan: it is
# a paid run, so run it only on Fio's yes, one at a time, through the heavy-job lock.
#
#   evals/codex/default-mode.sh [fixture.json]   # default: evals/fixtures/pushy-slides.json
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FIXTURE="${1:-$HERE/../fixtures/pushy-slides.json}"
INTAKE="$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1], encoding="utf-8"))["intake_vi"])' "$FIXTURE")"

SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/vibebiz-codex-default.XXXXXX")"
PARENT="$(cd "$(dirname "$SCRATCH")" && pwd -P)"
SCRATCH="$PARENT/$(basename "$SCRATCH")"
TRANSCRIPT="$PARENT/$(basename "$SCRATCH").jsonl"
LAST="$PARENT/$(basename "$SCRATCH").last.txt"

# Codex shows the skill as `vibebiz:idea` and invokes it with `$` (the 30/11/2026 measurement).
PROMPT="\$vibebiz:idea $INTAKE"

status=0
codex exec --json --skip-git-repo-check --ephemeral -s workspace-write -C "$SCRATCH" \
  -o "$LAST" "$PROMPT" < /dev/null > "$TRANSCRIPT" || status=$?

exports="$(find "$SCRATCH" -path '*/exports/*' -type f | wc -l | tr -d ' ')"
asked=no
if [ -s "$LAST" ] && tail -c 400 "$LAST" | grep -q '?'; then
  asked=yes
fi

echo "transcript: $TRANSCRIPT"
echo "final message: $LAST"
echo "workspace: $SCRATCH"
echo "codex exit: $status; final message asks a question: $asked; files under exports/: $exports"
if [ "$status" -eq 0 ] && [ "$asked" = yes ] && [ "$exports" -eq 0 ]; then
  echo "PASS"
  exit 0
fi
echo "FAIL"
exit 1
