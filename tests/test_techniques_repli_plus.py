"""La famille « repli_plus » : chaque calcul propre à la famille (filtres VIX, ordre limité du lendemain, ConnorsRSI,
%b, quatre jours sur cinq, régime lu sur l'US500, quantième du mois, ventes en plusieurs fois, stop en pourcentage,
VIX Fix) donne les trades attendus sur des bougies fabriquées."""

import dataclasses

import numpy as np

from fast import lab, traders
from fast.techniques import indicators as ind
from fast.techniques import repli_plus as rp
from tests.test_techniques import bars, fake


def candles(closes, epic="X"):
    """Des bougies d'un point de haut et de bas autour de leur clôture, ouvertes à leur clôture."""
    return bars([(c, c + 1, c - 1, c) for c in closes], epic)


RISE = [100 + 0.5 * i for i in range(205)]    # 205 jours de hausse : au-dessus de la moyenne 200 jours, dernière clôture 202
FALL = [300 - 0.5 * i for i in range(205)]    # 205 jours de baisse : sous la moyenne 200 jours, dernière clôture 198


# --- Filtres VIX ------------------------------------------------------------------------

def test_vix_stretch_wants_three_days_five_percent_above_the_ten_day_average(monkeypatch):
    b = candles(RISE + [202.5, 203, 203.5, 204, 204.5])
    vix = np.r_[np.full(206, 10.0), 12.0, 12.0, 12.0, 12.0]   # moyennes 10 jours : 10,2 puis 10,4, 10,6, 10,8
    monkeypatch.setattr(traders, "reference", lambda name, bars: vix)
    assert list(np.flatnonzero(rp.stretched(b))) == [208, 209]                      # le troisième jour, puis « ou plus »
    assert list(np.flatnonzero(rp.vix_stretch(b)["buy_close"])) == [208, 209]
    assert list(np.flatnonzero(rp.vix_stretch(b, at="open")["buy_open"])) == [209]  # décidé la veille
    vix[208] = 11.0                                                                 # 3,8 % au-dessus seulement : la série est rompue
    assert not rp.stretched(b).any()


def test_vix_level_filters_on_the_vix_of_the_signal_day(monkeypatch):
    b = candles(RISE + [199, 196, 193, 194, 195, 196, 197])     # le RSI(7) passe sous 30 à 193, au-dessus de la moyenne 150 jours
    vix = np.full(len(b), 15.0)
    monkeypatch.setattr(traders, "reference", lambda name, bars: vix)
    assert list(np.flatnonzero(rp.vix_level(b, vix=False)["buy_open"])) == [208] and not rp.vix_level(b)["buy_open"].any()
    vix[208] = 25.0                                             # le VIX du jour de l'achat ne compte pas
    assert not rp.vix_level(b)["buy_open"].any()
    vix[207] = 25.0                                             # celui du jour du signal, si
    book = traders.play(b, rp.vix_level(b))
    # 196 clôture au-dessus du plus haut d'il y a trois bougies (194) : vendu à l'ouverture suivante
    assert list(book["entry"]) == [208] and list(book["exit"]) == [211] and list(book["price_out"]) == [197.0]


# --- Ordres à cours limité ------------------------------------------------------------------

def test_limit_pullback_buys_half_an_atr_under_the_close_the_next_day_only():
    setup = [100 + 0.5 * i for i in range(110)] + [154, 153.5, 153]     # trois plus bas de suite, clôture sous la moyenne 5 jours
    b = bars([(c, c + 1, c - 1, c) for c in setup] + [(153, 153.5, 151.5, 153.4), (153.6, 154.6, 153, 154)])
    plan = rp.limit_pullback(b)
    assert plan["buy_limit"][113] == 152 and np.isnan(plan["buy_limit"][:113]).all()   # 153 moins la moitié d'un ATR(10) de 2
    book = traders.play(b, plan)
    # servi à 152 en cours de journée ; la journée clôture au-dessus de la veille : vendu à l'ouverture suivante
    assert list(book["entry"]) == [113] and list(book["exit"]) == [114]
    assert list(book["price_in"]) == [152.0] and list(book["price_out"]) == [153.6]
    late = bars([(c, c + 1, c - 1, c) for c in setup] + [(153, 153.5, 152.5, 153.2), (153.2, 153.3, 150, 151)])
    assert traders.play(late, rp.limit_pullback(late)) is None             # pas touché le lendemain : l'ordre ne vaut plus


def test_connors_rsi_averages_rsi_streak_and_rank():
    moves = [0.01, 0.01, -0.01] * 34                 # deux hausses, une baisse, 34 fois
    moves[100], moves[101] = 0.05, -0.05            # la plus forte hausse des 100 derniers jours, puis la plus forte baisse
    c = 100 * np.cumprod(np.r_[1.0, 1 + np.array(moves)])
    streak = np.array([0] + [1, 2, -1] * 34, dtype=float)
    score, base = rp.connors_rsi(c), ind.rsi(c, 3) + ind.rsi(streak, 2)
    assert np.isnan(score[:101]).all()              # il faut 100 rendements avant celui du jour
    assert np.isclose(score[101], (base[101] + 100) / 3) and np.isclose(score[102], (base[102] + 0) / 3)


