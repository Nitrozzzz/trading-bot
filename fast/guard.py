"""Protections pour l'argent réel : ce qui peut refuser l'ouverture d'une position.

Usage : python -m fast.guard --account regles|explorateur
  lecture seule : ce que chaque protection dit du compte maintenant, quel que soit le mode.

Réglages : fast/protections.yaml. Trois modes :
  off      rien n'est lu, rien n'est refusé. Le mode de la démo jusqu'au 11 décembre 2026 (Ben, le 10 :
           « Prépare les limites et protection mais ne les active pas pour l'instant, on ne les
           activera que quand on passera à de l'argent réel »).
  observe  chaque protection est évaluée, ce qu'elle aurait refusé est noté, aucun ordre n'est bloqué.
           Le mode en place depuis le 11 décembre 2026.
  on       un ordre refusé par une protection ne part pas.

Une protection empêche d'ouvrir une position, elle n'en ferme jamais une. Dans le doute
(compte illisible, taux de change inconnu, calendrier périmé), le mode « on » refuse.

Le compte est lu chez le courtier : sa valeur, ses positions, les résultats encaissés depuis
minuit. Aucun montant n'est écrit, seulement des pourcentages (fichier protections.json du
dossier d'état du bot). Attention : avec ces pourcentages et les résultats en euros des journaux,
la valeur du compte se déduit. Explications : fast/PROTECTIONS.md.
"""

from __future__ import annotations

import argparse
import statistics
from collections import deque
from datetime import datetime, time as clock_time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

from .capital import CapitalClient, CapitalError, chosen_account
from .files import read_json, write_json
from .ig import client_from_env

PARIS = ZoneInfo("Europe/Paris")
NEW_YORK = ZoneInfo("America/New_York")
ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "protections.yaml"
LEDGER = "protections.json"
MODES = ("off", "observe", "on")
ACCOUNT_SECONDS = 60     # le compte n'est relu chez le courtier qu'une fois par minute
MIN_READINGS = 5         # lectures d'un marché avant de juger son écart achat-vente
SPREAD_MEMORY = 30       # dernières lectures d'un marché : leur médiane est son écart habituel
CALENDAR_GRACE_DAYS = 45  # après la dernière annonce connue, le calendrier est tenu pour périmé au bout de ce délai
# Mouvements d'argent qui font le résultat du jour. Dépôts, retraits et virements n'en sont pas.
PAGE = 100   # lignes au plus dans une réponse de l'historique des mouvements d'argent
RESULT_TYPES = {"TRADE", "SWAP", "SWAP_REFUND", "TRADE_COMMISSION", "TRADE_COMMISSION_GSL", "FX_COMMISSION", "TRADE_CORRECTION",
                "TRADE_SLIPPAGE_PROTECTION", "CORPORATE_ACTION"}

# Groupes de marchés liés. Le signe dit dans quel sens un achat pèse sur le pari commun du groupe :
# acheter EURUSD, c'est vendre du dollar.
GROUPS = {
    "indices américains": {"US100": 1, "US500": 1, "US30": 1, "RTY": 1},
    "indices européens": {"DE40": 1, "FR40": 1, "UK100": 1, "EU50": 1},
    "indices asiatiques": {"J225": 1, "HK50": 1},
    "dollar": {"EURUSD": -1, "GBPUSD": -1, "AUDUSD": -1, "NZDUSD": -1, "USDCAD": 1, "USDCHF": 1, "USDJPY": 1},
    "devises croisées": {"EURGBP": 1, "EURJPY": 1, "GBPJPY": 1},
    "métaux": {"GOLD": 1, "SILVER": 1, "PLATINUM": 1, "COPPER": 1},
    "pétrole": {"OIL_CRUDE": 1, "OIL_BRENT": 1},
    "crypto": {"BTCUSD": 1, "ETHUSD": 1, "SOLUSD": 1, "XRPUSD": 1, "COIN": 1, "MSTR": 1},
    "actions américaines": {"NVDA": 1, "TSLA": 1, "AAPL": 1, "MSFT": 1, "AMZN": 1, "META": 1, "GOOGL": 1, "AMD": 1, "PLTR": 1, "NFLX": 1},
}
GROUP_OF = {epic: (name, sign) for name, members in GROUPS.items() for epic, sign in members.items()}

