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
import time

import pandas as pd

from fast.capital import COLUMNS, AccessRefused, CapitalClient, CapitalError

DEMO_URL = "https://demo-api.ig.com/gateway/deal"
LIVE_URL = "https://api.ig.com/gateway/deal"
ENV_KEYS = ("IG_API_KEY", "IG_IDENTIFIER", "IG_PASSWORD")

# Version de chaque point d'entrée (net-labs.ig.com/rest-trading-api-reference.html).
VERSIONS = {"/session": "1", "/positions": "2", "/positions/otc": "2", "/prices": "3", "/history/activity": "3",
            "/history/transactions": "2", "/markets": "1"}


def _version(method: str, path: str) -> str:
    if method == "DELETE" and path == "/positions/otc":
        return "1"
    if path.startswith("/markets/"):
        return "3"
    return VERSIONS.get(path, VERSIONS.get("/" + path.strip("/").split("/")[0], "1"))


class IGClient(CapitalClient):
    demo_url = DEMO_URL

    def __init__(self, api_key: str, identifier: str, password: str, base_url: str = DEMO_URL, gap: float = 2.1, **kwargs):
        super().__init__(api_key, identifier, password, base_url=base_url, **kwargs)
        self.gap = gap          # secondes entre deux requêtes : 30 par minute au plus
        self.last_call = 0.0
        self.allowance: dict = {}   # points d'historique restants cette semaine, tels qu'IG les donne
        self.bars: dict[tuple[str, str], pd.DataFrame] = {}

    def _pace(self) -> None:
        wait = self.last_call + self.gap - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        self.last_call = time.monotonic()

    def _headers(self, version: str) -> dict:
        return {"X-IG-API-KEY": self.api_key, "Version": version, "Accept": "application/json; charset=UTF-8", **self.tokens}

    def login(self) -> None:
        self._pace()
        response = self.http.post(f"{self.base_url}/session", headers=self._headers("2"),
                                  json={"identifier": self.identifier, "password": self.password}, timeout=30)
        try:
            body = response.json() or {}
        except Exception:
            body = {}
        if response.status_code != 200:
            reason = str(body.get("errorCode", ""))[:120]
            # Dépassement de quota (error.public-api.exceeded-...) : passager, pas un refus du compte.
            refusal = AccessRefused if response.status_code in (401, 403) and "exceeded" not in reason else CapitalError
            raise refusal(f"Connexion refusée par IG (HTTP {response.status_code}{' ' + reason if reason else ''})")
        self.access = {"comptes": len(body.get("accounts") or [])}
        self.tokens = {"CST": response.headers["CST"], "X-SECURITY-TOKEN": response.headers["X-SECURITY-TOKEN"]}
        if self.account:
            self._use_account()

    def _request(self, method: str, path: str, params: dict | None = None, body: dict | None = None):
        path = path.removeprefix("/api/v1")
        headers = self._headers(_version(method, path))
        if method == "DELETE" and body is not None:   # IG ferme une position par un POST marqué DELETE, avec un corps
            method, headers["_method"] = "POST", "DELETE"
        if path.startswith("/prices/"):
            params = {k: v for k, v in (params or {}).items() if k != "max"} | {"pageSize": 0}
        self._pace()
        return self.http.request(method, f"{self.base_url}{path}", headers=headers, params=params, json=body, timeout=30)

    def _raw(self, method: str, path: str, body: dict | None = None) -> dict:
        if method == "PUT" and body:   # bascule de compte (CapitalClient._use_account) : IG demande aussi defaultAccount
            body = {**body, "defaultAccount": False}
        response = self._request(method, path, body=body)
        try:
            payload = response.json() or {}
        except Exception:
            payload = {}
        if response.status_code != 200:
            raise CapitalError(f"{method} {path} : HTTP {response.status_code} {str(payload.get('errorCode', ''))[:80]}".strip())
        for name in ("CST", "X-SECURITY-TOKEN"):
            if response.headers.get(name):
                self.tokens[name] = response.headers[name]
        return payload

    def _send(self, method: str, path: str, params: dict | None = None, body: dict | None = None):
        for attempt in range(2):
            if not self.tokens:
                self.login()
            response = self._request(method, path, params, body)
            if response.status_code == 401 and attempt == 0:
                self.tokens = {}
                continue
            return response
        raise CapitalError(f"{method} {path} : session refusée")

    def _get(self, path, params=None, empty_statuses=()):
        data = super()._get(path, params, empty_statuses)
        if data and path.removeprefix("/api/v1").startswith("/prices/"):
            self.allowance = (data.get("metadata") or {}).get("allowance") or self.allowance
        return data

    def confirm(self, deal_reference: str) -> dict:
        data = super().confirm(deal_reference)
        return {**data, "rejectReason": data.get("reason")} if data.get("dealStatus") == "REJECTED" else data

    def open_position(self, epic, direction, size, stop_distance=None, guaranteed_stop=False, stop_level=None) -> dict:
        if self.base_url != self.demo_url:
            raise CapitalError("Ordres réservés au serveur de démonstration")
        if direction not in ("BUY", "SELL"):
            raise ValueError(direction)
        currency = (((self.market(epic).get("instrument") or {}).get("currencies") or [{}])[0]).get("code")
        body = {"epic": epic, "expiry": "-", "direction": direction, "size": size, "orderType": "MARKET",
                "currencyCode": currency, "forceOpen": True, "guaranteedStop": bool(guaranteed_stop)}
        if stop_level:
            body["stopLevel"] = stop_level
        elif stop_distance:
            body["stopDistance"] = stop_distance
        reference = self._write("POST", "/positions/otc", body)["dealReference"]
        return self.confirm(reference)

    def _write(self, method: str, path: str, body: dict | None = None) -> dict:
        if method == "DELETE" and path.startswith("/api/v1/positions/"):   # appel de CapitalClient.close_position
            held = self._held(path.rsplit("/", 1)[1])
            if held is None:
                raise CapitalError("position introuvable sur le compte")
            position = held["position"]
            path, body = "/positions/otc", {"dealId": position["dealId"], "size": position["size"], "orderType": "MARKET",
                                            "direction": "SELL" if position["direction"] == "BUY" else "BUY", "expiry": "-"}
        return super()._write(method, path, body)

    def activity(self, last_seconds: int = 3600) -> list[dict]:
        end = pd.Timestamp.now(tz="UTC")
        start = end - pd.Timedelta(seconds=min(int(last_seconds), 86400))
        data = self._get("/history/activity", {"from": f"{start:%Y-%m-%dT%H:%M:%S}", "to": f"{end:%Y-%m-%dT%H:%M:%S}",
                                               "detailed": "true", "pageSize": 500}) or {}
        # shortcut: champ « date » d'IG pris pour de l'UTC, à vérifier sur le premier ordre démo.
        return [{**row, "dateUTC": row.get("date")} for row in data.get("activities", [])]

    def all_markets(self) -> list[dict]:
        raise CapitalError("IG ne donne pas tous les marchés en une lecture : passer par navigation() ou markets()")

    def candles(self, epic: str, resolution: str, start: pd.Timestamp, end: pd.Timestamp, old=False) -> pd.DataFrame:
        """Comme CapitalClient.candles, mais les bougies déjà lues ne sont pas redemandées (10 000 points par semaine).
        La dernière bougie gardée est relue : elle pouvait être encore ouverte."""
        key = (epic, resolution)
        kept = self.bars.get(key, pd.DataFrame(columns=COLUMNS))
        if len(kept) and kept.index[0] <= start:
            fresh = super().candles(epic, resolution, kept.index[-1], end, old)
            kept = pd.concat([kept[kept.index < kept.index[-1]], fresh])
        else:
            kept = super().candles(epic, resolution, start, end, old)
        self.bars[key] = kept = kept[~kept.index.duplicated(keep="last")].sort_index()
        return kept[(kept.index >= start) & (kept.index <= end)]


