#!/usr/bin/env python3
"""The project's PreToolUse and PostToolUse guards, run by ONE Python process per tool call.

WHY ONE PROCESS (GM 2026-12-22). Each guard used to be its own bash script, wired separately in
.claude/settings.json, and nearly every one started its own python3 to parse the hook's JSON. A Bash
call ran seven of them and an Edit seven: measured 85-310 ms each, about 0.25-0.3 s of wall time per
tool call (the harness runs a call's hooks in parallel) and seven interpreters' worth of CPU. Now
settings.json runs `hooks.py pretool` and `hooks.py posttool` once each, the payload is parsed once,
and every guard whose tool matcher fits runs as a function here.

THE GUARDS ARE UNCHANGED. Each function is a port of its script, with the same decision and the same
message, and each `scripts/<name>-hooks.sh` is now a one-line wrapper running just that guard
(`hooks.py --only <name> <mode>`), so its existing test suite still drives it. Each guard's WHY is in
the header of its wrapper; it is not repeated here.

A CRASHING GUARD DOES NOT SILENCE THE OTHERS. Every guard runs, whatever another one did: a block is
collected, not returned early (batching's pretool must also record the turn when another guard
blocks it). A guard that raises is reported on stderr by name, so a broken guard is visible rather
than quietly off; the call is still blocked if any other guard blocked it.

Exit codes: 0 = allow; 2 = blocked (stderr is shown to the model); 1 = a guard crashed or a mode was
unknown (stderr is shown to the GM, the call proceeds).
"""

from __future__ import annotations

import fnmatch
import json
import os
import pathlib
import re
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Event:
    raw: str
    data: dict[str, Any] = field(default_factory=dict)

    @property
    def inp(self) -> dict[str, Any]:
        v = self.data.get("tool_input")
        return v if isinstance(v, dict) else {}

    @property
    def tool(self) -> str:
        v = self.data.get("tool_name")
        return v if isinstance(v, str) and v else "unknown"

    @property
    def command(self) -> str:
        v = self.inp.get("command")
        return v if isinstance(v, str) else ""

    def text(self, key: str) -> str:
        v = self.inp.get(key)
        return v if isinstance(v, str) else ""


def parse(raw: str) -> Event:
    try:
        d = json.loads(raw)
    except Exception:
        d = {}
    return Event(raw, d if isinstance(d, dict) else {})


class Block(Exception):
    """A guard's verdict: block the call with this message."""


class Usage(Exception):
    """An unknown mode: exit 1 with this message, as the scripts did."""


def _sid(ev: Event) -> str:
    s = ev.data.get("session_id")
    s = s if isinstance(s, str) and s else "nosession"
    return re.sub(r"[^A-Za-z0-9_-]", "_", s)


def _now_ms() -> int:
    return time.time_ns() // 1_000_000


def _int_env(name: str, default: int) -> int:
    try:
        return int(os.environ.get(name, default))
    except ValueError:
        return default


# ---- batching (batching-hooks.sh) ----------------------------------------------------------------


