"""Replis, deuxième tour : variantes et filtres des achats de repli (VIX, ordres à cours limité, miroir à la vente).
Bougies du jour sauf le RSI(2) en bougies de 30 minutes ; tout se décide à la clôture, sauf mention contraire."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .. import traders
from ..traders import Bars, Technique
from . import indicators as ind
from . import repli

DAILY = ("jour", "seance")
US = ("US500", "US100", "US30", "RTY")
ALL = ("INDICES", "COMMODITIES", "CURRENCIES", "CRYPTOCURRENCIES", "SHARES")
TPS = (0.1, 0.2, 0.3, 0.4)


# --- Filtres VIX ------------------------------------------------------------------------

def stretched(b: Bars) -> np.ndarray:
    """Vrai quand le VIX clôture à 5 % ou plus au-dessus de sa moyenne 10 jours pour le troisième jour de suite au moins."""
    v = traders.reference("VIX", b)
    high = v >= 1.05 * ind.sma(v, 10)
    return high & ind.shift(high) & ind.shift(high, 2)


def vix_stretch(b: Bars, at: str = "close", rule: str = "source"):
    c = b.c
    r2, fear = ind.rsi(c, 2), stretched(b)
    signal = (c > ind.sma(c, 200)) & fear
    if rule == "ibs":
        plan = repli.ibs(b, rule="B")
        return {**plan, "buy_close": plan["buy_close"] & fear}
    if rule == "tps":
        return repli.scale_in(b, signal & (r2 < 25) & (ind.shift(r2) < 25), lambda j, last: c[j] < last, r2 > 70, TPS)
    return {"buy_close": signal, "exit_long": r2 > 65} if at == "close" else {"buy_open": ind.shift(signal), "exit_long": r2 > 65}


def vix_level(b: Bars, rule: str = "rsi7", vix: bool = True) -> dict:
    c, v = b.c, traders.reference("VIX", b)
    if rule == "vixrsi":
        r2 = ind.rsi(c, 2)
        return {"buy_close": (c > ind.sma(c, 200)) & (ind.rsi(v, 2) > 90) & (r2 < 30), "exit_long": r2 > 65}
    r7 = ind.rsi(c, 7)
    signal = (r7 < 30) & (ind.shift(r7) >= 30) & (c > ind.sma(c, 150))
    if vix:
        signal = signal & (v > 20)
    return {"buy_open": ind.shift(signal), "exit_long_open": ind.shift(c > ind.shift(b.h, 3))}


# --- Ordres à cours limité sous la clôture ------------------------------------------------

def limit_pullback(b: Bars, rule: str = "lows") -> dict:
    h, l, c = b.h, b.l, b.c
    up = c > ind.sma(c, 100)
    if rule == "lows":
        lower = l < ind.shift(l)
        signal, leave = up & (c < ind.sma(c, 5)) & lower & ind.shift(lower) & ind.shift(lower, 2), c > ind.shift(c)
    else:
        r2 = ind.rsi(c, 2)
        signal, leave = up & (r2 < 5) & (ind.shift(r2) >= 5), r2 > 30
    level = c - 0.5 * ind.atr(h, l, c, 10)
    return {"buy_limit": ind.shift(np.where(signal, level, np.nan)), "exit_long_open": ind.shift(leave)}   # ordre du lendemain seulement


def connors_rsi(c: np.ndarray) -> np.ndarray:
    """ConnorsRSI(3,2,100) : moyenne du RSI(3) des clôtures, du RSI(2) de la série de hausses ou de baisses de suite, et
    de la part (en %) des 100 rendements journaliers précédents qui sont inférieurs à celui du jour."""
    sign = pd.Series(np.sign(np.diff(c, prepend=c[0])))
    streak = sign.groupby((sign != sign.shift()).cumsum()).cumsum().to_numpy()   # +1, +2... en hausse, -1, -2... en baisse, 0 inchangé
    change, rank = c[1:] / c[:-1] - 1, np.full(len(c), np.nan)
    if len(change) > 100:
        window = np.lib.stride_tricks.sliding_window_view(change, 101)
        rank[101:] = (window[:, :-1] < window[:, -1:]).mean(axis=1) * 100
    return (ind.rsi(c, 3) + ind.rsi(streak, 2) + rank) / 3


def crsi_limit(b: Bars, rule: str = "alvarez") -> dict:
    h, l, c = b.h, b.l, b.c
    score = connors_rsi(c)
    if rule == "alvarez":
        recent = ind.highest((c >= ind.highest(c, 195)).astype(float), 20) > 0   # moins de 20 jours depuis une clôture au plus haut de 39 semaines
        return {"buy_limit": ind.shift(np.where(recent & (score < 20), 0.99 * c, np.nan)), "exit_long_open": ind.shift(score > 65)}
    signal = (ind.adx(h, l, c, 10) > 30) & (l <= 0.98 * ind.shift(c)) & (ind.ibs(h, l, c) <= 0.25) & (score < 15)
    return {"buy_limit": ind.shift(np.where(signal, 0.96 * c, np.nan)), "exit_long": score > 50}


# --- Autres règles du livre des ETF de Connors, et leurs miroirs à la vente -----------------

def multiple_days(b: Bars, side: int = 0) -> dict:
    """side : 1 achats seuls, -1 ventes seules, 0 les deux (le système de la source)."""
    c = b.c
    trend, fast, before = ind.sma(c, 200), ind.sma(c, 5), ind.shift(c)
    four = lambda move: sum(ind.shift(move, k).astype(int) for k in range(5)) >= 4
    plan = {}
    if side >= 0:
        plan.update(buy_close=(c > trend) & (c < fast) & four(c < before), exit_long=c > fast)
    if side <= 0:
        plan.update(sell_close=(c < trend) & (c > fast) & four(c > before), exit_short=c < fast)
    return plan


def percent_b(c: np.ndarray, n: int = 5, k: float = 1.0) -> np.ndarray:
    """Place de la clôture entre les bandes de Bollinger : 0 sur la bande basse, 1 sur la bande haute."""
    mid, dev = ind.sma(c, n), ind.stdev(c, n)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(dev > 0, (c - mid + k * dev) / (2 * k * dev), np.nan)


def bollinger_b(b: Bars, rule: str = "connors") -> dict:
    c = b.c
    pb, trend = percent_b(c), ind.sma(c, 200)
    three = lambda x: x & ind.shift(x) & ind.shift(x, 2)
    low, high = three(pb < 0.2), three(pb > 0.8)
    if rule == "connors":
        return {"buy_close": (c > trend) & low, "exit_long": pb > 0.8}
    return {"buy_open": ind.shift((c > trend) & low), "sell_open": ind.shift((c < trend) & high), "exit_long": pb > 0.8,
            "exit_short": pb < 0.2, "stop_dist": ind.shift(6 * ind.atr(b.h, b.l, c, 20))}


def shorts(b: Bars, rule: str = "4up", cross: bool = False):
    c = b.c
    under = c < ind.sma(c, 200)
    if rule == "tps":
        r2 = ind.rsi(c, 2)
        leave = r2 < 30
        if cross:   # la sortie de plus du script : la moyenne 10 jours passe au-dessus de la moyenne 30 jours
            quick, slow = ind.sma(c, 10), ind.sma(c, 30)
            leave = leave | ((quick > slow) & (ind.shift(quick) <= ind.shift(slow)))
        book = repli.scale_in(b, under & (r2 > 75) & (ind.shift(r2) > 75), lambda j, last: c[j] > last, leave, TPS)
        if book is not None:   # scale_in achète : les mêmes lignes, retournées en ventes
            book["way"], book["gross"] = -book["way"], -book["gross"]
        return book
    up = c > ind.shift(c)
    return {"sell_close": under & up & ind.shift(up) & ind.shift(up, 2) & ind.shift(up, 3), "exit_short": c < ind.sma(c, 5)}


# --- Repli attendu, régime lu sur l'US500 --------------------------------------------------

def hill(markets: dict[str, Bars], buy: str = "back", sell: str = "above") -> dict:
    ref = markets.get("US500")
    if ref is None:
        return {}
    golden = lambda b: ind.sma(b.c, 50) > ind.sma(b.c, 200)
    regime, out = golden(ref), {}
    for epic, b in markets.items():
        seen = np.searchsorted(ref.tend, b.tend, side="right") - 1   # dernière bougie de l'US500 close à la clôture de celle du marché
        ok = (seen >= 0) & regime[np.maximum(seen, 0)]
        if b.kind == "SHARES":
            ok = ok & golden(b)
        r = ind.rsi(b.c, 5)
        before = ind.shift(r)
        enter = (r < 30) & (before >= 30) if buy == "below" else (r > 30) & (before <= 30)
        leave = (r > 70) & (before <= 70) if sell == "above" else (r < 70) & (before >= 70)
        book = traders.play(b, {"buy_open": ind.shift(enter & ok), "exit_long_open": ind.shift(leave)})
        if book is not None:
            out[epic] = book
    return out


# --- Fin de mois réservée aux replis ----------------------------------------------------------

def month_end_dip(b: Bars, at: str = "close", trend: bool = False, control: bool = False) -> dict:
    c = b.c
    day = pd.to_datetime((b.tend - 1) // 1440, unit="D").day.to_numpy()   # quantième du jour où la bougie se termine (UTC)
    signal = ((day >= 25) != control) & (c < ind.shift(c)) & (ind.shift(c) < ind.shift(c, 2))
    if trend:
        signal = signal & (c > ind.sma(c, 200))
    leave = ind.rsi(c, 2) > 65
    return {"buy_close": signal, "exit_long": leave} if at == "close" else {"buy_open": ind.shift(signal), "exit_long_open": ind.shift(leave)}


# --- RSI(2) en bougies de 30 minutes ----------------------------------------------------------

def rsi2_half_hour(b: Bars, rule: str = "v1") -> dict:
    """Tout se décide sur la dernière bougie close et s'exécute à l'ouverture de la suivante, comme le robot de l'article."""
    c = b.c
    r2 = ind.rsi(c, 2)
    slow = ind.sma(c, 50 if rule == "v3" else 200)
    if rule == "v1":
        fast = ind.sma(c, 5)
        buy, sell, stop = r2 < 5, r2 > 95, 0.0015
        leave_long, leave_short = (c > fast) | (c < slow), (c < fast) | (c > slow)
    elif rule == "v2":
        low, high, stop = r2 < 10, r2 > 90, 0.0015
        buy, sell = low & ind.shift(low) & ind.shift(low, 2), high & ind.shift(high) & ind.shift(high, 2)
        leave_long, leave_short = (c > ind.shift(b.h)) | (c < slow), (c < ind.shift(b.l)) | (c > slow)
    else:
        buy, sell, stop = r2 < 5, r2 > 95, 0.01
        leave_long, leave_short = r2 > 70, r2 < 30
    return {"buy_open": ind.shift(buy & (c > slow)), "sell_open": ind.shift(sell & (c < slow)), "exit_long_open": ind.shift(leave_long),
            "exit_short_open": ind.shift(leave_short), "stop_dist": stop * b.o}


