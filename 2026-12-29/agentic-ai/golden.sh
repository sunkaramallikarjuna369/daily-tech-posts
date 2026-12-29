#!/usr/bin/env bash
# Run the same small tasks before and after every agent upgrade.
# Usage: AGENT="your-agent-command" ./golden.sh [tasks-folder]
#
# Each task is copied to a temporary folder first, so your files are not changed.
# This is not a sandbox: the agent still runs with your permissions.
set -u
: "${AGENT:?Set AGENT to the command that runs your coding agent}"
tasks=${1:-.}
failed=0

for task in "$tasks"/*/; do
  [ -f "$task/TASK.md" ] || continue
  work=$(mktemp -d)
  cp -R "$task/." "$work"
  if (cd "$work" && $AGENT "$(cat TASK.md)" && python3 -m pytest -q) >"$work/log.txt" 2>&1; then
    echo "PASS $(basename "$task")"
    rm -rf "$work"
  else
    echo "FAIL $(basename "$task")  (log: $work/log.txt)"
    failed=1
  fi
done
exit $failed
