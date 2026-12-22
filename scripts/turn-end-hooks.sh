#!/usr/bin/env bash
# turn-end-hooks.sh - the Stop hook: a turn does not end with a gate still running or with commits
# that have not reached GitHub.
# GUARD_EDIT_OK: the turn-end guard moved here from clone-sync-hooks.sh when the GM retired session
# clones (2026-12-22); same two checks, now against the main tree and GitHub instead of a clone and main.
#
# WHY (feature 229, 2026-08-25): a session ended its turn with "I'll commit and push when the gate
# notifies"; the notification never came and the work sat unpushed for hours, while the GM, who
# starts work and leaves, assumed it had landed. Two conditions block the turn end, each ONCE: the
# harness re-fires Stop with stop_hook_active=true after a block, and that second stop always passes,
# so a session that is deliberately waiting (on a subagent, or for the GM) says so and stops again.
# A dirty tree alone does not block: stopping mid-task to ask the GM a question is legitimate.
#
# Sessions work in the main tree itself since 2026-12-22 (GM: the per-session clones were for the
# diagram work, which left for its own repository). Before that this guard lived in
# clone-sync-hooks.sh beside a per-prompt clone sync and an edit-routing guard, both retired with
# the clones; "unpushed" then meant "commits main lacks", and now means "commits GitHub lacks"
# (HEAD ahead of origin/main, which `sync-with-main.sh done` advances when it pushes).
#
# The repository is the git top level of the hook's cwd; outside a checkout of this repository
# (no scripts/sync-with-main.sh there) the hook passes. TURN_END_PROC_DIR is the test seam for /proc.
set -euo pipefail

MODE=${1:-}
INPUT=$(cat 2>/dev/null || true)

[ "$MODE" = stop ] || { echo "turn-end-hooks: unknown mode '$MODE' (want: stop)" >&2; exit 1; }

read -r active cwd < <(printf '%s' "$INPUT" | python3 -c 'import json, sys
try:
    d = json.load(sys.stdin)
except Exception:
    d = {}
d = d if isinstance(d, dict) else {}
cwd = d.get("cwd") if isinstance(d.get("cwd"), str) else ""
print("1" if d.get("stop_hook_active") else "0", cwd or "-")') || exit 0
[ "$active" = 0 ] || exit 0
[ "$cwd" != - ] || exit 0
root=$(git -C "$cwd" rev-parse --show-toplevel 2>/dev/null) || exit 0
[ -f "$root/scripts/sync-with-main.sh" ] || exit 0

gate=$(ROOT="$root" PROC="${TURN_END_PROC_DIR:-/proc}" python3 -c '
import os
root, proc = os.environ["ROOT"], os.environ["PROC"]
for pid in os.listdir(proc):
    if not pid.isdigit():
        continue
    try:
        argv = open(os.path.join(proc, pid, "cmdline"), "rb").read().split(b"\0")
        cwd = os.readlink(os.path.join(proc, pid, "cwd"))
    except OSError:
        continue
    argv = [a.decode(errors="replace") for a in argv if a]
    if argv and os.path.basename(argv[0]) == "make" and "done" in argv[1:] and (cwd == root or cwd.startswith(root + "/")):
        print(pid); break')
if [ -n "$gate" ]; then
  echo "BLOCKED (turn end): a \`make done\` is still running in $root (pid $gate). A background gate's completion notice is not guaranteed to arrive, and the GM is not watching. Tail its log now; when it is green, commit and run ( cd $root && scripts/sync-with-main.sh done ) in this turn. If you are deliberately waiting for it, say so and end the turn again - this blocks only once.   (CLAUDE.md 'Background the final gate')" >&2
  exit 2
fi

git -C "$root" rev-parse --verify -q origin/main >/dev/null || exit 0
ahead=$(git -C "$root" rev-list --count origin/main..HEAD 2>/dev/null || echo 0)
if [ "$ahead" != 0 ]; then
  echo "BLOCKED (turn end): $root has $ahead commit(s) GitHub does not (HEAD ahead of origin/main). The stop-work procedure is: commit, then ( cd $root && scripts/sync-with-main.sh done ). If you are stopping mid-feature on purpose (waiting on a subagent or the GM, with work that must not be pushed yet), say so and end the turn again - this blocks only once.   (CLAUDE.md 'Working in main')" >&2
  exit 2
fi
exit 0
