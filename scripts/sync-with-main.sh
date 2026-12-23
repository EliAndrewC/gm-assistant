#!/usr/bin/env bash
# sync-with-main.sh - the stop-work procedure: push this repository's committed main to GitHub,
# after the guards that keep a red, shadowed or unreviewed change out of it.
#
# WHY A SCRIPT (GM 2026-07-21): "if you're having to just remember to run the right commands in the
# right order then that seems error prone" - it was: hand-typed procedures skipped the lock and
# swallowed their own failures. The script is the procedure made mechanical.
#
# NO SESSION CLONES SINCE 2026-12-22 (GM: "we can just work out of the main clone going forward").
# Sessions used to work in .clones/<session-name>, sync main into the clone on every prompt and push
# the clone into main, then main to GitHub. The clones existed for the diagram work's many concurrent
# sessions; that work left for https://github.com/EliAndrewC/diagram (feature 131), and the per-prompt
# sync was the slowest hook in the project (0.8-1.6 s on every message, measured 2026-12-22). Now a
# session works in /gm-assistant itself and this script pushes it to GitHub directly. Two sessions
# share one working tree if the GM runs two at once; the GM accepted that.
#
# MAIN IS PUSHED TO GITHUB WITH A TOKEN (GM 2026-08-27). The fine-grained PAT (repo-scoped, Contents
# read/write) lives only in the gitignored webapp/development-secrets.ini ([github] push_pat) and is
# handed to git through a credential helper - never on the command line, in a remote URL or in a log.
# The push goes to the `origin` REMOTE, not to its URL, so refs/remotes/origin/main moves with it:
# the turn-end guard (turn-end-hooks.sh) reads "unpushed" as HEAD ahead of origin/main. (Until
# 2026-12-22 the push named the URL, and origin/main sat hundreds of commits stale.)
#
# Subcommands, run from anywhere inside the repository:
#   sync-in   pull GitHub's main (the GM sometimes pushes from their laptop); refuses a dirty tree
#   push      stop-work: refuse a dirty tree, the duplicate-def, green-gate and review guards, then a
#             locked pull + push to GitHub, and the overlap advisory (exit 3 = the pull merged the
#             GM's laptop edits into files your commits touched - rerun the relevant gate NOW and fix
#             forward; exit 4 = the GitHub fetch or push failed - see the message, nothing was lost)
#   done      alias of push (the stop-work command CLAUDE.md names)
#   github-push  alias of push, kept so old notes and muscle memory still work
# The token is required only when origin is on github.com; the tests point origin at a bare repo.
set -euo pipefail

die() { echo "sync-with-main: $*" >&2; exit 1; }

ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || die "not inside a git checkout"
case "$ROOT" in
  */.clones/*) die "$ROOT is a session clone, and session clones are retired (GM 2026-12-22). Work in the repository itself ($(dirname "$(dirname "$ROOT")")): commit there and run scripts/sync-with-main.sh done from it. If this clone holds commits the repository lacks, bring them over first: ( cd $(dirname "$(dirname "$ROOT")") && git pull --no-rebase $ROOT main )" ;;
esac
cd "$ROOT"
LOCK=$ROOT/.git/sync-with-main.lock

# remote_git <git args...> - run git against GitHub with the token from the secrets file.
remote_git() {
  local token
  token=$(sed -n '/^\[github\]/,/^\[/p' "$ROOT/webapp/development-secrets.ini" 2>/dev/null | sed -n 's/^push_pat[[:space:]]*=[[:space:]]*//p' | head -1)
  token=${token#\"}; token=${token%\"}
  if [ -z "$token" ] && case "$(git remote get-url origin 2>/dev/null)" in *github.com*) true ;; *) false ;; esac; then
    echo "sync-with-main: no 'push_pat' under [github] in $ROOT/webapp/development-secrets.ini - nothing can reach GitHub. Add the GM's fine-grained PAT there (see webapp/development-secrets.ini.example), then rerun: scripts/sync-with-main.sh done" >&2
    return 4
  fi
  SYNC_GITHUB_TOKEN=$token git \
    -c credential.helper= \
    -c 'credential.helper=!f() { echo username=x-access-token; echo "password=$SYNC_GITHUB_TOKEN"; }; f' \
    "$@"
}

pull_from_github() {
  remote_git fetch origin main || { echo "sync-with-main: fetching main from GitHub FAILED (above) - check the token in webapp/development-secrets.ini ([github] push_pat: expired or wrong scope?) and the network" >&2; return 4; }
  git merge --no-edit FETCH_HEAD || { echo "sync-with-main: merging GitHub's main stopped (above) - resolve the conflict, commit, and rerun" >&2; return 1; }
}

sync_in() {
  [ -z "$(git status --porcelain)" ] || die "uncommitted changes - commit (or finish) them before pulling GitHub's main"
  ( flock 9; pull_from_github ) 9>"$LOCK"
  echo "sync-with-main: in step with GitHub's main"
}