def batching(ev: Event, mode: str) -> str:
    threshold = _int_env("BATCH_THRESHOLD", 3)
    window = _int_env("BATCH_WINDOW", 6)
    cheap_ms = _int_env("BATCH_CHEAP_MS", 2000)
    same_turn_ms = _int_env("BATCH_SAME_TURN_MS", 3000)
    state_dir = pathlib.Path(os.environ.get("BATCH_STATE_DIR", "/tmp/claude-batching"))
    if mode not in ("pretool", "posttool", "status"):
        raise Usage(f"batching-hooks: unknown mode '{mode}' (want: pretool | posttool | status)")
    tool = ev.tool
    state_dir.mkdir(parents=True, exist_ok=True)
    state = state_dir / f"{_sid(ev)}.state3"
    background = re.search(r'"run_in_background"\s*:\s*true', ev.raw) is not None

    def is_recon() -> bool:
        if tool in ("Read", "Grep", "Glob"):
            return True
        if tool != "Bash":
            return False
        return not re.search(r"<<|&&|;|\\n|pytest|make |git commit|git add|python3? -|ruff|mypy", ev.raw)

    # state: last_pre_ms calls_this_turn rearm history (history: one char per TURN, oldest first)
    try:
        parts = state.read_text().split()
    except OSError:
        parts = []
    parts += [""] * (4 - len(parts))

    def num(s: str) -> int:
        return int(s) if s.isdigit() else 0

    last_pre, calls, rearm_s, hist = num(parts[0]), num(parts[1]), parts[2], parts[3]
    rearm = int(rearm_s) if rearm_s.isdigit() else threshold
    rearm = max(rearm, threshold)
    hist = re.sub(r"[^01]", "", hist)
    now = _now_ms()

    def write(a: int, b: int, c: int, h: str) -> None:
        state.write_text(f"{a} {b} {c} {h}\n")

    if mode == "pretool":
        calls = calls + 1 if last_pre > 0 and now - last_pre < same_turn_ms else 1
        n = hist.count("1")
        if calls == 1 and not background and n >= rearm and is_recon():
            rearm = min(rearm * 2, window)
            write(now, calls, rearm, "")
            raise Block(
                f"BLOCKED: {n} of the last {len(hist)} turns EACH made a single quick read-only call, and this call is shaped like another one - {n} model round trips (~{n * 9}s) for a few seconds of actual work. Batch instead; the playbook:\n"
                " - Independent lookups you ALREADY know you need: send them TOGETHER, as parallel tool calls in one message or one Bash command folding several greps.\n"
                " - Dependent follow-up: fold the ACTION into the same command as the read. After a patch MISS, send anchor-grep + corrected patch + regen + check as ONE script with asserts - not grep now, patch next turn.\n"
                " - About to read a result and then act on it? Put the action in the same command (grep the anchor && apply && re-run the check).\n"
                " - NEVER pad with no-op turns to age the window - a wasted turn costs the same round trip as recon, and only quick single reads are ever blocked (heredocs, &&/; folds, pytest/make/git-commit runs always pass), so there is nothing to game.\n"
                f"Then continue. The bar re-arms at {rearm} serial turns of the last {window} and decays back to {threshold} as you batch. (CLAUDE.md 'Batch into fewer, bigger turns'; measured 2026-08-08: 147 of 162 round trips single-call - 22.7 min of latency for 4.0 min of work; 2026-08-10: 49 of 52 blocks hit already-substantive calls, hence the shape test.)"
            )
        if calls == 1:
            hist = (hist + "0")[-window:] if window > 0 else ""
        write(now, calls, rearm, hist)
        return ""
    if mode == "posttool":
        if calls <= 1 and now - last_pre < cheap_ms and not background:
            hist = hist[:-1] + "1"
        else:
            hist = hist[:-1] + "0"
            if rearm > threshold:
                rearm -= 1
        write(last_pre, calls, rearm, hist)
        return ""
    return (
        f"tool={tool} history={hist} serial={hist.count('1')} calls_this_turn={calls} "
        f"threshold={threshold} rearm={rearm} window={window} state={state}"
    )


# ---- no-poll (no-poll-hooks.sh) ------------------------------------------------------------------

_NO_POLL_TAIL = """

Do this instead: background the work (run_in_background), spend the turn on something useful - docs,
the commit message, the next edit - and act on the completion notification when it arrives. The
harness re-invokes you; you never have to watch for it. If you truly must wait on EXTERNAL state the
harness cannot see (a server port, a remote queue), put POLL_OK in the command with a note saying
what you are waiting for.

(scripts/no-poll-hooks.sh. Measured 2026-07-25: two such waits cost 10.9 minutes - 35% - of a
31-minute feature, watching gates that had finished in 97s and 98s.)"""


def _any_line(pattern: str, text: str) -> bool:
    """grep -E semantics: the pattern is tried line by line, and `^` is the start of a line."""
    rx = re.compile(pattern)
    return any(rx.search(line) for line in text.splitlines())


