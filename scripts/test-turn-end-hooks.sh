#!/usr/bin/env bash
# test-turn-end-hooks.sh - exercise turn-end-hooks.sh (the Stop guard) and the stop-work script it
# points at, sync-with-main.sh, on throwaway repositories: a bare repo stands in for GitHub as the
# fixture's `origin`, so nothing touches the network. Run it from anywhere:
#   scripts/test-turn-end-hooks.sh
# GUARD_EDIT_OK: the test companion of the new turn-end-hooks.sh (clones retired 2026-12-22).
set -uo pipefail

HERE=$(cd "$(dirname "$0")" && pwd)
HOOK=$HERE/turn-end-hooks.sh
TMP=$(mktemp -d)
FAILED=0
OUT=""
check() { # check <label> <expected-rc> <actual-rc>
  if [ "$2" = "$3" ]; then printf 'ok    %s (rc=%s)\n' "$1" "$3"
  else printf 'FAIL  %s (expected rc=%s, got rc=%s)\n      out: %s\n' "$1" "$2" "$3" "$OUT"; FAILED=1; fi
}
expect_out() { # expect_out <label> <glob>
  # shellcheck disable=SC2254
  case $OUT in $2) printf 'ok    %s\n' "$1" ;; *) printf 'FAIL  %s\n      out: %s\n' "$1" "$OUT"; FAILED=1 ;; esac
}

# ---- fixtures: GitHub (bare) and the repository, with the scripts the procedure calls ------------
GH=$TMP/github.git
git init -q --bare -b main "$GH"
REPO=$TMP/repo
git init -q -b main "$REPO"
git -C "$REPO" config user.email t@t; git -C "$REPO" config user.name t
mkdir -p "$REPO/scripts"
for f in sync-with-main.sh check-duplicate-defs.py gate-stamp.py review-gate.sh; do cp "$HERE/$f" "$REPO/scripts/"; done
mkdir -p "$REPO/webapp"; printf "def one():\n    return 1\n" > "$REPO/webapp/sample.py"   # check-duplicate-defs refuses to scan nothing
echo m0 > "$REPO/f"; git -C "$REPO" add -A; git -C "$REPO" commit -qm m0
git -C "$REPO" remote add origin "$GH"
git -C "$REPO" push -q origin main 2>/dev/null
git -C "$REPO" fetch -q origin
PROC=$TMP/proc; mkdir -p "$PROC"

stop() { # stop <json> ; sets OUT/RC
  OUT=$(printf '%s' "$1" | TURN_END_PROC_DIR="$PROC" "$HOOK" stop 2>&1); RC=$?
}

# ---- the Stop guard ------------------------------------------------------------------------------
stop "{\"cwd\":\"$REPO\"}";                                  check "in step with GitHub -> passes" 0 "$RC"
stop "{\"cwd\":\"$REPO/scripts\"}";                          check "a subdirectory resolves to the repository -> passes" 0 "$RC"
stop '{"cwd":"/"}';                                          check "outside any checkout -> passes" 0 "$RC"
stop '{}';                                                   check "no cwd -> passes" 0 "$RC"
stop 'not json';                                             check "garbage input -> passes" 0 "$RC"
NOSCRIPT=$TMP/other; git init -q "$NOSCRIPT"
stop "{\"cwd\":\"$NOSCRIPT\"}";                              check "another repository (no sync-with-main.sh) -> passes" 0 "$RC"

echo m1 > "$REPO/f"; git -C "$REPO" commit -qam m1
stop "{\"cwd\":\"$REPO\"}";                                  check "a commit GitHub lacks -> blocked" 2 "$RC"
expect_out "the block names the stop-work command" "*sync-with-main.sh done*"
stop "{\"cwd\":\"$REPO\",\"stop_hook_active\":true}";        check "the second stop always passes" 0 "$RC"
echo dirty > "$REPO/g"
stop "{\"cwd\":\"$REPO\",\"stop_hook_active\":true}";        check "a dirty tree alone never blocks the second stop" 0 "$RC"
rm -f "$REPO/g"

# a `make done` running inside the repository blocks; the same command elsewhere does not
mkdir -p "$PROC/4242"; printf 'make\0done\0' > "$PROC/4242/cmdline"; ln -s "$REPO/webapp" "$PROC/4242/cwd"
git -C "$REPO" reset -q --hard origin/main
stop "{\"cwd\":\"$REPO\"}";                                  check "a make done running in the repository -> blocked" 2 "$RC"
expect_out "the block names the pid" "*pid 4242*"
rm "$PROC/4242/cwd"; ln -s /elsewhere "$PROC/4242/cwd"
stop "{\"cwd\":\"$REPO\"}";                                  check "a make done in another tree -> ignored" 0 "$RC"
rm -rf "$PROC/4242"

