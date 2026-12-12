"""Actus par action : le fil Benzinga servi par Alpaca, pour savoir pourquoi une action bouge.

Usage : python -m fast.actus --mode check

  check  lecture seule : ce que donnent les clés (retard, profondeur de l'historique, volume
         de dépêches, flux en direct), sans afficher ni les clés ni le texte des dépêches

Capital.com ne donne aucune actu dans son API. Alpaca sert celles de Benzinga, chaque
dépêche rattachée à ses actions, avec un historique : de quoi rejouer sur le passé un tri
des actions par leurs actus avant de le brancher en direct. Les clés sont lues dans
ALPACA_API_KEY_ID et ALPACA_API_SECRET_KEY (secrets du dépôt). Documentation :
https://docs.alpaca.markets/us/reference/news-3
"""

from __future__ import annotations

import argparse
import json
import os
import time

import pandas as pd
import requests

REST = "https://data.alpaca.markets/v1beta1/news"
STREAM = "wss://stream.data.alpaca.markets/v1beta1/news"
PAGE = 50   # dépêches par page, le maximum admis


class NewsError(RuntimeError):
    pass


class AlpacaNews:
    def __init__(self, key: str, secret: str, session=None, pause: float = 0.35):
        self.headers = {"APCA-API-KEY-ID": key, "APCA-API-SECRET-KEY": secret}
        self.http = session or requests.Session()
        self.pause = pause   # 200 lectures par minute au plus sur l'offre gratuite

    def page(self, **params) -> dict:
        """Une page de dépêches. Les paramètres vides ne sont pas envoyés."""
        sent = {k: v for k, v in params.items() if v not in (None, "")}
        for wait in (2, 5, 15, None):
            response = self.http.get(REST, headers=self.headers, params=sent, timeout=30)
            if response.status_code != 429 or wait is None:
                break
            time.sleep(wait)
        if response.status_code != 200:
            try:
                reason = str(response.json().get("message", ""))[:160]
            except Exception:
                reason = ""
            raise NewsError(f"HTTP {response.status_code} {reason}".strip())
        return response.json()

    def articles(self, start, end=None, symbols: list[str] | None = None, most: int = 100_000, content: bool = False) -> list[dict]:
        """Les dépêches entre deux instants, de la plus ancienne à la plus récente, page après page."""
        found, token = [], None
        stamp = lambda moment: None if moment is None else pd.Timestamp(moment).tz_convert("UTC").strftime("%Y-%m-%dT%H:%M:%SZ")
        while len(found) < most:
            data = self.page(start=stamp(start), end=stamp(end), symbols=",".join(symbols or []), sort="asc", limit=PAGE,
                             include_content="true" if content else None, page_token=token)
            found += data.get("news") or []
            token = data.get("next_page_token")
            if not token:
                break
            time.sleep(self.pause)
        return found[:most]


def frame(articles: list[dict]) -> pd.DataFrame:
    """Une ligne par dépêche et par action citée : instant de création (UTC), action, source, identifiant."""
    rows = [(item["id"], pd.Timestamp(item["created_at"]), symbol, item.get("source") or "")
            for item in articles for symbol in (item.get("symbols") or [])]
    out = pd.DataFrame(rows, columns=["id", "created", "symbol", "source"])
    if len(out):
        out["created"] = pd.to_datetime(out["created"], utc=True)
    return out


def stream_check(key: str, secret: str, listen_seconds: float = 45.0) -> str:
    """Le flux en direct accepte-t-il ces clés ? Rend une phrase. Rien n'est gardé de ce qui est reçu."""
    try:
        import websocket   # paquet websocket-client, installé seulement pour ce contrôle
    except ImportError:
        return "flux en direct non testé (paquet websocket-client absent)"
    try:
        link = websocket.create_connection(STREAM, timeout=20)
        hello = link.recv()
        link.send(json.dumps({"action": "auth", "key": key, "secret": secret}))
        answer = json.loads(link.recv())
        if not any(item.get("msg") == "authenticated" for item in answer):
            link.close()
            return f"flux en direct refusé : {str(answer)[:160]}"
        link.send(json.dumps({"action": "subscribe", "news": ["*"]}))
        subscribed = json.loads(link.recv())
        got, until = 0, time.monotonic() + listen_seconds
        link.settimeout(5)
        while time.monotonic() < until:
            try:
                got += sum(item.get("T") == "n" for item in json.loads(link.recv()))
            except Exception:
                continue
        link.close()
        return (f"flux en direct accepté (accueil {str(hello)[:60]}, abonnement {str(subscribed)[:80]}), "
                f"{got} dépêches reçues en {listen_seconds:.0f} secondes")
    except Exception as exc:
        return f"flux en direct illisible : {type(exc).__name__} {str(exc)[:160]}"


