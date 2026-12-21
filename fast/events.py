"""Étude d'événements : que fait le marché après un post public de Trump ?

Usage : python -m fast.events --mode probe|study|latency [--hours 5.5]

  probe  vérifie ce qui est accessible : archives publiques des posts, et
         profondeur de l'historique à la minute chez Capital.com
  study  mesure, pour chaque post depuis le 20 janvier 2025, le mouvement du
         marché avant le post, dans les deux premières minutes, puis dans
         l'heure qui suit ; compare avec les mêmes heures d'autres jours
  latency  relit les sources gratuites de posts pendant quelques heures et note,
         pour chaque nouveau post, combien de temps après sa publication il y
         apparaît : c'est le retard qu'aurait un bot qui s'en servirait

Question posée : un bot qui lit le post une à deux minutes après sa
publication, et qui suit le sens de la première réaction du marché, gagne-t-il
quelque chose une fois l'écart achat-vente payé ?

Lecture seule : aucun ordre.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from pathlib import Path
from xml.etree import ElementTree

import numpy as np
import pandas as pd
import requests

from .backtest import num, pct
from .capital import client_from_env

ARCHIVES = {  # archives publiques candidates des posts Truth Social de Donald Trump
    "cnn_json": "https://ix.cnn.io/data/truth-social/truth_archive.json",
    "trumpstruth_rss": "https://trumpstruth.org/feed",
}
PROBE_DATES = ["2025-04-09 17:00", "2025-10-10 15:00", "2026-03-23 14:00", "2026-04-07 14:00", "2026-09-01 14:00", "2026-12-04 15:00"]
PROBE_MARKETS = ["US500", "OIL_CRUDE", "TSLA"]


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "evenements"
OUT = ROOT / "RESULTATS-evenements.md"
OUT_LATENCY = ROOT / "RESULTATS-retard-sources.md"
AGENT = {"User-Agent": "trading-bot-research"}
POLL = 60          # secondes entre deux lectures d'une source
POLL_HEAVY = 300   # pour une source qui renvoie tout son contenu à chaque lecture
START = "2025-01-20"
MARKETS = {"US500": "US 500", "US100": "US Tech 100", "OIL_CRUDE": "Pétrole WTI", "GOLD": "Or", "EURUSD": "EUR/USD", "BTCUSD": "Bitcoin"}
HORIZONS = (5, 15, 30, 60)
BURST_GAP = pd.Timedelta(minutes=15)   # des posts plus rapprochés comptent pour un seul événement
LOGIN_WAITS = (3, 8, 20, 45)
REACTION = 3.0                         # « le marché a réagi » : mouvement de plus de 3 fois le mouvement médian habituel
THEMES = {
    "Droits de douane, commerce": r"tariff|trade deal|china|chinese|import|reciprocal",
    "Pétrole, énergie, Iran": r"\boil\b|opec|iran|energy|gasoline|drill",
    "Fed, taux, dollar": r"\bfed\b|powell|interest rate|rate cut|dollar|inflation",
    "Bourse, crypto": r"stock market|dow\b|nasdaq|s&p|bitcoin|crypto",
}


PLACEHOLDER = re.compile(r"^(\w+ )?post from [a-z]+ \d{1,2}, \d{4}$", re.IGNORECASE)


def plain(markup: str | None) -> str:
    """Texte d'un contenu HTML, espaces resserrés."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup or ""))).strip()


def load_posts(url: str = ARCHIVES["cnn_json"], start: str = START, raw: list | None = None) -> pd.DataFrame:
    """Posts datés (UTC), texte nettoyé, un seul par rafale de posts rapprochés."""
    rows = raw if raw is not None else requests.get(url, timeout=120, headers=AGENT).json()
    frame = pd.DataFrame({
        "id": [str(r.get("id")) for r in rows],
        "time": pd.to_datetime([r.get("created_at") for r in rows], utc=True, errors="coerce"),
        "text": [plain(r.get("content")) for r in rows],
    }).dropna(subset=["time"])
    frame = frame[(frame["time"] >= pd.Timestamp(start, tz="UTC")) & (frame["text"].str.len() >= 20)]
    frame = frame.sort_values("time").reset_index(drop=True)
    first = frame["time"].diff().isna() | (frame["time"].diff() >= BURST_GAP)
    frame["burst"] = first.cumsum()
    sizes = frame.groupby("burst")["id"].transform("size")
    return frame[first].assign(posts=sizes[first]).drop(columns="burst").reset_index(drop=True)