def no_poll(ev: Event, mode: str) -> str:
    if mode != "pretool":
        return ""
    cmd = ev.command
    if not cmd or "POLL_OK" in cmd:
        return ""
    if _any_line(r"\b(pgrep|pkill)\b[^|;&]*\s-[a-zA-Z]*f", cmd):
        pat = ""
        for line in cmd.splitlines():
            m = re.search(r"\b(pgrep|pkill)\b[^|;&]*", line)
            if m:
                pat = m.group(0)
                break
        if "$" not in pat and "[" not in pat:
            raise Block(
                "BLOCKED (no-poll): `pgrep -f` / `pkill -f` with a literal pattern always matches ITS OWN shell.\n\n"
                "The pattern you are searching for is an argument of the command line you are running, so pgrep\n"
                "finds this very process and reports the job as still running - the loop can never exit early. That\n"
                "exact bug cost 10.9 minutes on 2026-07-25.\n\n"
                "If you genuinely need to test whether a PID is alive, use `kill -0 <pid>` or read /proc/<pid>; to\n"
                "match a command line without self-matching, use the bracket trick (pgrep -f '[m]ake done')." + _NO_POLL_TAIL
            )
    sleep_re = r"(^|[;&|(]|\s|\bdo\b|\bthen\b)[\\]?((command|env|busybox)\s+)?(/(bin|usr/bin)/)?sleep\s+[0-9.]"
    if _any_line(r"(^|[;&|\s])(while|until|for)\s", cmd) and _any_line(sleep_re, cmd):
        raise Block(
            "BLOCKED (no-poll): this is a busy-wait loop (a loop containing `sleep`).\n\n"
            "Waiting in a loop burns wall-clock at full model-turn cost and, for anything the harness tracks, it\n"
            "is pure waste: a backgrounded Bash command notifies you the moment it exits." + _NO_POLL_TAIL
        )
    if _any_line(r"(^|[;&|(]|\s)([\\]|(command|env|busybox)\s+|/(bin|usr/bin)/)sleep\s+[0-9.]", cmd):
        raise Block(
            "BLOCKED (no-poll): `sleep` was invoked in a form that evades the harness's foreground-sleep block.\n\n"
            "The harness blocks foreground `sleep` on purpose; `command sleep`, `/bin/sleep` and `env sleep`\n"
            "are the same thing wearing a hat. Whatever you were about to wait for, there is a better signal for\n"
            "it - a completion notification for harness-tracked work, or POLL_OK for genuinely external state." + _NO_POLL_TAIL
        )
    return ""


# ---- gate (gate-hooks.sh) ------------------------------------------------------------------------


def gate(ev: Event, mode: str) -> str:
    state = pathlib.Path(os.environ.get("GATE_STATE_DIR", "/tmp/claude-gate"))
    state.mkdir(parents=True, exist_ok=True)
    state = state / f"{_sid(ev)}.subset"
    if mode == "status":
        if state.is_file():
            return f"subset_pending=1 cmd={state.read_text()}"
        return "subset_pending=0"
    if mode != "pretool":
        raise Usage(f"gate-hooks: unknown mode '{mode}' (want: pretool | status)")
    tool = ev.tool
    if tool in ("Edit", "Write", "NotebookEdit"):
        if ev.text("file_path").endswith(".py"):
            state.unlink(missing_ok=True)  # a source edit invalidates every earlier local run
        return ""
    if tool != "Bash":
        return ""
    cmd = ev.command
    if "GATE_OK" in cmd:
        state.unlink(missing_ok=True)
        return ""
    if "make done" in cmd or fnmatch.fnmatchcase(cmd, "*make -C*done*"):
        if state.is_file():
            was = state.read_text()
            state.unlink(missing_ok=True)  # block ONCE - re-issuing the gate goes straight through
            raise Block(
                f"BLOCKED: the only local test run since your last edit was a `-k` SUBSET ({was or 'pytest -k ...'}). A subset selects the tests you were THINKING about; the ones a change breaks are the ones you were not - which is exactly how a session ran `-k \"kura_side or punishment\"`, went to the gate, and lost a full 3.9-minute gate cycle to a test in the SAME file it had not selected. Run the WHOLE test file(s) for the modules you touched first - `python3 -m pytest tests/test_<mod>.py -q -n auto --no-cov` - then run the gate. (CLAUDE.md, 'Before the gate, run the WHOLE affected test file'. Override: put GATE_OK in the command with a reason.)"
            )
        return ""
    if "pytest" in cmd:
        if " -k " in cmd or " -k=" in cmd:
            state.write_text(cmd[:120])
        else:
            state.unlink(missing_ok=True)  # a whole-file / whole-suite run vouches for the code
    return ""


# ---- no-branch (no-branch-hooks.sh) --------------------------------------------------------------


