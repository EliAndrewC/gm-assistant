# Plan: feature 233 - prices by place, and what carrying a good costs

Worked 2026-12-13 at the GM's word ("yes option 2 please": take in diagram#24, then build this feature), after
diagram#24 answered (0339-0345, 0352-0358, feature 454). Command line only (spec assumption).

## Data (FR-001, FR-002, FR-013)

- **Ledger rows gain three optional fields** (`ledger.py`; a row without them loads and prints exactly as before,
  SC-002):
  - `place`: a name in `data/places.json`. `check` refuses an unknown one, naming the row and listing the known
    places.
  - `unit`: what `low`/`high` count, default `sen`. Other units: `ratio`, `percent`, `count`, `days`, `years`. A
    non-sen row may hold decimals, gets no coins or dollar readings in `price`, and stays off the price sheets
    (`prices.py`). This is the room FR-013 asks for: ship burthen, crew, working life, voyages a year.
  - `kg`: the weight of what `per` buys, so freight (priced per 100 kg per 100 km) can scale to a row's unit.
- **`data/places.json`**: one entry a place, `{"name", "kind": "rokugan"|"history", "source", "aliases"?}`. Rokugani
  places carry a `canon:` source (`setting/l7r.md`); historical ones the diagram question that names them. Plus
  `routes`: `{"from", "to", "mode", "km", "source"}` for the few distances the skill has (Fox kilns to Ryoko Owari,
  ~205 ri overland, from the charcoal recipe). Any other distance comes from the asker and is printed as supplied.

## The command (FR-004 to FR-010)

`python3 -m l7r.money carry <good words> --from A --to B [--km N | --ri N] [--mode land|river|sea]
[--tariff typical|full|floor|imperial|transit] [--family P --clan P --local P] [--margin LOW-HIGH]` (`carry.py`).

- **Origin price**: the rows matching the words at place A (synthesis rows first). None: an error naming what to
  add.
- **Freight**: the synthesis row `freight-<mode>` (100 kg per 100 km) x the row's `kg` x distance. A row with no `kg`
  is an error that says to add one.
- **Tariff, once, at the city of sale** (canon, `l7r.md` "Ministry of Revenue", read 2026-12-13): 2% Family + 3%
  Clan + 5% Imperial + the local daimyo's 0-10%. `typical` 15% (the default, and said so), `full` 20%, `floor` 10%
  (local 0), `imperial` 5% (Family and Clan negotiated to zero, local 0), `transit` nothing. `--family/--clan/--local`
  set the layers by hand; the Imperial 5% cannot be lowered. The canon charges a share of the declared SALES value,
  so the sale price P solves P (1 - t) = landed cost x margin.
- **Margin**: `--margin`, else the synthesis row `margin-long-haul` (estimated, from the charcoal recipe's 1.3-1.5x)
  is used and named, with the row that would replace it.
- **Output**: each part with its row, label and source; the price at both ends; the ratio; the overall label, no
  stronger than the weakest input (deviation and comparative never stand behind a derived answer; order historical >
  extrapolated > estimated). Where the destination has its own row it is printed beside the derived one with the gap.
  Where a researched spread row (`unit: ratio`, tagged `spread` and the good's tag) exists, it is printed beside the
  derived ratio (FR-009).

## The research (User Story 4, diagram#24)

Synthesis rows for freight by sea, river and land (one basis: grams of silver at the Japanese eras' ~9 sen a gram,
cross-checked against Hagi's freight as a share of the rice carried); the margin row; spread rows (silk 1.01-1.43,
iron 1.14-1.15, tea 1.72-2.75, sugar 1.44-1.77, safflower 0.92-1.33, rice 1.1-1.25); historical price rows at both
ends with their places (raw silk Maebashi/Kyoto, iron Harima/Osaka, sugar Taiwan/Osaka, tea Wuyi/Canton); the coastal
ship rows; and one Rokugani producer row where canon names the producer (Sparrow tea), carried over from Wuyi. Ratios,
percents and counts take their unit. E0220-E0238 findings are recorded already (commit 8bf743d4 plus the E0225
correction).

## FR-012 (charcoal)

`test_carry_reproduces_the_charcoal_far_rows`: Fox white at the kiln to Ryoko Owari by land, 205 ri, typical tariff,
margin 1.3-1.5, lands inside `charcoal-white-far-bale`'s 100-210 sen. The neighboring-clan rows likewise at 20-60 ri
with margin 1.3.

## What history says about the model (for the GM, not changed here)

Japan's measured gaps (1.0-1.4 city over producer, freight inside) are smaller than the model's typical result for a
long haul (one 15% tariff and a 1.3-1.5x margin alone make ~1.5-1.75x before freight). China's tea (1.7-2.75) is
larger, from interest and duty. The command prints both; whether Rokugan's merchants keep less (closer to Japan's 1-3%
commissions) is the GM's call. Nothing in canon or the charcoal rows is retuned.

## Constitution check

- XIII (no regressions): baseline of `check` and `price` output taken in a detached worktree at the pre-233 commit;
  SC-002 compares against it.
- XIV: the stale spec lines (status, "276 rows", the negotiated-layer rule "not yet in canon" - it is now, l7r.md line
  ~877) are corrected.
- XVI: the spec was reviewed FAITHFUL (round 2); any exception goes to `spec-fidelity`.
- Testing: `tests/test_money_carry.py`, 100% coverage of `carry.py`; the gate.
