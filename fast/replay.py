"""Rejoue les idées de l'explorateur sur l'historique à la minute.

Usage : python -m fast.replay --mode fetch|run [--months 3] [--only EPICS] [--data DOSSIER] [--dear]

  fetch  télécharge les cours à la minute des marchés de la liste (lecture seule)
  run    rejoue les idées minute par minute et écrit le classement
  --dear rejoue un échantillon de marchés chers, sans plafond d'écart, avec son rapport et ses bilans à part

Attendre des semaines de trades en direct pour juger une idée est lent. Ici le
même code que l'explorateur (fast/explore.py, mêmes idées, mêmes seuils, même
écart payé) relit plusieurs mois de cours, sur une quarantaine de marchés
parmi les plus traités de chaque classe d'actifs. Une journée va de 8 h à
22 h 10, heure de Paris, comme en direct, et tout est fermé le soir.

Ce que le rejeu ne dit pas : l'écart entre le prix noté et le prix servi (seuls
les ordres réels le mesurent), et ce que donnent les milliers de marchés peu
traités que l'explorateur suit aussi en direct. Le classement est coupé en deux
moitiés de période : une idée qui ne gagne que sur l'une des deux n'a rien montré.

La section « Erreurs » recoupe chaque idée selon le contexte noté à l'entrée du trade (écart, moment de la journée,
taille du mouvement, sens du jour) : les contextes où une idée gagne sont choisis sur la première moitié et vérifiés
sur la seconde. La revue en direct (fast/explore.py) lit ce tableau pour dire si ses propres pistes tiennent.
"""

from __future__ import annotations

import argparse
import json
import os
import threading
import time
from datetime import datetime, time as clock_time, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

from . import exits, explore
from .capital import CapitalClient, CapitalError

PARIS = explore.PARIS
DATA_DIR = explore.ROOT / "data" / "replay"          # cours à la minute : hors du dépôt
REPORT = explore.ROOT / "RESULTATS-exploration-historique.md"
EXITS_REPORT = explore.ROOT / "RESULTATS-sorties.md"
SUMMARY = explore.ROOT / "data" / "exploration-historique.csv"
STALE_MINUTES = 10     # sans cours depuis plus longtemps : marché compté fermé
MARKETS = [
    "US100", "US500", "US30", "RTY", "DE40", "FR40", "UK100", "EU50", "J225", "HK50",
    "EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "EURGBP", "EURJPY", "GBPJPY", "NZDUSD",
    "GOLD", "SILVER", "OIL_CRUDE", "OIL_BRENT", "NATURALGAS", "COPPER", "PLATINUM",
    "BTCUSD", "ETHUSD", "SOLUSD", "XRPUSD",
    "NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "META", "GOOGL", "AMD", "PLTR", "COIN", "MSTR", "NFLX",
]


KEPT = ["open", "high", "low", "close", "volume", "spread"]   # ce qui est gardé de chaque minute


