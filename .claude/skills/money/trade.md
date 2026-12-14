# Prices by place: `carry`

Load this file when: asked what a good costs far from where it is made, how much dearer it is in one city than
another, what a cargo fetches at the end of a voyage, or what tariff a clan's goods pay at a gate.

```
cd /gm-assistant/webapp && python3 -m l7r.money carry tea --from Sparrow --to "Kyuden Kakita" --ri 60
cd /gm-assistant/webapp && python3 -m l7r.money carry fox white bale --from Fox --to "Ryoko Owari"
cd /gm-assistant/webapp && python3 -m l7r.money carry sugar --from Taiwan --to Yokohama --margin 1.1
```

- **The good** is named by words, as for `price`; the origin row must carry `"place"` and `"kg"` (the weight of what
  its `per` buys). No such row: the error says what to add. Rokugani producing places need canon (Sparrow tea is; most
  goods are not yet placed) or the GM's word; never invent one.
- **Places** are `webapp/l7r/money/data/places.json`: Rokugani ones cite `setting/l7r.md`, historical ones the diagram
  question. Aliases work (`Sparrow`, `Fox`). A distance comes from a recorded route or from `--km` / `--ri`, and the
  answer says when it was supplied; canon gives few distances.
- **Mode**: `--mode land|river|sea`, else the route's, else land. Each reads the synthesis row `freight-<mode>`.
- **Tariff** (canon, `l7r.md` "The Ministry of Revenue"): charged ONCE, as a share of the sale, at the city of sale.
  `--tariff typical` (15%, the default, said so), `full` (20%: no arrangement, e.g. the Crane on Yasuki goods),
  `floor` (10%: the local daimyo waives their portion), `imperial` (5%: the Family and Clan above the gate negotiated
  their layers to zero and no local portion), `transit` (nothing). `--family 0-2 --clan 0-3 --local 0-10` set layers
  by hand; the Imperial 5% never moves.
- **Margin**: `--margin 1.3` or `1.3-1.5`; else `margin-long-haul` (1.3-1.5x). The GM ruled (2026-12-13) that
  Rokugan's long-haul trade keeps China's larger margins, not Japan's 1-3% commissions: don't trim it toward Japan.
  A short local haul or a commission sale can take a smaller `--margin`.
- **Reading the answer**: every part names its row, label and source; the answer's label is its weakest input's. A
  researched spread for the same good (`spread` rows, unit `ratio`) prints beside the derived ratio, and a recorded
  price at the destination beside the derived price: when they disagree, give both.
- **Adding a spread or a both-end price**: a row with `"unit": "ratio"` and tags `[<good>, "spread"]`; a price row
  with `"place"` and `"kg"`. Ratios, percents, counts, days and years take `"unit"` and may be decimal; they never get
  dollar readings and stay off the price sheets.
