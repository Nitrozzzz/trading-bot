"""Suivi des posts de Trump sur le compte démo (bot complet, volet actualité).

Usage : python -m fast.news --mode check|session|flatten [--until HH:MM]

  check    lecture seule : la source de posts, le marché, l'état du bot
  session  suit la séance du jour (heures de New York), jusqu'à --until
  flatten  ferme la position du bot

La règle est celle de l'étude (fast/RESULTATS-evenements.md).
Quand un post paraît, le bot regarde de combien le marché a bougé depuis la
minute qui précède le post. Si ce mouvement dépasse le seuil, il entre dans le
même sens, à la deuxième minute après le post, et sort une heure plus tard.
Des posts à moins de 15 minutes d'écart comptent pour un seul événement.

L'étude donne +0,03 % net par trade sur le S&P 500 (t 1,8) : ce n'est pas une
preuve. Ce programme sert à voir si le résultat tient sur des posts que
l'étude n'a pas vus. Chaque post vu est noté dans posts.csv, suivi ou non.

Compte démo uniquement, sans levier, à plat à la clôture.
"""

from __future__ import annotations

import argparse
import html
import re
import time
from datetime import datetime, time as clock_time, timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path
from xml.etree import ElementTree

import pandas as pd
import requests
import yaml

from . import demo
from .capital import CapitalError, client_from_env
from .files import append_row, read_json, write_json

NY = demo.NY
CONFIG = demo.ROOT / "news.yaml"
STATE_DIR = demo.ROOT / "state" / "v2" / "posts"
POST_FIELDS = ["post_utc", "vu_utc", "retard_s", "id", "avant", "cours", "reaction_pct", "ecart_pct", "decision", "texte"]
KEEP_SEEN = 400
EARLY_MINUTES = 90   # un passage ne démarre pas plus tôt que cela avant l'ouverture
AGENT = {"User-Agent": "trading-bot-research"}
PLACEHOLDER = re.compile(r"^(\w+ )?post from [a-z]+ \d{1,2}, \d{4}$", re.IGNORECASE)


def load_config(path: Path = CONFIG) -> dict:
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    if cfg["epic"] in demo.engine_epics():
        # Le compte compense deux ordres opposés sur un même marché : chaque bot garde le sien.
        raise CapitalError(f"{cfg['epic']} est déjà le marché d'un autre bot")
    return cfg