def fetch(client, out: Path, now: pd.Timestamp, months: int, only: list[str] | None = None, budget_minutes: float | None = None,
          stagger: float = 2.0, retry_wait: float = 10.0) -> int:
    """Cours à la minute de chaque marché : un fichier par marché, plus la classe d'actifs de chacun.
    `client` peut être une liste de clients : chacun télécharge alors sa part des marchés en même temps que les
    autres (le courtier admet dix lectures par seconde). Un fichier déjà là est complété jusqu'à maintenant au lieu
    d'être repris en entier. Passé `budget_minutes`, plus aucun marché n'est commencé : le passage suivant continue."""
    out.mkdir(parents=True, exist_ok=True)
    kinds_path = out / "classes.json"
    kinds = json.loads(kinds_path.read_text(encoding="utf-8")) if kinds_path.exists() else {}
    start = (now - pd.DateOffset(months=months)).floor("D")
    todo, lock, began = list(only or MARKETS), threading.Lock(), time.monotonic()
    left: list[str] = []

    def one(worker, epic: str) -> None:
        path, kept, since = out / f"{epic}.csv.gz", None, start
        if path.exists() and epic in kinds:
            kept = pd.read_csv(path, index_col=0, parse_dates=True)
            # Un fichier d'avant le 13 décembre 2026 n'a pas toutes les colonnes : il est repris en entier.
            if set(KEPT) <= set(kept.columns) and len(kept):
                last = kept.index[-1]
                last = last.tz_convert("UTC") if last.tzinfo else last.tz_localize("UTC")
                if now - last < pd.Timedelta(days=1):   # déjà téléchargé depuis moins d'un jour : gardé tel quel
                    print(f"{epic} : déjà là, jusqu'au {last:%Y-%m-%d %H:%M}")
                    return
                since = last
            else:
                kept = None
        try:
            kind = (worker.market(epic).get("instrument") or {}).get("type") or ""
            # Le vieil historique à la minute a jusqu'à une bougie sur cinq à l'écart négatif (décembre 2024) sans que la
            # lecture soit fautive : la garde des lectures décalées ne vaut que pour les deux derniers jours.
            bars = worker.candles(epic, "MINUTE", since, now, old=now - pd.Timedelta(days=2))
        except CapitalError as exc:
            print(f"{epic} : {exc}")
            return
        if kept is not None:
            if kept.index.tz is None:
                kept.index = kept.index.tz_localize("UTC")
            bars = pd.concat([kept[KEPT], bars[KEPT]]) if len(bars) else kept[KEPT]
            bars = bars[~bars.index.duplicated(keep="last")].sort_index()
        if bars.empty:
            print(f"{epic} : aucun cours")
            return
        bars[KEPT].to_csv(path, compression="gzip", float_format="%.7g")
        with lock:
            kinds[epic] = kind
            kinds_path.write_text(json.dumps(kinds, indent=1) + "\n", encoding="utf-8")
        print(f"{epic} ({kind}) : {len(bars)} minutes du {bars.index[0]:%Y-%m-%d} au {bars.index[-1]:%Y-%m-%d}")

    def work(worker) -> None:
        while True:
            with lock:
                if not todo:
                    return
                epic = todo.pop(0)
                if budget_minutes is not None and time.monotonic() - began > budget_minutes * 60:
                    left.append(epic)
                    continue
            for attempt in (1, 2, 3):   # une coupure réseau au milieu de plusieurs heures de lecture : le marché est repris
                try:
                    one(worker, epic)
                    break
                except Exception as exc:
                    print(f"{epic} : {type(exc).__name__} {exc} (essai {attempt} sur 3)")
                    time.sleep(retry_wait * attempt)

    workers = list(client) if isinstance(client, (list, tuple)) else [client]
    if len(workers) == 1:
        work(workers[0])
    else:
        threads = [threading.Thread(target=work, args=(worker,)) for worker in workers]
        for thread in threads:
            thread.start()
            time.sleep(stagger)   # une connexion par seconde et par clé au plus
        for thread in threads:
            thread.join()
    if left:
        print(f"Temps imparti écoulé : {len(left)} marchés restent à télécharger ({', '.join(left)}). Relancer le passage pour continuer.")
    return 0


def market(frame: pd.DataFrame, kind: str) -> dict:
    """Un marché prêt à rejouer : minutes depuis 1970 (UTC), cours milieu, écart achat-vente, classe d'actifs."""
    stamps = frame.index.tz_convert("UTC") if frame.index.tz is not None else frame.index.tz_localize("UTC")
    return {"minute": stamps.tz_localize(None).to_numpy().astype("datetime64[m]").astype(np.int64),
            "mid": frame["close"].to_numpy(float), "spread": frame["spread"].to_numpy(float), "kind": kind}


def load(data_dir: Path = DATA_DIR) -> dict[str, dict]:
    """Cours de chaque marché en tableaux : minutes (UTC, en entiers), cours milieu, écart, classe."""
    kinds_path = data_dir / "classes.json"
    kinds = json.loads(kinds_path.read_text(encoding="utf-8")) if kinds_path.exists() else {}
    markets = {}
    for path in sorted(data_dir.glob("*.csv.gz")):
        epic = path.name[:-len(".csv.gz")]
        if not kinds.get(epic):     # pas un fichier de cours : les trades du rejeu précédent sont gardés dans le même dossier
            continue
        frame = pd.read_csv(path, index_col=0, parse_dates=True)
        frame = frame[(frame["close"] > 0) & (frame["spread"] >= 0)]
        if frame.empty:
            continue
        markets[epic] = market(frame, kinds[epic])
    return markets