def no_branch(ev: Event, mode: str) -> str:
    if mode != "pretool":
        return ""
    cmd = ev.command
    if not cmd or "NO_BRANCH_OK" in cmd:
        return ""
    creates = ("git checkout -b", "git checkout -B", "git switch -c", "git switch -C", "git switch --create", "git checkout --branch")
    if not any(c in cmd for c in creates) or "/host-l7r-repo" in cmd:
        return ""
    raise Block(
        """BLOCKED (no-branch): this project does not use feature branches - not even for spec-kit.

Sessions commit on main in the repository itself; a branch buys nothing. It also broke the stop-work procedure for a whole session:
sync-with-main.sh pushed the local ref NAMED main instead of HEAD, so work committed on a branch was
rejected as non-fast-forward while every diagnostic reported it strictly ahead.

Do this instead:
  - Ordinary work: just commit on main. That is what sync-with-main.sh done expects.
  - Spec-kit: export SPECIFY_FEATURE=NNN-slug   (common.sh get_current_branch() returns it ahead of
    git, so check_feature_branch() in setup-plan.sh / setup-tasks.sh passes with no branch at all).
    Branch creation is already off - .specify/extensions.yml, before_specify, enabled: false.

If you genuinely need a branch (a throwaway bisect, recovering another session's work), put
NO_BRANCH_OK in the command with a note saying why.

(scripts/no-branch-hooks.sh; GM 2026-07-27)"""
    )


# ---- guard-file (guard-file-hooks.sh) ------------------------------------------------------------


def guard_file(ev: Event, mode: str) -> str:
    if mode != "pretool":
        return ""
    path = ev.text("file_path") or "*"
    if "GUARD_EDIT_OK" in ev.text("new_string") + ev.text("content"):
        return ""
    guarded = ("*/webapp/Makefile", "*/scripts/*-hooks.sh", "*/scripts/hooks.py", "*/.claude/settings.json")
    if not any(fnmatch.fnmatchcase(path, g) for g in guarded):
        return ""
    if fnmatch.fnmatchcase(path, "*/scripts/test-*-hooks.sh"):
        return ""  # a hook editing its own test file is how these get maintained
    raise Block(
        f"""BLOCKED: {path} is a GUARD, not ordinary source.

The guards are what stop an expensive run being started by picking a different command. Weakening
one silently is the only remaining bypass that does not announce itself, so an edit here has to be
deliberate rather than incidental.

If the edit is legitimate - and it often is, these files get maintained like any other - put
GUARD_EDIT_OK in it with a short reason. That is not a formality: it puts the intent in the diff,
where the GM reads it.

Before you do, check which of these you are actually doing:
  - fixing a guard that fires on correct work        -> legitimate, and important; say so
  - adding a new guard or a new operation            -> legitimate; say so
  - making a guard stop blocking something you want  -> that is the thing this exists to catch

(scripts/guard-file-hooks.sh; feature 127)"""
    )


# ---- readme (readme-hooks.sh) --------------------------------------------------------------------


def readme(ev: Event, mode: str) -> str:
    if mode != "pretool" or not ev.data:
        return ""
    if ev.tool in ("Write", "Edit", "NotebookEdit"):
        p = ev.text("file_path")
        hit = p if re.search(r"(^|/)README(\.[A-Za-z0-9]+)?$", p, re.I) else ""
    else:
        cmd = ev.command
        pat = r"(?:>>?\s*|sed\s+-i\b[^;|&]*?|tee\s+(?:-a\s+)?|cp\s+\S+\s+|mv\s+\S+\s+)[\w./-]*README(?:\.[A-Za-z0-9]+)?(?=\s|$)"
        m = re.search(pat, cmd, re.I) or re.search(r"README(?:\.[A-Za-z0-9]+)?['\"]\s*\)?\s*\)?\s*\.write_text", cmd, re.I)
        hit = m.group(0) if m else ""
    if not hit:
        return ""
    raise Block(
        f"""BLOCKED: writing a README ({hit}).

A README is not loaded into a session's context. A directory CLAUDE.md is - automatically, whenever
work happens in that directory. So anything you would put in a README is invisible to the next
session unless it happens to look, which is to say by luck.

Put it where it will actually be read:

  - a CLAUDE.md in the directory it governs, for a rule that must be known while working there
  - a topic doc referenced from a CLAUDE.md, when it is long enough that always loading it is waste

WHAT THIS COST, once: dev/perf-log/README.md carried "an append-only shared log must be a DIRECTORY,
because concurrent clones conflict on every push". A session read that file, quoted it, and hours
later created a single-file run-log.jsonl. Had it been a CLAUDE.md the rule would have been in
context when it mattered. It is one now.

No escape hatch here, on purpose. A README is written by a human for a human; if the GM wants one,
the GM writes it.

(scripts/readme-hooks.sh; constitution XVII, GM 2026-08-24)"""
    )