def check(client: AlpacaNews, now: pd.Timestamp, key: str = "", secret: str = "", say=print) -> int:
    """Ce que donnent les clés. Ni clé ni texte de dépêche dans le journal : il est public."""
    try:
        week = client.articles(now - pd.Timedelta(days=7), now)
    except NewsError as exc:
        say(f"Lecture refusée : {exc}")
        return 1
    table = frame(week)
    created = pd.to_datetime([item["created_at"] for item in week], utc=True)
    say(f"Sept derniers jours : {len(week)} dépêches, dont {sum(bool(item.get('symbols')) for item in week)} rattachées à une action au moins, "
        f"{table['symbol'].nunique() if len(table) else 0} actions citées, sources : {sorted({item.get('source') or '?' for item in week})}")
    if len(week):
        per_day = pd.Series(1, index=created).groupby(created.strftime("%Y-%m-%d %a")).sum()
        say("Par jour : " + ", ".join(f"{day} {count}" for day, count in per_day.items()))
        say(f"Dépêche la plus récente : {created.max():%Y-%m-%d %H:%M:%S} UTC, soit {(now - created.max()).total_seconds() / 60:.0f} minutes avant la lecture")
        sizes = pd.Series([len(item.get("summary") or "") for item in week])
        say(f"Résumé présent dans {int((sizes > 0).mean() * 100)} % des dépêches, {sizes.median():.0f} caractères au milieu")
        top = table["symbol"].value_counts().head(15)
        say("Actions les plus citées : " + ", ".join(f"{symbol} {count}" for symbol, count in top.items()))
    # La doc dit que sans accès temps réel la lecture s'arrête 15 minutes avant maintenant : on le demande pour voir.
    for label, params in (("sans date de fin", {}), ("avec la fin à maintenant", {"end": now.strftime("%Y-%m-%dT%H:%M:%SZ")})):
        try:
            latest = client.page(sort="desc", limit=1, **params).get("news") or []
            say(f"Lecture {label} : acceptée" + (f", dernière dépêche à {latest[0]['created_at']}" if latest else ", aucune dépêche"))
        except NewsError as exc:
            say(f"Lecture {label} : refusée ({exc})")
    if len(week):
        hosts = pd.Series([(item.get("url") or "").split("/")[2] if "//" in (item.get("url") or "") else "sans lien" for item in week])
        say("Sites des liens : " + ", ".join(f"{host} {count}" for host, count in hosts.value_counts().head(6).items()))
        per_stock = pd.Series([len(item.get("symbols") or []) for item in week])
        say(f"Actions par dépêche : {per_stock.median():.0f} au milieu, {int((per_stock == 1).mean() * 100)} % n'en citent qu'une")
    # Jusqu'où remonte l'historique : la plus ancienne dépêche servie, tous titres puis par action.
    for label, symbols in (("tous titres", ""), ("AAPL", "AAPL"), ("TSLA", "TSLA"), ("NVDA", "NVDA")):
        try:
            first = client.page(start="2015-01-01", sort="asc", limit=1, symbols=symbols).get("news") or []
            say(f"Plus ancienne dépêche, {label} : " + (first[0]["created_at"] if first else "aucune"))
        except NewsError as exc:
            say(f"Plus ancienne dépêche, {label} : refusé ({exc})")
    for year in (2015, 2018, 2021, 2024, 2025, 2026):
        try:
            old = client.page(start=f"{year}-01-01", end=f"{year}-01-31", sort="asc", limit=PAGE).get("news") or []
            say(f"Janvier {year}, tous titres : {len(old)} dépêches sur la première page" + (f", la première à {old[0]['created_at']}" if old else ""))
        except NewsError as exc:
            say(f"Janvier {year} : refusé ({exc})")
    if key and secret:
        say(stream_check(key, secret))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check"], default="check")
    parser.parse_args()
    key, secret = os.environ.get("ALPACA_API_KEY_ID"), os.environ.get("ALPACA_API_SECRET_KEY")
    if not key or not secret:
        print("Clés Alpaca absentes des secrets (ALPACA_API_KEY_ID, ALPACA_API_SECRET_KEY)")
        return 1
    return check(AlpacaNews(key.strip(), secret.strip()), pd.Timestamp.now(tz="UTC").floor("s"), key.strip(), secret.strip())


if __name__ == "__main__":
    raise SystemExit(main())
