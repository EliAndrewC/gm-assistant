# Working in main and the stop-work procedure

**Load this file when:** a push fails or is refused, the turn-end hook blocks you, you are claiming a spec-kit feature number, or you want the history of how sessions used to share this repository.

---

## The normal path

Sessions work in the repository itself, `/gm-assistant`, on `main`. Commit there, then run the stop-work command:

    ( cd /gm-assistant && scripts/sync-with-main.sh done )

[`scripts/sync-with-main.sh`](../scripts/sync-with-main.sh) `done` refuses a dirty tree, fetches GitHub's main, runs the push guards (duplicate top-level definitions, the green-gate stamp for webapp Python, the spec-fidelity review gate), then, under `flock` on `.git/sync-with-main.lock`, merges GitHub's main and pushes `HEAD:main` to `origin` (GitHub). The token is the GM's fine-grained PAT under `[github] push_pat` in the gitignored `webapp/development-secrets.ini`, handed to git through a one-shot credential helper (never argv, a URL or a log). It pushes to the `origin` REMOTE, not its URL, so `origin/main` moves with every push. That ref is what the turn-end guard reads.

- **Run it EVERY time you stop**: task done, a milestone, or pausing for the GM. The `Stop` hook ([`scripts/turn-end-hooks.sh`](../scripts/turn-end-hooks.sh)) blocks a turn end ONCE when `HEAD` is ahead of `origin/main` or a `make done` is still running in the tree; the re-fired stop passes, for a session that is deliberately waiting and says so. A dirty tree alone never blocks.
- **Exit codes**: 1 = refused or nothing pushed (the message says why); 3 = pushed, but the merge brought the GM's laptop edits into files your commits touched, so rerun the relevant gate NOW and fix forward; 4 = GitHub could not be reached or refused the push (no `push_pat`, an expired token, the network, or a non-fast-forward from a push that landed mid-run): fix the cause and rerun. Nothing is lost in any case: the commits are in the tree.
- **`sync-in`** pulls GitHub's main into a clean tree, for when the GM has pushed from their laptop.
- **Never `git push --force`** (`scripts/repo-safety-hooks.sh` blocks it): it is the one thing that overwrites someone else's work. A rejected push is answered by merging, never by forcing.
- **Commit on `main`, never a branch** (`scripts/no-branch-hooks.sh`). The script pushes `HEAD:main`, so what you committed is what lands.
- **Never commit or push against `/host-l7r-repo`** (Core Rules).
- **Two sessions at once share one working tree.** The GM accepted that when the clones were retired: commit your own files by name (`git add <paths>`, not `git add -A`) if another session may be mid-edit, and expect "file modified since read" on a shared file.

## Why there are no session clones any more (GM 2026-12-22)

From 2026-07-20 to 2026-12-22 every session that changed this repository worked in its own clone under `.clones/<session-name>`. Hooks synced main into the clone on every prompt, routed edits to the clone named for the session, and pushed the clone into main and then main to GitHub. The clones were for the diagram work, with several sessions editing the same generators and racing each other's test globs. That work moved to <https://github.com/EliAndrewC/diagram> in feature 131, and the GM retired the clones: *"we don't do that anymore, so I think we can just work out of the main clone going forward."* The per-prompt sync had also become the slowest hook in the project: 0.8-1.6 s on every message (measured 2026-12-22).

Retired with them: `scripts/clone-sync-hooks.sh` (the prompt sync, the edit-routing and claim guards, secrets seeding, the `.specify/feature.json` re-track warning), `scripts/deploy-secrets-hooks.sh` (a clone deploying a stale copy of main's secrets), and the main-tree guards (`webapp/mainguard.py`, the Makefile's `guard` target) that stopped tests running in main. The turn-end guard survives in `scripts/turn-end-hooks.sh`, now judging against GitHub instead of main. The diagram repository keeps its own clone machinery.

**Don't re-add a per-prompt sync**: it cost every message a second or more. If the GM ever runs concurrent sessions on overlapping files again, reach first for a clone per session created by hand, not hooks.

## Name the tree in the command (measured 2026-08-17)

A bare `cd` persists into the next Bash call, so a block opening `cd X && ...` silently answers about X for everything after it. Use `git -C <abs-path>` for git, `( cd <abs> && ... )` when a cwd is needed, and one tree per command. A hook was priced and declined: one precise enough to catch the motivating case fires on nearly every correct command. Reopen only with a mechanism that would catch a single-`cd` command whose surrounding text names another tree.

## A guard that walks the tree must assert it found something (2026-08-16)

A predicate on an ABSOLUTE path (`".clones" in path.parts`) silently matched every file when the tests ran inside a clone; a census checked 0 names and passed. Match on a path RELATIVE to the root being walked, and make any "walk the tree and check what you find" guard assert a non-empty count (`check-duplicate-defs.py` refuses to scan nothing for this reason). Prove a `.gitignore` rule with `git check-ignore -v <a real filename>`, and pair every "the bytes match" check with a liveness one (the regenerator ran and produced the expected count). Break a guard deliberately and watch it fire before trusting it.

---

## Claiming a spec-kit feature number

(GM 2026-08-16; the lock ported from the diagram repository 2026-10-26.) Numbers are a shared sequence, handed out by ONE tool under ONE lock, never computed by hand:

1. **Claim it with `python3 scripts/claim-feature.py <kebab-slug>`** (`--dry-run` looks without claiming). Under `flock` on `.specify/feature-numbers.lock` it reads the tree's `specs/`, the fetched `origin/main` tree, any `specs/` under a leftover `.clones/`, and the ledger `.specify/feature-numbers.jsonl`; next = the maximum + 1. It creates `specs/NNN-slug/` (the directory is the claim), appends a ledger row, writes `.specify/feature.json`, and prints the `SPECIFY_FEATURE` and `SPECIFY_FEATURE_DIRECTORY` exports. Export BOTH: the first alone silently writes into a peer's feature directory. Refusals (exit 2, nothing created): a slug that is not lower-case kebab, a slug already in use, the lock held past 30 s. `--renumber specs/NNN-slug` moves a directory to the next number when the GM rules a duplicate should go. Tests: `webapp/tests/test_claim_feature.py`.
2. **Publish the claim once `spec.md` exists**: commit the directory and run `sync-with-main.sh done`. `scripts/review-gate.sh` passes that push without a fidelity verdict when it is exactly one new spec directory, every file an addition, `spec.md` among them; from then on any push touching the directory owes the verdict.
3. **On a collision with a spec pushed to GitHub from the laptop**, the unpushed spec renumbers (`--renumber`), updating both exports.

`.specify/feature.json` is gitignored and must stay so: spec-kit's `common.sh` resolves the feature directory from it ABOVE `SPECIFY_FEATURE`, so a tracked copy merged from elsewhere silently redirects setup-plan/tasks/implement into another feature (measured on features 115/116, 2026-08-16).