# ---- repo-safety (repo-safety-hooks.sh) ----------------------------------------------------------


def _repo_safety_verdict(cmd: str) -> str:
    if not cmd:
        return "ok"
    # heredoc bodies and quoted strings are payload, not commands (a mention is not an invocation)
    c = re.sub(r"<<-?\s*['\"]?(\w+)['\"]?\n.*?\n\s*\1\b", " <<BODY ", cmd, flags=re.S)
    c = re.sub(r"'[^']*'|\"[^\"]*\"", " QUOTED ", c)
    pos = r"(?:^|[\n;|]|&&|\|\|)\s*(?:timeout\s+\S+\s+|env\s+|[A-Za-z_][A-Za-z0-9_]*=\S*\s+)*"
    if re.search(pos + r"git\b[^\n;|&]*\bpush\b[^\n;|&]*(?:--force(?:-with-lease)?|(?<![\w-])-f(?![\w-]))", c):
        return "force-push"
    if re.search(pos + r"git\b[^\n;|&]*(?:--force(?:-with-lease)?)[^\n;|&]*\bpush\b", c):
        return "force-push"
    if "HOST_GIT_OK" not in cmd:
        host = r"/host-l7r-repo"
        writes = r"\b(?:commit|push|add|rm|mv|reset|revert|checkout|switch|restore|merge|rebase|cherry-pick|clean|stash|tag|am|apply)\b"
        if re.search(pos + rf"git\b[^\n;|&]*-C\s+{host}\S*[^\n;|&]*{writes}", c):
            return "host-git-write"
        if re.search(rf"cd\s+{host}\S*[^\n]*?\bgit\b[^\n;|&]*{writes}", c, re.S):
            return "host-git-write"
    return "ok"


def repo_safety(ev: Event, mode: str) -> str:
    if mode != "pretool":
        return ""
    verdict = _repo_safety_verdict(ev.command)
    if verdict == "force-push":
        raise Block(
            """BLOCKED: git push --force.

CLAUDE.md calls this "the one thing that overwrites other sessions' work", and that is literal. The
GM's laptop and every session push to one GitHub main. A force push does
not lose YOUR work - it loses SOMEBODY ELSE'S, silently, and the person who discovers it is not the
person who did it.

There is no legitimate force push in this workflow. What you want instead:

  scripts/sync-with-main.sh done     locked pull-then-push
  git pull origin main               if the push was rejected, MERGE and push again

If a push is being refused and merging looks wrong, that is worth raising with the GM rather than
overwriting. There is deliberately no escape hatch here: "never" stops meaning never the moment one
exists.

(scripts/repo-safety-hooks.sh; CLAUDE.md 'Working in main')"""
        )
    if verdict == "host-git-write":
        raise Block(
            """BLOCKED: a git write against /host-l7r-repo.

That is the GM's own repo, bind-mounted from their laptop. CLAUDE.md: "From inside the container,
never run `git commit` or `git push` against the mount." They do their own git there - a commit made
from here appears on their machine as work they did not do.

What IS allowed, and is not blocked:

  - EDITING files there. The Note Intake Workflow exists to append to setting/l7r.md.
  - READ-ONLY git: `git -C /host-l7r-repo log`, `diff`, `show`, `status`.

If a read-only command was misread as a write, put HOST_GIT_OK in it with a note - and say what it
false-positived on, because that is a bug in this hook.

(scripts/repo-safety-hooks.sh; CLAUDE.md "Canonical Source")"""
        )
    return ""


# ---- house-style (house-style-hooks.sh) ----------------------------------------------------------

