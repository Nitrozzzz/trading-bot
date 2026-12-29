"""Client de l'API REST d'IG (IG Europe), avec la même interface que CapitalClient.

L'API d'IG est celle dont Capital.com s'est inspiré : mêmes jetons (CST, X-SECURITY-TOKEN), mêmes formes de réponse
pour les marchés, positions, bougies et confirmations. Ce client reprend donc CapitalClient et ne change que ce qui
diffère : adresses, en-tête Version, connexion, ouverture et fermeture d'une position, historique des ordres.

Limites d'IG (net-labs.ig.com/faq.html, lu le 19 déc. 2026) : 30 lectures par minute par compte, 60 par application,
100 ordres par minute, 10 000 points d'historique par semaine, une seule connexion de flux à la fois. Elles ne
peuvent pas être relevées. D'où un écart minimal entre deux requêtes et des bougies gardées en mémoire : une
lecture suivante ne redemande que les bougies nouvelles.

Par défaut il parle au serveur de démonstration ; les ordres sont refusés sur tout autre serveur.
"""

from __future__ import annotations

import os
import re
import sys
import time
from pathlib import Path

import pandas as pd
import yaml

from fast.capital import CapitalClient, CapitalError, _reason
from fast.files import read_bars

DEMO_URL = "https://demo-api.ig.com/gateway/deal"
LIVE_URL = "https://api.ig.com/gateway/deal"
IDLE = 120   # secondes sans requête après lesquelles la connexion n'est plus réutilisée
ENV_KEYS = ("IG_API_KEY", "IG_IDENTIFIER", "IG_PASSWORD")
# IG lit le « from » et le « to » des bougies à l'heure du compte, pas en UTC (relevé du 26 déc. 2026 : 14 h demandé, bougie de 13 h UTC rendue).
ZONE = "Europe/Paris"
# Nos noms de marché (ceux des réglages, des états et des journaux) et leur code chez IG, relevés le 26 déc. 2026.
# Indices : contrat à 1 € le point, le plus petit (0,5 contrat au moins). Devises : contrat mini.
CODES = {"DE40": "IX.D.DAX.IFMM.IP", "US100": "IX.D.NASDAQ.IFE.IP", "US500": "IX.D.SPTRD.IFE.IP", "GOLD": "CS.D.CFEGOLD.CEF.IP",
         "USDJPY": "CS.D.USDJPY.MINI.IP", "EURUSD": "CS.D.EURUSD.CEFM.IP", "EURJPY": "CS.D.EURJPY.MINI.IP"}
RULES = tuple(CODES)
# Marchés de l'explorateur : nom -> (code IG, classe d'actifs). all_markets() les lit par lots ; leurs noms se traduisent comme ceux du dessus.
MARKETS = {name: (code, kind) for kind, group in yaml.safe_load((Path(__file__).parent / "ig_marches.yaml").read_text(encoding="utf-8")).items()
           for name, code in group.items()}
CODES = {name: code for name, (code, _) in MARKETS.items()} | CODES
NAMES = {code: name for name, code in CODES.items()}
BATCH = 50   # codes par lecture de GET /markets?epics= (net-labs.ig.com/rest-trading-api-reference.html)

# Version de chaque point d'entrée (net-labs.ig.com/rest-trading-api-reference.html).
VERSIONS = {"/session": "1", "/positions": "2", "/positions/otc": "2", "/prices": "3", "/history/activity": "3",
            "/history/transactions": "2", "/markets": "1"}


def _span(start, end) -> dict:
    return {k: f"{pd.Timestamp(moment).tz_convert('UTC'):%Y-%m-%dT%H:%M:%S}" for k, moment in (("from", start), ("to", end))}


def _version(method: str, path: str) -> str:
    if method == "DELETE" and path == "/positions/otc":
        return "1"
    if path.startswith("/markets/"):
        return "3"
    return VERSIONS.get(path, VERSIONS.get("/" + path.strip("/").split("/")[0], "1"))


