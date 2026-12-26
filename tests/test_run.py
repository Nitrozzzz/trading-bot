import datetime as dt
import json

import pandas as pd
import pytest

from bot import run as run_module
from bot.brokers import BrokerError, PaperBroker
from bot.models import Account, Fill, Position
from bot.run import bot_capital, build_broker, iso_week, own_cash, run
from bot.state import load_state, new_state, read_csv, save_state

from .conftest import make_series

MONDAY = dt.datetime(2026, 12, 7, 14, 5)


def loader_factory(crypto_drift=0.002, etf_drift=0.0008, end="2026-12-06", crash=None):
    """Cours synthétiques qui finissent la veille du passage."""

    def loader(sleeve, today, source="live"):
        cols = {}
        crypto = sleeve["broker"] == "bitvavo"
        for i, asset in enumerate(sleeve["assets"]):
            days = 700
            start = pd.Timestamp(end) - pd.Timedelta(days=days - 1)
            series = make_series(start, days, crypto_drift if crypto else etf_drift,
                                 0.02 if crypto else 0.006, seed=i)
            if crash and asset["id"] in crash:
                series.iloc[-1] *= crash[asset["id"]]
            cols[asset["id"]] = series
        prices = pd.DataFrame(cols)
        return prices[prices.index < pd.Timestamp(today)]

    return loader


def capital(state, cash, quantity, price, budget=105.0, reserved=0.0):
    positions = {"A": Position("A", quantity, price, quantity * price)} if quantity else {}
    account = Account(cash, positions, reserved)
    return bot_capital(account, budget, own_cash(state, "t212", account, budget))


def test_bot_capital_respects_the_budget():
    assert capital({}, 50_000.0, 1, 40.0) == (105.0, 105.0, 65.0)
    assert capital({}, 50_000.0, 1, 40.0, budget=None) == (50_040.0, 50_040.0, 50_000.0)
    assert capital({}, 50_000.0, 1, 130.0) == (130.0, 130.0, 0.0)


def test_losses_and_gains_of_the_bot_stay_apart_from_the_rest_of_the_account():
    state = {}
    assert capital(state, 1000.0, 0, 0) == (105.0, 105.0, 105.0)
    assert capital(state, 900.0, 1, 100.0) == (105.0, 105.0, 5.0)      # achat de 100 €
    assert capital(state, 900.0, 1, 40.0) == (45.0, 45.0, 5.0)         # la perte de 60 € n'est pas comblée
    assert capital(state, 900.0, 1, 200.0) == (205.0, 200.0, 0.0)      # au-dessus du budget : rien à ajouter
    assert capital(state, 1100.0, 0, 0) == (205.0, 105.0, 105.0)       # tout vendu à 200 € : le gain compte, le budget plafonne
    # Achat en attente : l'argent est réservé, la position n'existe pas encore. Rien n'est perdu.
    assert capital(state, 1000.0, 0, 0, reserved=100.0) == (205.0, 105.0, 105.0)
    assert capital({}, 0.0, 0, 0, reserved=105.0) == (105.0, 105.0, 0.0)
    # Compte déjà garni au-dessus du budget à la première lecture : vendre au même prix ne fait rien perdre.
    state = {}
    assert capital(state, 0.0, 5, 100.0)[0] == capital(state, 500.0, 0, 0)[0] == 500.0
    # Renfort d'une ligne déjà tenue : compté au prix du jour, pas à celui de la lecture d'avant.
    state = {}
    capital(state, 1000.0, 0, 0), capital(state, 950.0, 0.5, 100.0)
    assert capital(state, 920.0, 0.75, 120.0) == (115.0, 105.0, 15.0)


def test_iso_week_label():
    assert iso_week(dt.date(2026, 12, 7)) == "2026-W50"
    assert iso_week(dt.date(2027, 1, 3)) == "2026-W53" and iso_week(dt.date(2027, 1, 4)) == "2027-W01"


def test_first_run_invests_in_paper_mode_and_writes_everything(cfg, tmp_path):
    code = run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    assert code == 0
    state = json.loads((tmp_path / "state.json").read_text())
    assert state["last_rebalance"] == {"etf": "2026-W50", "crypto": "2026-W50"}
    assert state["initial_equity"] == pytest.approx(150.0)
    journal = read_csv(tmp_path / "journal.csv")
    assert journal and all(r["status"] == "filled" and r["side"] == "buy" for r in journal)
    assert all(float(r["value_eur"]) >= 5 for r in journal)
    equity = read_csv(tmp_path / "equity.csv")
    assert len(equity) == 1 and float(equity[0]["total"]) == pytest.approx(150.0, abs=0.5)
    report = (tmp_path / "RAPPORT.md").read_text()
    assert "Valeur totale" in report and "Bitcoin" in report


