"""Actus par action : les dépêches servies par Alpaca, pour savoir pourquoi une action bouge.

Usage : python -m fast.actus --mode check|finnhub|retard|etude [--hours 5.5] [--days 150] [--budget 200]

  check    lecture seule : ce que donnent les clés Alpaca (retard, profondeur de l'historique,
           volume de dépêches, flux en direct), sans afficher ni les clés ni le texte des dépêches
  finnhub  lecture seule : ce que donne la clé Finnhub gratuite, action par action, et jusqu'où
           remonte son historique
  retard   écoute les deux flux en séance et note l'heure d'arrivée de chaque dépêche : le retard
           de chaque source, et quel flux annonce un événement le premier
  etude    croise l'historique des dépêches Alpaca avec les cours à la minute du courtier : le cours bouge-t-il
           après l'arrivée d'une dépêche, et que rend le fait de suivre sa première réaction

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
import random
import threading
import time
from pathlib import Path

import numpy as np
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


# --- Retard des deux flux, mesuré en séance -----------------------------------------------

LATENCY_DIR = Path(__file__).resolve().parent / "data" / "actus"
LATENCY_REPORT = Path(__file__).resolve().parent / "RESULTATS-actus-retard.md"
LATENCY_FIELDS = ["flux", "recu_utc", "publie_utc", "actions", "source", "site", "cle"]
# Actions suivies chez Finnhub (une lecture par action et par minute, 60 lectures par minute au plus) : les plus traitées.
WATCH = ["NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "META", "GOOGL", "AMD", "PLTR", "COIN", "MSTR", "NFLX", "SMCI", "AVGO", "INTC",
         "MU", "ORCL", "BA", "JPM", "DIS"]
QUIET_MINUTES = 30   # une action sans dépêche depuis ce temps : la suivante ouvre un nouvel événement


def _host(url: str | None) -> str:
    return url.split("/")[2] if url and "//" in url else ""


def alpaca_rows(items: list[dict], received: pd.Timestamp) -> list[dict]:
    """Les dépêches d'un message du flux Alpaca, sans leur texte : heure de réception, heure de publication, actions."""
    return [{"flux": "alpaca", "recu_utc": received.isoformat(), "publie_utc": item.get("created_at") or "",
             "actions": " ".join(item.get("symbols") or []), "source": item.get("source") or "", "site": _host(item.get("url")),
             "cle": f"a{item.get('id')}"} for item in items if item.get("T") == "n"]


def finnhub_rows(items: list[dict], symbol: str, received: pd.Timestamp, known: set, first_read: bool) -> list[dict]:
    """Les dépêches Finnhub d'une action que l'on n'avait pas encore vues. À la première lecture d'une action elles
    étaient déjà là, sans heure d'arrivée mesurable : retenues pour ne pas les recompter, pas notées."""
    rows = []
    for item in items:
        key = f"f{item.get('id')}"
        if key in known:
            continue
        known.add(key)
        if first_read:
            continue
        published = pd.Timestamp(item["datetime"], unit="s", tz="UTC").isoformat() if item.get("datetime") else ""
        rows.append({"flux": "finnhub", "recu_utc": received.isoformat(), "publie_utc": published, "actions": symbol,
                     "source": item.get("source") or "", "site": "", "cle": key})
    return rows


