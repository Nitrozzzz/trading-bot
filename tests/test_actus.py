"""Actus par action (fast/actus.py) : faux serveur, aucune requête réelle."""

import pandas as pd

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
