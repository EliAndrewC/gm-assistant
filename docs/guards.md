# Guards: what is enforced, and how to add one

*Project reference, moved out of [`../CLAUDE.md`](../CLAUDE.md) on 2026-10-17 so it is loaded on demand rather than in every session (and every subagent) context. CLAUDE.md keeps the one-line always-on version of each rule.*

**Load this file when:** a hook blocked you and you want to know why it exists, you are adding or changing a guard (hook, gate check, guard test), or you are deciding whether a rule should be enforced at all.

---

**WHAT IS ENFORCED, AND WHERE** (audit 2026-08-24; feature 229). Fifteen guards, each with a test companion that
`make hooks-test` runs as a gate phase - a guard without one turns the gate red (constitution XVIII).

**ONE PROCESS RUNS THE TOOL-CALL GUARDS** (GM 2026-12-22). The ten `PreToolUse`/`PostToolUse` guards below that live
in `scripts/*-hooks.sh` (batching, no-poll, gate, no-branch, guard-file, readme, repo-safety, house-style,
source-block, low-memory) are functions in [`scripts/hooks.py`](../scripts/hooks.py); `settings.json` runs `hooks.py pretool` and
`hooks.py posttool` once per call, which parse the payload once and run every guard whose tools match (`GUARDS`
in that file). Each `*-hooks.sh` is now a wrapper (`hooks.py --only <name>`) that keeps the guard's history in its
header and lets its old suite drive it; `scripts/test_hooks_dispatch.py` pins the dispatch. Measured before: 85-310
ms per guard, seven Python starts per Bash or Edit call. **A new tool-call guard is a function added to `GUARDS`,
not a new settings.json entry** - a separate entry brings back a Python start per call, and the dispatch test fails
on any wrapper wired directly. Every guard runs even when another blocks; one that raises is named on stderr and
the call proceeds (exit 1), so a broken guard is visible rather than quietly off.

| rule | mechanism |
|---|---|
| never `git push --force` | [`scripts/repo-safety-hooks.sh`](../scripts/repo-safety-hooks.sh) - no escape; "never" stops meaning never the moment one exists |
| no git writes to `/host-l7r-repo` | same script; EDITS there stay legal, the intake workflow needs them |
| the GM's SOURCE blocks are not editable (V) | [`scripts/source-block-hooks.sh`](../scripts/source-block-hooks.sh) - checks containment against the file on disk |
| hyphens only; American spellings | [`scripts/house-style-hooks.sh`](../scripts/house-style-hooks.sh) - exempts the GM's writing and the files that must quote the rule |
| no local container paths in setting content | same script, checked BEFORE that exemption, because it is the session's text going into the GM's files (`budgets.md` is where the GM found one); operational files keep real paths (feature 229) |
| a README is the GM's to write (XVII) | [`scripts/readme-hooks.sh`](../scripts/readme-hooks.sh) |
| guard files are not edited casually | [`scripts/guard-file-hooks.sh`](../scripts/guard-file-hooks.sh) |
| a spec is reviewed before implementation (XVI) | [`scripts/review-gate.sh`](../scripts/review-gate.sh), run by `sync-with-main.sh` at PUSH time; a push that is exactly one new spec directory (the number claim) passes, every later push touching it owes the verdict, and specs first committed before 2026-08-24 are grandfathered (ported from the diagram repository 2026-10-26) |
| no `-k` subset before the gate; no branches; no polling; batching | the pre-existing `gate`/`no-branch`/`no-poll`/`batching` hooks |
| shared subagent instructions live in a definition, not repeated launch prompts | [`scripts/subagent-cache-hooks.sh`](../scripts/subagent-cache-hooks.sh) (general-purpose launches, once per session); `omitClaudeMd` on every definition by `webapp/tests/test_agent_definitions.py` |
| the root CLAUDE.md keeps the launcher's `container-ports` / `container-mounts` / `container-setup` comment lines | `webapp/tests/test_container_directives.py` (2026-11-30: the 2026-10-17 CLAUDE.md trim deleted them as clutter, and the next rebuilt container had no `/host-l7r-repo`, so `repl`'s `begin_conversation` died on the missing rules files) |
| INI files are read with ConfigObj (`l7r.inifile.read_ini`), never configparser | `webapp/tests/test_ini_reader.py`, which parses every tracked `.py` for a configparser import (2026-10-26: configparser keeps the quotes `development-secrets.ini` writes around values, so a quoted Gemini key was sent with its quotes and rejected as invalid - for the second time, after feature 218) |
| a turn does not end with a `make done` still running in the tree, or with commits GitHub lacks | [`scripts/turn-end-hooks.sh`](../scripts/turn-end-hooks.sh), a `Stop` hook; blocks ONCE (the re-fired stop passes, for a session deliberately waiting) - 2026-08-25, a gate notification that never came left work unpushed for hours (feature 229); judged against main until session clones were retired (2026-12-22, with the clone sync, edit routing, secrets seeding and clone-deploy guards: [`working-in-main.md`](working-in-main.md)) |
| no test runs, gate, mypy or screenshots while the GM has the containers short of memory | [`scripts/low-memory-hooks.sh`](../scripts/low-memory-hooks.sh) (`low_memory` in `hooks.py`): on while `/tmp/claude-low-memory` exists, which the GM creates and removes (`rm` lifts it; a session never does); `LOWMEM_OK` with the GM's words lets a run they asked for through - 2026-12-22, a parallel pytest took 1.7 GB here after the GM had asked for none, while memguard was killing the diagram container's work |

**Deliberately NOT enforced**, because a guard that fires on correct work teaches a session to bypass
every guard: the caste sense of "people" (correct in narrative and vow voice), gender-neutral
office-holders (named characters keep their pronouns), Principle XI's kanji triangle, and the
behavioral principles XII/XIV/XV. File size past ~1,000 lines is REPORTED by `make audit`, never
gated - the rule prompts a question rather than forbidding a size.

**A GUIDELINE THAT LIVES ONLY IN PROSE IS NOT A RULE** (GM 2026-08-31: *"automated tests are the
solution for not making people correctly remember how to do everything all the time"*). Where a
standard can be counted, assert the count - and set the threshold at the STANDARD, never at wherever
the code currently sits. Measured the same day: the mention bot's reply pools were documented as
needing "about a dozen" responses each and asserted at `>= 3`, so a median of four shipped through a
green gate with the docstring still claiming twelve. The corollary is knowing what cannot be tested
- whether a joke is in voice is a judgment call - and saying so in the doc rather than leaving the
next reader to guess which rules are enforced.

**When you add a guard**, four properties, each learned by getting it wrong: match INVOCATIONS not
mentions (seven false positives in one feature - a grep, a commit message, a docstring, a fixture
argument, a redirect, a test harness, and a hook that blocked its own repair); check the ESCAPE FIRST
or the guard cannot be repaired through the channel it guards; prove it FIRES by deleting it and
watching a test go red; and **DERIVE the guard's list from the thing it guards - never hand-maintain
it, and never let the test keep its own copy**. Measured 2026-08-30: `chargen/website.py` stripped
secret config sections using a frozenset of six names commented *"add new secret sections here
whenever development-secrets.ini grows"*, and `tests/test_chargen_security.py` listed the same six.
The file had since grown three more, so AWS keys, a bearer token and a GitHub PAT were being
serialized into `index.html` - and because the guard and the guarded agreed with each other, the leak
was invisible from both sides. Both now read the file. A list that must be updated from memory is not
a security boundary.
