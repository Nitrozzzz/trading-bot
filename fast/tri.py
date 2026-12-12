"""Explorateur « Tri » : ne trader que les actions en mouvement, comme le fait un day trader le matin.

Usage : python -m fast.tri --mode fetch|study [--top 400] [--months 24]

  fetch  bougies journalières de toutes les actions de Capital.com, choix des plus liquides,
         puis leurs bougies de 30 minutes (lecture seule)
  study  le tri rejoué jour par jour sur ces bougies, et ce qu'il aurait rapporté

Chaque jour, une demi-heure après l'ouverture, un day trader ne regarde que quelques
actions : celles qui ont ouvert loin de leur clôture de la veille et celles où le
volume est anormal. Ici le même tri est refait pour chaque séance de l'historique,
avec ce qui était connu à ce moment-là seulement :

  écart    ouverture par rapport à la clôture de la veille
  volume   volume de la première demi-heure, rapporté à sa moyenne des 14 séances d'avant
           (le volume est celui des clients de Capital.com, pas celui de la bourse)

Puis trois façons de trader les actions triées, de la fin de la première demi-heure
à la clôture (ou deux heures) : dans le sens de la première demi-heure, dans le sens
de l'écart, ou à la cassure du plus haut ou du plus bas de la première demi-heure
(stop au milieu, objectif à une fois le risque). Chaque façon est aussi mesurée sur
toutes les actions, sans tri : c'est la différence qui dit si trier sert à quelque chose.

L'écart achat-vente est payé à l'entrée et à la sortie. Mêmes garde-fous que le banc
d'essai (fast/lab.py) : choix sur les deux premiers tiers de la période, vérification
sur le dernier. Lecture seule : aucun ordre.
"""

from __future__ import annotations

import argparse
import json
import os
import threading
import time
from pathlib import Path

import numpy as np
import pandas as pd

from . import explore, lab
from .capital import CapitalClient, CapitalError

ROOT = explore.ROOT
DATA_DIR = ROOT / "data" / "tri"                 # bougies : hors du dépôt
REPORT = ROOT / "RESULTATS-tri.md"
TABLE = ROOT / "data" / "labo" / "tri.csv"
KEPT = ["open", "high", "low", "close", "volume", "spread"]
# Séance de la bourse d'origine, d'après la devise de l'action : fuseau, première bougie, dernière bougie.
SESSIONS = {"USD": ("America/New_York", "09:30", "15:30"), "EUR": ("Europe/Paris", "09:00", "17:00"),
            "GBP": ("Europe/London", "08:00", "16:00"), "GBX": ("Europe/London", "08:00", "16:00")}
MAX_SPREAD = 0.005     # comme les ordres réels de l'explorateur : pas d'action à plus de 0,5 % d'écart achat-vente
MIN_PRICE = 3.0
LOOKBACK = 14          # séances d'avant qui donnent le volume habituel de la première demi-heure
MIN_GAP = 0.02         # écart à l'ouverture d'au moins 2 %
MIN_RVOL = 2.0         # volume d'au moins deux fois l'habituel
TOPS = [5, 10, 20]     # nombre d'actions gardées par jour
SORTS = {"volume": "volume anormal", "ecart": "écart à l'ouverture", "les deux": "écart et volume", "aucun": "sans tri"}


# --- Cours -----------------------------------------------------------------------

