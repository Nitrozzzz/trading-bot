"""Actus par action (fast/actus.py) : faux serveur, aucune requête réelle."""

import json

import numpy as np
import pandas as pd
import pytest

from fast import actus


class Reply:
    def __init__(self, status, payload):
        self.status_code, self.payload = status, payload

    def json(self):
        return self.payload


class Server:
    """Trois dépêches servies deux par page ; la lecture de janvier 2015 est refusée."""

    def __init__(self):
        self.calls = []
        self.items = [{"id": i, "headline": "secret", "created_at": f"2026-12-1{i}T14:0{i}:00Z", "symbols": symbols, "source": "benzinga", "summary": "x" * 40}
                      for i, symbols in enumerate([["AAPL"], [], ["AAPL", "TSLA"]], start=1)]

    def get(self, url, headers, params, timeout):
        self.calls.append(dict(params))
        assert url == actus.REST and headers["APCA-API-KEY-ID"] == "clé" and "page_token" not in params or params["page_token"] == "suite"
        if str(params.get("start", "")).startswith("2015"):
            return Reply(403, {"message": "subscription does not permit this"})
        if params.get("sort") == "desc":
            return Reply(200, {"news": self.items[-1:], "next_page_token": None})
        if params.get("page_token") == "suite":
            return Reply(200, {"news": self.items[2:], "next_page_token": None})
        return Reply(200, {"news": self.items[:2], "next_page_token": "suite"})


def test_articles_are_read_page_after_page_and_laid_out_per_stock():
    server = Server()
    client = actus.AlpacaNews("clé", "secret", session=server, pause=0)
    found = client.articles(pd.Timestamp("2026-12-05", tz="UTC"), pd.Timestamp("2026-12-12 15:00", tz="Europe/Paris"), symbols=["AAPL", "TSLA"])
    assert [item["id"] for item in found] == [1, 2, 3]
    assert server.calls[0] == {"start": "2026-12-05T00:00:00Z", "end": "2026-12-12T14:00:00Z", "symbols": "AAPL,TSLA", "sort": "asc", "limit": 50}
    table = actus.frame(found)
    assert list(table["symbol"]) == ["AAPL", "AAPL", "TSLA"] and str(table["created"].dt.tz) == "UTC"   # la dépêche sans action n'a pas de ligne
    assert len(client.articles(pd.Timestamp("2026-12-05", tz="UTC"), most=1)) == 1


def test_check_reports_what_the_keys_give_without_printing_keys_or_headlines():
    lines = []
    code = actus.check(actus.AlpacaNews("clé", "secret", session=Server(), pause=0), pd.Timestamp("2026-12-13 14:13:00", tz="UTC"), say=lines.append)
    text = "\n".join(lines)
    assert code == 0 and "3 dépêches, dont 2 rattachées" in text and "2 actions citées" in text and "sources : ['benzinga']" in text
    assert "10 minutes avant la lecture" in text and "Janvier 2015 : refusé (HTTP 403 subscription does not permit this)" in text
    assert "Lecture avec la fin à maintenant : acceptée" in text
    assert "secret" not in text and "clé" not in text


def test_check_says_when_the_keys_are_refused():
    class Closed:
        def get(self, *args, **kwargs):
            return Reply(401, {"message": "unauthorized"})

    lines = []
    assert actus.check(actus.AlpacaNews("clé", "secret", session=Closed(), pause=0), pd.Timestamp("2026-12-13", tz="UTC"), say=lines.append) == 1
    assert lines == ["Lecture refusée : HTTP 401 unauthorized"]


def test_finnhub_check_counts_per_stock_and_span_with_the_key_in_a_header(monkeypatch):
    monkeypatch.setattr(actus.time, "sleep", lambda seconds: None)
    calls = []

    class Finnhub:
        def get(self, url, headers=None, params=None, timeout=None):
            calls.append((url, headers, params))
            recent = params["from"] >= "2026-01-01"
            items = [{"datetime": 1796000000, "headline": "TITRE SECRET", "summary": "texte", "source": "Yahoo"}] * 3 if recent else []
            return Reply(200, items)

    lines = []
    assert actus.finnhub_check("clé-finnhub", pd.Timestamp("2026-12-13", tz="UTC"), session=Finnhub(), say=lines.append) == 0
    assert len(calls) == 24 and all(url == actus.FINNHUB and headers == {"X-Finnhub-Token": "clé-finnhub"} for url, headers, _ in calls)
    assert all("token" not in params for _, _, params in calls)
    text = "\n".join(lines)
    assert "clé-finnhub" not in text and "TITRE SECRET" not in text
    assert "Finnhub AAPL, 7 derniers jours (2026-12-06 au 2026-12-13) : 3 dépêches" in text and "sources : Yahoo 3" in text
    assert "Finnhub AAPL, il y a 24 mois (2024-12-13 au 2024-12-20) : 0 dépêches" in text

    class Closed:
        def get(self, *args, **kwargs):
            return Reply(401, {"error": "Invalid API key"})

    assert actus.finnhub_check("clé", pd.Timestamp("2026-12-13", tz="UTC"), session=Closed(), say=lines.append) == 1