_SOURCE_BLOCK = re.compile(r"<!--\s*SOURCE: GM NOTES.*?<!--\s*END SOURCE\s*-->", re.S | re.I)
# The forbidden spellings, quoted because this file states the rule (it is exempt below, by name).
BRIT = (
    "colour", "colours", "centre", "centres", "centred", "behaviour", "behaviours", "neighbour",
    "neighbours", "neighbourhood", "analyse", "analysed", "organise", "organised", "recognise",
    "recognised", "defence", "licence", "practise", "sceptic", "storey", "whilst", "travelled",
    "modelled", "programme", "metre", "litre", "mould", "plough", "kerb", "draught", "ageing",
    "marvellous", "jewellery", "skilful", "artefact", "demesne", "labelled", "labelling", "judgement",
    "catalogue", "honour", "honours", "grey",
    # the doubled-l family: add to it whenever you meet another member (2026-08-31)
    "cruellest", "crueller", "cruelly", "duelling", "duelled", "cancelled", "cancelling",
    "travelling", "modelling", "fuelled", "fuelling", "signalled", "signalling", "counselled",
    "counselling", "totalled", "marvelled", "equalled", "quarrelled", "levelled", "rivalled",
)


def _house_style_report(ev: Event) -> str:
    if not ev.data:
        return ""
    inp = ev.inp
    path = ev.text("file_path")
    body = ev.text("new_string") + ev.text("content")
    if not body and ev.tool == "Bash":
        cmd = ev.command
        body = "\n".join(re.findall(r"<<-?\s*['\"]?\w+['\"]?\n(.*?)\n\s*\w+\b", cmd, re.S))
        path = path or " ".join(re.findall(r"[\w./-]+\.(?:md|py|sh|toml|json)", cmd))
    if not body:
        return ""
    # local container paths in setting content (feature 229); for a heredoc only a REDIRECT target counts
    targets = path
    if ev.tool == "Bash":
        cmd = inp.get("command", "") or ""
        targets = " ".join(re.findall(r"(?:>>?|\btee\s+(?:-a\s+)?)\s*['\"]?([^\s'\";&|]+)", cmd))
    if re.search(r"/host-l7r-repo/|/(?:gm-assistant|\.clones/[^/\s]+)/(?:setting|campaigns|cosmology|hooks|notes)/", targets):
        prose = _SOURCE_BLOCK.sub(" ", body)
        found = sorted(set(re.findall(r"(?<![\w.-])/(?:host-l7r-repo|gm-assistant|workspace)/[\w./#-]*", prose)))
        if found:
            return "PATHS " + " | ".join(found[:4])
    # the GM's own writing, and the files that must quote the rule
    if "/host-l7r-repo" in path or path.endswith("l7r.md") or "gm-request.md" in path:
        return ""
    if re.search(r"(^|/)(CLAUDE\.md|constitution\.md|l7r-style\.md|house-style-hooks\.sh|test-house-style-hooks\.sh|test_hooks_cases\.py|hooks\.py)$", path):
        return ""
    body = _SOURCE_BLOCK.sub(" ", body)
    hits = []
    if "\u2014" in body:
        hits.append("em-dash (U+2014)")
    if "\u2013" in body:
        hits.append("en-dash (U+2013)")
    for w in BRIT:  # the four regular suffixes close the class (catalogued, colours, moulded, kerbs)
        if re.search(rf"\b{w}(?:s|d|ed|ing)?\b", body, re.I):
            hits.append(w)
    return " | ".join(hits[:6])


def house_style(ev: Event, mode: str) -> str:
    if mode != "pretool":
        return ""
    report = _house_style_report(ev)
    if not report:
        return ""
    if report.startswith("PATHS "):
        raise Block(
            f"""BLOCKED: a local container path in setting content ({report[6:]}).

Those paths are this container's bind mounts and are broken links anywhere else. Write instead:
  /host-l7r-repo/<path>  ->  https://github.com/EliAndrewC/l7r/blob/master/<path>   (l7r's branch is master)
  /gm-assistant/<path>   ->  https://github.com/EliAndrewC/gm-assistant/blob/main/<path>
or a relative link between files in the same directory ([budgets.md](budgets.md)), with #anchor as needed.

(scripts/house-style-hooks.sh; docs/l7r-style.md "References between files")"""
        )
    raise Block(
        f"""BLOCKED: house style ({report}).

CLAUDE.md, project-wide and for everything - generated content, prose, docs, specs, tests, comments
and code identifiers alike:

  - HYPHENS ONLY. No em-dash (U+2014), no en-dash (U+2013). Use " - ".
  - AMERICAN SPELLINGS. color, center, gray, honor, judgment, catalog, labeled, behavior, neighbor,
    analyze/organize/recognize, artifact, defense, license, practice, skeptic, story, while,
    traveled, modeled, program, meter, liter, mold, plow, curb, draft, aging, marvelous, jewelry,
    skillful. And "domain", never "demesne".

NOT flagged, deliberately: the GM's own writing (a SOURCE block, l7r.md, or a direct quotation of
either), and the files that must quote the rule to state it.

If this fired on a legitimate quotation of the GM, that is a bug in this hook worth fixing rather
than working around.

(scripts/house-style-hooks.sh; CLAUDE.md "Generation Behavior")"""
    )


