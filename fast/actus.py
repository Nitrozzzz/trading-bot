"""Actus par action : les dépêches servies par Alpaca, pour savoir pourquoi une action bouge.

Usage : python -m fast.actus --mode check|finnhub

  check    lecture seule : ce que donnent les clés Alpaca (retard, profondeur de l'historique,
           volume de dépêches, flux en direct), sans afficher ni les clés ni le texte des dépêches
  finnhub  lecture seule : ce que donne la clé Finnhub gratuite, action par action, et jusqu'où
           remonte son historique

Capital.com ne donne aucune actu dans son API. Alpaca en sert, chaque dépêche rattachée à une
action. Mesuré le 13 décembre 2026 sur l'offre gratuite : 1 450 à 2 000 dépêches par jour de
bourse, source « fiscal.ai » (et non Benzinga comme l'annonçait la documentation de 2022),
flux en direct accepté, historique servi depuis le 29 avril 2026 seulement. Les clés sont lues
dans ALPACA_API_KEY_ID et ALPACA_API_SECRET_KEY, celle de Finnhub dans FINNHUB_API_KEY (secrets
du dépôt). Documentation : https://docs.alpaca.markets/us/reference/news-3 et
https://finnhub.io/docs/api/company-news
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
FINNHUB = "https://finnhub.io/api/v1/company-news"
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


def finnhub_check(key: str, now: pd.Timestamp, session=None, say=print) -> int:
    """Ce que donne la clé Finnhub gratuite : actus par action, et jusqu'où remonte l'historique.
    La clé part dans un en-tête, jamais dans l'adresse. Ni clé ni texte de dépêche dans le journal."""
    http = session or requests.Session()
    day = lambda moment: f"{moment:%Y-%m-%d}"
    spans = [("7 derniers jours", now - pd.Timedelta(days=7), now)]
    spans += [(f"il y a {months} mois", now - pd.DateOffset(months=months), now - pd.DateOffset(months=months) + pd.Timedelta(days=7))
              for months in (3, 6, 11, 13, 18, 24, 48)]
    refused = 0
    for symbol in ("AAPL", "TSLA", "SMCI"):
        for label, start, end in spans:
            response = http.get(FINNHUB, headers={"X-Finnhub-Token": key}, timeout=30,
                                params={"symbol": symbol, "from": day(start), "to": day(end)})
            if response.status_code != 200:
                refused += 1
                say(f"Finnhub {symbol}, {label} : refusé (HTTP {response.status_code})")
                time.sleep(1.1)
                continue
            items = response.json() or []
            stamps = pd.to_datetime([item.get("datetime") for item in items], unit="s", utc=True) if items else []
            sources = pd.Series([item.get("source") or "?" for item in items]).value_counts().head(4)
            text = f"Finnhub {symbol}, {label} ({day(start)} au {day(end)}) : {len(items)} dépêches"
            if len(items):
                text += (f", de {min(stamps):%Y-%m-%d %H:%M} à {max(stamps):%Y-%m-%d %H:%M} UTC, résumé dans "
                         f"{int(sum(bool(item.get('summary')) for item in items) / len(items) * 100)} %, sources : "
                         + ", ".join(f"{name} {count}" for name, count in sources.items()))
            say(text)
            time.sleep(1.1)   # 60 lectures par minute au plus sur l'offre gratuite
    return 1 if refused == 3 * len(spans) else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "finnhub"], default="check")
    args = parser.parse_args()
    key, secret = os.environ.get("ALPACA_API_KEY_ID"), os.environ.get("ALPACA_API_SECRET_KEY")
    if args.mode == "check" and (not key or not secret):
        print("Clés Alpaca absentes des secrets (ALPACA_API_KEY_ID, ALPACA_API_SECRET_KEY)")
        return 1
    now = pd.Timestamp.now(tz="UTC").floor("s")
    if args.mode == "finnhub":
        token = (os.environ.get("FINNHUB_API_KEY") or "").strip()
        if not token:
            print("Clé Finnhub absente des secrets (FINNHUB_API_KEY)")
            return 1
        return finnhub_check(token, now)
    return check(AlpacaNews(key.strip(), secret.strip()), now, key.strip(), secret.strip())


if __name__ == "__main__":
    raise SystemExit(main())
