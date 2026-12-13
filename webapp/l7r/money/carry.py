"""What a good costs carried from one place to another (feature 233, `carry`).

The model is the one the charcoal rows were built by (`questions.md`, Fuel), made reusable: the
price where the good is made, plus freight for its weight and the distance, sold at the far end
by a merchant who keeps a margin and pays the gate tariff there. The sale price P solves

    P x (1 - tariff) = (origin price + freight) x margin

because canon charges the tariff as a share of the declared SALES value, once, at the city of
sale, never in transit (`setting/l7r.md`, "The Ministry of Revenue"). The rate is built from its
layers: 2% Family + 3% Clan + 5% Imperial, which the local daimyo cannot waive, plus the local
daimyo's own 0-10%. The Family and Clan above the gate may negotiate their own layers down, as far
as zero, for a given clan's or family's goods; the Imperial 5% is never negotiated away. With no
arrangement named the typical ~15% applies, and the answer says so.

Every part names its ledger row and label, and the answer is no stronger than its weakest input
(spec 233 FR-005). Where research measured the gap between a producing place and a consuming
city for the same good (a `spread` row, unit `ratio`), it is printed beside the derived ratio, so
a gap between the model and history shows (FR-009). A missing input is an error that says which
row to add (FR-010); only the merchant's margin has a stated default, `margin-long-haul`.
"""

from __future__ import annotations

from dataclasses import dataclass

from l7r.money import coins
from l7r.money.ledger import MODES, Place, Route, Row, search

__all__ = [
    'KM_PER_RI',
    'TARIFFS',
    'Answer',
    'CarryError',
    'Tariff',
    'carry',
    'lines',
    'parse_margin',
    'resolve',
    'tariff',
]

KM_PER_RI = 3.927
MARGIN_ROW = 'margin-long-haul'
# Strength of a label for the "no stronger than its weakest input" rule; a deviation is the
# setting's own figure, as firm as research for this purpose.
_STRENGTH = {'historical': 0, 'deviation': 0, 'extrapolated': 1, 'estimated': 2}
_LABEL_WORD = {0: 'researched', 1: 'extrapolated', 2: 'estimated'}
# (Family, Clan, Imperial, local daimyo), in percent of declared sales value.
TARIFFS: dict[str, tuple[float, float, float, float]] = {
    'typical': (2, 3, 5, 5),
    'full': (2, 3, 5, 10),
    'floor': (2, 3, 5, 0),
    'imperial': (0, 0, 5, 0),
    'transit': (0, 0, 0, 0),
}
_TARIFF_WHY = {
    'typical': 'the typical effective rate, ~15% (no arrangement named)',
    'full': 'the 20% legal maximum (no preferential arrangement)',
    'floor': 'the 10% kick-up floor (the local daimyo waives their portion)',
    'imperial': 'the Imperial 5% alone (Family and Clan negotiated to zero, no local portion)',
    'transit': 'none: declared in transit, tariffs are point-of-sale',
}


class CarryError(ValueError):
    """An input the answer needs is missing or wrong; the message says how to fix it."""


@dataclass(frozen=True, slots=True)
class Tariff:
    family: float
    clan: float
    imperial: float
    local: float
    why: str

    @property
    def rate(self) -> float:
        return (self.family + self.clan + self.imperial + self.local) / 100


def tariff(
    name: str = 'typical',
    family: float | None = None,
    clan: float | None = None,
    local: float | None = None,
) -> Tariff:
    """The rate at the gate of sale: a named arrangement, with any layer set by hand."""
    if name not in TARIFFS:
        raise CarryError(f'tariff must be one of {", ".join(TARIFFS)}')
    f, c, i, lo = TARIFFS[name]
    if name == 'transit':
        if (family, clan, local) != (None, None, None):
            raise CarryError('goods in transit pay no tariff: drop --family/--clan/--local')
        return Tariff(f, c, i, lo, _TARIFF_WHY[name])
    why = _TARIFF_WHY[name]
    layers = (('family', family, 2), ('clan', clan, 3), ('local', local, 10))
    for word, value, most in layers:
        if value is not None and not 0 <= value <= most:
            raise CarryError(f'the {word} layer runs from 0 to {most}%')
    if (family, clan, local) != (None, None, None):
        f = f if family is None else family
        c = c if clan is None else clan
        lo = lo if local is None else local
        why = (
            f'{f:g}% Family + {c:g}% Clan + the Imperial 5% + {lo:g}% local '
            '(the Imperial layer is never negotiated away)'
        )
    return Tariff(f, c, i, lo, why)