LIMITS = ["max_daily_loss_pct", "max_weekly_loss_pct", "max_drawdown_pct", "max_leverage", "max_market_pct", "max_group_pct",
          "macro_before_minutes", "macro_after_minutes", "max_spread_ratio", "frozen_minutes", "max_slippage_pct", "slippage_strikes",
          "max_orders_per_day"]


def load_config(path: Path = CONFIG) -> dict:
    """Réglages des protections. Un seuil vide coupe sa protection. YAML lit `off` et `on` comme faux et vrai :
    les deux écritures sont acceptées."""
    cfg = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    mode = cfg.get("mode", "off")
    cfg["mode"] = {False: "off", True: "on", None: "off"}.get(mode, mode) if isinstance(mode, (bool, type(None))) else str(mode)
    if cfg["mode"] not in MODES:
        raise ValueError(f"Mode de protection inconnu : {mode}")
    for name in LIMITS:
        value = cfg.setdefault(name, None)
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0):
            raise ValueError(f"Seuil de protection mal écrit : {name}")
    return cfg


def macro_moments() -> list[datetime]:
    """Heures des annonces macro américaines (inflation, emploi, Fed), du calendrier sourcé de fast/ideas.py."""
    from .ideas import MACRO   # lu seulement quand la protection sert : fast/ideas.py charge tout l'outillage des backtests

    return sorted(datetime.combine(day, clock_time.fromisoformat(at), NEW_YORK) for at, days in MACRO.values() for day in days)


def load_ledger(state_dir: Path) -> dict:
    """Mémoire des protections d'un bot : résultat de chaque jour en % du compte, ordres, coupe-circuit."""
    data = read_json(Path(state_dir) / LEDGER)
    return {"jours": data.get("jours") or {}, "arret": data.get("arret") or "", "ecarts": data.get("ecarts") or {}}   # ecarts : marché, écarts lus


def _amount(row: dict) -> float:
    try:
        return float(row.get("size"))
    except (TypeError, ValueError):
        return 0.0


