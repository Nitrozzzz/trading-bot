"""Marchés d'IG pour l'explorateur : relevé par recherche des contrats sans échéance.

Usage : python -m fast.univers_ig --mode sonde|releve

  sonde   lit la liste de fast/ig_marches.yaml comme l'explorateur (trois lectures) et dit les marchés qui ne répondent pas ou
          ne cotent pas ; --essais ajoute des codes candidats à essayer et des termes de recherche à montrer en entier ;
          montre aussi les limites réelles de la clé et la part des clients d'IG acheteurs sur chaque marché de la liste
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

from .ig import BATCH, MARKETS, client_from_env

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


def probe(client, extra: list[str], say=print) -> list[str]:
    """Vérifie la liste de fast/ig_marches.yaml en une lecture par lot et rend les noms à revoir : ceux qu'IG ne rend pas ou
    ne cote pas. extra : codes candidats (ils finissent par .IP) à essayer, et termes de recherche dont on veut voir toutes les lignes."""
    rows = {row["epic"]: row for row in client.all_markets()}
    silent = [name for name in MARKETS if name not in rows]
    unpriced = [name for name, row in rows.items() if row.get("bid") is None or row.get("offer") is None]
    states: dict[str, int] = {}
    for row in rows.values():
        states[str(row.get("marketStatus"))] = states.get(str(row.get("marketStatus")), 0) + 1
    say(f"{len(MARKETS)} marchés dans la liste, {len(rows)} rendus par IG, états : {states}")
    say(f"   sans réponse : {silent or 'aucun'}")
    say(f"   sans cours : {unpriced or 'aucun'}")
    for name, row in rows.items():
        say("   " + " | ".join(str(x) for x in (row["instrumentType"], name, MARKETS[name][0], row.get("marketStatus"), row.get("bid"), row.get("offer"),
                                               row.get("percentageChange"), row.get("updateTime"), row.get("delayTime"))))
    codes = [x for x in extra if x.endswith(".IP")]
    for start in range(0, len(codes), BATCH):
        found = (raw(client, "/markets", {"epics": ",".join(codes[start:start + BATCH])}, "2") or {}).get("marketDetails") or []
        say(f"Codes candidats : {len(found)} connus d'IG sur {len(codes[start:start + BATCH])}")
        for item in found:
            inst, snap = item.get("instrument") or {}, item.get("snapshot") or {}
            say("   " + " | ".join(str(x) for x in (inst.get("epic"), inst.get("name"), inst.get("type"), inst.get("expiry"), snap.get("marketStatus"),
                                                   snap.get("bid"), snap.get("offer"), (item.get("dealingRules") or {}).get("minDealSize"))))
    for term in (x for x in extra if not x.endswith(".IP")):
        found = (raw(client, "/markets", {"searchTerm": term}) or {}).get("markets") or []
        say(f"« {term} » : {len(found)} lignes")
        for row in found:
            say("   " + " | ".join(str(row.get(k)) for k in ("epic", "instrumentName", "instrumentType", "expiry", "marketStatus", "bid", "offer")))
    say(f"Limites de la clé : {client.allowances()}")
    crowd(client, say)
    return silent + unpriced


def crowd(client, say=print) -> dict[str, float]:
    """Part des clients d'IG acheteurs sur chaque marché de la liste (IGClient.crowd), avec le marketId d'IG de chacun."""
    shares = client.crowd()
    say(f"Foule : {len(set(client.market_ids.values()))} marketId pour {len(MARKETS)} marchés, {len(shares)} avec une part d'acheteurs")
    for name, market in client.market_ids.items():
        say(f"   {name} | {market} | {shares.get(name)}")
    return shares


def categories(client, say=print) -> None:
    """Tour des catégories d'IG (elles remplacent /marketnavigation) : par catégorie, les contrats sans échéance et si la page
    porte leurs cours. Les actions (trop nombreuses, sans cours par l'API), les options et les introductions sont sautées."""
    found = (raw(client, "/categories") or {}).get("categories") or []
    say(f"Catégories : {[(c.get('code'), c.get('nonTradeable')) for c in found]}")
    for code in (c.get("code") for c in found if c.get("code") not in ("EQUITIES", "OPTIONS", "IPOS")):
        page = raw(client, f"/categories/{code}/instruments", {"pageSize": 500, "pageNumber": 0}) or {}
        rows = page.get("instruments") or []
        kept = [r for r in rows if r.get("expiry") == "-"]
        priced = sum(r.get("bid") is not None and r.get("offer") is not None for r in kept)
        say(f"{code} : {len(rows)} lignes, {len(kept)} sans échéance dont {priced} avec cours ; réponse {sorted(page)}, {page.get('metadata')} ; champs {sorted(rows[0]) if rows else []}")
        for r in kept:
            say("   " + " | ".join(str(r.get(k)) for k in ("epic", "instrumentName", "instrumentType", "marketStatus", "bid", "offer", "otcTradeable", "delayTime")))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["sonde", "releve"], default="sonde")
    parser.add_argument("--essais", default="", help="sonde : codes IG candidats et termes de recherche à montrer, séparés par des virgules ; le seul mot categories : le tour des catégories d'IG")
    args = parser.parse_args()
    client = client_from_env()   # le compte de fast/compte.yaml, celui que la connexion ouvre : pas de bascule
    client.login()
    if args.essais.strip() == "categories":
        categories(client)
        return 0
    if args.mode == "sonde":
        probe(client, [x.strip() for x in args.essais.split(",") if x.strip()])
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
