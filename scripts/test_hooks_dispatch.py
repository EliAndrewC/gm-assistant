#!/usr/bin/env python3
"""Tests for the dispatch in scripts/hooks.py: one process running every project guard.

Each guard's own behavior is pinned by its `test-<name>-hooks.sh` suite through the wrapper. What
those suites cannot see is the dispatch: which guards a tool call reaches, that several blocks are
reported together, and that a crashing guard is named and does not silence the others.
Run: python3 scripts/test_hooks_dispatch.py   (exit 0 = all green; `make hooks-test` runs it)
"""

from __future__ import annotations

import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("hooks", HERE / "hooks.py")
assert spec and spec.loader
hooks = importlib.util.module_from_spec(spec)
sys.modules["hooks"] = hooks  # dataclasses looks the module up while the class is built
spec.loader.exec_module(hooks)

FAILED = 0


def check(label: str, cond: bool, detail: str = "") -> None:
    global FAILED
    print(f"  {'ok    ' if cond else 'FAIL  '} {label}" + ("" if cond else f"\n        {detail}"))
    FAILED += 0 if cond else 1


def ev(tool: str, **inp: str) -> str:
    return json.dumps({"session_id": "dispatch-test", "tool_name": tool, "tool_input": inp})


def main() -> int:
    with tempfile.TemporaryDirectory() as td:
        os.environ["BATCH_STATE_DIR"] = td + "/b"
        os.environ["GATE_STATE_DIR"] = td + "/g"

        code, _, err = hooks.run(ev("Bash", command="git status"), "pretool")
        check("an ordinary Bash call passes", code == 0, err)
        code, _, err = hooks.run(ev("Read", file_path="/x/README.md"), "pretool")
        check("a Read reaches only the guards wired for Read (readme is not)", code == 0, err)
        code, _, err = hooks.run(ev("Write", file_path="/x/README.md", content="hi"), "pretool")
        check("a Write reaches the readme guard", code == 2 and "README" in err, err)
        code, _, err = hooks.run(ev("Bash", command="git checkout -b x && git push --force origin main"), "pretool")
        check("two guards blocking are reported together", code == 2 and "no-branch" in err and "push --force" in err, err)
        code, _, err = hooks.run(ev("Agent", prompt="git checkout -b x"), "pretool")
        check("a tool no guard is wired for passes untouched", code == 0, err)

        real = hooks.GUARDS["no-poll"]

        def boom(e: object, m: str) -> str:
            raise RuntimeError("kaboom")

        hooks.GUARDS["no-poll"] = (boom, real[1])
        try:
            code, _, err = hooks.run(ev("Bash", command="ls"), "pretool")
            check("a crashing guard is named, exit 1, the call proceeds", code == 1 and "no-poll guard crashed" in err and "kaboom" in err, err)
            code, _, err = hooks.run(ev("Bash", command="git checkout -b x"), "pretool")
            check("a crash does not silence another guard's block", code == 2 and "no-branch" in err and "crashed" in err, err)
        finally:
            hooks.GUARDS["no-poll"] = real

        code, _, err = hooks.run(ev("Bash", command="ls"), "posttool")
        check("posttool runs (batching) and passes", code == 0, err)

        proc = subprocess.run([sys.executable, str(HERE / "hooks.py"), "bogus"], input="{}", capture_output=True, text=True, check=False)
        check("an unknown event mode is a usage error", proc.returncode == 1 and "usage" in proc.stderr, proc.stderr)
        proc = subprocess.run([sys.executable, str(HERE / "hooks.py"), "--only", "nope", "pretool"], input="{}", capture_output=True, text=True, check=False)
        check("an unknown guard name is refused", proc.returncode == 1 and "no guard named" in proc.stderr, proc.stderr)
        proc = subprocess.run([sys.executable, str(HERE / "hooks.py"), "pretool"], input="not json", capture_output=True, text=True, check=False)
        check("garbage input passes (as every script did)", proc.returncode == 0, proc.stderr)

        # every settings.json guard entry that names a project hook script must be one the dispatcher
        # holds, so a guard cannot be left wired twice or dropped from the dispatch
        settings = json.loads((HERE.parent / ".claude" / "settings.json").read_text())
        cmds = [h["command"] for v in settings["hooks"].values() for e in v for h in e["hooks"]]
        doubled = [c for c in cmds for n in hooks.GUARDS if f"/scripts/{n}-hooks.sh" in c]
        check("settings.json wires no dispatched guard a second time", not doubled, str(doubled))
        check("settings.json runs the dispatcher for both events", sum("scripts/hooks.py pretool" in c for c in cmds) == 1 and sum("scripts/hooks.py posttool" in c for c in cmds) == 1, str(cmds))
    print(f"test_hooks_dispatch: {'all passed' if not FAILED else f'{FAILED} FAILED'}")
    return 1 if FAILED else 0


if __name__ == "__main__":
    raise SystemExit(main())
