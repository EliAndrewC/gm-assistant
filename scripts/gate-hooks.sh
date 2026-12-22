#!/usr/bin/env bash
# gate-hooks.sh - Claude Code harness hook that BLOCKS `make done` when the only local test run
# since the last edit was a `-k` SUBSET.
#
# WHY (GM 2026-08-08). The dev-loop doc has said this since 2026-07-25, in its own section heading:
# "Before the gate, run the WHOLE affected test file - not a `-k` subset". The reasoning is that a
# `-k` filter selects the tests you were THINKING about, and the ones a change breaks are by
# definition the ones you were not. It is written down, it is correct, and a session followed it
# with `-k "kura_side or punishment"`, went to the gate, and the gate died on
# `test_place_punishment_spot_probes_for_a_clear_caption_seat` - a test in the same file, on the
# same function, that the filter did not select. That cost a full gate cycle: 3.9 minutes of idle
# plus the fix turns, on a change whose whole-file run takes ~45 seconds.
#
# Same lesson as batching-hooks.sh and no-poll-hooks.sh, for the third time: a rule that lives only
# in a document is not a control. This is the control.
#
# WHAT IT DOES. It watches Bash commands:
#   - a pytest run WITH `-k`      -> remembers "the last local test run was a subset"
#   - a pytest run WITHOUT `-k`   -> clears that (a whole-file/whole-suite run happened)
#   - an Edit/Write to a .py file -> clears it too: any local run now PREDATES the current code, so
#                                    it cannot vouch for it either way and the state is meaningless
#   - `make done` (the gate)      -> if the flag is set, BLOCK once, then clear it
# It blocks at most ONCE per subset run, so it can never deadlock: re-issuing the gate goes through.
#
# ESCAPE HATCH: put GATE_OK in the command with a reason (e.g. a docs-only diff, or a change whose
# affected test file genuinely ran green under a different invocation).
#
# LIMITATION, stated rather than hidden: the classifier is a substring test, so a command that merely
# MENTIONS pytest (a grep for it, a doc edit quoting it) is read as a run. That direction fails SAFE -
# a mention without `-k` only clears a flag, and a mention with `-k` costs at most one block, which
# GATE_OK clears. Tightening it to a real command parse is not worth the false-negative risk.
#
# Wired from .claude/settings.json. Tested by scripts/test-gate-hooks.sh.
#
# GUARD_EDIT_OK: the logic moved to scripts/hooks.py (GM 2026-12-22: one Python process runs every
# guard on a tool call, instead of one per guard). This wrapper runs just this guard, so its test
# suite still drives it; .claude/settings.json calls hooks.py directly.
exec python3 "$(dirname "$0")/hooks.py" --only gate "$@"