def test_second_run_the_same_week_places_no_order(cfg, tmp_path):
    loader = loader_factory()
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader)
    before = len(read_csv(tmp_path / "journal.csv"))
    run(cfg, tmp_path, MONDAY + dt.timedelta(minutes=90), {}, price_loader=loader)   # passage de secours du même jour
    run(cfg, tmp_path, MONDAY + dt.timedelta(days=1), {}, price_loader=loader_factory(end="2026-12-07"))
    assert len(read_csv(tmp_path / "journal.csv")) == before
    assert len(read_csv(tmp_path / "equity.csv")) == 2
    cfg["sleeves"]["etf"]["hold"] = {"GOLD": 1.0}   # la cible a changé : la semaine est faite quand même, seul --force la refait
    tuesday = dict(now=MONDAY + dt.timedelta(days=1), env={}, price_loader=loader_factory(end="2026-12-07"))
    run(cfg, tmp_path, **tuesday)
    assert len(read_csv(tmp_path / "journal.csv")) == before
    run(cfg, tmp_path, force=True, **tuesday)
    assert [r["asset"] for r in read_csv(tmp_path / "journal.csv")[before:]] == ["WORLD", "GOLD"]


def test_etf_orders_wait_for_a_weekday_and_the_cap_on_buys_holds(cfg, tmp_path):
    saturday = MONDAY + dt.timedelta(days=5)
    run(cfg, tmp_path, saturday, {}, price_loader=loader_factory(end="2026-12-11"))
    assert {r["broker"] for r in read_csv(tmp_path / "journal.csv")} == {"bitvavo"}
    cfg["risk"]["max_daily_buys_eur"] = 50   # l'achat de 103 € dépasse le plafond du passage : il ne part pas
    run(cfg, tmp_path, saturday + dt.timedelta(days=2), {}, price_loader=loader_factory(end="2026-12-13"))
    assert {r["broker"] for r in read_csv(tmp_path / "journal.csv")} == {"bitvavo"}


def test_the_unfinished_bar_of_the_day_is_left_out(monkeypatch):
    monkeypatch.setattr(run_module.data, "bitvavo_closes", lambda market: make_series("2026-12-01", 7, 0.001))   # jusqu'au 7 inclus
    prices = run_module.data.sleeve_prices({"broker": "bitvavo", "assets": [{"id": "BTC", "market": "BTC-EUR"}]}, MONDAY.date())
    assert prices.index[-1] == pd.Timestamp("2026-12-06")


def test_dry_run_changes_nothing(cfg, tmp_path):
    run(cfg, tmp_path, MONDAY, {}, dry_run=True, price_loader=loader_factory())
    assert not (tmp_path / "state.json").exists()
    assert not (tmp_path / "journal.csv").exists()
    assert "[essai]" in (tmp_path / "RAPPORT.md").read_text()
    # Un jour de krach, le coupe-circuit d'un passage à blanc s'annonce comme un essai : rien n'est vendu ni arrêté.
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    crash = loader_factory(end="2026-12-07", crash=crash_all(cfg, 0.5))
    run(cfg, tmp_path, MONDAY + dt.timedelta(days=1), {}, dry_run=True, price_loader=crash)
    report = (tmp_path / "RAPPORT.md").read_text()
    assert "à l'arrêt : [essai] coupe-circuit" in report and "- [essai] Coupe-circuit déclenché" in report
    assert not json.loads((tmp_path / "state.json").read_text())["halted"]


def test_falling_markets_keep_the_bot_in_cash(cfg, tmp_path):
    cfg["sleeves"]["etf"]["variant"] = "trend_all"
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory(crypto_drift=-0.002, etf_drift=-0.001))
    assert read_csv(tmp_path / "journal.csv") == []
    assert float(read_csv(tmp_path / "equity.csv")[0]["total"]) == pytest.approx(150.0)


