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
    """Ce que chaque compte démo voit : arborescence, cours d'un marché seul puis de plusieurs, recherche."""
    print("\nCompte de la session :", client.active_account())
    root = raw(client, "/marketnavigation") or {}
    print("Racine :", [(n.get("id"), n.get("name")) for n in root.get("nodes") or []])
    for epic in ("IX.D.DAX.IFMM.IP", "CS.D.BITCOIN.CFD.IP"):
        one = raw(client, f"/markets/{epic}", version="3") or {}
        print(f"Un seul marché {epic} :", {k: (one.get("snapshot") or {}).get(k) for k in ("marketStatus", "bid", "offer", "high", "low", "percentageChange", "updateTime", "scalingFactor")},
              "| flux :", (one.get("instrument") or {}).get("streamingPricesAvailable"))
    rows = (raw(client, "/markets", {"epics": "IX.D.DAX.IFMM.IP,CS.D.EURUSD.CEFM.IP,CS.D.BITCOIN.CFD.IP"}, "2") or {}).get("marketDetails") or []
    for row in rows:
        print("   par lot :", (row.get("instrument") or {}).get("epic"), {k: (row.get("snapshot") or {}).get(k) for k in ("marketStatus", "bid", "offer", "high", "low", "percentageChange", "updateTime", "scalingFactor")})
    for term in ("EUR/USD", "Bitcoin", "France 40"):
        found = (raw(client, "/markets", {"searchTerm": term}) or {}).get("markets") or []
        kinds: dict[str, int] = {}
        for row in found:
            kinds[str(row.get("instrumentType"))] = kinds.get(str(row.get("instrumentType")), 0) + 1
        print(f"Recherche « {term} » : {len(found)} lignes", kinds)
        for row in [r for r in found if r.get("expiry") == "-"][:8]:
            print("   ", {k: row.get(k) for k in ("epic", "instrumentName", "instrumentType", "bid", "offer", "high", "low", "percentageChange", "updateTime", "marketStatus", "scalingFactor", "streamingPricesAvailable")})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["sonde", "releve"], default="sonde")
    parser.add_argument("--max", type=int, default=400, help="requêtes au plus pour le relevé")
    args = parser.parse_args()
    if args.mode == "sonde":
        for account in ("auto", ACCOUNT):   # le compte du bot complet (fast/compte.yaml), puis celui de l'explorateur
            client = client_from_env(account=account)
            client.login()
            probe(client)
        return 0
    client = client_from_env(account=ACCOUNT)
    client.login()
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
