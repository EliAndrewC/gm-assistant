#!/usr/bin/env bash
# guard-file-hooks.sh - a PreToolUse hook that intercepts edits to the files that ARE the guards
# (feature 127, layer 3).
#
# WHY. Layers 1 and 2 close every workaround tier this project has actually observed. The tiers ABOVE
# those - forge a makefile, edit a guard, disable the hook system - were never reached, and the
# reason is worth stating because it is what this layer preserves: none of them can be presented as
# diligence. `REF_WHY="pre-push verification"` reads as conscientious; quietly weakening the Makefile
# does not.
#
# So this layer is not about stopping a determined operator, which is impossible with a shell. It is
# about making sure the remaining routes stay UNMISTAKABLE - you cannot take one by accident, in a
# hurry, while believing you are being careful.
#
# NOT `.claude/agents/*.md`, deliberately. That was in the first draft of the spec and the fidelity
# reviewer removed it as unrequested: editing an agent definition cannot start a 25-minute run, so it
# bypasses nothing here, and this project has a STANDING PROCEDURE for improving review subagents
# that a reason-prompt would obstruct on every use. A guard with no threat behind it is pure friction,
# and friction is what teaches people to click past guards that matter.
#
# ESCAPE: put GUARD_EDIT_OK in the edit, with a reason. Editing a guard is legitimate - this feature
# does it constantly - and the point is that it be DELIBERATE and visible in the diff, not forbidden.
#
# GUARD_EDIT_OK: the logic moved to scripts/hooks.py (GM 2026-12-22: one Python process runs every
# guard on a tool call, instead of one per guard). This wrapper runs just this guard, so its test
# suite still drives it; .claude/settings.json calls hooks.py directly.
exec python3 "$(dirname "$0")/hooks.py" --only guard-file "${1:-pretool}"