def test_stale_prices_block_the_sleeve_and_flag_the_run(cfg, tmp_path):
    code = run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory(end="2026-11-20"))
    assert code == 1
    assert read_csv(tmp_path / "journal.csv") == []
    assert "ignorée" in (tmp_path / "RAPPORT.md").read_text()


def test_a_missing_sleeve_does_not_look_like_a_loss(cfg, tmp_path):
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    assert "Depuis le départ" in (tmp_path / "RAPPORT.md").read_text()
    fresh, stale = loader_factory(end="2026-12-07"), loader_factory(end="2026-11-20")
    run(cfg, tmp_path, MONDAY + dt.timedelta(days=1), {}, price_loader=lambda sleeve, today: (stale if sleeve["broker"] == "t212" else fresh)(sleeve, today))
    report = (tmp_path / "RAPPORT.md").read_text()
    assert "Valeur des comptes lus" in report and "Depuis le départ" not in report and "Écart au plus haut" not in report


def test_kill_switch_sells_everything_and_stays_halted(cfg, tmp_path):
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    later = MONDAY + dt.timedelta(days=1)
    code = run(cfg, tmp_path, later, {}, price_loader=loader_factory(end="2026-12-07", crash=crash_all(cfg, 0.5)))
    assert code == 1
    state = json.loads((tmp_path / "state.json").read_text())
    assert state["halted"] and "coupe-circuit" in state["halt_reason"]
    sells = [r for r in read_csv(tmp_path / "journal.csv") if r["reason"] == "coupe-circuit"]
    assert sells and all(r["side"] == "sell" for r in sells)
    assert json.loads((tmp_path / "paper_t212.json").read_text())["quantities"] == {}

    # Les passages suivants ne rachètent rien, même une nouvelle semaine.
    count = len(read_csv(tmp_path / "journal.csv"))
    next_week = MONDAY + dt.timedelta(days=7)
    code = run(cfg, tmp_path, next_week, {}, price_loader=loader_factory(end="2026-12-13"))
    assert code == 0 and len(read_csv(tmp_path / "journal.csv")) == count

    # Une relance un jour où un compte manque attend : la mise repartirait d'un total partiel.
    partial = lambda sleeve, today: loader_factory(end="2026-11-20" if sleeve["broker"] == "t212" else "2026-12-13")(sleeve, today)
    assert run(cfg, tmp_path, next_week, {}, resume=True, price_loader=partial) == 1
    assert json.loads((tmp_path / "state.json").read_text())["halted"]

    # Une relance manuelle remet le bot en route et repart du capital restant.
    code = run(cfg, tmp_path, next_week, {}, resume=True, price_loader=loader_factory(end="2026-12-13"))
    state = json.loads((tmp_path / "state.json").read_text())
    assert code == 0 and not state["halted"]
    assert len(read_csv(tmp_path / "journal.csv")) > count
    assert state["stake"] < 90.0  # la mise de référence repart de ce qui reste


def broker_for_t212(broker):
    """Courtier de test pour les ETF, courtier simulé habituel pour la crypto. `broker` : fonction des cours."""

    def factory(cfg, name, sleeve, prices, state_dir, env):
        return broker(prices) if name == "t212" else build_broker(cfg, name, sleeve, prices, state_dir, env)

    return factory


def crash_all(cfg, factor):
    return {a["id"]: factor for s in cfg["sleeves"].values() for a in s["assets"]}


def test_kill_switch_sees_a_loss_even_when_the_account_holds_other_money(cfg, tmp_path):
    cfg["mode"]["t212"] = "demo"
    factory = broker_for_t212(lambda prices: PaperBroker("t212", tmp_path / "riche.json", prices, 1000.0, 0.001))
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory(), broker_factory=factory)
    run(cfg, tmp_path, MONDAY + dt.timedelta(days=1), {}, broker_factory=factory,
        price_loader=loader_factory(end="2026-12-07", crash=crash_all(cfg, 0.5)))
    assert json.loads((tmp_path / "state.json").read_text())["halted"]
    assert json.loads((tmp_path / "riche.json").read_text())["quantities"] == {}