def run(markets: dict[str, dict], cfg: dict, progress=print) -> pd.DataFrame:
    """Rejoue l'explorateur minute par minute, jour après jour. Rend tous les trades."""
    trades: list[dict] = []
    if not markets:
        return pd.DataFrame(columns=explore.TRADE_FIELDS)
    first = min(int(m["minute"][0]) for m in markets.values())
    last = max(int(m["minute"][-1]) for m in markets.values())
    day = pd.Timestamp(first * 60, unit="s", tz="UTC").tz_convert(PARIS).normalize()
    end = pd.Timestamp(last * 60, unit="s", tz="UTC").tz_convert(PARIS)
    opens, closes = clock_time.fromisoformat(cfg["start"]), clock_time.fromisoformat(cfg["end"])
    windows = explore.windows(cfg)
    pointer = {epic: 0 for epic in markets}
    usual: dict = {}
    days = 0
    while day <= end:
        if day.weekday() < 5:
            tape = explore.Tape(windows, cfg["warmup"], cfg["memory"])
            tape.usual = usual
            book: dict = {}
            # Variation du jour, comme la donne le courtier : par rapport au dernier cours d'avant minuit (UTC).
            midnight = int(pd.Timestamp(day.date(), tz="UTC").timestamp()) // 60
            base = {}
            for epic, m in markets.items():
                i = int(np.searchsorted(m["minute"], midnight)) - 1
                if i >= 0:
                    base[epic] = float(m["mid"][i])
            start = datetime.combine(day.date(), opens, PARIS)
            stop = datetime.combine(day.date(), closes, PARIS)
            now = start
            while now <= stop:
                minute = int(now.timestamp()) // 60
                rows = []
                for epic, m in markets.items():
                    stamps, i = m["minute"], pointer[epic]
                    while i + 1 < len(stamps) and stamps[i + 1] <= minute:
                        i += 1
                    pointer[epic] = i
                    age = minute - int(stamps[i])
                    is_open = 0 <= age <= STALE_MINUTES
                    mid, half = float(m["mid"][i]), float(m["spread"][i]) / 2
                    rows.append({"epic": epic, "instrumentType": m["kind"], "bid": mid - half, "offer": mid + half,
                                 "marketStatus": "TRADEABLE" if is_open else "CLOSED",
                                 "percentageChange": (mid / base[epic] - 1) * 100 if epic in base else 0.0})
                explore.cycle(cfg, tape, book, rows, now, trades, final=now >= stop, say=lambda *_: None)
                now += timedelta(minutes=1)
            usual = tape.usual
            days += 1
            if days % 10 == 0:
                progress(f"{day:%Y-%m-%d} : {days} jours rejoués, {len(trades)} trades")
        day += pd.Timedelta(days=1)
    frame = pd.DataFrame(trades).reindex(columns=explore.TRADE_FIELDS)
    frame["ouverture_utc"] = pd.to_datetime(frame["ouverture_utc"], utc=True)
    return frame


def config(dear: bool = False) -> dict:
    """Les réglages de l'explorateur, limités aux marchés courants : le rejeu porte sur des marchés
    liquides, et ses passages doivent rester comparables entre eux. dear : rejeu d'un échantillon de
    marchés chers, sans plafond d'écart, comme en direct."""
    cfg = explore.load_config()
    cfg["ideas"] = [idea for idea in cfg["ideas"] if idea["kind"] != "level"]   # les idées à niveaux ont leur propre rejeu, sur de vraies bougies : fast/killzone.py
    split = cfg["review"].get("cost_split_pct")
    if split is not None and not dear:
        cfg["max_spread_pct"] = min(cfg["max_spread_pct"], split)
    return cfg