# ---- sync-with-main.sh -----------------------------------------------------------------------------
sync() { OUT=$(cd "$1" && GATE_STAMP_OK="test fixture has no gate" "$1/scripts/sync-with-main.sh" "$2" 2>&1); RC=$?; }

echo m2 > "$REPO/f"; git -C "$REPO" commit -qam m2
echo dirty > "$REPO/g"
sync "$REPO" done;                                           check "done refuses a dirty tree" 1 "$RC"
rm -f "$REPO/g"
sync "$REPO" done;                                           check "done pushes to GitHub" 0 "$RC"
OUT=""; [ "$(git -C "$GH" rev-parse main)" = "$(git -C "$REPO" rev-parse HEAD)" ]; check "GitHub's main is the repository's HEAD" 0 $?
[ "$(git -C "$REPO" rev-parse origin/main)" = "$(git -C "$REPO" rev-parse HEAD)" ]; check "origin/main moved with the push (the Stop guard reads it)" 0 $?
stop "{\"cwd\":\"$REPO\"}";                                  check "after done, the Stop guard passes" 0 "$RC"

# the GM pushed from their laptop meanwhile: done merges it, then pushes
LAPTOP=$TMP/laptop; git clone -q "$GH" "$LAPTOP"
git -C "$LAPTOP" config user.email t@t; git -C "$LAPTOP" config user.name t
echo laptop > "$LAPTOP/h"; git -C "$LAPTOP" add h; git -C "$LAPTOP" commit -qm laptop; git -C "$LAPTOP" push -q origin main
echo m3 > "$REPO/f"; git -C "$REPO" commit -qam m3
sync "$REPO" done;                                           check "done merges a laptop push, then pushes" 0 "$RC"
[ -f "$REPO/h" ]; check "the laptop's file arrived" 0 $?
git -C "$GH" merge-base --is-ancestor "$(git -C "$REPO" rev-parse HEAD)" main; check "GitHub holds the merge" 0 $?

echo laptop2 > "$LAPTOP/i"; git -C "$LAPTOP" add i; git -C "$LAPTOP" commit -qm l2; git -C "$LAPTOP" pull -q --no-rebase origin main; git -C "$LAPTOP" push -q origin main 2>/dev/null
sync "$REPO" sync-in;                                        check "sync-in pulls GitHub's main" 0 "$RC"
[ -f "$REPO/i" ]; check "sync-in brought the laptop's commit" 0 $?

# a push touching the money data runs `l7r.money check` first (MONEY_CHECK_CMD is the seam)
mkdir -p "$REPO/webapp/l7r/money/data"; echo '{}' > "$REPO/webapp/l7r/money/data/findings.jsonl"
git -C "$REPO" add webapp/l7r/money; git -C "$REPO" commit -qm money
MONEY_CHECK_CMD="echo 'findings.jsonl line 1: whole sen' >&2; false" sync "$REPO" done
                                                             check "a money-data push whose check fails is refused" 1 "$RC"
expect_out "the refusal names the check and the record" "*findings.jsonl line 1*l7r.money check*"
MONEY_CHECK_CMD=true sync "$REPO" done;                      check "a money-data push whose check passes goes out" 0 "$RC"
echo m4 > "$REPO/f"; git -C "$REPO" commit -qam m4
MONEY_CHECK_CMD=false sync "$REPO" done;                     check "a push not touching the money data skips the check" 0 "$RC"

# no token for a github.com origin -> exit 4, naming the fix, before any network call
git -C "$REPO" remote set-url origin https://github.com/example/never-contacted
sync "$REPO" done;                                           check "a github.com origin with no push_pat -> exit 4" 4 "$RC"
expect_out "the message names push_pat" "*push_pat*"
git -C "$REPO" remote set-url origin "$GH"

# a session clone is refused, with the way out
CL=$TMP/main/.clones/old; mkdir -p "$TMP/main/.clones"; git clone -q "$REPO" "$CL"
sync "$CL" done;                                             check "a session clone is refused" 1 "$RC"
expect_out "the refusal says clones are retired and how to bring work over" "*retired*git pull --no-rebase*"

sync "$REPO" bogus;                                          check "an unknown subcommand -> usage" 1 "$RC"

rm -rf "$TMP"
[ "$FAILED" = 0 ] && echo "turn-end-hooks: all tests passed" || { echo "turn-end-hooks: FAILURES above"; exit 1; }
