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
AT_CLOSE = ("buy_close", "sell_close", "exit_long", "exit_short", "last")
AT_ENTRY = ("stop_long", "stop_short", "stop_dist", "target_long", "target_short", "target_dist")
SCALARS = ("target_r", "max_bars", "bailout", "reverse", "max_per_day")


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


def later(b, minute, seed):
    """D'autres cours après la minute `minute` : les bougies qui commencent là ou plus tard (changed()), et la clôture
    de la bougie en cours, que personne ne connaît encore."""
    cut = int(np.searchsorted(b.tmin, minute))
    new = changed(b, cut, seed)
    if cut and minute < b.tend[cut - 1]:
        c = new.c.copy()
        c[cut - 1] = np.random.default_rng(seed).uniform(b.l[cut - 1], b.h[cut - 1])
        new = dataclasses.replace(new, c=c)
    return new


def entered(book, limit):
    """Les positions d'un lot déjà prises à la minute `limit` (settled() ne voit pas une entrée qui lit la suite : son
    trade se ferme après la coupure)."""
    if book is None:
        return set()
    keep = book["minute"] <= limit
    return set(zip(*(np.round(np.asarray(book[k], dtype=float)[keep], 9).tolist() for k in ("minute", "way", "price_in"))))


@pytest.mark.parametrize("technique,source", [(t, s) for t in CATALOGUE for s in t.sources], ids=lambda x: getattr(x, "key", x))
def test_no_rule_reads_the_future(technique, source):
    feed = picked(technique, source)
    assert feed, "aucun marché fabriqué pour cette technique"
    rng = np.random.default_rng(11)
    for label, params in technique.variants.items():
        true = technique.build(feed, **params) or {} if technique.joint else {epic: technique.build(b, **params) for epic, b in feed.items()}
        for _ in range(3):
            if technique.joint:
                clock = next(iter(feed.values())).tmin
                limit = int(clock[rng.integers(len(clock) // 2, len(clock) - 2)])
                other = {e: changed(b, int(np.searchsorted(b.tmin, limit)), 1000 + i) for i, (e, b) in enumerate(feed.items())}
                second = technique.build(other, **params) or {}
                for epic in feed:
                    assert settled(true.get(epic), limit) == settled(second.get(epic), limit), f"{label}, {epic}"
                starts = np.concatenate([book["minute"] for book in true.values() if book is not None] or [[]])
                if len(starts):                            # et à la minute d'une entrée, rien de déjà pris ne change
                    limit = int(rng.choice(starts))
                    second = technique.build({e: later(b, limit, int(rng.integers(1 << 30))) for e, b in feed.items()}, **params) or {}   # un tirage neuf à chaque fois : la même graine referait toujours la même suite
                    for epic in feed:
                        assert entered(true.get(epic), limit) == entered(second.get(epic), limit), f"{label}, {epic}, entrée de {limit}"
                continue
            for epic, b in feed.items():
                cut = int(rng.integers(len(b) // 2, len(b) - 2))
                first, second = true[epic], technique.build(changed(b, cut, 1000 + cut), **params)
                if first is None or "gross" in first:      # trades calculés à la main
                    assert second is None or "gross" in second
                    assert settled(first, int(b.tmin[cut])) == settled(second, int(b.tmin[cut])), f"{label}, {epic}"
                    if first is not None and len(first["minute"]):   # et à la minute d'une entrée, rien de déjà pris ne change
                        limit = int(rng.choice(first["minute"]))
                        second = technique.build(later(b, limit, 2000 + cut), **params)
                        assert entered(first, limit) == entered(second, limit), f"{label}, {epic}, entrée de {limit}"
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


def test_indicators_on_values_worked_by_hand():
    ind = repli.ind
    assert list(ind.true_range(np.array([10, 12.0]), np.array([9, 11.5]), np.array([9.5, 12]))) == [1.0, 2.5]    # le trou depuis la clôture de la veille compte
    assert list(ind.rsi(np.full(5, 7.0), 2)[1:]) == [50.0] * 4 and ind.rsi(np.arange(6.0), 2)[-1] == 100 and ind.rsi(-np.arange(6.0), 2)[-1] == 0
    fall = 100 - np.arange(60.0)
    assert ind.adx(fall + 1, fall - 1, fall, 3)[-1] > 99                             # une baisse régulière est une tendance : ADX vers 100
    monday = bars([(1, 2, 0, 1)])                                                    # le 3 mars 2025
    assert list(ind.weekday(monday)) == [0] and list(ind.weekday(dataclasses.replace(monday, tmin=monday.tmin - 120))) == [0]   # ouverte dimanche à 22 h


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


def after_a_long_rise(*moves, way=1):
    """205 clôtures en hausse régulière de 0,5 (le marché est au-dessus de sa moyenne 200 jours, RSI à 100), puis ces écarts
    d'une clôture à la suivante. `way=-1` : le même chemin à l'envers, en baisse."""
    closes = np.r_[100 + 0.5 * np.arange(205), 202 + np.cumsum(moves)]
    return bars([(c, c + 1, c - 1, c) for c in (closes if way > 0 else 300 - closes)])


def trades(b, plan):
    """Les bougies d'entrée et de sortie d'un plan, ou de trades déjà calculés (achats en plusieurs fois)."""
    book = plan if plan is None or "entry" in plan else traders.play(b, plan)
    return [] if book is None else list(zip(book["entry"].tolist(), book["exit"].tolist()))


def test_pullback_rules_trade_on_the_days_their_sources_give():
    """Trois baisses de 2 après la hausse : RSI(2) à 20, 7,7 puis 3,4 (bougies 205 à 207), RSI(3) à 33, 17 puis 9,5. La
    remontée à 199,5 repasse la moyenne 5 jours (199,1), pas la moyenne 10 jours (199,8)."""
    b, mirror = after_a_long_rise(-2, -2, -2, 3.5, 5.5), after_a_long_rise(-2, -2, -2, 3.5, 5.5, way=-1)
    assert trades(b, repli.rsi2(b)) == [(206, 208)] and trades(b, repli.rsi2(b, level=5)) == [(207, 208)]
    assert trades(mirror, repli.rsi2(mirror, side=-1)) == [(206, 208)] and not trades(b, repli.rsi2(b, side=-1))
    assert np.isclose(repli.rsi2(b, stop=1.5)["stop_dist"][206], 1.5 * 2.19)        # ATR(10) : 2, puis 2,1 et 2,19 après deux bougies de 3
    assert np.isclose(repli.mardi(b)["stop_dist"][205], 2 * (2 + 1 / 14))             # ATR(14) après une bougie de 3
    assert trades(b, repli.ibs(b, rule="D")) == [(207, 208)]                          # RSI(3) sous 10 ; sortie au-dessus de 40 (57 à la bougie 208)
    assert trades(b, repli.baisses(b)) == [(206, 207), (207, 208)] and trades(b, repli.baisses(b, n=3)) == [(207, 208)]
    assert not trades(mirror, repli.baisses(mirror)) and not repli.double7(mirror)["buy_close"].any()     # sous la moyenne 200 jours : rien
    assert trades(b, repli.connors(b)) == [(206, 208)]                                # deux RSI(2) de suite : 27,7 sous 35 ; sortie à 67, au-dessus de 65
    assert trades(b, repli.connors(b, rule="3jours")) == [(207, 208)]                 # trois jours de hauts et de bas plus bas
    tps = repli.connors(b, rule="tps")                                                # deux jours sous 25, rachat plus bas, sortie au-dessus de 70
    assert trades(b, tps) == [(206, 209), (207, 209)] and np.allclose(tps["gross"], [0.1 * (205 / 198 - 1), 0.2 * (205 / 196 - 1)])
    # RSI(2) : 83, 11, 4,0, 1,8 puis 0,8. La série de trois baisses partie de 83 (pas sous 60) ne compte pas, la suivante part de 11.
    slow = after_a_long_rise(-0.1, -2, -2, -2, -2, 8)
    assert trades(slow, repli.connors(slow, rule="r3")) == [(209, 210)]
    # RSI(2) : 62, 50, 36, 28, 22 puis 0,8. Trois baisses parties de 50 n'arrivent qu'à 22 ; la suivante passe sous 10.
    soft = after_a_long_rise(-0.3, -0.1, -0.1, -0.05, -0.03, -2, 6)
    assert trades(soft, repli.connors(soft, rule="r3")) == [(210, 211)]
    # RSI(4) : 43, 24 (première moitié, sous 25), 23, 13 (seconde moitié, sous 20), 56 (sortie, au-dessus de 55)
    half = after_a_long_rise(-2, -2, -0.2, -2, 3.5, 6)
    assert trades(half, repli.connors(half, rule="rsi25")) == [(206, 209), (208, 209)]


def test_ibs_rules_buy_a_close_near_the_low_of_its_bar():
    b = bars([(100, 110, 100, 101), (101, 110, 100, 103), (103, 110, 100, 107), (107, 110, 100, 109), (109, 110, 100, 105),
              (105, 110, 100, 105)])                                                 # IBS : 0,1  0,3  0,7  0,9  0,5  0,5
    assert trades(b, repli.ibs(b)) == [(0, 1)] and trades(b, repli.ibs(b, side=-1)) == [(3, 4)]      # sous 0,2 achat, au-dessus de 0,8 vente : un jour
    late = traders.play(b, repli.ibs(b, at="open"))                                  # servi à l'ouverture suivante, sorti à celle d'après
    assert list(late["entry"]) == [1] and list(late["price_in"]) == [101.0] and list(late["price_out"]) == [103.0]
    assert trades(b, repli.ibs(b, rule="B")) == [(0, 3)]                             # tenu jusqu'à un IBS d'au moins 0,8
    # Quantitativo : clôture sous le plus haut de 10 jours moins 2,5 amplitudes moyennes (25 jours), IBS sous 0,3
    c = bars([(100, 101, 99, 100)] * 29 + [(100, 100.5, 96.5, 97),      # 97 : au-dessus du seuil (95,8)
                                            (97, 97, 93, 95),           # 95 : sous le seuil (95,6), mais IBS de 0,5
                                            (95, 95.5, 91.5, 92),       # 92, IBS de 0,125 : achat
                                            (92, 95, 91, 94.5),         # sous le haut de la veille (95,5) : gardé
                                            (94.5, 97, 94, 96.5),       # au-dessus du haut de la veille (95) : vendu
                                            (96.5, 98, 96, 97)])
    assert trades(c, repli.ibs(c, rule="C")) == [(31, 33)] and trades(c, repli.ibs(c, rule="C", at="open")) == [(32, 34)]


def test_monday_rules_buy_a_falling_monday():
    week = [100, 101, 102, 103, 104, 105, 106, 105, 104, 105, 106, 107, 108, 109, 110, 111]       # la bougie 0 est un lundi
    b = bars([(c + 1, c + 1.5, c - 0.5, c) for c in week])                                         # IBS de 0,25 partout
    assert trades(b, repli.mardi(b, stop=None)) == [(7, 8)]                                         # le seul lundi en baisse, vendu mardi soir
    assert trades(b, repli.mardi(b, stop=None, ibs_max=0.5)) == [(7, 8)] and not trades(b, repli.mardi(b, stop=None, ibs_max=0.2))
    # Actions : un lundi clôturé plus de 1 % sous son ouverture, au-dessus de la moyenne 200 jours. Achat mardi à l'ouverture,
    # sortie à la première clôture au-dessus de celle d'il y a deux jours, dix jours au plus.
    plain = lambda closes: [(c, c + 1, c - 1, c) for c in closes]
    rows = plain(100 + 0.5 * np.arange(210))
    rows[203] = (201.5, 202, 200.5, 201.2)                                                          # lundi : -0,15 % seulement
    rows += [(205, 205.5, 202, 202.5), (202.5, 203.5, 202, 203), (203, 204, 202.5, 203.5)]          # lundi 210 : -1,2 % ; mercredi au-dessus de lundi
    rows += plain(204 + 0.5 * np.arange(11)) + [(212, 212.5, 208, 208.5)] + plain(208 - 0.5 * np.arange(12)) + plain([210])   # lundi 224, puis douze baisses
    b = bars(rows)
    assert trades(b, repli.mardi_actions(b)) == [(211, 212), (225, 234)]
    fall = bars(plain(300 - 0.5 * np.arange(210)) + [(195, 195.5, 192, 192.5), (192.5, 193, 192, 192.6), (192.6, 196, 192, 195)])
    assert not trades(fall, repli.mardi_actions(fall))                                              # le même lundi sous la moyenne 200 jours


def test_smash_day_wants_the_lowest_low_or_the_lowest_close_of_its_days():
    b = bars([(100, 101, 99, 100), (100, 101, 90, 99), (99, 100, 96, 98),
              (98, 98.5, 95, 95.5),      # clôture sous le bas de la veille (96) ; son bas n'est pas le plus bas de 3 jours (90), sa clôture si
              (95.5, 99, 95.5, 98.5), (98.5, 99, 98, 98.5)])
    orders = lambda **kw: list(np.flatnonzero(~np.isnan(repli.smash(b, **kw).get("buy_stop", np.full(len(b), np.nan)))))
    assert orders(n=3) == [] and orders(n=3, reading="close") == [4] and orders(n=0) == [4] and orders(n=0, sides="short") == []
    assert repli.smash(b, exit="bailout")["bailout"] and not repli.smash(b)["bailout"]


def test_double_seven_buys_a_seven_day_closing_low_above_the_long_average():
    closes = [100 + 0.5 * i for i in range(210)] + [201, 200, 199, 198, 197, 196, 195, 196, 197, 200, 206]
    b = bars([(c, c + 1, c - 1, c) for c in closes])
    plan = repli.double7(b)
    assert list(np.flatnonzero(plan["buy_close"])) == [210, 211, 212, 213, 214, 215, 216]     # chaque nouveau plus bas de clôture
    book = traders.play(b, plan)
    assert list(book["entry"]) == [210] and list(book["exit"]) == [219]                       # 200 : plus haute clôture de 7 jours