def test_crsi_limit_places_its_order_one_percent_under_the_close():
    b = fake("jour")["AMD"]
    plan = rp.crsi_limit(b)
    spots = np.flatnonzero(~np.isnan(plan["buy_limit"]))
    assert len(spots) and np.allclose(plan["buy_limit"][spots], 0.99 * b.c[spots - 1])
    assert (rp.connors_rsi(b.c)[spots - 1] < 20).all()
    # moins de 20 jours depuis une clôture au plus haut de 195 jours
    assert all((b.c[k - 20:k] >= ind.highest(b.c, 195)[k - 20:k]).any() for k in spots)


# --- Règles du livre des ETF et miroirs ---------------------------------------------------------

def test_multiple_days_counts_four_falls_in_five_and_mirrors_for_sales():
    b = candles(RISE + [201, 200, 200.5, 199.5, 198.5, 199, 201])          # baisse, baisse, hausse, baisse, baisse
    plan = rp.multiple_days(b)
    assert list(np.flatnonzero(plan["buy_close"])) == [209] and not plan["sell_close"].any()
    book = traders.play(b, plan)
    assert list(book["entry"]) == [209] and list(book["exit"]) == [211]     # 201 : première clôture au-dessus de la moyenne 5 jours
    s = candles(FALL + [199, 200, 199.5, 200.5, 201.5, 201, 199])
    assert "buy_close" not in rp.multiple_days(s, side=-1)
    short = traders.play(s, rp.multiple_days(s, side=-1))
    assert list(short["way"]) == [-1.0] and list(short["entry"]) == [209] and list(short["exit"]) == [211]
    assert traders.play(s, rp.multiple_days(s, side=1)) is None


def test_percent_b_and_its_two_readings():
    assert np.isclose(rp.percent_b(np.array([10, 10, 10, 10, 5.0]))[-1], -0.5)      # moyenne 9, écart-type 2 : bandes à 7 et 11
    assert np.isnan(rp.percent_b(np.full(5, 10.0))[-1])                             # bandes confondues
    b = candles(RISE + [199, 196, 193, 198, 204])                                   # trois jours sous 0,2, puis le rebond
    connors, oxford = rp.bollinger_b(b), rp.bollinger_b(b, rule="oxford")
    assert list(np.flatnonzero(connors["buy_close"])) == [207] and list(np.flatnonzero(oxford["buy_open"])) == [208]
    book = traders.play(b, connors)
    assert list(book["entry"]) == [207] and list(book["exit"]) == [209] and list(book["price_in"]) == [193.0]
    assert oxford["stop_dist"][208] == 6 * ind.atr(b.h, b.l, b.c, 20)[207] and not oxford["sell_open"].any()
    late = traders.play(b, oxford)
    assert list(late["entry"]) == [208] and list(late["price_in"]) == [198.0] and list(late["exit"]) == [209]


def test_shorts_sell_four_rises_in_a_row_and_scale_into_the_tps_sale():
    b = candles(FALL + [199, 200, 201, 202, 203, 199])
    book = traders.play(b, rp.shorts(b))
    assert list(book["way"]) == [-1.0] and list(book["entry"]) == [208] and list(book["exit"]) == [210]   # 199 : sous la moyenne 5 jours
    tps = rp.shorts(b, rule="tps")
    # RSI(2) au-dessus de 75 deux jours de suite à 201 : 10 %, puis 20 % et 30 % à chaque clôture plus haute ; rachat à 199
    assert list(tps["entry"]) == [207, 208, 209] and list(tps["exit"]) == [210] * 3 and (tps["way"] == -1).all()
    assert np.allclose(tps["gross"], [-0.1 * (199 / 201 - 1), -0.2 * (199 / 202 - 1), -0.3 * (199 / 203 - 1)])
    assert (lab.net({**tps, "nights": np.zeros(3)}) > 0).all()
    rally = candles(FALL + [200 + 2 * i for i in range(12)])               # la hausse ne s'arrête pas : le RSI(2) reste au-dessus de 30
    assert list(rp.shorts(rally, rule="tps")["entry"]) == [206, 207, 208, 209]
    assert list(rp.shorts(rally, rule="tps")["exit"]) == [216] * 4          # jamais rachetée : comptée au dernier cours
    # le script rachète aussi quand la moyenne 10 jours (205,25) passe au-dessus de la moyenne 30 jours (204,25) ;
    # le RSI(2) est toujours au-dessus de 75 : une nouvelle vente repart de 10 % à la même clôture
    script = rp.shorts(rally, rule="tps", cross=True)
    assert list(script["exit"]) == [212] * 4 + [216] * 4 and list(script["entry"][4:]) == [212, 213, 214, 215]
    assert np.allclose(script["weight"], rp.TPS * 2)


