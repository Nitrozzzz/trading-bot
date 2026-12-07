from __future__ import annotations

import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

VALID_MODES = {"t212": {"paper", "demo", "live"}, "bitvavo": {"paper", "live"}}
VALID_VARIANTS = {"hold", "trend_all", "top_n"}


class ConfigError(ValueError):
    pass


def load_config(path: str | Path | None = None) -> dict:
    path = Path(path or os.environ.get("BOT_CONFIG") or ROOT / "config.yaml")
    with open(path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    validate(cfg)
    return cfg


def validate(cfg: dict) -> None:
    for broker, modes in VALID_MODES.items():
        mode = cfg.get("mode", {}).get(broker)
        if mode not in modes:
            raise ConfigError(f"mode.{broker} doit valoir l'un de {sorted(modes)}, reçu {mode!r}")

    strat = cfg.get("strategy", {})
    lookbacks = strat.get("lookbacks_days") or []
    if not lookbacks or any(int(x) <= 0 for x in lookbacks):
        raise ConfigError("strategy.lookbacks_days doit contenir des durées positives")

    risk = cfg.get("risk", {})
    for key in ("min_trade_eur", "max_order_eur", "max_daily_buys_eur", "kill_switch_floor"):
        if not isinstance(risk.get(key), (int, float)) or risk[key] <= 0:
            raise ConfigError(f"risk.{key} doit être un nombre positif")
    if not 0 < risk["kill_switch_floor"] < 1:
        raise ConfigError("risk.kill_switch_floor doit être entre 0 et 1")

    seen: set[str] = set()
    for name, sleeve in (cfg.get("sleeves") or {}).items():
        if sleeve.get("broker") not in VALID_MODES:
            raise ConfigError(f"sleeves.{name}.broker inconnu : {sleeve.get('broker')!r}")
        if not 0 < float(sleeve.get("max_weight", 0)) <= 1:
            raise ConfigError(f"sleeves.{name}.max_weight doit être entre 0 et 1")
        if not sleeve.get("assets"):
            raise ConfigError(f"sleeves.{name}.assets est vide")
        if sleeve.get("variant") not in VALID_VARIANTS:
            raise ConfigError(f"sleeves.{name}.variant doit valoir l'un de {sorted(VALID_VARIANTS)}")
        ids = {a["id"] for a in sleeve["assets"]}
        hold = sleeve.get("hold") or {}
        if sleeve["variant"] == "hold" and not hold:
            raise ConfigError(f"sleeves.{name}.hold est vide alors que la règle est hold")
        if set(hold) - ids or sum(hold.values()) > 1 + 1e-9 or any(v < 0 for v in hold.values()):
            raise ConfigError(f"sleeves.{name}.hold doit lister des actifs de la poche, somme <= 1")
        for asset in sleeve["assets"]:
            if asset["id"] in seen:
                raise ConfigError(f"identifiant d'actif en double : {asset['id']}")
            seen.add(asset["id"])
            needed = "isin" if sleeve["broker"] == "t212" else "market"
            if not asset.get(needed):
                raise ConfigError(f"l'actif {asset['id']} n'a pas de champ {needed}")
    if not seen:
        raise ConfigError("aucune poche définie dans sleeves")


def sleeve_for_broker(cfg: dict, broker: str) -> tuple[str, dict]:
    for name, sleeve in cfg["sleeves"].items():
        if sleeve["broker"] == broker:
            return name, sleeve
    raise ConfigError(f"aucune poche pour le courtier {broker}")
