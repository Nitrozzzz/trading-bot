"""Client Bitvavo (API REST v2), marchés au comptant en euros.

La clé doit porter les droits « Read-only » et « Trade digital assets », jamais
« Withdraw digital assets ».
"""

from __future__ import annotations

import hashlib
import hmac
import json
import time
import uuid

import requests

from ..models import Account, Fill, Order, Position
from .base import BrokerError, round_down

BASE_URL = "https://api.bitvavo.com/v2"


def sign(secret: str, timestamp_ms: int, method: str, path: str, body: str) -> str:
    """Signature HMAC-SHA256 : horodatage + méthode + chemin (avec /v2) + corps."""
    message = f"{timestamp_ms}{method}{path}{body}"
    return hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()


class BitvavoBroker:
    name = "bitvavo"
    mode = "live"

    def __init__(
        self,
        api_key: str,
        api_secret: str,
        assets: list[dict],
        operator_id: int,
        session: requests.Session | None = None,
        clock=time.time,
    ):
        self.api_key = api_key
        self.api_secret = api_secret
        self.assets = assets
        self.operator_id = int(operator_id)
        self.session = session or requests.Session()
        self.clock = clock
        self._markets: dict[str, dict] = {}
        self._available: dict[str, float] = {}

    # --- HTTP -----------------------------------------------------------------

    def _private(self, method: str, path: str, body: dict | None = None):
        payload = json.dumps(body, separators=(",", ":")) if body is not None else ""
        timestamp = int(self.clock() * 1000)
        headers = {
            "Bitvavo-Access-Key": self.api_key,
            "Bitvavo-Access-Timestamp": str(timestamp),
            "Bitvavo-Access-Signature": sign(self.api_secret, timestamp, method, "/v2" + path, payload),
            "Bitvavo-Access-Window": "10000",
            "Content-Type": "application/json",
        }
        return self.session.request(
            method, BASE_URL + path, data=payload or None, headers=headers, timeout=30
        )

    def _public(self, path: str, params: dict | None = None):
        resp = self.session.get(BASE_URL + path, params=params, timeout=30)
        if resp.status_code != 200:
            raise BrokerError(f"Bitvavo GET {path} : HTTP {resp.status_code} {resp.text[:200]}")
        return resp.json()

    # --- Marchés et compte ----------------------------------------------------

    def market_info(self, market: str) -> dict:
        if market not in self._markets:
            data = self._public("/markets", {"market": market})
            self._markets[market] = data[0] if isinstance(data, list) else data
        return self._markets[market]

    def price(self, market: str) -> float:
        return float(self._public("/ticker/price", {"market": market})["price"])

    def account(self) -> Account:
        resp = self._private("GET", "/balance")
        if resp.status_code != 200:
            raise BrokerError(f"Bitvavo GET /balance : HTTP {resp.status_code} {resp.text[:200]}")
        balances = {b["symbol"]: float(b.get("available") or 0) for b in resp.json()}
        self._available = balances
        positions: dict[str, Position] = {}
        for asset in self.assets:
            base = asset["market"].split("-")[0]
            qty = balances.get(base, 0.0)
            if qty <= 0:
                continue
            price = self.price(asset["market"])
            positions[asset["id"]] = Position(asset["id"], qty, price, qty * price)
        return Account(cash=balances.get("EUR", 0.0), positions=positions)

    # --- Ordres ---------------------------------------------------------------

    def execute(self, order: Order, price_hint: float) -> Fill:
        asset = next((a for a in self.assets if a["id"] == order.asset_id), None)
        if asset is None:
            return Fill(order, "error", message="actif hors de la poche crypto")
        market = asset["market"]
        info = self.market_info(market)
        if info.get("status") != "trading":
            return Fill(order, "skipped", message=f"marché {market} fermé ({info.get('status')})")
        min_quote = float(info.get("minOrderInQuoteAsset") or 5)

        body = {
            "market": market,
            "side": order.side,
            "orderType": "market",
            "operatorId": self.operator_id,
            "clientOrderId": str(uuid.uuid4()),
            "responseRequired": True,
        }
        if order.side == "sell" and order.close:
            base = market.split("-")[0]
            decimals = int(info.get("quantityDecimals", 8))
            amount = round_down(self._available.get(base, 0.0), decimals)
            if amount <= 0:
                return Fill(order, "skipped", message="aucune position à vendre")
            body["amount"] = f"{amount:.{decimals}f}"
        else:
            if order.value_eur < min_quote:
                return Fill(order, "skipped", message=f"sous le minimum de {min_quote:g} EUR")
            body["amountQuote"] = f"{round_down(order.value_eur, 2):.2f}"

        try:
            resp = self._private("POST", "/order", body)
        except requests.RequestException as exc:
            # Réponse perdue : l'ordre est peut-être passé. On ne relance pas.
            return Fill(order, "error", message=f"réseau : {exc}")
        if resp.status_code != 200:
            return Fill(order, "rejected", message=f"HTTP {resp.status_code} {resp.text[:200]}")

        data = resp.json()
        qty = float(data.get("filledAmount") or 0)
        value = float(data.get("filledAmountQuote") or 0)
        fee = float(data.get("feePaid") or 0) if data.get("feeCurrency") == "EUR" else 0.0
        status = "filled" if data.get("status") == "filled" else "pending"
        return Fill(
            order,
            status,
            quantity=qty,
            price=value / qty if qty > 0 else price_hint,
            value_eur=value,
            fee_eur=fee,
            broker_ref=str(data.get("orderId", "")),
            message="" if status == "filled" else f"statut {data.get('status')}",
        )
