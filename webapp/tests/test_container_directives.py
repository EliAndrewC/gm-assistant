"""The root CLAUDE.md keeps the three directives the container launcher builds the container from.

Why: `launch-container` (/host-scripts/launch-container.sh, `read_directive`) greps the root
CLAUDE.md for `<!-- container-ports: ... -->`, `<!-- container-mounts: ... -->` and
`<!-- container-setup: ... -->`. They look like clutter, and the 2026-10-17 trim of CLAUDE.md
(e09b3ffd) deleted all three. Nothing failed until the container was next rebuilt: it came up
with no `/host-l7r-repo` mount, no published ports and no pip packages, and the GM's `repl` died
on 2026-11-30 at `begin_conversation` with `FileNotFoundError: /host-l7r-repo/rules/02-skills.md`.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLAUDE_MD = ROOT / 'CLAUDE.md'

#: Exactly what belongs near the top of CLAUDE.md; printed in full when one is missing.
EXPECTED = (
    '<!-- container-ports: 8080:8080 8091:8090 -->\n'
    '<!-- container-mounts: ..:/host-l7r-repo -->\n'
    '<!-- container-setup: container-scripts/setup-dev-env.sh -->'
)
FIX = (
    '\n\nThe container launcher reads these HTML comments from the root CLAUDE.md; without them a '
    'rebuilt container has no /host-l7r-repo mount, no ports and no packages. Put these lines '
    f'back under the title of CLAUDE.md:\n\n{EXPECTED}\n'
)


def directive(key: str) -> list[str]:
    """Tokens of the FIRST `<!-- key: ... -->` line, as the launcher's `read_directive` reads it."""
    for line in CLAUDE_MD.read_text(encoding='utf-8').splitlines():
        if f'<!-- {key}:' in line:
            body = line.split(f'<!-- {key}:', 1)[1].split('-->', 1)[0]
            return body.split()
    return []


def test_l7r_repo_is_mounted() -> None:
    assert '..:/host-l7r-repo' in directive('container-mounts'), 'no l7r repo mount' + FIX


def test_webapp_ports_are_published() -> None:
    ports = directive('container-ports')
    assert '8080:8080' in ports, f'container-ports is {ports}' + FIX
    assert '8091:8090' in ports, f'container-ports is {ports}' + FIX


def test_setup_script_is_declared_and_exists() -> None:
    setup = directive('container-setup')
    assert setup == ['container-scripts/setup-dev-env.sh'], f'container-setup is {setup}' + FIX
    assert (ROOT / setup[0]).is_file(), f'{setup[0]} is declared but missing'


def test_directives_sit_before_any_prose_mention() -> None:
    # read_directive takes the first match, so a quoted example earlier in the file would win.
    text = CLAUDE_MD.read_text(encoding='utf-8')
    first = re.search(r'<!-- container-', text)
    assert first, 'no container directives' + FIX
    assert first.start() < text.index('\n## '), 'directives belong under the title' + FIX