def test_kill_switch_retries_a_failed_sale_then_leaves_the_account_alone(cfg, tmp_path):
    cfg["mode"]["t212"] = "demo"
    refuse, down = [], []

    class Stubborn(PaperBroker):
        def account(self):
            if down:
                raise BrokerError("HTTP 503")
            return super().account()

        def execute(self, order, price_hint):
            return Fill(order, "rejected", message="non") if refuse and order.side == "sell" else super().execute(order, price_hint)

    factory = broker_for_t212(lambda prices: Stubborn("t212", tmp_path / "t212.json", prices, 105.0, 0.001))
    held = lambda: json.loads((tmp_path / "t212.json").read_text())["quantities"]

    def pass_on(day, dry_run=False, **kwargs):
        end = (MONDAY + dt.timedelta(days=day - 1)).date().isoformat()
        return run(cfg, tmp_path, MONDAY + dt.timedelta(days=day), {}, broker_factory=factory, dry_run=dry_run,
                   price_loader=loader_factory(end=end, **kwargs))

    pass_on(0)
    refuse.append(True)
    assert pass_on(1, crash=crash_all(cfg, 0.5)) == 1 and held()
    refuse.clear()
    pass_on(2, dry_run=True)
    assert held()                             # un passage à blanc ne vend rien
    down.append(True)
    assert pass_on(2) == 1 and held()         # compte illisible : la vente reste à faire
    down.clear()
    assert pass_on(2) == 0 and held() == {}   # nouvel essai, sans nouveau déclenchement
    (tmp_path / "t212.json").write_text('{"cash": 0, "quantities": {"WORLD": 1.0}}')   # rachat à la main juste après
    assert pass_on(3) == 0 and held() == {"WORLD": 1.0}


def test_a_waiting_buy_is_not_doubled_and_is_sold_after_the_kill_switch(cfg, tmp_path):
    cfg["mode"]["t212"], cfg["budget_eur"] = "demo", {"t212": 45, "bitvavo": 105}
    queue = []

    class Closed(PaperBroker):   # bourse fermée : l'achat attend, son argent est réservé
        def account(self):
            account, waiting = super().account(), sum(o.value_eur for o in queue)
            return Account(account.cash - waiting, account.positions, waiting)

        def tickers(self):
            return {a["id"]: a["id"] for a in cfg["sleeves"]["etf"]["assets"]}

        def pending_tickers(self):
            return {o.asset_id for o in queue}

        def execute(self, order, price_hint):
            if order.side == "sell":
                return super().execute(order, price_hint)
            queue.append(order)
            return Fill(order, "pending")

    broker = lambda prices: Closed("t212", tmp_path / "t212.json", prices, 1000.0, 0.0)

    def pass_on(day, **crash):
        return run(cfg, tmp_path, MONDAY + dt.timedelta(days=day), {}, broker_factory=broker_for_t212(broker),
                   price_loader=loader_factory(end=(MONDAY + dt.timedelta(days=day - 1)).date().isoformat(), crash=crash))

    pass_on(0)
    cfg["sleeves"]["etf"]["hold"] = {"GOLD": 1.0}
    assert pass_on(1) == 1 and [o.asset_id for o in queue] == ["WORLD"]   # tant que l'achat attend, aucun autre ordre
    pass_on(2, BTC=0.2, ETH=0.2, SOL=0.2)
    state = json.loads((tmp_path / "state.json").read_text())
    assert [o.asset_id for o in queue] == ["WORLD"] and state["halted"] and state["selling"] == ["t212"]
    PaperBroker.execute(broker({"WORLD": 100.0}), queue.pop(), 100.0)   # l'ouverture exécute l'achat
    pass_on(3, BTC=0.2, ETH=0.2, SOL=0.2)
    assert json.loads((tmp_path / "t212.json").read_text())["quantities"] == {}


def test_an_asset_still_held_cannot_leave_the_configuration(cfg, tmp_path):
    cfg["mode"]["t212"], etf = "demo", cfg["sleeves"]["etf"]
    etf["hold"], all_assets = {"WORLD": 0.5, "GOLD": 0.45}, etf["assets"]

    class Blind(PaperBroker):   # comme le vrai courtier : une ligne hors de la configuration n'est pas lue
        def account(self):
            known = {a["id"] for a in etf["assets"]}
            return Account(self.cash, {a: Position(a, q, self.prices[a], q * self.prices[a]) for a, q in self.quantities.items() if a in known})

    def pass_on(week):
        return run(cfg, tmp_path, MONDAY + dt.timedelta(days=7 * week), {}, price_loader=loader_factory(end=str(MONDAY.date() + dt.timedelta(days=7 * week - 1))),
                   broker_factory=broker_for_t212(lambda prices: Blind("t212", tmp_path / "t212.json", prices, 1000.0, 0.0)))

    held = lambda: json.loads((tmp_path / "t212.json").read_text())["quantities"]
    pass_on(0)
    before = held()
    etf["hold"], etf["assets"] = {"WORLD": 1.0}, [a for a in all_assets if a["id"] != "GOLD"]
    assert pass_on(1) == 1 and held() == before and "GOLD encore détenu" in (tmp_path / "RAPPORT.md").read_text()
    etf["assets"] = all_assets          # remis sans part : le bot le vend, et il peut ensuite partir
    assert pass_on(2) == 0 and set(held()) == {"WORLD"}
    etf["assets"] = [a for a in all_assets if a["id"] != "GOLD"]
    assert pass_on(3) == 0


