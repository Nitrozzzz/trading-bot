"""Banc d'essai sur l'historique : plusieurs explorateurs, chacun son angle.

Usage : python -m fast.lab --source minute|demi-heure|jour [--data DOSSIER]

L'explorateur en direct essaie douze idées et attend des semaines pour les juger.
Ici, des milliers de variantes sont mesurées d'un coup sur des mois de cours :
c'est ce qui dit quelles idées méritent une place en direct. Chaque explorateur
regarde le marché sous un angle :

  reaction   un mouvement inhabituel de quelques minutes, suivi ou pris à contre-pied
             (ce que fait l'explorateur en direct depuis le 10 décembre 2026)
  patience   des mouvements plus rares (6 ou 8 fois l'habituel) ou tenus plus longtemps
  horloge    l'heure de la journée : acheter ou vendre à heure fixe, et les mêmes
             mouvements inhabituels triés par moment de la journée
  liens      un marché meneur bouge, ses suiveurs pas encore ; et deux marchés liés
             qui s'écartent l'un de l'autre
  jours      les mêmes questions sur des bougies journalières, tenues plusieurs jours

Tout est compté comme en direct : entrée et sortie au prix coté, donc l'écart
achat-vente payé, plus le financement des nuits. Une position par variante et
par marché à la fois.

Avec des milliers de variantes, certaines gagnent par hasard. La période est
donc coupée en deux : une variante est retenue sur la première partie (t d'au
moins 3, soit une chance sur 740 par hasard), puis elle doit encore gagner sur
la seconde, que la sélection n'a jamais vue (t d'au moins 2). Le rapport donne
à chaque étape le nombre attendu par pur hasard. Lecture seule : aucun ordre.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

from . import explore

PARIS = explore.PARIS
ROOT = explore.ROOT
REPORT = ROOT / "RESULTATS-labo.md"
TABLE_DIR = ROOT / "data" / "labo"
SELECT_T = 3.0         # t demandé sur la période de sélection
CONTROL_T = 2.0        # puis sur la période de contrôle
MIN_DAYS = (30, 15)    # jours avec des trades demandés sur la sélection, puis sur le contrôle
MIN_MOVE_SPREADS = 3   # comme en direct : un mouvement doit valoir trois fois l'écart achat-vente
SWAP_MINUTE = 22 * 60  # heure (UTC) où le courtier compte le financement d'une nuit
# Financement d'une nuit, en % de la position : (achat, vente). Relevé le 7 décembre 2026 sur les marchés du
# tour (fast/data/univers/marches.json), arrondi au plus cher de chaque classe ; une nuit reçue compte zéro.
NIGHT = {"INDICES": (-0.022, 0.0), "COMMODITIES": (-0.015, -0.011), "CURRENCIES": (-0.008, -0.012),
         "CRYPTOCURRENCIES": (-0.062, 0.0), "SHARES": (-0.022, 0.0)}
SESSIONS = {"nuit": (22, 8), "matin": (8, 14), "apres-midi": (14, 18), "soir": (18, 22)}   # heure de Paris
ANGLES = {"reaction": "Réaction", "patience": "Patience", "horloge": "Horloge", "liens": "Liens", "jours": "Jours"}

# Qui entraîne qui. Fixé avant de lire un résultat, d'après ce qui se dit de ces marchés, pas d'après les cours.
LEADERS = {
    "US500": ["US100", "US30", "RTY", "DE40", "FR40", "UK100", "EU50", "NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "META",
              "GOOGL", "AMD", "PLTR", "NFLX", "SMCI", "SHOP"],
    "US100": ["NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "META", "GOOGL", "AMD", "PLTR", "NFLX", "SMCI", "SHOP"],
    "DE40": ["FR40", "EU50", "UK100"],
    "BTCUSD": ["ETHUSD", "SOLUSD", "XRPUSD", "COIN", "MSTR"],
    "GOLD": ["SILVER", "PLATINUM"],
    "OIL_CRUDE": ["OIL_BRENT"],
    "EURUSD": ["GBPUSD", "AUDUSD", "NZDUSD"],
    "USDJPY": ["EURJPY", "GBPJPY"],
}
PAIRS = [("GOLD", "SILVER"), ("OIL_CRUDE", "OIL_BRENT"), ("US500", "US100"), ("US500", "US30"), ("DE40", "FR40"),
         ("DE40", "EU50"), ("EURUSD", "GBPUSD"), ("AUDUSD", "NZDUSD"), ("BTCUSD", "ETHUSD"), ("EURJPY", "GBPJPY")]

# Les grilles, en minutes, fixées avant de lire un résultat. Une par finesse des cours.
GRIDS = {
    1: {"memory": 200, "warmup": 30, "stale": 10,
        "windows": [5, 15, 60, 240], "z": [4, 6, 8], "holds": [30, 60, 120, 240, 480, 1440],
        "base": {"windows": [5, 15, 60], "z": [4], "holds": [30, 60, 120]},
        "clock_holds": [60, 120, 240, 480], "lead_windows": [5, 15, 60], "lead_z": [3, 5], "lead_holds": [5, 15, 60, 240],
        "pair_windows": [60, 240, 1440], "pair_z": [2, 3, 4], "pair_holds": [240, 1440, 4320]},
    30: {"memory": 200, "warmup": 30, "stale": 0,
         "windows": [30, 60, 120, 240, 480], "z": [3, 4, 6], "holds": [60, 120, 240, 480, 1440, 2880, 7200],
         "base": {"windows": [30, 60], "z": [4], "holds": [60, 120]},
         "clock_holds": [60, 120, 240, 480], "lead_windows": [30, 60, 240], "lead_z": [3, 5], "lead_holds": [30, 60, 240, 1440],
         "pair_windows": [240, 1440, 7200], "pair_z": [2, 3, 4], "pair_holds": [1440, 4320, 14400]},
    1440: {"memory": 60, "warmup": 30, "stale": 3,
           "windows": [1440, 2880, 7200, 28800], "z": [2, 3, 4], "holds": [1440, 2880, 7200, 14400],
           "base": {"windows": [], "z": [], "holds": []},
           "clock_holds": [], "lead_windows": [], "lead_z": [], "lead_holds": [],
           "pair_windows": [7200, 28800], "pair_z": [2, 3], "pair_holds": [7200, 28800]},
}


# --- Cours sur une même horloge -------------------------------------------------

class Board:
    """Tous les marchés sur une même horloge. Un marché fermé à un instant y vaut NaN.

    minute : instants (minutes depuis 1970, UTC) où chaque prix est connu ; mid : cours milieu, le dernier connu
    quand une cotation manque depuis peu (`stale` bougies au plus) ; fresh : vrai quand le cours est de cet instant
    (on n'entre et on ne sort que sur un cours frais) ; spread : écart achat-vente en fraction du prix."""

    def __init__(self, markets: dict[str, dict], step: int, stale: int = 0, weekdays_only: bool = False):
        self.step = step
        first = min(int(m["minute"][0]) for m in markets.values())
        last = max(int(m["minute"][-1]) for m in markets.values())
        first -= first % step
        minute = np.arange(first, last + 1, step, dtype=np.int64)
        if weekdays_only:   # bougies journalières : pas de lignes de week-end, sinon aucune fenêtre ne tient
            minute = minute[((minute // 1440 + 3) % 7) < 5]
        self.minute = minute
        self.kinds = {epic: m["kind"] for epic, m in markets.items()}
        self.mid, self.fresh, self.spread, self.next_fresh = {}, {}, {}, {}
        n = len(minute)
        for epic, m in markets.items():
            where = np.searchsorted(minute, m["minute"])
            ok = (where < n) & (minute[np.minimum(where, n - 1)] == m["minute"]) & (m["mid"] > 0) & ~spikes(m["mid"])
            mid, spread = np.full(n, np.nan), np.full(n, np.nan)
            mid[where[ok]] = m["mid"][ok]
            spread[where[ok]] = m["spread"][ok] / m["mid"][ok]
            fresh = ~np.isnan(mid)
            if stale:
                mid = pd.Series(mid).ffill(limit=stale).to_numpy()
            typical = np.nanmedian(spread[spread > 0]) if (spread > 0).any() else 0.0   # écart absent ou nul : l'habituel du marché
            spread = pd.Series(np.where(spread > 0, spread, np.nan)).ffill().fillna(typical).to_numpy()
            ahead = np.where(fresh, np.arange(n), n)
            self.mid[epic], self.fresh[epic], self.spread[epic] = mid, fresh, spread
            self.next_fresh[epic] = np.minimum.accumulate(ahead[::-1])[::-1]   # premier cours frais à partir de chaque instant
        local = pd.to_datetime(minute * 60, unit="s", utc=True).tz_convert(PARIS)
        self.hour = local.hour.to_numpy()
        self.on_hour = local.minute.to_numpy() == 0

    def bars(self, minutes: int) -> int:
        if minutes % self.step:
            raise ValueError(f"{minutes} minutes ne tombent pas sur des bougies de {self.step} minutes")
        return minutes // self.step

    def moves(self, epic: str, window: int) -> np.ndarray:
        """Rendement sur la fenêtre (en bougies), NaN si le marché a fermé entre-temps : comme en direct, un
        mouvement ne se mesure pas à travers une fermeture."""
        mid = self.mid[epic]
        past = np.full(len(mid), np.nan)
        past[window:] = mid[:-window]
        closed = np.cumsum(np.isnan(mid))
        before = np.zeros(len(mid), dtype=closed.dtype)
        before[window + 1:] = closed[:-window - 1]
        return np.where(closed - before == 0, mid / past - 1, np.nan)


def spikes(mid: np.ndarray, jump: float = explore.JUMP) -> np.ndarray:
    """Cours isolé sans rapport avec ses voisins : une bougie à plus de moitié de la précédente, alors que la suivante
    y revient. C'est une erreur du flux (le 10 juin 2024, Nvidia cotée dix fois moins cher pendant une journée), pas
    un mouvement : la bougie est ignorée, comme le fait l'explorateur en direct (explore.Tape.sane)."""
    out = np.zeros(len(mid), dtype=bool)
    if len(mid) > 2:
        before, here, after = mid[:-2], mid[1:-1], mid[2:]
        wild = (here > before * jump) | (here < before / jump)
        back = (after <= before * jump) & (after >= before / jump)
        out[1:-1] = wild & back
    return out


def unusual(ret: np.ndarray, memory: int, warmup: int) -> np.ndarray:
    """Le mouvement en nombre de fois le mouvement habituel, comme explore.Tape : l'habituel est la moyenne des
    carrés des `memory` dernières mesures, celle-ci non comprise, et un saut n'y compte pas plus de 25 fois."""
    square = pd.Series(ret) ** 2
    rough = square.ewm(alpha=1 / memory, adjust=True, ignore_na=True, min_periods=warmup).mean().shift(1)
    capped = np.minimum(square, (25 * rough).fillna(np.inf))
    usual = capped.ewm(alpha=1 / memory, adjust=True, ignore_na=True, min_periods=warmup).mean().shift(1)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(usual > 0, ret / np.sqrt(usual), np.nan)


def spaced(entries: np.ndarray, exits: np.ndarray) -> np.ndarray:
    """Une position à la fois : parmi les signaux (triés), ceux qui arrivent quand la précédente est sortie."""
    keep, i, n = [], 0, len(entries)
    while i < n:
        keep.append(i)
        i = max(i + 1, int(np.searchsorted(entries, exits[i], side="left")))
    return np.array(keep, dtype=np.int64)


def nights(start: np.ndarray, end: np.ndarray) -> np.ndarray:
    """Nombre de nuits financées entre deux instants (minutes UTC)."""
    return (end - SWAP_MINUTE) // 1440 - (start - SWAP_MINUTE) // 1440


def trades(board: Board, epic: str, at: np.ndarray, way: np.ndarray, hold: int) -> dict | None:
    """Les trades d'un marché pour des signaux donnés (indices de l'horloge, sens +1 ou -1) et une durée en bougies.
    Entrée au cours frais du signal, sortie au premier cours frais une fois la durée passée, une position à la fois.
    Rend, pour le sens du signal : minute d'entrée, brut, coût (écart payé à l'entrée et à la sortie), nuits."""
    n = len(board.minute)
    keep = board.fresh[epic][at] & (at + hold < n)
    at, way = at[keep], way[keep]
    if not len(at):
        return None
    out = board.next_fresh[epic][at + hold]
    keep = out < n
    at, way, out = at[keep], way[keep], out[keep]
    if not len(at):
        return None
    chosen = spaced(at, out)
    at, way, out = at[chosen], way[chosen], out[chosen]
    mid, spread = board.mid[epic], board.spread[epic]
    return {"minute": board.minute[at], "gross": way * (mid[out] / mid[at] - 1), "way": way,
            "cost": (spread[at] + spread[out] * mid[out] / mid[at]) / 2,
            "nights": nights(board.minute[at], board.minute[out]), "kind": board.kinds[epic], "epic": epic}


def join(parts: list[dict]) -> dict | None:
    parts = [p for p in parts if p is not None and len(p["minute"])]
    if not parts:
        return None
    out = {k: np.concatenate([p[k] for p in parts]) for k in ("minute", "gross", "way", "cost", "nights")}
    out["kind"] = np.concatenate([np.full(len(p["minute"]), p["kind"]) for p in parts])
    return out


def net(book: dict, side: int) -> np.ndarray:
    """Résultat net de chaque trade pour un sens de l'idée : +1 suit le signal, -1 le prend à contre-pied."""
    actual = side * book["way"]
    rate = np.zeros(len(actual))
    for kind, (long_rate, short_rate) in NIGHT.items():
        mine = book["kind"] == kind
        rate[mine] = np.where(actual[mine] > 0, long_rate, short_rate) / 100
    return side * book["gross"] - book["cost"] + rate * book["nights"]


def block(hold_minutes: int) -> int:
    """Largeur d'un essai, en minutes : un jour pour un trade tenu moins d'un jour, sinon une semaine par tranche de
    cinq jours de tenue. Des trades pris dans le même bloc se ressemblent et ne font qu'un essai."""
    return 1440 if hold_minutes < 1440 else 10080 * max(1, math.ceil(hold_minutes / 7200))


def measure(minute: np.ndarray, result: np.ndarray, control_from: int, width: int = 1440) -> dict:
    """Bilan sur la sélection puis sur le contrôle : net moyen par trade et son t. Les trades d'un même bloc de temps
    (un jour, ou plus quand ils durent) montent et descendent ensemble : l'incertitude est comptée par bloc, pas par
    trade, sinon un jour à quarante trades vaudrait quarante preuves."""
    out = {}
    group = minute // width
    for label, keep in (("sel", minute < control_from), ("ctl", minute >= control_from)):
        values = result[keep]
        mean = float(values.mean()) if len(values) else float("nan")
        blocks, t = 0, float("nan")
        if len(values):
            _, where = np.unique(group[keep], return_inverse=True)
            drift = np.bincount(where, weights=values - mean)
            blocks = len(drift)
            if blocks > 2 and drift.any():
                t = mean * len(values) / math.sqrt(float(drift @ drift) * blocks / (blocks - 1))
        out[f"{label}_trades"] = int(len(values))
        out[f"{label}_days"] = int(blocks)
        out[f"{label}_net"] = mean * 100
        out[f"{label}_t"] = float(t)
    return out


def rows(angle: str, name: str, book: dict | None, control_from: int, hold: int, sides=(1, -1), **params) -> list[dict]:
    """Les lignes du tableau pour une variante : chaque sens, chaque classe d'actifs, et toutes classes réunies."""
    if book is None:
        return []
    out = []
    for side in sides:
        result = net(book, side)
        for kind in [None, *sorted(set(book["kind"]))]:
            mine = np.ones(len(result), dtype=bool) if kind is None else book["kind"] == kind
            if kind is not None and mine.all():
                continue   # une seule classe : la ligne « toutes » dit déjà tout
            stats = measure(book["minute"][mine], result[mine], control_from, block(hold))
            out.append({"angle": angle, "idee": name, "sens": "suivre" if side > 0 else "contre", "classe": kind or "TOUTES",
                        **params, "brut_pct": float((side * book["gross"][mine]).mean() * 100),
                        "cout_pct": float(book["cost"][mine].mean() * 100), **stats})
    return out


# --- Les angles ------------------------------------------------------------------

def in_session(board: Board, session: str | None) -> np.ndarray:
    if session is None:
        return np.ones(len(board.minute), dtype=bool)
    first, last = SESSIONS[session]
    return (board.hour >= first) & (board.hour < last) if first < last else (board.hour >= first) | (board.hour < last)


def move_angles(board: Board, grid: dict, control_from: int, progress=print) -> list[dict]:
    """Réaction, patience et horloge : un mouvement inhabituel sur une fenêtre, suivi ou pris à contre-pied, selon
    son ampleur, la durée de tenue et le moment de la journée."""
    out = []
    sessions = [None, *SESSIONS] if board.step < 1440 else [None]
    base = grid["base"]
    for window in grid["windows"]:
        w = board.bars(window)
        seen = {}
        for epic in board.mid:
            ret = board.moves(epic, w)
            seen[epic] = (ret, unusual(ret, grid["memory"], grid["warmup"]))
        for z in grid["z"]:
            hits = {}
            for epic, (ret, times) in seen.items():
                with np.errstate(invalid="ignore"):
                    hits[epic] = (np.abs(times) >= z) & (np.abs(ret) >= MIN_MOVE_SPREADS * board.spread[epic])
            for session in sessions:
                inside = in_session(board, session)
                for hold in grid["holds"]:
                    parts = []
                    for epic, hit in hits.items():
                        at = np.flatnonzero(hit & inside)
                        if len(at):
                            parts.append(trades(board, epic, at, np.sign(seen[epic][0][at]), board.bars(hold)))
                    if session is not None:
                        angle = "horloge"
                    elif board.step >= 1440:
                        angle = "jours"
                    else:
                        angle = "reaction" if window in base["windows"] and z in base["z"] and hold in base["holds"] else "patience"
                    name = f"mouvement {span(window)} x{z} tenu {span(hold)}" + (f" {session}" if session else "")
                    out += rows(angle, name, join(parts), control_from, hold, famille="mouvement",
                                fenetre=window, seuil=z, tenue=hold, moment=session or "")
        progress(f"mouvements sur {span(window)} : {len(out)} lignes")
    return out


def clock_angle(board: Board, grid: dict, control_from: int) -> list[dict]:
    """Horloge : acheter (ou vendre) à heure fixe, heure de Paris, et tenir une durée fixe. Par classe d'actifs."""
    out = []
    for hour in range(24):
        at_hour = np.flatnonzero((board.hour == hour) & board.on_hour)
        if not len(at_hour):
            continue
        for hold in grid["clock_holds"]:
            parts = [trades(board, epic, at_hour, np.ones(len(at_hour)), board.bars(hold)) for epic in board.mid]
            out += rows("horloge", f"achat à {hour} h tenu {span(hold)}", join(parts), control_from, hold,
                        famille="heure", fenetre=0, seuil=0, tenue=hold, moment=f"{hour} h")
    return out


def lead_angle(board: Board, grid: dict, control_from: int) -> list[dict]:
    """Liens, meneur et suiveurs : le meneur fait un mouvement inhabituel sur la fenêtre et le suiveur, lui, n'a
    pas encore bougé (moins de la moitié du seuil). On prend le suiveur dans le sens du meneur, ou à l'inverse."""
    out = []
    for window in grid["lead_windows"]:
        w = board.bars(window)
        cache = {}

        def seen(epic):
            if epic not in cache:
                ret = board.moves(epic, w)
                cache[epic] = (ret, unusual(ret, grid["memory"], grid["warmup"]))
            return cache[epic]

        for leader, followers in LEADERS.items():
            if leader not in board.mid:
                continue
            lead_ret, lead_times = seen(leader)
            for z in grid["lead_z"]:
                for hold in grid["lead_holds"]:
                    parts = []
                    for follower in followers:
                        if follower not in board.mid:
                            continue
                        with np.errstate(invalid="ignore"):
                            hit = (np.abs(lead_times) >= z) & (np.abs(seen(follower)[1]) < z / 2)
                        at = np.flatnonzero(hit)
                        if len(at):
                            parts.append(trades(board, follower, at, np.sign(lead_ret[at]), board.bars(hold)))
                    out += rows("liens", f"meneur {leader} {span(window)} x{z} tenu {span(hold)}", join(parts), control_from,
                                hold, famille="meneur", fenetre=window, seuil=z, tenue=hold, moment=leader)
    return out


def pair_angle(board: Board, grid: dict, control_from: int) -> list[dict]:
    """Liens, deux marchés qui s'écartent : la différence de leurs rendements sur la fenêtre sort de l'habituel.
    « suivre » parie que l'écart continue (achat de celui qui monte le plus, vente de l'autre), « contre » qu'il
    se referme. Deux positions, donc deux écarts payés ; le résultat est donné par euro engagé sur les deux."""
    out = []
    for first, second in PAIRS:
        if first not in board.mid or second not in board.mid:
            continue
        for window in grid["pair_windows"]:
            w = board.bars(window)
            gap = board.moves(first, w) - board.moves(second, w)
            times = unusual(gap, grid["memory"], grid["warmup"])
            for z in grid["pair_z"]:
                with np.errstate(invalid="ignore"):
                    at = np.flatnonzero((np.abs(times) >= z) & board.fresh[first] & board.fresh[second])
                if not len(at):
                    continue
                for hold in grid["pair_holds"]:
                    h = board.bars(hold)
                    legs = [trades(board, epic, at, sign * np.sign(gap[at]), h) for epic, sign in ((first, 1.0), (second, -1.0))]
                    if legs[0] is None or legs[1] is None:
                        continue
                    # Les deux jambes ensemble : seuls les signaux gardés des deux côtés comptent.
                    both = np.intersect1d(legs[0]["minute"], legs[1]["minute"])
                    if not len(both):
                        continue
                    a, b = (np.searchsorted(leg["minute"], both) for leg in legs)
                    book = {"minute": both, "way": np.ones(len(both)), "kind": np.full(len(both), board.kinds[first]),
                            "gross": (legs[0]["gross"][a] + legs[1]["gross"][b]) / 2, "cost": (legs[0]["cost"][a] + legs[1]["cost"][b]) / 2,
                            "nights": legs[0]["nights"][a]}
                    out += rows("liens", f"paire {first}/{second} {span(window)} x{z} tenu {span(hold)}", book, control_from,
                                hold, famille="paire", fenetre=window, seuil=z, tenue=hold, moment=f"{first}/{second}")
    return out


def span(minutes: int) -> str:
    if minutes >= 1440 and minutes % 1440 == 0:
        return f"{minutes // 1440} j"
    return f"{minutes // 60} h" if minutes % 60 == 0 else f"{minutes} min"


def run(markets: dict[str, dict], step: int, control_from: pd.Timestamp | None = None, progress=print) -> tuple[pd.DataFrame, dict]:
    """Toutes les variantes de la grille sur ces cours. Rend le tableau et ce qu'il faut pour le lire."""
    grid = GRIDS[step]
    board = Board(markets, step, grid["stale"], weekdays_only=step >= 1440)
    first, last = int(board.minute[0]), int(board.minute[-1])
    cut = int(control_from.timestamp()) // 60 if control_from is not None else first + (last - first) * 2 // 3
    out = move_angles(board, grid, cut, progress)
    if grid["clock_holds"]:
        out += clock_angle(board, grid, cut)
        progress(f"heures fixes : {len(out)} lignes")
    if grid["lead_windows"]:
        out += lead_angle(board, grid, cut)
        progress(f"meneurs et suiveurs : {len(out)} lignes")
    out += pair_angle(board, grid, cut)
    table = pd.DataFrame(out)
    if not table.empty:
        table = verdicts(table)
    stamp = lambda minute: pd.Timestamp(minute * 60, unit="s", tz="UTC")
    return table, {"step": step, "markets": sorted(markets), "first": stamp(first), "cut": stamp(cut), "last": stamp(last)}


def verdicts(table: pd.DataFrame) -> pd.DataFrame:
    """Retenue : assez de jours, net positif et t d'au moins SELECT_T sur la sélection. Confirmée : retenue, puis
    assez de jours, net positif et t d'au moins CONTROL_T sur le contrôle."""
    kept = (table["sel_days"] >= MIN_DAYS[0]) & (table["sel_net"] > 0) & (table["sel_t"] >= SELECT_T)
    held = kept & (table["ctl_days"] >= MIN_DAYS[1]) & (table["ctl_net"] > 0) & (table["ctl_t"] >= CONTROL_T)
    judged = table["sel_days"] >= MIN_DAYS[0]
    return table.assign(jugee=judged, retenue=kept, confirmee=held)


# --- Cours -----------------------------------------------------------------------

def stamps(index: pd.DatetimeIndex, step: int) -> np.ndarray:
    """Minutes (UTC) où le cours de clôture de chaque bougie est connu : son début plus sa durée."""
    index = index.tz_convert("UTC") if index.tz is not None else index.tz_localize("UTC")
    return index.tz_localize(None).to_numpy().astype("datetime64[m]").astype(np.int64) + (step if step < 1440 else 0)


def load_minutes(data_dir: Path) -> dict[str, dict]:
    """Cours à la minute du rejeu (fast/replay.py, mode fetch)."""
    kinds_path = data_dir / "classes.json"
    kinds = json.loads(kinds_path.read_text(encoding="utf-8")) if kinds_path.exists() else {}
    markets = {}
    for path in sorted(data_dir.glob("*.csv.gz")):
        epic = path.name[:-len(".csv.gz")]
        if not kinds.get(epic):
            continue
        frame = pd.read_csv(path, index_col=0, parse_dates=True)
        frame = frame[(frame["close"] > 0) & (frame["spread"] >= 0)]
        frame = frame[~frame.index.duplicated()].sort_index()
        if len(frame):
            markets[epic] = {"minute": stamps(frame.index, 1), "mid": frame["close"].to_numpy(float),
                             "spread": frame["spread"].to_numpy(float), "kind": kinds[epic]}
    return markets


def load_half_hours(root: Path = ROOT / "data") -> dict[str, dict]:
    """Bougies de 30 minutes déjà dans le dépôt : toutes heures pour les marchés du tour, séance seule pour les autres."""
    from . import scan, universe

    names = {"Indices": "INDICES", "Devises": "CURRENCIES", "Matières premières": "COMMODITIES", "Crypto": "CRYPTOCURRENCIES", "Actions": "SHARES"}
    markets = {}
    for epic, _, kind, *_ in universe.UNIVERSE:
        frame = scan.load_all_hours(epic, root / "tour") if epic in scan.ALL_HOURS else None
        if frame is None:
            path = root / "univers" / f"{epic}.csv"
            if not path.exists():
                continue
            frame = pd.read_csv(path, index_col=0)
            frame.index = pd.to_datetime(frame.index, utc=True)
            frame = scan._clean(frame)
        frame = frame[frame["close"] > 0]
        markets[epic] = {"minute": stamps(frame.index, 30), "mid": frame["close"].to_numpy(float),
                         "spread": frame["spread"].to_numpy(float), "kind": names[kind]}
    return markets


def load_days(root: Path = ROOT / "data" / "univers") -> dict[str, dict]:
    """Bougies journalières du dépôt. Les vieilles bougies n'ont pas d'écart coté : l'écart relevé le 7 décembre 2026
    (marches.json) sert pour toute la période, ce qui flatte un peu les premières années."""
    from . import universe

    names = {"Indices": "INDICES", "Devises": "CURRENCIES", "Matières premières": "COMMODITIES", "Crypto": "CRYPTOCURRENCIES", "Actions": "SHARES"}
    quoted = json.loads((root / "marches.json").read_text(encoding="utf-8")) if (root / "marches.json").exists() else {}
    markets = {}
    for epic, _, kind, *_ in universe.UNIVERSE:
        path = root / "jour" / f"{epic}.csv"
        if not path.exists():
            continue
        frame = pd.read_csv(path, index_col=0)
        frame.index = pd.to_datetime(frame.index, utc=True)
        frame = frame[frame["close"] > 0]
        frame = frame[~frame.index.duplicated()].sort_index()
        now = quoted.get(epic) or {}
        ratio = (now["achat"] - now["vente"]) / now["achat"] if now.get("achat") and now.get("vente") else 0.0
        markets[epic] = {"minute": stamps(frame.index.normalize(), 1440), "mid": frame["close"].to_numpy(float),
                         "spread": frame["close"].to_numpy(float) * ratio, "kind": names[kind]}
    return markets


# --- Rapport ---------------------------------------------------------------------

def chance(table: pd.DataFrame) -> dict:
    """Combien de variantes passeraient chaque étape par pur hasard (loi normale, un seul côté)."""
    tail = lambda t: 0.5 * math.erfc(t / math.sqrt(2))
    judged, kept = int(table["jugee"].sum()), int(table["retenue"].sum())
    return {"jugees": judged, "retenues": kept, "confirmees": int(table["confirmee"].sum()),
            "hasard_retenues": judged * tail(SELECT_T), "hasard_confirmees": kept * tail(CONTROL_T)}


def to_markdown(table: pd.DataFrame, info: dict, title: str) -> str:
    fr = explore._fr
    kind = lambda k: "toutes classes" if k == "TOUTES" else explore.CLASS_NAMES.get(k, k).lower()
    day = lambda stamp: f"{stamp.tz_convert(PARIS):%d/%m/%Y}"
    lines = [f"## {title}", ""]
    if table.empty:
        return "\n".join(lines + ["Aucun trade.", ""])
    odds = chance(table)
    lines += [
        f"{len(info['markets'])} marchés ({', '.join(info['markets'])}), bougies de {span(info['step'])}. Sélection du {day(info['first'])} "
        f"au {day(info['cut'])}, contrôle du {day(info['cut'])} au {day(info['last'])}.",
        "",
        f"{len(table)} variantes mesurées, {odds['jugees']} avec assez de jours pour être jugées. Retenues sur la sélection "
        f"(t d'au moins {fr(SELECT_T, 0, False)}) : {odds['retenues']}, quand le hasard seul en donnerait environ "
        f"{fr(odds['hasard_retenues'], 1, False)}. Confirmées sur le contrôle (t d'au moins {fr(CONTROL_T, 0, False)}) : "
        f"{odds['confirmees']}, pour {fr(odds['hasard_confirmees'], 1, False)} attendue par hasard.",
        "",
        "| Explorateur | Variantes jugées | Retenues | Confirmées | Meilleure sur la sélection | Net sélection | Net contrôle |",
        "|---|---:|---:|---:|---|---:|---:|",
    ]
    for angle, label in ANGLES.items():
        part = table[(table["angle"] == angle) & table["jugee"]]
        if part.empty:
            continue
        best = part.sort_values("sel_t", ascending=False).iloc[0]
        lines.append(f"| {label} | {len(part)} | {int(part['retenue'].sum())} | {int(part['confirmee'].sum())} | "
                     f"{best['idee']}, {best['sens']}, {kind(best['classe'])} | {fr(best['sel_net'])} % | {fr(best['ctl_net'])} % |")
    head = ["| Explorateur | Variante | Sens | Classe | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Verdict |",
            "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    row = lambda r: (f"| {ANGLES[r['angle']]} | {r['idee']} | {r['sens']} | {kind(r['classe'])} | {r['sel_trades'] + r['ctl_trades']} | "
                     f"{fr(r['brut_pct'])} % | {fr(r['cout_pct'], 3, False)} % | {fr(r['sel_net'])} % | {fr(r['sel_t'], 1)} | "
                     f"{fr(r['ctl_net'])} % | {fr(r['ctl_t'], 1)} | "
                     f"{'confirmée' if r['confirmee'] else 'pas confirmée' if r['retenue'] else 'non retenue'} |")
    kept = table[table["retenue"]].sort_values(["confirmee", "sel_t"], ascending=False)
    if len(kept):
        lines += ["", "### Variantes retenues sur la sélection, et ce qu'elles ont fait ensuite", "", *head, *[row(r) for r in kept.to_dict("records")]]
    else:
        lines += ["", "Aucune variante ne passe la sélection."]
    near = table[table["jugee"] & ~table["retenue"]].sort_values("sel_t", ascending=False).head(10)
    if len(near):
        lines += ["", "### Les dix suivantes, sous la barre de sélection", "", *head, *[row(r) for r in near.to_dict("records")]]
    return "\n".join(lines) + "\n"


def report(sections: list[str]) -> str:
    intro = [
        "# Banc d'essai sur l'historique : les explorateurs, angle par angle", "",
        "Chaque explorateur regarde le marché sous un angle et essaie toutes ses variantes d'un coup sur l'historique : "
        "« Réaction » (les idées de l'explorateur en direct), « Patience » (mouvements plus rares, tenus plus longtemps), "
        "« Horloge » (l'heure de la journée), « Liens » (un marché qui en entraîne un autre, deux marchés liés qui s'écartent), "
        "« Jours » (bougies journalières, tenues plusieurs jours).", "",
        "Tout est compté comme en direct : entrée et sortie au prix coté (écart achat-vente payé), financement des nuits, "
        "une position par variante et par marché à la fois. « Brut » est le résultat moyen avant ces coûts, sur toute la période.", "",
        f"Avec des milliers de variantes, certaines gagnent par hasard. Une variante est donc retenue sur la première partie "
        f"de la période (au moins {MIN_DAYS[0]} jours de trades, net positif, t d'au moins {explore._fr(SELECT_T, 0, False)}), "
        f"puis doit gagner encore sur la seconde, que la sélection n'a pas vue (au moins {MIN_DAYS[1]} jours, t d'au moins "
        f"{explore._fr(CONTROL_T, 0, False)}). Les trades d'un même jour montent et descendent ensemble : l'incertitude du t est comptée "
        "par jour, pas par trade (par semaine ou plus quand ils durent un jour ou plus). Une variante confirmée n'est pas une règle prouvée : c'est une candidate "
        "pour l'explorateur en direct, où elle est jugée de nouveau sur des trades qu'aucun de ces calculs n'a vus.", "",
    ]
    return "\n".join(intro + sections)


SOURCES = {"minute": (1, "Cours à la minute"), "demi-heure": (30, "Bougies de 30 minutes"), "jour": (1440, "Bougies journalières")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", default="demi-heure,jour", help="minute, demi-heure, jour : une ou plusieurs, séparées par des virgules")
    parser.add_argument("--data", default=str(ROOT / "data" / "replay"), help="dossier des cours à la minute")
    args = parser.parse_args()
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    for source in [s.strip() for s in args.source.split(",") if s.strip()]:
        step, title = SOURCES[source]
        if source == "minute":
            markets, cut = load_minutes(Path(args.data)), None
        elif source == "demi-heure":
            markets, cut = load_half_hours(), pd.Timestamp("2026-01-01", tz="UTC")   # même coupe que le tour des marchés
        else:
            markets, cut = load_days(), pd.Timestamp("2023-01-01", tz="UTC")
        if not markets:
            print(f"{title} : aucun cours")
            continue
        table, info = run(markets, step, cut)
        # Le tableau complet (des milliers de lignes) reste hors du dépôt ; les variantes retenues et le rapport y entrent.
        table.round(4).to_csv(TABLE_DIR / f"{source}.csv", index=False)
        table[table["retenue"]].round(4).to_csv(TABLE_DIR / f"retenues-{source}.csv", index=False)
        (TABLE_DIR / f"{source}.md").write_text(to_markdown(table, info, title), encoding="utf-8")
    sections = [(TABLE_DIR / f"{source}.md").read_text(encoding="utf-8") for source in SOURCES if (TABLE_DIR / f"{source}.md").exists()]
    REPORT.write_text(report(sections), encoding="utf-8")
    print(REPORT.read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