def latency_summary(table: pd.DataFrame) -> dict:
    """Ce que dit l'écoute : le retard de chaque flux et de chaque source (réception moins publication), puis, action
    par action, quel flux a annoncé chaque événement le premier. Un événement s'ouvre à la première dépêche d'une
    action restée sans dépêche pendant une demi-heure, tous flux confondus."""
    table = table.copy()
    table["recu"] = pd.to_datetime(table["recu_utc"], utc=True)
    table["publie"] = pd.to_datetime(table["publie_utc"], utc=True, errors="coerce")
    table["retard"] = (table["recu"] - table["publie"]).dt.total_seconds()
    timed = table[table["retard"].notna() & (table["retard"] > -120)]   # sans plafond : le 14/12/2026 il cachait 46 des 61 dépêches Benzinga de Finnhub
    delays = [{"flux": feed, "source": source, "depeches": int(len(group)), "median_s": float(group["retard"].median()),
               "p90_s": float(group["retard"].quantile(0.9)), "sous_une_minute": float((group["retard"] < 60).mean())}
              for (feed, source), group in timed.groupby(["flux", "source"]) if len(group) >= 5]
    by_feed = [{"flux": feed, "depeches": int(len(group)), "median_s": float(group["retard"].median()), "p90_s": float(group["retard"].quantile(0.9)),
                "sous_une_minute": float((group["retard"] < 60).mean())} for feed, group in timed.groupby("flux")]
    events = []
    rows = [(row.recu, symbol, row.flux) for row in table.itertuples() for symbol in str(row.actions).split() if symbol in WATCH]
    last: dict[str, pd.Timestamp] = {}
    for received, symbol, feed in sorted(rows):
        quiet = symbol not in last or (received - last[symbol]).total_seconds() > QUIET_MINUTES * 60
        last[symbol] = received
        if quiet:
            events.append({"action": symbol, "debut": received, "premier": feed, "autre_s": None})
        elif events:
            event = next(e for e in reversed(events) if e["action"] == symbol)
            if feed != event["premier"] and event["autre_s"] is None:
                event["autre_s"] = (received - event["debut"]).total_seconds()
    watched = {feed: sum(1 for _, _, f in rows if f == feed) for feed in ("alpaca", "finnhub")}
    return {"flux": by_feed, "sources": sorted(delays, key=lambda r: (r["flux"], r["median_s"])), "evenements": events, "suivies": watched}


def _span(seconds: float) -> str:
    """Une durée lisible : en secondes sous deux minutes, en minutes sous deux heures, en heures au-delà."""
    if seconds < 120:
        return f"{seconds:.0f} s"
    return f"{seconds / 60:.0f} min" if seconds < 7200 else f"{seconds / 3600:.1f} h".replace(".", ",")


def latency_markdown(summary: dict, started: pd.Timestamp, ended: pd.Timestamp, counts: dict) -> str:
    fr = lambda value, digits=0: f"{value:.{digits}f}".replace(".", ",")
    lines = ["# Actus par action : quel flux sort l'info en premier", "",
             f"Écoute du {started:%d/%m/%Y %H:%M} au {ended:%H:%M} UTC. Deux flux gratuits : Alpaca (flux en direct, toutes les actions) et "
             f"Finnhub (une lecture par minute de {len(WATCH)} actions très traitées). Reçues : {counts.get('alpaca', 0)} dépêches d'Alpaca, "
             f"{counts.get('finnhub', 0)} de Finnhub. Le texte des dépêches n'est pas gardé.", "",
             "Le retard est l'heure de réception moins l'heure de publication donnée par le flux. Pour Finnhub il contient jusqu'à "
             "une minute d'attente entre deux lectures.", "",
             "## Retard par flux", "", "| Flux | Dépêches | Retard au milieu | 9 sur 10 sous | Sous une minute |", "|---|---:|---:|---:|---:|"]
    lines += [f"| {r['flux']} | {r['depeches']} | {_span(r['median_s'])} | {_span(r['p90_s'])} | {fr(r['sous_une_minute'] * 100)} % |" for r in summary["flux"]]
    lines += ["", "## Retard par source", "", "| Flux | Source | Dépêches | Retard au milieu | 9 sur 10 sous | Sous une minute |", "|---|---|---:|---:|---:|---:|"]
    lines += [f"| {r['flux']} | {r['source']} | {r['depeches']} | {_span(r['median_s'])} | {_span(r['p90_s'])} | {fr(r['sous_une_minute'] * 100)} % |"
              for r in summary["sources"]]
    events = summary["evenements"]
    lines += ["", "## Qui annonce un événement le premier", "",
              f"Sur les {len(WATCH)} actions suivies par les deux flux. Un événement s'ouvre à la première dépêche d'une action restée "
              f"{QUIET_MINUTES} minutes sans dépêche. Dépêches reçues sur ces actions : alpaca {summary['suivies']['alpaca']}, "
              f"finnhub {summary['suivies']['finnhub']}. Un flux qui parle peu de ces actions ouvre peu d'événements : ce tableau dit "
              "qui en parle, le retard ci-dessus dit qui est rapide.", ""]
    if not events:
        return "\n".join(lines + ["Aucun événement pendant l'écoute.", ""])
    lines += ["| Premier flux | Événements | L'autre flux a suivi | Avance au milieu |", "|---|---:|---:|---:|"]
    for feed in ("alpaca", "finnhub"):
        mine = [e for e in events if e["premier"] == feed]
        leads = sorted(e["autre_s"] for e in mine if e["autre_s"] is not None)
        middle = f"{fr(leads[len(leads) // 2] / 60, 1)} min" if leads else "n. d."
        lines.append(f"| {feed} | {len(mine)} | {len(leads)} | {middle} |")
    return "\n".join(lines) + "\n"


