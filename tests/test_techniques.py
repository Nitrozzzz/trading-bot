"""Le catalogue des techniques (fast/techniques) : aucune règle ne lit l'avenir, chaque réglage se joue, et les
calculs faits à la main (achats en plusieurs fois, paires d'indices) donnent les trades attendus."""

import dataclasses
from functools import lru_cache

import numpy as np
import pandas as pd
import pytest

from fast import scan, traders, universe
from fast.techniques import CATALOGUE, repli

INFO = {row[0]: (universe.KINDS[row[2]], row[3], row[4], row[5]) for row in universe.UNIVERSE}
# À quel moment de sa bougie chaque tableau d'un plan est lu par traders.play()
AT_OPEN = traders.LEVELS + ("buy_open", "sell_open", "trail_long", "trail_short", "exit_long_open", "exit_short_open")
AT_CLOSE = ("buy_close", "sell_close", "exit_long", "exit_short", "last", "trail_dist")
AT_ENTRY = ("stop_long", "stop_short", "stop_dist", "target_long", "target_short", "target_dist")
SCALARS = ("target_r", "max_bars", "bailout", "reverse", "max_per_day", "min_risk")


def prices(n, seed, start=100.0, vol=0.01):
    """Des cours au hasard : ouverture, haut, bas, clôture, volume. La première ouverture vaut `start`."""
    rng = np.random.default_rng(seed)
    c = start * np.exp(np.cumsum(rng.normal(0.0, vol, n)))
    o = np.r_[start, c[:-1] * np.exp(rng.normal(0, vol / 3, n - 1))]
    h = np.maximum(o, c) * (1 + np.abs(rng.normal(0, vol / 2, n)))
    l = np.minimum(o, c) * (1 - np.abs(rng.normal(0, vol / 2, n)))
    return o, h, l, c, rng.integers(100, 1000, n).astype(float)


def stamps(epic, step, start, end):
    """Les heures d'ouverture des bougies d'un marché, comme dans nos fichiers : la séance pour un indice ou une
    action en bougies de 30 minutes, jour et nuit pour le reste et pour tout le monde à la minute (pause de 17 h à
    18 h à New York, week-end fermé, sauf la crypto)."""
    kind, zone, opens, last = INFO[epic]
    grid = pd.date_range(start, end, freq=f"{step}min", tz="UTC", inclusive="left")
    if step == 1440:
        return grid if kind == "CRYPTOCURRENCIES" else grid[grid.dayofweek < 5]
    if epic not in scan.ALL_HOURS and step != 1:
        local = grid.tz_convert(zone)
        minute = local.hour * 60 + local.minute
        lo, hi = (int(x[:2]) * 60 + int(x[3:]) for x in (opens, last))
        return grid[(local.dayofweek < 5) & (minute >= lo) & (minute < hi + 30)]
    if kind == "CRYPTOCURRENCIES":
        return grid
    local = grid.tz_convert(universe.NY)
    week, minute = local.dayofweek, local.hour * 60 + local.minute
    reopen = (17 if kind == "CURRENCIES" else 18) * 60
    closed = ((week == 4) & (minute >= 17 * 60)) | (week == 5) | ((week == 6) & (minute < reopen)) | ((minute >= 17 * 60) & (minute < reopen))
    return grid[~closed]


def market(epic, step, start, end, seed):
    kind, zone, *_ = INFO[epic]
    index = stamps(epic, step, start, end)
    daily = 0.03 if kind == "SHARES" else 0.012   # une action meneuse double en quelques mois : il faut des cours qui le font
    o, h, l, c, v = prices(len(index), seed, vol=daily * (step / 1440) ** 0.5)
    frame = pd.DataFrame({"open": o, "high": h, "low": l, "close": c, "spread": c * 0.0002, "volume": v}, index=index)
    if step == 1440:
        return traders.bars_of(frame, epic, kind, step)
    rolled = epic in scan.ALL_HOURS if step != 1 else kind in ("CURRENCIES", "COMMODITIES", "CRYPTOCURRENCIES")   # comme load_minutes
    local = index.tz_convert(universe.NY) + traders.roll(kind) if rolled else index.tz_convert(zone)
    return traders.bars_of(frame, epic, kind, step, local.tz_localize(None).normalize().to_numpy().astype("datetime64[D]").astype(np.int64))


@lru_cache(maxsize=None)
def fake(source, step=0):
    """Des marchés fabriqués, aux vraies dates et aux vraies heures, pour chaque source de cours."""
    if source == "seance":
        return {epic: traders.day_bars(b) for epic, b in fake("demi-heure").items()}
    if source == "minute" and step:
        return {epic: traders.resample(b, step) for epic, b in fake("minute").items()}
    size, start, end = {"jour": (1440, "2023-09-01", "2026-12-01"), "demi-heure": (30, "2025-12-01", "2026-12-01"),
                        "minute": (1, "2026-11-02", "2026-11-21")}[source]
    return {epic: market(epic, size, start, end, seed) for seed, epic in enumerate(INFO)}