def plain(markup: str | None) -> str:
    """Texte d'un contenu HTML, espaces resserrés."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup or ""))).strip()


def feed_posts(content: bytes) -> list[dict]:
    """Posts du flux RSS, du plus ancien au plus récent : identifiant, heure (UTC), texte."""
    posts = []
    for item in ElementTree.fromstring(content).iter("item"):
        # Le texte en dernier : il peut citer le lien d'un autre post de Trump.
        raw = "".join(ElementTree.tostring(part, encoding="unicode") for part in sorted(item, key=lambda e: e.tag in ("title", "description")))
        match = re.search(r"truthsocial\.com/@realDonaldTrump/(?:posts/)?(\d+)", raw)
        key = match.group(1) if match else (item.findtext("guid") or item.findtext("link") or "").strip()
        when = item.findtext("pubDate")
        if not key or not when:
            continue
        # Le texte du post est dans la description. Pour un post sans texte (image, vidéo), la source met
        # une étiquette à la place (« Image post from December 8, 2026 ») : l'étude n'a pas compté ces posts.
        text = field_text(item, "description") or field_text(item, "title")
        posts.append({"id": key, "time": pd.Timestamp(parsedate_to_datetime(when)).tz_convert("UTC"),
                      "text": "" if PLACEHOLDER.match(text) else text})
    return sorted(posts, key=lambda p: p["time"])


def field_text(item, name: str) -> str:
    return plain(html.unescape(item.findtext(name) or ""))   # le flux RSS échappe le HTML du post


def conditions(response) -> dict:
    """En-têtes de la lecture suivante : une source inchangée ne renvoie alors rien (HTTP 304)."""
    return {ask: response.headers[given] for given, ask in (("ETag", "If-None-Match"), ("Last-Modified", "If-Modified-Since"))
            if given in response.headers}


def read_feed(cfg: dict, cache: dict, get=requests.get) -> list[dict]:
    """Lecture conditionnelle : une source inchangée ne renvoie rien."""
    response = get(cfg["feed"], timeout=30, headers={**AGENT, **cache})
    if response.status_code == 304:
        return []
    if response.status_code != 200:
        raise RuntimeError(f"source de posts : HTTP {response.status_code}")
    posts = feed_posts(response.content)
    cache.clear()   # après la lecture du contenu : un flux illisible doit être redemandé, pas tenu pour lu (HTTP 304)
    cache.update(conditions(response))
    return posts


def load_memo(state_dir: Path) -> dict:
    return read_json(state_dir / "posts.json", {"seen": [], "last_post": None, "exit_at": None})


def save_memo(state_dir: Path, memo: dict) -> None:
    memo["seen"] = memo["seen"][-KEEP_SEEN:]
    write_json(state_dir / "posts.json", memo)


def record(state_dir: Path, post: dict, now: datetime, decision: str, info: dict | None = None) -> None:
    info = info or {}
    seen = pd.Timestamp(now).tz_convert("UTC")
    append_row(state_dir / "posts.csv", POST_FIELDS, {
        "post_utc": f"{post['time']:%Y-%m-%d %H:%M:%S}",
        "vu_utc": f"{seen:%Y-%m-%d %H:%M:%S}",
        "retard_s": round((seen - post["time"]).total_seconds()),
        "id": post["id"],
        "avant": info.get("before", ""),
        "cours": info.get("price", ""),
        "reaction_pct": round(info["r1"] * 100, 4) if "r1" in info else "",
        "ecart_pct": round(info["spread"] * 100, 4) if "spread" in info else "",
        "decision": decision,
        "texte": post["text"][:120],
    })


def snapshot(client, cfg: dict) -> dict:
    snap = (client.market(cfg["epic"]) or {}).get("snapshot") or {}
    if snap.get("bid") is None or snap.get("offer") is None:
        return {"reason": "marché sans cotation"}
    if snap.get("marketStatus", "TRADEABLE") != "TRADEABLE":
        return {"reason": f"marché fermé ({snap.get('marketStatus')})"}
    bid, offer = float(snap["bid"]), float(snap["offer"])
    return {"price": (bid + offer) / 2, "spread": (offer - bid) / ((bid + offer) / 2)}


def reaction(client, cfg: dict, post_time: pd.Timestamp, now: datetime) -> dict:
    """Mouvement du marché depuis la minute qui précède le post, comme dans l'étude :
    le prix de départ est la clôture de la dernière bougie d'une minute finie avant la minute du post."""
    minute = post_time.floor("min")
    bars = client.candles(cfg["epic"], "MINUTE", minute - pd.Timedelta(minutes=10), pd.Timestamp(now).tz_convert("UTC"))
    past = bars[bars.index < minute] if len(bars) else bars
    if not len(past) or minute - past.index[-1] > pd.Timedelta(minutes=3):
        return {"reason": "marché sans cotation avant le post"}
    current = snapshot(client, cfg)
    if "reason" in current:
        return current
    before = float(past["close"].iloc[-1])
    return {"before": before, **current, "r1": current["price"] / before - 1}