class IGClient(CapitalClient):
    broker = "IG"
    demo_url = DEMO_URL

    def __init__(self, api_key: str, identifier: str, password: str, base_url: str = DEMO_URL, gap: float = 2.1,
                 folder: Path | None = None, **kwargs):
        super().__init__(api_key, identifier, password, base_url=base_url, **kwargs)
        self.gap = gap          # secondes entre deux requêtes : 30 par minute au plus
        self.last_call = 0.0
        self.currencies: dict[str, str] = {}   # devise de chaque marché déjà lu
        self.units: dict[str, tuple[float, float, float]] = {}   # par marché déjà lu : unités du sous-jacent par contrat, points par unité de prix, pas du stop en points
        self.allowance: dict = {}   # points d'historique restants cette semaine, tels qu'IG les donne
        self.market_ids: dict[str, str] = {}   # marketId d'IG de chaque marché de la liste, lu à la première demande de la foule
        self.folder = folder    # dossier où les bougies lues passent d'un passage au suivant (aucun si None)
        self.bars: dict[tuple[str, str], tuple[pd.Timestamp, pd.DataFrame]] = {}   # (début demandé, bougies rendues depuis)

    def _pace(self) -> None:
        if self.last_call and time.monotonic() - self.last_call > IDLE:
            self.http.close()   # connexion neuve : le soir du 29 décembre 2026, celle laissée dormir une demi-heure ne répondait plus et la première lecture perdait 40 s
        wait = self.last_call + self.gap - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        self.last_call = time.monotonic()

    def _headers(self, version: str) -> dict:
        return {"X-IG-API-KEY": self.api_key, "Version": version, "Accept": "application/json; charset=UTF-8", **self.tokens}

    def _open_session(self):
        self._pace()
        return self.http.post(f"{self.base_url}/session", headers=self._headers("2"),
                              json={"identifier": self.identifier, "password": self.password}, timeout=30)

    def login(self) -> None:
        """Le 26 décembre 2026, une connexion acceptée sur trois ou quatre était suivie d'un 401 account-token-invalid dès la
        première lecture, aux moments où un autre passage se connectait avec le même identifiant. On se reconnecte."""
        for wait in (3, 8, 20, None):
            try:
                return super().login()
            except CapitalError as exc:
                if wait is None or "account-token-invalid" not in str(exc):
                    raise
                print(f"IG : jeton de compte refusé juste après la connexion, nouvel essai dans {wait} s")
                time.sleep(wait)

    def _request(self, method: str, path: str, params: dict | None = None, body: dict | None = None):
        path = path.removeprefix("/api/v1")
        head, _, tail = path.rpartition("/")
        path = f"{head}/{CODES[tail]}" if tail in CODES else path
        if body and body.get("epic") in CODES:
            body = {**body, "epic": CODES[body["epic"]]}
        if params and "from" in params and path.startswith("/prices/"):   # l'historique des ordres, lui, se lit en UTC (essai du 26 déc. 2026)
            params = params | {k: f"{pd.Timestamp(params[k], tz='UTC').tz_convert(ZONE):%Y-%m-%dT%H:%M:%S}" for k in ("from", "to")}
        headers = self._headers("2" if params and "epics" in params else _version(method, path))   # lecture par lots : version 2
        if method == "DELETE" and body is not None:   # IG ferme une position par un POST marqué DELETE, avec un corps
            method, headers["_method"] = "POST", "DELETE"
        if path.startswith("/prices/"):
            params = {k: v for k, v in (params or {}).items() if k != "max"} | {"pageSize": 0}
        if method == "PUT" and body:   # bascule de compte (CapitalClient._use_account)
            body = {**body, "defaultAccount": False}
        self._pace()
        return self.http.request(method, f"{self.base_url}{path}", headers=headers, params=params, json=body, timeout=30)

    def _busy(self, response) -> bool:
        """IG répond 403 quand deux bots dépassent ensemble 30 lectures par minute : on attend. Pas pour les 10 000 points par semaine."""
        reason = _reason(response) if response.status_code == 403 else ""
        return super()._busy(response) or ("exceeded" in reason and "historical" not in reason)

    def _get(self, path, params=None, empty_statuses=()):
        data = super()._get(path, params, empty_statuses)
        if data and path.removeprefix("/api/v1").startswith("/prices/"):
            self.allowance = (data.get("metadata") or {}).get("allowance") or self.allowance
        return data

    def confirm(self, deal_reference: str) -> dict:
        data = super().confirm(deal_reference)
        return {**data, "rejectReason": data.get("reason")} if data.get("dealStatus") == "REJECTED" else data

    def _write(self, method: str, path: str, body: dict | None = None) -> dict:
        """Traduit l'ouverture et la fermeture d'une position demandées par CapitalClient."""
        if method == "POST" and path == "/api/v1/positions":
            currency = self.currencies.get(body["epic"]) or (self.market(body["epic"]).get("instrument") or {}).get("currency")
            units, points, step = self._units(body["epic"])
            path, body = "/positions/otc", {"expiry": "-", "orderType": "MARKET", "currencyCode": currency, "forceOpen": True,
                                            "guaranteedStop": False, **body, "size": round(body["size"] / units, 2)}
            if "stopDistance" in body:   # IG la compte en points, au pas du marché : sinon ATTACHED_ORDER_LEVEL_ERROR (essai du 26 déc. 2026)
                distance = body["stopDistance"] * points
                body["stopDistance"] = round(distance / step) * step if step else round(distance, 1)
        elif method == "DELETE" and path.startswith("/api/v1/positions/"):
            held = self._held(path.rsplit("/", 1)[1])
            if held is None:
                raise CapitalError("position introuvable sur le compte")
            position = held["position"]
            contracts = round(position["size"] / self._units(held["market"]["epic"])[0], 2)
            path, body = "/positions/otc", {"dealId": position["dealId"], "size": contracts, "orderType": "MARKET",
                                            "direction": "SELL" if position["direction"] == "BUY" else "BUY", "expiry": "-"}
        return super()._write(method, path, body)

    def market(self, epic: str) -> dict:
        """IG donne les devises d'un marché en liste ; les bots lisent instrument.currency. IG compte les tailles en contrats ;
        les bots les comptent en unités du sous-jacent, comme chez Capital.com : la taille minimale est rendue en unités."""
        data = super().market(epic)
        inst = data.get("instrument") or {}
        names = inst.get("currencies") or []
        if names:
            inst["currency"] = self.currencies[epic] = next((c for c in names if c.get("isDefault")), names[0]).get("code")
        if inst.get("valueOfOnePip"):
            points = float((data.get("snapshot") or {}).get("scalingFactor") or 1)
            units = float(str(inst["valueOfOnePip"]).replace(",", "")) * points   # valeur d'un point par contrat x points par unité de prix
            step = float(((data.get("dealingRules") or {}).get("minStepDistance") or {}).get("value") or 0)
            self.units[epic] = units, points, step
            smallest = (data.get("dealingRules") or {}).get("minDealSize") or {}
            if smallest.get("value"):
                smallest["value"] = round(float(smallest["value"]) * units, 6)
        return data

    def _units(self, epic: str) -> tuple[float, float, float]:
        if epic not in self.units:
            self.market(epic)
        if epic not in self.units:
            raise CapitalError(f"{epic} : valeur du point introuvable chez IG")
        return self.units[epic]

    def positions(self) -> list[dict]:
        """Positions du compte, sous nos noms de marché et en unités du sous-jacent."""
        rows = super().positions()
        for row in rows:
            epic = row["market"]["epic"] = NAMES.get(row["market"]["epic"], row["market"]["epic"])
            row["position"]["size"] = round(float(row["position"]["size"]) * self._units(epic)[0], 6)
        return rows

    def transactions(self, last_seconds: int = 3600, start=None, end=None) -> list[dict]:
        """Mouvements d'argent, sous les noms de Capital.com : IG met le montant dans profitAndLoss (« E-12.50 ») et la quantité dans size,
        traduit le type d'une opération dans la langue du compte (« ORDRE », lu le 28 décembre 2026) et ajoute le change au nom du marché."""
        end = end or pd.Timestamp.now(tz="UTC")
        rows = (self._get("/history/transactions", {**_span(start or end - pd.Timedelta(seconds=min(int(last_seconds), 86400)), end), "pageSize": 0})
                or {}).get("transactions", [])
        return [{**row, "size": re.sub(r"[^0-9.-]", "", str(row.get("profitAndLoss"))),
                 "instrumentName": str(row.get("instrumentName")).split(" converted at ")[0],
                 "transactionType": "TRADE" if row.get("transactionType") in ("DEAL", "ORDRE") else row.get("transactionType")} for row in rows]

    def activity(self, last_seconds: int = 3600) -> list[dict]:
        end = pd.Timestamp.now(tz="UTC")
        data = self._get("/history/activity", {**_span(end - pd.Timedelta(seconds=min(int(last_seconds), 86400)), end),
                                               "detailed": "true", "pageSize": 500}) or {}
        rows = []
        for row in data.get("activities", []):
            epic, details = NAMES.get(row.get("epic"), row.get("epic")), dict(row.get("details") or {})
            try:
                details["size"] = round(float(details["size"]) * self._units(epic)[0], 6)
            except (KeyError, TypeError, ValueError, CapitalError):
                pass
            rows.append({**row, "epic": epic, "details": details, "dateUTC": row.get("date")})
        return rows

    def all_markets(self) -> list[dict]:
        """Cours du moment des marchés de fast/ig_marches.yaml, une lecture par lot de 50 codes : IG n'a pas de lecture
        « tous les marchés ». Lignes de la forme de Capital.com, sous nos noms, avec la classe d'actifs de notre liste."""
        rows, names = [], list(MARKETS)
        for start in range(0, len(names), BATCH):
            data = self._get("/markets", {"epics": ",".join(MARKETS[name][0] for name in names[start:start + BATCH]), "filter": "SNAPSHOT_ONLY"}) or {}
            for item in data.get("marketDetails") or []:   # un code qu'IG ne connaît plus est omis sans erreur
                name = NAMES.get((item.get("instrument") or {}).get("epic"))
                if name in MARKETS:
                    rows.append({**(item.get("snapshot") or {}), "epic": name, "instrumentType": MARKETS[name][1]})
        return rows

    def allowances(self) -> list[dict]:
        """Limites réelles de la clé, démo comprise (requêtes par minute, points d'historique, abonnements du flux).
        La réponse d'IG contient la clé elle-même : seuls ces champs sortent d'ici, les journaux sont publics."""
        keep = ("allowanceAccountOverall", "allowanceAccountTrading", "allowanceApplicationOverall", "allowanceAccountHistoricalData",
                "concurrentSubscriptionsLimit", "allowEquities", "status")
        return [{key: app.get(key) for key in keep} for app in self._get("/operations/application") or []]

    def crowd(self) -> dict[str, float]:
        """Part des clients d'IG acheteurs sur chaque marché de la liste, en % (les autres sont vendeurs). IG la donne par
        marketId, lu une fois dans la fiche complète des marchés : trois lectures la première fois, puis trois par appel.
        Un marché où IG ne compte aucun client (les deux parts à zéro) n'est pas rendu."""
        names = list(MARKETS)
        for start in range(0, len(names) if not self.market_ids else 0, BATCH):
            data = self._get("/markets", {"epics": ",".join(MARKETS[name][0] for name in names[start:start + BATCH])}) or {}
            for item in data.get("marketDetails") or []:
                inst = item.get("instrument") or {}
                if NAMES.get(inst.get("epic")) in MARKETS and inst.get("marketId"):
                    self.market_ids[NAMES[inst["epic"]]] = inst["marketId"]
        ids, shares = sorted(set(self.market_ids.values())), {}
        for start in range(0, len(ids), BATCH):
            rows = (self._get("/clientsentiment", {"marketIds": ",".join(ids[start:start + BATCH])}) or {}).get("clientSentiments") or []
            shares |= {row.get("marketId"): float(row["longPositionPercentage"]) for row in rows
                       if float(row.get("longPositionPercentage") or 0) + float(row.get("shortPositionPercentage") or 0) > 99}
        return {name: shares[market] for name, market in self.market_ids.items() if market in shares}

    def candles(self, epic: str, resolution: str, start: pd.Timestamp, end: pd.Timestamp, old=False) -> pd.DataFrame:
        """Comme CapitalClient.candles, mais les bougies déjà lues ne sont pas redemandées (10 000 points par semaine).
        La dernière bougie gardée est relue : elle pouvait être encore ouverte."""
        key, path = (epic, resolution), self.folder and self.folder / f"{epic}-{resolution}.csv"
        if path and key not in self.bars and path.exists():
            kept = read_bars(path)
            self.bars[key] = pd.Timestamp(kept.index.name), kept
        since, kept = self.bars.get(key, (None, None))
        refused = sum(self.misses.values())
        # « since » et non la première bougie : un marché fermé au début demandé (nuit, jour férié) ferait tout relire à chaque fois.
        if kept is not None and since <= start <= kept.index[-1]:
            fresh = super().candles(epic, resolution, kept.index[-1], end, old)
            kept = pd.concat([kept[kept.index < kept.index[-1]], fresh]) if len(fresh) else kept
        else:
            kept = super().candles(epic, resolution, start, end, old)
        if kept.empty:
            return kept
        kept = kept[kept.index >= start]
        if sum(self.misses.values()) == refused:   # une fenêtre refusée laisse un trou : rien n'est gardé, la lecture suivante le comble
            self.bars[key] = start, kept
            if path:
                path.parent.mkdir(parents=True, exist_ok=True)
                part = path.with_suffix(".part")   # d'un seul coup : un passage tué pendant l'écriture laisse le fichier d'avant, entier
                kept.to_csv(part, index_label=start.isoformat())   # l'en-tête de l'index dit depuis quand les bougies ont été demandées
                part.replace(path)
        return kept[kept.index <= end]