def picked(technique, source):
    """Les marchés fabriqués sur lesquels une technique est vérifiée : ceux qu'elle nomme, sinon deux par classe."""
    feed = traders.wanted(technique, fake(source, technique.step if source == "minute" else 0))
    if technique.joint or any(name in INFO for name in technique.markets):
        return feed
    seen, out = {}, {}
    for epic, b in feed.items():
        seen[b.kind] = seen.get(b.kind, 0) + 1
        if seen[b.kind] <= 2:
            out[epic] = b
    return out


def changed(b, cut, seed):
    """Les mêmes bougies avant `cut`, d'autres cours ensuite ; seule l'ouverture de la bougie `cut` est gardée."""
    if cut >= len(b):
        return b
    vol = 3 * float(np.std(np.diff(np.log(b.c))))
    new = prices(len(b) - cut, seed, start=b.o[cut], vol=vol)
    return dataclasses.replace(b, **{k: np.r_[getattr(b, k)[:cut], x] for k, x in zip("ohlcv", new)})


def leaks(before, after, cut):
    """Les tableaux d'un plan qui ont changé avant le moment où play() les lit, alors que seuls les cours à partir de
    la bougie `cut` (son ouverture exceptée) ont changé."""
    early = any(before.get(k) is not None for k in traders.LEVELS + ("buy_open", "sell_open"))
    bad = []
    for key in sorted(set(before) | set(after)):
        x, y = before.get(key), after.get(key)
        if key in SCALARS or x is None or y is None:
            bad += [key] if x != y else []
            continue
        upto = cut + 1 if key in AT_OPEN or (key in AT_ENTRY and early) else cut
        if not np.array_equal(np.asarray(x, dtype=float)[:upto], np.asarray(y, dtype=float)[:upto], equal_nan=True):
            bad.append(key)
    return bad


def settled(book, limit):
    """Les trades d'un lot déjà fermés à la minute `limit`."""
    if book is None:
        return []
    keep = book["out"] <= limit
    return sorted(zip(*(np.round(np.asarray(book[k], dtype=float)[keep], 9).tolist() for k in ("minute", "out", "way", "price_in", "price_out", "gross"))))


