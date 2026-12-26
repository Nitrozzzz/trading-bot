import json

import pytest

from bot.config import ConfigError, load_config, validate


@pytest.mark.parametrize("path, value", [
    ("mode.bitvavo", "demo"),   # pas de démonstration chez Bitvavo : sans ce refus, l'ordre partirait en réel sans le verrou
    ("mode.t212", "reel"),
    ("strategy.lookbacks_days", [30, 0]),
    ("strategy.lookbacks_days", []),
    ("risk.kill_switch_floor", 0),
    ("risk.kill_switch_floor", 1),
    ("risk.min_trade_eur", 0),
    ("risk.max_order_eur", "200"),
    ("sleeves.etf.broker", "ig"),
    ("sleeves.etf.max_weight", 0),
    ("sleeves.etf.max_weight", 1.01),
    ("sleeves.etf.max_weight", None),   # réglage absent
    ("sleeves.etf.assets", []),
    ("sleeves.etf.variant", "trend"),
    ("sleeves.etf.hold", {}),
    ("sleeves.etf.hold", {"BTC": 1.0}),                  # actif d'une autre poche
    ("sleeves.etf.hold", {"WORLD": 0.6, "GOLD": 0.5}),   # plus que la poche
    ("sleeves.etf.hold", {"WORLD": 1.2, "GOLD": -0.5}),
    ("sleeves.crypto.assets", [{"id": "WORLD", "market": "X-EUR"}]),   # identifiant déjà pris par un ETF
    ("sleeves.crypto.assets", [{"id": "XRP"}]),                        # pas de marché
    ("sleeves", {}),
])
def test_a_wrong_setting_is_refused(cfg, tmp_path, path, value):
    *parents, key = path.split(".")
    node = cfg
    for name in parents:
        node = node[name]
    node[key] = value
    if value is None:
        del node[key]
    with pytest.raises(ConfigError):
        validate(cfg)
    (tmp_path / "config.yaml").write_text(json.dumps(cfg))   # le JSON se lit comme du YAML
    with pytest.raises(ConfigError):
        load_config(tmp_path / "config.yaml")


def test_settings_at_their_limits_are_accepted(cfg):
    cfg["sleeves"]["etf"].update(max_weight=1, hold={"WORLD": 0.5, "GOLD": 0.5, "EM": 0.0})
    cfg["sleeves"]["crypto"].update(variant="trend_all", hold={})
    validate(cfg)
