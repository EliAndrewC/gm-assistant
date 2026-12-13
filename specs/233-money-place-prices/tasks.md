# Tasks: feature 233

- [x] T01 Baseline: in a detached worktree at the pre-233 commit, record `check` and `price` output for every tag.
- [x] T02 `ledger.py`: optional `place`, `unit`, `kg`; non-sen units may be decimal; `places.json` loader and the
      unknown-place check (FR-001, FR-002, FR-013).
- [x] T03 `price` shows a row's place and prints a non-sen row in its unit with no dollar readings (FR-003);
      `prices.py` keeps non-sen rows off the sheets.
- [x] T04 `carry.py` and the `carry` command: origin, freight, tariff layers, margin, ratio, labels, researched spread
      beside the derived one, destination row beside the derived price, missing-input messages (FR-004 to FR-010).
- [x] T05 Take in diagram#24: places, freight, margin, spread, both-end historical rows, ship rows, the Sparrow tea row,
      one consistency rule (freight-land >= freight-river; tea-sparrow has none: nothing in the ledger bounds it); `research.md`
      table; `questions.md` "Trade" and the charcoal comparison under "Fuel".
- [x] T06 Tests (SC-002 measured, not a test: every `price` line for the 92 tags against the pre-233 worktree;
      7 lines differ, all the near-kiln Fox white bale gaining "(at Fox lands)", plus the new rows): `tests/test_money_carry.py` (tariff cases SC-003, charcoal FR-012/SC-005, SC-002 against the
      baseline, missing inputs, unknown place).
- [x] T07 Docs: `SKILL.md` one line plus index entry; `trade.md` topic file ("Load this file when:"); the package
      `CLAUDE.md`; spec status lines.
- [x] T08 Gate, push, close diagram#24 with the verification note.
