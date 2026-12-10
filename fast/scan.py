"""Tour des marchés : des règles de day trading classiques sur les 25 marchés de
Capital.com, choisies sur 2024-2025 puis vérifiées sur 2026.

Usage : python -m fast.scan --mode fetch|backtest

  fetch     bougies de 30 minutes, toutes heures, des marchés cotés jour et nuit
            (or, argent, pétrole, gaz, devises, crypto)
  backtest  chaque règle sur chaque marché et chaque séance, au spread coté bougie par bougie

Les règles et leurs réglages sont fixés avant de lire le résultat. Une règle
n'est retenue que sur ce qu'elle a fait en 2024-2025 ; 2026 sert de contrôle,
sur des cours que la sélection n'a jamais vus. Lecture seule côté compte : aucun ordre.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

from . import rules, universe
from .backtest import num, pct, trades
from .universe import BY_EPIC, LONDON, NY, PARIS, UNIVERSE

DATA_DIR = Path(__file__).resolve().parent / "data" / "tour"
OUT = Path(__file__).resolve().parent / "RESULTATS-tour.md"
TOKYO = "Asia/Tokyo"
CONTROL_FROM = pd.Timestamp("2026-01-01")   # avant : sélection ; à partir de là : contrôle
T_MIN = 2.0
T_WATCH = 1.5      # juste sous la barre : montré à part, seuil fixé après avoir lu les résultats
POSITION = 10_000  # euros par position, pour donner les ordres de grandeur
SHIFT = pd.Timedelta(hours=6)  # 18 h à New York devient 0 h : une journée de cotation tient dans une date

ALL_HOURS = ["GOLD", "SILVER", "OIL_CRUDE", "NATURALGAS", "EURUSD", "GBPUSD", "USDJPY", "BTCUSD", "ETHUSD"]
HOME = {NY: "New York", PARIS: "Europe", LONDON: "Londres"}
EXTRA = {  # séances ajoutées à celle du marché, pour les marchés cotés jour et nuit
    "Asie": (TOKYO, "09:00", "14:30"),
    "Londres": (LONDON, "08:00", "13:00"),
    "New York": (NY, "09:30", "15:30"),
}


# --- Règles propres à cette étude (les autres viennent de rules.py) ---

def _day_slices(index: pd.DatetimeIndex) -> list[tuple[int, int]]:
    dates = index.date
    cuts = [0, *(np.flatnonzero(dates[1:] != dates[:-1]) + 1), len(dates)]
    return list(zip(cuts[:-1], cuts[1:]))


def range_breakout(bars: pd.DataFrame, range_bars: int = 1, flat_last: bool = True) -> pd.Series:
    """Cassure de la plage des `range_bars` premières bougies du jour : un seul
    trade par jour, dans le sens de la première sortie, coupé si le prix repasse
    de l'autre côté. Avec une seule bougie, c'est rules.opening_range.
    `flat_last=False` sert au bot en séance, qui coupe lui-même à la clôture."""
    high, low, close = (bars[c].to_numpy() for c in ("high", "low", "close"))
    out = np.zeros(len(bars))
    for a, b in _day_slices(bars.index):
        end = b - 1 if flat_last else b
        if end - a < range_bars + 1:
            continue
        top, bottom = high[a:a + range_bars].max(), low[a:a + range_bars].min()
        side, done = 0.0, False
        for i in range(a + range_bars, end):
            if side == 0.0 and not done:
                side = 1.0 if close[i] > top else -1.0 if close[i] < bottom else 0.0
            elif (side > 0 and close[i] < bottom) or (side < 0 and close[i] > top):
                side, done = 0.0, True
            out[i] = side
    return pd.Series(out, index=bars.index)


def open_drive(bars: pd.DataFrame, flat_last: bool = True) -> pd.Series:
    """Le sens pris depuis la clôture de la séance précédente jusqu'à la fin de la
    première bougie est gardé toute la séance, à plat sur la dernière bougie.
    `flat_last=False` sert au bot en séance, qui coupe lui-même à la clôture."""
    close = bars["close"].to_numpy()
    out = np.zeros(len(bars))
    previous = None
    for a, b in _day_slices(bars.index):
        if previous is not None and (b - a >= 3 or not flat_last):
            out[a:b - 1 if flat_last else b] = np.sign(close[a] / previous - 1)
        previous = close[b - 1]
    return pd.Series(out, index=bars.index)


def channel(bars: pd.DataFrame, entry: int = 48, exit_: int = 24) -> pd.Series:
    """Cassure de canal dans les deux sens : entrée au-delà de l'extrême des
    `entry` bougies précédentes, sortie au-delà de l'extrême opposé des `exit_` précédentes."""
    close = bars["close"].to_numpy()
    top = bars["high"].rolling(entry).max().shift(1).to_numpy()
    bottom = bars["low"].rolling(entry).min().shift(1).to_numpy()
    leave_long = bars["low"].rolling(exit_).min().shift(1).to_numpy()
    leave_short = bars["high"].rolling(exit_).max().shift(1).to_numpy()
    out = np.zeros(len(bars))
    held = 0.0
    for i in range(len(bars)):
        if (held > 0 and close[i] < leave_long[i]) or (held < 0 and close[i] > leave_short[i]):
            held = 0.0
        if held == 0.0:
            held = 1.0 if close[i] > top[i] else -1.0 if close[i] < bottom[i] else 0.0
        out[i] = held
    return pd.Series(out, index=bars.index)


