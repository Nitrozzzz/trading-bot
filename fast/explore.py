"""Bot explorateur : plusieurs idées à la fois, sur tous les marchés, en démo.

Usage : python -m fast.explore --mode check|session|review|selftest

  check     lecture seule : combien de marchés, par classe d'actifs, à quel écart
  session   lit tous les marchés chaque minute et note les trades de chaque idée,
            jusqu'au prochain relais (fast/explore.yaml) : jour, nuit et week-end
  review    classe les idées d'après les trades notés
  selftest  ouvre puis referme une petite position par marché demandé (--epics)

Chaque minute, le bot lit la cotation des marchés d'IG de sa liste (fast/ig_marches.yaml,
trois requêtes). Pour chaque marché il tient à jour le mouvement habituel
sur 5, 15 et 60 minutes, le plus haut et le plus bas du jour, et l'état ouvert
ou fermé. Une idée (fast/explore.yaml) se déclenche quand ce qu'elle guette
arrive : un mouvement inhabituel, un record du jour franchi, une réouverture
loin de la clôture de la veille, toutes les heures les plus fortes hausses
et baisses du jour, le mouvement inhabituel d'un marché meneur que ses
suiveurs n'ont pas encore suivi, une heure fixe de la journée, ou le passage
du cours sous un creux des trois derniers jours. Chaque idée existe dans les
deux sens, suivre ou prendre à contre-pied, parce qu'on ne sait pas d'avance
lequel gagne.

Chaque idée appartient à un explorateur, qui regarde le marché sous un angle :
Réaction, Patience, Liens, Horloge, Niveaux. La revue classe les explorateurs, montre
où une idée voit juste avant frais, et découpe chaque idée par moment de la
journée. Sa section « Erreurs » dit de quelle façon les trades perdent et dans
quel contexte une idée gagne, avec ce que le rejeu sur l'historique en dit.
Avec chaque trade sont notés l'explorateur, le mouvement habituel
du marché et sa variation du jour.

Un trade est noté au prix coté à la minute où l'idée se déclenche : achat au
prix vendeur, vente au prix acheteur. L'écart est donc payé, comme sur le
compte. Il sort après la durée prévue par l'idée, au prix coté à ce moment.
Les idées de l'explorateur Niveaux portent en plus un stop, un objectif et une
sortie par paliers, suivis à chaque lecture.
La revue compte ensuite, par idée et par classe d'actifs, ce que ces trades
ont donné, et dit quelles idées couper et lesquelles méritent d'être confirmées.

Quand les ordres sont actifs (orders: true), une partie des trades notés part
aussi en ordres réels sur le compte démo : une position par marché, avec stop
garanti. La revue compare alors le résultat noté et le résultat servi. Chez IG
le compte démo est celui des bots à règles : l'explorateur n'y passe aucun
ordre sur leurs marchés et ne ferme que ses propres positions.

Ce n'est pas une règle prouvée, c'est un banc d'essai. À la fin de chaque
passage, la revue apprend des trades clos (fast/apprendre.py) : au passage
suivant, chaque trade porte un gain prévu et les ordres réels vont d'abord aux
plus prometteurs. Rien n'est interdit pour autant : les autres restent notés.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import math
import random
import time
from bisect import bisect_left
from collections import deque
from datetime import date, datetime, time as clock_time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

from . import demo, guard as protections
from .capital import CapitalError, chosen_account
from .files import read_json, write_json
from .ig import client_from_env

PARIS = ZoneInfo("Europe/Paris")
UTC = ZoneInfo("UTC")
ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "explore.yaml"
STATE_DIR = ROOT / "state" / "explore-ig"   # journal tenu chez IG ; celui de Capital.com (10 au 16 décembre 2026) reste sous state/explore
TAPE_DIR = ROOT / "data" / "explore-tape"   # cours récents, hors du dépôt : le cache du workflow les passe d'un relais au suivant
TAPE_MAX_AGE_MINUTES = 20                   # des cours gardés depuis plus longtemps ne sont pas repris
REPORT = ROOT / "RESULTATS-exploration.md"
PROMOTION = ROOT / "promotion.yaml"                           # critères de promotion vers le compte Règles
REPLAY_SUMMARY = ROOT / "data" / "exploration-historique.csv"   # bilan par case du rejeu sur l'historique
PROMOTION_SHOWN = 5    # cases les plus proches de la promotion montrées dans le bilan
# Erreurs : chaque idée est recoupée selon le contexte noté à l'entrée du trade. Les bornes sont fixées ici, pas d'après
# les résultats, pour que le direct et le rejeu sur l'historique se comparent case par case.
CONTEXTS = {"ecart": "écart achat-vente", "moment": "moment de la journée", "ampleur": "mouvement face à l'écart",
            "force": "mouvement face à l'habituel", "jour": "sens du jour", "foule": "côté des autres clients d'IG"}
SPREAD_BANDS = (0.05, 0.5, 1.0)     # % d'écart : sous 0,05 % un marché est presque sans frais (grands indices, devises, or)
MOVE_BANDS = (5, 20)                # mouvement qui déclenche l'idée, en nombre d'écarts achat-vente
USUAL_BANDS = (6, 12)               # le même mouvement, en nombre de fois le mouvement habituel du marché
CROWD_BANDS = (40, 60)              # % des clients d'IG en position du même côté que le trade
CROWD_MINUTES = 15                  # délai entre deux lectures de la foule : trois lectures du compte à chaque fois
REFUSAL_MINUTES = 30                # un marché dont l'ordre vient d'être refusé n'est pas retenté avant : chaque essai coûte des lectures du compte
# Les mêmes cases mesurées par le rejeu sur l'historique (fast/replay.py) : marchés courants, puis échantillon de marchés chers.
LESSONS_SUMMARIES = (ROOT / "data" / "exploration-historique-contextes.csv", ROOT / "data" / "exploration-historique-chers-contextes.csv")
LESSON_KEY = ["cout", "idee", "question", "contexte"]
RELAY_MARGIN_MINUTES = 10   # un passage lancé à moins de cela d'un relais va jusqu'au relais suivant
MAX_RUN_MINUTES = 335       # un passage ne dure jamais plus : un job GitHub est coupé à 350 minutes
GRACE_MINUTES = 15     # marché fermé à l'heure de sortie : on attend ce délai, puis on sort au dernier cours vu
NEAR_SECONDS = 45      # une mesure passée sert si elle est à moins de 45 secondes de l'heure voulue
JUMP = 1.5             # un cours à plus de moitié du précédent est tenu pour faux, tant qu'il n'est pas confirmé
JUMP_READINGS = 3      # lectures de suite au même cours hors norme avant de l'admettre
CLOSE_RETRY_MINUTES = 5   # délai avant de redemander une fermeture refusée
TRADE_FIELDS = ["ouverture_utc", "fermeture_utc", "marche", "classe", "idee", "sens", "force", "mouvement_pct",
                "ecart_pct", "entree", "sortie", "brut_pct", "resultat_pct", "reel", "note",
                "taille", "prix_reel_entree", "prix_reel_sortie", "resultat_reel_pct", "resultat_eur",
                "explorateur", "habituel_pct", "jour_pct",   # contexte du trade, noté depuis le 13 décembre 2026
                "mieux_pct", "pire_pct", "mieux_min", "prevu_pct",   # parcours du trade et gain prévu (fast/apprendre.py)
                "foule_pct"]   # part des clients d'IG en position du même côté que le trade, notée depuis le 26 décembre 2026
KINDS = ("move", "breakout", "gap", "rank", "lead", "clock", "level")
# Un explorateur regarde le marché sous un angle : chaque idée appartient à l'un d'eux, et la revue les classe.
ANGLES = {"reaction": "Réaction", "patience": "Patience", "horloge": "Horloge", "liens": "Liens", "tri": "Tri", "niveaux": "Niveaux", "foule": "Foule"}
SESSIONS = (("nuit", 22, 8), ("matin", 8, 14), ("après-midi", 14, 18), ("soir", 18, 22))   # heure de Paris, pour la revue
CLOCK_GRACE_MINUTES = 5   # une idée d'horloge part dans les cinq minutes qui suivent son heure, une fois par jour
# Idées à niveaux (kind: level) : la règle et ses réglages sont ceux de fast/killzone.py, lus sur des bougies de 10 minutes.
LEVEL_STEP = 10           # minutes par bougie, comme le graphique de la vidéo
LEVEL_BARS = 480          # bougies gardées par marché : trois jours de cotation, plus les trois heures de chaque côté d'un niveau
LEVEL_DAYS = 6            # jours de bougies repris chez le courtier au départ : trois jours de cotation, week-end compris
LEVEL_GAP_MINUTES = 120   # marché fermé depuis plus longtemps : le trade sort au dernier cours vu, comme dans le rejeu
LEVEL_ISSUES = ["stop", "entrée", "partiel puis entrée", "objectif"]   # fins d'un trade à niveaux notées par step_out ; toute autre note : la durée
CLASS_NAMES = {"INDICES": "Indices", "CURRENCIES": "Devises", "COMMODITIES": "Matières premières",
               "CRYPTOCURRENCIES": "Crypto", "SHARES": "Actions", "WEEKEND": "Marchés du week-end"}


def load_config(path: Path = CONFIG) -> dict:
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    names = [idea["name"] for idea in cfg["ideas"]]
    if len(set(names)) != len(names):
        raise ValueError("Deux idées portent le même nom")
    for idea in cfg["ideas"]:
        idea.setdefault("angle", "reaction")
        if idea["kind"] not in KINDS or idea["side"] not in ("follow", "fade") or idea["angle"] not in ANGLES:
            raise ValueError(f"Idée mal décrite : {idea['name']}")
        if idea["kind"] == "lead" and not (idea.get("leader") and (idea.get("followers") or idea.get("follower_classes"))):
            raise ValueError(f"Idée de meneur sans meneur ou sans suiveurs : {idea['name']}")
        if idea["kind"] == "clock":
            clock_time.fromisoformat(idea["at"])
            if not idea.get("markets") and not idea.get("share"):
                raise ValueError(f"Idée d'horloge sans liste de marchés ni part de la foule : {idea['name']}")
        if idea["kind"] == "level" and not (idea.get("entry") in ("reprise", "sous") and idea.get("markets")):
            raise ValueError(f"Idée à niveaux sans entrée (reprise ou sous) ou sans liste de marchés : {idea['name']}")
        if idea.get("when") is not None and not (len(idea["when"]) == 2 and all(0 <= hour <= 24 for hour in idea["when"])):
            raise ValueError(f"Heures mal décrites : {idea['name']}")
    for key in ("max_spread_pct", "orders_max_spread_pct", "max_daily_loss_eur"):   # vide : pas de plafond
        if cfg.get(key) is None:
            cfg[key] = float("inf")
    relays = sorted(clock_time.fromisoformat(text) for text in cfg.get("relays") or [])
    gaps = [((datetime.combine(date.min, b) - datetime.combine(date.min, a)).total_seconds() / 60) % 1440 or 1440
            for a, b in zip(relays, relays[1:] + relays[:1])]
    if not relays or max(gaps) + RELAY_MARGIN_MINUTES > MAX_RUN_MINUTES:
        raise ValueError(f"Relais mal réglés : deux relais de suite doivent être à moins de {MAX_RUN_MINUTES - RELAY_MARGIN_MINUTES} minutes")
    return cfg


def next_relay(now: datetime, cfg: dict) -> datetime:
    """Le prochain relais, heure de Paris. L'explorateur tourne sans arrêt, mais un job dure six heures au plus :
    chaque passage s'arrête à un relais et le suivant reprend. Lancé juste avant un relais, il va jusqu'au suivant."""
    local = now.astimezone(PARIS)
    for ahead in (0, 1, 2):
        for text in sorted(cfg["relays"]):
            moment = datetime.combine(local.date() + timedelta(days=ahead), clock_time.fromisoformat(text), PARIS)
            if moment - local > timedelta(minutes=RELAY_MARGIN_MINUTES):
                return moment
    raise ValueError("aucun relais")


def tier(spread_pct: float, cfg: dict) -> str:
    """« cher » : marché dont l'écart achat-vente dépasse le seuil de la revue au moment du trade.
    Les marchés chers ont leur propre sélection et leur propre bilan : ils ne se mélangent pas aux autres."""
    split = cfg["review"].get("cost_split_pct")
    return "cher" if split is not None and float(spread_pct) > split else "courant"


def score_key(idea: str, kind: str, cost: str) -> str:
    """Nom d'une case du bilan dans scores.json."""
    return f"{idea}|{kind}" + ("|cher" if cost == "cher" else "")


def _number(row: dict, key: str) -> float | None:
    try:
        return float(row[key])
    except (KeyError, TypeError, ValueError):
        return None


def quote(row: dict) -> dict | None:
    """Cotation utilisable d'une ligne de marché, ou None si elle est incomplète ou figée (achat = vente : rien ne se
    traite à ce prix). Le 14 décembre 2026, 52 marchés cotés ainsi pendant quatre minutes ont déclenché 246 faux trades."""
    bid, offer = _number(row, "bid"), _number(row, "offer")
    if not row.get("epic") or bid is None or offer is None or not 0 < bid < offer:
        return None
    mid = (bid + offer) / 2
    return {"epic": row["epic"], "kind": row.get("instrumentType") or "", "bid": bid, "offer": offer, "mid": mid,
            "spread": (offer - bid) / mid, "open": row.get("marketStatus") == "TRADEABLE",
            "change": _number(row, "percentageChange") or 0.0, "high": _number(row, "high"), "low": _number(row, "low")}


