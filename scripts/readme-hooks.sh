#!/usr/bin/env bash
# readme-hooks.sh - a PreToolUse hook that stops a session writing a README (constitution XVII).
#
# WHY, and the reason is mechanical rather than stylistic. A README is NOT loaded into a session's
# context. A directory CLAUDE.md IS, automatically, whenever work happens in that directory. So
# anything a session must KNOW in order to act correctly is invisible in a README - it gets found
# only by a session that happens to look.
#
# THE MOTIVATING CASE (2026-08-24). dev/perf-log/README.md carried the rule that an append-only
# shared log must be a DIRECTORY, because two clones appending to one file conflict on every push. A
# session read that file during an unrelated audit, QUOTED FROM IT, and hours later created a
# single-file run-log.jsonl - breaking a rule it had read the same day. Had the file been a CLAUDE.md
# it would have been in context at the moment the decision was made.
#
# The GM's rule, plainly: "you personally should literally never touch a readme file because a readme
# file is something that should be written by a human for a human."
#
# NO ESCAPE HATCH, deliberately. Every other guard here has one because its rule has real exceptions.
# This one does not: there is no case where a session needs to write a README, because everything a
# session would put there belongs somewhere a session will actually read. If the GM wants one, the GM
# writes it - which is not something a hook can or should try to detect.
#
# GUARD_EDIT_OK: the logic moved to scripts/hooks.py (GM 2026-12-22: one Python process runs every
# guard on a tool call, instead of one per guard). This wrapper runs just this guard, so its test
# suite still drives it; .claude/settings.json calls hooks.py directly.
exec python3 "$(dirname "$0")/hooks.py" --only readme "${1:-pretool}"
