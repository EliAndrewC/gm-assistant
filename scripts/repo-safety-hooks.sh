#!/usr/bin/env bash
# repo-safety-hooks.sh - the two git operations this project says must never happen.
#
# Both were documented and neither was enforced (audit, 2026-08-24).
#
# 1. FORCE PUSH. CLAUDE.md: "Never `git push --force` - it is the one thing that overwrites other
#    sessions' work." GUARD_EDIT_OK: wording only (clones retired 2026-12-22). The GM's laptop and every session push to one
#    main. A force push does not lose YOUR work, it loses SOMEBODY ELSE'S, silently, and the person
#    who finds out is not the person who did it. There is no legitimate force push in this workflow:
#    sync-with-main.sh does a locked pull-then-push, and a conflict is resolved by merging.
#
# 2. GIT WRITES TO /host-l7r-repo. That is the GM's own `EliAndrewC/l7r` repo, bind-mounted from
#    their laptop, and CLAUDE.md is explicit: "From inside the container, never run `git commit` or
#    `git push` against the mount." The GM does their own git there. A commit made here would show up
#    on their machine as work they did not do, in a repo this project does not own.
#
#    FILE EDITS TO THAT MOUNT ARE FINE and are deliberately NOT blocked - the Note Intake Workflow's
#    whole job is appending to setting/l7r.md. It is the git verbs that are forbidden, not the
#    writing. A guard that blocked editing would break the documented workflow, which is the
#    false-positive shape this project has paid for repeatedly.
#
# NO ESCAPE HATCH on the force push: "never" is the rule and an escape is how never becomes sometimes.
# The mount guard takes HOST_GIT_OK with a reason, because a read-only operation misdetected as a
# write should not strand a session (`git log` and `git diff` there are explicitly allowed).
#
# GUARD_EDIT_OK: the logic moved to scripts/hooks.py (GM 2026-12-22: one Python process runs every
# guard on a tool call, instead of one per guard). This wrapper runs just this guard, so its test
# suite still drives it; .claude/settings.json calls hooks.py directly.
exec python3 "$(dirname "$0")/hooks.py" --only repo-safety "${1:-pretool}"
