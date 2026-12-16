"""Acheter le repli d'un marché qui monte : RSI(2) de Connors et ses variantes, IBS, baisses de suite, Double 7,
mardi de rebond, Smash Day de Larry Williams. Bougies du jour ; tout se décide à la clôture, sauf mention contraire."""

from __future__ import annotations

from functools import reduce

import numpy as np

from ..traders import Bars, Technique, book_of
from . import indicators as ind

DAILY = ("jour", "seance")
INDICES = ("INDICES",)
GROUPS = (("US100", "US500", "US30", "RTY"), ("DE40", "FR40", "UK100", "EU50"))   # indices qui ferment à la même heure


def always(b: Bars) -> np.ndarray:
    return np.ones(len(b), dtype=bool)


def rsi2(b: Bars, level: float = 10, at: str = "close", days: int | None = None, stop: float | None = None, side: int = 1) -> dict:
    c = b.c
    quick, trend, fast = ind.rsi(c, 2), ind.sma(c, 200), ind.sma(c, 5)
    signal = (c > trend) & (quick < level) if side > 0 else (c < trend) & (quick > 100 - level)
    enter, leave = ("buy", "exit_long") if side > 0 else ("sell", "exit_short")
    late = at == "open"   # décidé à la clôture, exécuté à l'ouverture suivante
    plan = {f"{enter}_{at}": ind.shift(signal) if late else signal, leave: c > fast if side > 0 else c < fast}
    if days:
        plan["max_bars"] = days
    if stop:
        risk = stop * ind.atr(b.h, b.l, c, 10)
        plan["stop_dist"] = ind.shift(risk) if late else risk
    return plan


def ibs(b: Bars, rule: str = "A", at: str = "close", side: int = 1) -> dict:
    c, score = b.c, ind.ibs(b.h, b.l, b.c)
    if rule == "A":      # Pagonidis, Kinlay : un jour de tenue
        signal = score < 0.2 if side > 0 else score > 0.8
        plan = {"max_bars": 1} if at == "close" else {"exit_long_open": always(b), "exit_short_open": always(b)}
    elif rule == "B":    # script TradingView : tenu jusqu'à une clôture dans le haut de la bougie
        signal, plan = score < 0.2, {"exit_long": score >= 0.8}
    elif rule == "C":    # Quantitativo
        signal = (c < ind.highest(b.h, 10) - 2.5 * ind.sma(b.h - b.l, 25)) & (score < 0.3)
        leave = c > ind.shift(b.h)
        plan = {"exit_long": leave} if at == "close" else {"exit_long_open": ind.shift(leave)}
    else:                # variante de Kinlay sur plusieurs jours
        quick = ind.rsi(c, 3)
        signal, plan = (quick < 10) & (score <= 0.5), {"exit_long": quick > 40}
    enter = "buy" if side > 0 else "sell"
    return {f"{enter}_{at}": signal if at == "close" else ind.shift(signal), **plan}


def ibs_pairs(markets: dict[str, Bars]) -> dict:
    """Chaque jour à la clôture, dans un groupe d'indices qui ferment ensemble : achat de celui dont l'IBS est le plus
    bas, vente de celui dont l'IBS est le plus haut, sortie à la clôture suivante."""
    out = {}
    for group in GROUPS:
        bars = [markets[e] for e in group if e in markets]
        if len(bars) < 2:
            continue
        days = reduce(np.intersect1d, [b.day for b in bars])
        rows = [np.searchsorted(b.day, days) for b in bars]
        score = np.array([ind.ibs(b.h, b.l, b.c)[r] for b, r in zip(bars, rows)])
        ok = ~np.isnan(score).any(axis=0)
        ok[-1:] = False   # pas de lendemain
        low, high = np.nan_to_num(score, nan=0.5).argmin(axis=0), np.nan_to_num(score, nan=0.5).argmax(axis=0)
        for k, (b, r) in enumerate(zip(bars, rows)):
            way = np.where(low == k, 1.0, np.where(high == k, -1.0, 0.0))
            spots = np.flatnonzero(ok & (low != high) & (way != 0))
            entry, exit_ = r[spots], r[spots + 1]
            out[b.epic] = book_of(b, entry, exit_, way[spots], b.c[entry], b.c[exit_], b.tend[entry], b.tend[exit_])
    return out


