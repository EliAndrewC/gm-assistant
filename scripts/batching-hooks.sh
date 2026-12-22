#!/usr/bin/env bash
# batching-hooks.sh - Claude Code harness hooks that BLOCK long runs of serial single-call turns.
#
# WHY (GM 2026-07-25): a transcript profile of a 69-minute feature found the largest remaining cost
# was not tool speed but turn STRUCTURE - 139 tool calls at 1.00 calls per turn, of which 104
# finished in under 2 seconds. Those 104 calls did 29 SECONDS of work between them and cost ~23
# MINUTES of model round-trip latency. Runs of consecutive single greps/reads are visible all over
# that transcript (six greps in a row, eight file reads in a row, ten git inspections in a row),
# every one of them independent and batchable.
#
# The project docs have told sessions to batch recon since 2026-07-20 and it happened ZERO times in
# those 139 calls. That is the point: "document it and rely on remembering" is not a control. This
# hook makes it one, the same way the coverage gate makes Principle X one.
#
# WHY IT IS A ROLLING WINDOW, NOT A CONSECUTIVE STREAK (GM 2026-08-08). The first version counted
# CONSECUTIVE serial turns and reset to zero on any batched turn or any slow call. A profile of the
# label-resize session says that let almost everything through: **147 of 162 tool round trips (91%)
# made exactly one call**, costing **22.7 minutes of model latency for 4.0 minutes of work** - and
# in all of it the hook fired TWICE. The 15 batched turns were sprinkled through the serial runs,
# and each one erased a streak of 5 that was one turn from tripping. A single well-behaved turn
# should not buy absolution for the ten around it.
#
# So the counter is now "how many of the last WINDOW turns were serial-and-cheap", and a batched or
# slow turn merely ages out of the window instead of clearing it. THRESHOLD came down 6 -> 3 at the
# same time: at 9.2s of latency per round trip, a block costs one trip and saves two whenever it
# turns the next three single calls into one message, so it pays for itself immediately.
#
# WHY ONLY RECON-SHAPED CALLS ARE BLOCKED, AND THE RE-ARM BACKS OFF (GM 2026-08-10). A profile
# of the 021 capital-housing session: 752 tool turns, 52 blocks - and 49 of the 52 landed on a
# call that was NOT the problem. 21 were patch/regen heredoc scripts (real work) and 28 were
# commands that had already folded several lookups with &&/; (exactly the requested behavior);
# only 3 were naked single greps. A patch-grind loop (check output -> patch -> regen -> check)
# accumulates cheap DEPENDENT turns the window cannot tell from batchable recon, so the hook
# fired ~once per 14 turns, cost ~9 minutes of pure block latency, and induced gaming (a padded
# no-op turn to age the counter). Three fixes, same teeth for the recon-run case it exists for:
#   1. only a recon-SHAPED call is ever blocked (Read/Grep/Glob, or a Bash command with no
#      heredoc / fold / multi-line / test-or-patch marker) - blocking the patch script that
#      arrives one turn AFTER the batching opportunity passed just gets it re-sent verbatim;
#   2. the bar re-arms higher after each firing (REARM doubles toward WINDOW) and decays back to
#      THRESHOLD as turns batch - a reminder that fires 5 times a session teaches, one that
#      fires 52 times gets routed around;
#   3. every known counter-strategy is IN the block message (fold the retry-patch, act-on-read
#      in the same command, never pad with no-ops) so no session has to rediscover them.
#
# Wired from .claude/settings.json. Tested by test-batching-hooks.sh. (GUARD_EDIT_OK: comment only.)
#
# GUARD_EDIT_OK: the logic moved to scripts/hooks.py (GM 2026-12-22: one Python process runs every
# guard on a tool call, instead of one per guard). This wrapper runs just this guard, so its test
# suite still drives it; .claude/settings.json calls hooks.py directly.
exec python3 "$(dirname "$0")/hooks.py" --only batching "$@"