# ---- source-block (source-block-hooks.sh) --------------------------------------------------------


def _source_block_report(ev: Event) -> str:
    if not ev.data:
        return ""
    path = ev.text("file_path")
    old = ev.text("old_string")
    new = ev.text("content")
    if "SOURCE_EDIT_OK" in ev.text("new_string") + new:
        return ""
    try:
        disk = pathlib.Path(path).read_text(encoding="utf-8")
    except Exception:
        return ""
    blocks = [m.group(0) for m in _SOURCE_BLOCK.finditer(disk)]
    if not blocks:
        return ""
    name = pathlib.Path(path).name
    if old and old.strip():  # Edit: is the anchor inside a protected block?
        if any(old.strip() in b for b in blocks):
            return f"an Edit whose anchor lies inside a SOURCE block in {name}"
    if new:  # Write: does every existing block survive verbatim?
        missing = [b for b in blocks if b not in new]
        if missing:
            return f"a Write that would change or drop {len(missing)} SOURCE block(s) in {name}"
    return ""


def source_block(ev: Event, mode: str) -> str:
    if mode != "pretool":
        return ""
    report = _source_block_report(ev)
    if not report:
        return ""
    raise Block(
        f"""BLOCKED: {report}

That text is the GM's own writing. Constitution V (NON-NEGOTIABLE): content between
<!-- SOURCE: GM NOTES - DO NOT MODIFY --> and <!-- END SOURCE --> must never be modified, rephrased,
summarized, reworded, or "improved". Only the GM edits it.

This includes edits that feel like housekeeping:

  - "fixing" a British spelling. Their prose is theirs; house style governs OUR text, not theirs.
  - rewrapping, re-punctuating, or tightening a sentence.
  - updating a SOURCE block to match the current l7r.md. Drift is EXPECTED - a block is a frozen
    point-in-time snapshot, not a live mirror. The canonical for any topic is always l7r.md.

If the GM has actually told you to edit it, put SOURCE_EDIT_OK in the edit with their instruction, so
the reason is in the diff.

(scripts/source-block-hooks.sh; constitution V)"""
    )


# ---- low-memory (low-memory-hooks.sh) ------------------------------------------------------------
# GUARD_EDIT_OK: new guard (GM 2026-12-22). While the marker file exists, test runs and the gate are
# refused: the containers share an 11 GB cap, and a parallel pytest took this one to 1.7 GB while the
# diagram container was being killed by memguard - after the GM had asked for no test runs. A promise
# to remember was the alternative; this is the switch. The GM deletes the marker to lift it.

LOWMEM_FLAG = "/tmp/claude-low-memory"
_CMD_POS = r"(?:^|[\n;|(]|&&|\|\|)\s*(?:timeout\s+\S+\s+|env\s+|nice\s+|[A-Za-z_][A-Za-z0-9_]*=\S*\s+)*"
_HEAVY = (
    _CMD_POS + r"(?:\S*/)?python3?(?:\.\d+)?\s+(?:-\S+\s+)*-m\s+(?:pytest|mypy)\b",
    _CMD_POS + r"(?:\S*/)?(?:pytest|mypy)\b",
    _CMD_POS + r"(?:\S*/)?make\b[^\n;|&]*\s(?:done|test|cov|types|hooks-test|skill-tests|screenshots|dom-audit|ui-verify)\b",
)