def client_from_env(env=os.environ, **kwargs) -> IGClient | None:
    keys = [env.get(k) for k in ENV_KEYS]
    return IGClient(*keys, **kwargs) if all(keys) else None


# Marchés du bot complet, à chercher chez IG : leur code (epic) n'est pas le même que chez Capital.com.
PROBE_TERMS = {"DE40": "Germany 40", "US100": "US Tech 100", "GOLD": "Spot Gold", "USDJPY": "USD/JPY"}


if __name__ == "__main__":   # lecture seule : connexion, comptes, codes des marchés et règles de taille, une bougie
    client = client_from_env(account=None)
    if client is None:
        raise SystemExit("Secrets IG_API_KEY, IG_IDENTIFIER, IG_PASSWORD absents")
    client.login()
    print("Connexion acceptée :", client.access)
    print("Comptes :", client.account_tags())
    for ours, term in PROBE_TERMS.items():
        found = client.markets(term)[:6]
        print(f"\n{ours} ({term}) : {len(found)} résultats")
        for m in found:
            print("  ", {k: m.get(k) for k in ("epic", "instrumentName", "instrumentType", "expiry", "bid", "offer", "marketStatus")})
        cash = next((m for m in found if m.get("expiry") == "-"), None)
        if cash:
            detail = client.market(cash["epic"])
            inst, rules = detail.get("instrument") or {}, detail.get("dealingRules") or {}
            print("   règles :", {k: inst.get(k) for k in ("epic", "type", "lotSize", "contractSize", "valueOfOnePip", "onePipMeans",
                                                         "scalingFactor", "controlledRiskAllowed", "currencies")})
            print("   tailles et stops :", {k: (rules.get(k) or {}).get("value") for k in ("minDealSize", "minNormalStopOrLimitDistance",
                                                                                         "minControlledRiskStopDistance")})
    first = next(iter(client.markets("Germany 40")), None)
    if first:
        end = pd.Timestamp.now(tz="UTC")
        bars = client.candles(first["epic"], "MINUTE_30", end - pd.Timedelta(hours=6), end)
        print(f"\nBougies de 30 min sur 6 h ({first['epic']}) :", len(bars), "| points restants cette semaine :", client.allowance)
