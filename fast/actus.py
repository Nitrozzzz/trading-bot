"""Actus par action : les dépêches servies par Alpaca, pour savoir pourquoi une action bouge.

Usage : python -m fast.actus --mode check|finnhub|retard [--hours 5.5]

  check    lecture seule : ce que donnent les clés Alpaca (retard, profondeur de l'historique,
           volume de dépêches, flux en direct), sans afficher ni les clés ni le texte des dépêches
  finnhub  lecture seule : ce que donne la clé Finnhub gratuite, action par action, et jusqu'où
           remonte son historique
  retard   écoute les deux flux en séance et note l'heure d'arrivée de chaque dépêche : le retard
           de chaque source, et quel flux annonce un événement le premier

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
from pathlib import Path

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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "finnhub", "retard"], default="check")
    parser.add_argument("--hours", type=float, default=5.5, help="mode retard : durée de l'écoute en heures")
    args = parser.parse_args()
    key, secret = os.environ.get("ALPACA_API_KEY_ID"), os.environ.get("ALPACA_API_SECRET_KEY")
    if args.mode == "check" and (not key or not secret):
        print("Clés Alpaca absentes des secrets (ALPACA_API_KEY_ID, ALPACA_API_SECRET_KEY)")
        return 1
    now = pd.Timestamp.now(tz="UTC").floor("s")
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