def ema_cross(bars: pd.DataFrame, fast: int = 12, slow: int = 48) -> pd.Series:
    """Acheteur quand la moyenne courte est au-dessus de la longue, vendeur sinon."""
    close = bars["close"]
    position = np.sign(close.ewm(span=fast, adjust=False).mean() - close.ewm(span=slow, adjust=False).mean())
    position.iloc[:slow] = 0.0
    return position


def band_fade(bars: pd.DataFrame, window: int = 48, width: float = 2.0) -> pd.Series:
    """Retour à la moyenne : contre le mouvement quand le cours sort de la bande à
    `width` écarts-types autour de la moyenne de `window` bougies, sortie à la moyenne."""
    close = bars["close"]
    mean = close.rolling(window).mean()
    deviation = close.rolling(window).std()
    c, m = close.to_numpy(), mean.to_numpy()
    hi, lo = (mean + width * deviation).to_numpy(), (mean - width * deviation).to_numpy()
    out = np.zeros(len(bars))
    held = 0.0
    for i in range(len(bars)):
        if (held > 0 and c[i] >= m[i]) or (held < 0 and c[i] <= m[i]):
            held = 0.0
        if held == 0.0:
            held = 1.0 if c[i] < lo[i] else -1.0 if c[i] > hi[i] else 0.0
        out[i] = held
    return pd.Series(out, index=bars.index)