def measure(times: pd.Series, bars: pd.DataFrame) -> pd.DataFrame:
    """Mouvements autour de chaque instant, lus sur des bougies d'une minute.

    pre30, pre5 : avant la minute du post. r1 : de juste avant le post jusqu'à
    l'entrée, une à deux minutes après. c5 à c60 : de l'entrée jusqu'à 5 à 60
    minutes plus tard. Vide quand le marché ne cote pas à ce moment-là."""
    price = bars["close"]
    price.index = price.index + pd.Timedelta(minutes=1)  # la clôture d'une bougie est le prix à la minute suivante
    spread = (bars["spread"] / bars["close"]).set_axis(price.index)
    minute = pd.DatetimeIndex(times).floor("min")

    def at(offset: int) -> np.ndarray:
        return price.reindex(minute + pd.Timedelta(minutes=offset), method="ffill", tolerance=pd.Timedelta(minutes=2)).to_numpy()

    before, entry = at(0), at(2)
    out = pd.DataFrame({"pre30": before / at(-30) - 1, "pre5": before / at(-5) - 1, "r1": entry / before - 1})
    for k in HORIZONS:
        out[f"c{k}"] = at(2 + k) / entry - 1
    out["spread"] = spread.reindex(minute + pd.Timedelta(minutes=2), method="ffill", tolerance=pd.Timedelta(minutes=2)).to_numpy()
    return out


def placebo_times(times: pd.Series, rng: np.random.Generator) -> pd.Series:
    """Mêmes heures, un à cinq jours ouvrés plus tôt ou plus tard : le repère sans post."""
    shifts = rng.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5], size=len(times))
    return pd.Series([t + pd.offsets.BDay(int(k)) for t, k in zip(times, shifts)])


def follow(frame: pd.DataFrame, threshold: float) -> dict:
    """Suivre le sens de la première réaction, pour les instants où le marché a réagi."""
    hit = frame[frame["r1"].abs() > threshold].dropna(subset=["c60"])
    row = {"n": int(len(hit))}
    if len(hit) < 5:
        return row
    side = np.sign(hit["r1"])
    row["pre5"] = float((side * hit["pre5"]).mean())
    row["r1"] = float(hit["r1"].abs().mean())
    row["spread"] = float(hit["spread"].median())
    for k in HORIZONS:
        net = side * hit[f"c{k}"] - hit["spread"]
        row[f"c{k}"] = float((side * hit[f"c{k}"]).mean())
        row[f"net{k}"] = float(net.mean())
        row[f"t{k}"] = float(net.mean() / net.std(ddof=1) * np.sqrt(len(net))) if net.std(ddof=1) > 0 else 0.0
        row[f"win{k}"] = float((net > 0).mean())
    last = side * hit[f"c{HORIZONS[-1]}"] - hit["spread"]
    row["sans_meilleure"] = float(last.sort_values().iloc[:-1].mean())  # une seule entrée ne doit pas faire le résultat
    return row


def summarize(posts: pd.DataFrame, placebo: pd.DataFrame) -> list[dict]:
    results = []
    subsets = {"Tous les posts": posts.index}
    subsets.update({name: posts.index[posts["text"].str.contains(pattern, case=False, regex=True)] for name, pattern in THEMES.items()})
    for epic, label in MARKETS.items():
        cols = [c for c in posts.columns if c.startswith(f"{epic}_")]
        if not cols:
            continue
        cut = len(epic) + 1  # le nom du marché peut contenir un tiret bas (OIL_CRUDE)
        real = posts[cols].rename(columns=lambda c: c[cut:])
        fake = placebo[cols].rename(columns=lambda c: c[cut:])
        usual = float(fake["r1"].abs().median())
        if not usual > 0:
            continue
        threshold = REACTION * usual
        for name, index in subsets.items():
            quoted = real.loc[index].dropna(subset=["r1"])
            results.append({"market": label, "subset": name, "quoted": int(len(quoted)), "usual": usual,
                            "share": float((quoted["r1"].abs() > threshold).mean()) if len(quoted) else 0.0,
                            "placebo_share": float((fake["r1"].dropna().abs() > threshold).mean()),
                            "post": follow(real.loc[index], threshold), "placebo": follow(fake, threshold)})
    return results