def halves(trades: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Le bilan de chaque case idée et classe, avec le net moyen de chaque moitié de la période."""
    if trades.empty:
        return pd.DataFrame()
    table = explore.measure_all(trades, cfg)
    if table.empty:     # aucun trade sur un marché courant : rien à couper en deux
        return table
    middle = trades["ouverture_utc"].min() + (trades["ouverture_utc"].max() - trades["ouverture_utc"].min()) / 2
    early = trades[trades["ouverture_utc"] < middle].groupby(["idee", "classe"])["resultat_pct"].mean().rename("net_debut_pct")
    late = trades[trades["ouverture_utc"] >= middle].groupby(["idee", "classe"])["resultat_pct"].mean().rename("net_fin_pct")
    return table.join(early, on=["idee", "classe"]).join(late, on=["idee", "classe"])


def lesson_table(trades: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Le bilan de chaque idée dans chaque contexte (explore.lessons), sur toute la période puis sur chacune de ses moitiés."""
    key = explore.LESSON_KEY
    table = pd.DataFrame(explore.lessons(trades, cfg)["cells"])
    if table.empty:
        return table
    middle = trades["ouverture_utc"].min() + (trades["ouverture_utc"].max() - trades["ouverture_utc"].min()) / 2
    for name, part in (("debut", trades[trades["ouverture_utc"] < middle]), ("fin", trades[trades["ouverture_utc"] >= middle])):
        half = pd.DataFrame(explore.lessons(part, cfg)["cells"] if len(part) else [], columns=[*key, "net_pct", "t", "verdict"])
        table = table.merge(half.rename(columns={"net_pct": f"net_{name}_pct", "t": f"t_{name}", "verdict": f"verdict_{name}"}), on=key, how="left")
    return table


def lesson_lines(trades: pd.DataFrame, table: pd.DataFrame, cfg: dict) -> list[str]:
    """La section « Erreurs » du rejeu : de quelle façon les trades perdent, puis les contextes où une idée gagne, choisis
    sur la première moitié de la période et vérifiés sur la seconde, que la sélection n'a pas vue."""
    if table.empty:
        return []
    fr, rules = explore._fr, cfg["review"]
    wins = lambda half: (table[f"verdict_{half}"] == "à confirmer") & (table[f"net_{half}_pct"] > 0)
    judged = int(table["verdict_debut"].isin(["à couper", "rien de net", "à confirmer"]).sum())
    picked = table[wins("debut")].sort_values("t_debut", ascending=False)
    held = int((wins("debut") & wins("fin")).sum())
    lines = ["", "## Erreurs : ce que les trades perdants ont en commun", "", *explore.why_lines(explore.lessons(trades, cfg)["why"]), "",
             "### Contextes où une idée gagne", "",
             f"Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : {', '.join(explore.CONTEXTS.values())}. Les cases "
             f"sont choisies sur la première moitié de la période (net positif, t de {fr(rules['keep_t'], 1, False)} ou plus), puis vérifiées "
             f"sur la seconde, que le choix n'a pas vue. Sur {judged} cases jugées, {len(picked)} sont choisies, pour environ "
             f"{fr(judged * 0.025, 1, False)} attendues par hasard. {held} gagnent encore nettement sur la seconde moitié, pour environ "
             f"{fr(len(picked) * 0.025, 1, False)} attendues par hasard.", ""]
    if picked.empty:
        return lines + ["Aucune case choisie."]
    lines += ["| Idée | Contexte | Trades | Écart moyen | 1re moitié | t | 2e moitié | t | Verdict |", "|---|---|---:|---:|---:|---:|---:|---:|---|"]
    for r in picked.to_dict("records"):
        verdict = "tient" if r["verdict_fin"] == "à confirmer" and r["net_fin_pct"] > 0 else "ne tient pas"
        lines.append(f"| {explore.lesson_name(r)} | {r['trades']} | {fr(r['ecart_pct'], 3, False)} % | {fr(r['net_debut_pct'])} % | {fr(r['t_debut'], 1)} | "
                     f"{fr(r['net_fin_pct'])} % | {fr(r['t_fin'], 1)} | {verdict} |")
    return lines


def to_markdown(trades: pd.DataFrame, table: pd.DataFrame, markets: dict, cfg: dict, lessons: pd.DataFrame | None = None) -> str:
    fr = explore._fr
    lines = ["# Exploration : les idées rejouées sur l'historique", ""]
    if trades.empty:
        return "\n".join(lines + ["Aucun trade.", ""])
    first, last = trades["ouverture_utc"].min(), trades["ouverture_utc"].max()
    rules = cfg["review"]
    lines += [
        f"Du {first.tz_convert(PARIS):%d/%m/%Y} au {last.tz_convert(PARIS):%d/%m/%Y}, cours à la minute de {len(markets)} marchés "
        f"({', '.join(sorted(markets))}) : {len(trades)} trades.",
        "",
        "Même code que l'explorateur en direct : mêmes idées, mêmes seuils, achat au prix vendeur et vente au prix acheteur "
        "(écart payé), journée de 8 h à 22 h 10 à Paris, tout fermé le soir. "
        + ("" if cfg["max_spread_pct"] == float("inf") else f"Pas de trade quand l'écart achat-vente dépasse {fr(cfg['max_spread_pct'], 1, False)} %. ")
        + "Ce n'est pas un ordre passé : l'écart entre prix noté et prix servi n'y est pas.",
        "",
        f"Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. « À confirmer » : t de "
        f"{fr(rules['keep_t'], 1, False)} ou plus. Avec {len(table)} cases, une ou deux passent ce seuil par hasard. Une case "
        "n'est crédible que si ses deux moitiés de période sont positives.",
        "",
        "| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | 1re moitié | 2e moitié | Verdict |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for r in (table.sort_values("t", ascending=False, na_position="last") if len(table) else table).to_dict("records"):
        kind = explore.CLASS_NAMES.get(r["classe"], r["classe"]).lower()
        steady = r["verdict"] == "à confirmer" and (r.get("net_debut_pct") or 0) > 0 and (r.get("net_fin_pct") or 0) > 0
        verdict = "à confirmer, tient sur les deux moitiés" if steady else ("une seule moitié" if r["verdict"] == "à confirmer" else r["verdict"])
        lines.append(f"| {r['idee']}, {kind} | {r['trades']} | {r['groupes']} | {fr(r['net_pct'])} % | {fr(r['brut_pct'])} % | "
                     f"{fr(r['ecart_pct'], 3, False)} % | {r['gagnants'] * 100:.0f} % | {fr(r['t'], 1)} | "
                     f"{fr(r.get('net_debut_pct', float('nan')))} % | {fr(r.get('net_fin_pct', float('nan')))} % | {verdict} |")
    by_idea = explore.review(trades, cfg)["ideas"]
    for cost, title in (("courant", ""), ("cher", f", marchés chers (écart de plus de {fr(rules['cost_split_pct'], 1, False)} %)" if rules.get("cost_split_pct") else "")):
        if not any(r["cout"] == cost for r in by_idea):
            continue
        lines += ["", f"## Par idée, toutes classes confondues{title}", "", "| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|"]
        lines += [f"| {r['idee']} | {r['trades']} | {r['groupes']} | {fr(r['net_pct'])} % | {fr(r['brut_pct'])} % | {fr(r['ecart_pct'], 3, False)} % | "
                  f"{r['gagnants'] * 100:.0f} % | {fr(r['t'], 1)} |" for r in by_idea if r["cout"] == cost]
    if lessons is not None:
        lines += lesson_lines(trades, lessons, cfg)
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["fetch", "run"], default="run")
    parser.add_argument("--months", type=int, default=3)
    parser.add_argument("--only", default="", help="marchés séparés par des virgules")
    parser.add_argument("--data", default=str(DATA_DIR))
    parser.add_argument("--workers", type=int, default=1, help="téléchargements en même temps (mode fetch)")
    parser.add_argument("--budget", type=float, default=None, help="minutes au bout desquelles aucun marché n'est plus commencé (mode fetch)")
    parser.add_argument("--dear", action="store_true", help="échantillon de marchés chers : rejeu sans plafond d'écart, rapport et bilans à part (mode run)")
    args = parser.parse_args()
    data = Path(args.data)
    if args.mode == "fetch":
        keys = [os.environ.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
        if not all(keys):
            print("Clé démo Capital.com absente des secrets")
            return 1
        only = [e.strip() for e in args.only.split(",") if e.strip()]
        clients = [CapitalClient(*keys, account=None) for _ in range(max(1, args.workers))]
        return fetch(clients, data, pd.Timestamp.now(tz="UTC").floor("min"), args.months, only or None, args.budget)
    cfg = config(args.dear)
    markets = load(data)
    if not markets:     # ni téléchargement ni cache : ne pas écraser les bilans avec du vide
        print("Aucun cours à rejouer dans", data)
        return 1
    # L'échantillon de marchés chers a son rapport et ses bilans : il ne remplace pas ceux des marchés courants.
    named = lambda path: path.with_name(path.name.replace("historique", "historique-chers")) if args.dear else path
    trades = run(markets, cfg)
    table, lessons = halves(trades, cfg), lesson_table(trades, cfg) if len(trades) else pd.DataFrame()
    text = to_markdown(trades, table, markets, cfg, lessons)
    named(REPORT).write_text(text, encoding="utf-8")
    if not lessons.empty:
        SUMMARY.parent.mkdir(parents=True, exist_ok=True)
        lessons.round(4).to_csv(explore.LESSONS_SUMMARIES[int(args.dear)], index=False)
        trades.to_csv(data / "trades.csv.gz", index=False, compression="gzip")
    if not table.empty:
        table.round(4).to_csv(named(SUMMARY), index=False)
        if not args.dear:
            # Mêmes trades, autres sorties, puis limite par groupe de marchés liés : comparaisons après coup.
            EXITS_REPORT.write_text(exits.report(trades, markets, cfg), encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
