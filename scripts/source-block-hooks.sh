#!/usr/bin/env bash
# source-block-hooks.sh - the GM's own writing is not editable (constitution V, NON-NEGOTIABLE).
#
# Text between <!-- SOURCE: GM NOTES - DO NOT MODIFY --> and <!-- END SOURCE --> is the GM's original
# prose. It must never be modified, rephrased, summarized, reworded or "improved". Only the GM edits
# it, and only when they say so.
#
# WHY A HOOK FOR A RULE NOBODY HAS BROKEN. Because it is the one rule where breaking it is both easy
# and hard to notice. A session tidying a document, fixing a spelling, or rewrapping a paragraph
# passes straight through a SOURCE block without registering that the register changed - and the
# damage is to the GM's own words, in a file they trust to hold them verbatim. Every other guard here
# protects time; this one protects the thing the project exists to serve.
#
# It also removes a live hazard this repo now carries: `house-style-hooks.sh` flags British spellings,
# and the GM's prose is full of legitimately British spellings. A session "fixing" one inside a SOURCE
# block would be doing exactly what Principle V forbids while believing it was following CLAUDE.md.
#
# HOW IT DECIDES. For an Edit, the old_string must not fall inside a SOURCE block in the target file;
# for a Write, the new content must not alter any SOURCE block the file already had. Both are checked
# against the file ON DISK, so this is a real containment test rather than a guess from the payload.
#
# ESCAPE: SOURCE_EDIT_OK, for the case the constitution names - "only when they explicitly instruct
# you to do so". The escape exists because that instruction is real and a hook cannot hear it; using
# it puts the GM's instruction in the diff, which is where it belongs.
#
# GUARD_EDIT_OK: the logic moved to scripts/hooks.py (GM 2026-12-22: one Python process runs every
# guard on a tool call, instead of one per guard). This wrapper runs just this guard, so its test
# suite still drives it; .claude/settings.json calls hooks.py directly.
exec python3 "$(dirname "$0")/hooks.py" --only source-block "${1:-pretool}"