def test_latency_summary_gives_the_delay_of_each_source_and_who_announced_first():
    at = lambda minute, second=0: (pd.Timestamp("2026-12-14 15:00", tz="UTC") + pd.Timedelta(minutes=minute, seconds=second)).isoformat()
    rows = []
    for k in range(6):   # six dépêches Alpaca reçues 20 secondes après leur publication, six de Finnhub 90 secondes après
        rows.append({"flux": "alpaca", "recu_utc": at(40 * k, 20), "publie_utc": at(40 * k), "actions": "NVDA XYZ", "source": "fiscal.ai", "site": "x", "cle": f"a{k}"})
        rows.append({"flux": "finnhub", "recu_utc": at(40 * k + 5, 30), "publie_utc": at(40 * k + 4), "actions": "NVDA", "source": "Benzinga", "site": "", "cle": f"f{k}"})
    rows.append({"flux": "finnhub", "recu_utc": at(100), "publie_utc": at(99), "actions": "TSLA", "source": "Yahoo", "site": "", "cle": "f98"})
    rows.append({"flux": "alpaca", "recu_utc": at(7), "publie_utc": "", "actions": "ZZZ", "source": "fiscal.ai", "site": "x", "cle": "a77"})   # sans heure de publication
    rows.append({"flux": "finnhub", "recu_utc": at(101), "publie_utc": at(-420), "actions": "TSLA", "source": "Yahoo", "site": "", "cle": "f99"})   # servie 8 h après : comptée
    summary = actus.latency_summary(pd.DataFrame(rows))
    feeds = {r["flux"]: r for r in summary["flux"]}
    assert feeds["alpaca"]["depeches"] == 6 and feeds["alpaca"]["median_s"] == 20 and feeds["alpaca"]["sous_une_minute"] == 1.0
    assert feeds["finnhub"]["depeches"] == 8 and feeds["finnhub"]["median_s"] == 90 and feeds["finnhub"]["p90_s"] > 2 * 3600
    assert summary["suivies"] == {"alpaca": 6, "finnhub": 8}
    assert [(r["flux"], r["source"], r["depeches"]) for r in summary["sources"]] == [("alpaca", "fiscal.ai", 6), ("finnhub", "Benzinga", 6)]
    events = summary["evenements"]
    nvda = [e for e in events if e["action"] == "NVDA"]
    # NVDA : six événements ouverts par Alpaca, Finnhub suit 5 min 10 s après. TSLA : un événement vu par Finnhub seul.
    assert len(nvda) == 6 and all(e["premier"] == "alpaca" and e["autre_s"] == 310 for e in nvda)
    assert [(e["action"], e["premier"], e["autre_s"]) for e in events if e["action"] != "NVDA"] == [("TSLA", "finnhub", None)]
    text = actus.latency_markdown(summary, pd.Timestamp("2026-12-14 15:00", tz="UTC"), pd.Timestamp("2026-12-14 20:30", tz="UTC"), {"alpaca": 7, "finnhub": 7})
    assert "| alpaca | 6 | 20 s | 20 s | 100 % |" in text and "| finnhub | Benzinga | 6 | 90 s |" in text
    assert "| alpaca | 6 | 6 | 5,2 min |" in text and "| finnhub | 1 | 0 | n. d. |" in text
    assert "alpaca 6, finnhub 8" in text and "| finnhub | 8 | 90 s | 2,6 h |" in text


