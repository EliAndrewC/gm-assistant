#!/usr/bin/env bash
# Tests for low-memory-hooks.sh. Run: scripts/test-low-memory-hooks.sh   (exit 0 = all green)
# It runs nothing heavy itself: every case is one small hooks.py call against a temporary marker.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOOK="$HERE/low-memory-hooks.sh"
TMP=$(mktemp -d)
export LOWMEM_FLAG="$TMP/flag"
PASS=0; FAIL=0

run() { python3 -c 'import json,sys; print(json.dumps({"tool_name":"Bash","tool_input":{"command":sys.argv[1]}}))' "$1" | "$HOOK" pretool >/dev/null 2>"$TMP/err"; echo $?; }
check() { # label, expected (ok|blocked), command
  local rc; rc=$(run "$3")
  if { [ "$2" = ok ] && [ "$rc" = 0 ]; } || { [ "$2" = blocked ] && [ "$rc" = 2 ]; }; then echo "  ok    $1"; PASS=$((PASS+1))
  else echo "  FAIL  $1 (expected $2, rc=$rc)"; FAIL=$((FAIL+1)); fi
}

echo "switch off (no marker): nothing is blocked"
check "pytest runs"                         ok      "python3 -m pytest -n auto tests/test_money.py"
check "the gate runs"                       ok      "cd webapp && make done"

touch "$LOWMEM_FLAG"
echo "switch on: test runs and the gate are refused"
check "python3 -m pytest"                   blocked "python3 -m pytest -q tests/test_money.py"
check "pytest after cd &&"                  blocked "( cd /gm-assistant/webapp && python3 -m pytest -n auto tests/ )"
check "a venv's pytest"                     blocked "./env/bin/pytest tests"
check "timeout-wrapped pytest"              blocked "timeout 120 python3 -m pytest x"
check "python3 -I -m pytest"                blocked "python3 -I -m pytest x"
check "make done"                           blocked "cd webapp && make done"
check "make -C webapp hooks-test"           blocked "make -C webapp hooks-test"
check "make --no-print-directory test"      blocked "make --no-print-directory test"
check "mypy"                                blocked "python3 -m mypy --strict l7r"
check "make screenshots"                    blocked "make screenshots"
grep -q "rm $LOWMEM_FLAG" "$TMP/err" && { echo "  ok    the block says how the GM lifts it"; PASS=$((PASS+1)); } || { echo "  FAIL  no lift instruction"; FAIL=$((FAIL+1)); }
grep -q "l7r.money check" "$TMP/err" && { echo "  ok    the block names the light check"; PASS=$((PASS+1)); } || { echo "  FAIL  no light check named"; FAIL=$((FAIL+1)); }

echo "switch on: light work and mentions still pass"
check "the money check"                     ok      "cd webapp && python3 -m l7r.money check"
check "a commit message naming pytest"      ok      'git commit -m "skip pytest while memory is short"'
check "a heredoc body naming make done"     ok      $'cat > x.md <<EOF\nrun make done later\nEOF'
check "grepping for pytest"                 ok      "grep -rn 'pytest' docs/"
check "make prepare-deploy is not a test"   ok      "make prepare-deploy"
check "filing an issue"                     ok      "python3 ~/.claude/hooks/issue_watch.py open o/r t < body.md"
check "LOWMEM_OK with the GM's words"       ok      "python3 -m pytest x  # LOWMEM_OK: GM asked for this run"

rm -rf "$TMP"
echo "test-low-memory-hooks: $PASS passed, $FAIL failed"
[ "$FAIL" = 0 ]