def baisses(b: Bars, n: int = 2, trend: bool = True, sell: str = "close") -> dict:
    c = b.c
    down = c < ind.shift(c)
    signal = reduce(np.logical_and, [ind.shift(down, k) for k in range(1, n)], down)
    if trend:
        signal = signal & (c > ind.sma(c, 200))
    return {"buy_close": signal, **({"max_bars": 1} if sell == "close" else {"exit_long_open": always(b)})}


def double7(b: Bars, n: int = 7) -> dict:
    c = b.c
    return {"buy_close": (c > ind.sma(c, 200)) & (c <= ind.lowest(c, n)), "exit_long": c >= ind.highest(c, n)}


def mardi(b: Bars, day: int = 0, down: bool = True, stop: float | None = 2.0, ibs_max: float | None = None) -> dict:
    c = b.c
    signal = ind.weekday(b) == day
    if down:
        signal = signal & (c < ind.shift(c))
    if ibs_max is not None:
        signal = signal & (ind.ibs(b.h, b.l, c) < ibs_max)
    plan = {"buy_close": signal, "max_bars": 1}
    if stop:
        plan["stop_dist"] = stop * ind.atr(b.h, b.l, c, 14)
    return plan


def mardi_actions(b: Bars) -> dict:
    c = b.c
    signal = (ind.weekday(b) == 0) & (c < 0.99 * b.o) & (c > ind.shift(ind.sma(c, 200)))
    return {"buy_open": ind.shift(signal), "exit_long": c > ind.shift(c, 2), "max_bars": 10}


def scale_in(b: Bars, start: np.ndarray, more, leave: np.ndarray, parts: tuple[float, ...], days: int = 0, loss: float = 0.0) -> dict | None:
    """Achats en plusieurs fois, tous à la clôture : `start` ouvre la première part, `more(bougie, dernier prix
    d'achat)` ajoute la suivante, `leave` ferme tout. Chaque part est une ligne, pesée par sa taille ; les parts d'une
    position comptent pour un seul essai (`first`). Une position encore ouverte à la fin des cours est comptée au
    dernier cours : sans stop, c'est là que se cachent les perdants. Deux garde-fous qui ne sont pas dans les sources :
    `days`, la position est fermée à la clôture du `days`-ième jour après le premier achat ; `loss`, elle est fermée
    à la première clôture où elle perd cette part de la mise pleine."""
    entry, exit_, weight, first = [], [], [], []
    spots, i, n = np.flatnonzero(start), 0, len(b)
    while True:
        k = int(np.searchsorted(spots, i))
        if k >= len(spots):
            break
        lots = [int(spots[k])]
        j = lots[0] + 1
        while j < n and not leave[j]:
            if (days and j - lots[0] >= days) or (loss and sum(w * (b.c[j] / b.c[x] - 1) for w, x in zip(parts, lots)) <= -loss):
                break
            if len(lots) < len(parts) and more(j, b.c[lots[-1]]):
                lots.append(j)
            j += 1
        j = min(j, n - 1)
        lots = [x for x in lots if x < j]   # une part achetée à la toute dernière clôture n'a rien à compter
        if not lots:
            break
        entry += lots
        exit_ += [j] * len(lots)
        weight += parts[:len(lots)]
        first += [lots[0]] * len(lots)
        i = j
    entry, exit_ = np.array(entry, dtype=np.int64), np.array(exit_, dtype=np.int64)
    return book_of(b, entry, exit_, np.ones(len(entry)), b.c[entry], b.c[exit_], b.tend[entry], b.tend[exit_], weight=weight, first=first)