def to_markdown(results: list[dict], posts: pd.DataFrame) -> str:
    missing = [label for label in MARKETS.values() if label not in {r["market"] for r in results}]
    lines = [
        "# Que reste-t-il à prendre après un post de Trump ?",
        "",
        f"{len(posts)} événements du {posts['time'].min():%d/%m/%Y} au {posts['time'].max():%d/%m/%Y} : les posts Truth Social de Donald Trump "
        "(archive publique tenue par CNN), en comptant pour un seul événement les posts publiés à moins de 15 minutes d'intervalle. "
        "Cours à la minute de Capital.com.",
        "",
        "Le bot simulé lit le post et entre une à deux minutes après sa publication, dans le sens où le marché vient de bouger. "
        f"Il n'entre que si ce premier mouvement dépasse {num(REACTION, 0)} fois le mouvement habituel sur deux minutes. "
        "Le résultat net déduit l'écart achat-vente mesuré à ce moment-là. "
        "Le repère refait la même mesure aux mêmes heures, d'autres jours, sans post.",
        "",
    ]
    for market in dict.fromkeys(r["market"] for r in results):
        rows = [r for r in results if r["market"] == market]
        lines += [f"## {market}", "",
                  f"Mouvement habituel sur deux minutes : {num(rows[0]['usual'] * 100, 3)} %. "
                  f"Part des instants sans post où le marché « réagit » quand même : {num(rows[0]['placebo_share'] * 100)} %.", "",
                  "| Posts | Événements cotés | Part avec réaction | Entrées | Déjà bougé 5 min avant | Première réaction | Net à 15 min | Net à 60 min | Sans la meilleure entrée | Gagnants à 60 min | t à 60 min |",
                  "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for r in rows + [{**rows[0], "subset": "Repère sans post", "quoted": None, "share": rows[0]["placebo_share"], "post": rows[0]["placebo"]}]:
            f = r["post"]
            if f.get("n", 0) < 5:
                lines.append(f"| {r['subset']} | {r['quoted'] if r['quoted'] is not None else ''} | {num(r['share'] * 100)} % | {f.get('n', 0)} | trop peu | | | | | | |")
                continue
            lines.append(
                f"| {r['subset']} | {r['quoted'] if r['quoted'] is not None else ''} | {num(r['share'] * 100)} % | {f['n']} | {pct(f['pre5'], 3)} | "
                f"{num(f['r1'] * 100, 3)} % | {pct(f['net15'], 3)} | {pct(f['net60'], 3)} | {pct(f['sans_meilleure'], 3)} | {f['win60'] * 100:.0f} % | {num(f['t60'])} |"
            )
        lines.append("")
    lines += [
        "## Lecture",
        "",
        "- « Déjà bougé 5 min avant » : mouvement dans le sens de la réaction avant même le post. Positif = le marché avait commencé avant.",
        "- « Net » : gain moyen par entrée en suivant la première réaction, écart achat-vente déduit. Négatif = arriver après le post fait perdre.",
        "- « Sans la meilleure entrée » : le net à 60 min une fois retirée la meilleure entrée. S'il s'effondre, le résultat tient à un seul post.",
        "- Comparer chaque ligne au repère sans post : si le repère donne la même chose, le post n'apporte rien.",
        "- Le sens est donné par le marché, pas par une lecture du texte. Une IA qui lirait le post pourrait choisir autrement, ce test ne le mesure pas.",
        "",
    ]
    if missing:
        lines += [f"Non mesuré (cours à la minute non obtenus) : {', '.join(missing)}.", ""]
    return "\n".join(lines)


def minute_bars(epic: str, start: pd.Timestamp, end: pd.Timestamp) -> pd.DataFrame:
    client = client_from_env()
    try:
        for wait in LOGIN_WAITS:  # l'ouverture de session est limitée à une par seconde : on réessaie
            try:
                client.login()
                break
            except Exception:
                time.sleep(wait)
        frame = client.candles(epic, "MINUTE", start, end)
    except Exception as exc:  # un marché en panne ne doit pas faire perdre les autres
        print(f"{epic}: échec ({exc})")
        return pd.DataFrame(columns=["close", "spread"])
    print(f"{epic}: {len(frame)} bougies d'une minute, du {frame.index[0] if len(frame) else None} au {frame.index[-1] if len(frame) else None}")
    return frame


def study() -> int:
    client_from_env()   # sans clé, on s'arrête avant de télécharger les posts
    posts = load_posts()
    print(f"{len(posts)} événements depuis le {START}")
    placebo = pd.DataFrame({"time": placebo_times(posts["time"], np.random.default_rng(7))})
    start = posts["time"].min().floor("D") - pd.Timedelta(days=8)
    end = pd.Timestamp.now(tz="UTC").floor("h")
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "minutes").mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=2) as pool:  # une session par marché, loin de la limite de 10 requêtes par seconde
        frames = dict(zip(MARKETS, pool.map(lambda epic: minute_bars(epic, start, end), MARKETS)))
    for epic, bars in frames.items():
        if bars.empty:
            continue
        bars[["close", "spread"]].to_csv(DATA / "minutes" / f"{epic}.csv.gz", float_format="%.7g")
        for target in (posts, placebo):
            measured = measure(target["time"], bars.copy()).add_prefix(f"{epic}_")
            for column in measured:
                target[column] = measured[column].to_numpy()
    posts.assign(text=posts["text"].str.slice(0, 200)).to_csv(DATA / "posts_trump.csv", index=False, float_format="%.6g")
    placebo.to_csv(DATA / "repere.csv", index=False, float_format="%.6g")
    text = to_markdown(summarize(posts, placebo), posts)
    OUT.write_text(text, encoding="utf-8")
    print(text)
    return 0