def listen(key: str, secret: str, token: str, hours: float, out: Path = LATENCY_DIR, report: Path = LATENCY_REPORT, say=print,
           connect=None, http=None, clock=lambda: pd.Timestamp.now(tz="UTC"), sleep=time.sleep) -> int:
    """Écoute les deux flux pendant `hours` heures et note l'heure d'arrivée de chaque dépêche (jamais son texte).
    Le fichier est écrit au fil de l'eau : une coupure ne perd rien. Le flux Alpaca est repris s'il tombe."""
    import csv

    if connect is None:
        import websocket   # paquet websocket-client

        def connect():
            link = websocket.create_connection(STREAM, timeout=20)
            link.recv()
            link.send(json.dumps({"action": "auth", "key": key, "secret": secret}))
            if not any(item.get("msg") == "authenticated" for item in json.loads(link.recv())):
                raise NewsError("flux en direct refusé")
            link.send(json.dumps({"action": "subscribe", "news": ["*"]}))
            link.recv()
            link.settimeout(2)
            return link

    http = http or requests.Session()
    started = clock()
    until = started + pd.Timedelta(hours=hours)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"retard-{started:%Y-%m-%d}.csv"
    fresh = not path.exists()
    counts, known, read_once, link, turn, next_poll, drops = {"alpaca": 0, "finnhub": 0}, set(), set(), None, 0, started, 0
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=LATENCY_FIELDS)
        if fresh:
            writer.writeheader()
        while (now := clock()) < until:
            rows = []
            try:
                if link is None:
                    link = connect()
                raw = link.recv()
                if raw:
                    rows += alpaca_rows(json.loads(raw), clock())
            except Exception as exc:
                if "timed out" not in str(exc).lower() and "timeout" not in type(exc).__name__.lower():
                    drops += 1
                    say(f"{now:%H:%M:%S} flux Alpaca coupé ({type(exc).__name__}), repris")
                    try:
                        link.close()
                    except Exception:
                        pass
                    link = None
                    sleep(min(60, 2 * drops))
            if token and now >= next_poll:   # une action à la fois, chacune une fois par minute
                symbol = WATCH[turn % len(WATCH)]
                turn += 1
                next_poll = now + pd.Timedelta(seconds=60 / len(WATCH))
                try:
                    response = http.get(FINNHUB, headers={"X-Finnhub-Token": token}, timeout=20,
                                        params={"symbol": symbol, "from": f"{now - pd.Timedelta(days=1):%Y-%m-%d}", "to": f"{now:%Y-%m-%d}"})
                    if response.status_code == 200:
                        rows += finnhub_rows(response.json() or [], symbol, clock(), known, symbol not in read_once)
                        read_once.add(symbol)
                except Exception as exc:
                    say(f"{now:%H:%M:%S} Finnhub {symbol} : {type(exc).__name__}")
            for row in rows:
                writer.writerow(row)
                counts[row["flux"]] += 1
            if rows:
                handle.flush()
    if link is not None:
        try:
            link.close()
        except Exception:
            pass
    table = pd.read_csv(path)
    text = latency_markdown(latency_summary(table), started, clock(), counts)
    report.write_text(text, encoding="utf-8")
    say(text)
    return 0


# --- Étude : le cours bouge-t-il après l'arrivée d'une dépêche ? ---------------------------