def _clients(workers: int) -> list | None:
    keys = [os.environ.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
    return [CapitalClient(*keys, account=None) for _ in range(max(1, workers))] if all(keys) else None


def shared(clients: list, jobs: list, work, budget_minutes: float | None = None, stagger: float = 2.0, retry_wait: float = 10.0) -> list:
    """Répartit des tâches entre plusieurs clients, chacun dans son fil. Rend les tâches non commencées faute de temps."""
    lock, began, left = threading.Lock(), time.monotonic(), []
    jobs = list(jobs)

    def loop(client) -> None:
        while True:
            with lock:
                if not jobs:
                    return
                job = jobs.pop(0)
                if budget_minutes is not None and time.monotonic() - began > budget_minutes * 60:
                    left.append(job)
                    continue
            for attempt in (1, 2, 3):   # une coupure réseau ne doit pas arrêter des heures de lecture
                try:
                    work(client, job)
                    break
                except CapitalError as exc:
                    print(f"{job} : {exc}")
                    break
                except Exception as exc:
                    print(f"{job} : {type(exc).__name__} {exc} (essai {attempt} sur 3)")
                    time.sleep(retry_wait * attempt)

    threads = [threading.Thread(target=loop, args=(client,)) for client in clients]
    for thread in threads:
        thread.start()
        if len(threads) > 1:
            time.sleep(stagger)
    for thread in threads:
        thread.join()
    return left


def save(frame: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    frame[KEPT].to_csv(path, compression="gzip", float_format="%.7g")


def read(path: Path) -> pd.DataFrame:
    frame = pd.read_csv(path, index_col=0)
    frame.index = pd.to_datetime(frame.index, utc=True)
    return clean(frame)


def clean(frame: pd.DataFrame) -> pd.DataFrame:
    """Bougies en ordre, sans doublon, et sans écart achat-vente négatif (le flux en donne parfois)."""
    frame = frame[~frame.index.duplicated()].sort_index()
    return frame.assign(spread=frame["spread"].clip(lower=0))


def pick(daily_dir: Path, top: int) -> list[str]:
    """Les actions les plus liquides : cotées depuis un an au moins, au-dessus de 3 dans leur devise, classées par
    écart achat-vente médian des 60 dernières séances. L'écart est le coût de chaque trade : c'est lui qui trie."""
    found = []
    for path in sorted(daily_dir.glob("*.csv.gz")):
        frame = read(path)
        recent = frame[(frame["close"] > 0) & (frame["spread"] > 0)].tail(60)
        if len(frame) < 250 or len(recent) < 40 or recent["close"].median() < MIN_PRICE or (recent["volume"] <= 0).mean() > 0.2:
            continue
        found.append((float((recent["spread"] / recent["close"]).median()), path.name[:-len(".csv.gz")]))
    return [epic for cost, epic in sorted(found)[:top] if cost <= MAX_SPREAD]


def fetch(clients: list, out: Path, now: pd.Timestamp, top: int = 400, months: int = 24, budget_minutes: float | None = None,
          stagger: float = 2.0) -> int:
    """Trois étapes, chacune reprise là où elle s'était arrêtée : bougies journalières de toutes les actions, fiche
    des plus liquides (devise, donc séance), puis leurs bougies de 30 minutes."""
    out.mkdir(parents=True, exist_ok=True)
    start = (now - pd.DateOffset(months=months)).floor("D")
    listed = sorted({row["epic"] for row in clients[0].all_markets() if row.get("instrumentType") == "SHARES" and row.get("epic")})
    print(f"{len(listed)} actions chez Capital.com")

    def daily(client, epic):
        bars = client.candles(epic, "DAY", start - pd.Timedelta(days=30), now)
        if len(bars):
            save(bars, out / "jour" / f"{epic}.csv.gz")

    todo = [epic for epic in listed if not (out / "jour" / f"{epic}.csv.gz").exists()]
    left = shared(clients, todo, daily, budget_minutes, stagger)
    print(f"Bougies journalières : {len(list((out / 'jour').glob('*.csv.gz')))} actions, {len(left)} restent")
    if left:
        return 0
    chosen = pick(out / "jour", top)
    cards_path = out / "marches.json"
    cards = json.loads(cards_path.read_text(encoding="utf-8")) if cards_path.exists() else {}
    lock = threading.Lock()

    def card(client, epic):
        details = client.market(epic) or {}
        instrument = details.get("instrument") or {}
        with lock:
            cards[epic] = {"nom": instrument.get("name"), "devise": instrument.get("currency"), "type": instrument.get("type")}

    shared(clients, [epic for epic in chosen if epic not in cards], card, budget_minutes, stagger)
    cards_path.write_text(json.dumps(cards, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    kept = [epic for epic in chosen if (cards.get(epic) or {}).get("devise") in SESSIONS]
    print(f"{len(chosen)} actions sous {MAX_SPREAD * 100:g} % d'écart, dont {len(kept)} sur une séance connue : "
          f"{pd.Series([cards[e]['devise'] for e in kept]).value_counts().to_dict()}")

    def half_hours(client, epic):
        bars = client.candles(epic, "MINUTE_30", start, now)
        if len(bars):
            save(bars, out / "30min" / f"{epic}.csv.gz")
            print(f"{epic} : {len(bars)} bougies de 30 minutes du {bars.index[0]:%Y-%m-%d} au {bars.index[-1]:%Y-%m-%d}")

    todo = [epic for epic in kept if not (out / "30min" / f"{epic}.csv.gz").exists()]
    left = shared(clients, todo, half_hours, budget_minutes, stagger)
    print(f"Bougies de 30 minutes : {len(list((out / '30min').glob('*.csv.gz')))} actions, {len(left)} restent")
    return 0


def load(data_dir: Path = DATA_DIR) -> dict[str, tuple[pd.DataFrame, str]]:
    """Bougies de 30 minutes de chaque action choisie, avec sa devise."""
    cards_path = data_dir / "marches.json"
    cards = json.loads(cards_path.read_text(encoding="utf-8")) if cards_path.exists() else {}
    out = {}
    for path in sorted((data_dir / "30min").glob("*.csv.gz")):
        epic = path.name[:-len(".csv.gz")]
        currency = (cards.get(epic) or {}).get("devise")
        if currency in SESSIONS:
            out[epic] = (read(path), currency)
    return out


# --- Le tri, séance par séance -------------------------------------------------------

def sessions(frame: pd.DataFrame, currency: str) -> pd.DataFrame | None:
    """Une ligne par séance complète d'une action : ce qui est connu à la fin de la première demi-heure (écart à
    l'ouverture, volume, plus haut et plus bas), et ce qui se passe ensuite (cours de chaque demi-heure, clôture)."""
    zone, first, last = SESSIONS[currency]
    frame = clean(frame)
    local = frame[(frame["close"] > 0) & ~lab.spikes(frame["close"].to_numpy())].tz_convert(zone).between_time(first, last)
    if local.empty:
        return None
    opening = pd.Timestamp(first)
    slot = ((local.index.hour * 60 + local.index.minute) - (opening.hour * 60 + opening.minute)) // 30
    day = local.index.tz_localize(None).normalize()
    slots = int(slot.max()) + 1
    wide = {name: pd.Series(local[name].to_numpy(), index=pd.MultiIndex.from_arrays([day, slot])).unstack().reindex(columns=range(slots))
            for name in KEPT}
    whole = wide["close"].notna().sum(axis=1) >= slots - 1         # une séance trouée ne compte pas
    whole &= wide["close"][0].notna() & wide["close"][slots - 1].notna()
    out = pd.DataFrame({"open": wide["open"][0], "high": wide["high"][0], "low": wide["low"][0], "first": wide["close"][0],
                        "volume": wide["volume"][0], "spread": wide["spread"][0] / wide["close"][0],
                        "close": wide["close"][slots - 1], "spread_out": wide["spread"][slots - 1] / wide["close"][slots - 1]})[whole]
    if len(out) < LOOKBACK + 2:
        return None
    two_hours = min(4, slots - 1)                                 # deux heures après l'entrée, ou la clôture si elle vient avant
    out["later"] = wide["close"][two_hours][whole]
    out["spread_later"] = (wide["spread"][two_hours] / wide["close"][two_hours])[whole]
    out["gap"] = out["open"] / out["close"].shift(1) - 1
    out["rvol"] = out["volume"] / out["volume"].rolling(LOOKBACK).mean().shift(1)
    out["turn"] = out["first"] / out["open"] - 1
    # La cassure : première demi-heure suivante qui sort de la plage de la première. Stop au milieu, objectif à une fois le risque.
    highs, lows, closes = (wide[name][whole].to_numpy()[:, 1:] for name in ("high", "low", "close"))
    spreads = (wide["spread"][whole] / wide["close"][whole]).to_numpy()[:, 1:]
    out["breakout"], out["breakout_cost"], out["breakout_open"] = breakouts(out["high"].to_numpy(), out["low"].to_numpy(), highs, lows, closes, spreads)
    return out.dropna(subset=["gap", "rvol", "later"])


def breakouts(top: np.ndarray, bottom: np.ndarray, highs: np.ndarray, lows: np.ndarray, closes: np.ndarray, spreads: np.ndarray):
    """Résultat brut de la cassure de la plage de la première demi-heure, séance par séance (NaN : pas de cassure).
    Entrée au niveau cassé. Dans la bougie d'entrée, l'ordre des cours n'est pas connu : le stop et l'objectif ne
    comptent qu'à partir de la bougie suivante, et quand les deux sont touchés dans la même, le stop passe d'abord.
    Rend aussi l'écart payé, et le résultat de la variante sans objectif (stop ou clôture)."""
    n, width = highs.shape
    result, cost, open_ended = np.full(n, np.nan), np.full(n, np.nan), np.full(n, np.nan)
    middle = (top + bottom) / 2
    for i in range(n):
        if not np.isfinite(top[i]) or top[i] <= bottom[i]:
            continue
        up, down = np.flatnonzero(highs[i] > top[i]), np.flatnonzero(lows[i] < bottom[i])
        first_up, first_down = (up[0] if len(up) else width), (down[0] if len(down) else width)
        if first_up == first_down:        # aucune cassure, ou les deux côtés dans la même demi-heure : pas de trade
            continue
        way, at, entry = (1, first_up, top[i]) if first_up < first_down else (-1, first_down, bottom[i])
        risk = abs(entry - middle[i])
        stop, target = middle[i], entry + way * risk
        leave = leave_open = closes[i][~np.isnan(closes[i])][-1]
        hit = hit_open = False
        for j in range(at + 1, width):
            if np.isnan(highs[i, j]):
                continue
            stopped = lows[i, j] <= stop if way > 0 else highs[i, j] >= stop
            reached = highs[i, j] >= target if way > 0 else lows[i, j] <= target
            if stopped and not hit_open:
                leave_open, hit_open = stop, True
            if not hit and (stopped or reached):
                leave, hit = (stop if stopped else target), True
            if hit and hit_open:
                break
        result[i] = way * (leave / entry - 1)
        open_ended[i] = way * (leave_open / entry - 1)
        paid = spreads[i][~np.isnan(spreads[i])]
        cost[i] = (spreads[i, at] if np.isfinite(spreads[i, at]) else paid[-1]) / 2 + paid[-1] / 2
    return result, cost, open_ended


def table(stocks: dict[str, tuple[pd.DataFrame, str]]) -> pd.DataFrame:
    """Toutes les séances de toutes les actions, avec leur rang du jour pour chaque tri."""
    parts = []
    for epic, (frame, currency) in stocks.items():
        days = sessions(frame, currency)
        if days is not None and len(days):
            parts.append(days.assign(epic=epic, currency=currency, day=days.index))
    if not parts:
        return pd.DataFrame()
    all_days = pd.concat(parts, ignore_index=True)
    all_days = all_days[(all_days["spread"] <= MAX_SPREAD) & (all_days["open"] >= MIN_PRICE) & (all_days["volume"] > 0)]
    group = all_days.groupby(["day", "currency"])
    gap, rvol = all_days["gap"].abs(), all_days["rvol"]
    all_days["rank_volume"] = rvol.where(rvol >= MIN_RVOL).groupby([all_days["day"], all_days["currency"]]).rank(ascending=False)
    all_days["rank_ecart"] = gap.where(gap >= MIN_GAP).groupby([all_days["day"], all_days["currency"]]).rank(ascending=False)
    all_days["rank_les deux"] = rvol.where((rvol >= MIN_RVOL) & (gap >= MIN_GAP)).groupby([all_days["day"], all_days["currency"]]).rank(ascending=False)
    all_days["listed"] = group["epic"].transform("size")
    return all_days


def ways(days: pd.DataFrame) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """Chaque façon de trader : (résultat brut, écart payé) par séance, NaN quand elle ne trade pas."""
    turn, gap = np.sign(days["turn"].to_numpy()), np.sign(days["gap"].to_numpy())
    to_close = days["close"].to_numpy() / days["first"].to_numpy() - 1
    to_later = days["later"].to_numpy() / days["first"].to_numpy() - 1
    cost_close = (days["spread"].to_numpy() + days["spread_out"].to_numpy()) / 2
    cost_later = (days["spread"].to_numpy() + days["spread_later"].to_numpy()) / 2
    blank = lambda sign, value: np.where(sign != 0, sign * value, np.nan)
    return {
        "sens de la première demi-heure, jusqu'à la clôture": (blank(turn, to_close), cost_close),
        "sens de la première demi-heure, deux heures": (blank(turn, to_later), cost_later),
        "sens de l'écart, jusqu'à la clôture": (blank(gap, to_close), cost_close),
        "sens de l'écart, deux heures": (blank(gap, to_later), cost_later),
        "cassure de la première demi-heure, objectif à une fois le risque": (days["breakout"].to_numpy(), days["breakout_cost"].to_numpy()),
        "cassure de la première demi-heure, sans objectif": (days["breakout_open"].to_numpy(), days["breakout_cost"].to_numpy()),
    }


def study(days: pd.DataFrame, control_from: pd.Timestamp | None = None) -> tuple[pd.DataFrame, dict]:
    """Chaque tri, chaque nombre d'actions gardées, chaque façon de trader, dans les deux sens. Le t compte les
    trades d'un même jour comme un seul essai."""
    first, last = days["day"].min(), days["day"].max()
    cut = control_from if control_from is not None else first + (last - first) * 2 / 3
    minute = days["day"].to_numpy().astype("datetime64[m]").astype(np.int64)
    cut_minute = int(pd.Timestamp(cut).timestamp()) // 60
    rows = []
    for name, (gross, cost) in ways(days).items():
        for sort in SORTS:
            for top in (TOPS if sort != "aucun" else [0]):
                chosen = np.isfinite(gross) & np.isfinite(cost)
                if sort != "aucun":
                    chosen &= (days[f"rank_{sort}"] <= top).to_numpy()
                if not chosen.any():
                    continue
                for side, label in ((1, "suivre"), (-1, "contre")):
                    if side < 0 and name.startswith("cassure"):
                        continue          # prendre une cassure à contre-pied est une autre règle, pas son miroir
                    result = side * gross[chosen] - cost[chosen]
                    rows.append({"tri": sort, "gardees": top, "facon": name, "sens": label,
                                 "brut_pct": float((side * gross[chosen]).mean() * 100), "cout_pct": float(cost[chosen].mean() * 100),
                                 **lab.measure(minute[chosen], result, cut_minute)})
    out = pd.DataFrame(rows)
    if len(out):
        out = lab.verdicts(out)
        # Ce que le tri ajoute : le net de la variante moins celui de la même façon de trader sans tri.
        plain = out[out["tri"] == "aucun"].set_index(["facon", "sens"])
        for label in ("sel", "ctl"):
            out[f"{label}_gain_tri"] = out[f"{label}_net"] - [plain[f"{label}_net"].get((f, s), np.nan) for f, s in zip(out["facon"], out["sens"])]
    return out, {"first": first, "cut": pd.Timestamp(cut), "last": last, "stocks": int(days["epic"].nunique()), "days": int(days["day"].nunique()),
                 "currencies": days.groupby("currency")["epic"].nunique().to_dict()}


def to_markdown(result: pd.DataFrame, info: dict, days: pd.DataFrame) -> str:
    fr = explore._fr
    lines = ["# Explorateur « Tri » : ne trader que les actions en mouvement", ""]
    if result.empty:
        return "\n".join(lines + ["Aucune séance à trier.", ""])
    odds = lab.chance(result[result["tri"] != "aucun"])
    per_day = days.groupby("day").agg(volume=("rank_volume", "count"), ecart=("rank_ecart", "count"), both=("rank_les deux", "count"))
    lines += [
        f"{info['stocks']} actions parmi les plus liquides de Capital.com ({', '.join(f'{n} en {c}' for c, n in sorted(info['currencies'].items()))}), "
        f"bougies de 30 minutes, {info['days']} séances du {info['first']:%d/%m/%Y} au {info['last']:%d/%m/%Y}. Sélection jusqu'au "
        f"{info['cut']:%d/%m/%Y}, contrôle ensuite.",
        "",
        f"Chaque jour, à la fin de la première demi-heure de la séance : écart de l'ouverture par rapport à la clôture de la veille "
        f"(au moins {MIN_GAP * 100:g} %), volume de cette demi-heure rapporté à sa moyenne des {LOOKBACK} séances d'avant (au moins "
        f"{MIN_RVOL:g} fois). En moyenne par jour : {fr(per_day['volume'].mean(), 1, False)} actions au volume anormal, "
        f"{fr(per_day['ecart'].mean(), 1, False)} avec un écart, {fr(per_day['both'].mean(), 1, False)} avec les deux. Le volume est celui "
        "des clients de Capital.com, pas celui de la bourse.",
        "",
        "Entrée à la fin de la première demi-heure, écart achat-vente payé à l'entrée et à la sortie, rien gardé la nuit. « Ce que le tri "
        "ajoute » est le net de la ligne moins le net de la même façon de trader sur toutes les actions, sans tri.",
        "",
        f"{odds['jugees']} variantes jugées. Retenues sur la sélection (t d'au moins {fr(lab.SELECT_T, 0, False)}) : {odds['retenues']}, "
        f"pour {fr(odds['hasard_retenues'], 1, False)} attendue par hasard. Confirmées sur le contrôle (t d'au moins "
        f"{fr(lab.CONTROL_T, 0, False)}) : {odds['confirmees']}.",
        "",
    ]
    head = ["| Tri | Gardées par jour | Sens | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Ce que le tri ajoute (sélection, contrôle) | Verdict |",
            "|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|"]
    for name in result["facon"].drop_duplicates():
        part = result[result["facon"] == name].sort_values(["tri", "gardees", "sens"], key=lambda s: s.map({"aucun": "0"}).fillna(s.astype(str)) if s.name == "tri" else s)
        lines += [f"## {name[0].upper()}{name[1:]}", "", *head]
        for r in part.to_dict("records"):
            verdict = "repère" if r["tri"] == "aucun" else "confirmée" if r["confirmee"] else "pas confirmée" if r["retenue"] else "non retenue"
            added = "" if r["tri"] == "aucun" else f"{fr(r['sel_gain_tri'])} %, {fr(r['ctl_gain_tri'])} %"
            lines.append(f"| {SORTS[r['tri']]} | {r['gardees'] or 'toutes'} | {r['sens']} | {r['sel_trades'] + r['ctl_trades']} | {fr(r['brut_pct'])} % | "
                         f"{fr(r['cout_pct'], 3, False)} % | {fr(r['sel_net'])} % | {fr(r['sel_t'], 1)} | {fr(r['ctl_net'])} % | {fr(r['ctl_t'], 1)} | {added} | {verdict} |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["fetch", "study"], default="study")
    parser.add_argument("--top", type=int, default=400)
    parser.add_argument("--months", type=int, default=24)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--budget", type=float, default=None, help="minutes au bout desquelles plus rien n'est commencé (mode fetch)")
    parser.add_argument("--data", default=str(DATA_DIR))
    args = parser.parse_args()
    data = Path(args.data)
    if args.mode == "fetch":
        clients = _clients(args.workers)
        if clients is None:
            print("Clé démo Capital.com absente des secrets")
            return 1
        return fetch(clients, data, pd.Timestamp.now(tz="UTC").floor("min"), args.top, args.months, args.budget)
    stocks = load(data)
    if not stocks:
        print("Aucune bougie à trier dans", data)
        return 1
    days = table(stocks)
    result, info = study(days)
    text = to_markdown(result, info, days)
    REPORT.write_text(text, encoding="utf-8")
    TABLE.parent.mkdir(parents=True, exist_ok=True)
    result.round(4).to_csv(TABLE, index=False)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
