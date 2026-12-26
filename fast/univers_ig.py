"""Marchés d'IG pour l'explorateur : relevé de l'arborescence du compte.

Usage : python -m fast.univers_ig --mode sonde|releve [--max N]

  sonde   lecture seule, une trentaine de requêtes : la forme brute des réponses dont l'explorateur a besoin
          (arborescence, lecture de plusieurs marchés en une requête, recherche, horaires, sentiment des clients)
  releve  parcourt l'arborescence, hors actions et options, et écrit fast/data/ig/marches.csv

IG n'a pas de lecture « tous les marchés » comme Capital.com : l'explorateur suit une liste fixe, dressée une fois
d'après ce relevé. Aucun ordre, aucun point d'historique. Compte de l'explorateur (fast/explore.yaml).
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

from .capital import CapitalError
from .ig import client_from_env

OUT = Path(__file__).resolve().parent / "data" / "ig" / "marches.csv"
ACCOUNT = "cpt-fbc9deadeff0"   # compte démo « Claude », celui de l'explorateur : ses lectures ne prennent pas le quota du bot complet
# Branches laissées de côté : des milliers d'actions (commission minimale par ordre chez IG) et de produits à échéance.
SKIP = re.compile(r"action|share|etf|etp|option|barri|turbo|knock|digital|sprint|bungee|ipo|introduction", re.I)
FIELDS = ["chemin", "epic", "instrumentName", "instrumentType", "expiry", "lotSize", "scalingFactor", "marketStatus", "bid", "offer",
          "high", "low", "percentageChange", "delayTime", "otcTradeable", "streamingPricesAvailable"]


def node(client, ident: str = "") -> dict:
    return client._get(f"/marketnavigation/{ident}" if ident else "/marketnavigation") or {}


def walk(client, budget: int, say=print) -> tuple[list[dict], list[str]]:
    """Parcours en largeur de l'arborescence, `budget` requêtes au plus. Rend les marchés vus et les branches non lues."""
    rows, queue, used = [], [("", "")], 0
    while queue and used < budget:
        ident, path = queue.pop(0)
        try:
            data = node(client, ident)
        except CapitalError as exc:
            say(f"{path or 'racine'} : {exc}")
            continue
        finally:
            used += 1
        for child in data.get("nodes") or []:
            name = str(child.get("name"))
            if not SKIP.search(name):
                queue.append((child["id"], f"{path} > {name}".removeprefix(" > ")))
        rows += [{"chemin": path, **{k: m.get(k) for k in FIELDS[1:]}} for m in data.get("markets") or []]
    return rows, [path for _, path in queue]


def raw(client, path: str, params: dict | None = None, version: str = "1"):
    """Une lecture telle qu'IG la rend, sans rien lever : le corps, ou None avec le refus affiché."""
    client._pace()
    answer = client.http.request("GET", f"{client.base_url}{path}", headers=client._headers(version), params=params, timeout=30)
    if answer.status_code != 200:
        print(f"   GET {path} {params or ''} version {version} : HTTP {answer.status_code} {answer.text[:200]}")
        return None
    return answer.json()


def cash(rows: list[dict]) -> list[dict]:
    """Les contrats sans échéance d'une réponse de recherche : ni options, ni barrières, ni contrats à terme."""
    return [r for r in rows if r.get("expiry") == "-" and not str(r.get("instrumentType")).startswith(("OPT_", "KNOCKOUTS_", "BUNGEE_", "BINARY"))]


def probe(client) -> None:
    """Forme brute des réponses, pour écrire la lecture par lots sans deviner."""
    # Un marché ouvert le samedi (crypto) : la lecture de plusieurs marchés rend-elle ses cours ?
    epics = "CS.D.BITCOIN.CFD.IP,CS.D.ETHUSD.CFD.IP,IX.D.DAX.IFMM.IP,CS.D.EURUSD.CEFM.IP"
    for version, params in (("2", {"epics": epics, "filter": "SNAPSHOT_ONLY"}), ("2", {"epics": epics}), ("1", {"epics": epics})):
        rows = (raw(client, "/markets", params, version) or {}).get("marketDetails") or []
        print(f"\nPlusieurs marchés, version {version}, {params.get('filter', 'sans filtre')} : {len(rows)} lignes")
        for row in rows:
            print("   ", (row.get("instrument") or {}).get("epic"), row.get("snapshot"))
    for epic in ("CS.D.BITCOIN.CFD.IP", "CS.D.ETHUSD.CFD.IP"):
        one = raw(client, f"/markets/{epic}", version="3") or {}
        print(f"\nUn seul marché {epic} :", one.get("snapshot"), "|", {k: (one.get("instrument") or {}).get(k) for k in ("name", "type", "streamingPricesAvailable", "marketId", "currencies")},
              "|", {k: (v or {}).get("value") if isinstance(v, dict) else v for k, v in (one.get("dealingRules") or {}).items()})
    print("\nUn code inconnu dans un lot :", str(raw(client, "/markets", {"epics": "CS.D.BITCOIN.CFD.IP,IX.D.INCONNU.IFE.IP"}, "2"))[:300])
    seen: dict[str, dict] = {}
    for term in ("au comptant", "comptant (1€)", "Mini", "Spot", "($1)", "Cash", "EUR/", "USD/", "GBP/", "AUD/", "/JPY", "/CHF", "/CAD", "NZD", "Bitcoin ($1)",
                 "Ether", "Brut", "Gaz", "Cuivre", "Platine", "Week-end", "Weekend", "Dimanche", "Volatility", "Obligation", "Bund", "Litecoin", "Solana", "Ripple"):
        found = (raw(client, "/markets", {"searchTerm": term}) or {}).get("markets") or []
        kept = cash(found)
        print(f"\nRecherche « {term} » : {len(found)} lignes, {len(kept)} sans échéance")
        for row in kept:
            seen[row.get("epic")] = row
            print("   ", {k: row.get(k) for k in ("epic", "instrumentName", "instrumentType", "bid", "offer", "high", "low", "percentageChange", "updateTime", "marketStatus", "scalingFactor",
                                                 "delayTime", "streamingPricesAvailable")})
    print(f"\n{len(seen)} contrats sans échéance vus en tout")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["sonde", "releve"], default="sonde")
    parser.add_argument("--max", type=int, default=400, help="requêtes au plus pour le relevé")
    args = parser.parse_args()
    client = client_from_env(account=ACCOUNT)
    client.login()
    if args.mode == "sonde":
        probe(client)
        return 0
    rows, left = walk(client, args.max)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda r: (r["chemin"], str(r["epic"]))))
    kinds: dict[str, int] = {}
    for row in rows:
        kinds[str(row["instrumentType"])] = kinds.get(str(row["instrumentType"]), 0) + 1
    print(f"{len(rows)} marchés relevés dans {OUT.name} :", kinds)
    if left:
        print(f"{len(left)} branches non lues faute de requêtes :", left[:60])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