def low_memory(ev: Event, mode: str) -> str:
    if mode != "pretool":
        return ""
    flag = pathlib.Path(os.environ.get("LOWMEM_FLAG", LOWMEM_FLAG))
    cmd = ev.command
    if not cmd or not flag.exists() or "LOWMEM_OK" in cmd:
        return ""
    # heredoc bodies and quoted strings are payload: a commit message naming pytest runs nothing
    c = re.sub(r"<<-?\s*['\"]?(\w+)['\"]?\n.*?\n\s*\1\b", " <<BODY ", cmd, flags=re.S)
    c = re.sub(r"'[^']*'|\"[^\"]*\"", " QUOTED ", c)
    if not any(re.search(p, c) for p in _HEAVY):
        return ""
    raise Block(
        f"""BLOCKED (low-memory): the GM has asked for no test runs while the containers are short of memory.

{flag} exists, which is the GM's switch for "do not run tests, the gate, mypy or screenshots in this
container right now" (the containers share an 11 GB cap; a parallel pytest here once took 1.7 GB while
another container's work was being killed). Research filing and intake need none of it.

Use the light checks instead: read the files you changed, and `python3 -m l7r.money check` from
webapp/ (one small process). Say in your report what you did not run, so it can run once the switch
is lifted.

The GM lifts it with `rm {flag}`. A session never removes it. For a run the GM asked for by name, put
LOWMEM_OK in the command with their words.

(scripts/low-memory-hooks.sh; GM 2026-12-22)"""
    )


# ---- dispatch ------------------------------------------------------------------------------------

Guard = Callable[[Event, str], str]

# name -> (function, the tools it saw when each was its own settings.json entry, by event)
GUARDS: dict[str, tuple[Guard, dict[str, tuple[str, ...]]]] = {
    "batching": (batching, {"pretool": ("Read", "Grep", "Glob", "Bash"), "posttool": ("Read", "Grep", "Glob", "Bash")}),
    "no-poll": (no_poll, {"pretool": ("Bash",)}),
    "gate": (gate, {"pretool": ("Bash", "Edit", "Write", "NotebookEdit")}),
    "no-branch": (no_branch, {"pretool": ("Bash",)}),
    "guard-file": (guard_file, {"pretool": ("Edit", "Write", "NotebookEdit")}),
    "readme": (readme, {"pretool": ("Bash", "Edit", "Write", "NotebookEdit")}),
    "repo-safety": (repo_safety, {"pretool": ("Bash",)}),
    "house-style": (house_style, {"pretool": ("Edit", "Write", "NotebookEdit")}),
    "source-block": (source_block, {"pretool": ("Edit", "Write", "NotebookEdit")}),
    "low-memory": (low_memory, {"pretool": ("Bash",)}),  # GUARD_EDIT_OK: new guard, GM 2026-12-22
}


def run(raw: str, mode: str, only: str | None = None) -> tuple[int, str, str]:
    """(exit code, stdout, stderr) for one hook invocation."""
    ev = parse(raw)
    blocks: list[str] = []
    crashes: list[str] = []
    out: list[str] = []
    names = [only] if only else list(GUARDS)
    for name in names:
        fn, tools = GUARDS[name]
        if not only and ev.tool not in tools.get(mode, ()):
            continue
        try:
            text = fn(ev, mode)
            if text:
                out.append(text)
        except Block as b:
            blocks.append(str(b))
        except Usage as u:
            crashes.append(str(u))
        except Exception as exc:  # a broken guard is reported, never silently off
            crashes.append(f"hooks.py: the {name} guard crashed ({type(exc).__name__}: {exc}) - it did not check this call; fix scripts/hooks.py")
    err = "\n\n".join(blocks + crashes)
    stdout = "\n".join(out) + ("\n" if out else "")
    if blocks:
        return 2, stdout, err + "\n"
    if crashes:
        return 1, stdout, err + "\n"
    return 0, stdout, ""


def main(argv: list[str]) -> int:
    only = None
    if len(argv) >= 2 and argv[0] == "--only":
        only, argv = argv[1], argv[2:]
        if only not in GUARDS:
            sys.stderr.write(f"hooks.py: no guard named '{only}' (have: {', '.join(GUARDS)})\n")
            return 1
    mode = argv[0] if argv else ""
    if not only and mode not in ("pretool", "posttool"):
        sys.stderr.write("usage: hooks.py pretool | posttool | --only <guard> <mode>\n")
        return 1
    try:
        raw = sys.stdin.read()
    except Exception:
        raw = ""
    code, out, err = run(raw, mode, only)
    sys.stdout.write(out)
    sys.stderr.write(err)
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
