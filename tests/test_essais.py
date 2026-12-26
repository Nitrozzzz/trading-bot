"""Essais sur l'apprentissage (fast/essais.py) : durées comparées sur la même entrée, ampleur par classe, arbres."""

import numpy as np
import pandas as pd
import pytest

from fast import apprendre, essais, explore

CFG = {"ideas": [{"name": "elan", "hold": 10}]}


def trade(opened, way="achat", entry=100.05, **more):
    return {"idee": "elan", "classe": "CURRENCIES", "marche": "EURUSD", "sens": way, "entree": entry, "resultat_pct": 0.0,
            "ouverture_utc": pd.Timestamp(opened, tz="UTC"), **more}


def test_the_same_entry_is_kept_for_each_duration_and_pays_its_spread_and_its_nights():
    # Lundi 7 décembre 2026, de 9 h à 9 h 59 UTC puis mardi de 9 h à 9 h 59 : entre les deux le marché ne cote pas.
    first = int(pd.Timestamp("2026-12-07 09:00", tz="UTC").timestamp()) // 60
    stamps = np.concatenate([np.arange(first, first + 60), np.arange(first + 1440, first + 1500)])
    mid = np.concatenate([100.0 + np.arange(60) * 0.01, 102.0 + np.arange(60) * 0.01])     # un centime par minute, deux points de plus le lendemain
    market = {"EURUSD": {"minute": stamps, "mid": mid, "spread": np.full(120, 0.10), "kind": "CURRENCIES"}}
    trades = pd.DataFrame([trade("2026-12-07 09:00"), trade("2026-12-07 09:00", way="vente", entry=99.95), trade("2026-12-08 09:30")])
    buy, sell, late = essais.horizons(trades, market, CFG).to_dict("records")
    assert buy[essais.BASE] == pytest.approx((100.10 - 0.05) / 100.05 * 100 - 100)             # sortie à 9 h 10 au prix acheteur
    assert buy["x 2"] == pytest.approx((100.20 - 0.05) / 100.05 * 100 - 100) and buy["x 4"] == pytest.approx((100.40 - 0.05) / 100.05 * 100 - 100)
    # Huit fois plus : 10 h 20, marché fermé. La sortie attend le premier cours suivant, mardi 9 h, une nuit financée.
    assert buy["x 8"] == pytest.approx((102.0 - 0.05) / 100.05 * 100 - 100 - 3 / 365) and buy["un jour"] == buy["x 8"]
    assert sell[essais.BASE] == pytest.approx(100 - (100.10 + 0.05) / 99.95 * 100) and sell["x 8"] == pytest.approx(100 - (102.0 + 0.05) / 99.95 * 100 - 3 / 365)
    assert not np.isnan(late["x 2"]) and np.isnan(late["x 4"]) and np.isnan(late["un jour"])   # les cours s'arrêtent avant la sortie : pas de résultat
    assert essais.nights(np.array([first, first]), np.array([first + 12 * 60, first + 13 * 60 + 1])).tolist() == [0, 1]   # 21 h puis 22 h 01 UTC : 23 h à Paris passée


def test_the_duration_of_an_idea_is_chosen_on_the_first_half_and_judged_on_the_second():
    days = pd.date_range("2026-01-05 10:00", periods=40, freq="D", tz="UTC")
    compared = pd.DataFrame({"idee": "elan", "ouverture_utc": days, essais.BASE: -0.1, "x 2": [0.3] * 20 + [-0.2] * 20, "x 4": 0.0, "x 8": 0.0, "un jour": 0.0})
    row, = essais.chosen(compared)
    assert row["choisie"] == "x 2" and row["avant"] == pytest.approx(0.3) and row["apres"] == pytest.approx(-0.2) and row["apres_base"] == pytest.approx(-0.1)
    assert essais.chosen(compared.iloc[:0]) == []