def handle(client, cfg: dict, state_dir: Path, memo: dict, post: dict, window: tuple[datetime, datetime],
           clock, sleep, quiet: bool = False) -> None:
    """Décide quoi faire d'un post jamais vu. quiet : première lecture, les vieux posts ne sont pas notés."""
    if len(post["text"]) < cfg["min_text"]:
        return  # l'étude écarte ces posts avant de compter les rafales
    when = post["time"]
    previous = pd.Timestamp(memo["last_post"]) if memo.get("last_post") else None
    memo["last_post"] = max(when, previous).isoformat() if previous is not None else when.isoformat()
    now = clock()
    late = (pd.Timestamp(now).tz_convert("UTC") - when).total_seconds()
    if late > cfg["max_delay_seconds"]:
        if not quiet:
            record(state_dir, post, now, "vu trop tard")
        return
    if previous is not None and pd.Timedelta(0) <= when - previous < pd.Timedelta(minutes=cfg["burst_minutes"]):
        record(state_dir, post, now, "rafale : même événement")
        return
    wait = cfg["entry_after_seconds"] - (pd.Timestamp(now).tz_convert("UTC") - when.floor("min")).total_seconds()
    if wait > 0:
        sleep(wait)  # l'étude entre deux minutes pleines après le début de la minute du post
        now = clock()
    opens, last_entry = window
    if not opens <= now <= last_entry:
        record(state_dir, post, now, "hors horaires")
        return
    state = demo.load_state(state_dir)
    if state["deals"] or (state.get("order") and demo.my_positions(client, cfg, state)):
        record(state_dir, post, now, "déjà en position")
        return
    info = reaction(client, cfg, when, now)
    if "reason" in info:
        record(state_dir, post, now, info["reason"], info)
        return
    if abs(info["r1"]) * 100 <= cfg["reaction_pct"]:
        record(state_dir, post, now, "pas de réaction", info)
        return
    target = 1.0 if info["r1"] > 0 else -1.0
    order = {"target": target, "close": info["price"], "bar": None, "reason": f"post {post['id']}, réaction {info['r1'] * 100:+.3f} %"}
    memo["exit_at"] = (now + timedelta(minutes=cfg["hold_minutes"])).isoformat()   # avant l'ordre : si sa réponse se perd, la position sort quand même
    demo.sync(client, cfg, state, state_dir, now, order)
    if demo.load_state(state_dir)["deals"]:
        record(state_dir, post, now, "achat" if target > 0 else "vente", info)
    else:
        record(state_dir, post, now, "ordre non passé", info)


def close_out(client, cfg: dict, state_dir: Path, memo: dict, now: datetime, note: str) -> None:
    """Ferme la position du bot. L'heure de sortie reste en mémoire tant que la position n'est pas fermée."""
    state = demo.load_state(state_dir)
    if demo.engaged(state):
        price = snapshot(client, cfg).get("price", "")
        demo.sync(client, cfg, state, state_dir, now, {"target": 0.0, "close": price, "bar": None, "reason": note})
    if not demo.engaged(demo.load_state(state_dir)):
        memo["exit_at"] = None


def session_window(cfg: dict, now: datetime) -> tuple[datetime, datetime, datetime]:
    day = now.astimezone(NY).date()
    opens = datetime.combine(day, clock_time.fromisoformat(cfg["open"]), NY)
    closes = datetime.combine(day, clock_time.fromisoformat(cfg.get("short_days", {}).get(day, cfg["close"])), NY)
    return opens, closes - timedelta(minutes=cfg["hold_minutes"]), closes