SESSION_RULES = {  # à plat à la fin de la séance
    "Momentum (sortie de la zone de bruit)": rules.noise_area,
    "Contre la sortie de la zone de bruit": lambda b: -rules.noise_area(b),
    "Cassure de la première demi-heure": range_breakout,
    "Sens de l'ouverture gardé toute la séance": open_drive,
    "Contre le sens de l'ouverture": lambda b: -open_drive(b),
    "Première demi-heure reprise sur la dernière": rules.first_to_last,
}
SWING_RULES = {  # tenues la nuit ; fenêtres en bougies par journée de cotation du marché
    "Cassure de canal, un jour / un demi-jour": lambda b, day: channel(b, day, max(day // 2, 2)),
    "Moyennes mobiles, un quart de jour / un jour": lambda b, day: ema_cross(b, max(day // 4, 2), day),
    "Retour à la moyenne, bande de 2 écarts-types sur un jour": lambda b, day: band_fade(b, day),
}


# --- Cours ---

def _clean(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame[~frame.index.duplicated()].sort_index()
    quoted = frame["spread"].where(frame["spread"] > 0)
    return frame.assign(spread=quoted.fillna(quoted.rolling(480, min_periods=1).median()).fillna(quoted.median()).fillna(0.0))


def load_all_hours(epic: str, data_dir: Path = DATA_DIR) -> pd.DataFrame | None:
    path = data_dir / f"{epic}.csv.gz"
    if not path.exists():
        return None
    frame = pd.read_csv(path, index_col=0)
    frame.index = pd.to_datetime(frame.index, utc=True)
    return _clean(frame)


def clock(frame: pd.DataFrame) -> pd.DataFrame:
    """Horloge de cotation : heure de New York avancée de six heures, sans fuseau."""
    out = frame.copy()
    out.index = out.index.tz_convert(NY).tz_localize(None) + SHIFT
    return out[~out.index.duplicated()]


def frames(epic: str, data_dir: Path = DATA_DIR, session_dir: Path = universe.DATA_DIR):
    """Rend (séances, bougies des règles tenues la nuit) pour un marché. Chaque
    séance est un couple (nom, bougies à l'heure locale)."""
    _, _, _, zone, first, last = BY_EPIC[epic]
    full = load_all_hours(epic, data_dir) if epic in ALL_HOURS else None
    if full is None:
        if not (session_dir / f"{epic}.csv").exists():
            return [], None
        home = _clean(universe.load(epic, session_dir))
        return [(HOME[zone], home)], home
    plan = {**EXTRA, HOME[zone]: (zone, first, last)}
    return [(label, full.tz_convert(z).between_time(a, b)) for label, (z, a, b) in plan.items()], clock(full)


def fetch(client, out: Path, now: pd.Timestamp, days: int = 1100, only: list[str] | None = None) -> int:
    out.mkdir(parents=True, exist_ok=True)
    failures = 0
    for epic in ALL_HOURS:
        if only and epic not in only:
            continue
        try:
            frame = client.candles(epic, "MINUTE_30", now - pd.Timedelta(days=days), now)
        except Exception as exc:
            print(f"{epic}: échec ({exc})")
            failures += 1
            continue
        client.misses = {}
        if frame.empty:
            print(f"{epic}: aucune donnée")
            failures += 1
            continue
        frame.index = frame.index.strftime("%Y-%m-%d %H:%M")
        frame.drop(columns=["volume"]).to_csv(out / f"{epic}.csv.gz", float_format="%.7g")
        print(f"{epic}: {len(frame)} bougies, du {frame.index[0]} au {frame.index[-1]}")
    return failures


# --- Mesure ---

def night_carry(position: pd.Series, rates: tuple[float, float]) -> pd.Series:
    """Financement reçu (positif) ou payé (négatif), en fraction de la position,
    à la dernière bougie de chaque journée où une position reste ouverte. Un
    week-end compte pour autant de nuits que de jours de calendrier."""
    dates = pd.Series(position.index.tz_localize(None).normalize(), index=position.index)
    nights = (dates.shift(-1) - dates).dt.days.fillna(0)
    rate = np.where(position > 0, rates[0], np.where(position < 0, rates[1], 0.0)) / 100
    return pd.Series(rate, index=position.index) * nights


def simulate(bars: pd.DataFrame, position: pd.Series, spread_factor: float = 1.0,
             rates: tuple[float, float] | None = None) -> pd.Series:
    """Rendement net par bougie, sans levier. Chaque changement de position paie
    la moitié du spread coté à cette bougie, par unité échangée. Avec `rates`,
    une position gardée la nuit paie ou reçoit le financement."""
    close = bars["close"]
    held = position.reindex(close.index).fillna(0.0)
    earned = close.pct_change().shift(-1).fillna(0.0)
    traded = held.diff().abs()
    traded.iloc[0] = abs(held.iloc[0])
    net = held * earned - traded * (bars["spread"] / close) / 2 * spread_factor
    return net + night_carry(held, rates) if rates else net


def per_day(net: pd.Series) -> pd.Series:
    daily = net.groupby(net.index.date).sum()
    daily.index = pd.to_datetime(daily.index)
    return daily


def _years(daily: pd.Series) -> float:
    return max((daily.index[-1] - daily.index[0]).days / 365.25, 1 / 365.25) if len(daily) else 1.0


def t_stat(daily: pd.Series) -> float:
    deviation = daily.std(ddof=1) if len(daily) > 2 else 0.0
    return float(daily.mean() / deviation * np.sqrt(len(daily))) if deviation > 0 else 0.0


def alpha_t(daily: pd.Series, market: pd.Series) -> float:
    """t du gain qui reste une fois retirée la part expliquée par le sens du marché le même jour."""
    r, m = daily.align(market, join="inner")
    if len(r) < 30 or r.std() == 0:
        return 0.0
    x = np.column_stack([np.ones(len(r)), m.to_numpy()])
    coef, *_ = np.linalg.lstsq(x, r.to_numpy(), rcond=None)
    residual = r.to_numpy() - x @ coef
    variance = residual @ residual / (len(r) - 2) * np.linalg.inv(x.T @ x)[0, 0]
    return float(coef[0] / np.sqrt(variance)) if variance > 0 else 0.0


def evaluate(bars: pd.DataFrame, position: pd.Series, rates: tuple[float, float] | None = None,
             control_from: pd.Timestamp = CONTROL_FROM) -> dict:
    """Mesure une règle : gains par jour à taille fixe (somme des rendements), sur
    la période de sélection puis sur la période de contrôle."""
    close = bars["close"]
    per_trade = trades(close, position)
    changes = position.diff().abs().fillna(position.abs())
    daily = per_day(simulate(bars, position, 1.0, rates))
    doubled = per_day(simulate(bars, position, 2.0, rates))
    if rates:   # tenue la nuit : le marché d'une clôture de journée à la suivante
        market = per_day(close.pct_change().fillna(0.0))
    else:       # en séance : le marché de l'ouverture à la clôture de la séance
        market = close.groupby(close.index.date).last() / bars["open"].groupby(bars.index.date).first() - 1
        market.index = pd.to_datetime(market.index)
    row = {
        "trades": int(len(per_trade)),
        "avg_trade": float(per_trade.mean()) if len(per_trade) else 0.0,
        "win_rate": float((per_trade > 0).mean()) if len(per_trade) else 0.0,
        "paid": float(((bars["spread"] / close) * changes).sum() / max(changes.sum(), 1e-9)),
        "daily": daily,
    }
    for label, keep in (("sel", daily.index < control_from), ("ctl", daily.index >= control_from)):
        part = daily[keep]
        row[f"{label}_days"] = int(len(part))
        row[f"{label}_net"] = float(part.sum())
        row[f"{label}_year"] = float(part.sum() / _years(part))
        row[f"{label}_t"] = t_stat(part)
        row[f"{label}_alpha_t"] = alpha_t(part, market)
        row[f"{label}_net2"] = float(doubled[keep].sum())
    total = daily.cumsum()
    row["fall"] = float((total - total.cummax()).min()) if len(total) else 0.0
    return row


def night_rates(epic: str, path: Path | None = None) -> tuple[float, float]:
    try:
        fee = json.loads((path or universe.DATA_DIR / "marches.json").read_text(encoding="utf-8"))[epic]["frais_nuit"]
        return float(fee["longRate"]), float(fee["shortRate"])
    except (OSError, KeyError, TypeError, ValueError):
        return (-0.02, 0.0)


def run(data_dir: Path = DATA_DIR, session_dir: Path = universe.DATA_DIR, only: list[str] | None = None) -> list[dict]:
    results = []
    for epic, name, kind, *_ in UNIVERSE:
        if only and epic not in only:
            continue
        sessions, swing = frames(epic, data_dir, session_dir)
        for session, bars in sessions:
            if bars["close"].groupby(bars.index.date).ngroups < 120:
                continue
            for label, rule in SESSION_RULES.items():
                results.append({"epic": epic, "name": name, "kind": kind, "session": session, "rule": label, "nights": False,
                                **evaluate(bars, rule(bars))})
        if swing is None or swing["close"].groupby(swing.index.date).ngroups < 120:
            continue
        day = int(swing["close"].groupby(swing.index.date).size().median())
        for label, rule in SWING_RULES.items():
            results.append({"epic": epic, "name": name, "kind": kind, "session": "jour et nuit", "rule": label, "nights": True,
                            **evaluate(swing, rule(swing, day), night_rates(epic))})
    return results


def selected(results: list[dict]) -> list[dict]:
    """Règles retenues sur la seule période de sélection."""
    return [r for r in results if r["sel_alpha_t"] >= T_MIN and r["sel_t"] >= T_MIN and r["sel_net2"] > 0]


def watched(results: list[dict]) -> list[dict]:
    """Règles juste sous la barre sur la période de sélection."""
    kept = {id(r) for r in selected(results)}
    return [r for r in results if id(r) not in kept and min(r["sel_alpha_t"], r["sel_t"]) >= T_WATCH and r["sel_net2"] > 0]


def together(rows: list[dict], control_from: pd.Timestamp = CONTROL_FROM) -> dict | None:
    """Les règles données tenues ensemble, une position de même taille chacune.
    Les gains sont en fraction de la taille d'une position."""
    if not rows:
        return None
    daily = pd.DataFrame({i: r["daily"] for i, r in enumerate(rows)}).fillna(0.0).sum(axis=1).sort_index()
    out = {"rules": len(rows), "daily": daily}
    for label, keep in (("sel", daily.index < control_from), ("ctl", daily.index >= control_from)):
        part = daily[keep]
        out[f"{label}_net"] = float(part.sum())
        out[f"{label}_year"] = float(part.sum() / _years(part))
        out[f"{label}_t"] = t_stat(part)
        total = part.cumsum()
        out[f"{label}_fall"] = float((total - total.cummax()).min()) if len(total) else 0.0
        out[f"{label}_worst_day"] = float(part.min()) if len(part) else 0.0
    return out


def table(results: list[dict]) -> pd.DataFrame:
    keep = ["epic", "name", "kind", "session", "rule", "nights", "trades", "avg_trade", "win_rate", "paid", "sel_days", "sel_net",
            "sel_year", "sel_t", "sel_alpha_t", "sel_net2", "ctl_days", "ctl_net", "ctl_year", "ctl_t", "ctl_alpha_t", "ctl_net2", "fall"]
    return pd.DataFrame([{k: r[k] for k in keep} for r in results])


def to_markdown(results: list[dict]) -> str:
    chosen = sorted(selected(results), key=lambda r: -r["sel_alpha_t"])
    held = [r for r in chosen if r["ctl_net"] > 0]
    everything = table(results)
    markets = everything["epic"].nunique()
    lines = [
        "# Tour des marchés : des règles de day trading classiques, choisies sur 2024-2025 et vérifiées sur 2026",
        "",
        f"{len(results)} combinaisons : {len(SESSION_RULES)} règles tenues en séance et {len(SWING_RULES)} règles tenues la nuit, sur {markets} marchés "
        "de Capital.com (indices, matières premières, devises, crypto, actions américaines), bougies de 30 minutes depuis janvier 2024. "
        "Les marchés cotés jour et nuit sont testés sur trois séances : Asie, Londres, New York.",
        "",
        "Taille fixe, sans levier : les gains sont en pourcentage de la position, additionnés. Ordres au cours de clôture de la bougie, "
        "spread coté à cette bougie déduit à chaque entrée et sortie, financement de Capital.com déduit pour les positions gardées la nuit.",
        "",
        f"Une règle est retenue si, sur 2024-2025 seulement, son gain net a un t d'au moins {num(T_MIN, 0)}, garde ce t une fois retirée "
        "la part due au sens du marché, et reste positif avec un spread doublé. 2026 n'a pas servi à choisir : c'est le contrôle.",
        "",
        "## Ce qui passe la sélection, et ce que ça donne en 2026",
        "",
    ]
    if chosen:
        lines += [
            "| Marché | Séance | Règle | Trades | Gain moyen par trade, avant frais | Spread payé | 2024-2025, par an | t | t hors sens du marché | 2026 | t 2026 | 2026, spread doublé |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for r in chosen:
            lines.append(
                f"| {r['name']} | {r['session']} | {r['rule']} | {r['trades']} | {pct(r['avg_trade'], 3)} | {num(r['paid'] * 100, 3)} % | "
                f"{pct(r['sel_year'])} | {num(r['sel_t'])} | {num(r['sel_alpha_t'])} | {pct(r['ctl_net'])} | {num(r['ctl_t'])} | {pct(r['ctl_net2'])} |"
            )
        by_luck = len(results) * 0.023
        lines += [
            "",
            f"Combinaisons retenues : {len(chosen)} sur {len(results)}. Sans frais et sans aucun avantage, le hasard seul en ferait passer "
            f"environ {num(by_luck, 0)} (2,3 % dépassent t = 2) ; les frais tirent tout vers le bas. "
            f"Encore positives en 2026 : {len(held)} sur {len(chosen)}.",
        ]
    else:
        lines += ["Aucune combinaison ne passe la sélection."]
    everyone_ctl = float(everything["ctl_net"].mean())
    lines += [
        "",
        f"Repère : la moyenne des {len(results)} combinaisons en 2026, retenues ou non, est de {pct(everyone_ctl)}, "
        f"et {(everything['ctl_net'] > 0).mean() * 100:.0f} % sont positives.",
    ]
    near = sorted(watched(results), key=lambda r: -r["sel_t"])
    if near:
        lines += [
            "",
            "## Juste sous la barre",
            "",
            f"Même filtre avec un t d'au moins {num(T_WATCH)} au lieu de {num(T_MIN, 0)}. Ce seuil a été fixé après avoir lu les résultats : "
            "c'est une liste à surveiller, moins solide que la sélection.",
            "",
            "| Marché | Séance | Règle | Trades | Gain moyen par trade, avant frais | Spread payé | 2024-2025, par an | t | 2026 | t 2026 | 2026, spread doublé |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for r in near:
            lines.append(
                f"| {r['name']} | {r['session']} | {r['rule']} | {r['trades']} | {pct(r['avg_trade'], 3)} | {num(r['paid'] * 100, 3)} % | "
                f"{pct(r['sel_year'])} | {num(r['sel_t'])} | {pct(r['ctl_net'])} | {num(r['ctl_t'])} | {pct(r['ctl_net2'])} |"
            )
    lines += ["", "## Tenues ensemble", ""]
    book = together(chosen + near)
    if book:
        money = lambda value: f"{value * POSITION:+,.0f} €".replace(",", " ")
        lines += [
            f"Les {book['rules']} règles ci-dessus (retenues et juste sous la barre), une position de {f'{POSITION:,}'.replace(',', ' ')} € "
            "chacune, sans rien réinvestir. Elles ne sont pas toutes en position en même temps.",
            "",
            "| Période | Gain | Par an | t | Pire baisse | Pire journée |",
            "| --- | --- | --- | --- | --- | --- |",
            f"| 2024-2025 (a servi à choisir : flatteur par construction) | {money(book['sel_net'])} | {money(book['sel_year'])} | {num(book['sel_t'])} | {money(book['sel_fall'])} | {money(book['sel_worst_day'])} |",
            f"| 2026 (contrôle) | {money(book['ctl_net'])} | {money(book['ctl_year'])} | {num(book['ctl_t'])} | {money(book['ctl_fall'])} | {money(book['ctl_worst_day'])} |",
        ]
    else:
        lines += ["Rien à tenir ensemble."]
    lines += ["", "## Par règle, tous marchés confondus", "",
              "| Règle | Combinaisons | Retenues | t médian 2024-2025 | Gain moyen 2024-2025, par an | Gain moyen 2026 | Positives en 2026 |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    picked = {(r["epic"], r["session"], r["rule"]) for r in chosen}
    for rule, group in everything.groupby("rule", sort=False):
        count = sum((e, s, rule) in picked for e, s in zip(group["epic"], group["session"]))
        lines.append(f"| {rule} | {len(group)} | {count} | {num(float(group['sel_t'].median()))} | {pct(float(group['sel_year'].mean()))} | "
                     f"{pct(float(group['ctl_net'].mean()))} | {(group['ctl_net'] > 0).mean() * 100:.0f} % |")
    lines += ["", "## Par famille de marchés", "",
              "| Famille | Combinaisons | Retenues | Gain moyen 2024-2025, par an | Gain moyen 2026 | Positives en 2026 |",
              "| --- | --- | --- | --- | --- | --- |"]
    for kind, group in everything.groupby("kind", sort=False):
        count = sum((e, s, r) in picked for e, s, r in zip(group["epic"], group["session"], group["rule"]))
        lines.append(f"| {kind} | {len(group)} | {count} | {pct(float(group['sel_year'].mean()))} | {pct(float(group['ctl_net'].mean()))} | "
                     f"{(group['ctl_net'] > 0).mean() * 100:.0f} % |")
    lines += [
        "",
        "## Limites",
        "",
        "- Trois ans de cours seulement, dont onze mois de contrôle. Un contrôle positif sur onze mois reste un indice, pas une preuve.",
        "- Les ordres sont supposés exécutés au cours de clôture de la bougie. Sur le premier trade réel de la démo (US Tech 100, 9 déc. 2026), "
        "l'écart entre prix décidé et prix obtenu a coûté 0,10 % sur l'aller-retour, plus que le spread coté.",
        "- Le stop garanti exigé sur le compte, et sa prime quand il est touché, ne sont pas simulés.",
        "- Les règles sont celles qu'on trouve décrites partout, avec un seul réglage chacune. D'autres réglages donneraient d'autres chiffres ; "
        "les essayer tous puis garder le meilleur fabriquerait un résultat flatteur.",
        "- Le détail des combinaisons est dans fast/data/tour/resultats.csv.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["fetch", "backtest"], default="backtest")
    parser.add_argument("--data", default=str(DATA_DIR))
    parser.add_argument("--only", default="", help="epics séparés par des virgules")
    args = parser.parse_args()
    data_dir = Path(args.data)
    only = [e for e in args.only.split(",") if e]
    if args.mode == "fetch":
        client = universe._client(dict(os.environ))
        if client is None:
            print("Clé démo Capital.com absente des secrets")
            return 1
        return 1 if fetch(client, data_dir, pd.Timestamp.now(tz="UTC").floor("h"), only=only or None) else 0
    results = run(data_dir, only=only or None)
    if not results:
        print("Aucun cours à tester")
        return 1
    data_dir.mkdir(parents=True, exist_ok=True)
    table(results).to_csv(data_dir / "resultats.csv", index=False, float_format="%.6g")
    text = to_markdown(results)
    OUT.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