def test_listen_notes_arrival_times_without_texts_and_resumes_a_dropped_stream(tmp_path):
    now = [pd.Timestamp("2026-12-14 15:00", tz="UTC")]
    clock = lambda: now[0]

    class Link:
        def __init__(self, messages):
            self.messages = list(messages)

        def recv(self):
            now[0] += pd.Timedelta(seconds=2)
            if not self.messages:
                raise TimeoutError("timed out")
            item = self.messages.pop(0)
            if isinstance(item, Exception):
                raise item
            return item

        def close(self):
            pass

    news = lambda key, symbol: json.dumps([{"T": "n", "id": key, "headline": "TITRE SECRET", "created_at": (now[0] - pd.Timedelta(seconds=10)).isoformat(),
                                             "symbols": [symbol], "source": "fiscal.ai", "url": "https://www.prnewswire.com/x"}])
    links = [Link(["__n1__", ConnectionError("coupé")]), Link(["__n2__"])]
    opened = []

    def connect():
        link = links[len(opened)]
        link.messages = [news(len(opened) + 1, "NVDA") if m == "__n1__" or m == "__n2__" else m for m in link.messages]
        opened.append(link)
        return link

    class Finnhub:
        calls = 0

        def get(self, url, headers=None, params=None, timeout=None):
            Finnhub.calls += 1
            items = [{"id": 1, "datetime": int((now[0] - pd.Timedelta(hours=3)).timestamp()), "source": "Yahoo", "headline": "TITRE SECRET"}]
            if Finnhub.calls > len(actus.WATCH):   # au deuxième tour, une dépêche nouvelle pour chaque action
                items.append({"id": 1000 + Finnhub.calls, "datetime": int((now[0] - pd.Timedelta(seconds=45)).timestamp()), "source": "Benzinga", "headline": "TITRE SECRET"})
            return Reply(200, items)

    lines = []
    report = tmp_path / "rapport.md"
    assert actus.listen("clé", "secret", "jeton", 0.05, out=tmp_path, report=report, say=lines.append, connect=connect, http=Finnhub(),
                        clock=clock, sleep=lambda seconds: None) == 0
    table = pd.read_csv(tmp_path / "retard-2026-12-14.csv")
    assert list(table.columns) == actus.LATENCY_FIELDS and len(opened) == 2          # le flux coupé a été repris
    assert "TITRE SECRET" not in (tmp_path / "retard-2026-12-14.csv").read_text() and "TITRE SECRET" not in report.read_text()
    alpaca = table[table["flux"] == "alpaca"]
    assert list(alpaca["cle"]) == ["a1", "a2"] and set(alpaca["site"]) == {"www.prnewswire.com"} and set(alpaca["actions"]) == {"NVDA"}
    finnhub = table[table["flux"] == "finnhub"]
    # Ce qui était déjà là au premier tour n'est pas noté ; les dépêches nouvelles du deuxième tour le sont.
    assert len(finnhub) >= 1 and set(finnhub["source"]) == {"Benzinga"} and not finnhub["cle"].eq("f1").any()
    assert any("flux Alpaca coupé" in line for line in lines) and "Retard par flux" in report.read_text()


class StudyNews:
    """Faux historique : des dépêches sur AAA et BBB, dont une hors séance, une sur une action inconnue du courtier et
    une reprise trois minutes après la première."""

    def __init__(self, days):
        at = lambda day, clock: pd.Timestamp(f"{day} {clock}", tz="America/New_York").tz_convert("UTC").isoformat()
        self.items, k = [], 0
        for day in days:
            for symbol, clock, url in (("AAA", "10:00:10", "https://www.globenewswire.com/x"), ("AAA", "10:03:00", "https://www.moomoo.com/x"),
                                       ("BBB", "12:30:40", "https://www.marketscreener.com/x"), ("AAA", "08:00:00", "https://www.prnewswire.com/x"),
                                       ("ZZZ", "11:00:00", "https://www.prnewswire.com/x"), ("BBB", "15:30:00", "https://www.prnewswire.com/x")):
                k += 1
                self.items.append({"id": k, "created_at": at(day, clock), "symbols": [symbol], "url": url, "headline": "TITRE SECRET"})

    def articles(self, start, end=None, most=100_000, **_):
        return [item for item in self.items if pd.Timestamp(start) <= pd.Timestamp(item["created_at"]) and (end is None or pd.Timestamp(item["created_at"]) <= pd.Timestamp(end))]