class Guard:
    """Les protections d'un bot sur son compte. `entry` dit si une nouvelle position peut s'ouvrir."""

    def __init__(self, cfg: dict, client, state_dir: Path, clock=lambda: datetime.now(PARIS), say=print):
        self.cfg, self.client, self.state_dir, self.clock, self.say = cfg, client, Path(state_dir), clock, say
        self.ledger = load_ledger(state_dir)
        self.spreads = {epic: deque(values, maxlen=SPREAD_MEMORY) for epic, values in self.ledger["ecarts"].items()}   # écarts lus, en %
        self.quotes: dict[str, tuple] = {}    # marché : (dernier cours, heure de son dernier changement)
        self.read_at: dict[str, datetime] = {}
        self.rates: dict[str, float] = {"EUR": 1.0}
        self.streamed = False                 # vrai quand le bot donne toutes les cotations à chaque lecture (explorateur)
        self._account: tuple | None = None    # (heure de la lecture, compte ou erreur de lecture)
        self._said: tuple = ()                # dernières protections annoncées en observation, pour ne pas répéter la même ligne
        self._macro: list[datetime] | None = None

    # --- mémoire -------------------------------------------------------------

    def day(self, now: datetime) -> dict:
        day = self.ledger["jours"].setdefault(f"{now.astimezone(PARIS):%Y-%m-%d}", {})
        for key, empty in (("resultat_pct", 0.0), ("ordres", 0), ("ecarts_hors_norme", 0), ("demandes", 0), ("refus", 0), ("par_protection", {})):
            day.setdefault(key, empty)
        return day

    def save(self) -> None:
        if not self.streamed:   # un bot qui lit tout chaque minute refait sa mémoire des écarts en cinq minutes : inutile de la garder
            self.ledger["ecarts"] = {epic: [round(value, 5) for value in values] for epic, values in self.spreads.items()}
        write_json(self.state_dir / LEDGER, self.ledger, sort_keys=True)

    def reading(self, epic: str, spread_pct: float | None, mid: float | None, now: datetime) -> None:
        """Retient l'écart achat-vente et le cours d'un marché à cette lecture."""
        if self.read_at.get(epic) == now:
            return   # déjà retenue à cette lecture
        self.read_at[epic] = now
        if spread_pct is not None:
            self.spreads.setdefault(epic, deque(maxlen=SPREAD_MEMORY)).append(spread_pct)
        if mid is not None and (epic not in self.quotes or self.quotes[epic][0] != mid):
            self.quotes[epic] = (mid, now.astimezone(timezone.utc))   # deux heures de Paris se soustraient sans voir le changement d'heure

    def watch(self, quotes: dict, now: datetime) -> None:
        """Toutes les cotations d'une lecture de l'explorateur (fast/explore.py, `quote`)."""
        self.streamed = True
        try:
            for q in quotes.values():
                self.reading(q["epic"], q["spread"] * 100, q["mid"], now)
        except Exception as exc:   # les protections ne doivent jamais arrêter un bot
            self.say(f"protections : cotations illisibles ({type(exc).__name__})")

    # --- compte --------------------------------------------------------------

    def rate(self, currency: str | None) -> float:
        """Unités de la devise pour un euro."""
        if not currency:
            raise CapitalError("devise de la position inconnue")
        if currency not in self.rates:
            snap = (self.client.market(f"EUR{currency}") or {}).get("snapshot") or {}
            self.rates[currency] = (float(snap["bid"]) + float(snap["offer"])) / 2
        return self.rates[currency]

    def account(self, now: datetime) -> dict:
        """Le compte chez le courtier : valeur, résultat du jour en %, positions en euros. Relu une fois par minute au plus."""
        if self._account is not None and abs((now - self._account[0]).total_seconds()) < ACCOUNT_SECONDS:
            if isinstance(self._account[1], Exception):
                raise self._account[1]
            return self._account[1]
        try:
            account = self._read_account(now)
        except Exception as exc:   # un compte illisible n'est pas redemandé par chaque protection : une lecture par minute
            self._account = (now, exc)
            raise
        self.day(now)["resultat_pct"] = round(account["jour_pct"], 3)
        self._account = (now, account)
        return account

    def _read_account(self, now: datetime) -> dict:
        value = self.client.account_value()
        if not value or value["valeur"] <= 0:
            raise CapitalError("valeur du compte illisible")
        midnight = datetime.combine(now.astimezone(PARIS).date(), clock_time(0), PARIS)
        rows = [row for row in self._moves(midnight, now) if row.get("transactionType") in RESULT_TYPES]
        cashed = sum(_amount(row) for row in rows)
        result = cashed + value["latent"]       # encaissé depuis minuit, plus ce que valent les positions ouvertes
        start = value["valeur"] - result
        if start <= 0:
            raise CapitalError("valeur du compte en début de journée illisible")
        self._close_last_day(midnight, start)
        positions = []
        for item in self.client.positions():
            pos, market = item.get("position") or {}, item.get("market") or {}
            bid, offer = market.get("bid"), market.get("offer")
            price = (float(bid) + float(offer)) / 2 if bid and offer else float(pos["level"])
            positions.append({"epic": market.get("epic"), "direction": 1 if pos.get("direction") == "BUY" else -1,
                              "eur": float(pos["size"]) * price / self.rate(pos.get("currency"))})
        return {"valeur": value["valeur"], "jour_pct": result / start * 100, "positions": positions, "encaisses": len(rows)}

    def _close_last_day(self, midnight: datetime, value: float) -> None:
        """Recompte une fois le dernier jour suivi, jusqu'au minuit d'aujourd'hui : sa dernière lecture datait d'avant ses derniers résultats."""
        past = self._past_days(midnight)
        row = self.ledger["jours"][past[-1][0]] if past else {"clos": True}
        if not row.get("clos"):
            began = datetime.combine(datetime.fromisoformat(past[-1][0]).date(), clock_time(0), PARIS)
            cashed = sum(_amount(move) for move in self._moves(began, min(midnight, began + timedelta(days=1))) if move.get("transactionType") in RESULT_TYPES)
            row.update(resultat_pct=round(cashed / (value - cashed) * 100, 3), clos=True)

    def _moves(self, start: datetime, end: datetime, depth: int = 0) -> list[dict]:
        """Mouvements d'argent du compte entre deux instants. Le courtier ne rend pas plus de 100 lignes par réponse (le
        11 décembre 2026, 100 résultats lus pour 221 ordres clos) : une réponse pleine est tenue pour tronquée et la
        tranche est relue en deux moitiés."""
        rows = self.client.transactions(start=start, end=end)
        if len(rows) < PAGE:
            return rows
        if depth >= 7:   # 128 tranches dans la journée : au-delà, c'est le serveur qui ne suit pas les dates demandées
            raise CapitalError("historique des mouvements d'argent illisible : réponse encore pleine après sept découpes")
        middle = start + (end - start) / 2
        first, second = self._moves(start, middle, depth + 1), self._moves(middle, end, depth + 1)
        return first + [row for row in second if row not in first]   # une ligne à cheval sur les deux moitiés ne compte qu'une fois

    def _past_days(self, now: datetime) -> list[tuple[str, float]]:
        today = f"{now.astimezone(PARIS):%Y-%m-%d}"
        return [(day, float(row.get("resultat_pct") or 0.0)) for day, row in sorted(self.ledger["jours"].items()) if day < today]

    def week_pct(self, now: datetime, day_pct: float) -> float:
        """Résultat du compte depuis lundi, en %, jour en cours compris."""
        week = now.astimezone(PARIS).isocalendar()[:2]
        level = 1 + day_pct / 100
        for day, pct in self._past_days(now):
            if datetime.fromisoformat(day).isocalendar()[:2] == week:
                level *= 1 + pct / 100
        return (level - 1) * 100

    def drawdown_pct(self, now: datetime, day_pct: float) -> float:
        """Recul du compte sous son plus haut depuis que les protections le suivent, en %."""
        level = peak = 1.0
        for _, pct in self._past_days(now) + [("", day_pct)]:
            level *= 1 + pct / 100
            peak = max(peak, level)
        return (1 - level / peak) * 100

    # --- protections ---------------------------------------------------------

    def _halted(self, order: dict, now: datetime) -> str:
        return f"coupe-circuit déclenché ({self.ledger['arret']}) : relance à la main" if self.ledger["arret"] else ""

    def _orders(self, order: dict, now: datetime) -> str:
        cap = self.cfg["max_orders_per_day"]
        return f"{self.day(now)['ordres']} ordres aujourd'hui, plafond de {cap:g}" if cap is not None and self.day(now)["ordres"] >= cap else ""

    def _slippage(self, order: dict, now: datetime) -> str:
        strikes = self.cfg["slippage_strikes"]
        if self.cfg["max_slippage_pct"] is None or strikes is None or self.day(now)["ecarts_hors_norme"] < strikes:
            return ""
        return f"{self.day(now)['ecarts_hors_norme']} ordres servis aujourd'hui à plus de {self.cfg['max_slippage_pct']:g} % du prix décidé"

    def _macro_window(self, order: dict, now: datetime) -> str:
        before, after = self.cfg["macro_before_minutes"], self.cfg["macro_after_minutes"]
        if before is None and after is None:
            return ""
        if self._macro is None:
            self._macro = macro_moments()
        if not self._macro or now > self._macro[-1] + timedelta(days=CALENDAR_GRACE_DAYS):
            return "calendrier des annonces macro périmé : à mettre à jour dans fast/ideas.py"
        for moment in self._macro:
            if moment - timedelta(minutes=before or 0) <= now <= moment + timedelta(minutes=after or 0):
                return f"annonce macro américaine à {moment.astimezone(PARIS):%H h %M}"
        return ""

    def _spread(self, order: dict, now: datetime) -> str:
        ratio, spread, seen = self.cfg["max_spread_ratio"], order.get("spread_pct"), self.spreads.get(order["epic"]) or ()
        if ratio is None or spread is None or len(seen) < MIN_READINGS:
            return ""
        usual = statistics.median(seen)
        return f"écart achat-vente de {spread:.3f} %, {spread / usual:.1f} fois l'habituel" if usual > 0 and spread > ratio * usual else ""

    def _frozen(self, order: dict, now: datetime) -> str:
        limit, last, mid = self.cfg["frozen_minutes"], self.quotes.get(order["epic"]), order.get("mid")
        if limit is None or last is None or mid is None or mid != last[0] or (now - last[1]).total_seconds() < limit * 60:
            return ""
        return f"cours figé depuis {(now - last[1]).total_seconds() / 60:.0f} min"

    def _daily(self, order: dict, now: datetime) -> str:
        cap, pct = self.cfg["max_daily_loss_pct"], self.account(now)["jour_pct"]
        return f"compte à {pct:+.2f} % sur la journée, limite de -{cap:g} %" if cap is not None and pct <= -cap else ""

    def _weekly(self, order: dict, now: datetime) -> str:
        cap = self.cfg["max_weekly_loss_pct"]
        pct = self.week_pct(now, self.account(now)["jour_pct"])
        return f"compte à {pct:+.2f} % sur la semaine, limite de -{cap:g} %" if cap is not None and pct <= -cap else ""

    def _drawdown(self, order: dict, now: datetime) -> str:
        cap = self.cfg["max_drawdown_pct"]
        fall = self.drawdown_pct(now, self.account(now)["jour_pct"])
        return f"compte à {fall:.1f} % sous son plus haut, coupe-circuit à {cap:g} %" if cap is not None and fall >= cap else ""

    def _leverage(self, order: dict, now: datetime) -> str:
        cap, account = self.cfg["max_leverage"], self.account(now)
        total = (sum(abs(p["eur"]) for p in account["positions"]) + order["notional_eur"]) / account["valeur"]
        return f"positions à {total:.2f} fois le compte avec cet ordre, levier maximal de {cap:g}" if cap is not None and total > cap else ""

    def _market(self, order: dict, now: datetime) -> str:
        cap, account = self.cfg["max_market_pct"], self.account(now)
        held = sum(p["direction"] * p["eur"] for p in account["positions"] if p["epic"] == order["epic"])
        after = held + order["direction"] * order["notional_eur"]
        share = abs(after) / account["valeur"] * 100
        if cap is None or share <= cap or abs(after) <= abs(held):
            return ""
        return f"{order['epic']} à {share:.0f} % du compte avec cet ordre, limite de {cap:g} %"

    def _group(self, order: dict, now: datetime) -> str:
        cap, account = self.cfg["max_group_pct"], self.account(now)
        if cap is None or order["epic"] not in GROUP_OF:
            return ""
        name, sign = GROUP_OF[order["epic"]]
        held = sum(GROUP_OF[p["epic"]][1] * p["direction"] * p["eur"] for p in account["positions"] if GROUP_OF.get(p["epic"], ("",))[0] == name)
        after = held + sign * order["direction"] * order["notional_eur"]
        share = abs(after) / account["valeur"] * 100
        return f"groupe « {name} » à {share:.0f} % du compte avec cet ordre, limite de {cap:g} %" if share > cap and abs(after) > abs(held) else ""

    CHECKS = [("coupe-circuit", "_halted"), ("ordres du jour", "_orders"), ("écart d'exécution", "_slippage"), ("annonces macro", "_macro_window"),
              ("écart achat-vente", "_spread"), ("cours figé", "_frozen"), ("perte du jour", "_daily"), ("perte de la semaine", "_weekly"),
              ("baisse cumulée", "_drawdown"), ("levier", "_leverage"), ("taille par marché", "_market"), ("groupe de marchés", "_group")]

    def verdicts(self, order: dict, now: datetime) -> list[tuple[str, str]]:
        """Chaque protection et son refus, vide si elle laisse passer. Une protection illisible refuse."""
        found = []
        for name, method in self.CHECKS:
            try:
                found.append((name, getattr(self, method)(order, now)))
            except Exception as exc:   # le journal est public : le texte d'une CapitalError est à nous et sans montant, les autres n'y donnent que leur type
                found.append((name, f"protection illisible ({exc if isinstance(exc, CapitalError) else type(exc).__name__})"))
        return found

    def entry(self, order: dict, now: datetime | None = None) -> str:
        """Une nouvelle position peut-elle s'ouvrir ? Rend la raison du refus, ou une chaîne vide.
        order : epic, direction (+1 achat, -1 vente), notional_eur, et si connus spread_pct et mid."""
        if self.cfg["mode"] == "off":
            return ""
        try:
            return self._entry(order, now or self.clock())
        except Exception as exc:   # dans le doute, le mode « on » refuse ; le mode « observe » ne bloque jamais rien
            return f"protections illisibles ({type(exc).__name__})" if self.cfg["mode"] == "on" else ""

    def _entry(self, order: dict, now: datetime) -> str:
        refused = [(name, reason) for name, reason in self.verdicts(order, now) if reason]
        self.reading(order["epic"], order.get("spread_pct"), order.get("mid"), now)
        day = self.day(now)
        day["demandes"] += 1
        if not refused:
            self.save()
            return ""
        day["refus"] += 1
        for name, _ in refused:   # le compte de chaque protection : c'est lui que lit le bilan du soir
            day["par_protection"][name] = day["par_protection"].get(name, 0) + 1
        text = " ; ".join(dict.fromkeys(reason for _, reason in refused))   # une panne de lecture touche six protections : dite une fois
        if self.cfg["mode"] == "observe":
            names = tuple(name for name, _ in refused)
            if names != self._said:   # la même ligne à chaque ordre noierait le journal : les comptes sont dans protections.json
                self.say(f"{now:%H:%M} protections (observation, ordre non bloqué) {order['epic']} : {text}")
                self._said = names
            self.save()
            return ""
        tripped = dict(refused).get("baisse cumulée", "")
        if tripped and not tripped.startswith("protection illisible") and not self.ledger["arret"]:
            self.ledger["arret"] = f"{now.astimezone(PARIS):%Y-%m-%d %H:%M} : {tripped}"   # reste jusqu'à ce que quelqu'un vide ce champ
        self.save()
        return refused[0][1]

    def filled(self, epic: str, direction: float, decided: float, served: float, now: datetime | None = None) -> None:
        """Un ordre vient d'être servi : il compte dans le plafond du jour, et son écart d'exécution est jugé."""
        if self.cfg["mode"] == "off":
            return
        now = now or self.clock()
        try:
            day = self.day(now)
            day["ordres"] += 1
            gap = direction * (served / decided - 1) * 100 if decided else 0.0   # positif : servi moins bien que décidé
            cap = self.cfg["max_slippage_pct"]
            if cap is not None and gap > cap:
                day["ecarts_hors_norme"] += 1
                self.say(f"{now:%H:%M} protections : {epic} servi à {gap:.3f} % du prix décidé, tolérance de {cap:g} %")
            self.save()
        except Exception as exc:   # les protections ne doivent jamais arrêter un bot
            self.say(f"protections : ordre non compté ({type(exc).__name__})")