STUDY_REPORT = Path(__file__).resolve().parent / "RESULTATS-actus-cours.md"
NEW_YORK = "America/New_York"
ARRIVAL = pd.Timedelta(seconds=90)   # le flux livre une dépêche au plus 87 s après son heure de publication (écoute du 14/12/2026)
SESSION = ("09:30", "14:55")         # heure de New York : séance ouverte, et une heure de cours après l'entrée
WIRES = ("globenewswire", "prnewswire", "businesswire", "accesswire", "newsfile")   # communiqués d'origine ; le reste : reprises


def session_news(articles: list[dict], shares: set[str]) -> pd.DataFrame:
    """Un événement par ligne : la première dépêche d'une action cotée chez le courtier restée QUIET_MINUTES sans
    dépêche, publiée en séance à New York. Heure d'arrivée (publication plus ARRIVAL), action, site. Pas de texte."""
    rows = [(item["id"], item["created_at"], symbol, _host(item.get("url")))
            for item in articles for symbol in (item.get("symbols") or []) if symbol in shares]
    table = pd.DataFrame(rows, columns=["id", "publie", "action", "site"])
    table["publie"] = pd.to_datetime(table["publie"], utc=True)
    table = table.sort_values("publie")
    quiet = table.groupby("action")["publie"].diff()
    local = table["publie"].dt.tz_convert(NEW_YORK)
    clock = local.dt.strftime("%H:%M")
    keep = (quiet.isna() | (quiet > pd.Timedelta(minutes=QUIET_MINUTES))) & (local.dt.dayofweek < 5) & (clock >= SESSION[0]) & (clock <= SESSION[1])
    return table[keep].assign(recu=table["publie"] + ARRIVAL, jour=local.dt.strftime("%Y-%m-%d")).reset_index(drop=True)


def session_bars(clients: list, pairs: list[tuple[str, str]], budget_minutes: float, pause: float = 0.25, say=print) -> tuple[dict, int]:
    """Cours à la minute de chaque couple (action, jour), de 9 h à 16 h 05 à New York : une lecture par couple, chaque
    client prenant sa part en même temps que les autres (deux clients restent loin des dix lectures par seconde admises).
    Passé le temps imparti, plus aucun couple n'est commencé. Rend les cours par action et le nombre de couples laissés."""
    todo, lock, began, found = list(pairs), threading.Lock(), time.monotonic(), {}

    def work(client) -> None:
        while True:
            with lock:
                if not todo or time.monotonic() - began > budget_minutes * 60:
                    return
                epic, day = todo.pop()
            start = pd.Timestamp(f"{day} 09:00", tz=NEW_YORK).tz_convert("UTC")
            try:
                bars = client.candles(epic, "MINUTE", start, start + pd.Timedelta(minutes=425))
            except Exception as exc:   # une action en panne ne fait pas perdre les autres
                say(f"{epic} {day} : {type(exc).__name__}")
                bars = []
            if len(bars):
                with lock:
                    found.setdefault(epic, []).append(bars[["close", "spread"]])
            time.sleep(pause)

    threads = [threading.Thread(target=work, args=(client,)) for client in clients]
    for thread in threads:
        thread.start()
        time.sleep(2 if len(threads) > 1 else 0)   # une connexion par seconde et par clé au plus
    for thread in threads:
        thread.join()
    merged = {epic: pd.concat(parts).sort_index() for epic, parts in found.items()}
    return {epic: frame[~frame.index.duplicated()] for epic, frame in merged.items()}, len(todo)


def reactions(table: pd.DataFrame, bars: dict[str, pd.DataFrame], rng) -> pd.DataFrame:
    """Les mouvements autour de chaque événement, mesurés depuis son heure d'arrivée (events.measure), et autour d'un
    repère : la même action, le même jour, à la minute d'arrivée d'une dépêche d'une autre action, à plus d'une heure
    de ses propres dépêches. `habituel` : mouvement médian de l'action sur deux minutes."""
    from .events import measure

    out = []
    for epic, frame in bars.items():
        own = table[table["action"] == epic]
        days = set(frame.index.tz_convert(NEW_YORK).strftime("%Y-%m-%d"))
        own = own[own["jour"].isin(days)]
        others = table[(table["action"] != epic) & table["jour"].isin(days)]
        if own.empty:
            continue
        near = pd.merge_asof(others.sort_values("recu"), own[["recu"]].rename(columns={"recu": "proche"}).sort_values("proche"),
                             left_on="recu", right_on="proche", direction="nearest", tolerance=pd.Timedelta(hours=1))
        far = near[near["proche"].isna()]
        base = far.iloc[np.sort(rng.choice(len(far), size=min(len(far), 2 * len(own)), replace=False))]
        usual = float(frame["close"].pct_change(2).abs().median())
        for kind, part in (("depeche", own), ("repere", base)):
            if len(part):
                out.append(measure(part["recu"], frame.copy()).assign(
                    sorte=kind, action=epic, recu=part["recu"].to_numpy(), jour=part["jour"].to_numpy(),
                    site=part["site"].to_numpy() if kind == "depeche" else "", habituel=usual))
    if not out:
        return pd.DataFrame(columns=["r1", "sorte"])
    return pd.concat(out).dropna(subset=["r1"]).reset_index(drop=True)