push_cmd() {
  [ -z "$(git status --porcelain)" ] || die "uncommitted changes - commit first (the script never writes your commit for you)"
  [ "$(git rev-parse --abbrev-ref HEAD)" = main ] || die "HEAD is not on main - commit on main (scripts/no-branch-hooks.sh)"
  # Fetch FIRST: the guards below judge origin/main...HEAD, and a stale origin/main would make them
  # judge commits GitHub already has (every spec in them owing a fresh verdict).
  remote_git fetch -q origin main || { echo "sync-with-main: fetching main from GitHub FAILED (above) - check the token in webapp/development-secrets.ini ([github] push_pat) and the network" >&2; exit 4; }
  # DUPLICATE-DEF GUARD (GM 2026-07-24): a merge gave test_settlement.py two _city() helpers - the
  # later silently shadowed the earlier and broke a seeded test - and ruff F811 cannot see this class
  # (pyflakes only flags UNUSED redefinitions). Screened here so every push is covered, docs-only
  # pushes included. Selftest first: a checker that cannot prove it still bites is worse than none.
  python3 "$ROOT/scripts/check-duplicate-defs.py" --selftest >/dev/null || die "check-duplicate-defs selftest failed - the guard itself is broken; fix scripts/check-duplicate-defs.py before pushing"
  python3 "$ROOT/scripts/check-duplicate-defs.py" "$ROOT" || die "duplicate top-level definitions (above) - a later def silently shadows the earlier; fix before pushing"
  # MONEY DATA GUARD (GM 2026-12-22): a push that touches webapp/l7r/money/ runs `l7r.money check`
  # first, one small process. A hand-written finding of 0.3 sen was pushed and broke the next
  # `finding` call, because nothing between the edit and GitHub loaded the file. MONEY_CHECK_CMD is
  # the test seam (scripts/test-turn-end-hooks.sh).
  if git rev-parse -q --verify origin/main >/dev/null && ! git diff --quiet origin/main...HEAD -- webapp/l7r/money/; then
    ( cd "$ROOT/webapp" && eval "${MONEY_CHECK_CMD:-python3 -m l7r.money check}" ) >&2 \
      || die "push refused: this push changes webapp/l7r/money/ and \`python3 -m l7r.money check\` (run from webapp/) fails (above) - fix the record it names, commit, and push again"
  fi
  # GREEN-GATE GUARD (constitution Principle XIII, GM 2026-08-17): the push does not run to
  # completion on Python no green gate has seen. Python-only and per-area, so a docs-only push skips it.
  if [ -n "${GATE_STAMP_OK:-}" ]; then
    echo "sync-with-main: green-gate guard BYPASSED - $GATE_STAMP_OK" >&2
  else
    python3 "$ROOT/scripts/gate-stamp.py" --selftest >/dev/null || die "gate-stamp selftest failed - the guard itself is broken; fix scripts/gate-stamp.py before pushing"
    python3 "$ROOT/scripts/gate-stamp.py" --check origin/main || die "push refused by the green-gate guard (above)"
  fi
  # THE MANDATED REVIEW IS CHECKED BEFORE THE PUSH (feature 127 audit, 2026-08-24): a spec ships
  # with a fidelity verdict, checked here because this is the moment work becomes public.
  "$ROOT/scripts/review-gate.sh" || exit 1
  local base before ours theirs overlap rc=0
  base=$(git rev-parse -q --verify origin/main || git rev-list --max-parents=0 HEAD | tail -1)
  before=$(git rev-parse HEAD)
  ours=$(git diff --name-only "$base"...HEAD | sort -u)
  # pull + push as ONE locked unit, so two sessions finishing together cannot race each other into a
  # non-fast-forward. HEAD:main, NOT main (GM 2026-07-27): `git push X main` pushes the ref NAMED main
  # and ignores what is checked out.
  (
    flock 9
    pull_from_github || exit $?
    remote_git push origin HEAD:main || { echo "sync-with-main: pushing to GitHub FAILED (above). A non-fast-forward means GitHub gained commits during the push: rerun. Any other error: check the token in webapp/development-secrets.ini ([github] push_pat)." >&2; exit 4; }
  ) 9>"$LOCK" || rc=$?
  [ "$rc" = 0 ] || exit "$rc"
  theirs=$(git diff --name-only "$before"..HEAD | sort -u)
  overlap=$(comm -12 <(printf '%s\n' "$ours") <(printf '%s\n' "$theirs"))
  if [ -n "$overlap" ]; then
    echo "sync-with-main: PUSHED, but the pull merged GitHub's newer edits into files your commits touched:" >&2
    printf '  %s\n' $overlap >&2
    echo "sync-with-main: rerun the relevant gate NOW and fix forward" >&2
    exit 3
  fi
  echo "sync-with-main: pushed to GitHub clean (no overlap with incoming changes)"
}

case "${1:-}" in
  sync-in)                 sync_in ;;
  push|done|github-push)   push_cmd ;;
  *)                       die "usage: sync-with-main.sh sync-in | done" ;;
esac
