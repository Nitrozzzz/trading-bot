"""Client Trading 212 (API publique v0, compte Invest).

Points propres à cette API, vérifiés dans sa documentation :
- authentification HTTP Basic, clé en identifiant et secret en mot de passe ;
- quantité positive pour un achat, négative pour une vente, jamais de montant ;
- les appels d'ordre ne sont pas idempotents : un ordre n'est donc jamais relancé
  quand sa réponse est perdue, le passage suivant repart des positions réelles.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import requests

from fast.files import write_json

from ..models import Account, Fill, Order, Position
from .base import BrokerError, round_down

BASE_URLS = {
    "demo": "https://demo.trading212.com/api/v0",
    "live": "https://live.trading212.com/api/v0",
}
INSTRUMENT_CACHE_DAYS = 7
QUANTITY_DECIMALS = (4, 3, 2, 1, 0)
SETTLED = {"FILLED", "REJECTED", "CANCELLED"}


class Trading212Broker:
    def __init__(
        self,
        api_key: str,
        api_secret: str,
        mode: str,
        assets: list[dict],
        cache_path: Path | None = None,
        session: requests.Session | None = None,
        sleep=time.sleep,
    ):
        if mode not in BASE_URLS:
            raise BrokerError(f"mode Trading 212 inconnu : {mode}")
        self.mode = mode
        self.base_url = BASE_URLS[mode]
        self.assets = assets
        self.cache_path = cache_path
        self.session = session or requests.Session()
        self.session.auth = (api_key, api_secret)
        self.sleep = sleep
        self._tickers: dict[str, str] | None = None
        self._raw_positions: dict[str, dict] = {}

    # --- HTTP -----------------------------------------------------------------

    def _request(self, method: str, path: str, body: dict | None = None):
        url = self.base_url + path
        attempts = 3 if method == "GET" else 1   # un ordre n'est jamais relancé
        for attempt in range(attempts):
            resp = self.session.request(method, url, json=body, timeout=30)
            if resp.status_code == 429 and attempt < attempts - 1:
                self.sleep(_retry_delay(resp))
                continue
            return resp

    def _get(self, path: str):
        resp = self._request("GET", path)
        if resp.status_code != 200:
            raise BrokerError(f"Trading 212 GET {path} : HTTP {resp.status_code} {resp.text[:200]}")
        return resp.json()

    # --- Instruments ----------------------------------------------------------

    def instruments(self) -> list[dict]:
        wanted = sorted({a["isin"] for a in self.assets})
        if self.cache_path and self.cache_path.exists():
            cached = json.loads(self.cache_path.read_text(encoding="utf-8"))
            age_days = (time.time() - cached.get("fetched_at", 0)) / 86400
            if cached.get("mode") == self.mode and cached.get("isins") == wanted and age_days < INSTRUMENT_CACHE_DAYS:
                return cached["instruments"]
        data = [i for i in self._get("/equity/metadata/instruments") if i.get("isin") in wanted]
        if self.cache_path:   # d'un seul coup : coupé en pleine écriture, le cache ferait planter tous les passages suivants
            write_json(self.cache_path, {"fetched_at": time.time(), "mode": self.mode, "isins": wanted, "instruments": data})
        return data

    def tickers(self) -> dict[str, str]:
        """Identifiant d'actif -> ticker Trading 212, résolu par ISIN sur une ligne en euros."""
        if self._tickers is None:
            self._tickers = resolve_tickers(self.assets, self.instruments())
        return self._tickers

    # --- Compte ---------------------------------------------------------------

    def summary(self) -> dict:
        return self._get("/equity/account/summary")

    def account(self) -> Account:
        summary = self.summary()
        currency = summary.get("currency")
        if currency != "EUR":
            raise BrokerError(f"compte Trading 212 en {currency}, le bot attend un compte en euros")
        by_ticker = {t: a for a, t in self.tickers().items()}
        positions: dict[str, Position] = {}
        self._raw_positions = {}
        for raw in self._get("/equity/positions"):
            ticker = (raw.get("instrument") or {}).get("ticker")
            aid = by_ticker.get(ticker)
            if aid is None:
                continue  # ligne ouverte hors du bot : il n'y touche pas
            if raw.get("quantity") is None:   # sautée, la ligne passerait pour vendue sans rien rapporter : même fausse perte
                raise BrokerError(f"quantité de la ligne {ticker} illisible")
            qty = float(raw["quantity"])
            if qty <= 0:
                continue
            value = float((raw.get("walletImpact") or {}).get("currentValue") or qty * float(raw.get("currentPrice") or 0))
            if value <= 0:   # comptée à zéro, la ligne passerait pour une perte et déclencherait le coupe-circuit
                raise BrokerError(f"valeur de la ligne {ticker} illisible")
            positions[aid] = Position(aid, qty, value / qty, value)
            self._raw_positions[aid] = raw
        cash = summary.get("cash") or {}
        if cash.get("availableToTrade") is None:
            raise BrokerError("liquidités du compte Trading 212 illisibles")
        return Account(float(cash["availableToTrade"]), positions, float(cash.get("reservedForOrders") or 0))

    def pending_tickers(self) -> set[str]:
        return {o.get("ticker") or (o.get("instrument") or {}).get("ticker") for o in self._get("/equity/orders")}

    # --- Ordres ---------------------------------------------------------------

    def execute(self, order: Order, price_hint: float) -> Fill:
        ticker = self.tickers().get(order.asset_id)
        if ticker is None:
            return Fill(order, "skipped", message="instrument introuvable chez Trading 212")
        if ticker in self.pending_tickers():
            return Fill(order, "pending", message="un ordre est déjà en attente sur ce titre")

        raw = self._raw_positions.get(order.asset_id)
        if order.side == "sell":
            if raw is None:
                return Fill(order, "skipped", message="aucune position à vendre")
            # 0 disponible (ligne dans un « pie », ordre du propriétaire en cours) n'est pas « champ absent »
            free = raw.get("quantityAvailableForTrading")
            available = float(raw.get("quantity") or 0) if free is None else float(free)
            held = float(raw.get("quantity") or 0)
            value = float((raw.get("walletImpact") or {}).get("currentValue") or 0)
            price = value / held if held > 0 and value > 0 else price_hint
            if available <= 0 or price <= 0:
                return Fill(order, "skipped", message="quantité disponible nulle")
            wanted = available if order.close else min(available, order.value_eur / price)
            candidates = [wanted] if order.close else []
            candidates += [round_down(wanted, d) for d in QUANTITY_DECIMALS]
            sign = -1.0
        else:
            price = price_hint
            if price <= 0:
                return Fill(order, "error", message="prix inconnu")
            wanted = order.value_eur / price
            candidates = [round_down(wanted, d) for d in QUANTITY_DECIMALS]
            sign = 1.0

        tried: set[float] = set()
        last_error = "quantité nulle après arrondi"
        for qty in candidates:
            if qty <= 0 or qty in tried:
                continue
            tried.add(qty)
            try:
                resp = self._request(
                    "POST",
                    "/equity/orders/market",
                    {"ticker": ticker, "quantity": sign * qty, "extendedHours": False},
                )
            except requests.RequestException as exc:
                # Réponse perdue : l'ordre est peut-être passé. On ne relance pas.
                return Fill(order, "error", quantity=qty, price=price, message=f"réseau : {exc}")
            if resp.status_code == 200:
                return self._fill_from_response(order, resp.json(), qty, price, ticker)
            last_error = f"HTTP {resp.status_code} {resp.text[:200]}"
            if resp.status_code == 400 and "precision" in resp.text.lower():
                continue  # ordre refusé pour trop de décimales : essai avec moins
            break
        return Fill(order, "rejected", price=price, message=last_error)

    def _past_status(self, ref: str, ticker: str) -> str | None:
        """Statut d'un ordre sorti de la liste des ordres en attente, lu dans l'historique (droit « history:orders » de la clé)."""
        resp = self._request("GET", f"/equity/history/orders?ticker={ticker}&limit=50")
        if resp.status_code != 200:
            return None
        orders = (item.get("order") or item for item in resp.json().get("items") or [])
        return next((o.get("status") for o in orders if str(o.get("id")) == ref), None)

    def _fill_from_response(self, order: Order, data: dict, qty: float, price: float, ticker: str) -> Fill:
        ref = str(data.get("id", ""))
        status = data.get("status", "")
        for _ in range(5):
            if status in SETTLED or not ref:
                break
            self.sleep(1.2)
            resp = self._request("GET", f"/equity/orders/{ref}")
            if resp.status_code == 404:   # exécuté, refusé ou annulé : seul l'historique le dit
                status = self._past_status(ref, ticker) or status
            if resp.status_code == 200:
                status = resp.json().get("status", status)
        if status == "FILLED":
            return Fill(order, "filled", quantity=qty, price=price, value_eur=qty * price, broker_ref=ref)
        if status in {"REJECTED", "CANCELLED"}:
            return Fill(order, "rejected", broker_ref=ref, message=f"statut {status}")
        return Fill(order, "pending", quantity=qty, price=price, value_eur=qty * price,
                    broker_ref=ref, message=f"statut {status}")