# --- VIX Fix de Larry Williams ------------------------------------------------------------------

def vix_fix(b: Bars, leave: str = "source") -> dict:
    h, l, c = b.h, b.l, b.c
    extreme = lambda x, part: (x >= ind.sma(x, 20) + 2 * ind.stdev(x, 20)) | (x >= part * ind.highest(x, 50))
    top, bottom = ind.highest(c, 20), ind.lowest(c, 20)
    fear, greed = (top - l) / top * 100, (h - bottom) / bottom * 100
    mid, dev = ind.sma(c, 20), ind.stdev(c, 20)
    out = extreme(greed, 0.99) & (c > mid + 2 * dev) if leave == "source" else ind.rsi(c, 2) > 65
    return {"buy_close": extreme(fear, 0.85) & (c < mid - 2 * dev), "exit_long": out}


VIX_SERIES = ("Le VIX est sa dernière clôture connue à la fin de chaque bougie, et ses moyennes sont prises sur nos bougies : un jour "
              "que le courtier cote sans clôture du VIX (bourse fermée) répète celle de la veille. Les bougies de séance (jusqu'à "
              "fin 2018 chez le courtier, et toutes celles de la source « seance ») ferment à 16 h à New York, un quart d'heure "
              "avant le VIX : un achat « à la clôture » y lit un VIX qui n'est pas encore tout à fait connu, comme dans le livre. "
              "Depuis 2019 les bougies du courtier ferment à minuit UTC, des heures après le VIX.")

