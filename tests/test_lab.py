"""Banc d'essai sur l'historique (fast/lab.py) : cours fabriqués, résultats connus d'avance."""

import numpy as np

from fast import lab

START = 29_000_000   # une minute quelconque, un lundi à 0 h 40 UTC (février 2025)


def market(mid, spread=0.02, kind="INDICES", start=START, step=1):
    mid = np.asarray(mid, dtype=float)
    return {"minute": start + step * np.arange(len(mid), dtype=np.int64), "mid": mid, "spread": np.full(len(mid), float(spread)), "kind": kind}


def walk(seed: int, n: int, vol: float = 0.0003, tails: bool = False) -> np.ndarray:
    """Marche au hasard. Avec `tails`, des sauts rares comme sur un vrai marché, sans rien de prévisible derrière."""
    rng = np.random.default_rng(seed)
    steps = rng.standard_t(3, n) * vol / np.sqrt(3) if tails else rng.normal(0, vol, n)
    return 100 * np.exp(np.cumsum(steps))


def test_board_puts_markets_on_one_clock_and_marks_closed_minutes():
    a = market([100, 101, 102, 103])
    b = {"minute": START + np.array([0, 3]), "mid": np.array([50.0, 51.0]), "spread": np.array([0.5, 0.0]), "kind": "SHARES"}
    board = lab.Board({"A": a, "B": b}, 1, stale=1)
    assert list(board.minute) == [START, START + 1, START + 2, START + 3]
    assert list(board.fresh["B"]) == [True, False, False, True]
    assert board.mid["B"][1] == 50.0 and np.isnan(board.mid["B"][2])          # un cours manquant est repris une minute, pas deux
    assert list(board.next_fresh["B"]) == [0, 3, 3, 3]
    assert np.allclose(board.spread["B"], 0.01)                               # écart en fraction du prix ; un écart nul prend le dernier coté
    # Un mouvement ne se mesure pas à travers une fermeture.
    assert np.isnan(board.moves("B", 3)[3]) and np.isclose(board.moves("A", 3)[3], 0.03)


def test_spikes_flags_a_lone_wrong_quote_but_not_a_real_jump():
    assert list(lab.spikes(np.array([100, 101, 10, 102, 103.0]))) == [False, False, True, False, False]
    assert not lab.spikes(np.array([100, 101, 200, 202, 201.0])).any()       # le cours reste au nouveau niveau : vrai mouvement
    board = lab.Board({"A": market([100, 101, 10, 102, 103])}, 1)
    assert not board.fresh["A"][2] and np.isnan(board.mid["A"][2])


def test_unusual_only_uses_the_past():
    ret = np.diff(np.log(walk(3, 5000)), prepend=np.nan)
    whole = lab.unusual(ret, 200, 30)
    assert np.allclose(lab.unusual(ret[:2500], 200, 30), whole[:2500], equal_nan=True)
    assert np.isnan(whole[:30]).all() and abs(np.nanstd(whole) - 1) < 0.1


def test_spaced_keeps_one_position_at_a_time():
    entries, exits = np.array([0, 2, 5, 5, 9, 30]), np.array([5, 7, 10, 10, 14, 35])
    assert list(lab.spaced(entries, exits)) == [0, 2, 5]   # 0 sort à 5, le signal de 5 est repris, il sort à 10, puis 30


def test_trades_pay_the_spread_and_leave_at_the_first_fresh_quote():
    mid = np.array([100.0, 100.0, 101.0, 102.0, 103.0, 104.0, 105.0, 106.0])
    feed = market(mid, spread=0.2)
    feed = {k: (v[[0, 1, 2, 3, 6, 7]] if k != "kind" else v) for k, v in feed.items()}   # fermé aux minutes 4 et 5
    board = lab.Board({"A": feed}, 1)
    book = lab.trades(board, "A", np.array([1, 2]), np.array([1.0, -1.0]), 3)
    # Entrée à la minute 1 (100), sortie prévue à la minute 4, fermée : premier cours frais à la minute 6 (105).
    # Le signal de la minute 2 arrive position ouverte : il est ignoré.
    assert list(book["minute"]) == [START + 1] and np.isclose(book["gross"][0], 0.05)
    assert np.isclose(book["cost"][0], (0.002 + 0.2 / 100) / 2)
    assert np.isclose(lab.net(book, 1)[0], 0.05 - 0.002) and np.isclose(lab.net(book, -1)[0], -0.05 - 0.002)
    assert lab.trades(board, "A", np.array([5]), np.array([1.0]), 1) is None    # pas d'entrée sur un marché fermé