def test_lines_already_on_a_real_account_are_not_taken_for_the_bot(cfg, tmp_path):
    cfg["mode"]["t212"] = "demo"
    (tmp_path / "t212.json").write_text('{"cash": 1000.0, "quantities": {"WORLD": 15.0, "GOLD": 0.01}}')   # achetés à la main
    factory = broker_for_t212(lambda prices: PaperBroker("t212", tmp_path / "t212.json", prices, 0.0, 0.0))
    for day, crash in ((0, None), (1, crash_all(cfg, 0.3))):   # ni adoptés, ni vendus par le coupe-circuit
        end = (MONDAY + dt.timedelta(days=day - 1)).date().isoformat()
        code = run(cfg, tmp_path, MONDAY + dt.timedelta(days=day), {}, broker_factory=factory, price_loader=loader_factory(end=end, crash=crash))
        assert code == 1 and "WORLD déjà détenu sur le compte" in (tmp_path / "RAPPORT.md").read_text()
    assert json.loads((tmp_path / "t212.json").read_text())["quantities"] == {"WORLD": 15.0, "GOLD": 0.01}
    assert not [r for r in read_csv(tmp_path / "journal.csv") if r["broker"] == "t212"]


def test_a_halted_bot_stays_halted_when_the_mode_changes(cfg, tmp_path):
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    run(cfg, tmp_path, MONDAY + dt.timedelta(days=1), {}, price_loader=loader_factory(end="2026-12-07", crash=crash_all(cfg, 0.5)))
    cfg["mode"]["t212"] = "demo"
    later = {"price_loader": loader_factory(end="2026-12-13"),
             "broker_factory": broker_for_t212(lambda prices: PaperBroker("t212", tmp_path / "neuf.json", prices, 105.0, 0.001))}
    run(cfg, tmp_path, MONDAY + dt.timedelta(days=7), {}, dry_run=True, **later)   # le passage à blanc ne perd pas l'arrêt
    run(cfg, tmp_path, MONDAY + dt.timedelta(days=7), {}, **later)
    state = json.loads((tmp_path / "state.json").read_text())
    assert state["halted"] and state["halt_reason"] and not (tmp_path / "neuf.json").exists()
    cfg["risk"]["deposited_eur"] = 400   # une mise déclarée au même moment ne redéclenche pas l'arrêt
    run(cfg, tmp_path, MONDAY + dt.timedelta(days=7), {}, resume=True, **later)
    assert not json.loads((tmp_path / "state.json").read_text())["halted"] and (tmp_path / "neuf.json").exists()


def test_changing_one_mode_keeps_track_of_the_other_real_account(tmp_path):
    state = new_state({"t212": "demo", "bitvavo": "paper"}) | {
        "halted": True, "selling": ["t212", "bitvavo"], "ledger": {"t212": {"spent": 90.0}, "bitvavo": {"spent": 40.0}}}
    save_state(tmp_path, state)
    after = load_state(tmp_path, {"t212": "demo", "bitvavo": "live"}, MONDAY)
    assert after["selling"] == ["t212"] and after["ledger"] == {"t212": {"spent": 90.0}}
    # Un portefeuille simulé est archivé et repart de zéro, son suivi aussi.
    save_state(tmp_path, state)
    after = load_state(tmp_path, {"t212": "live", "bitvavo": "paper"}, MONDAY + dt.timedelta(days=1))
    assert after["halted"] and after["selling"] == [] and after["ledger"] == {}