def connors(b: Bars, rule: str = "cumul", level: float = 35, days: int = 0, loss: float = 0.0):
    c = b.c
    up, r2 = c > ind.sma(c, 200), ind.rsi(c, 2)
    if rule == "cumul":
        return {"buy_close": up & (r2 + ind.shift(r2) < level), "exit_long": r2 > 65}
    if rule == "r3":   # trois jours de baisse du RSI(2), partie de sous 60, arrivée sous 10
        falls = (r2 < ind.shift(r2)) & (ind.shift(r2) < ind.shift(r2, 2)) & (ind.shift(r2, 2) < ind.shift(r2, 3))
        return {"buy_close": up & falls & (ind.shift(r2, 3) < 60) & (r2 < 10), "exit_long": r2 > 70}
    if rule == "3jours":
        fast = ind.sma(c, 5)
        lower = (b.h < ind.shift(b.h)) & (b.l < ind.shift(b.l))
        return {"buy_close": up & (c < fast) & lower & ind.shift(lower) & ind.shift(lower, 2), "exit_long": c > fast}
    if rule == "rsi25":
        r4 = ind.rsi(c, 4)
        return scale_in(b, up & (r4 < 25), lambda j, last: r4[j] < 20, r4 > 55, (0.5, 0.5))
    return scale_in(b, up & (r2 < 25) & (ind.shift(r2) < 25), lambda j, last: c[j] < last, r2 > 70, (0.1, 0.2, 0.3, 0.4), days, loss)   # TPS


def smash(b: Bars, n: int = 8, reading: str = "low", sides: str = "both", exit: str = "reverse") -> dict:
    h, l, c = b.h, b.l, b.c
    buy, sell = c < ind.shift(l), c > ind.shift(h)
    if n and reading == "low":
        buy, sell = buy & (l <= ind.lowest(l, n)), sell & (h >= ind.highest(h, n))
    elif n:
        buy, sell = buy & (c <= ind.lowest(c, n)), sell & (c >= ind.highest(c, n))
    up, down = ind.shift(np.where(buy, h, np.nan)), ind.shift(np.where(sell, l, np.nan))   # ordres du lendemain seulement
    plan = {"trail_long": down, "trail_short": up, "reverse": exit == "reverse" and sides == "both", "bailout": exit == "bailout"}
    if sides != "short":
        plan["buy_stop"] = up
    if sides != "long":
        plan["sell_stop"] = down
    return plan