def start(client, state_dir: Path, say=print, path: Path = CONFIG) -> Guard | None:
    """Les protections du bot, ou None quand elles sont coupées (mode off) : dans ce cas rien n'est lu ni écrit."""
    cfg = load_config(path)
    demo_url = getattr(client, "demo_url", CapitalClient.demo_url)   # chaque courtier a la sienne (fast/ig.py)
    if getattr(client, "base_url", demo_url) != demo_url and cfg["mode"] != "on":
        raise CapitalError("Serveur réel : les protections doivent être en mode « on » (fast/protections.yaml)")
    if cfg["mode"] == "off":
        return None
    say(f"Protections : mode {cfg['mode']}" + (" (rien n'est bloqué)" if cfg["mode"] == "observe" else ""))
    try:
        return Guard(cfg, client, state_dir, say=say)
    except Exception as exc:
        if cfg["mode"] == "on":   # mémoire illisible : le coupe-circuit y est peut-être déclenché, le bot ne démarre pas
            raise
        say(f"Protections : mémoire illisible ({type(exc).__name__}), observation coupée pour ce passage")
        return None


def report(guard: Guard, now: datetime, say=print) -> None:
    """Lecture seule : ce que chaque protection dit du compte maintenant, sans aucun montant."""
    for name, reason in guard.verdicts({"epic": "", "direction": 1, "notional_eur": 0.0}, now):
        say(f"   {name} : {reason or 'laisse passer'}")
    try:
        account = guard.account(now)
        say(f"   compte : {account['jour_pct']:+.2f} % sur la journée, {guard.week_pct(now, account['jour_pct']):+.2f} % sur la semaine,"
            f" {guard.drawdown_pct(now, account['jour_pct']):.2f} % sous son plus haut suivi"
            f" | lus : {account['encaisses']} résultats encaissés depuis minuit, {len(account['positions'])} positions ouvertes"
            f" dont {sum(p['epic'] in GROUP_OF for p in account['positions'])} dans un groupe de marchés liés")
    except Exception as exc:
        say(f"   compte illisible : {type(exc).__name__} {exc}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--account", choices=["regles", "explorateur"], required=True)
    args = parser.parse_args()
    cfg = load_config()
    own = (yaml.safe_load((ROOT / "explore.yaml").read_text(encoding="utf-8")) or {}).get("account") if args.account == "explorateur" else None
    # Sans compte à lui, l'explorateur partage celui des bots à règles : même compte, et la mémoire des protections est la leur.
    account, state_dir = (own, ROOT / "state" / "explore-ig") if own else (chosen_account(), ROOT / "state" / "ig")
    client = client_from_env(account=account)
    print("Compte :", client.active_account(), "| mode des protections :", cfg["mode"])
    guard = Guard(cfg, client, state_dir)
    guard.save = lambda: None   # lecture seule : rien n'est écrit
    report(guard, datetime.now(PARIS))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
