#!/usr/bin/env bash
# no-branch-hooks.sh - Claude Code harness hook that BLOCKS creating a git branch in this project.
#
# WHY (GM 2026-07-27): this project does not use feature branches, spec-kit work included. Sessions
# work on main in the repository itself (per-session clones, retired 2026-12-22, were the isolation
# of the diagram era), and a branch buys nothing and actively costs.
# GUARD_EDIT_OK: wording only - the clone references went with the clones (GM 2026-12-22). The concrete failure: `sync-with-main.sh` pushed `origin main`, which is the local REF NAMED
# main rather than HEAD, so a session sitting on a feature branch pushed a stale ref and hit
# "! [rejected] main -> main (non-fast-forward)" while every diagnostic said it was 4 ahead and 0
# behind. That push is fixed now (HEAD:main), but the branch bought nothing in the first place.
#
# Spec-kit is configured to match: the `before_specify` hook that ran speckit.git.feature is
# `enabled: false` in .specify/extensions.yml. This hook is the backstop for a branch created by
# hand, since documentation alone has never held (the same reasoning as batching-hooks.sh).
#
# WHAT TO DO INSTEAD. Nothing, usually - commit on main, which is what the
# stop-work procedure expects. For spec-kit, `export SPECIFY_FEATURE=NNN-slug`: common.sh's
# get_current_branch() returns that ahead of asking git, so check_feature_branch() in setup-plan.sh
# and setup-tasks.sh is satisfied without a branch existing.
#
# ESCAPE HATCH. Put NO_BRANCH_OK in the command, with a note saying why, for the genuine exception
# (a throwaway bisect branch, recovering someone else's work). It is deliberately visible.
#
# Wired from .claude/settings.json alongside the other hooks. Tested by test-no-branch-hooks.sh.
#
# GUARD_EDIT_OK: the logic moved to scripts/hooks.py (GM 2026-12-22: one Python process runs every
# guard on a tool call, instead of one per guard). This wrapper runs just this guard, so its test
# suite still drives it; .claude/settings.json calls hooks.py directly.
exec python3 "$(dirname "$0")/hooks.py" --only no-branch "${1:-pretool}"