TECHNIQUES = [
    Technique(
        key="rsi2", family="repli", name="RSI(2) de Connors", sources=DAILY, home=INDICES, build=rsi2,
        who="Larry Connors et Cesar Alvarez, repris par StockCharts, Krueger, Bergs, Backtrex",
        url="https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/rsi-2",
        claim="Krueger : +0,35 % net par trade sur 2000-2018, +0,48 % sur 2019-2026 dont 0,15 % de simple hausse de l'indice ; "
              "rien à la vente. Backtrex : positif par trade, très loin derrière l'indice gardé sans rien faire.",
        rule="clôture au-dessus de la moyenne 200 jours et RSI(2) sous 10 : achat à la clôture, sortie à la première clôture "
             "au-dessus de la moyenne 5 jours, sans stop. Variantes des sources : seuil 5, exécution à l'ouverture suivante, "
             "limite de 10 jours, stop à 3 ATR(10), et le miroir à la vente sous la moyenne 200 jours.",
        checked="règle et chiffres confirmés par quatre relectures ; le livre de Connors n'a pas été ouvert.",
        variants={"RSI(2) sous 10, à la clôture": {},
                  "RSI(2) sous 5, à la clôture": {"level": 5},
                  "sous 10, à l'ouverture suivante": {"at": "open"},
                  "sous 5, ouverture suivante, 10 jours au plus (Bergs)": {"level": 5, "at": "open", "days": 10},
                  "sous 10, stop à 3 ATR(10)": {"stop": 3.0},
                  "vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours": {"side": -1},
                  "vente : RSI(2) au-dessus de 95": {"side": -1, "level": 5}}),
    Technique(
        key="ibs", family="repli", name="IBS : acheter une clôture dans le bas de la bougie", sources=DAILY, home=INDICES, build=ibs,
        who="Alexander Pagonidis (cité par Jonathan Kinlay), Quantitativo, script TradingView de Botnet101",
        url="https://jonathankinlay.com/?p=2199",
        claim="Pagonidis : +0,35 % le lendemain d'un IBS sous 0,2, -0,13 % après un IBS au-dessus de 0,8. Quantitativo sur le "
              "Nasdaq : +0,79 % par trade, 69 % de gagnants. Pandey et Joshi : le résultat s'inverse quand on exécute à "
              "l'ouverture suivante.",
        rule="IBS = (clôture - bas) / (haut - bas). A : IBS sous 0,2, achat à la clôture, vente à la clôture suivante (et le "
             "miroir à la vente au-dessus de 0,8). B : tenu jusqu'à un IBS d'au moins 0,8. C (Quantitativo) : clôture sous le "
             "plus haut de 10 jours moins 2,5 fois l'amplitude moyenne de 25 jours et IBS sous 0,3, sortie quand la clôture "
             "dépasse le haut de la veille. D : RSI(3) sous 10 et IBS d'au plus 0,5, sortie au RSI(3) au-dessus de 40. A et C "
             "sont rejouées avec une exécution à l'ouverture suivante. Sans stop.",
        checked="chiffres confirmés ; l'article de Pagonidis n'a été lu que de seconde main, l'étude de Pandey et Joshi est un "
                "travail d'étudiants sans frais.",
        variants={"A : IBS sous 0,2, un jour": {},
                  "A à la vente : IBS au-dessus de 0,8": {"side": -1},
                  "A exécutée à l'ouverture suivante": {"at": "open"},
                  "B : tenu jusqu'à un IBS de 0,8": {"rule": "B"},
                  "C : Quantitativo": {"rule": "C"},
                  "C exécutée à l'ouverture suivante": {"rule": "C", "at": "open"},
                  "D : RSI(3) sous 10 et IBS sous 0,5": {"rule": "D"}}),
    Technique(
        key="ibs_paires", family="repli", name="IBS entre indices : acheter le plus faible, vendre le plus fort", sources=DAILY,
        home=INDICES, markets=tuple(e for g in GROUPS for e in g), build=ibs_pairs, joint=True,
        who="Aditya Pandey et Kunal Joshi (NYU Stern, arXiv 2306.12434)", url="https://arxiv.org/html/2306.12434v1",
        claim="Sharpe de 2,9 à 3,9 de clôture à clôture sur 15 ETF de pays (2009-2019), sans frais ; -0,25 d'ouverture à ouverture.",
        rule="chaque jour à la clôture, parmi les quatre indices américains puis parmi les quatre européens : achat de celui "
             "dont l'IBS est le plus bas, vente de celui dont l'IBS est le plus haut, sortie à la clôture suivante.",
        checked="prépublication non relue par des pairs, tableau incohérent relevé par la relecture.",
        variants={"le plus bas contre le plus haut": {}}),
    Technique(
        key="baisses", family="repli", name="Baisses de suite au-dessus de la moyenne 200 jours", sources=DAILY,
        home=("US500", "EURUSD", "GOLD", "OIL_CRUDE"), build=baisses,
        who="Quantpedia (étude du 19 juin 2026), Quantified Strategies",
        url="https://quantpedia.com/testing-an-ai-assisted-research-workflow-for-multi-asset-pullback-strategy-discovery/",
        claim="Quantpedia, six classes d'actifs, 2006-2025, sans frais : 9 % par an, Sharpe 0,95 (deux jours) ou 0,78 (trois "
              "jours) ; par actif seul, Sharpe de 0,1 à 0,2.",
        rule="clôture au-dessus de la moyenne 200 jours et deux clôtures en baisse de suite (ou trois) : achat à la clôture, "
             "vente à la clôture suivante. Variante Quantified Strategies : trois baisses, sans filtre, vente à l'ouverture "
             "suivante. Le dosage par la volatilité de l'étude n'est pas repris.",
        checked="règle confirmée ; elle sort d'une grille de 100 combinaisons, sans période de contrôle ni frais dans la source.",
        variants={"deux baisses de suite": {},
                  "trois baisses de suite": {"n": 3},
                  "trois baisses, sans filtre, vente à l'ouverture suivante": {"n": 3, "trend": False, "sell": "open"}}),
    Technique(
        key="double7", family="repli", name="Double 7 de Connors", sources=DAILY, home=INDICES, build=double7,
        who="Larry Connors et Cesar Alvarez (chapitre 10), rejoué par StrategyQuant",
        url="https://strategyquant.com/blog/larry-connors-double-7-strategy-tested-on-spy-and-8-other-markets/",
        claim="Livre, sans frais : S&P 500 depuis 1993, 153 trades, 80 % de gagnants, +0,85 % par trade. StrategyQuant "
              "jusqu'en 2026 : 333 trades, facteur de profit 2,35.",
        rule="clôture au-dessus de la moyenne 200 jours et clôture la plus basse de 7 jours : achat à la clôture ; vente à la "
             "clôture la plus haute de 7 jours. Sans stop. 5 et 10 jours en contrôle de solidité.",
        checked="chapitre du livre et article ouverts, règle et chiffres conformes ; ni frais ni période de contrôle.",
        variants={"7 jours": {}, "5 jours": {"n": 5}, "10 jours": {"n": 10}}),
    Technique(
        key="mardi", family="repli", name="Mardi de rebond", sources=DAILY, home=("US500", "US100", "US30", "RTY", "DE40"), build=mardi,
        who="Alpha Algo Trading Research, Quantified Strategies (règles payantes)",
        url="https://algotr.substack.com/p/turnaround-tuesday-the-one-day-edge",
        claim="Alpha Algo, contrat S&P 500, 1997-2026 : facteur de profit 1,48. Quantified Strategies : 212 trades, +0,3 % par trade.",
        rule="lundi qui clôture sous la clôture précédente : achat à la clôture du lundi, vente à la clôture suivante, stop à "
             "2 ATR(14). Rejoué sans stop, avec un filtre IBS (seuils 0,2 et 0,5 : notre hypothèse, la source payante ne les "
             "donne pas), et en contrôle sur les quatre autres jours et sur tous les lundis.",
        checked="seule la règle d'Alpha Algo est publique ; elle ne donne ni frais ni nombre de trades.",
        variants={"lundi en baisse, stop à 2 ATR(14)": {},
                  "lundi en baisse, sans stop": {"stop": None},
                  "lundi en baisse et IBS sous 0,2 (hypothèse)": {"stop": None, "ibs_max": 0.2},
                  "lundi en baisse et IBS sous 0,5 (hypothèse)": {"stop": None, "ibs_max": 0.5},
                  "contrôle : tous les lundis": {"stop": None, "down": False},
                  "contrôle : mardi en baisse": {"stop": None, "day": 1},
                  "contrôle : mercredi en baisse": {"stop": None, "day": 2},
                  "contrôle : jeudi en baisse": {"stop": None, "day": 3},
                  "contrôle : vendredi en baisse": {"stop": None, "day": 4}}),
    Technique(
        key="mardi_actions", family="repli", name="Mardi de rebond, version actions", sources=DAILY, home=("SHARES",), build=mardi_actions,
        who="StrategyQuant (Ellie Souckova)",
        url="https://strategyquant.com/blog/tuesday-reversal-strategy-tested-on-nasdaq-100-and-sp-500-stocks/",
        claim="Actions du Nasdaq 100, 20 ans, 0,1 % de frais : environ 5 900 trades, 66 % de gagnants, facteur de profit 1,35.",
        rule="lundi qui clôture à moins de 99 % de son ouverture, au-dessus de la moyenne 200 jours de la veille : achat à "
             "l'ouverture suivante ; sortie quand la clôture dépasse celle d'il y a deux jours, ou après 10 jours. Sans stop.",
        checked="règle lue dans l'article.",
        variants={"réglages de l'article": {}}),
    Technique(
        key="connors", family="repli", name="Variantes RSI de Connors", sources=DAILY, home=INDICES, build=connors,
        who="Larry Connors et Cesar Alvarez, repris par Autochartist, WH SelfInvest, TuringTrader",
        url="https://trader.autochartist.com/?p=66427",
        claim="RSI cumulé, S&P 500 1993-2007 : 50 trades, 88 % de gagnants, +1,26 % par trade. RSI-25, 2009-2017 : 62 trades, "
              "97 % de gagnants, +1,32 %. Tous sans frais, chiffres du vendeur.",
        rule="toujours au-dessus de la moyenne 200 jours, à la clôture, sans stop. RSI cumulé : RSI(2) du jour plus celui de la "
             "veille sous 35 (ou 50), sortie au RSI(2) au-dessus de 65. R3 : RSI(2) en baisse trois jours de suite, parti de "
             "sous 60, arrivé sous 10, sortie au-dessus de 70. RSI-25 : RSI(4) sous 25, une moitié ; l'autre moitié s'il "
             "passe sous 20 ; sortie au-dessus de 55. TPS : RSI(2) sous 25 deux jours de suite, 10 % de la position, puis 20, "
             "30 et 40 % à chaque clôture sous le dernier prix d'achat ; sortie au RSI(2) au-dessus de 70. Trois jours : sous "
             "la moyenne 5 jours après trois bougies au haut et au bas plus bas que la veille, sortie au-dessus de la moyenne "
             "5 jours. À compter comme une seule idée avec le RSI(2). Deux garde-fous ajoutés au TPS, absents de la source, "
             "parce qu'une position chargée quatre fois sans stop peut perdre plus du tiers de sa mise : sortie au plus tard "
             "à la clôture du quinzième jour, ou sortie à la première clôture où la position perd 15 % de la mise pleine.",
        checked="règles confirmées ; R3 sur 11 à 17 trades seulement, TPS et Trois jours sans chiffres lisibles.",
        variants={"RSI cumulé sous 35": {},
                  "RSI cumulé sous 50": {"level": 50},
                  "R3": {"rule": "r3"},
                  "RSI-25, achat en deux fois": {"rule": "rsi25"},
                  "TPS, achat en quatre fois": {"rule": "tps"},
                  "TPS, quinze jours au plus (garde-fou maison)": {"rule": "tps", "days": 15},
                  "TPS, perte arrêtée à 15 % de la mise (garde-fou maison)": {"rule": "tps", "loss": 0.15},
                  "Trois jours de plus bas": {"rule": "3jours"}}),
    Technique(
        key="smash", family="repli", name="Smash Day de Larry Williams", sources=DAILY,
        home=("INDICES", "COMMODITIES", "CURRENCIES"), build=smash,
        who="Larry Williams (Long-Term Secrets to Short-Term Trading), rejoué par The Rogue Quant",
        url="https://roguequant.substack.com/p/i-backtested-larry-williams-trading",
        claim="Rogue Quant, contrats à terme 2014-2024 : S&P 500 à l'achat 80 % de gagnants sur peu de trades, or gagnant à "
              "l'achat seulement, euro des deux côtés, blé décevant ; un stop dégrade presque tout.",
        rule="une journée clôture sous le bas de la veille (et son bas est le plus bas de 8 jours) : le lendemain seulement, "
             "achat stop à son plus haut. Miroir à la vente. Sortie sur le signal inverse, qui retourne la position. L'article "
             "ne dit pas clairement où entrent les 8 jours : les deux lectures sont jouées (plus bas, ou clôture la plus basse), "
             "ainsi que la version sans cette condition, chaque sens seul, et la sortie de Williams à la première ouverture gagnante.",
        checked="période, frais et règle confirmés par trois relectures ; code payant, livre non ouvert.",
        variants={"plus bas de 8 jours, retournement": {},
                  "clôture la plus basse de 8 jours, retournement": {"reading": "close"},
                  "sans condition de jours, retournement": {"n": 0},
                  "plus bas de 8 jours, achats seuls": {"sides": "long"},
                  "plus bas de 8 jours, ventes seules": {"sides": "short"},
                  "plus bas de 8 jours, sortie à la première ouverture gagnante": {"exit": "bailout"}}),
]