def test_the_usual_size_of_a_calm_market_starts_from_its_class_not_from_the_cryptos():
    stamps = pd.date_range("2026-01-05 10:00", periods=400, freq="h", tz="UTC")
    wild = pd.DataFrame({"marche": "DOGE", "classe": "CRYPTOCURRENCIES", "idee": "elan", "brut_pct": np.tile([3.0, -3.0], 200), "ouverture_utc": stamps})
    calm = pd.DataFrame({"marche": "EURUSD", "classe": "CURRENCIES", "idee": "elan", "brut_pct": np.tile([0.1, -0.1], 200), "ouverture_utc": stamps})
    trades = pd.concat([wild, calm], ignore_index=True)
    essais.ByClass.kinds = {"DOGE": "CRYPTOCURRENCIES", "EURUSD": "CURRENCIES", "GBPUSD": "CURRENCIES"}
    cells = [["elan"]] * len(trades)
    plain, by_class = apprendre.Lessons(["elan"]), essais.ByClass(["elan"])
    plain.learn(cells, trades), by_class.learn(cells, trades)
    assert plain.scale(["GBPUSD"])[0] == pytest.approx(np.sqrt((9 + 0.01) / 2))      # jamais vue : l'ampleur de tous les marchés, tirée par la crypto
    assert by_class.scale(["GBPUSD"])[0] == pytest.approx(0.1) and by_class.scale(["DOGE"])[0] == pytest.approx(3.0)
    assert by_class.scale(["INCONNU"])[0] == pytest.approx(plain.scale(["INCONNU"])[0])   # classe inconnue : comme avant


def test_a_young_journal_starts_again_from_nothing():
    from tests.test_apprendre import journal
    from tests.test_fast import explore_config
    trades, cfg = journal(days=100, per_day=4), explore_config()
    fresh = essais.young(trades, cfg, every=40, span=20)
    age = (fresh["jour"] - fresh["jour"].min()).dt.days + 1
    assert sorted(set(age)) == [*range(1, 20), *range(41, 60), *range(81, 100)]     # le premier jour de chaque journal ne sert qu'à apprendre
    # Les quarante premiers jours changés : le deuxième journal prévoit pareil, il ne sait rien du premier.
    early = trades["ouverture_utc"] < trades["ouverture_utc"].min() + pd.Timedelta(days=40)
    again = essais.young(trades.assign(brut_pct=trades["brut_pct"].where(~early, 5.0)), cfg, every=40, span=20)
    assert not np.allclose(fresh.loc[age < 20, "prevu_pct"], again.loc[age < 20, "prevu_pct"])
    assert np.allclose(fresh.loc[age > 40, "prevu_pct"], again.loc[age > 40, "prevu_pct"])
    best = essais.head(fresh)
    assert 0 < len(best) <= len(fresh) / 4 and best.groupby("jour").size().min() >= 1
    assert (best["prevu_pct"].groupby(best["jour"]).min() >= fresh["prevu_pct"].groupby(fresh["jour"]).median()).all()     # même écart partout : les mieux prévus


def test_the_trees_learn_a_combination_from_closed_trades_only():
    pytest.importorskip("sklearn")
    rng = np.random.default_rng(1)
    n = 6000
    opened = pd.Timestamp("2026-01-05 08:00", tz="UTC") + pd.to_timedelta(np.arange(n) * 30, unit="min")
    buy, morning = rng.random(n) < 0.5, (opened.hour < 12)
    gain = np.where(buy == morning, 0.2, -0.2) + rng.normal(0, 0.05, n)        # ni le sens ni l'heure ne disent rien seuls : seule leur combinaison compte
    trades = pd.DataFrame({"ouverture_utc": opened, "fermeture_utc": opened + pd.Timedelta(minutes=10), "marche": "EURUSD", "classe": "CURRENCIES", "idee": "elan",
                           "sens": np.where(buy, "achat", "vente"), "force": 4.0, "mouvement_pct": 0.1, "ecart_pct": 0.01, "habituel_pct": 0.05, "jour_pct": 0.0,
                           "brut_pct": gain, "resultat_pct": gain - 0.01})
    grown = essais.boosted(trades, CFG, every=30, first=30)
    assert len(grown) and grown["jour"].min() >= trades["ouverture_utc"].min().tz_convert(explore.PARIS).normalize() + pd.Timedelta(days=30)
    kept = grown[grown["prevu_pct"] > grown["ecart_pct"]]
    assert 0.4 < len(kept) / len(grown) < 0.6 and kept["brut_pct"].mean() > 0.15
    # Les résultats de la dernière période (apprise au 120e jour) changés : ses prévisions ne bougent pas, elles ne viennent que d'avant.
    last = trades["ouverture_utc"] >= trades["ouverture_utc"].min().tz_convert(explore.PARIS).normalize() + pd.Timedelta(days=120)
    again = essais.boosted(trades.assign(brut_pct=trades["brut_pct"].where(~last, -trades["brut_pct"])), CFG, every=30, first=30)
    assert last.sum() > 100 and np.allclose(grown.loc[last[last].index, "prevu_pct"], again.loc[last[last].index, "prevu_pct"])