TECHNIQUES = [
    Technique(
        key="vix_stretches", family="repli_plus", sources=DAILY, home=("US500",), markets=US, build=vix_stretch,
        name="VIX Stretches de Connors : acheter quand le VIX reste 5 % au-dessus de sa moyenne 10 jours",
        who="Larry Connors et Cesar Alvarez (Short Term Trading Strategies That Work, partie « cinq stratégies pour suivre le "
            "marché »), d'après un résumé du livre ; rejoué sur un fil NexusFi et, en version brute, par CXO Advisory",
        url="https://thechartist.com.au/wp-content/uploads/2024/12/504/ShortTermTradingStrategiesThatWork.pdf",
        claim="Aucun chiffre dans le résumé du livre (tests de 1995 à 2007). NexusFi : « juste 75 % du temps » sur le contrat "
              "E-mini de 1997 à mars 2011, 20 dollars de frais par aller-retour, sans nombre de trades ni gain moyen lisible. CXO "
              "Advisory, version brute tenue 5 jours, 1990 à 2007 : 196 % contre 322 % pour l'indice gardé.",
        rule="indice au-dessus de sa moyenne 200 jours et VIX à 5 % ou plus au-dessus de sa moyenne 10 jours, trois jours de "
             "suite ou plus : achat à la clôture ; vente à la clôture quand le RSI(2) de l'indice dépasse 65. Sans stop. "
             + VIX_SERIES + " La deuxième ligne achète donc à l'ouverture suivante. Deux hypothèses maison, pas des règles "
             "publiées : la même condition VIX ajoutée à l'entrée de l'IBS « B » et du TPS déjà au catalogue, pour voir ce que "
             "le filtre leur apporte. La règle annexe du livre (ne rien acheter quand le VIX est 5 % sous sa moyenne) "
             "n'ajoute rien à une règle qui exige le contraire.",
        checked="résumé du livre, fil NexusFi et page de CXO relus le 16 décembre 2026 : les quatre lignes de la règle sont "
                "conformes mot pour mot ; aucun chiffre dans le résumé, tableaux de NexusFi illisibles, suite de l'étude de CXO "
                "payante. Calage du VIX contrôlé sur nos bougies (24 juin 2016, 16 mars 2020, 5 août 2024, 7 avril 2025 : la "
                "clôture du VIX du jour même).",
        variants={"achat à la clôture": {},
                  "achat à l'ouverture suivante": {"at": "open"},
                  "hypothèse maison : IBS « B » filtré par le VIX": {"rule": "ibs"},
                  "hypothèse maison : TPS filtré par le VIX": {"rule": "tps"}}),
    Technique(
        key="repli_limite", family="repli_plus", sources=DAILY, home=("SHARES",), build=limit_pullback,
        name="Repli d'Alvarez : ordre limité sous la clôture, vente après la première clôture en hausse",
        who="Cesar Alvarez (Alvarez Quant Trading, 5 août 2015 et 16 mars 2016)",
        url="https://alvarezquanttrading.com/blog/maximum-loss-stops-do-you-really-need-them/",
        claim="Actions du Russell 1000, 2005 à mi-2015, portefeuille de 15 positions, frais non précisés : 14,1 % par an et "
              "20,7 % de baisse maximale sans stop ; tout stop en pourcentage baisse le rendement (12,0 % avec un stop de 12 %).",
        rule="clôture au-dessus de la moyenne 100 jours, sous la moyenne 5 jours, et trois plus bas de suite plus bas que le "
             "précédent : le lendemain seulement, achat à cours limité à la clôture moins 0,5 fois l'ATR(10) (au prix "
             "d'ouverture si elle est déjà dessous). Vente à l'ouverture qui suit la première clôture supérieure à celle de la "
             "veille, le soir de l'achat compris. Sans stop. Variante de l'article de 2016 : le signal est un RSI(2) qui passe "
             "sous 5, la vente suit un RSI(2) au-dessus de 30. Écarts : marché par marché, sans le portefeuille de la source "
             "(15 positions classées par volatilité, filtres de prix et de volume du Russell 1000).",
        checked="les deux articles relus le 16 décembre 2026 : règles conformes mot pour mot ; tableaux en images, frais "
                "absents, aucune période de contrôle, et l'article de 2016 ne donne ni période ni chiffre dans son texte. Nos "
                "bougies d'actions couvrent aussi les cotations d'avant et d'après séance : de 2024 à 2026, un ordre servi sur "
                "dix ne l'est que hors séance.",
        variants={"trois plus bas de suite, vente après une clôture en hausse": {},
                  "RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30": {"rule": "rsi2"}}),
    Technique(
        key="jours_multiples", family="repli_plus", sources=DAILY, home=("INDICES",), build=multiple_days,
        name="Multiple Days Down de Connors : quatre clôtures en baisse sur cinq, sous la moyenne 5 jours",
        who="Larry Connors et Cesar Alvarez (High Probability ETF Trading), d'après Autochartist qui cite le test de Sanz Prophet",
        url="https://trader.autochartist.com/?p=66774",
        claim="Sanz Prophet, panier de 20 ETF mondiaux, janvier 2002 à août 2012, achats et ventes : 1 901 trades, 71 % de "
              "gagnants, 9,44 % par an, baisse maximale 13,37 %. Frais non indiqués.",
        rule="achat à la clôture si elle est au-dessus de la moyenne 200 jours, sous la moyenne 5 jours, et si quatre des cinq "
             "dernières clôtures sont en baisse sur la veille ; vente à la première clôture au-dessus de la moyenne 5 jours. "
             "Miroir à la vente sous la moyenne 200 jours (quatre hausses sur cinq, au-dessus de la moyenne 5 jours, rachat "
             "dessous). La source joue les deux sens ensemble : c'est la première ligne ; chaque sens est aussi joué seul. "
             "Sans stop. Le billet ne dit pas quand l'ordre est servi : à la clôture, comme les autres règles du livre. La "
             "version en deux achats du livre n'est pas reprise : sa règle n'a été lue dans aucune source ouverte.",
        checked="billet relu le 16 décembre 2026 : règle (quatre clôtures sur cinq, moyennes 5 et 200 jours, les deux sens) et "
                "chiffres conformes ; il ne dit ni le moment de l'ordre, ni les frais, ne sépare pas achats et ventes et n'a "
                "pas de période de contrôle.",
        variants={"achats et ventes": {},
                  "achats seuls (Multiple Days Down)": {"side": 1},
                  "ventes seules (Multiple Days Up)": {"side": -1}}),
    Technique(
        key="pourcent_b", family="repli_plus", sources=DAILY, home=("INDICES",), build=bollinger_b,
        name="%b de Bollinger de Connors : trois jours sous 0,2 au-dessus de la moyenne 200 jours",
        who="Larry Connors et Cesar Alvarez (High Probability ETF Trading), d'après un script TradingView ouvert et le tableau "
            "de règles d'Oxford Capital Strategies",
        url="https://oxfordstrat.com/?p=5109",
        claim="Aucun chiffre lisible. Oxford Capital Strategies, 42 marchés à terme, 1980 à 2011 : note D sur une échelle de A à D.",
        rule="bandes de Bollinger sur 5 jours à 1 écart-type ; %b = (clôture - bande basse) / (bande haute - bande basse). "
             "Clôture au-dessus de la moyenne 200 jours et %b sous 0,2 trois jours de suite : achat à la clôture ; vente à la "
             "clôture quand %b dépasse 0,8. Sans stop : c'est la règle de Connors telle que le script TradingView "
             "(in.tradingview.com/script/yXkWPSlU) la donne, avec les réglages des bandes du tableau d'Oxford. Deuxième ligne, "
             "la version d'Oxford : entrée à l'ouverture suivante, stop à 6 fois l'ATR(20), et le miroir à la vente sous la "
             "moyenne 200 jours (%b au-dessus de 0,8 trois jours, rachat sous 0,2). Écart-type calculé sur les 5 jours sans "
             "correction (convention des bandes). La version en deux achats du livre n'est pas reprise.",
        checked="les deux pages relues le 16 décembre 2026 : règles conformes ; le script ne donne pas les réglages des bandes "
                "(5 jours et 1 écart-type sont les réglages par défaut d'Oxford). Oxford écrit « vente à la clôture après un %b "
                "au-dessus de 0,8 », lu ici comme la clôture du jour même, et ne donne ses résultats qu'en images.",
        variants={"Connors : achat à la clôture, sans stop": {},
                  "Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20)": {"rule": "oxford"}}),
    Technique(
        key="connors_rsi", family="repli_plus", sources=DAILY, home=("SHARES",), markets=("SHARES", "CRYPTOCURRENCIES"), build=crsi_limit,
        name="ConnorsRSI avec achat à cours limité sous la clôture",
        who="Cesar Alvarez (15 mars 2017) ; guide « ConnorsRSI Pullbacks » de Connors Research",
        url="https://alvarezquanttrading.com/blog/simple-connorsrsi-strategy-on-sp500-stocks/",
        claim="Alvarez, actions du S&P 500, 2007 à 2016 : plusieurs réglages au-dessus de 20 % par an avec moins de 25 % de "
              "baisse maximale, chiffres en images ; il dit ne trader aucun des premiers. Guide, sans frais, 2001 à 2012 : "
              "472 trades à +14,97 % en moyenne avec une limite 10 % sous la clôture.",
        rule="ConnorsRSI(3,2,100) : moyenne du RSI(3), du RSI(2) de la série de hausses ou de baisses de suite, et du rang du "
             "rendement du jour parmi les 100 précédents. Version d'Alvarez : moins de 20 jours depuis une clôture au plus "
             "haut de 39 semaines (195 jours) et ConnorsRSI sous 20 : le lendemain seulement, achat à cours limité 1 % sous "
             "la clôture ; vente à l'ouverture qui suit un ConnorsRSI au-dessus de 65. Sans stop. Alvarez ne retient aucun "
             "réglage : celui-ci a été fixé d'avance dans sa grille, sans regarder nos cours (20 jours parmi 10 à 30, seuil 20 "
             "parmi 10 à 40, limite 1 % parmi 0,5 à 2 %, sortie 65 parmi 50, 55, 65 et 70) ; ce n'est pas un réglage publié. "
             "Version du guide : ADX(10) au-dessus de 30, plus bas du jour au moins 2 % sous la clôture de "
             "la veille, clôture dans le quart bas de la bougie, ConnorsRSI sous 15, limite 4 % sous la clôture, vente à la "
             "clôture quand le ConnorsRSI dépasse 50 : le coin de la grille du guide qui donne le plus de signaux, choisi "
             "d'avance ; ses lignes vantées (limite à 10 %) ne se déclenchent presque jamais sur une poignée d'actions. "
             "Écarts : marché par marché, sans portefeuille ni filtres de prix et de volume.",
        checked="article et guide relus le 16 décembre 2026 : formule et règles conformes ; Alvarez lit le plus haut de 39 "
                "semaines sur les clôtures de 195 jours. Son article ne dit ni ses frais, ni si les actions sont les membres de "
                "l'indice à chaque date ; un lecteur n'a pas retrouvé ses chiffres. Guide sans frais, lignes choisies après "
                "coup. Chez nous, la version du guide vend le soir même un achat sur cinq, et ces trades font la moitié de son "
                "gain sur les actions.",
        variants={"Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture": {},
                  "guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture": {"rule": "guide"}}),
    Technique(
        key="vix_20", family="repli_plus", sources=DAILY, home=("US500",), markets=US, build=vix_level,
        name="Repli filtré par un VIX au-dessus de 20 (RSI(7) qui passe sous 30)",
        who="lettre Backtest (Substack) ; VIX RSI de Connors d'après TuringTrader",
        url="https://backtest.substack.com/p/when-spy-pulls-back-and-vix-spikes",
        claim="Lettre, SPY, période et frais non indiqués : 57 trades, 86 % de gagnants, facteur de profit 5,64 avec le filtre "
              "VIX, contre 81 % et 3,47 sans. TuringTrader : rendements maigres pour un risque égal à celui de l'indice.",
        rule="le RSI(7) de l'indice passe sous 30, clôture au-dessus de la moyenne 150 jours (simple : la lettre ne le précise "
             "pas) et VIX au-dessus de 20 ce jour-là : "
             "achat à l'ouverture suivante ; vente à l'ouverture qui suit une clôture au-dessus du plus haut d'il y a 3 "
             "bougies. Sans stop. Contrôle de la source : la même règle sans le filtre VIX. Troisième ligne, le VIX RSI de "
             "Connors : indice au-dessus de sa moyenne 200 jours, RSI(2) du VIX au-dessus de 90, RSI(2) de l'indice sous 30, "
             "achat à la clôture, vente quand le RSI(2) de l'indice dépasse 65 ; sa quatrième condition (ouverture du VIX "
             "au-dessus de sa clôture de la veille) manque, nous n'avons que les clôtures du VIX. " + VIX_SERIES,
        checked="lettre et page TuringTrader relues le 16 décembre 2026 : règles conformes (RSI(7) qui passe sous 30, moyenne "
                "150 jours, VIX en clôture au-dessus de 20, achat et vente à l'ouverture suivante ; les quatre conditions du VIX "
                "RSI). Preuve mince : 57 trades, période et frais non dits, auteur qui vend un signal VIX ; TuringTrader "
                "n'affiche aucun chiffre.",
        variants={"RSI(7) sous 30 et VIX au-dessus de 20": {},
                  "contrôle : sans le filtre VIX": {"vix": False},
                  "VIX RSI de Connors, sans la condition sur l'ouverture du VIX": {"rule": "vixrsi"}}),
    Technique(
        key="rsi5_hill", family="repli_plus", sources=DAILY, home=("US500", "US100", "RTY"), markets=(*US, "SHARES"), build=hill, joint=True,
        name="RSI(5) 30/70 d'Arthur Hill : attendre le rebond, régime lu sur l'US500",
        who="Arthur Hill (StockCharts, SystemTrader, juillet et décembre 2016)",
        url="https://stockcharts.com/articles/arthurhill/2016/12/systemtrader---testing-and-tweaking-an-rsi-mean-reversion-system-for-spy-qqq-and-ijr.html",
        claim="SPY, QQQ et IJR, décembre 2000 à décembre 2016, 10 dollars par trade : rendement annuel sur baisse maximale de "
              "0,61 (test 1) à 0,68 (test 3) pour IJR, le meilleur des trois. Actions du S&P 500, achat au passage sous 30 : "
              "9,52 % par an, 21,49 % de baisse maximale, 19 pertes de suite au pire.",
        rule="aucun achat tant que la moyenne 50 jours de l'US500 est sous sa moyenne 200 jours. Test 3 : achat quand le RSI(5) "
             "repasse au-dessus de 30, vente quand il passe au-dessus de 70. Test 1 : achat dès le passage sous 30. Tests 2 "
             "et 4 : les mêmes achats, vente quand le RSI(5) repasse sous 70. Tout est exécuté à l'ouverture suivante, sans "
             "stop. Pour une action, la moyenne 50 jours du titre doit aussi dépasser sa moyenne 200 jours (article de "
             "juillet). La source ne désigne pas de test préféré : le 3 est celui dont elle relève le meilleur chiffre. "
             "Lectures choisies : le régime ne filtre que les achats, une position ouverte attend sa vente (la source dit "
             "seulement que le système ne traite pas sous le croisement baissier) ; le RTY tient lieu d'IJR (petites valeurs). "
             "Pas jouée hors univers : l'US500 n'y est pas.",
        checked="les deux articles relus le 16 décembre 2026 : RSI(5), seuils 30 et 70, les quatre tests, régime lu sur le "
                "S&P 500, exécution à l'ouverture suivante, 10 dollars par trade : conformes. Tableaux en images, pas de "
                "période de contrôle.",
        variants={"test 3 : achat au retour au-dessus de 30, vente au-dessus de 70": {},
                  "test 1 : achat au passage sous 30, vente au-dessus de 70": {"buy": "below"},
                  "test 2 : achat au passage sous 30, vente au retour sous 70": {"buy": "below", "sell": "back"},
                  "test 4 : achat au retour au-dessus de 30, vente au retour sous 70": {"sell": "back"}}),
    Technique(
        key="fin_mois_repli", family="repli_plus", sources=DAILY, home=("US500", "US100"), markets=("INDICES",), build=month_end_dip,
        name="Fin de mois réservée aux replis : à partir du 25, deux clôtures en baisse",
        who="script TradingView de Botnet101 (22 janvier 2025) ; classement des jours du mois du livre de Connors",
        url="https://in.tradingview.com/script/fknZA6qS-Turn-of-the-Month-Strategy-on-Steroids",
        claim="Aucun résultat publié. Le résumé du livre de Connors classe seulement les jours du mois, pour une action au-dessus "
              "de sa moyenne 200 jours : les meilleurs sont le 25, le 24, le 1er et du 26 au 30, y compris après une ou deux "
              "baisses de suite.",
        rule="quantième du mois à 25 ou plus et deux clôtures en baisse de suite : achat à la clôture ; vente à la clôture quand "
             "le RSI(2) dépasse 65. Sans stop ni filtre de tendance. Le script ne dit pas quand ses ordres sont servis : la "
             "deuxième ligne achète et vend à l'ouverture suivante (réglage par défaut de TradingView). Troisième ligne : "
             "avec la clôture au-dessus de la moyenne 200 jours, comme dans le livre. Contrôle : la même règle les jours 1 à "
             "24. Le quantième est celui du jour où la bougie se termine (UTC) ; la fenêtre de temps réglable du script n'est "
             "pas reprise. Sa description ne nomme aucun marché : la page est étiquetée SPY et QQQ, d'où la ligne principale.",
        checked="description du script relue le 16 décembre 2026 (code non affiché) : règle conforme ; ni moment d'exécution, ni "
                "marché, ni chiffre. Classement des jours relu dans le résumé du livre. Sur nos bougies de l'US500, tous les "
                "signaux tombent bien du 25 au 31, heure de New York.",
        variants={"à partir du 25, à la clôture": {},
                  "à partir du 25, à l'ouverture suivante": {"at": "open"},
                  "à partir du 25, au-dessus de la moyenne 200 jours": {"trend": True},
                  "contrôle : du 1er au 24": {"control": True}}),
    Technique(
        key="ventes_connors", family="repli_plus", sources=DAILY, home=("US500",), markets=("INDICES",), build=shorts,
        name="Ventes de Connors sous la moyenne 200 jours : quatre hausses de suite, TPS vendeur",
        who="Larry Connors et Cesar Alvarez (résumé de Short Term Trading Strategies That Work) ; TPS vendeur d'après un script TradingView",
        url="https://thechartist.com.au/wp-content/uploads/2024/12/504/ShortTermTradingStrategiesThatWork.pdf",
        claim="Aucun résultat lisible pour les ventes seules. Arthur Hill note que vendre en tendance baissière faisait pire que "
              "rester dehors.",
        rule="« S&P Short » : clôture sous la moyenne 200 jours et quatre clôtures en hausse de suite ou plus : vente à la "
             "clôture ; rachat à la première clôture sous la moyenne 5 jours. Sans stop. TPS vendeur "
             "(tradingview.com/script/qMNMfsSa) : sous la moyenne 200 jours, RSI(2) au-dessus de 75 deux jours de suite : "
             "vente de 10 % de la position, puis 20, 30 et 40 % à chaque clôture au-dessus du dernier prix de vente ; rachat "
             "de tout quand le RSI(2) clôture sous 30. Le script rachète aussi quand la moyenne 10 jours passe au-dessus de "
             "la moyenne 30 jours : c'est la troisième ligne. La deuxième s'en passe, pour rester le miroir du TPS acheteur "
             "du catalogue (notre lecture : le livre du TPS n'a pas été ouvert). Le script ne dit pas quand ses ordres sont "
             "servis : à la clôture.",
        checked="résumé du livre et description du script relus le 16 décembre 2026 : « S&P Short » conforme mot pour mot ; TPS "
                "vendeur conforme à la description du script, sa sortie par croisement des moyennes comprise (troisième "
                "ligne, qui change sept trades sur dix). Le résumé du livre ne parle pas du TPS. Aucun chiffre ; la phrase "
                "d'Arthur Hill est dans son article de décembre 2016.",
        variants={"S&P Short : quatre hausses de suite": {},
                  "TPS vendeur, vente en quatre fois": {"rule": "tps"},
                  "TPS vendeur du script : rachat aussi quand la moyenne 10 jours passe au-dessus de la 30": {"rule": "tps", "cross": True}}),
    Technique(
        key="rsi2_30min", family="repli_plus", sources=("demi-heure", "minute"), step=30, home=("US500",), markets=("INDICES",),
        build=rsi2_half_hour,
        name="RSI(2) de Connors en bougies de 30 minutes",
        who="Zhuo Kai Chen (article MQL5, avec le code du robot)", url="https://www.mql5.com/en/articles/17636",
        claim="CFD US500 en bougies de 30 minutes, janvier 2024 à mars 2025, résultats en captures d'écran, frais non précisés : "
              "1 à 2 trades par jour pour la première version ; la troisième a le meilleur taux de réussite et la plus forte "
              "baisse en cours de trade.",
        rule="tout se décide sur la dernière bougie close et s'exécute à l'ouverture de la suivante. Version 1 : achat si RSI(2) "
             "sous 5 et clôture au-dessus de la moyenne 200 bougies, vente si RSI(2) au-dessus de 95 et clôture dessous ; "
             "sortie quand la clôture repasse du bon côté de la moyenne 5 bougies ou franchit la moyenne 200 ; stop à 0,15 % "
             "du prix d'entrée. Version 2 : trois RSI(2) de suite sous 10 (au-dessus de 90), sortie quand la clôture dépasse "
             "le plus haut de la bougie d'avant (passe sous son plus bas) ou franchit la moyenne 200 ; stop 0,15 %. Version "
             "3 : RSI(2) sous 5 au-dessus de la moyenne 50 bougies (au-dessus de 95 dessous), sortie quand le RSI(2) dépasse "
             "70 (passe sous 30) ; stop 1 %. Écart : nos bougies de 30 minutes ne couvrent que la séance (13 par jour pour "
             "un indice américain, la source en a près de 48), une moyenne 200 bougies y vaut quinze séances au lieu de "
             "quatre jours et une position y passe la nuit sans cours ; les cours à la minute, refaits en bougies de 30 "
             "minutes sur toutes les heures cotées, collent à la source.",
        checked="article et code relus le 16 décembre 2026 : les trois versions conformes (seuils, moyennes, sorties, stops, "
                "décision sur la dernière bougie close) ; résultats en captures d'écran, 14 mois d'un marché qui monte, "
                "recouverts par notre période de sélection.",
        variants={"version 1 : RSI(2) sous 5, moyenne 200, stop 0,15 %": {},
                  "version 2 : trois RSI(2) sous 10, stop 0,15 %": {"rule": "v2"},
                  "version 3 : RSI(2) sous 5, moyenne 50, stop 1 %": {"rule": "v3"}}),
    Technique(
        key="vix_fix", family="repli_plus", sources=DAILY, home=ALL, build=vix_fix,
        name="VIX Fix de Larry Williams : un VIX refait à partir des cours",
        who="indicateur attribué à Larry Williams, règle de la page d'exemples de StockSharp",
        url="https://doc.stocksharp.com/en/api-examples/0454_Williams_Vix_Fix",
        claim="Aucun résultat publié, aucun marché nommé.",
        rule="VIX Fix = (plus haute clôture de 20 bougies - plus bas de la bougie) / plus haute clôture × 100. Il est extrême "
             "s'il atteint sa bande haute (moyenne 20 plus 2 écarts-types) ou 0,85 fois son plus haut de 50 bougies. Achat à "
             "la clôture si le VIX Fix est extrême et si la clôture est sous la bande de Bollinger basse des cours (20 "
             "bougies, 2 écarts-types). Vente à la clôture quand le VIX Fix inversé ((plus haut de la bougie - plus basse "
             "clôture de 20) / plus basse clôture × 100) est extrême (bande haute, ou 0,99 fois son plus haut de 50) et que "
             "la clôture dépasse la bande haute des cours. Sans stop. Bougies du jour : la page prend 30 minutes par défaut "
             "et dit « toute unité de temps » ; elle passe ses ordres au marché dès la bougie close, soit à la clôture ici. "
             "Deuxième ligne, hypothèse maison : même achat, vente au RSI(2) au-dessus de 65.",
        checked="page relue le 16 décembre 2026 (formules et réglages lus dans son code : 20, 2, 20, 50, 0,85 et 0,99) : règle "
                "conforme ; l'article d'origine de Williams n'a pas été ouvert, aucune preuve publiée.",
        variants={"sortie de la source : VIX Fix inversé extrême": {},
                  "hypothèse maison : sortie au RSI(2) au-dessus de 65": {"leave": "rsi"}}),
]