def test_a_run_killed_while_writing_keeps_the_previous_state(tmp_path, monkeypatch):
    save_state(tmp_path, new_state({"t212": "demo"}) | {"halted": True})

    def killed(path, text, **kwargs):   # le processus meurt au milieu de l'écriture
        open(path, "w").write(text[:len(text) // 2])
        raise KeyboardInterrupt

    monkeypatch.setattr(type(tmp_path), "write_text", killed)
    with pytest.raises(KeyboardInterrupt):
        save_state(tmp_path, new_state({"t212": "demo"}))
    monkeypatch.undo()
    assert load_state(tmp_path, {"t212": "demo"}, MONDAY)["halted"]


def test_live_mode_is_locked_without_the_explicit_switch(cfg, tmp_path):
    cfg["mode"]["bitvavo"] = "live"
    env = {"BITVAVO_API_KEY": "k", "BITVAVO_API_SECRET": "s"}
    with pytest.raises(run_module.LiveLockError):
        build_broker(cfg, "bitvavo", cfg["sleeves"]["crypto"], {}, tmp_path, env)
    broker = build_broker(cfg, "bitvavo", cfg["sleeves"]["crypto"], {}, tmp_path, dict(env, LIVE_TRADING="yes"))
    assert broker.name == "bitvavo" and broker.mode == "live"


def test_missing_secrets_are_reported(cfg, tmp_path):
    cfg["mode"]["t212"] = "demo"
    code = run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    assert code == 1
    assert "T212_API_KEY" in (tmp_path / "RAPPORT.md").read_text()
    # Vue incomplète des comptes : ni point de valeur, ni coupe-circuit ce jour-là.
    assert read_csv(tmp_path / "equity.csv") == []


def test_changing_mode_archives_the_old_state(cfg, tmp_path):
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    cfg["budget_eur"]["bitvavo"] = 60
    cfg["mode"]["t212"] = "demo"
    run(cfg, tmp_path, MONDAY + dt.timedelta(days=1), {}, price_loader=loader_factory(end="2026-12-07"))
    archived = list((tmp_path / "archive").glob("*/state.json"))
    assert len(archived) == 1
    assert json.loads((tmp_path / "state.json").read_text())["modes"]["t212"] == "demo"


class FlakyBroker:
    """Courtier dont la première vente reste en attente."""

    name, mode = "t212", "demo"

    def __init__(self, status="pending"):
        self.orders, self.status = [], status

    def account(self):
        return Account(cash=10.0, positions={"EM": Position("EM", 1.0, 60.0, 60.0)})

    def execute(self, order, price_hint):
        self.orders.append(order)
        return Fill(order, self.status if order.side == "sell" else "filled", message="statut NEW")


@pytest.mark.parametrize("status", ["pending", "rejected", "skipped"])   # « skipped » : rien de disponible à vendre pour l'instant
def test_buys_wait_when_a_sell_is_not_settled(cfg, tmp_path, status):
    cfg["mode"]["t212"] = "demo"
    cfg["sleeves"]["etf"]["variant"] = "trend_all"
    flaky = FlakyBroker(status)

    # EM baisse (donc sortie), le reste monte (donc achats).
    def loader(sleeve, today, source="live"):
        prices = loader_factory()(sleeve, today)
        if "EM" in prices.columns:
            prices["EM"] = make_series(prices.index[0], len(prices), -0.002, 0.006, seed=3).values
        return prices

    save_state(tmp_path, new_state(cfg["mode"]) | {"ledger": {"t212": {"spent": 60.0, "held": {"EM": [1.0, 60.0]}}}})   # ligne achetée par le bot
    code = run(cfg, tmp_path, MONDAY, {}, price_loader=loader, broker_factory=broker_for_t212(lambda prices: flaky))
    assert code == 1
    assert [o.side for o in flaky.orders] == ["sell"]
    state = json.loads((tmp_path / "state.json").read_text())
    assert "etf" not in state["last_rebalance"]  # la poche sera retentée au passage suivant


def test_after_a_lost_answer_no_other_order_goes_to_that_account(cfg, tmp_path):
    cfg["mode"]["t212"] = "demo"
    lost = FlakyBroker("error")
    lost.account = lambda: Account(10.0, {a: Position(a, 1.0, 40.0, 40.0) for a in ("EM", "GOLD")})   # deux lignes à vendre
    save_state(tmp_path, new_state(cfg["mode"]) | {"ledger": {"t212": {"spent": 80.0, "held": {"EM": [1.0, 40.0], "GOLD": [1.0, 40.0]}}}})
    assert run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory(), broker_factory=broker_for_t212(lambda prices: lost)) == 1
    assert len(lost.orders) == 1


def test_dust_left_by_the_kill_switch_is_not_sold_again_at_each_run(cfg, tmp_path):
    cfg["mode"]["t212"] = "demo"
    dust = FlakyBroker()
    dust.account = lambda: Account(10.0, {"EM": Position("EM", 0.01, 60.0, 0.6)})   # 0,60 € : sous l'ordre minimum
    save_state(tmp_path, new_state(cfg["mode"]) | {"halted": True, "selling": ["t212"], "stake": 150.0})
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory(), broker_factory=broker_for_t212(lambda prices: dust))
    assert dust.orders == []