class StudyBroker:
    """Faux courtier : un cours plat qui frémit, et qui monte de 1 % dans les deux minutes après l'arrivée d'une dépêche
    de AAA à 10 h (puis encore 0,5 % dans l'heure). BBB ne réagit pas à la sienne."""

    def __init__(self):
        self.reads = []

    def all_markets(self):
        return [{"epic": "AAA", "instrumentType": "SHARES"}, {"epic": "BBB", "instrumentType": "SHARES"}, {"epic": "US100", "instrumentType": "INDICES"}]

    def candles(self, epic, resolution, start, end):
        self.reads.append((epic, start))
        index = pd.date_range(start + pd.Timedelta(minutes=30), end, freq="1min", inclusive="left")   # séance : 9 h 30 à 16 h 05
        close = pd.Series(100.0 + 0.01 * (np.arange(len(index)) % 2), index=index)
        if epic == "AAA":
            news = start + pd.Timedelta(minutes=62)   # 10 h 02 : la minute après l'arrivée (10 h 00 min 10 s plus 90 s)
            close[index >= news] += 1.0
            close[index >= news + pd.Timedelta(minutes=30)] += 0.5
        return pd.DataFrame({"close": close, "spread": 0.05})


def test_study_measures_what_the_price_does_after_a_dispatch_arrives(tmp_path):
    days = [f"2026-12-{day:02d}" for day in (7, 8, 9, 10, 11, 14)]
    news, broker = StudyNews(days), StudyBroker()
    table = actus.session_news(news.items, {"AAA", "BBB"})
    # Par jour : AAA à 10 h (la reprise de 10 h 03 et la dépêche d'avant séance ne comptent pas), BBB à 12 h 30. ZZZ et 15 h 30 écartés.
    assert list(table["action"]) == ["AAA", "BBB"] * 6 and set(table["site"]) == {"www.globenewswire.com", "www.marketscreener.com"}
    assert (table["recu"] - table["publie"]).unique() == [actus.ARRIVAL] and list(table["jour"].unique()) == days
    lines, report = [], tmp_path / "rapport.md"
    (tmp_path / "retard-2026-12-14.csv").write_text("flux,recu_utc,publie_utc,actions,source,site,cle\n"
                                                    f"alpaca,2026-12-14T15:01:00+00:00,{news.items[-6]['created_at']},AAA,x,y,a{news.items[-6]['id']}\n"
                                                    "alpaca,2026-12-14T15:02:00+00:00,2026-12-14T15:01:30+00:00,AAA,x,y,a999\n")
    now = pd.Timestamp("2026-12-15 12:00", tz="UTC")
    assert actus.study(news, [broker], now, 30, 5, out=tmp_path, report=report, say=lines.append) == 0
    assert len(broker.reads) == 12 and "12 couples action et jour" in lines[0]
    moves = pd.read_csv(tmp_path / "cours-2026-12-15.csv.gz")
    hit = moves[(moves["sorte"] == "depeche") & (moves["action"] == "AAA")]
    assert len(hit) == 6 and hit["r1"].round(3).tolist() == [0.01] * 6 and hit["c60"].round(3).tolist() == [0.005] * 6
    assert "TITRE SECRET" not in moves.to_csv() and "TITRE SECRET" not in report.read_text()
    summary = actus.study_summary(moves)
    # Six entrées sur les communiqués d'origine (AAA), aucune sur les reprises (BBB) ni au repère : +0,5 % brut, moins l'écart de 0,05 %.
    wires = summary["regles"]["Communiqués d'origine"]
    assert wires["n"] == 6 and wires["net60"] == pytest.approx(0.005 - 0.0005, abs=1e-4) and wires["contre"] == pytest.approx(-0.005 - 0.0005, abs=1e-4)
    assert summary["regles"]["Reprises"]["n"] == 0 and summary["regles"]["Repère, sans dépêche"]["n"] == 0
    assert summary["regles"]["Réaction au-dessus de l'écart"]["n"] == 6 and summary["formes"]["Dépêches"]["fort"] == 0.5   # 1 % de réaction, 0,05 % d'écart
    assert summary["formes"]["Dépêches"]["reagit"] == 0.5 and summary["formes"]["Repère, sans dépêche"]["reagit"] == 0 and summary["jours"] == 6
    text = report.read_text()
    assert "| Communiqués d'origine | 6 |" in text and "| Reprises | 0 | trop peu |" in text
    assert "1 des 2 dépêches captées en direct (2026-12-14) s'y retrouvent, dont 1 à la même heure de publication" in text