def client_from_env(**kwargs) -> IGClient:
    """Client de la clé posée dans l'environnement ; sans elle, le programme s'arrête là."""
    keys = [os.environ.get(k) for k in ENV_KEYS]
    if not all(keys):
        raise SystemExit("Secrets IG_API_KEY, IG_IDENTIFIER, IG_PASSWORD absents")
    return IGClient(*keys, **kwargs)


def trial(client: IGClient, epic: str, hold: float = 5.0) -> None:
    """Essai technique en démo : ouvre la plus petite position sur ce marché avec un stop garanti, la referme, et montre
    les réponses brutes d'IG. Sert à vérifier les unités et les dates avant de laisser un bot passer des ordres."""
    details = client.market(epic)
    snap, smallest = details["snapshot"], details["dealingRules"]["minDealSize"]["value"]
    print(f"\nEssai sur {epic} : {details['instrument'].get('name')} | état {snap.get('marketStatus')} | taille minimale {smallest} unités"
          f" | contrat {client.units[epic]}")
    print("   règles :", {k: v.get("value") if isinstance(v, dict) else v for k, v in details["dealingRules"].items()}, "| stop garanti permis :",
          details["instrument"].get("controlledRiskAllowed"))
    rules = details["dealingRules"]
    print("   unités des règles :", {k: v.get("unit") for k, v in rules.items() if isinstance(v, dict)})
    floor = rules["minControlledRiskStopDistance"]   # en points ou en pourcentage du cours, selon le marché
    least = float(floor["value"]) * (float(snap["offer"]) / 100 if floor.get("unit") == "PERCENTAGE" else 1 / client.units[epic][1])
    for guaranteed in (True, False):   # si le stop garanti est refusé sur ce marché, l'essai le dit et continue sans
        distance = max(float(snap["offer"]) * 0.025, least * 1.2 if guaranteed else 0)
        confirm = client.open_position(epic, "BUY", smallest, stop_distance=float(f"{distance:.4g}"), guaranteed_stop=guaranteed)
        print(f"   ouverture (stop garanti : {guaranteed}) :", confirm)
        if confirm.get("dealStatus") == "ACCEPTED":
            break
    time.sleep(hold)
    for held in client.positions():
        position = held["position"]
        if position["dealId"] != confirm.get("dealId"):   # jamais les positions d'un bot
            continue
        print("   position :", {k: position.get(k) for k in ("direction", "size", "level", "stopLevel", "controlledRisk", "createdDateUTC", "currency")}, held["market"]["epic"])
        closed = client.close_position(position["dealId"])
        print("   fermeture :", {k: closed.get(k) for k in ("dealStatus", "rejectReason", "level", "source", "profit", "profitCurrency")})
    print("   historique :", [{k: row.get(k) for k in ("date", "epic", "type", "status")} | {k: (row.get("details") or {}).get(k) for k in ("direction", "size", "level")}
                              for row in client.activity(600)])
    print("   heure UTC du passage :", f"{pd.Timestamp.now(tz='UTC'):%Y-%m-%dT%H:%M:%S}", "| positions restantes :", len(client.positions()))


if __name__ == "__main__":   # lecture seule : connexion, comptes, règles de chaque marché
    client = client_from_env()
    client.login()
    print("Connexion acceptée")
    print("Comptes :", client.account_tags())
    if sys.argv[1:2] == ["essai"]:   # python -m fast.ig essai CODE : un ordre de démo, sur un marché ouvert
        trial(client, sys.argv[2])
        raise SystemExit(0)
    for ours in RULES:
        detail = client.market(ours)
        snap = detail.get("snapshot") or {}
        print(f"{ours} : {(detail.get('instrument') or {}).get('name')} | {snap.get('marketStatus')} | {snap.get('bid')} / {snap.get('offer')}"
              f" | devise {client.currencies.get(ours)} | (unités par contrat, points par unité de prix) {client.units.get(ours)}"
              f" | taille minimale {((detail.get('dealingRules') or {}).get('minDealSize') or {}).get('value')} unités")