def run_session(client, cfg: dict, state_dir: Path = STATE_DIR, until: clock_time | None = None,
                clock=lambda: datetime.now(NY), sleep=time.sleep, get=requests.get) -> None:
    now = clock()
    if now.weekday() >= 5:
        print("Week-end : pas de séance")
        return
    opens, last_entry, closes = session_window(cfg, now)
    if now < opens - timedelta(minutes=EARLY_MINUTES):
        # Un passage lancé des heures trop tôt serait coupé par la limite de durée en pleine séance : il s'arrête là.
        print(f"Lancé trop tôt ({now:%H:%M} à New York, séance à {opens:%H:%M}) : rien à faire")
        return
    stop = closes if until is None else min(closes, datetime.combine(closes.date(), until, NY))
    memo = load_memo(state_dir)
    cache: dict = {}
    quiet = True  # première lecture réussie de ce passage : les posts déjà anciens ne sont pas notés
    reads = misses = 0
    while (now := clock()) < stop:
        try:
            if memo.get("exit_at") and now >= datetime.fromisoformat(memo["exit_at"]):
                close_out(client, cfg, state_dir, memo, now, "sortie après une heure")
            posts = read_feed(cfg, cache, get)
            reads += 1
            for post in posts:
                if post["id"] in memo["seen"]:
                    continue
                memo["seen"].append(post["id"])
                try:
                    handle(client, cfg, state_dir, memo, post, (opens, last_entry), clock, sleep, quiet)
                except Exception as exc:   # les posts suivants de cette lecture ne reviendront pas (HTTP 304) : on continue avec eux
                    print(f"{clock():%H:%M:%S} erreur : {type(exc).__name__} {exc}")
                    record(state_dir, post, clock(), f"erreur : {type(exc).__name__}")
            quiet = quiet and not posts
        except Exception as exc:  # une lecture ratée ne doit pas arrêter la séance, surtout position ouverte
            misses += 1
            print(f"{clock():%H:%M:%S} erreur : {type(exc).__name__} {exc}")
        save_memo(state_dir, memo)
        sleep(cfg["poll_seconds"])
    if stop >= closes:
        for wait in (30, 60, 120, 240, 0):  # fin de séance : à plat, quitte à insister aussi longtemps que le bot à règles (engine.step)
            try:
                close_out(client, cfg, state_dir, memo, clock(), "fin de séance")
            except Exception as exc:
                print(f"fermeture ratée : {type(exc).__name__} {exc}")
            if not demo.engaged(demo.load_state(state_dir)):
                break
            sleep(wait)
    save_memo(state_dir, memo)
    # Un passage qui n'a rien pu faire finit en rouge, pas en vert.
    if misses and not reads:
        raise SystemExit(f"Aucune lecture de la source de posts n'a réussi ({misses} ratées)")
    if stop >= closes and demo.engaged(demo.load_state(state_dir)):
        raise SystemExit("Position encore ouverte après la clôture : à fermer avec le mode flatten")


def check(client, cfg: dict, state_dir: Path, get=requests.get) -> None:
    response = get(cfg["feed"], timeout=30, headers=AGENT)
    print(f"Source : HTTP {response.status_code}, {len(response.content)} octets")
    posts = feed_posts(response.content) if response.status_code == 200 else []
    now = pd.Timestamp.now(tz="UTC")
    print(f"{len(posts)} posts lus, {sum(len(p['text']) >= cfg['min_text'] for p in posts)} avec assez de texte")
    for post in posts[-3:]:
        print(f"  {post['time']:%Y-%m-%d %H:%M:%S} UTC | il y a {(now - post['time']).total_seconds() / 60:.0f} min | {len(post['text'])} caractères | {post['text'][:80]}")
    print("Marché :", cfg["epic"], snapshot(client, cfg), f"| seuil de réaction : {cfg['reaction_pct']} %")
    state, memo = demo.load_state(state_dir), load_memo(state_dir)
    print(f"Positions du bot : {len(demo.my_positions(client, cfg, state))} | sortie prévue : {memo.get('exit_at')} | arrêté : {state['halted']}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["check", "session", "flatten"], default="check")
    parser.add_argument("--until", help="heure de fin de ce passage, à New York (HH:MM)")
    parser.add_argument("--state-dir", default=str(STATE_DIR))
    args = parser.parse_args()
    cfg = load_config()
    client = client_from_env()
    state_dir = Path(args.state_dir)
    if args.mode == "session":
        run_session(client, cfg, state_dir, clock_time.fromisoformat(args.until) if args.until else None)
    elif args.mode == "flatten":
        memo = load_memo(state_dir)
        close_out(client, cfg, state_dir, memo, datetime.now(NY), "fermeture demandée")
        save_memo(state_dir, memo)
        return int(demo.engaged(demo.load_state(state_dir)))   # position encore là : échec
    else:
        check(client, cfg, state_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