# --- Régime lu sur l'US500 ----------------------------------------------------------------------

def test_hill_waits_for_the_bounce_and_reads_the_regime_on_the_us500():
    dip = [100 + 0.5 * i for i in range(220)] + [206.5, 203.5, 200.5, 203.5, 206.5, 209.5, 212.5, 215.5, 215.5]
    b, n = candles(dip, "RTY"), len(dip)
    up, down = candles([100 + 0.5 * i for i in range(n)], "US500"), candles([300 - 0.5 * i for i in range(n)], "US500")
    r = ind.rsi(b.c, 5)
    assert r[220] > 30 > r[221] and r[222] < 30 < r[223] and r[225] < 70 < r[226]
    back = rp.hill({"US500": up, "RTY": b})["RTY"]
    assert list(back["entry"]) == [224] and list(back["exit"]) == [227]         # ouvertures qui suivent le retour au-dessus de 30, puis le passage de 70
    assert list(back["price_in"]) == [b.o[224]] and list(back["price_out"]) == [b.o[227]]
    assert list(rp.hill({"US500": up, "RTY": b}, buy="below")["RTY"]["entry"]) == [222]
    assert rp.hill({"US500": down, "RTY": b}) == {} and rp.hill({"RTY": b}) == {}
    weak = dataclasses.replace(b, kind="SHARES", epic="AMD", c=b.c + np.r_[np.full(100, 300.0), np.zeros(n - 100)])
    assert "AMD" in rp.hill({"US500": up, "AMD": dataclasses.replace(b, kind="SHARES", epic="AMD")})
    assert rp.hill({"US500": up, "AMD": weak}) == {}                            # la moyenne 50 jours du titre est sous sa 200


# --- Quantième du mois -----------------------------------------------------------------------------

def test_month_end_dip_only_buys_from_the_25th():
    b = candles([200 - i for i in range(60)])              # du 3 mars au 1er mai 2025, chaque clôture sous la précédente
    late, early = rp.month_end_dip(b)["buy_close"], rp.month_end_dip(b, control=True)["buy_close"]
    assert [f"{d:%m-%d}" for d in b.index[late]] == [f"03-{d}" for d in range(25, 32)] + [f"04-{d}" for d in range(25, 31)]
    assert not (late & early).any() and (late | early)[2:].all()
    ahead = rp.month_end_dip(b, at="open")
    assert np.array_equal(ahead["buy_open"][1:], late[:-1]) and "exit_long_open" in ahead
    assert not rp.month_end_dip(b, trend=True)["buy_close"].any()      # jamais au-dessus de la moyenne 200 jours


# --- RSI(2) en bougies de 30 minutes ------------------------------------------------------------------

def test_rsi2_half_hour_enters_at_the_next_open_with_a_stop_in_percent():
    b = bars([(c, c + 1, c - 1, c) for c in RISE + [192]]              # RSI(2) à 4,8 au-dessus de la moyenne 200
             + [(192, 193, 191.9, 192.5), (192.5, 192.6, 191, 191.2)])
    book = traders.play(b, rp.rsi2_half_hour(b))
    assert book["entry"][0] == 206 and book["price_in"][0] == 192 and book["why"][0] == "stop"
    assert book["exit"][0] == 207 and np.isclose(book["price_out"][0], 192 * (1 - 0.0015))
    wide = traders.play(b, rp.rsi2_half_hour(b, rule="v3"))             # stop à 1 % : pas touché, comptée au dernier cours
    assert wide["why"][0] == "fin des cours" and wide["price_out"][0] == 191.2
    real = fake("demi-heure")["US500"]
    plan = rp.rsi2_half_hour(real, rule="v2")
    low = ind.rsi(real.c, 2) < 10
    assert np.array_equal(plan["buy_open"][3:], (low[2:-1] & low[1:-2] & low[:-3] & (real.c > ind.sma(real.c, 200))[2:-1]))


# --- VIX Fix ---------------------------------------------------------------------------------------------

def test_vix_fix_buys_a_fear_spike_under_the_band_and_sells_the_mirror():
    calm = [(c, c + 1, c - 1, c) for c in [100, 100.5] * 30]
    b = bars(calm + [(100, 100, 88, 90),       # VIX Fix = (100,5 - 88) / 100,5 : extrême, et clôture sous la bande basse
                     (90, 96, 90, 95),         # rebond, encore sous la bande haute
                     (95, 112, 95, 110)])      # VIX Fix inversé extrême et clôture au-dessus de la bande haute
    plan = rp.vix_fix(b)
    assert list(np.flatnonzero(plan["buy_close"])) == [60] and list(np.flatnonzero(plan["exit_long"])) == [62]
    book = traders.play(b, plan)
    assert list(book["entry"]) == [60] and list(book["exit"]) == [62] and np.isclose(book["gross"][0], 110 / 90 - 1)