def resolve_tickers(assets: list[dict], instruments: list[dict]) -> dict[str, str]:
    """Choisit pour chaque actif la ligne en euros de son ISIN.

    Si plusieurs places cotent le même ISIN en euros, on prend celle dont le
    ticker commence par le symbole attendu (par exemple EUNL pour EUNL.DE), ou
    celle imposée par `t212_ticker` dans la configuration.
    """
    out: dict[str, str] = {}
    for asset in assets:
        if asset.get("t212_ticker"):
            out[asset["id"]] = asset["t212_ticker"]
            continue
        matches = [
            i for i in instruments
            if i.get("isin") == asset["isin"] and i.get("currencyCode") == "EUR"
        ]
        if not matches:
            continue
        root = (asset.get("yahoo") or "").split(".")[0].upper()
        preferred = [i for i in matches if root and i["ticker"].upper().startswith(root)]
        chosen = sorted(preferred or matches, key=lambda i: i["ticker"])[0]
        out[asset["id"]] = chosen["ticker"]
    return out


def _retry_delay(resp) -> float:
    reset = resp.headers.get("x-ratelimit-reset")
    try:
        delay = float(reset) - time.time()
    except (TypeError, ValueError):
        delay = 5.0
    return min(max(delay, 1.0), 60.0)