class Tape:
    """Mémoire des cours. Pour chaque marché : les mesures récentes, le mouvement
    habituel par fenêtre, les records du jour et l'état ouvert ou fermé."""

    def __init__(self, windows, warmup: int = 30, memory: int = 200):
        self.windows = sorted(set(windows))
        self.warmup, self.memory = warmup, memory
        self.keep = (max(self.windows, default=5) + 3) * 60
        self.series: dict[str, deque] = {}                   # marché -> (heure en secondes depuis 1970, cours)
        self.usual: dict[str, dict[int, list[float]]] = {}   # marché -> fenêtre -> [mesures, variance]
        self.extremes: dict[str, dict] = {}
        self.was_open: dict[str, bool] = {}
        self.last: dict[str, dict] = {}                      # dernière cotation vue marché ouvert
        self.ref: dict[str, float] = {}                      # dernier cours admis, marché ouvert ou non
        self.doubt: dict[str, tuple[float, int]] = {}        # cours hors norme en attente : (cours, lectures de suite)
        self.ranked: dict[str, int] = {}                     # idée de classement -> dernière période relevée
        self.bars: dict[str, dict[int, list[float]]] = {}    # marché d'une idée à niveaux -> début de bougie (minutes) -> [ouverture, haut, bas, clôture, écart]
        self.crowd: dict[str, float] = {}                    # marché -> % des clients du courtier acheteurs, à la dernière lecture (vide : pas lue)

    @staticmethod
    def _past(series, stamp: float, minutes: int) -> float | None:
        """Le cours d'il y a `minutes` minutes : la mesure la plus proche de cet instant, à 45 secondes près."""
        target = stamp - minutes * 60
        i = bisect_left(series, (target,))
        seen = series[i] if i < len(series) else (math.inf, None)
        if i and target - series[i - 1][0] < seen[0] - target:
            seen = series[i - 1]
        return seen[1] if abs(seen[0] - target) <= NEAR_SECONDS else None

    def _extreme(self, q: dict, now: datetime):
        """Record du jour franchi : (sens, âge du record en minutes, dépassement). Sinon None."""
        mid, ext, day = q["mid"], self.extremes.get(q["epic"]), now.astimezone(PARIS).toordinal()
        now = now.astimezone(UTC)   # deux heures de Paris se soustraient sans voir le changement d'heure
        if ext is None or ext.get("day", day) != day:   # premier cours du marché, ou nouveau jour : les records repartent
            self.extremes[q["epic"]] = {"hi": max(mid, q["high"] or mid), "lo": min(mid, q["low"] or mid), "hi_at": now, "lo_at": now, "day": day}
            return None
        if mid > ext["hi"]:
            broke = (1, (now - ext["hi_at"]).total_seconds() / 60, mid / ext["hi"] - 1)
            ext["hi"], ext["hi_at"] = mid, now
            return broke
        if mid < ext["lo"]:
            broke = (-1, (now - ext["lo_at"]).total_seconds() / 60, 1 - mid / ext["lo"])
            ext["lo"], ext["lo_at"] = mid, now
            return broke
        return None

    def sane(self, q: dict) -> bool:
        """Faux quand le cours est sans rapport avec le précédent, ou avec les extrêmes du jour à la première
        lecture : une ligne fausse du flux ne doit ni déclencher ni solder un trade (le 10 décembre 2026, une
        action cotée 1,81 pendant une lecture, puis 114). Un vrai saut finit par être admis : le même cours
        hors norme vu trois lectures de suite devient la référence."""
        epic, mid = q["epic"], q["mid"]
        ref = self.ref.get(epic)
        if ref is None:
            low, high = q.get("low"), q.get("high")
            plausible = not (low and high) or low / JUMP <= mid <= high * JUMP
        else:
            plausible = ref / JUMP <= mid <= ref * JUMP
        if not plausible:
            seen, count = self.doubt.get(epic, (mid, 0))
            count = count + 1 if seen / 1.05 <= mid <= seen * 1.05 else 1
            if count < JUMP_READINGS:
                self.doubt[epic] = (mid, count)
                return False
            self.series.pop(epic, None)      # saut admis : aucun mouvement ne se mesure à travers lui
            self.extremes.pop(epic, None)
        self.ref[epic] = mid
        self.doubt.pop(epic, None)
        return True

    def add(self, q: dict, now: datetime) -> dict:
        """Ajoute une mesure et rend ce qu'elle montre : mouvements par fenêtre
        (rendement, nombre de fois le mouvement habituel), record franchi, réouverture.
        Un mouvement est jugé avec l'habituel d'avant cette mesure."""
        epic, stamp = q["epic"], now.timestamp()
        known, was_open = epic in self.was_open, self.was_open.get(epic, False)
        self.was_open[epic] = q["open"]
        seen = {"moves": {}, "broke": None, "reopened": False}
        if not q["open"]:
            self.series.pop(epic, None)      # un mouvement ne se mesure pas à travers une fermeture
            self.extremes.pop(epic, None)
            return seen
        seen["reopened"] = known and not was_open
        self.last[epic] = q
        series = self.series.setdefault(epic, deque())
        usual = self.usual.setdefault(epic, {})
        for window in self.windows:
            past = self._past(series, stamp, window)
            if past is None:
                continue
            ret = q["mid"] / past - 1
            count, var = usual.get(window, (0, 0.0))
            judged = count >= self.warmup and var > 0
            seen["moves"][window] = (ret, ret / math.sqrt(var) if judged else None)
            square = min(ret * ret, 25 * var) if judged else ret * ret   # un saut ne devient pas l'habitude d'un coup
            usual[window] = [count + 1, var + max(1 / self.memory, 1 / (count + 1)) * (square - var)]
        series.append((stamp, q["mid"]))
        while stamp - series[0][0] > self.keep:
            series.popleft()
        seen["broke"] = self._extreme(q, now)
        return seen

    def candle(self, q: dict, now: datetime) -> None:
        """Range la cotation dans la bougie de 10 minutes en cours du marché (cours milieu, écart en prix)."""
        bars, mid = self.bars.setdefault(q["epic"], {}), q["mid"]
        bar = bars.setdefault(bar_start(now), [mid, mid, mid, mid, 0.0])
        bar[1:] = [max(bar[1], mid), min(bar[2], mid), mid, q["offer"] - q["bid"]]
        while len(bars) > LEVEL_BARS:
            del bars[next(iter(bars))]

    def keep_recent(self, folder: Path, now: datetime) -> None:
        """Garde dans un fichier ce que le passage suivant ne peut pas deviner : les cours des dernières heures, les
        records du jour, quels marchés étaient ouverts, le dernier cours vu, les relevés déjà faits. Sans cela, chaque
        relais repart à l'aveugle : pas de mouvement sur une heure avant une heure, pas de record franchi avant deux
        heures, pas de réouverture vue si le marché était fermé au relais."""
        folder.mkdir(parents=True, exist_ok=True)
        data = {"at": now.timestamp(),
                "series": {epic: list(zip(*series)) for epic, series in self.series.items() if series},
                "extremes": {epic: [ext["hi"], ext["lo"], ext["hi_at"].timestamp(), ext["lo_at"].timestamp(), ext.get("day")]
                             for epic, ext in self.extremes.items()},
                "open": [epic for epic, is_open in self.was_open.items() if is_open],
                "closed": [epic for epic, is_open in self.was_open.items() if not is_open],
                "last": {epic: [q["bid"], q["offer"]] for epic, q in self.last.items()}, "ref": self.ref, "ranked": self.ranked, "bars": self.bars}
        with gzip.open(folder / "recent.json.gz", "wt", encoding="utf-8") as handle:
            json.dump(data, handle)

    def resume_recent(self, folder: Path, now: datetime) -> int:
        """Reprend les cours gardés par le passage précédent. Rend le nombre de marchés repris. Un fichier absent,
        illisible ou gardé depuis plus de vingt minutes est ignoré : le passage repart alors de zéro, comme avant."""
        try:
            with gzip.open(folder / "recent.json.gz", "rt", encoding="utf-8") as handle:
                data = json.load(handle)
            if not 0 <= now.timestamp() - float(data["at"]) <= TAPE_MAX_AGE_MINUTES * 60:
                return 0
            moment = lambda stamp: datetime.fromtimestamp(stamp, PARIS)
            series = {epic: deque(zip(map(float, stamps), map(float, mids))) for epic, (stamps, mids) in data["series"].items()}
            extremes = {epic: {"hi": hi, "lo": lo, "hi_at": moment(hi_at), "lo_at": moment(lo_at), "day": day}
                        for epic, (hi, lo, hi_at, lo_at, day) in data["extremes"].items()}
            was_open = {**{epic: True for epic in data["open"]}, **{epic: False for epic in data["closed"]}}
            last = {epic: {"epic": epic, "bid": bid, "offer": offer, "mid": (bid + offer) / 2} for epic, (bid, offer) in data["last"].items()}
            ref, ranked = {epic: float(mid) for epic, mid in data["ref"].items()}, {name: int(mark) for name, mark in data["ranked"].items()}
            bars = {epic: {int(start): list(map(float, bar)) for start, bar in kept.items()} for epic, kept in (data.get("bars") or {}).items()}
        except Exception:
            return 0
        self.series, self.extremes, self.was_open, self.last, self.ref, self.ranked, self.bars = series, extremes, was_open, last, ref, ranked, bars
        return len(series)

    def save(self, state_dir: Path) -> None:
        """Garde le mouvement habituel de chaque marché, pour que le passage suivant ne reparte pas de zéro."""
        state_dir.mkdir(parents=True, exist_ok=True)
        with (state_dir / "usuel.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["marche", *[f"{kind}{w}" for w in self.windows for kind in ("n", "pct")]])
            for epic in sorted(self.usual):
                cells = [self.usual[epic].get(w, (0, 0.0)) for w in self.windows]
                if max(count for count, _ in cells) < self.warmup:
                    continue
                writer.writerow([epic, *[value for count, var in cells
                                         for value in (min(int(count), self.memory), f"{math.sqrt(var) * 100:.4g}")]])

    def load(self, state_dir: Path) -> None:
        path = state_dir / "usuel.csv"
        if not path.exists():
            return
        with path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                try:
                    self.usual[row["marche"]] = {w: [int(row[f"n{w}"]), (float(row[f"pct{w}"]) / 100) ** 2]
                                                 for w in self.windows if row.get(f"n{w}") not in (None, "", "0")}
                except (KeyError, ValueError):
                    continue


def windows(cfg: dict) -> list[int]:
    """Les fenêtres à suivre, en minutes : celles des idées de mouvement et des idées de meneur."""
    return sorted({idea["window"] for idea in cfg["ideas"] if idea["kind"] in ("move", "lead")})


def bar_start(now: datetime) -> int:
    """Le début de la bougie de 10 minutes en cours, en minutes depuis 1970."""
    return int(now.timestamp() // 60) // LEVEL_STEP * LEVEL_STEP


def paris_hour(now: datetime) -> float:
    local = now.astimezone(PARIS)
    return local.hour + local.minute / 60


def fits(idea: dict, q: dict, hour: float | None = None) -> bool:
    """Vrai si l'idée s'applique à ce marché à cette heure. Une idée peut se limiter à des classes d'actifs
    (classes), à une liste de marchés (markets), à un écart achat-vente maximal (max_spread_pct, en %) et à une
    plage d'heures de Paris (when: [de, à], qui peut passer minuit)."""
    if idea.get("classes") and q["kind"] not in idea["classes"]:
        return False
    if idea.get("markets") and q["epic"] not in idea["markets"]:
        return False
    if idea.get("max_spread_pct") is not None and q["spread"] * 100 > idea["max_spread_pct"]:
        return False
    when = idea.get("when")
    if when and hour is not None:
        first, last = when
        return first <= hour < last if first < last else hour >= first or hour < last
    return True


def _signal(idea: dict, q: dict, direction: float, strength: float, move: float, usual: float | None = None) -> dict:
    """Un signal d'entrée. Il porte aussi le contexte noté avec le trade : l'explorateur de l'idée, le mouvement
    habituel du marché sur la fenêtre, la variation du jour. paper : l'idée reste sur le papier (orders: false)."""
    way = 1 if idea["side"] == "follow" else -1
    return {"idea": idea["name"], "epic": q["epic"], "kind": q["kind"], "direction": way * (1 if direction > 0 else -1),
            "strength": float(strength), "move": float(move), "hold": idea["hold"], "angle": idea.get("angle", "reaction"),
            "usual": usual, "day": q.get("change"), "paper": idea.get("orders") is False, "per_cycle": idea.get("per_cycle")}


def triggers(ideas: list[dict], q: dict, seen: dict, min_move_spreads: float, hour: float | None = None) -> list[dict]:
    """Les idées que cette mesure déclenche sur ce marché."""
    found = []
    floor = min_move_spreads * q["spread"]   # un mouvement plus petit ne paie pas l'écart
    for idea in ideas:
        if idea["kind"] == "move":
            ret, times = seen["moves"].get(idea["window"], (0.0, None))
            if times is not None and abs(times) >= idea["z"] and abs(ret) >= floor and fits(idea, q, hour):
                found.append(_signal(idea, q, ret, abs(times), ret, abs(ret / times)))
        elif idea["kind"] == "breakout" and seen["broke"]:
            direction, age, size = seen["broke"]
            if age >= idea["quiet"] and size >= q["spread"] and fits(idea, q, hour):
                found.append(_signal(idea, q, direction, size / q["spread"] if q["spread"] else size, direction * size))
        elif idea["kind"] == "gap" and seen["reopened"]:
            change = q["change"] / 100
            if abs(q["change"]) >= idea["min_pct"] and abs(change) >= floor and fits(idea, q, hour):
                found.append(_signal(idea, q, change, abs(q["change"]), change))
    return found


def leads(ideas: list[dict], quotes: dict, seens: dict, hour: float | None = None) -> list[dict]:
    """Idées de meneur : le meneur fait un mouvement inhabituel sur la fenêtre et le suiveur, lui, n'a pas encore
    bougé (moins de la moitié du seuil, sur la même fenêtre). « follow » prend le suiveur dans le sens du meneur,
    « fade » à l'inverse. Les suiveurs sont une liste de marchés (followers) ou des classes entières (follower_classes).
    Même règle que l'angle « liens » du banc d'essai (fast/lab.py)."""
    found = []
    for idea in ideas:
        if idea["kind"] != "lead":
            continue
        ret, times = (seens.get(idea["leader"]) or {"moves": {}})["moves"].get(idea["window"], (0.0, None))
        if times is None or abs(times) < idea["z"]:
            continue
        names = idea.get("followers") or [epic for epic, q in quotes.items() if q["kind"] in idea["follower_classes"]]
        for epic in names:
            q, seen = quotes.get(epic), seens.get(epic)
            if q is None or seen is None or not q["open"] or epic == idea["leader"]:
                continue
            own = seen["moves"].get(idea["window"], (0.0, None))[1]
            if own is not None and abs(own) < idea["z"] / 2 and fits(idea, q, hour):
                found.append(_signal(idea, q, ret, abs(times), ret, abs(ret / times)))
    return found


def clocks(ideas: list[dict], quotes: dict, tape: Tape, now: datetime) -> list[dict]:
    """Idées d'horloge : à heure fixe (heure de Paris), « follow » achète et « fade » vend les marchés de la liste,
    une fois par jour, dans les cinq minutes qui suivent l'heure. Un marché fermé à ce moment-là est sauté.
    Avec share, l'idée suit la foule : elle prend les marchés où au moins cette part des clients du courtier est du même
    côté, « follow » de leur côté et « fade » en face, les plus massés d'abord."""
    found = []
    local = now.astimezone(PARIS)
    for idea in ideas:
        if idea["kind"] != "clock":
            continue
        late = (local - datetime.combine(local.date(), clock_time.fromisoformat(idea["at"]), PARIS)).total_seconds() / 60
        if not 0 <= late < CLOCK_GRACE_MINUTES or tape.ranked.get(idea["name"]) == local.toordinal():
            continue
        picks = [(epic, 1, 0.0) for epic in idea.get("markets") or []] if not idea.get("share") else \
            [(epic, 1 if longs >= 50 else -1, max(longs, 100 - longs)) for epic, longs in tape.crowd.items() if max(longs, 100 - longs) >= idea["share"]]
        fired = [_signal(idea, quotes[epic], way, share, 0.0) for epic, way, share in picks
                 if epic in quotes and quotes[epic]["open"] and fits(idea, quotes[epic])]
        if fired:
            tape.ranked[idea["name"]] = local.toordinal()
            found += fired
    return found


def levels(ideas: list[dict], quotes: dict, tape: Tape) -> list[dict]:
    """Idées à niveaux : la méthode de la vidéo Kasper Trading, avec la règle et les réglages de fast/killzone.py.
    Sur les bougies de 10 minutes du marché, un creux est le plus bas des trois heures de chaque côté et compte trois
    jours ; l'entrée suit de deux heures au plus le passage du cours sous un creux intact, et l'achat se fait entre 4 h
    et 6 h, 10 h et 12 h ou 16 h et 18 h (heure de Paris). entry: reprise achète quand une bougie a reclôturé au-dessus du creux,
    stop un écart sous le plus bas ; entry: sous achète 0,15 % sous le creux, stop 0,30 % plus bas. L'objectif est le
    plus haut sommet intact, à deux fois le risque au moins. La vente au-dessus d'un sommet est le miroir.
    « fade » est la méthode. « follow » est son contraire : au même instant, le sens inverse, stop et objectif aux
    mêmes distances. Le signal porte son prix d'entrée, son stop et son objectif ; la sortie est dans step_out."""
    chosen = [idea for idea in ideas if idea["kind"] == "level"]
    if not chosen:
        return []
    from . import fvg, killzone   # importés ici : ces deux modules importent celui-ci
    found = []
    for epic in sorted({epic for idea in chosen for epic in idea["markets"]}):
        q, bars = quotes.get(epic), tape.bars.get(epic)
        if q is None or not q["open"] or not bars:
            continue
        frame = pd.DataFrame.from_dict(bars, orient="index", columns=["open", "high", "low", "close", "spread"])
        frame.index = pd.to_datetime(frame.index, unit="m", utc=True)
        m = fvg.prepare(frame, LEVEL_STEP)
        o, h, l, c, sp, last = (m[k] for k in ("open", "high", "low", "close", "spread", "last"))
        newest, width = len(c) - 1, q["offer"] - q["bid"]
        if m["stamps"][newest].tz_convert(PARIS).hour not in killzone.HOURS:
            continue   # hors des fenêtres horaires : c'est l'heure de l'achat qui compte
        for way, prices in ((1, (o, h, l, c)), (-1, (-o, -l, -h, -c))):   # la vente : les mêmes cours, signe inversé
            # Seules comptent les occasions dont l'entrée tombe dans la bougie en cours. De plusieurs ordres atteints
            # dans cette bougie, le plus haut est touché le premier : lui seul est pris, comme dans le rejeu.
            ready = sorted((s for s in killzone.setups(*prices, sp, last, LEVEL_STEP) if s["fill"] == newest), key=lambda s: -s["entree"])
            served = set()
            for s in ready:
                paid = way * (q["offer"] if way > 0 else q["bid"])   # le prix payé maintenant, dans le repère de l'occasion
                if s["at_open"]:
                    if abs(paid - s["entree"]) > width:
                        continue   # achat à l'ouverture de la bougie : plus tard dans la bougie, seulement si le cours n'a pas bougé
                    entry = paid
                elif paid <= s["entree"]:
                    # shortcut: une lecture par minute, un ordre touché puis quitté entre deux lectures est manqué ; lire les bougies du courtier si ces entrées manquées pèsent.
                    entry = s["entree"]   # ordre posé d'avance : servi à son prix dès que le cours y est
                else:
                    continue
                risk, reach = entry - s["stop"], s["sommet"] - entry
                if not (risk > 0 and risk >= killzone.MIN_RISK * width and reach >= killzone.MIN_REWARD * risk):   # aussi faux sans sommet
                    continue
                for idea in chosen:
                    if idea["entry"] != s["mode"] or idea["name"] in served or epic not in idea["markets"] or not fits(idea, q):
                        continue
                    served.add(idea["name"])
                    sig = _signal(idea, q, -way, reach / risk, risk / abs(entry))
                    price = way * entry - (way * width if idea["side"] == "follow" else 0.0)   # le contraire entre de l'autre côté de l'écart
                    sig.update(price=price, stop=price - sig["direction"] * risk, target=price + sig["direction"] * reach, paper=True)
                    found.append(sig)
    return found


def step_out(trade: dict, q: dict) -> tuple[dict, str] | None:
    """La sortie d'un trade à niveaux, lue sur la cotation de la minute : le stop d'abord, puis les paliers (à +1 fois
    le risque le stop passe au prix d'entrée, à +2 fois les deux tiers sont vendus), puis l'objectif. Rend le prix
    de sortie, sous la forme d'une cotation, et l'issue ; None si le trade continue. Réglages de fast/killzone.py."""
    from . import killzone
    way, entry, risk = trade["direction"], trade["entree"], trade["risque"]
    seen = q["bid"] if way > 0 else q["offer"]   # le prix auquel la position se solderait
    at = lambda price: {"bid": price, "offer": price, "mid": price + q["mid"] - seen}
    if way * (seen - trade["stop"]) <= 0:
        # shortcut: sorti au niveau du stop même si le cours a sauté par-dessus, comme un stop garanti ; à revoir avec le prix servi si ces idées passent en ordres réels.
        return at(trade["stop"]), "partiel puis entrée" if trade.get("vendu") else "entrée" if trade["stop"] == entry else "stop"
    gain = way * (seen - entry) / risk
    if gain >= killzone.PARTIAL_AT and not trade.get("vendu"):
        trade["vendu"] = [killzone.PARTIAL, entry + way * killzone.PARTIAL_AT * risk]   # part vendue, à quel prix
    if way * (seen - trade["objectif"]) >= 0:
        return at(trade["objectif"]), "objectif"
    if gain >= killzone.BREAKEVEN:
        trade["stop"] = entry   # ne joue qu'à la lecture suivante
    return None


def rankings(ideas: list[dict], quotes: dict, tape: Tape, now: datetime, cfg: dict) -> list[dict]:
    """Idées de classement : à chaque période (toutes les heures par exemple), dans chaque classe
    d'actifs, les plus fortes hausses et les plus fortes baisses du jour. « follow » achète les
    hausses et vend les baisses, « fade » fait l'inverse. Les marchés chers ont leur classement à
    part. Le premier relevé d'un passage ne compte pas : il tomberait à une heure quelconque."""
    found = []
    for idea in ideas:
        if idea["kind"] != "rank":
            continue
        period = int(now.timestamp() // 60) // idea["every"]
        before = tape.ranked.get(idea["name"])
        tape.ranked[idea["name"]] = period
        if before is None or before == period:
            continue
        by_class: dict[tuple, list] = {}
        for q in quotes.values():
            move = q["change"] / 100
            if q["open"] and q["spread"] * 100 <= cfg["max_spread_pct"] and abs(q["change"]) >= idea["min_pct"] \
                    and abs(move) >= cfg["min_move_spreads"] * q["spread"] and fits(idea, q, paris_hour(now) if idea.get("when") else None):
                by_class.setdefault((q["kind"], tier(q["spread"] * 100, cfg)), []).append(q)
        for rows in by_class.values():
            rows.sort(key=lambda q: q["change"])
            for q in [r for r in rows[-idea["top"]:] if r["change"] > 0] + [r for r in rows[:idea["top"]] if r["change"] < 0]:
                found.append(_signal(idea, q, q["change"], abs(q["change"]), q["change"] / 100))
    return found


def _utc(moment: datetime) -> str:
    return f"{moment.astimezone(UTC):%Y-%m-%d %H:%M:%S}"


def open_trade(sig: dict, q: dict, now: datetime) -> dict:
    """Trade noté au prix coté : un achat paie le prix vendeur, une vente reçoit le prix acheteur."""
    trade = {"idee": sig["idea"], "marche": q["epic"], "classe": q["kind"], "direction": sig["direction"],
             "ouverture": now.isoformat(), "sortie_prevue": (now.astimezone(UTC) + timedelta(minutes=sig["hold"])).astimezone(PARIS).isoformat(),
             "entree": q["offer"] if sig["direction"] > 0 else q["bid"], "milieu": q["mid"],
             "force": round(sig["strength"], 2), "mouvement_pct": round(sig["move"] * 100, 4),
             "ecart_pct": round(q["spread"] * 100, 4), "reel": False, "explorateur": sig.get("angle", "reaction"),
             "habituel_pct": round(sig["usual"] * 100, 4) if sig.get("usual") else "",
             "jour_pct": round(sig["day"], 3) if sig.get("day") is not None else "", "mieux_pct": 0.0, "pire_pct": 0.0, "mieux_min": 0}
    if sig.get("paper"):
        trade["papier"] = True   # idée gardée sur le papier : jamais d'ordre réel
    if sig.get("stop") is not None:   # idée à niveaux : entrée à son prix, stop et objectif suivis à chaque lecture (step_out)
        trade.update(entree=sig["price"], milieu=sig["price"] - sig["direction"] * (q["offer"] - q["bid"]) / 2,
                     stop=sig["stop"], objectif=sig["target"], risque=abs(sig["price"] - sig["stop"]))
    return trade


def follow(trade: dict, q: dict, now: datetime) -> None:
    """Retient le meilleur et le pire moment d'un trade en cours, avant frais, et la minute du meilleur."""
    gain = round(trade["direction"] * (q["mid"] / trade["milieu"] - 1) * 100, 4)
    if gain > trade["mieux_pct"]:
        trade["mieux_pct"], trade["mieux_min"] = gain, round((now - datetime.fromisoformat(trade["ouverture"])).total_seconds() / 60)
    elif gain < trade["pire_pct"]:
        trade["pire_pct"] = gain


def note_crowd(state_dir: Path, tape: Tape, now: datetime) -> None:
    """Garde la lecture de la foule avec le cours de la même minute, une ligne par marché ouvert, un fichier par jour.
    IG ne donne pas l'historique de cette part : sans ce relevé, aucune idée sur la foule ne pourrait être rejouée plus tard."""
    stamp = now.astimezone(UTC)
    path = state_dir / f"foule-{stamp:%Y-%m-%d}.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    fresh = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as handle:
        out = csv.writer(handle)
        if fresh:
            out.writerow(["heure_utc", "marche", "acheteurs_pct", "achat", "vente"])
        out.writerows([f"{stamp:%H:%M}", epic, longs, tape.last[epic]["bid"], tape.last[epic]["offer"]]
                      for epic, longs in tape.crowd.items() if tape.was_open.get(epic) and epic in tape.last)


def _append(path: Path, row: dict) -> None:
    """Ajoute une ligne au journal. Un journal commencé avec moins de colonnes est réécrit avec les nouvelles."""
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    if path.exists():
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames != TRADE_FIELDS:
                rows = list(reader)
    if rows or not path.exists():
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=TRADE_FIELDS, restval="", extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
    with path.open("a", newline="", encoding="utf-8") as handle:
        csv.DictWriter(handle, fieldnames=TRADE_FIELDS, restval="").writerow(row)


def close_trade(trade: dict, q: dict, now: datetime, state_dir: Path | list, note: str = "", real: dict | None = None) -> dict:
    """Ferme un trade au prix coté et l'écrit dans le journal du jour de son ouverture.
    real : ce que l'ordre réel a donné, quand le trade en avait un."""
    way = trade["direction"]
    leave, mid = q["bid"] if way > 0 else q["offer"], q["mid"]
    if trade.get("vendu"):   # sortie par paliers : la part déjà vendue compte à son prix de vente
        part, price = trade["vendu"]
        leave, mid = leave + part * (price - leave), mid + part * (price - leave)
    net = leave / trade["entree"] - 1 if way > 0 else 1 - leave / trade["entree"]
    opened = datetime.fromisoformat(trade["ouverture"])
    row = {"ouverture_utc": _utc(opened), "fermeture_utc": _utc(now), "marche": trade["marche"], "classe": trade["classe"],
           "idee": trade["idee"], "sens": "achat" if way > 0 else "vente", "force": trade["force"],
           "mouvement_pct": trade["mouvement_pct"], "ecart_pct": trade["ecart_pct"], "entree": trade["entree"], "sortie": leave,
           "brut_pct": round(way * (mid / trade["milieu"] - 1) * 100, 4), "resultat_pct": round(net * 100, 4),
           "reel": int(bool(trade.get("reel"))), "note": note, "explorateur": trade.get("explorateur", ""),
           **{name: trade.get(name, "") for name in ("habituel_pct", "jour_pct", "mieux_pct", "pire_pct", "mieux_min", "prevu_pct", "foule_pct")}}
    if trade.get("reel"):
        row.update(taille=trade["taille"], prix_reel_entree=trade["prix_reel"])
        if real and real.get("level") is not None:
            gain = way * (real["level"] - trade["prix_reel"])
            row.update(prix_reel_sortie=real["level"], resultat_reel_pct=round(gain / trade["prix_reel"] * 100, 4),
                       resultat_eur=round(gain * trade["taille"] / trade["fx"], 4))
    if isinstance(state_dir, list):   # rejeu sur l'historique : les trades restent en mémoire
        state_dir.append(row)
    else:
        _append(state_dir / f"trades-{opened.astimezone(UTC):%Y-%m-%d}.csv", row)
    return row


def load_book(state_dir: Path) -> dict:
    return {(t["idee"], t["marche"]): t for t in read_json(state_dir / "ouverts.json")}


def save_book(state_dir: Path, book: dict) -> None:
    write_json(state_dir / "ouverts.json", list(book.values()))


# --- Ordres réels sur le compte démo de l'explorateur ------------------------------

def closed_within(kind: str | None, now: datetime, minutes: float) -> bool:
    """Vrai si le marché est fermé pour le week-end, ou le sera avant la sortie. IG ne donne pas les horaires de ses marchés
    (openingHours vide), et une position réelle ne sort que marché ouvert. Les cryptos ne cotent pas du vendredi 23 h au
    samedi 9 h, heure de Paris (page des cryptos d'IG France, lue le 26 décembre 2026) ; le reste, du vendredi 22 h au lundi.
    shortcut: jours fériés et coupures de nuit ignorés, la position attend alors la réouverture sous son stop garanti ; apprendre les horaires de chaque marché si ça arrive souvent."""
    local = now.astimezone(PARIS)
    monday = datetime.combine(local.date() - timedelta(days=local.weekday()), clock_time(0), PARIS)
    crypto = kind == "CRYPTOCURRENCIES"
    shut, back = monday + timedelta(days=4, hours=23 if crypto else 22), monday + timedelta(days=5, hours=9) if crypto else monday + timedelta(days=7)
    return local < back and local + timedelta(minutes=minutes) > shut


def place(client, cfg: dict, trade: dict, q: dict, now: datetime, known: dict) -> str:
    """Passe l'ordre réel d'un trade déjà noté, avec un stop garanti. Rend la raison du refus, ou une chaîne vide quand
    l'ordre est passé. known : règles des marchés déjà lues pendant ce passage, pour une lecture par marché et pas par ordre
    (le compte n'a que 30 lectures par minute, partagées avec les bots à règles)."""
    epic, way = trade["marche"], trade["direction"]
    details = known.get(epic) or known.setdefault(epic, client.market(epic))
    instrument, dealing = details.get("instrument") or {}, details.get("dealingRules") or {}
    if not instrument.get("controlledRiskAllowed"):
        return "pas de stop garanti sur ce marché"
    hold = (datetime.fromisoformat(trade["sortie_prevue"]) - datetime.fromisoformat(trade["ouverture"])).total_seconds() / 60
    if closed_within(trade.get("classe"), now, hold + GRACE_MINUTES):
        return "le marché ferme pour le week-end avant la sortie"
    floor = dealing.get("minControlledRiskStopDistance") or {}
    floor_pct = float(floor.get("value") or 0.0)
    if floor.get("unit") != "PERCENTAGE":   # en points : ramenés en prix par les points par unité de prix, puis en % du cours
        floor_pct = floor_pct / float((details.get("snapshot") or {}).get("scalingFactor") or 1) / q["mid"] * 100
    stop_pct = max(cfg["stop_pct"], floor_pct * 1.1)
    if stop_pct > cfg["max_stop_pct"]:
        return f"stop garanti minimal de {floor_pct:g} %"
    # Unités de la devise du marché pour un euro, telles qu'IG les donne avec le marché.
    fx = next((c.get("baseExchangeRate") for c in instrument.get("currencies") or [] if c.get("code") == instrument.get("currency")), None)
    if not fx:
        return "devise sans taux de change"
    size = demo.position_size({"stake_eur": cfg["position_eur"], "leverage": 1.0}, details, q["mid"], fx)
    if size * q["mid"] / fx > cfg["max_notional_eur"]:
        return "taille minimale trop grosse"
    before = {p["position"]["dealId"] for p in client.positions()}
    try:
        confirm = client.open_position(epic, "BUY" if way > 0 else "SELL", size, stop_distance=q["mid"] * stop_pct / 100, guaranteed_stop=True)
    except Exception as exc:   # réponse perdue en route : l'ordre est peut-être passé, seul le compte le dit
        confirm = {"dealStatus": f"{type(exc).__name__} {exc}"}
    # shortcut: au-delà d'une minute de coupure la position passée reste inconnue, son stop garanti la couvre ; la noter avant l'envoi (demo.sync) si ça arrive.
    for wait in (5, 15, 40, 0):
        try:
            held = client.positions()
            break
        except Exception:
            if not wait:
                raise
            time.sleep(wait)
    opened = [p for p in held if p["market"]["epic"] == epic and p["position"]["dealId"] not in before]
    if not opened:   # la confirmation peut manquer (INCONNU) alors que la position est là : c'est le compte qui fait foi
        known.pop(epic, None)   # règles peut-être changées (distance minimale du stop) : relues au prochain ordre sur ce marché
        return f"ordre refusé : {confirm.get('rejectReason', confirm.get('dealStatus', ''))}"
    position = opened[0]["position"]
    level = float(position["level"])
    trade.update(reel=True, deal=position["dealId"], taille=float(position["size"]), prix_reel=level, fx=float(fx),
                 stop_reel=float(position.get("stopLevel") or level * (1 - way * stop_pct / 100)))
    return ""


def settle(client, trade: dict, mark=None) -> dict | None:
    """Ferme la position réelle d'un trade. None : fermeture refusée, à retenter à la lecture suivante.
    mark : enregistre le carnet, juste avant la demande de fermeture.
    Position disparue : un stop garanti est servi à son niveau exact, le trade est donc compté à ce niveau,
    pour que la perte entre dans le total du jour. Si elle a été fermée à la main, ce chiffre est faux."""
    try:
        if trade["deal"] not in {p["position"]["dealId"] for p in client.positions()}:
            if trade.get("stop_reel") is None or trade.get("fermeture_demandee"):   # fermeture déjà demandée : c'est elle qui est passée, pas le stop
                return {"note": "position disparue : stop touché ou fermée à la main"}
            return {"note": "position disparue : comptée au niveau du stop garanti", "level": float(trade["stop_reel"])}
        trade["fermeture_demandee"] = True
        if mark is not None:   # sur le disque avant la demande : un passage tué pendant elle (annulation, panne) laisse la marque dans le carnet
            mark()
        confirm = client.close_position(trade["deal"])
    except Exception as exc:
        print(f"fermeture ratée {trade['marche']} : {type(exc).__name__} {exc}")
        return None
    if confirm.get("dealStatus") != "ACCEPTED":
        trade.pop("fermeture_demandee", None)   # refus net : la position est toujours là, si elle disparaît ensuite ce sera bien le stop
        print(f"fermeture refusée {trade['marche']} : {confirm.get('rejectReason', confirm.get('dealStatus', ''))}")
        return None
    if confirm.get("level") is None:   # fermée, prix non rendu : à la lecture suivante elle passerait pour un stop touché
        return {"note": "position fermée, prix servi inconnu"}
    return {"level": float(confirm["level"])}


def load_desk(state_dir: Path) -> dict:
    return read_json(state_dir / "ordres.json", {"jour": None, "ordres": 0, "resultat_eur": 0.0})


def save_desk(state_dir: Path, tally: dict) -> None:
    write_json(state_dir / "ordres.json", tally)


def load_scores(state_dir: Path) -> dict:
    return read_json(state_dir / "scores.json")


def rule_minute(now: datetime) -> bool:
    """Vrai dans les minutes laissées aux bots à règles sur un compte partagé : celle d'avant et les deux d'après chaque
    demi-heure. Ils lisent alors une vingtaine de fois le compte, limité à 30 lectures par minute pour tous les bots. La
    minute d'avant compte aussi : un ordre décidé à xx h 29 min 50 s part vingt secondes plus tard."""
    return (now.minute + 1) % 30 < 3


def orders_over(cfg: dict, now: datetime) -> bool:
    """Vrai quand la date de fin des ordres (orders_until, heure de Paris) est passée."""
    until = cfg.get("orders_until")   # str : YAML rend une date quand elle porte des secondes
    return bool(until) and now >= datetime.fromisoformat(str(until)).replace(tzinfo=PARIS)


def send_orders(cfg: dict, desk: dict, book: dict, fresh: list[dict], quotes: dict, now: datetime) -> int:
    """Choisit, parmi les trades notés à cette lecture, ceux qui partent aussi en ordres réels.
    Une position par marché, d'abord les trades dont le gain prévu dépasse le plus l'écart (sans leçons : les idées au
    meilleur bilan), jamais une idée « à couper », jamais une idée gardée sur le papier (orders: false dans sa
    description), jamais un marché dont l'écart achat-vente dépasse orders_max_spread_pct : celui-là reste noté sur le papier."""
    tally, scores = desk["tally"], desk["scores"]
    if tally["ordres"] >= cfg["max_orders_per_day"] or tally["resultat_eur"] <= -cfg["max_daily_loss_eur"]:
        return 0
    skip = desk.get("skip") or ()   # compte partagé avec les bots à règles : leurs marchés, jamais touchés
    if orders_over(cfg, now) or (skip and rule_minute(now)):
        return 0

    cell = lambda trade: scores.get(score_key(trade["idee"], trade["classe"], tier(trade["ecart_pct"], cfg))) or {}

    def rank(trade):
        if "prevu_pct" in trade:   # d'abord les trades dont le gain prévu dépasse le plus l'écart
            return (trade["ecart_pct"] - trade["prevu_pct"], desk["rng"].random())
        score = cell(trade)
        proven = (score.get("groupes") or 0) >= 5 and score.get("t") is not None
        return (-(score["t"] if proven else 0.0), desk["rng"].random())

    sent = 0
    for trade in sorted(fresh, key=rank):
        live = [t for t in book.values() if t.get("reel")]
        if sent >= cfg["orders_per_cycle"] or len(live) >= cfg["max_positions"] or tally["ordres"] >= cfg["max_orders_per_day"]:
            break
        # Écart nul : cotation figée (achat = vente). Le 14 déc. 2026, huit ordres pris ainsi ont été servis à 5 % du prix noté.
        if cell(trade).get("verdict") == "à couper" or not 0 < trade["ecart_pct"] <= cfg["orders_max_spread_pct"] or trade.get("papier"):
            continue
        if trade["marche"] in skip or trade["classe"] in (cfg.get("paper_classes") or ()):
            continue
        if any(t["marche"] == trade["marche"] for t in live) or sum(t["classe"] == trade["classe"] for t in live) >= cfg["max_per_class"]:
            continue
        refused = desk.setdefault("refused", {})   # marché → heure du dernier refus : pas retenté avant REFUSAL_MINUTES
        if now - refused.get(trade["marche"], now - timedelta(days=1)) < timedelta(minutes=REFUSAL_MINUTES):
            continue
        if skip and not room(desk["client"], cfg, quiet=True):   # les bots à règles ont pu prendre leur marge depuis le départ du relais
            desk["closing_only"] = True
            break
        q, watch = quotes[trade["marche"]], desk.get("guard")   # watch : les protections (fast/guard.py), None quand elles sont coupées
        try:
            refusal = watch.entry({"epic": trade["marche"], "direction": trade["direction"], "notional_eur": cfg["position_eur"],
                                   "spread_pct": q["spread"] * 100, "mid": q["mid"]}, now) if watch is not None else ""
            refusal = f"protections : {refusal}" if refusal else place(desk["client"], cfg, trade, q, now, desk["rules"])
        except Exception as exc:
            refusal = f"ordre refusé : {type(exc).__name__} {exc}"
        if refusal:
            print(f"{now:%H:%M} pas d'ordre {trade['idee']} {trade['marche']} : {refusal}")
            refused[trade["marche"]] = now
            if refusal.startswith("ordre refusé"):   # le courtier a été sollicité (cinq lectures) : c'est l'essai de cette minute
                break
            continue
        if watch is not None:
            watch.filled(trade["marche"], trade["direction"], trade["entree"], trade["prix_reel"], now)
        sent += 1
        tally["ordres"] += 1
        print(f"{now:%H:%M} ordre {trade['idee']} {trade['marche']} {'achat' if trade['direction'] > 0 else 'vente'} : taille {trade['taille']}"
              f" servie à {trade['prix_reel']} (noté {trade['entree']})")
    return sent


def cycle(cfg: dict, tape: Tape, book: dict, rows: list[dict], now: datetime, state_dir: Path, final: bool = False,
          desk: dict | None = None, say=print, lessons=None) -> dict:
    """Une lecture de tous les marchés : sorties dues, puis entrées des idées déclenchées.
    lessons : ce que les trades passés ont appris (fast/apprendre.py), pour noter le gain prévu de chaque entrée.
    desk : de quoi passer des ordres réels (client, bilans, compteurs). Sans lui, tout reste noté."""
    classes = set(cfg["classes"])
    followed = {epic for idea in cfg["ideas"] if idea["kind"] == "level" for epic in idea["markets"]}
    quotes, seens, candidates, hour = {}, {}, [], paris_hour(now)
    for row in rows:
        if row.get("instrumentType") not in classes:
            continue
        q = quote(row)
        if q is None or not tape.sane(q):
            continue
        quotes[q["epic"]] = q
        seen = seens[q["epic"]] = tape.add(q, now)
        if q["open"] and q["epic"] in followed:
            tape.candle(q, now)
        if q["open"] and q["spread"] * 100 <= cfg["max_spread_pct"]:
            candidates += triggers(cfg["ideas"], q, seen, cfg["min_move_spreads"], hour)
    candidates += rankings(cfg["ideas"], quotes, tape, now, cfg)
    candidates += [sig for sig in leads(cfg["ideas"], quotes, seens, hour) + clocks(cfg["ideas"], quotes, tape, now) + levels(cfg["ideas"], quotes, tape)
                   if quotes[sig["epic"]]["spread"] * 100 <= cfg["max_spread_pct"]]
    today = f"{now.astimezone(PARIS):%Y-%m-%d}"
    if desk is not None and desk["tally"].get("jour") != today:   # avant les sorties : leur résultat compte pour le jour où il tombe
        desk["tally"].update(jour=today, ordres=0, resultat_eur=0.0)
    if desk is not None and desk.get("guard") is not None:
        desk["guard"].watch(quotes, now)   # écart habituel et cours figés, pour les protections
    counts = {"marches": len(quotes), "ouverts": sum(q["open"] for q in quotes.values()), "sorties": 0, "entrees": 0, "ordres": 0}
    for key, trade in list(book.items()):
        due = datetime.fromisoformat(trade["sortie_prevue"])
        q, out = quotes.get(trade["marche"]), None
        live = q is not None and q["open"]
        if live and "mieux_pct" in trade:
            follow(trade, q, now)
        if "stop" in trade and not final:   # idée à niveaux : stop, paliers et objectif à chaque lecture
            if live:
                trade.pop("ferme_depuis", None)
                out = step_out(trade, q)
            elif now - datetime.fromisoformat(trade.setdefault("ferme_depuis", now.isoformat())) >= timedelta(minutes=LEVEL_GAP_MINUTES):
                due = min(due, now - timedelta(minutes=GRACE_MINUTES))   # longue coupure (week-end) : sortie au dernier cours vu
        if now < due and not final and out is None:
            continue
        late = "sortie en retard" if now > due + timedelta(minutes=2 * GRACE_MINUTES) else ""
        note, real = "fin de séance" if now < due else late, None
        if out is not None:
            q, note = out
        elif trade.get("reel"):
            if not live or desk is None:
                continue   # une position réelle ne se ferme que marché ouvert : elle attend, et le trade avec elle
            retry = trade.get("fermeture_apres")
            if retry and not final and now < datetime.fromisoformat(retry):
                continue   # fermeture refusée il y a peu : la redemander chaque minute userait le quota d'ordres
            if desk.get("skip") and rule_minute(now) and not final:
                continue   # une fermeture coûte six lectures du compte ou plus : elle attend trois minutes au plus, le trade avec elle, sous son stop garanti
            real = settle(desk["client"], trade, lambda: save_book(state_dir, book))
            if real is None:
                trade["fermeture_apres"] = (now.astimezone(UTC) + timedelta(minutes=CLOSE_RETRY_MINUTES)).isoformat()
                continue
            note = real.get("note", note)
        elif not live:
            if not final and now < due + timedelta(minutes=GRACE_MINUTES):
                continue
            q, note = tape.last.get(trade["marche"]), "marché fermé : dernier cours vu"
            if q is None:   # jamais vu ouvert dans ce passage : le trade sort à son prix d'entrée, écart payé
                half = trade["milieu"] * trade["ecart_pct"] / 200
                q, note = {"bid": trade["milieu"] - half, "offer": trade["milieu"] + half, "mid": trade["milieu"]}, "marché fermé : sans cours"
        row = close_trade(trade, q, now, state_dir, note, real)
        del book[key]
        if "stop" in trade:
            tape.ranked[f"{trade['idee']} {trade['marche']}"] = bar_start(now)   # la bougie de la sortie, pour l'entrée suivante
        counts["sorties"] += 1
        if desk is not None and row.get("resultat_eur") not in (None, ""):
            desk["tally"]["resultat_eur"] = round(desk["tally"]["resultat_eur"] + row["resultat_eur"], 4)
        served = f" | ordre réel : {row['resultat_reel_pct']:+.3f} %, {row['resultat_eur']:+.2f} €" if row.get("resultat_eur") not in (None, "") else ""
        say(f"{now:%H:%M} sortie {row['idee']} {row['marche']} {row['sens']} : {row['resultat_pct']:+.3f} %{served} {note}".rstrip())
    if not final:
        taken: dict[tuple, int] = {}
        fresh, bar = [], bar_start(now)
        for sig in sorted(candidates, key=lambda s: -s["strength"]):
            group = (sig["idea"], sig["kind"], tier(quotes[sig["epic"]]["spread"] * 100, cfg))
            if (sig["idea"], sig["epic"]) in book or taken.get(group, 0) >= (sig.get("per_cycle") or cfg["per_cycle"]):
                continue
            if tape.ranked.get(f"{sig['idea']} {sig['epic']}") == bar:
                continue   # idée à niveaux déjà sortie dans cette bougie : pas d'autre entrée avant la suivante, comme le rejeu
            taken[group] = taken.get(group, 0) + 1
            trade = open_trade(sig, quotes[sig["epic"]], now)
            if sig["epic"] in tape.crowd:   # contexte : la part des autres clients du courtier du même côté que ce trade
                trade["foule_pct"] = round(tape.crowd[sig["epic"]] if sig["direction"] > 0 else 100 - tape.crowd[sig["epic"]], 1)
            book[(sig["idea"], sig["epic"])] = trade
            fresh.append(trade)
            counts["entrees"] += 1
            say(f"{now:%H:%M} entrée {sig['idea']} {sig['epic']} {'achat' if sig['direction'] > 0 else 'vente'} à {trade['entree']}"
                f" | mouvement {trade['mouvement_pct']:+.3f} % | force {trade['force']} | écart {trade['ecart_pct']} %")
        if lessons is not None and fresh:
            lessons(fresh)
        if desk is not None and fresh and not desk.get("closing_only"):
            counts["ordres"] = send_orders(cfg, desk, book, fresh, quotes, now)
    if desk is not None:
        save_desk(state_dir, desk["tally"])
    return counts


def room(client, cfg: dict, quiet: bool = False) -> bool:
    """Vrai si les fonds disponibles du compte dépassent la réserve (reserve_eur). En dessous l'explorateur n'ouvre rien :
    la marge des bots à règles passe d'abord. Le solde n'est jamais affiché (journaux publics). quiet : ne rien dire quand tout va bien."""
    try:
        funds = client.funds()
    except Exception as exc:
        print(f"Fonds du compte illisibles ({type(exc).__name__}) : aucun ordre ouvert d'ici le prochain relais")
        return False
    enough = funds is not None and funds >= (cfg.get("reserve_eur") or 0)
    if not (enough and quiet):
        print(f"Fonds du compte {'au-dessus de' if enough else 'illisibles ou sous'} la réserve de {cfg.get('reserve_eur') or 0} € :",
              "ordres permis" if enough else "aucun ordre ouvert d'ici le prochain relais")
    return enough


def reserved(client, cfg: dict) -> set | None:
    """Les marchés où l'explorateur ne passe aucun ordre, ou None s'il n'a pas de compte où en passer.
    Deux cas permis : un compte propre à l'explorateur (account), où rien n'est réservé, ou le compte des bots à règles
    partagé (shared_account, chez IG où Ben n'a qu'un compte démo CFD). Partagé : jamais d'ordre sur un marché des bots à
    règles, qui reconnaissent leurs positions à leur marché ; l'explorateur ne ferme que les siennes, par leur numéro (deal)."""
    if cfg.get("account") and cfg["account"] != chosen_account() and getattr(client, "account", None) == cfg["account"]:
        return set()
    if not cfg.get("shared_account"):
        return None
    return demo.engine_epics() | set(cfg.get("orders_skip") or [])


def open_desk(client, cfg: dict, state_dir: Path, book: dict | None = None, rng=None) -> dict | None:
    """De quoi passer des ordres réels, ou None : ordres coupés, ou pas de compte où les passer.
    Ordres coupés mais positions réelles encore ouvertes : de quoi les fermer, sans en ouvrir d'autres."""
    pending = any(t.get("reel") for t in (book or {}).values())
    if not cfg.get("orders") and not pending:
        return None
    skip = reserved(client, cfg)
    if skip is None:
        print("Ordres réels refusés : l'explorateur n'a pas de compte où les passer. Les trades sont seulement notés.")
        if not pending or cfg.get("account"):
            return None
        # Partage retiré avec des positions encore ouvertes : elles sont sur le compte de la connexion, le seul, et se ferment à leur heure.
        print("Ses positions réelles encore ouvertes seront fermées à leur heure, sans en ouvrir d'autres.")
    # Protections (fast/guard.py, en observation) : elles jugent le compte entier, tous bots confondus, et chaque évaluation
    # coûte quatre lectures. Sur un compte partagé elles restent l'affaire des bots à règles.
    desk = {"client": client, "scores": load_scores(state_dir), "tally": load_desk(state_dir), "rng": rng or random.Random(), "rules": {}, "skip": skip or set(),
            "closing_only": skip is None or not cfg.get("orders"), "guard": None if skip or skip is None else protections.start(client, state_dir)}
    if skip:
        print("Compte partagé avec les bots à règles : aucun ordre de l'explorateur sur", ", ".join(sorted(skip)))
    if cfg.get("orders_until"):
        print("Ordres ouverts jusqu'au", cfg["orders_until"], "(heure de Paris), seulement notés ensuite")
    try:   # positions du compte que le journal ne connaît pas : comptées, jamais touchées
        known = {t.get("deal") for t in (book or {}).values()}
        strays = [p["market"]["epic"] for p in client.positions() if p["position"]["dealId"] not in known]
        if strays:
            print(f"Attention : {len(strays)} positions ouvertes sur le compte ne viennent pas du journal de l'explorateur (jamais touchées)")
        orphans = sorted(set(strays) - skip) if skip else []   # ni au journal, ni sur un marché des bots à règles : un ordre dont la réponse s'est perdue
        if orphans:
            print("À fermer à la main, personne ne les suit :", ", ".join(orphans))
    except Exception as exc:
        print(f"positions du compte illisibles : {type(exc).__name__} {exc}")
    if not desk["closing_only"] and not room(client, cfg):
        desk["closing_only"] = True
    return desk


def load_candles(client, cfg: dict, tape: Tape, now: datetime) -> None:
    """Reprend chez le courtier les bougies des marchés des idées à niveaux : sans elles, un passage ne connaît aucun
    creux ni sommet avant six heures. Des bougies de 5 minutes, regroupées par 10. Un marché illisible repart de zéro.
    Un marché dont les bougies viennent d'être reprises du relais précédent n'est pas relu : chez IG l'historique est
    compté (10 000 points par semaine, partagés avec le bot à règles)."""
    from . import fvg
    epics = sorted({epic for idea in cfg["ideas"] if idea["kind"] == "level" for epic in idea["markets"]})
    end = pd.Timestamp(now).tz_convert("UTC")
    for epic in epics:
        if tape.bars.get(epic):
            continue
        try:
            bars = fvg.resample(client.candles(epic, "MINUTE_5", end - pd.Timedelta(days=LEVEL_DAYS), end), LEVEL_STEP).tail(LEVEL_BARS)
            tape.bars[epic] = {int(stamp.timestamp() // 60): row for stamp, row in
                               zip(bars.index, bars[["open", "high", "low", "close", "spread"]].to_numpy().tolist())}
        except Exception as exc:
            print(f"Niveaux : bougies de {epic} illisibles ({type(exc).__name__})")
    if epics:
        print(f"Niveaux : {', '.join(f'{epic} {len(tape.bars.get(epic) or {})} bougies' for epic in epics)}")


def run_session(client, cfg: dict, state_dir: Path = STATE_DIR, until: datetime | None = None,
                clock=lambda: datetime.now(PARIS), sleep=time.sleep, rng=None, tape_dir: Path | None = None) -> None:
    """Un passage : lit tous les marchés chaque minute jusqu'au prochain relais (ou jusqu'à `until`), jour, nuit et
    week-end. Rien n'est fermé à la fin : les trades ouverts passent au passage suivant, qui les sort à leur heure.
    tape_dir : dossier où les cours récents sont repris au départ et gardés à l'arrêt (aucun si None)."""
    now = clock()
    # En UTC : deux heures de Paris se soustraient sans voir le changement d'heure (une nuit d'octobre dure une heure de plus).
    stop = min((until or next_relay(now, cfg)).astimezone(UTC), now.astimezone(UTC) + timedelta(minutes=MAX_RUN_MINUTES))
    tape = Tape(windows(cfg), cfg["warmup"], cfg["memory"])
    tape.load(state_dir)
    resumed = tape.resume_recent(tape_dir, now) if tape_dir is not None else 0
    load_candles(client, cfg, tape, now)
    book = load_book(state_dir)
    # Un trade papier dû depuis des heures : le bot était arrêté, son prix de sortie est perdu. Il fausserait la revue.
    stale = [key for key, t in book.items() if not t.get("reel") and now - datetime.fromisoformat(t["sortie_prevue"]) > timedelta(minutes=MAX_RUN_MINUTES)]
    for key in stale:
        del book[key]
    if stale:
        print(f"{len(stale)} trades papier laissés ouverts par un arrêt : abandonnés, sans prix de sortie")
    from . import apprendre
    model = apprendre.Lessons.load(state_dir / apprendre.LESSONS)
    lessons = (lambda fresh: apprendre.forecast(model, fresh, cfg)) if model else None
    desk = open_desk(client, cfg, state_dir, book, rng)
    print(f"Départ à {now:%H:%M}, relais à {stop.astimezone(PARIS):%H:%M} : {len(book)} trades ouverts repris, mouvement habituel connu pour {len(tape.usual)} marchés,"
          f" cours récents repris pour {resumed} marchés, ordres réels {'actifs' if desk and not desk['closing_only'] else 'coupés'}")
    beat, totals, reads, missed = clock(), {"sorties": 0, "entrees": 0, "ordres": 0}, 0, 0
    crowd, crowd_due, crowd_read = getattr(client, "crowd", None), now, False
    while (now := clock()) < stop:
        if crowd and now >= crowd_due and not rule_minute(now):   # pas dans les minutes des bots à règles, comme les ordres
            crowd_due = now + timedelta(minutes=CROWD_MINUTES)
            try:
                tape.crowd, crowd_read = crowd(), True
            except Exception as exc:   # sans lecture fraîche, pas de foule : ni contexte faux ni idée déclenchée sur une part périmée
                tape.crowd = {}
                print(f"{now:%H:%M} foule illisible : {type(exc).__name__} {exc}")
        try:
            counts = cycle(cfg, tape, book, client.all_markets(), now, state_dir, desk=desk, lessons=lessons)
            totals, reads = {k: totals[k] + counts[k] for k in totals}, reads + 1
            if crowd_read:      # après la lecture des cours : la part des clients et le cours de la même minute
                note_crowd(state_dir, tape, now)
                crowd_read = False
            if now >= beat:
                print(f"{now:%H:%M} | {counts['marches']} marchés lus, {counts['ouverts']} ouverts | trades en cours : {len(book)}"
                      f" dont {sum(bool(t.get('reel')) for t in book.values())} en ordres réels"
                      f" | depuis le départ : {totals['entrees']} entrées, {totals['sorties']} sorties, {totals['ordres']} ordres")
                beat = now + timedelta(minutes=15)
        except Exception as exc:   # une lecture ratée ne doit pas arrêter le passage
            missed += 1
            print(f"{clock():%H:%M:%S} erreur : {type(exc).__name__} {exc}")
        finally:                   # compte refusé (AccessRefused) ou passage annulé en pleine lecture : le journal est déjà écrit, le carnet doit suivre
            save_book(state_dir, book)
        sleep(max(1.0, cfg["cycle_seconds"] - (clock().astimezone(UTC) - now).total_seconds()))
    save_book(state_dir, book)
    tape.save(state_dir)
    if tape_dir is not None:
        try:
            tape.keep_recent(tape_dir, clock())
        except Exception as exc:   # ne doit jamais empêcher d'enregistrer le journal
            print(f"cours récents non gardés : {type(exc).__name__} {exc}")
    print(f"Arrêt à {clock():%H:%M} : {totals['entrees']} entrées, {totals['sorties']} sorties, {totals['ordres']} ordres réels,"
          f" {len(book)} trades laissés au passage suivant dont {sum(bool(t.get('reel')) for t in book.values())} en ordres réels")
    if missed and not reads:   # courtier illisible du début à la fin : le job doit finir en rouge, pas en vert
        raise SystemExit(f"Aucune lecture des marchés n'a réussi ({missed} ratées) : le passage n'a rien pu faire")


# --- Revue -------------------------------------------------------------------

def load_trades(state_dir: Path = STATE_DIR) -> pd.DataFrame:
    frames = [pd.read_csv(path) for path in sorted(state_dir.glob("trades-*.csv"))]
    if not frames:
        return pd.DataFrame(columns=TRADE_FIELDS)
    trades = pd.concat(frames, ignore_index=True).reindex(columns=TRADE_FIELDS)
    trades["ouverture_utc"] = pd.to_datetime(trades["ouverture_utc"], utc=True)
    return trades


def t_stat(values: pd.Series) -> float:
    """t d'une moyenne, NaN quand elle ne se juge pas (moins de deux valeurs, ou toutes égales)."""
    spread = values.std(ddof=1)
    return float(values.mean() / (spread / math.sqrt(len(values)))) if spread > 0 else float("nan")


def measure(trades: pd.DataFrame, review: dict, column: str = "resultat_pct", tries: pd.Series | None = None) -> dict:
    """Bilan d'un groupe de trades. Des trades ouverts dans le même quart d'heure
    se ressemblent (un même mouvement de marché en déclenche des dizaines) : ils
    comptent pour un seul essai dans le t. column : ce que le t juge, le résultat
    net (écart payé) ou le résultat brut (brut_pct, avant l'écart). tries : les
    essais, quand ce ne sont pas ces quarts d'heure."""
    if tries is None:
        tries = trades.groupby(trades["ouverture_utc"].dt.floor(f"{review['bucket_minutes']}min").array)[column].mean()
    t = t_stat(tries)
    if len(tries) < review["min_groups"] or t != t:
        verdict = "trop tôt"
    elif t <= review["cut_t"]:
        verdict = "à couper"
    elif t >= review["keep_t"]:
        verdict = "à confirmer"
    else:
        verdict = "rien de net"
    return {"trades": int(len(trades)), "groupes": int(len(tries)), "net_pct": float(trades["resultat_pct"].mean()),
            "brut_pct": float(trades["brut_pct"].mean()), "ecart_pct": float(trades["ecart_pct"].mean()),
            "gagnants": float((trades["resultat_pct"] > 0).mean()), "t": t, "verdict": verdict}


def halves(trades: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Les trades de la première et de la seconde moitié de la période."""
    opened = trades["ouverture_utc"]
    early = opened < opened.min() + (opened.max() - opened.min()) / 2
    return trades[early], trades[~early]


def session_of(hour: int) -> str:
    """Le moment de la journée d'une heure de Paris : nuit, matin, après-midi ou soir."""
    for name, first, last in SESSIONS:
        if first <= hour < last if first < last else hour >= first or hour < last:
            return name
    return SESSIONS[0][0]


def _bands(values: pd.Series, steps: tuple, names: list[str], right: bool = False) -> pd.Series:
    """Range chaque valeur dans sa tranche. Une valeur absente reste sans tranche."""
    return pd.cut(values, [-math.inf, *steps, math.inf], labels=names, right=right).astype(object)


def contexts(trades: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Le contexte de chaque trade, noté à son entrée : une colonne par question de CONTEXTS, vide quand la question
    ne se pose pas (une idée d'horloge ne suit aucun mouvement, le mouvement habituel n'est noté que depuis le 13 décembre)."""
    trades = trades.reindex(columns=[*trades.columns, *(name for name in TRADE_FIELDS if name not in trades.columns)])   # journal d'avant ces colonnes
    number = lambda name: pd.to_numeric(trades[name], errors="coerce")
    spread, move, pct = number("ecart_pct"), number("mouvement_pct").abs(), lambda v: _fr(v, 2, False).rstrip("0").rstrip(",")
    low, mid, high = (pct(step) for step in SPREAD_BANDS)
    way = trades["sens"].map({"achat": 1.0, "vente": -1.0})
    day = number("jour_pct") * way
    return trades.assign(
        cout=[tier(value, cfg) for value in spread],
        ecart=_bands(spread, SPREAD_BANDS, [f"{low} % au plus", f"{low} à {mid} %", f"{mid} à {high} %", f"plus de {high} %"], right=True),
        moment=[session_of(hour) for hour in trades["ouverture_utc"].dt.tz_convert(PARIS).dt.hour],
        ampleur=_bands((move / spread).where(move > 0), MOVE_BANDS, [f"moins de {MOVE_BANDS[0]} écarts", f"{MOVE_BANDS[0]} à {MOVE_BANDS[1]} écarts",
                                                                     f"plus de {MOVE_BANDS[1]} écarts"]),
        force=_bands(number("force").where(number("habituel_pct") > 0), USUAL_BANDS,
                     [f"moins de {USUAL_BANDS[0]} fois l'habituel", f"{USUAL_BANDS[0]} à {USUAL_BANDS[1]} fois l'habituel", f"plus de {USUAL_BANDS[1]} fois l'habituel"]),
        jour=_bands(day.where(day != 0), (0,), ["contre le jour", "dans le sens du jour"]),
        foule=_bands(number("foule_pct"), CROWD_BANDS, ["contre la foule", "foule partagée", "avec la foule"]))


def lessons(trades: pd.DataFrame, cfg: dict) -> dict:
    """Ce que les trades perdants ont en commun. why : par tranche d'écart, combien perdent et de quelle façon (partis dans
    le mauvais sens, ou dans le bon mais de moins que l'écart payé). cells : le bilan de chaque idée dans chaque contexte,
    marchés courants et marchés chers à part."""
    rules = cfg["review"]
    table = contexts(trades, cfg)
    why = []
    for band, group in table.groupby("ecart"):
        lost = group[group["resultat_pct"] <= 0]
        why.append({"ecart": band, "ecart_pct": float(group["ecart_pct"].median()), "trades": int(len(group)), "perdants": int(len(lost)),
                    "bon_sens": int((lost["brut_pct"] > 0).sum()), "mouvement_pct": float(group["brut_pct"].abs().median())})
    cells = [{"cout": cost, "idee": idea, "question": name, "contexte": label, **measure(part, rules)}
             for name in CONTEXTS for (cost, idea, label), part in table.groupby(["cout", "idee", name])]
    return {"why": sorted(why, key=lambda r: r["ecart_pct"]), "cells": cells}


def history_lessons(paths: tuple = LESSONS_SUMMARIES) -> dict:
    """Ce que le rejeu sur l'historique donne pour chaque case de contexte qu'il couvre. Le premier fichier qui a la case l'emporte."""
    found: dict = {}
    for path in paths:
        try:
            table = pd.read_csv(path)
        except (OSError, ValueError):
            continue
        for row in table.to_dict("records"):
            found.setdefault(tuple(row[name] for name in LESSON_KEY), row)
    return found


def review(trades: pd.DataFrame, cfg: dict, promotion: dict | None = None, replay: dict | None = None,
           history: dict | None = None) -> dict:
    rules = cfg["review"]
    angle = {idea["name"]: idea.get("angle", "reaction") for idea in cfg["ideas"]}   # l'explorateur d'une idée, d'après les réglages
    trades = trades.assign(cout=[tier(spread, cfg) for spread in trades["ecart_pct"]],
                           explorateur=[angle.get(name, "reaction") for name in trades["idee"]])
    # Pris sur une cotation figée (écart nul) : ce prix ne se traitait pas, le trade ne dit rien de l'idée. Les ordres réels
    # passés ainsi restent comptés avec les ordres réels : ils ont bien eu lieu sur le compte.
    noted, trades = trades, trades[~(trades["ecart_pct"] <= 0)]
    # Par explorateur. Chaque idée a son miroir : le brut d'un explorateur est nul et son net vaut l'écart payé, par
    # construction. Ce qui le classe, c'est ce que ses cases montrent, et la taille du mouvement attrapé face à l'écart.
    by_cell = [{"cout": cost, "idee": idea, "classe": kind, **measure(group, rules)}
               for (cost, idea, kind), group in trades.groupby(["cout", "idee", "classe"])]
    by_angle = []
    for (cost, name), group in trades.groupby(["cout", "explorateur"]):
        judged = [c for c in by_cell if c["cout"] == cost and angle.get(c["idee"], "reaction") == name and c["verdict"] != "trop tôt"]
        best = max(judged, key=lambda c: c["t"]) if judged else None
        by_angle.append({"cout": cost, "explorateur": name, "idees": int(group["idee"].nunique()), "trades": int(len(group)),
                         "ecart_pct": float(group["ecart_pct"].mean()), "mouvement_pct": float(group["brut_pct"].abs().mean()),
                         "jugees": len(judged), "a_confirmer": sum(c["verdict"] == "à confirmer" for c in judged),
                         "a_couper": sum(c["verdict"] == "à couper" for c in judged), "meilleure": best})
    # Avant frais : une idée dont le brut est nettement positif voit juste, même si l'écart mange le gain.
    gross, judged = [], 0
    for (cost, idea, kind), group in trades.groupby(["cout", "idee", "classe"]):
        m = measure(group, rules, "brut_pct")
        judged += m["verdict"] != "trop tôt"
        if m["verdict"] == "à confirmer" and m["brut_pct"] > 0:   # le t juge les quarts d'heure : la moyenne des trades doit dire pareil
            gross.append({"cout": cost, "idee": idea, "classe": kind, "trades": m["trades"], "groupes": m["groupes"], "brut_pct": m["brut_pct"],
                          "t_brut": m["t"], "ecart_pct": m["ecart_pct"], "net_pct": m["net_pct"]})
    # Par moment de la journée (heure de Paris de l'entrée), sur les marchés courants.
    common = trades[trades["cout"] == "courant"]
    moments = common.assign(moment=[session_of(hour) for hour in common["ouverture_utc"].dt.tz_convert(PARIS).dt.hour]) if len(common) else common.assign(moment=[])
    by_moment = [{"idee": idea, "moment": name, **measure(group, rules)} for (idea, name), group in moments.groupby(["idee", "moment"])]
    by_idea = [{"cout": cost, "idee": idea, **measure(group, rules)} for (cost, idea), group in trades.groupby(["cout", "idee"])]
    days = trades.assign(jour=trades["ouverture_utc"].dt.tz_convert(PARIS).dt.strftime("%Y-%m-%d")) if len(trades) else trades.assign(jour=[])
    by_day = [{"jour": day, "trades": int(len(group)), "net_pct": float(group["resultat_pct"].mean()),
               "gagnants": float((group["resultat_pct"] > 0).mean())} for day, group in days.groupby("jour")]
    order = lambda r: (r["cout"] != "courant", -(r["t"] if r["t"] == r["t"] else -99), r["idee"])
    # Ordres réels : le même trade, noté au prix coté et servi sur le compte. La différence est l'écart d'exécution.
    served = noted[(noted["reel"] == 1) & noted["resultat_reel_pct"].notna()] if "resultat_reel_pct" in noted else noted.iloc[0:0]
    by_real = [{"cout": cost, "classe": kind, "ordres": int(len(group)), "note_pct": float(group["resultat_pct"].mean()),
                "servi_pct": float(group["resultat_reel_pct"].mean()), "total_eur": float(group["resultat_eur"].sum())}
               for (cost, kind), group in served.groupby(["cout", "classe"])]
    # Idées à niveaux : comment leurs trades finissent, et ce qu'ils rendent en nombre de risques (mouvement_pct est la distance au stop).
    stepped = trades[trades["explorateur"] == "niveaux"]
    by_issue = [{"idee": idea, "trades": int(len(group)), "vise_r": float(group["force"].mean()),
                 "r": float((group["resultat_pct"] / group["mouvement_pct"]).mean()),
                 **{name: float((group["note"] == name).mean()) for name in LEVEL_ISSUES},
                 "autre": float((~group["note"].isin(LEVEL_ISSUES)).mean())} for idea, group in stepped.groupby("idee")]
    result = {"ideas": sorted(by_idea, key=order), "cells": sorted(by_cell, key=order), "days": by_day, "real": by_real, "levels": by_issue,
              "angles": sorted(by_angle, key=lambda r: (r["cout"] != "courant", -r["a_confirmer"],
                                                        -(r["meilleure"]["t"] if r["meilleure"] else -99), r["explorateur"])),
              "gross": sorted(gross, key=lambda r: -r["t_brut"]), "gross_judged": int(judged), "moments": by_moment,
              "figes": len(noted) - len(trades), "lessons": {**(lessons(trades, cfg) if len(trades) else {"why": [], "cells": []}), "history": history or {}}}
    if promotion and len(trades):
        result["promotion"] = {"rules": promotion, "cells": promotion_check(trades, cfg, promotion, replay)}
    return result


def load_promotion(path: Path = PROMOTION) -> dict | None:
    """Critères de promotion vers le compte Règles (fast/promotion.yaml), ou None si le fichier manque."""
    try:
        return (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("promotion")
    except OSError:
        return None


def replay_verdicts(path: Path = REPLAY_SUMMARY) -> dict:
    """Verdict du rejeu sur l'historique pour chaque case qu'il couvre (marchés courants seulement)."""
    try:
        table = pd.read_csv(path)
    except (OSError, ValueError):
        return {}
    return {(row["idee"], row["classe"]): row["verdict"] for row in table.to_dict("records") if row.get("cout", "courant") == "courant"}


def promotion_check(trades: pd.DataFrame, cfg: dict, rules: dict, replay: dict | None = None) -> list[dict]:
    """Où en est chaque case (idée, classe, tranche de coût) face aux critères de promotion : ce qui est
    rempli, ce qui manque. Les plus proches d'abord. Lecture seule : rien n'est promu ici."""
    replay = replay or {}
    trades = trades.assign(cout=[tier(spread, cfg) for spread in trades["ecart_pct"]],
                           jour=trades["ouverture_utc"].dt.tz_convert(PARIS).dt.strftime("%Y-%m-%d"))
    whole, out = lambda n: f"{n:,}".replace(",", " "), []
    for (cost, idea, kind), group in trades.groupby(["cout", "idee", "classe"]):
        m = measure(group, cfg["review"])
        days = group["jour"].nunique()
        early, late = (half["resultat_pct"].mean() for half in halves(group))
        rest = group[group["jour"] != group.groupby("jour")["resultat_pct"].sum().idxmax()]["resultat_pct"]
        served = group[(group["reel"] == 1) & group["resultat_reel_pct"].notna()]["resultat_reel_pct"]
        # Seul le rejeu des marchés courants est lu. Celui des marchés chers (data/exploration-historique-chers.csv) ne l'est pas :
        # une case chère remplit toujours la condition du rejeu, même s'il la dit « à couper ».
        verdict = replay.get((idea, kind)) if cost == "courant" else None
        t = m["t"]
        checks = [(m["trades"] >= rules["min_trades"], f"{whole(m['trades'])} trades sur {whole(rules['min_trades'])}"),
                  (m["groupes"] >= rules["min_groups"], f"{whole(m['groupes'])} essais sur {whole(rules['min_groups'])}"),
                  (days >= rules["min_days"], f"{days} jour{'s' if days > 1 else ''} sur {rules['min_days']}"),
                  (t == t and t >= rules["min_t"], f"t de {_fr(t, 1)} pour {_fr(rules['min_t'], 1, False)} demandé")]
        if rules.get("both_halves_positive"):
            checks.append((early > 0 and late > 0, "une moitié de la période négative"))
        if rules.get("positive_without_best_day"):
            checks.append((len(rest) > 0 and rest.mean() > 0, "négatif sans son meilleur jour" if len(rest) else "un seul jour de trades"))
        checks.append((len(served) >= rules["min_real_orders"], f"{len(served)} ordre{'s' if len(served) > 1 else ''} réel{'s' if len(served) > 1 else ''} sur {rules['min_real_orders']}"))
        if rules.get("real_net_positive"):
            checks.append((len(served) > 0 and served.mean() > 0, "résultat servi négatif" if len(served) else ""))
        if rules.get("replay_not_cut"):
            checks.append((verdict != "à couper", "à couper dans le rejeu sur l'historique"))
        out.append({"cout": cost, "idee": idea, "classe": kind, "t": t, "net_pct": m["net_pct"], "conditions": len(checks),
                    "remplies": sum(ok for ok, _ in checks), "manque": [text for ok, text in checks if not ok and text]})
    return sorted(out, key=lambda r: (-r["remplies"], -(r["t"] if r["t"] == r["t"] else -99), r["idee"], r["classe"]))


def _fr(value: float, digits: int = 3, sign: bool = True) -> str:
    if value != value:
        return "n. d."
    return f"{value:+.{digits}f}".replace(".", ",") if sign else f"{value:.{digits}f}".replace(".", ",")


def class_name(kind: str) -> str:
    return CLASS_NAMES.get(kind, kind)


def _dear(r: dict) -> str:
    return ", marchés chers" if r["cout"] == "cher" else ""


def case_name(r: dict) -> str:
    return f"{r['idee']}, {class_name(r['classe']).lower()}{_dear(r)}"


def to_markdown(result: dict, trades: pd.DataFrame, cfg: dict) -> str:
    rules = cfg["review"]
    lines = ["# Exploration : ce que donnent les idées", ""]
    if not len(trades):
        return "\n".join(lines + ["Aucun trade noté pour l'instant.", ""])
    first, last = trades["ouverture_utc"].min(), trades["ouverture_utc"].max()
    lines += [
        f"Du {first.tz_convert(PARIS):%d/%m/%Y %H:%M} au {last.tz_convert(PARIS):%d/%m/%Y %H:%M} (heure de Paris) : "
        f"{len(trades)} trades sur {trades['marche'].nunique()} marchés, {int(trades['reel'].sum())} passés en ordres réels sur le compte démo.",
        "",
        *([f"{result['figes']} de ces trades ont été pris sur une cotation figée (achat = vente, écart nul) : ce prix ne se traitait "
           "pas, ils sont écartés des tableaux. Les ordres réels passés ainsi restent dans le tableau des ordres réels.", ""]
          if result.get("figes") else []),
        "Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix "
        "acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.",
        "",
        f"Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant "
        f"{rules['min_groups']} essais. « À couper » : t de {_fr(rules['cut_t'], 1, False)} ou moins. « À confirmer » : t de "
        f"{_fr(rules['keep_t'], 1, False)} ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.",
        "",
    ]
    row = lambda r, head: (f"| {head} | {r['trades']} | {r['groupes']} | {_fr(r['net_pct'])} % | {_fr(r['brut_pct'])} % | "
                           f"{_fr(r['ecart_pct'], 3, False)} % | {r['gagnants'] * 100:.0f} % | {_fr(r['t'], 1)} | {r['verdict']} |")
    split = _fr(rules["cost_split_pct"], 1, False) if rules.get("cost_split_pct") is not None else ""
    dear = any(r["cout"] == "cher" for r in result["cells"])
    if dear:
        lines += [f"Deux bilans séparés : les marchés courants ({split} % d'écart achat-vente au plus au moment du trade) et les "
                  f"marchés chers (au-dessus). Sur un marché cher, l'écart payé à chaque aller-retour dépasse souvent le "
                  f"mouvement attendu : les mélanger ferait couper une idée pour le seul coût de ces marchés.", ""]
    if len({r["explorateur"] for r in result.get("angles", [])}) > 1:
        lines += ["## Par explorateur", "",
                  "Chaque idée appartient à un explorateur, qui regarde le marché sous un angle : Réaction (mouvements brusques de "
                  "quelques minutes), Patience (mouvements plus rares, tenus plus longtemps), Horloge (heure de la journée), Liens "
                  "(un marché qui en entraîne d'autres), Niveaux (creux et sommets des jours passés). Chaque idée ayant son miroir, le résultat moyen d'un explorateur ne dit "
                  "rien : il vaut l'écart payé. Ce qui compte, c'est le mouvement que ses trades attrapent face à cet écart, et ce "
                  "que montrent ses cases (idée et classe d'actifs).", "",
                  "| Explorateur | Idées | Trades | Mouvement moyen | Écart moyen | Cases jugées | À confirmer | À couper | Meilleure case |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
        best = lambda c: (f"{c['idee']}, {class_name(c['classe']).lower()} : {_fr(c['net_pct'])} %, t {_fr(c['t'], 1)}" if c else "")
        lines += [f"| {ANGLES.get(r['explorateur'], r['explorateur'])}{_dear(r)} | {r['idees']} | {r['trades']} | "
                  f"{_fr(r['mouvement_pct'], 3, False)} % | {_fr(r['ecart_pct'], 3, False)} % | {r['jugees']} | {r['a_confirmer']} | {r['a_couper']} | "
                  f"{best(r['meilleure'])} |" for r in result["angles"]]
        lines += [""]
    for cost, title in (("courant", ""), ("cher", f"Marchés chers (écart de plus de {split} %) : ")):
        ideas, cells = [r for r in result["ideas"] if r["cout"] == cost], [r for r in result["cells"] if r["cout"] == cost]
        if not cells:
            continue
        lines += [f"## {title}par idée" if title else "## Par idée", "",
                  "| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
        lines += [row(r, r["idee"]) for r in ideas]
        lines += ["", f"## {title}par idée et classe d'actifs" if title else "## Par idée et classe d'actifs", "",
                  "| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
        lines += [row(r, f"{r['idee']}, {class_name(r['classe']).lower()}") for r in cells] + [""]
    lines.pop()
    lines += gross_lines(result, rules) + moment_lines(result, rules) + lesson_lines(result.get("lessons"), rules) + level_lines(result)
    if result.get("real"):
        lines += ["", "## Ordres réels sur le compte démo", "",
                  "Le même trade, noté au prix coté puis servi sur le compte. L'écart d'exécution est la différence entre les deux.", "",
                  "| Classe | Ordres | Résultat noté | Résultat servi | Écart d'exécution | Total |", "|---|---:|---:|---:|---:|---:|"]
        lines += [f"| {class_name(r['classe'])}{_dear(r)} | {r['ordres']} | "
                  f"{_fr(r['note_pct'])} % | {_fr(r['servi_pct'])} % | "
                  f"{_fr(r['servi_pct'] - r['note_pct'])} % | {_fr(r['total_eur'], 2)} € |" for r in result["real"]]
    if result.get("promotion"):
        lines += promotion_lines(result["promotion"])
    lines += ["", "## Par jour", "", "| Jour | Trades | Net moyen | Gagnants |", "|---|---:|---:|---:|"]
    lines += [f"| {d['jour']} | {d['trades']} | {_fr(d['net_pct'])} % | {d['gagnants'] * 100:.0f} % |" for d in result["days"]]
    return "\n".join(lines) + "\n"


def gross_lines(result: dict, rules: dict) -> list[str]:
    """La section « Avant frais » du bilan : les cases dont le résultat brut est nettement positif."""
    if not result.get("gross_judged"):
        return []
    lines = ["", "## Avant frais : où une idée voit juste", "",
             f"Le brut est le résultat sans l'écart achat-vente. Une case au brut nettement positif (t de {_fr(rules['keep_t'], 1, False)} ou plus) "
             f"voit juste : si son net est négatif, le mouvement qu'elle attrape est plus petit que l'écart payé, et la piste est un "
             f"marché moins cher ou une tenue plus longue. Sur {result['gross_judged']} cases jugées, environ "
             f"{_fr(result['gross_judged'] * 0.025, 1, False)} passent ce seuil par hasard.", ""]
    if not result["gross"]:
        return lines + ["Aucune case pour l'instant."]
    lines += ["| Idée, classe | Trades | Essais | Brut moyen | t du brut | Écart moyen | Net moyen |", "|---|---:|---:|---:|---:|---:|---:|"]
    return lines + [f"| {case_name(r)} | "
                    f"{r['trades']} | {r['groupes']} | {_fr(r['brut_pct'])} % | {_fr(r['t_brut'], 1)} | {_fr(r['ecart_pct'], 3, False)} % | "
                    f"{_fr(r['net_pct'])} % |" for r in result["gross"]]


def level_lines(result: dict) -> list[str]:
    """La section « Niveaux » du bilan : comment finissent les trades qui portent un stop, un objectif et des paliers."""
    if not result.get("levels"):
        return []
    lines = ["", "## Niveaux : comment les trades finissent", "",
             "La méthode de la vidéo Kasper Trading (fast/killzone.py) : achat sous un creux des trois derniers jours percé dans une "
             "fenêtre horaire, objectif au dernier sommet, sortie par paliers (à +1 fois le risque le stop passe au prix d'entrée, à +2 fois "
             "les deux tiers sont vendus). Les idées « suivi » font le contraire au même instant. Ratio visé : distance à l'objectif "
             "divisée par la distance au stop. Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques.", "",
             "| Idée | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée ou fermeture |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    return lines + [f"| {r['idee']} | {r['trades']} | {_fr(r['vise_r'], 1, False)} | {_fr(r['r'], 2)} | " +
                    " | ".join(f"{r[name] * 100:.0f} %" for name in [*LEVEL_ISSUES, "autre"]) + " |" for r in result["levels"]]


def moment_lines(result: dict, rules: dict) -> list[str]:
    """La section « Par moment de la journée » : net moyen et t de chaque idée selon l'heure d'entrée, marchés courants."""
    cells = {(r["idee"], r["moment"]): r for r in result.get("moments", []) if r["verdict"] != "trop tôt"}
    ideas = sorted({idea for idea, _ in cells})
    if not ideas:
        return []
    names = [name for name, _, _ in SESSIONS]
    spans = ", ".join(f"{name} de {first} h à {last} h" for name, first, last in SESSIONS)
    lines = ["", "## Par moment de la journée", "",
             f"Net moyen de chaque idée selon l'heure d'entrée, heure de Paris ({spans}), marchés courants, avec le t entre "
             f"parenthèses. Une case vide n'a pas encore {rules['min_groups']} essais.", "",
             "| Idée | " + " | ".join(name.capitalize() for name in names) + " |", "|---|" + "---:|" * len(names)]
    cell = lambda r: f"{_fr(r['net_pct'])} % ({_fr(r['t'], 1)})" if r else ""
    return lines + [f"| {idea} | " + " | ".join(cell(cells.get((idea, name))) for name in names) + " |" for idea in ideas]


def why_lines(why: list[dict]) -> list[str]:
    """De quelle façon les trades perdent, par tranche d'écart achat-vente."""
    share = lambda part, whole: f"{part / whole * 100:.0f} %" if whole else "n. d."
    lines = ["Un trade perd de deux façons : le cours part dans le mauvais sens, ou dans le bon mais de moins que l'écart payé à "
             "l'entrée. Chaque idée a son miroir, qui fait l'inverse au même instant : quand l'une part dans le mauvais sens, l'autre "
             "part dans le bon, et paie le même écart. Faire le contraire d'un trade perdant est donc déjà noté dans ces tableaux.", "",
             "| Écart du marché | Trades | Perdants | Partis dans le mauvais sens | Bon sens, gain mangé par l'écart | Mouvement médian attrapé | Écart médian payé |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    return lines + [f"| {r['ecart']} | {r['trades']} | {r['perdants']} ({share(r['perdants'], r['trades'])}) | {r['perdants'] - r['bon_sens']} | "
                    f"{r['bon_sens']} ({share(r['bon_sens'], r['perdants'])} des perdants) | {_fr(r['mouvement_pct'], 3, False)} % | "
                    f"{_fr(r['ecart_pct'], 3, False)} % |" for r in why]


def lesson_name(r: dict) -> str:
    return f"{r['idee']}{_dear(r)} | {CONTEXTS[r['question']]} : {r['contexte']}"


def lesson_lines(found: dict | None, rules: dict) -> list[str]:
    """La section « Erreurs » du bilan : de quelle façon les trades perdent, puis les contextes où une idée gagne nettement,
    avec ce que la même case donne dans le rejeu sur l'historique."""
    if not found or not found["cells"]:
        return []
    judged = [r for r in found["cells"] if r["verdict"] != "trop tôt"]
    kept = sorted((r for r in judged if r["verdict"] == "à confirmer" and r["net_pct"] > 0), key=lambda r: -r["t"])
    lines = ["", "## Erreurs : ce que les trades perdants ont en commun", "", *why_lines(found["why"]), "",
             "### Contextes où une idée gagne", "",
             f"Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : {', '.join(CONTEXTS.values())}. Sur "
             f"{len(judged)} cases jugées, {sum(r['verdict'] == 'à couper' for r in judged)} sont « à couper » et {len(kept)} gagnent "
             f"nettement (net positif, t de {_fr(rules['keep_t'], 1, False)} ou plus), ce qui arrive par hasard à environ "
             f"{_fr(len(judged) * 0.025, 1, False)} cases. Une case qui gagne ici est une piste de filtre, pas une règle : la colonne "
             f"« Sur l'historique » dit ce que la même case donne dans le rejeu sur plusieurs mois (fast/replay.py), et c'est lui qui tranche.", ""]
    if not kept:
        return lines + ["Aucune case pour l'instant."]

    def past(r: dict) -> str:
        h = found["history"].get(tuple(r[name] for name in LESSON_KEY))
        if h is None:
            return "pas dans le rejeu"
        steady = h["verdict"] == "à confirmer" and h["net_debut_pct"] > 0 and h["net_fin_pct"] > 0
        return (f"{'tient' if steady else 'ne tient pas'} : {_fr(h['net_pct'])} % sur {h['trades']} trades (t {_fr(h['t'], 1)}), "
                f"{_fr(h['net_debut_pct'])} % puis {_fr(h['net_fin_pct'])} %")

    lines += ["| Idée | Contexte | Trades | Essais | Net moyen | Brut moyen | Écart moyen | t | Sur l'historique |", "|---|---|---:|---:|---:|---:|---:|---:|---|"]
    return lines + [f"| {lesson_name(r)} | {r['trades']} | {r['groupes']} | {_fr(r['net_pct'])} % | {_fr(r['brut_pct'])} % | "
                    f"{_fr(r['ecart_pct'], 3, False)} % | {_fr(r['t'], 1)} | {past(r)} |" for r in kept]


def promotion_lines(promotion: dict) -> list[str]:
    """La section « Promotion vers le compte Règles » du bilan : les cases promues, sinon les plus proches et ce qui leur manque."""
    rules, cells = promotion["rules"], promotion["cells"]
    lines = ["", "## Promotion vers le compte Règles", "",
             f"Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les "
             f"conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : {rules['min_trades']} trades, {rules['min_groups']} essais, "
             f"{rules['min_days']} jours de bourse, un t d'au moins {_fr(rules['min_t'], 1, False)}, un net positif sur chaque moitié de la "
             f"période et sans son meilleur jour, {rules['min_real_orders']} ordres réels au résultat servi positif, et pas de verdict "
             f"« à couper » dans le rejeu sur l'historique.", ""]
    ready = [r for r in cells if r["remplies"] == r["conditions"]]
    if ready:
        lines += ["Cases qui remplissent toutes les conditions : " + " ; ".join(case_name(r) for r in ready) + ".", ""]
    else:
        lines += ["Aucune case ne les remplit. Les plus proches :", ""]
    shown = [r for r in cells if r["remplies"] < r["conditions"]][:PROMOTION_SHOWN]
    if shown:
        lines += ["| Case | Net moyen | t | Conditions remplies | Ce qui manque |", "|---|---:|---:|---:|---|"]
        lines += [f"| {case_name(r)} | {_fr(r['net_pct'])} % | {_fr(r['t'], 1)} | {r['remplies']} sur {r['conditions']} | {' ; '.join(r['manque'])} |" for r in shown]
    else:
        lines.pop()
    return lines


def write_review(cfg: dict, state_dir: Path = STATE_DIR, report: Path = REPORT, promotion: dict | None = None, replay: dict | None = None,
                 history: dict | None = None) -> dict:
    trades = load_trades(state_dir)
    result = review(trades, cfg, load_promotion() if promotion is None else promotion, replay_verdicts() if replay is None else replay,
                    history_lessons() if history is None else history)
    from . import apprendre
    report.write_text(to_markdown(result, trades, cfg) + "\n".join([*apprendre.report_lines(trades, cfg), ""]), encoding="utf-8")
    model = apprendre.fit(trades, cfg)
    if model:
        model.save(state_dir / apprendre.LESSONS)
    scores = {score_key(r["idee"], r["classe"], r["cout"]): {k: (None if isinstance(v, float) and v != v else v)
                                                             for k, v in r.items() if k not in ("idee", "classe", "cout")}
              for r in result["cells"]}
    write_json(state_dir / "scores.json", scores)
    return result


# --- Lecture seule -----------------------------------------------------------

def check(client, cfg: dict, state_dir: Path) -> None:
    started = time.monotonic()
    rows = client.all_markets()
    print(f"Tous les marchés : {len(rows)} lignes lues en {time.monotonic() - started:.1f} s")
    if rows:
        print("Champs d'une ligne :", sorted(rows[0]))
    table: dict[str, dict] = {}
    for row in rows:
        cell = table.setdefault(row.get("instrumentType") or "?", {"marchés": 0, "cotés": 0, "ouverts": 0, "écarts": []})
        cell["marchés"] += 1
        q = quote(row)
        if q is None:
            continue
        cell["cotés"] += 1
        if q["open"]:
            cell["ouverts"] += 1
            cell["écarts"].append(q["spread"] * 100)
    for kind, cell in sorted(table.items()):
        spreads = sorted(cell.pop("écarts"))
        dear = sum(tier(s, cfg) == "cher" for s in spreads)
        kept = sum(s <= cfg["max_spread_pct"] for s in spreads)
        median = f"{spreads[len(spreads) // 2]:.3f} %" if spreads else "n. d."
        print(f"  {kind} : {cell} | écart médian {median} | {kept} tradés dont {dear} chers", "| suivie" if kind in cfg["classes"] else "| ignorée")
    states: dict[str, int] = {}
    for row in rows:
        states[str(row.get("marketStatus"))] = states.get(str(row.get("marketStatus")), 0) + 1
    print("États :", states)
    for epic in ("US500", "EURGBP", "BTCUSD"):
        try:
            details = client.market(epic)
            print(f"  {epic} | horaires : {(details.get('instrument') or {}).get('openingHours')} | règles : "
                  f"{ {k: (details.get('dealingRules') or {}).get(k) for k in ('minDealSize', 'minControlledRiskStopDistance')} }"
                  f" | stop garanti possible : {(details.get('instrument') or {}).get('controlledRiskAllowed')}")
        except CapitalError as exc:
            print(f"  {epic} : {exc}")
    book = load_book(state_dir)
    print("Trades ouverts notés :", len(book), "dont en ordres réels :", sum(bool(t.get("reel")) for t in book.values()),
          "| trades clos notés :", len(load_trades(state_dir)), "| compteurs du jour :", load_desk(state_dir))
    if cfg.get("shared_account") or (getattr(client, "account", None) and client.account == cfg.get("account")):
        held = client.positions()
        known = {t.get("deal") for t in book.values()}
        print("Compte :", len(held), "positions ouvertes, dont", sum(p["position"]["dealId"] not in known for p in held), "hors du journal de l'explorateur")
        room(client, cfg)


def selftest(client, cfg: dict, epics: list[str], pause=time.sleep) -> int:
    """Ouvre puis referme une petite position sur chaque marché demandé, là où l'explorateur passe ses ordres, pour
    vérifier la chaîne d'ordres. Rien n'est écrit dans le journal des trades. Sur un compte partagé, les marchés des bots à règles sont sautés."""
    skip = reserved(client, cfg)
    if skip is None or orders_over(cfg, datetime.now(PARIS)) or not room(client, cfg):
        print("Essai refusé : pas de compte où passer les ordres de l'explorateur, ordres arrêtés (orders_until) ou fonds sous la réserve")
        return 1
    rows = {row.get("epic"): row for row in client.all_markets()}
    rules, failures = {}, 0
    for epic in epics:
        q = quote(rows.get(epic) or {})
        if epic in skip:
            print(f"{epic} : marché d'un bot à règles, pas d'essai")
            continue
        if q is None or not q["open"]:
            print(f"{epic} : marché fermé ou sans cotation")
            continue
        if q["kind"] in (cfg.get("paper_classes") or ()):
            print(f"{epic} : classe gardée sur le papier (paper_classes), pas d'essai")
            continue
        now = datetime.now(PARIS)
        if skip and rule_minute(now):
            print(f"{epic} : minute laissée aux bots à règles, à relancer dans trois minutes")
            continue
        trade = open_trade({"idea": "essai", "direction": 1, "strength": 0.0, "move": 0.0, "hold": 5}, q, now)
        try:
            refusal = place(client, cfg, trade, q, now, rules)
        except Exception as exc:
            refusal = f"{type(exc).__name__} {exc}"
        if refusal:
            print(f"{epic} : pas d'ordre, {refusal}")
            continue
        print(f"{epic} : achat de {trade['taille']} servi à {trade['prix_reel']} (prix vendeur coté {q['offer']}, écart {trade['ecart_pct']} %)")
        real = None
        for _ in range(3):
            pause(2)
            real = settle(client, trade)
            if real is not None:
                break
        print(f"{epic} : fermeture", real if real is not None else "RATÉE, position encore ouverte")
        failures += real is None
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "session", "review", "selftest"], default="check")
    parser.add_argument("--epics", default="EURUSD,GOLD,US100,BTCUSD", help="marchés de l'essai d'ordres, séparés par des virgules")
    args = parser.parse_args()
    cfg = load_config()
    if args.mode == "review":
        write_review(cfg)
        print(REPORT.read_text(encoding="utf-8"))
        return 0
    # Le compte de fast/compte.yaml, celui que la connexion ouvre : chez IG une bascule de compte coupe la session des autres bots.
    # Trois secondes entre deux requêtes : vingt par minute au plus, pour en laisser dix au bot à règles quoi qu'il arrive.
    while args.mode in ("check", "selftest") and cfg.get("shared_account") and rule_minute(datetime.now(PARIS)):
        time.sleep(20)   # ces lectures s'ajoutent à celles de la séance : pas pendant les minutes des bots à règles
    client = client_from_env(folder=STATE_DIR / "bougies", gap=3.0)
    if args.mode == "check":
        check(client, cfg, STATE_DIR)
    elif args.mode == "selftest":
        return selftest(client, cfg, [e.strip() for e in args.epics.split(",") if e.strip()])
    else:
        run_session(client, cfg, tape_dir=TAPE_DIR)
        write_review(cfg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
