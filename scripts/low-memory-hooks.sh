#!/usr/bin/env bash
# low-memory-hooks.sh - while /tmp/claude-low-memory exists, refuse test runs, the gate, mypy and the
# screenshot suite in Bash calls.
#
# WHY (GM 2026-12-22). The containers share an 11 GB memory cap. With the diagram container near it
# and memguard killing its processes, the GM asked this session for no test runs; the session ran a
# parallel pytest anyway (1.7 GB for 30 seconds) as a habit of "verify before done". The GM chose a
# switch over a promise: the marker file turns this guard on, and `rm /tmp/claude-low-memory` turns it
# off. A session never removes the marker; LOWMEM_OK in a command, with the GM's words, lets one run
# through that the GM asked for by name.
#
# A mention is not an invocation: heredoc bodies and quoted strings are stripped first, so a commit
# message or a grep naming pytest passes. LOWMEM_FLAG is the test seam for the marker's path.
#
# GUARD_EDIT_OK: new guard. The logic is `low_memory` in scripts/hooks.py (one Python process runs every
# guard); this wrapper runs just this guard, so its test suite drives it.
exec python3 "$(dirname "$0")/hooks.py" --only low-memory "${1:-pretool}"
