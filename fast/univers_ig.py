"""Marchés d'IG pour l'explorateur : relevé par recherche des contrats sans échéance.

Usage : python -m fast.univers_ig --mode sonde|releve

  sonde   lecture seule, une dizaine de requêtes : cours d'un marché seul puis de plusieurs, recherche
  releve  cherche chaque terme de TERMS et écrit dans fast/data/ig/marches.csv les contrats sans échéance trouvés
          (ni actions, ni options, ni barrières), avec leur cotation du moment

IG n'a ni lecture « tous les marchés » ni arborescence sur ce compte (GET /marketnavigation répond 404, relevé du
26 décembre 2026) : l'explorateur suit une liste fixe, dressée d'après ce relevé. Aucun ordre, aucun point d'historique,
aucune bascule de compte (elle coupe la session des autres bots).
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from .ig import client_from_env

OUT = Path(__file__).resolve().parent / "data" / "ig" / "marches.csv"
FIELDS = ["terme", "epic", "instrumentName", "instrumentType", "expiry", "marketStatus", "bid", "offer", "high", "low", "percentageChange",
          "updateTime", "scalingFactor", "delayTime", "streamingPricesAvailable"]
# La recherche rend 50 lignes au plus : des termes précis, un par sous-jacent ou par famille de contrats.
TERMS = [
    "au comptant", "Allemagne 40", "France 40", "EU Stocks 50", "FTSE 100", "Wall Street", "US 500", "US Tech 100", "Russell", "Japon 225",
    "Hong Kong", "Australie 200", "Espagne 35", "Italie 40", "Suisse", "Pays-Bas 25", "Suède", "Chine", "Inde", "Singapour", "Taïwan",
    "Afrique du Sud", "Volatility", "Dollar Index", "Weekend", "Mini",
    "EUR/USD", "GBP/USD", "USD/JPY", "EUR/JPY", "AUD/USD", "USD/CHF", "USD/CAD", "NZD/USD", "EUR/GBP", "EUR/CHF", "GBP/JPY", "EUR/AUD",
    "EUR/CAD", "AUD/JPY", "CHF/JPY", "GBP/CHF", "CAD/JPY", "NZD/JPY", "AUD/NZD", "GBP/AUD", "GBP/CAD", "EUR/NZD", "AUD/CAD", "USD/SEK",
    "USD/NOK", "USD/MXN", "USD/ZAR", "USD/TRY", "USD/PLN", "USD/SGD", "USD/HKD", "USD/CNH", "EUR/SEK", "EUR/NOK", "EUR/PLN",
    "Spot Gold", "Spot Argent", "Platine", "Palladium", "Cuivre", "Brut", "Brent", "Gaz naturel", "Essence", "Fioul", "Blé", "Maïs", "Soja",
    "Café", "Cacao", "Sucre", "Coton", "Bétail", "Carbone",
    "Bitcoin", "Ether", "Litecoin", "Solana", "Ripple", "Cardano", "Dogecoin", "Chainlink", "Polkadot", "Stellar", "Crypto 10", "Avalanche",
    "Bund", "Gilt", "T-Note", "OAT", "BTP",
]


def raw(client, path: str, params: dict | None = None, version: str = "1"):
    """Une lecture telle qu'IG la rend, sans rien lever : le corps, ou None avec le refus affiché."""
    client._pace()
    answer = client.http.request("GET", f"{client.base_url}{path}", headers=client._headers(version), params=params, timeout=30)
    if answer.status_code != 200:
        print(f"   GET {path} {params or ''} version {version} : HTTP {answer.status_code} {answer.text[:200]}")
        return None
    return answer.json()


def cash(rows: list[dict]) -> list[dict]:
    """Les contrats sans échéance d'une réponse de recherche : ni actions, ni options, ni barrières, ni contrats à terme."""
    return [r for r in rows if r.get("expiry") == "-" and r.get("instrumentType") in ("INDICES", "CURRENCIES", "COMMODITIES", "RATES", "BONDS")]


def survey(client, terms: list[str] = TERMS, say=print) -> list[dict]:
    """Cherche chaque terme et rend les contrats sans échéance, une ligne par code, sous le premier terme qui l'a trouvé."""
    seen: dict[str, dict] = {}
    for term in terms:
        found = (raw(client, "/markets", {"searchTerm": term}) or {}).get("markets") or []
        kept = cash(found)
        say(f"« {term} » : {len(found)} lignes, {len(kept)} contrats sans échéance" + (" (50 lignes : réponse peut-être tronquée)" if len(found) >= 50 else ""))
        for row in kept:
            seen.setdefault(row["epic"], {"terme": term, **{k: row.get(k) for k in FIELDS[1:]}})
    return sorted(seen.values(), key=lambda r: (str(r["instrumentType"]), str(r["instrumentName"]), r["epic"]))


def probe(client) -> None:
    """Ce que le compte voit : cours d'un marché seul puis de plusieurs, recherche."""
    print("\nCompte de la session :", client.active_account())
    fields = ("marketStatus", "bid", "offer", "high", "low", "percentageChange", "updateTime", "scalingFactor")
    for epic in ("IX.D.DAX.IFMM.IP", "CS.D.BITCOIN.CEF.IP"):
        one = raw(client, f"/markets/{epic}", version="3") or {}
        print(f"Un seul marché {epic} :", {k: (one.get("snapshot") or {}).get(k) for k in fields}, "| flux :", (one.get("instrument") or {}).get("streamingPricesAvailable"))
    rows = (raw(client, "/markets", {"epics": "IX.D.DAX.IFMM.IP,CS.D.EURUSD.CEFM.IP,CS.D.BITCOIN.CEF.IP", "filter": "SNAPSHOT_ONLY"}, "2") or {}).get("marketDetails") or []
    for row in rows:
        print("   par lot :", (row.get("instrument") or {}).get("epic"), {k: (row.get("snapshot") or {}).get(k) for k in fields})
    for row in survey(client, ["EUR/USD", "Bitcoin"]):
        print("   ", row)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["sonde", "releve"], default="sonde")
    args = parser.parse_args()
    client = client_from_env()   # le compte de fast/compte.yaml, celui que la connexion ouvre : pas de bascule
    client.login()
    if args.mode == "sonde":
        probe(client)
        return 0
    rows = survey(client)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    kinds: dict[str, int] = {}
    for row in rows:
        kinds[str(row["instrumentType"])] = kinds.get(str(row["instrumentType"]), 0) + 1
    print(f"{len(rows)} contrats sans échéance relevés dans {OUT.name} :", kinds)
    for row in rows:
        print("  ", " | ".join(str(row[k]) for k in ("instrumentType", "epic", "instrumentName", "marketStatus", "bid", "offer", "scalingFactor")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
