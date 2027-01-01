import numpy as np
import pandas as pd

from fast import explore, foule


def readings(days=14, markets=("AAA", "BBB")):
    """Relevés tous les quarts d'heure : la foule est à 75 % acheteuse les jours pairs, vendeuse les autres, et le cours va contre elle."""
    stamps = pd.date_range("2027-01-04", periods=days * 96, freq="15min", tz="UTC")
    way = np.where(stamps.dayofyear % 2 == 0, 1, -1)
    noise = np.random.default_rng(0)
    frames = []
    for market in markets:
        price = 100 * np.exp(np.cumsum(-way * 0.0005 + noise.normal(0, 0.0002, len(stamps))))
        frames.append(pd.DataFrame({"stamp": stamps, "marche": market, "part": 50.0 + 25 * way, "mid": price, "ecart": 0.02}))
    return pd.concat(frames, ignore_index=True)


def test_the_bid_and_the_offer_are_read_the_right_way_round(tmp_path):
    (tmp_path / "foule-2027-01-04.csv").write_text("heure_utc,marche,acheteurs_pct,achat,vente\n10:00,AAA,60,99.9,100.1\n")
    (tmp_path / "foule-2027-01-05.csv").write_text("heure_utc,marche,acheteurs_pct,achat,vente\n")
    row = foule.load(tmp_path).iloc[0]
    assert row["mid"] == 100 and round(row["ecart"], 6) == 0.2   # « achat » est le cours acheteur, le plus bas des deux
    real = foule.load(explore.STATE_DIR)
    assert (real["ecart"] > 0).all()


def test_trades_never_overlap_and_skip_a_closed_market():
    rows = readings(days=2, markets=("AAA",))
    rows = rows[~rows["stamp"].between("2027-01-04 12:00", "2027-01-04 18:00")]
    trades = foule.trades_of(rows, {})
    hour = trades[(trades["idee"] == "niveau 70 %") & (trades["tenue"] == "1 h")]
    assert len(hour) and (hour["stamp"].diff().dropna() >= pd.Timedelta(hours=1)).all()
    assert not hour["stamp"].between("2027-01-04 11:30", "2027-01-04 18:00").any()   # le relevé d'une heure plus tard manque
    assert not (trades["idee"] == "niveau 80 %").any()


def test_a_planted_effect_is_found_and_the_other_side_pays():
    table = foule.score(foule.both_sides(foule.trades_of(readings(), {})))
    against, along = table.loc[("niveau 70 %", "4 h", "contre")], table.loc[("niveau 70 %", "4 h", "avec")]
    assert against["net"] > 0.5 and against["t"] > 5 and along["net"] < -0.5
    assert round(against["net"] + along["net"], 6) == -0.04   # l'écart est payé des deux côtés
    text = foule.report(readings(), pd.DataFrame({"ouverture_utc": pd.to_datetime(["2027-01-04 10:00"], utc=True), "foule_pct": [70], "resultat_pct": [0.1],
                                                  "brut_pct": [0.2], "angle": ["foule"], "idee": ["foule-9h05-avec"]}), {"AAA": "INDICES"})
    assert "elle tient" in text and "contre la foule" in text and "Trop peu" not in text
