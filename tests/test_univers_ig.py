from fast import univers_ig

from .conftest import Reply
from .test_ig import client


def row(epic, kind="INDICES", expiry="-", **more):
    return {"epic": epic, "instrumentName": epic, "instrumentType": kind, "expiry": expiry, "bid": 1.0, "offer": 2.0, **more}


def test_survey_keeps_undated_contracts_once_and_survives_a_refusal():
    found = {"markets": [row("IX.D.DAX.IFMM.IP"), row("IX.D.DAX.FWM2.IP", expiry="MAR-27"), row("IX.D.DAX.OPTCALL.IP", "KNOCKOUTS_INDICES"),
                         row("UA.D.AAPL.CASH.IP", "SHARES"), row("CS.D.EURUSD.CEFM.IP", "CURRENCIES")]}
    c = client({("GET", "/markets"): [Reply(200, found), Reply(500, {}, text="panne"), Reply(200, {"markets": [row("IX.D.DAX.IFMM.IP"), row("CS.D.CFEGOLD.CEF.IP", "CURRENCIES")]})]})
    c.login()
    said = []
    rows = univers_ig.survey(c, ["Allemagne 40", "Panne", "Or"], say=said.append)
    assert [(r["epic"], r["terme"]) for r in rows] == [("CS.D.CFEGOLD.CEF.IP", "Or"), ("CS.D.EURUSD.CEFM.IP", "Allemagne 40"), ("IX.D.DAX.IFMM.IP", "Allemagne 40")]
    assert set(rows[0]) == set(univers_ig.FIELDS)
    assert [call["params"] for call in c.http.calls if call["path"] == "/markets"] == [{"searchTerm": t} for t in ("Allemagne 40", "Panne", "Or")]
    assert "0 lignes" in said[1]   # la recherche refusée ne coupe pas le relevé


def test_probe_names_the_markets_to_review_and_tries_candidates(monkeypatch):
    monkeypatch.setattr(univers_ig, "crowd", lambda client, say: {})
    c = client({("GET", "/markets"): [Reply(200, {"marketDetails": [{"instrument": {"epic": "CS.D.ETHUSD.CFD.IP", "name": "Ether"}, "snapshot": {"bid": 1, "offer": 2}}]}),
                                      Reply(200, {"markets": [row("CS.D.ETHUSD.CFD.IP", "CURRENCIES")]})]})
    c.all_markets = lambda: [{"epic": "DE40", "instrumentType": "INDICES", "bid": 1.0, "offer": 2.0, "marketStatus": "TRADEABLE"},
                             {"epic": "CN50", "instrumentType": "INDICES", "bid": None, "offer": None, "marketStatus": "EDITS_ONLY"}]
    c.allowances = lambda: [{"allowanceAccountOverall": 30}]
    said = []
    review = univers_ig.probe(c, ["CS.D.ETHUSD.CFD.IP", "Ether"], say=said.append)
    assert "Limites de la clé : [{'allowanceAccountOverall': 30}]" in said
    assert "CN50" in review and "DE40" not in review and "FR40" in review   # sans cours, coté, sans réponse
    assert [call["params"] for call in c.http.calls if call["path"] == "/markets"] == [{"epics": "CS.D.ETHUSD.CFD.IP"}, {"searchTerm": "Ether"}]
    assert any("1 connus d'IG sur 1" in line for line in said) and any("« Ether » : 1 lignes" in line for line in said)



def test_crowd_reads_the_share_of_buyers_by_market_id(monkeypatch):
    from fast import ig

    monkeypatch.setattr(univers_ig, "MARKETS", {"DE40": ig.MARKETS["DE40"], "WE_DE40": ig.MARKETS["WE_DE40"], "GOLD": ig.MARKETS["GOLD"]})
    details = {"marketDetails": [{"instrument": {"epic": ig.MARKETS["DE40"][0], "marketId": "DE30"}}, {"instrument": {"epic": ig.MARKETS["WE_DE40"][0], "marketId": "DE30"}},
                                 {"instrument": {"epic": ig.MARKETS["GOLD"][0], "marketId": "GC"}}]}
    c = client({("GET", "/markets"): Reply(200, details),
                ("GET", "/clientsentiment"): Reply(200, {"clientSentiments": [{"marketId": "DE30", "longPositionPercentage": 62.0, "shortPositionPercentage": 38.0}]})})
    c.login()
    said = []
    assert univers_ig.crowd(c, said.append) == {"DE40": ("DE30", 62.0, 38.0), "WE_DE40": ("DE30", 62.0, 38.0), "GOLD": ("GC", None, None)}
    assert [call["params"] for call in c.http.calls if call["path"] == "/clientsentiment"] == [{"marketIds": "DE30,GC"}]   # un marketId par sous-jacent, demandé une fois
    assert said[0] == "Foule : 2 marketId pour 3 marchés, 2 avec une part d'acheteurs"
