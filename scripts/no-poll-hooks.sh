#!/usr/bin/env bash
# no-poll-hooks.sh - a Claude Code PreToolUse hook that BLOCKS busy-wait polling in Bash calls.
#
# WHY (GM 2026-07-25, from a transcript profile of a 31-minute feature): 10.9 minutes of it - 35% of
# the whole task - was spent polling a background gate that had ALREADY FINISHED. The session
# backgrounded `make done` correctly and then blocked on this:
#
#     for i in $(seq 1 80); do if ! pgrep -f "make done" >/dev/null 2>&1; then break; fi; command sleep 5; done
#
# Two independent faults, and each one alone was enough to waste the time:
#
#   1. `pgrep -f "make done"` MATCHES ITS OWN SHELL. The pattern is an argument of the very command
#      line being searched for, so pgrep always finds the polling process itself and the `break`
#      can never fire. Both waits ran their full iteration budget: the gates took 97s and 98s, the
#      waits took 351s and 401s. This is not a rare footgun - `pgrep -f <literal>` issued from a
#      shell is self-matching BY CONSTRUCTION, every time.
#   2. POLLING WAS NEVER NEEDED. The harness sends a completion notification and re-invokes the
#      session when a backgrounded command finishes; the Bash tool's own docs say not to poll for
#      it. The correct shape is: background the work, do something useful, act on the notification.
#
# It also defeats the harness's own foreground-`sleep` guard: plain `sleep` is blocked, and
# `command sleep` / `/bin/sleep` / `env sleep` exist here only as ways around that block.
#
# This is a CONTROL, not a reminder, for the same reason batching-hooks.sh is: the project had a
# documented "background the final gate" rule at the time, and the session followed it and then
# blocked on the gate anyway. Instructions you must remember perfectly every time are a worse
# design than a thing that simply cannot happen.
#
# ESCAPE HATCH: genuine waits on EXTERNAL state the harness cannot notify about (a dev server's
# port opening, a remote queue) are legitimate - put the token POLL_OK in the command, ideally as a
# comment naming what is being waited on. The token is deliberately explicit so the choice is
# visible in the transcript rather than habitual.
#
# Wired from .claude/settings.json alongside batching-hooks.sh (GUARD_EDIT_OK: comment only; every session
# runs MAIN's copy via an absolute path, so a change here takes effect everywhere at once).
# Tested by test-no-poll-hooks.sh - keep it green.
#
# GUARD_EDIT_OK: the logic moved to scripts/hooks.py (GM 2026-12-22: one Python process runs every
# guard on a tool call, instead of one per guard). This wrapper runs just this guard, so its test
# suite still drives it; .claude/settings.json calls hooks.py directly.
exec python3 "$(dirname "$0")/hooks.py" --only no-poll "${1:-pretool}"