class PartialBroker(FlakyBroker):
    """Courtier qui ne cote pas l'or."""

    def __init__(self, cfg):
        super().__init__()
        self._ids = [a["id"] for a in cfg["sleeves"]["etf"]["assets"] if a["id"] != "GOLD"]

    def account(self):
        return Account(cash=105.0, positions={})

    def tickers(self):
        return {aid: aid + "d_EQ" for aid in self._ids}

    def execute(self, order, price_hint):
        self.orders.append(order)
        return Fill(order, "filled", quantity=1.0, price=price_hint, value_eur=order.value_eur)


def test_an_unlisted_asset_is_left_out_without_blocking_the_rest(cfg, tmp_path):
    cfg["mode"]["t212"] = "demo"
    cfg["sleeves"]["etf"]["variant"] = "trend_all"
    partial = PartialBroker(cfg)
    code = run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory(), broker_factory=broker_for_t212(lambda prices: partial))
    assert code == 0
    bought = {o.asset_id for o in partial.orders}
    assert bought and "GOLD" not in bought
    assert "GOLD introuvable" in (tmp_path / "RAPPORT.md").read_text()


def test_kill_switch_ignores_a_normal_dip_below_the_peak(cfg, tmp_path):
    """Une baisse de 30 % sous le plus haut ne coupe pas le bot tant que la mise tient."""
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    dip = {a["id"]: 0.7 for s in cfg["sleeves"].values() for a in s["assets"]}
    code = run(cfg, tmp_path, MONDAY + dt.timedelta(days=1), {},
               price_loader=loader_factory(end="2026-12-07", crash=dip))
    state = json.loads((tmp_path / "state.json").read_text())
    assert code == 0 and not state["halted"]
    assert state["stake"] == pytest.approx(150.0)
    assert float(read_csv(tmp_path / "equity.csv")[-1]["total"]) < 110.0


@pytest.mark.parametrize("deposited, halted", [(250, True), (251, True), (249, False)])   # 150 € lus : plancher à 150, 150,60 et 149,40 €
def test_kill_switch_fires_at_the_floor_and_not_above(cfg, tmp_path, deposited, halted):
    cfg["risk"]["deposited_eur"] = deposited
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    assert json.loads((tmp_path / "state.json").read_text())["halted"] is halted


def test_declared_deposits_move_the_floor(cfg, tmp_path):
    cfg["risk"]["deposited_eur"] = 300
    run(cfg, tmp_path, MONDAY, {}, price_loader=loader_factory())
    state = json.loads((tmp_path / "state.json").read_text())
    # 150 € de valeur pour 300 € déclarés : sous le plancher de 180 €, donc arrêt.
    assert state["stake"] == 300 and state["halted"]


def test_scheduled_runs_fall_inside_xetra_hours_in_winter_and_in_summer():
    from zoneinfo import ZoneInfo

    import yaml

    from bot.config import ROOT

    workflow = yaml.safe_load((ROOT / ".github" / "workflows" / "bot.yml").read_text(encoding="utf-8"))
    for entry in workflow[True]["schedule"]:   # YAML lit la clé « on » comme True
        minute, hour = map(int, entry["cron"].split()[:2])
        for day in (dt.date(2027, 1, 13), dt.date(2027, 7, 14)):
            local = dt.datetime.combine(day, dt.time(hour, minute), dt.timezone.utc).astimezone(ZoneInfo("Europe/Berlin"))
            assert dt.time(9, 0) <= local.time() < dt.time(17, 30), entry["cron"]
