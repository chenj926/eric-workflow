#!/usr/bin/env bash
# Template for a project's .agents/check. Copy to <repo>/.agents/check, chmod +x, and
# edit the tool paths. The eric-skills Stop hook calls it with the files changed in
# the current session; run it by hand with no arguments to check everything changed
# against HEAD. It checks only what changed, so existing code is not blocked while new
# code meets the presets. Exit non-zero on any failure.
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"

if [ "$#" -eq 0 ]; then
  # AGENT_GATE_BASE is the session's base commit when the Stop hook calls this.
  mapfile -t files < <({ git diff --name-only "${AGENT_GATE_BASE:-HEAD}"; git ls-files --others --exclude-standard; } | sort -u)
else
  files=("$@")
fi
py=()
for f in "${files[@]}"; do
  [[ -f "$f" && "$f" == *.py ]] && py+=("$f")
done
[ "${#py[@]}" -eq 0 ] && exit 0

status=0
run() { echo "== $*"; "$@" || status=1; }

RUFF=${RUFF:-ruff}
run "$RUFF" check --config .agents/ruff.toml --output-format concise "${py[@]}"
if command -v basedpyright >/dev/null; then
  run basedpyright --project .agents/pyrightconfig.json "${py[@]}"
fi
if command -v lint-imports >/dev/null && [ -f .importlinter ]; then
  run lint-imports --no-cache
fi
if command -v semgrep >/dev/null; then
  run semgrep scan --quiet --error --config .agents/semgrep.yml "${py[@]}"
fi
exit "$status"
