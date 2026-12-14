"""Feature 233: prices by place and the `carry` command (spec 233)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from l7r.money import carry, ledger
from l7r.money.__main__ import main

ROWS = ledger.load()
PLACES, ROUTES = ledger.load_places()


def _carry(words: str, origin: str, dest: str, **kw: Any) -> carry.Answer:
    return carry.carry(ROWS, PLACES, ROUTES, words.split(), origin, dest, **kw)


# --- tariffs (User Story 3, SC-003) ---


@pytest.mark.parametrize(
    ('name', 'rate'),
    [('typical', 0.15), ('full', 0.20), ('floor', 0.10), ('imperial', 0.05), ('transit', 0.0)],
)
def test_named_arrangements(name: str, rate: float) -> None:
    assert carry.tariff(name).rate == pytest.approx(rate)


def test_the_gms_three_cases() -> None:
    """Yasuki goods at the maximum, a favored house at the floor, Phoenix iron at 5%."""
    assert carry.tariff('full').rate == pytest.approx(0.20)
    assert carry.tariff('floor').rate == pytest.approx(0.10)
    assert carry.tariff('typical', family=0, clan=0, local=0).rate == pytest.approx(0.05)


def test_negotiated_layers_part_way_down() -> None:
    t = carry.tariff('typical', family=1, clan=1, local=3)
    assert t.rate == pytest.approx(0.10)
    assert 'never negotiated away' in t.why


@pytest.mark.parametrize(('kw'), [{'family': 3}, {'clan': 4}, {'local': 11}, {'local': -1}])
def test_layers_are_bounded(kw: dict[str, float]) -> None:
    with pytest.raises(carry.CarryError, match='layer runs from 0'):
        carry.tariff('typical', **kw)


def test_transit_takes_no_layers_and_unknown_names_fail() -> None:
    with pytest.raises(carry.CarryError, match='in transit'):
        carry.tariff('transit', local=5)
    with pytest.raises(carry.CarryError, match='tariff must be'):
        carry.tariff('bribe')


def test_tariff_is_a_share_of_the_sale_and_charged_once() -> None:
    a = _carry('fox white bale', 'Fox', 'Ryoko Owari', margin=(1.0, 1.0))
    landed = a.landed
    assert a.price[0] * (1 - 0.15) == pytest.approx(landed[0])
    assert a.duty[0] == pytest.approx(a.price[0] * 0.15)
    free = _carry(
        'fox white bale', 'Fox', 'Ryoko Owari', margin=(1.0, 1.0), duty=carry.tariff('transit')
    )
    assert free.price == pytest.approx(free.landed)


# --- the charcoal rows (FR-012, SC-005) ---


def test_reproduces_the_ryoko_owari_bale() -> None:
    far = next(r for r in ROWS if r.id == 'charcoal-white-far-bale')
    a = _carry('fox white bale', 'Fox', 'Ryoko Owari')
    assert (a.km, a.mode, a.km_given) == (805, 'land', False)
    assert far.low - 5 <= a.price[0]
    assert a.price[1] <= far.high + 5


def test_neighboring_clan_bale_within_a_tenth_of_its_row() -> None:
    """Recorded difference (spec 233 FR-012): the row's 60-110 sen is also anchored on Kumano's
    4-6x black; the cost model alone at 20-60 ri and 1.3x gives ~58-120."""
    row = next(r for r in ROWS if r.id == 'charcoal-white-regional-bale')
    near = _carry(
        'fox white bale', 'Fox', 'Kyuden Kakita', km=20 * carry.KM_PER_RI, margin=(1.3, 1.3)
    )
    far = _carry(
        'fox white bale', 'Fox', 'Kyuden Kakita', km=60 * carry.KM_PER_RI, margin=(1.3, 1.3)
    )
    assert near.price[0] == pytest.approx(row.low, rel=0.1)
    assert far.price[1] == pytest.approx(row.high, rel=0.1)
    assert near.km_given


# --- the answer (User Story 1, FR-004 to FR-010) ---


def test_tea_sentence_names_every_basis() -> None:
    a = _carry('tea', 'Sparrow lands', 'Kyuden Kakita', km=200)
    text = '\n'.join(carry.lines(a))
    assert a.row.id == 'tea-sparrow'
    assert '[distance supplied by the asker]' in text
    assert 'freight overland' in text
    assert "the default: give --margin, or replace row 'margin-long-haul'" in text
    assert 'what history measured' in text
    assert '1.72x to 2.75x' in text
    assert text.splitlines()[-1].startswith('In short: tea at Sparrow lands')
    assert 'about about' not in text
    label, weakest = a.weakest
    assert label == 'extrapolated'
    assert "the merchant's margin" in weakest


def test_given_margin_and_no_spread() -> None:
    a = _carry('fox white bale', 'Fox', 'Ryoko Owari', margin=(1.2, 1.2))
    text = '\n'.join(carry.lines(a))
    assert 'given by the asker' in text
    assert 'no researched spread' in text
    assert a.weakest[0] == 'extrapolated'


def test_destination_row_is_shown_beside_the_derived_price() -> None:
    a = _carry('raw silk', 'Maebashi', 'Kyoto', margin=(1.0, 1.0), duty=carry.tariff('transit'))
    text = '\n'.join(carry.lines(a))
    assert a.weakest[0] == 'extrapolated'
    assert 'recorded at Kyoto' in text
    assert '; source row]' in text
    assert a.ratio[0] == pytest.approx(1.0, abs=0.01)


def test_sea_route_uses_the_sea_rate() -> None:
    a = _carry('sugar', 'Taiwan', 'Yokohama')
    assert (a.mode, a.freight_row.id) == ('sea', 'freight-sea')
    assert a.freight[0] == pytest.approx(5 * 1 / 100 * 2350 / 100)


@pytest.mark.parametrize(
    ('args', 'kw', 'message'),
    [
        (('tea', 'Atlantis', 'Kyoto'), {}, "no place 'Atlantis'; known places:"),
        (('tea', 'Kyoto', 'kyoto'), {}, 'the same place'),
        (('tea', 'Kyoto', 'Osaka'), {}, "no ledger row for 'tea' at Kyoto.*rows found at"),
        (('tea', 'Sparrow', 'Kyuden Kakita'), {}, 'no recorded distance'),
        (('tea', 'Sparrow', 'Kyuden Kakita'), {'km': 5, 'mode': 'air'}, 'mode must be one of'),
        (('nothing', 'Kyoto', 'Osaka'), {}, 'no ledger row'),
    ],
)
def test_errors_say_how_to_fix(
    args: tuple[str, str, str], kw: dict[str, Any], message: str
) -> None:
    with pytest.raises(carry.CarryError, match=message):
        _carry(*args, **kw)


def test_missing_rows_name_the_fix() -> None:
    kgless = [
        ledger.Row('tea', 10, 20, 'kg', 'estimated', 'lead:x', tags=('tea',), id='t', place='Kyoto')
    ]
    with pytest.raises(carry.CarryError, match='has no "kg"'):
        carry.carry(kgless, PLACES, ROUTES, ['tea'], 'Kyoto', 'Osaka', km=10)
    yardstick = [ledger.Row('tea', 10, 20, 'kg', 'comparative', 'lead:x', place='Kyoto', kg=1)]
    with pytest.raises(carry.CarryError, match='yardstick'):
        carry.carry(yardstick, PLACES, ROUTES, ['tea'], 'Kyoto', 'Osaka', km=10)
    bare = [ledger.Row('tea', 10, 20, 'kg', 'estimated', 'lead:x', place='Kyoto', kg=1)]
    with pytest.raises(carry.CarryError, match='no freight-land row'):
        carry.carry(bare, PLACES, ROUTES, ['tea'], 'Kyoto', 'Osaka', km=10)
    freight = ledger.Row('f', 5, 5, '100 kg per 100 km', 'estimated', 'lead:x', id='freight-land')
    with pytest.raises(carry.CarryError, match='no margin-long-haul row'):
        carry.carry([*bare, freight], PLACES, ROUTES, ['tea'], 'Kyoto', 'Osaka', km=10)
    zero = [ledger.Row('tea', 0, 0, 'kg', 'estimated', 'lead:x', place='Kyoto', kg=1), freight]
    a = carry.carry(zero, PLACES, ROUTES, ['tea'], 'Kyoto', 'Osaka', km=10, margin=(1.0, 1.0))
    assert a.ratio == (0.0, 0.0)


@pytest.mark.parametrize(('text', 'want'), [('1.3', (1.3, 1.3)), ('1.3-1.5', (1.3, 1.5))])
def test_parse_margin(text: str, want: tuple[float, float]) -> None:
    assert carry.parse_margin(text) == want


@pytest.mark.parametrize('text', ['lots', '0.9', '1.5-1.3', '1-2-3'])
def test_parse_margin_refuses(text: str) -> None:
    with pytest.raises(carry.CarryError):
        carry.parse_margin(text)


# --- the command line ---


def test_cli_carry(capsys: pytest.CaptureFixture[str]) -> None:
    main(
        [
            'carry',
            'tea',
            '--from',
            'Sparrow',
            '--to',
            'Kyuden Kakita',
            '--ri',
            '50',
            '--tariff',
            'full',
        ]
    )
    out = capsys.readouterr().out
    assert '20% of the sale' in out
    assert '(~50 ri)' in out


def test_cli_carry_layers_and_margin(capsys: pytest.CaptureFixture[str]) -> None:
    main(
        ['carry', 'tea', '--from', 'Sparrow', '--to', 'Kyuden Kakita', '--km', '100']
        + ['--family', '0', '--clan', '0', '--local', '0', '--margin', '1.1']
    )
    assert '5% of the sale' in capsys.readouterr().out


def test_cli_carry_error_exits_with_the_fix() -> None:
    with pytest.raises(SystemExit, match='no recorded distance'):
        main(['carry', 'tea', '--from', 'Sparrow', '--to', 'Kyuden Kakita'])


# --- the rows (User Story 2, FR-001 to FR-003, FR-013, SC-002) ---


def test_price_shows_place_and_non_sen_units(capsys: pytest.CaptureFixture[str]) -> None:
    main(['price', 'raw', 'silk'])
    out = capsys.readouterr().out
    assert 'raw silk at Kyoto, 1818-1836 (at Kyoto):' in out
    assert '1.01 to 1.43 times per city over producer' in out


def _write(tmp_path: Path, row: dict[str, object]) -> Path:
    path = tmp_path / 'ledger.jsonl'
    path.write_text(json.dumps(row) + '\n')
    return path


BASE = {'item': 'x', 'low': 1, 'high': 2, 'per': 'item', 'label': 'estimated', 'source': 'lead:xyz'}


@pytest.mark.parametrize(
    ('extra', 'message'),
    [
        ({'place': 'Atlantis'}, "place 'Atlantis' is not in data/places.json: use one of"),
        ({'unit': 'furlongs'}, 'unit must be one of'),
        ({'low': 1.5}, 'whole sen'),
        ({'unit': 'ratio', 'low': True}, 'numbers of ratio'),
        ({'kg': 0}, 'kg must be a positive weight'),
    ],
)
def test_bad_rows_are_refused(tmp_path: Path, extra: dict[str, object], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        ledger.load(_write(tmp_path, {**BASE, **extra}))


def test_good_place_and_decimal_ratio_load(tmp_path: Path) -> None:
    (row,) = ledger.load(
        _write(tmp_path, {**BASE, 'place': 'Kyoto', 'unit': 'ratio', 'low': 1.1, 'kg': 2})
    )
    assert (row.place, row.unit, row.low, row.kg) == ('Kyoto', 'ratio', 1.1, 2)


def test_ship_rows_pass_check() -> None:
    ships = [r for r in ROWS if 'ship' in r.tags]
    assert {r.unit for r in ships} >= {'count', 'years', 'sen', 'percent'}


def _places(tmp_path: Path, data: object) -> Path:
    path = tmp_path / 'places.json'
    path.write_text(json.dumps(data))
    return path


@pytest.mark.parametrize(
    ('data', 'message'),
    [
        ({'places': [{'name': 'a', 'kind': 'rokugan'}], 'routes': []}, 'needs name, kind, source'),
        (
            {'places': [{'name': 'a', 'kind': 'x', 'source': 'canon:y'}], 'routes': []},
            'kind must be',
        ),
        (
            {'places': [{'name': 'a', 'kind': 'history', 'source': 'lead:y'}], 'routes': []},
            'source must be',
        ),
        (
            {
                'places': [{'name': 'a', 'kind': 'history', 'source': 'canon:y'}],
                'routes': [{'from': 'a', 'to': 'b', 'mode': 'land', 'km': 1, 'source': 'canon:y'}],
            },
            'unknown place',
        ),
        (
            {
                'places': [{'name': 'a', 'kind': 'history', 'source': 'canon:y'}],
                'routes': [{'from': 'a', 'to': 'a', 'mode': 'air', 'km': 1, 'source': 'canon:y'}],
            },
            'a route needs',
        ),
    ],
)
def test_bad_places_are_refused(tmp_path: Path, data: object, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        ledger.load_places(_places(tmp_path, data))


def test_every_rokugani_place_cites_canon_and_every_historical_one_research() -> None:
    for p in PLACES:
        prefix = 'canon:setting/l7r.md' if p.kind == 'rokugan' else ledger.DIAGRAM
        assert p.source.startswith(prefix), p.name