def feed_posts(content: bytes) -> list[dict]:
    """Posts du flux RSS, du plus ancien au plus récent : identifiant, heure (UTC), texte."""
    posts = []
    for item in ElementTree.fromstring(content).iter("item"):
        raw = ElementTree.tostring(item, encoding="unicode")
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


def feed_items(name: str, response) -> dict[str, pd.Timestamp]:
    """Identifiant du post -> heure de publication annoncée par la source."""
    if name.endswith("json"):
        return {str(r["id"]): pd.Timestamp(r["created_at"]).tz_convert("UTC")
                for r in response.json() if r.get("id") and r.get("created_at")}
    return {post["id"]: post["time"] for post in feed_posts(response.content)}


def latency(hours: float, sources: dict | None = None, get=requests.get, sleep=time.sleep,
            now=lambda: pd.Timestamp.now(tz="UTC")) -> pd.DataFrame:
    """Relit les sources et note quand chaque nouveau post y apparaît pour la première fois.
    Les posts déjà présents à la première lecture ne comptent pas. Lecture conditionnelle
    (ETag, Last-Modified) : une source inchangée ne renvoie pas son contenu."""
    sources = sources or ARCHIVES
    end = now() + pd.Timedelta(hours=hours)
    seen: dict[str, set | None] = {name: None for name in sources}
    cache: dict[str, dict] = {name: {} for name in sources}
    period = {name: POLL for name in sources}
    due = {name: now() for name in sources}
    official: dict[str, pd.Timestamp] = {}   # heure donnée par l'archive JSON, qui recopie celle de Truth Social
    rows = []
    while now() < end:
        for name, url in sources.items():
            moment = now()
            if moment < due[name]:
                continue
            due[name] = moment + pd.Timedelta(seconds=period[name])
            try:
                response = get(url, timeout=60, headers={**AGENT, **cache[name]})
            except Exception as exc:
                print(f"{name}: lecture ratée ({type(exc).__name__})")
                continue
            if response.status_code == 304:
                continue
            if response.status_code != 200:
                print(f"{name}: HTTP {response.status_code}")
                continue
            conditional = bool(cache[name])
            cache[name] = conditions(response)
            try:
                items = feed_items(name, response)
            except Exception as exc:
                print(f"{name}: contenu illisible ({type(exc).__name__})")
                continue
            if name.endswith("json"):
                official.update(items)
            if seen[name] is None:
                seen[name] = set(items)
                print(f"{name}: {len(items)} posts à la première lecture, le plus récent du {max(items.values()) if items else None}, "
                      f"lecture conditionnelle {'possible' if cache[name] else 'impossible'}")
                if not cache[name]:
                    period[name] = POLL_HEAVY if len(response.content) > 1_000_000 else POLL
                continue
            fresh = set(items) - seen[name]
            if not fresh and conditional and len(response.content) > 1_000_000:
                period[name] = POLL_HEAVY   # la source renvoie tout malgré la lecture conditionnelle : on espace
            for key in sorted(fresh):
                rows.append({"source": name, "id": key, "created_at": items[key], "first_seen": moment})
                print(f"{name}: nouveau post {key}, daté de {items[key]:%H:%M:%S}, vu à {moment:%H:%M:%S}")
            seen[name] |= set(items)
        sleep(10)
    frame = pd.DataFrame(rows, columns=["source", "id", "created_at", "first_seen"])
    if len(frame):
        frame["created_at"] = [official.get(key, when) for key, when in zip(frame["id"], frame["created_at"])]
        frame["delay_s"] = (frame["first_seen"] - frame["created_at"]).dt.total_seconds().round()
    else:
        frame["delay_s"] = []
    return frame