def study_summary(moves: pd.DataFrame) -> dict:
    """Deux lectures. Formes : le cours bouge-t-il plus après une dépêche qu'au repère. Règles : suivre la première
    réaction quand elle dépasse REACTION fois le mouvement habituel de l'action (events.follow), écart payé."""
    from .events import HORIZONS, REACTION, follow

    moves = moves.assign(seuil=REACTION * moves["habituel"])
    news, base = moves[moves["sorte"] == "depeche"], moves[moves["sorte"] == "repere"]

    def shape(part: pd.DataFrame) -> dict:
        return {"n": int(len(part)), "reagit": float((part["r1"].abs() > part["seuil"]).mean()), "ecart": float(part["spread"].median()),
                "fort": float((part["r1"].abs() > part["spread"]).mean()),
                **{k: float(part[k].abs().mean()) for k in ("pre5", "r1", *(f"c{h}" for h in HORIZONS))}}

    def rule(part: pd.DataFrame) -> dict:
        row = follow(part, part["seuil"])
        hit = part[part["r1"].abs() > part["seuil"]].dropna(subset=[f"c{HORIZONS[-1]}"])
        if len(hit) >= 5:   # le contraire : même entrée, sens inverse, même écart payé
            net = -np.sign(hit["r1"]) * hit[f"c{HORIZONS[-1]}"] - hit["spread"]
            row["contre"] = float(net.mean())
            row["t_contre"] = float(net.mean() / net.std(ddof=1) * np.sqrt(len(net))) if net.std(ddof=1) > 0 else 0.0
        return row

    days = sorted(news["jour"].unique())
    half = days[len(days) // 2] if days else ""
    wire = news["site"].str.contains("|".join(WIRES))
    # Une réaction plus petite que l'écart ne paie pas son aller-retour : la même règle, réservée aux réactions qui le dépassent.
    strong = lambda part: part.assign(seuil=np.maximum(part["seuil"], part["spread"]))
    groups = {"Toutes les dépêches": news, "Communiqués d'origine": news[wire], "Reprises": news[~wire],
              "Écart de 0,5 % au plus": news[news["spread"] <= 0.005], "Première moitié des jours": news[news["jour"] < half],
              "Seconde moitié des jours": news[news["jour"] >= half], "Réaction au-dessus de l'écart": strong(news),
              "Repère, sans dépêche": base, "Repère, réaction au-dessus de l'écart": strong(base)}
    return {"formes": {"Dépêches": shape(news), "Repère, sans dépêche": shape(base)}, "regles": {name: rule(part) for name, part in groups.items()},
            "jours": len(days), "actions": int(news["action"].nunique()), "du": days[0] if days else "", "au": days[-1] if days else ""}


def history_check(news: AlpacaNews, folder: Path = LATENCY_DIR) -> str:
    """Les dépêches captées en direct se retrouvent-elles dans l'historique, à la même heure de publication ? Sans
    cela, l'historique ne dirait rien de ce qu'un bot aurait reçu."""
    files = sorted(folder.glob("retard-*.csv"))
    if not files:
        return ""
    live = pd.read_csv(files[-1])
    live = live[live["flux"] == "alpaca"]
    if live.empty:
        return ""
    seen = {f"a{item['id']}": item["created_at"] for item in news.articles(pd.Timestamp(live["recu_utc"].min()) - pd.Timedelta(minutes=10),
                                                                              pd.Timestamp(live["recu_utc"].max()))}
    both = live[live["cle"].isin(seen)]
    gap = (pd.to_datetime(both["cle"].map(seen), utc=True) - pd.to_datetime(both["publie_utc"], utc=True)).dt.total_seconds().abs()
    return (f"Contrôle de l'historique : {len(both)} des {len(live)} dépêches captées en direct ({files[-1].stem[7:]}) s'y retrouvent, "
            f"dont {int((gap < 1).sum())} à la même heure de publication" + (f" (plus grand écart : {gap.max():.0f} s)." if len(gap) else "."))


def study_markdown(summary: dict, counts: dict, check: str = "") -> str:
    from .events import HORIZONS, REACTION

    pct = lambda value, digits=3: "n. d." if value is None or value != value else f"{value * 100:+.{digits}f} %".replace(".", ",")
    size = lambda value: "n. d." if value != value else f"{value * 100:.3f} %".replace(".", ",")
    tee = lambda value: "n. d." if value is None or value != value else f"{value:+.1f}".replace(".", ",")
    last = HORIZONS[-1]
    lines = ["# Actus par action : le cours bouge-t-il après une dépêche", "",
             f"Historique des dépêches Alpaca croisé avec les cours à la minute de Capital.com, du {summary['du']} au {summary['au']} "
             f"({summary['jours']} jours de bourse, {summary['actions']} actions). {counts['lues']} dépêches lues, {counts['evenements']} événements "
             f"retenus : première dépêche d'une action cotée chez le courtier après {QUIET_MINUTES} minutes de silence, publiée entre "
             f"{SESSION[0]} et {SESSION[1]} à New York. Cours téléchargés pour {counts['couples'] - counts['laisses']} des {counts['couples']} "
             "couples action et jour, tirés au hasard.", "",
             f"Tout est mesuré depuis l'heure d'arrivée, prise {ARRIVAL.seconds} secondes après l'heure de publication (le flux en direct "
             "livrait au pire en 87 secondes le 14/12/2026). Première réaction : mouvement des deux minutes qui suivent l'arrivée. "
             "Repère : la même action, le même jour, à une minute où c'est une autre action qui reçoit une dépêche, à plus d'une heure "
             "des siennes.", ""]
    if check:
        lines += [check, ""]
    lines += ["## Le cours bouge-t-il", "",
              f"« Réagit » : première réaction de plus de {REACTION:g} fois le mouvement habituel de l'action sur deux minutes. Les mouvements "
              "sont des moyennes en valeur absolue, sans sens.", "",
              "| | Cas | Réagit | Réagit plus que l'écart | 5 min avant l'arrivée | Première réaction | "
              + " | ".join(f"{k} min après" for k in HORIZONS) + " | Écart médian |",
              "|---|---:|---:|---:|---:|---:|" + "---:|" * len(HORIZONS) + "---:|"]
    for name, r in summary["formes"].items():
        if r["n"]:
            lines.append(f"| {name} | {r['n']} | {r['reagit'] * 100:.1f} % | {r['fort'] * 100:.1f} % | ".replace(".", ",") + f"{size(r['pre5'])} | {size(r['r1'])} | "
                         + " | ".join(size(r[f"c{k}"]) for k in HORIZONS) + f" | {size(r['ecart'])} |")
    lines += ["", "## Suivre la première réaction", "",
              f"Entrée deux minutes après l'arrivée, dans le sens de la première réaction, seulement quand le cours a réagi. Sortie {last} minutes "
              "plus tard. Net : écart achat-vente payé une fois. « Contre » : même entrée, sens inverse. Le t compte chaque entrée comme "
              "indépendante, ce qui le flatte les jours où tout le marché bouge ensemble.", "",
              f"| Dépêches | Entrées | Déjà fait 5 min avant | Première réaction | Écart | Brut {last} min | Net 15 min | Net {last} min | t | "
              f"Gagnants | Sans la meilleure | Contre, net {last} min | t |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for name, r in summary["regles"].items():
        if "r1" not in r:
            lines.append(f"| {name} | {r['n']} | trop peu | | | | | | | | | | |")
            continue
        lines.append(f"| {name} | {r['n']} | {pct(r['pre5'])} | {size(r['r1'])} | {size(r['spread'])} | {pct(r[f'c{last}'])} | {pct(r['net15'])} | "
                     f"{pct(r[f'net{last}'])} | {tee(r[f't{last}'])} | {r[f'win{last}'] * 100:.0f} % | {pct(r['sans_meilleure'])} | "
                     f"{pct(r.get('contre'))} | {tee(r.get('t_contre'))} |")
    lines += ["", "Non compté : le glissement à l'exécution, les frais de nuit, le sens donné par le texte de la dépêche (non lu).", ""]
    return "\n".join(lines)


def study(news: AlpacaNews, clients: list, now: pd.Timestamp, days: float, budget_minutes: float, out: Path = LATENCY_DIR,
          report: Path = STUDY_REPORT, say=print) -> int:
    shares = {row["epic"] for row in clients[0].all_markets() if row.get("instrumentType") == "SHARES"}
    articles = news.articles(now - pd.Timedelta(days=days), now, most=1_000_000)
    table = session_news(articles, shares)
    pairs = sorted(set(zip(table["action"], table["jour"])))
    say(f"{len(articles)} dépêches lues, {len(shares)} actions chez le courtier, {len(table)} événements en séance, {len(pairs)} couples action et jour")
    if not pairs:
        return 1
    random.Random(7).shuffle(pairs)   # un téléchargement coupé par le temps imparti reste un échantillon tiré au hasard
    bars, left = session_bars(clients, pairs, budget_minutes, say=say)
    moves = reactions(table, bars, np.random.default_rng(7))
    say(f"Cours lus pour {len(bars)} actions, {left} couples laissés, {int((moves['sorte'] == 'depeche').sum())} événements mesurés")
    if moves.empty:
        return 1
    out.mkdir(parents=True, exist_ok=True)
    moves.to_csv(out / f"cours-{now:%Y-%m-%d}.csv.gz", index=False, float_format="%.6g")
    counts = {"lues": len(articles), "evenements": len(table), "couples": len(pairs), "laisses": left}
    text = study_markdown(study_summary(moves), counts, history_check(news, out))
    report.write_text(text, encoding="utf-8")
    say(text)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "finnhub", "retard", "etude"], default="check")
    parser.add_argument("--hours", type=float, default=5.5, help="mode retard : durée de l'écoute en heures")
    parser.add_argument("--days", type=float, default=150, help="mode etude : profondeur de l'historique des dépêches, en jours")
    parser.add_argument("--budget", type=float, default=200, help="mode etude : minutes de téléchargement des cours au plus")
    args = parser.parse_args()
    key, secret = os.environ.get("ALPACA_API_KEY_ID"), os.environ.get("ALPACA_API_SECRET_KEY")
    if args.mode == "check" and (not key or not secret):
        print("Clés Alpaca absentes des secrets (ALPACA_API_KEY_ID, ALPACA_API_SECRET_KEY)")
        return 1
    now = pd.Timestamp.now(tz="UTC").floor("s")
    if args.mode == "etude":
        from .capital import CapitalClient

        broker = [os.environ.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
        if not key or not secret or not all(broker):
            print("Clés Alpaca ou clé démo Capital.com absentes des secrets")
            return 1
        return study(AlpacaNews(key.strip(), secret.strip()), [CapitalClient(*broker, account=None) for _ in range(2)], now, args.days, args.budget)
    if args.mode == "retard":
        if not key or not secret:
            print("Clés Alpaca absentes des secrets (ALPACA_API_KEY_ID, ALPACA_API_SECRET_KEY)")
            return 1
        return listen(key.strip(), secret.strip(), (os.environ.get("FINNHUB_API_KEY") or "").strip(), args.hours)
    if args.mode == "finnhub":
        token = (os.environ.get("FINNHUB_API_KEY") or "").strip()
        if not token:
            print("Clé Finnhub absente des secrets (FINNHUB_API_KEY)")
            return 1
        return finnhub_check(token, now)
    return check(AlpacaNews(key.strip(), secret.strip()), now, key.strip(), secret.strip())


if __name__ == "__main__":
    raise SystemExit(main())