def parse_margin(text: str) -> tuple[float, float]:
    """'1.3' or '1.3-1.5': what the merchant sells for over their landed cost."""
    try:
        parts = [float(p) for p in text.split('-')]
    except ValueError:
        raise CarryError(f'margin {text!r} is not a multiplier like 1.3 or 1.3-1.5') from None
    if len(parts) not in (1, 2) or not 1 <= parts[0] <= parts[-1]:
        raise CarryError(f'margin {text!r} must be 1 or more, low before high (1.3-1.5)')
    return parts[0], parts[-1]


def resolve(name: str, places: list[Place]) -> Place:
    """A place by its name or an alias, any case."""
    wanted = name.strip().lower()
    for p in places:
        if wanted in (p.name.lower(), *(a.lower() for a in p.aliases)):
            return p
    known = ', '.join(sorted(p.name for p in places))
    raise CarryError(f'no place {name!r}; known places: {known} (add one to data/places.json)')


@dataclass(frozen=True, slots=True)
class Answer:
    words: str
    origin: Place
    dest: Place
    row: Row
    dest_rows: tuple[Row, ...]
    km: float
    km_given: bool
    mode: str
    freight_row: Row
    freight: tuple[float, float]
    tariff: Tariff
    margin: tuple[float, float]
    margin_row: Row | None
    price: tuple[float, float]
    spreads: tuple[Row, ...]

    @property
    def landed(self) -> tuple[float, float]:
        return self.row.low + self.freight[0], self.row.high + self.freight[1]

    @property
    def duty(self) -> tuple[float, float]:
        return self.price[0] * self.tariff.rate, self.price[1] * self.tariff.rate

    @property
    def ratio(self) -> tuple[float, float]:
        a = self.price[0] / self.row.low if self.row.low else 0.0
        b = self.price[1] / self.row.high if self.row.high else 0.0
        return min(a, b), max(a, b)

    @property
    def weakest(self) -> tuple[str, list[str]]:
        """The answer's label, and the inputs that set it."""
        inputs = [
            (self.row.label, f'the price at {self.origin.name}'),
            (self.freight_row.label, 'freight'),
        ]
        if self.margin_row is not None:
            inputs.append((self.margin_row.label, "the merchant's margin"))
        worst = max(_STRENGTH[label] for label, _ in inputs)
        return _LABEL_WORD[worst], [what for label, what in inputs if _STRENGTH[label] == worst]


def _route(routes: list[Route], a: str, b: str) -> Route | None:
    return next((r for r in routes if {r.a, r.b} == {a, b}), None)


def carry(
    rows: list[Row],
    places: list[Place],
    routes: list[Route],
    words: list[str],
    origin: str,
    dest: str,
    *,
    km: float | None = None,
    mode: str | None = None,
    duty: Tariff | None = None,
    margin: tuple[float, float] | None = None,
) -> Answer:
    """Price the good named by `words` at `origin`, carried to `dest` and sold there."""
    a, b = resolve(origin, places), resolve(dest, places)
    if a == b:
        raise CarryError('origin and destination are the same place')
    found = [r for r in search(rows, words) if r.unit == 'sen']
    here = sorted((r for r in found if r.place == a.name), key=lambda r: not r.id)
    if not here:
        elsewhere = sorted({r.place for r in found if r.place})
        raise CarryError(
            f'no ledger row for {" ".join(words)!r} at {a.name}: add one with "place": '
            f'"{a.name}" and "kg" (the weight of what its `per` buys), or pick another origin'
            + (f'; rows found at {", ".join(elsewhere)}' if elsewhere else '')
        )
    row = here[0]
    if row.label == 'comparative':
        raise CarryError(f'{row.item!r} is a yardstick from another society, not a price to carry')
    if row.kg is None:
        raise CarryError(
            f'{row.item!r} has no "kg": add the weight of what one {row.per} is, so freight can '
            'be scaled to it'
        )
    route = _route(routes, a.name, b.name)
    km_given = km is not None
    if km is None:
        if route is None:
            raise CarryError(
                f'no recorded distance between {a.name} and {b.name}: give --km or --ri '
                '(canon gives few distances; the answer will say the distance was supplied)'
            )
        km = route.km
    if mode is None:
        mode = route.mode if route is not None else 'land'
    if mode not in MODES:
        raise CarryError(f'mode must be one of {", ".join(MODES)}')
    by_id = {r.id: r for r in rows if r.id}
    freight_row = by_id.get(f'freight-{mode}')
    if freight_row is None:
        raise CarryError(
            f'no freight-{mode} row: add a synthesis row "freight-{mode}" priced per 100 kg '
            'per 100 km'
        )
    scale = row.kg / 100 * km / 100
    freight = freight_row.low * scale, freight_row.high * scale
    duty = duty or tariff()
    margin_row = None
    if margin is None:
        margin_row = by_id.get(MARGIN_ROW)
        if margin_row is None:
            raise CarryError(f'no {MARGIN_ROW} row and no --margin: add the row or give --margin')
        margin = margin_row.low, margin_row.high
    keep = 1 - duty.rate
    price = (
        (row.low + freight[0]) * margin[0] / keep,
        (row.high + freight[1]) * margin[1] / keep,
    )
    good = row.tags[0] if row.tags else ''
    spreads = tuple(r for r in rows if r.unit == 'ratio' and 'spread' in r.tags and good in r.tags)
    dest_rows = tuple(r for r in found if r.place == b.name)
    return Answer(
        ' '.join(words),
        a,
        b,
        row,
        dest_rows,
        km,
        km_given,
        mode,
        freight_row,
        freight,
        duty,
        margin,
        margin_row,
        price,
        spreads,
    )