def latency_markdown(frame: pd.DataFrame, hours: float, start: pd.Timestamp) -> str:
    lines = ["# Retard des sources gratuites de posts", "",
             f"Dernière écoute : {num(hours, 1)} h à partir du {start:%d/%m/%Y %H:%M} UTC. Le tableau compte toutes les écoutes. "
             f"Chaque source est relue toutes les {POLL} secondes "
             f"(toutes les {POLL_HEAVY} secondes si elle renvoie tout son contenu à chaque fois). "
             "Le retard est le temps entre l'heure de publication du post et le moment où il apparaît dans la source.", ""]
    if frame.empty:
        return "\n".join(lines + ["Aucun nouveau post pendant les écoutes : rien à mesurer.", ""])
    lines += ["| Source | Nouveaux posts | Retard le plus court | Retard médian | Retard le plus long | Vus en moins de 2 min | Vus en moins de 5 min |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    for name, part in frame.groupby("source"):
        d = part["delay_s"]
        lines.append(f"| {name} | {len(d)} | {d.min() / 60:.1f} min | {d.median() / 60:.1f} min | {d.max() / 60:.1f} min | "
                     f"{(d < 120).mean() * 100:.0f} % | {(d < 300).mean() * 100:.0f} % |")
    return "\n".join(lines + [""])


def run_latency(hours: float) -> int:
    start = pd.Timestamp.now(tz="UTC")
    frame = latency(hours)
    DATA.mkdir(parents=True, exist_ok=True)
    path = DATA / "retard.csv"
    frame.to_csv(path, mode="a", header=not path.exists(), index=False)
    print(f"{len(frame)} nouveaux posts pendant cette écoute")
    text = latency_markdown(pd.read_csv(path), hours, start)   # toutes les écoutes, pas seulement la dernière
    OUT_LATENCY.write_text(text, encoding="utf-8")
    print(text)
    return 0


def probe_archives() -> None:
    for name, url in ARCHIVES.items():
        try:
            response = requests.get(url, timeout=60, headers=AGENT)
        except Exception as exc:
            print(f"{name}: échec ({exc})")
            continue
        size = len(response.content)
        print(f"{name}: HTTP {response.status_code}, {size} octets, type {response.headers.get('content-type')}")
        if response.status_code != 200:
            continue
        try:
            data = response.json()
        except ValueError:
            print(f"{name}: début du contenu : {response.text[:300]!r}")
            continue
        rows = data if isinstance(data, list) else data.get("posts") or data.get("data") or []
        print(f"{name}: {len(rows)} entrées, champs : {sorted(rows[0]) if rows else None}")
        if rows:
            dates = sorted(str(r.get("created_at") or r.get("date") or "") for r in rows)
            print(f"{name}: du {dates[0]} au {dates[-1]}")
            print(f"{name}: exemple : {json.dumps(rows[-1], ensure_ascii=False)[:400]}")


def probe_minutes() -> None:
    client = client_from_env()
    for epic in PROBE_MARKETS:
        for resolution in ("MINUTE", "MINUTE_5"):
            found = []
            for stamp in PROBE_DATES:
                start = pd.Timestamp(stamp, tz="UTC")
                frame = client.candles(epic, resolution, start, start + pd.Timedelta(hours=2))
                found.append(f"{stamp[:10]}: {len(frame)}")
            client.misses = {}
            print(f"{epic} {resolution} (bougies sur 2 heures) : " + " | ".join(found))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["probe", "study", "latency"], default="probe")
    parser.add_argument("--hours", type=float, default=5.5, help="durée de l'écoute en mode latency")
    args = parser.parse_args()
    if args.mode == "study":
        return study()
    if args.mode == "latency":
        return run_latency(args.hours)
    probe_archives()
    probe_minutes()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