def test_nights_are_counted_at_the_broker_hour_and_charged_to_the_holder():
    day = 1440 * (START // 1440)
    assert list(lab.nights(np.array([day + 21 * 60, day + 23 * 60]), np.array([day + 23 * 60, day + 1440 + 23 * 60]))) == [1, 1]
    book = {"minute": np.array([day]), "gross": np.array([0.0]), "way": np.array([1.0]), "cost": np.array([0.0]),
            "nights": np.array([2]), "kind": np.array(["CRYPTOCURRENCIES"])}
    assert np.isclose(lab.net(book, 1)[0], -2 * 0.062 / 100) and lab.net(book, -1)[0] == 0.0


def test_a_pair_pays_the_nights_of_its_two_legs():
    leg = lambda way: {"way": np.array([way]), "kind": np.array(["INDICES"]), "nights": np.array([2])}
    book = {"gross": np.array([0.0]), "cost": np.array([0.0]), "legs": [leg(1.0), leg(-1.0)]}
    # Une moitié de l'argent est toujours achetée, l'autre vendue : le financement est le même dans les deux sens de l'idée.
    assert np.allclose([lab.net(book, side)[0] for side in (1, -1)], sum(lab.NIGHT["INDICES"]) / 100)


def test_a_trade_that_straddles_the_cut_is_dropped():
    board = lab.Board({"A": market([100, 101, 102, 103, 104, 105])}, 1)
    book = lab.trades(board, "A", np.array([0, 2, 4]), np.ones(3), 1)
    row = lab.rows("reaction", "x", book, START + 3, 1)[0]
    assert (row["sel_trades"], row["ctl_trades"]) == (2, 1)                  # sortie pile à la coupure : gardée
    row = lab.rows("reaction", "x", lab.trades(board, "A", np.array([0, 2]), np.ones(2), 2), START + 3, 2)[0]
    assert (row["sel_trades"], row["ctl_trades"]) == (1, 0)


def test_measure_counts_a_day_of_look_alike_trades_as_one_trial():
    days = np.repeat(np.arange(40), 25) * 1440 + START
    alike = np.repeat(np.random.default_rng(5).normal(0.001, 0.01, 40), 25)   # 25 trades identiques par jour
    apart = np.random.default_rng(6).normal(0.001, 0.01, 1000)
    cut = int(days.max()) + 1
    same, free = lab.measure(days, alike, cut), lab.measure(days, apart, cut)
    assert same["sel_trades"] == 1000 and same["sel_days"] == 40 and same["ctl_trades"] == 0
    # 1 000 trades mais 40 essais : le t est celui de 40 mesures, pas de 1 000.
    by_day = alike[::25]
    raw = abs(by_day.mean() / by_day.std(ddof=1) * np.sqrt(40))
    assert 0.97 * raw < abs(same["sel_t"]) < raw
    assert abs(free["sel_t"]) < abs(apart.mean() / apart.std(ddof=1) * np.sqrt(1000)) * 1.2
    assert lab.block(60) == 1440 and lab.block(1440) == 10080 and lab.block(14400) == 20160


def test_a_t_on_few_days_is_brought_back_to_the_normal_scale():
    values = np.arange(13.0) - 6
    values += 3.0545 * values.std(ddof=1) / np.sqrt(13)          # Student à 12 degrés : dépassé une fois sur 200, comme 2,5758 en loi normale
    assert np.isclose(lab.tally(np.arange(13) * 1440, values, 1440)["t"], 2.5758, atol=0.01)


def test_a_random_walk_shows_no_edge_and_loses_the_spread():
    n = 1440 * 60
    table, info = lab.run({"A": market(walk(1, n, tails=True)), "B": market(walk(2, n, tails=True), kind="CURRENCIES")}, 1, progress=lambda *_: None)
    judged = table[table["jugee"] & (table["famille"] == "mouvement")]
    assert len(judged) > 20 and not table["confirmee"].any()
    # Suivre et prendre à contre-pied sont le miroir l'un de l'autre avant frais, et perdent tous deux l'écart.
    pair = table[(table["idee"] == "mouvement 5 min x4 tenu 30 min") & (table["classe"] == "TOUTES")].set_index("sens")
    assert np.isclose(pair.loc["suivre", "brut_pct"], -pair.loc["contre", "brut_pct"])
    assert np.isclose(pair["cout_pct"].iloc[0], 0.02, atol=0.002)
    assert info["first"] < info["cut"] < info["last"]


def test_a_planted_drift_after_big_moves_is_found_and_confirmed():
    n = 1440 * 90
    rets = np.random.default_rng(7).normal(0, 0.0003, n)
    for jump in range(600, n - 200, 700):          # un saut de 1 %, puis 0,6 % de plus dans l'heure qui suit
        rets[jump] += 0.01
        rets[jump + 1:jump + 61] += 0.006 / 60
    table, _ = lab.run({"A": market(100 * np.exp(np.cumsum(rets)))}, 1, progress=lambda *_: None)
    found = table[(table["idee"] == "mouvement 5 min x6 tenu 1 h") & (table["sens"] == "suivre")].iloc[0]
    assert found["retenue"] and found["confirmee"] and 0.45 < found["brut_pct"] < 0.75
    assert found["angle"] == "patience"
    mirror = table[(table["idee"] == "mouvement 5 min x6 tenu 1 h") & (table["sens"] == "contre")].iloc[0]
    assert not mirror["retenue"] and mirror["sel_net"] < 0


def test_a_follower_that_copies_its_leader_late_is_found():
    n = 1440 * 90
    lead = np.random.default_rng(8).normal(0, 0.0003, n)
    lead[np.arange(500, n - 100, 400)] += 0.006
    follow = np.random.default_rng(9).normal(0, 0.0003, n)
    follow[20:] += lead[:-20]                       # le suiveur refait le chemin du meneur vingt minutes plus tard
    markets = {"US500": market(100 * np.exp(np.cumsum(lead))), "US100": market(100 * np.exp(np.cumsum(follow)))}
    table, _ = lab.run(markets, 1, progress=lambda *_: None)
    found = table[(table["idee"] == "meneur US500 5 min x5 tenu 1 h") & (table["sens"] == "suivre")].iloc[0]
    assert found["angle"] == "liens" and found["confirmee"] and found["brut_pct"] > 0.3


def test_report_says_how_many_would_pass_by_chance(tmp_path):
    n = 1440 * 60
    table, info = lab.run({"A": market(walk(11, n, tails=True)), "B": market(walk(12, n, tails=True))}, 1, progress=lambda *_: None)
    odds = lab.chance(table)
    assert odds["jugees"] == int(table["jugee"].sum()) and np.isclose(odds["hasard_retenues"], odds["jugees"] * 0.00135, rtol=0.01)
    text = lab.report([lab.to_markdown(table, info, "Cours à la minute")])
    assert "le hasard seul en donnerait environ" in text and "| Réaction |" in text and "—" not in text


def test_half_hour_and_daily_prices_of_the_repo_load():
    half, days = lab.load("demi-heure"), lab.load("jour")
    assert {"US100", "GOLD", "NVDA"} <= set(half) and half["GOLD"]["kind"] == "COMMODITIES"
    assert (np.diff(half["GOLD"]["minute"]) > 0).all() and half["GOLD"]["minute"][0] % 30 == 0
    assert {"US500", "BTCUSD"} <= set(days) and (days["US500"]["spread"] > 0).all()
    assert all(np.abs(np.diff(np.log(days[epic]["mid"]))).max() < 0.7 for epic in days)   # Nvidia dix fois moins chère le 10 juin 2024 : écartée
    assert lab.span(90) == "90 min" and lab.span(240) == "4 h" and lab.span(7200) == "5 j"