def _sen(low: float, high: float) -> str:
    lo, hi = round(low), round(high)
    return coins.everyday(lo) if lo == hi else f'{coins.everyday(lo)} to {coins.everyday(hi)}'


def _x(low: float, high: float) -> str:
    return f'{low:.2f}x' if f'{low:.2f}' == f'{high:.2f}' else f'{low:.2f}x to {high:.2f}x'


def lines(ans: Answer) -> list[str]:
    """The answer as the command prints it: each part with its basis, then the GM's sentence."""
    r, f = ans.row, ans.freight_row
    label, weakest = ans.weakest
    out = [
        f'{ans.words}: {ans.origin.name} -> {ans.dest.name}, {ans.km:,.0f} km '
        f'(~{ans.km / KM_PER_RI:,.0f} ri) by {ans.mode}'
        + ('  [distance supplied by the asker]' if ans.km_given else ''),
        f'  at {ans.origin.name}: {_sen(r.low, r.high)} per {r.per} ({r.kg:g} kg)  '
        f'[{r.label}{"" if r.id else "; source row"}] {r.item}',
        f'    source: {r.source}',
        f'  + freight: {_sen(*ans.freight)}  [{f.label}] {f.item}, {f.low:g}-{f.high:g} sen '
        f'x {r.kg:g} kg / 100 x {ans.km:,.0f} km / 100',
        f'    source: {f.source}',
        f'  = landed: {_sen(*ans.landed)}',
    ]
    if ans.margin_row is None:
        out.append(f"  x merchant's margin {_x(*ans.margin)}  [given by the asker]")
    else:
        m = ans.margin_row
        out.append(
            f"  x merchant's margin {_x(*ans.margin)}  [{m.label}; the default: "
            f'give --margin, or replace row {m.id!r}, to change it] {m.item}'
        )
        out.append(f'    source: {m.source}')
    out += [
        f'  tariff at the gate of {ans.dest.name}: {ans.tariff.rate:.0%} of the sale, '
        f'{_sen(*ans.duty)}: {ans.tariff.why}  [canon: setting/l7r.md "The Ministry of Revenue"]',
        f'  = price at {ans.dest.name}: {_sen(*ans.price)} per {r.per}, '
        f'{_x(*ans.ratio)} the price at {ans.origin.name}  [{label}: {", ".join(weakest)}]',
    ]
    for d in ans.dest_rows:
        out.append(
            f'  recorded at {ans.dest.name}: {_sen(d.low, d.high)} per {d.per}  [{d.label}] '
            f'{d.item} ({d.source})'
        )
    if ans.spreads:
        out.append('  what history measured for this good, city over producer:')
        for s in ans.spreads:
            out.append(f'    {_x(s.low, s.high)}  [{s.label}] {s.item}')
            out.append(f'      source: {s.source}')
    else:
        out.append('  no researched spread for this good: the ratio rests on the model alone')
    out.append(
        f'In short: {ans.words} at {ans.origin.name} {_sen(r.low, r.high)}, at {ans.dest.name} '
        f'{_sen(*ans.price)} per {r.per}, {_x(*ans.ratio)} ({label})'
        + (
            f'; history measured {", ".join(_x(s.low, s.high) for s in ans.spreads)} for the same '
            'kind of trade'
            if ans.spreads
            else ''
        )
        + '.'
    )
    return out