@pytest.mark.parametrize("technique,source", [(t, s) for t in CATALOGUE for s in t.sources], ids=lambda x: getattr(x, "key", x))
def test_no_rule_reads_the_future(technique, source):
    feed = picked(technique, source)
    assert feed, "aucun marché fabriqué pour cette technique"
    rng = np.random.default_rng(11)
    for label, params in technique.variants.items():
        for _ in range(3):
            if technique.joint:
                clock = next(iter(feed.values())).tmin
                limit = int(clock[rng.integers(len(clock) // 2, len(clock) - 2)])
                other = {e: changed(b, int(np.searchsorted(b.tmin, limit)), 1000 + i) for i, (e, b) in enumerate(feed.items())}
                first, second = technique.build(feed, **params) or {}, technique.build(other, **params) or {}
                for epic in feed:
                    assert settled(first.get(epic), limit) == settled(second.get(epic), limit), f"{label}, {epic}"
                continue
            for epic, b in feed.items():
                cut = int(rng.integers(len(b) // 2, len(b) - 2))
                first, second = technique.build(b, **params), technique.build(changed(b, cut, 1000 + cut), **params)
                if first is None or "gross" in first:      # trades calculés à la main
                    assert second is None or "gross" in second
                    assert settled(first, int(b.tmin[cut])) == settled(second, int(b.tmin[cut])), f"{label}, {epic}"
                    continue
                unknown = set(first) - set(AT_OPEN + AT_CLOSE + AT_ENTRY + SCALARS)
                assert not unknown, f"{label} : clés que play() ne lit pas : {unknown}"
                assert not leaks(first, second, cut), f"{label}, {epic}, bougie {cut} : {leaks(first, second, cut)}"


@pytest.mark.parametrize("technique", CATALOGUE, ids=lambda t: t.key)
def test_every_setting_trades_on_made_up_prices(technique):
    for label, params in technique.variants.items():
        total = 0
        for source in technique.sources:
            for book in traders.books_of(technique, picked(technique, source), params).values():
                assert np.isfinite(book["gross"]).all() and (book["cost"] >= 0).all() and (book["out"] >= book["minute"]).all()
                total += len(book["minute"])
        assert total, f"{technique.key} / {label} : aucun trade"


def test_the_check_catches_a_rule_that_reads_the_bar_it_trades_in():
    b = fake("jour")["US500"]
    cheat = lambda bars: {"buy_open": bars.c > bars.o, "max_bars": 1}      # connaît la clôture dès l'ouverture
    honest = lambda bars: {"buy_close": bars.c > bars.o, "max_bars": 1}
    cut = 600
    assert leaks(cheat(b), cheat(changed(b, cut, 1)), cut) == ["buy_open"]
    assert not leaks(honest(b), honest(changed(b, cut, 1)), cut)


# --- La famille « repli » ------------------------------------------------------------

def bars(rows, epic="X", start="2025-03-03"):
    index = pd.date_range(start, periods=len(rows), freq="1D", tz="UTC")
    frame = pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=index, dtype=float).assign(spread=0.0)
    return traders.bars_of(frame, epic, "INDICES", 1440)


def test_scale_in_weighs_each_buy_and_sells_everything_together():
    b = bars([(100, 101, 99, 100), (100, 100, 95, 96), (96, 97, 90, 92), (92, 99, 92, 98), (98, 99, 97, 98)])
    start, leave = np.array([1, 0, 0, 0, 0], bool), np.array([0, 0, 0, 1, 0], bool)
    book = repli.scale_in(b, start, lambda j, last: b.c[j] < last, leave, (0.1, 0.2, 0.3, 0.4))
    assert list(book["entry"]) == [0, 1, 2] and list(book["exit"]) == [3, 3, 3]
    assert np.allclose(book["gross"], [0.1 * (98 / 100 - 1), 0.2 * (98 / 96 - 1), 0.3 * (98 / 92 - 1)])
    assert np.allclose(book["steps"], [0.3, 0.4, 0.3])
    still = repli.scale_in(b, start, lambda j, last: False, np.zeros(5, bool), (1.0,))   # jamais fermée : comptée au dernier cours
    assert list(still["entry"]) == [0] and list(still["exit"]) == [4] and np.allclose(still["gross"], 98 / 100 - 1)
    # garde-fous maison : deux jours au plus, puis une perte arrêtée à 1,5 % de la mise pleine (jugée à la clôture)
    short = repli.scale_in(b, start, lambda j, last: b.c[j] < last, leave, (0.1, 0.2, 0.3, 0.4), days=2)
    assert list(short["entry"]) == [0, 1] and list(short["exit"]) == [2, 2]
    cut = repli.scale_in(b, start, lambda j, last: b.c[j] < last, leave, (0.1, 0.2, 0.3, 0.4), loss=0.015)
    assert list(cut["entry"]) == [0, 1] and list(cut["exit"]) == [2, 2]   # 0,1 x -8 % + 0,2 x -4,2 % = -1,6 % à la troisième clôture
    assert list(repli.scale_in(b, start, lambda j, last: b.c[j] < last, leave, (0.1, 0.2, 0.3, 0.4), loss=0.02)["exit"]) == [3, 3, 3]


def test_ibs_pairs_buys_the_weakest_close_and_sells_the_strongest():
    low = bars([(100, 110, 100, 101), (101, 105, 100, 104), (104, 106, 103, 105)], "US100")     # IBS 0,1 puis 0,8
    high = bars([(100, 110, 100, 109), (109, 110, 100, 101), (101, 102, 100, 101)], "US500")    # IBS 0,9 puis 0,1
    books = repli.ibs_pairs({"US100": low, "US500": high})
    assert list(books["US100"]["way"]) == [1.0, -1.0] and list(books["US500"]["way"]) == [-1.0, 1.0]
    assert np.allclose(books["US100"]["gross"], [104 / 101 - 1, -(105 / 104 - 1)])
    assert list(books["US100"]["entry"]) == [0, 1] and list(books["US100"]["exit"]) == [1, 2]


def test_smash_day_enters_the_next_day_only_and_reverses_on_the_opposite_signal():
    b = bars([(100, 102, 99, 101), (101, 101, 96, 97),      # clôture sous le bas de la veille : achat stop à 101 demain
              (97, 103, 97, 102),                           # servi à 101 ; clôture au-dessus du haut de la veille : vente stop à 97
              (102, 103, 96, 96.5),                         # touchée à 97 : l'achat sort et la position se retourne
              (96.5, 97, 95, 96), (96, 99, 96, 98.5),       # clôture au-dessus du haut de la veille (97) : vente stop à 96 demain, rien à l'achat
              (98.5, 99, 98, 98.5)])
    book = traders.play(b, repli.smash(b, n=0))
    # la vente née du retournement est encore ouverte à la fin des cours : comptée au dernier cours
    assert list(book["way"]) == [1.0, -1.0] and list(book["price_in"]) == [101.0, 97.0] and list(book["price_out"]) == [97.0, 98.5]
    alone = traders.play(b, repli.smash(b, n=0, sides="long"))
    assert list(alone["entry"]) == [2] and list(alone["exit"]) == [3]
    assert repli.smash(b, n=0)["reverse"] and not repli.smash(b, n=0, sides="long")["reverse"]


def test_double_seven_buys_a_seven_day_closing_low_above_the_long_average():
    closes = [100 + 0.5 * i for i in range(210)] + [201, 200, 199, 198, 197, 196, 195, 196, 197, 200, 206]
    b = bars([(c, c + 1, c - 1, c) for c in closes])
    plan = repli.double7(b)
    assert list(np.flatnonzero(plan["buy_close"])) == [210, 211, 212, 213, 214, 215, 216]     # chaque nouveau plus bas de clôture
    book = traders.play(b, plan)
    assert list(book["entry"]) == [210] and list(book["exit"]) == [219]                       # 200 : plus haute clôture de 7 jours
