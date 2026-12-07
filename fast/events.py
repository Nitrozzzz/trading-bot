"""Étude d'événements : que fait le marché après un post public de Trump ?

Usage : python -m fast.events --mode probe

  probe  vérifie ce qui est accessible : archives publiques des posts, et
         profondeur de l'historique à la minute chez Capital.com

Lecture seule : aucun ordre.
"""

from __future__ import annotations

import argparse
import json
import os

import pandas as pd
import requests

ARCHIVES = {  # archives publiques candidates des posts Truth Social de Donald Trump
    "cnn_json": "https://ix.cnn.io/data/truth-social/truth_archive.json",
    "trumpstruth_rss": "https://trumpstruth.org/feed",
}
PROBE_DATES = ["2025-04-09 17:00", "2025-10-10 15:00", "2026-03-23 14:00", "2026-04-07 14:00", "2026-09-01 14:00", "2026-12-04 15:00"]
PROBE_MARKETS = ["US500", "OIL_CRUDE", "TSLA"]


def probe_archives() -> None:
    for name, url in ARCHIVES.items():
        try:
            response = requests.get(url, timeout=60, headers={"User-Agent": "trading-bot-research"})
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


def probe_minutes(env: dict) -> None:
    from .capital import CapitalClient

    keys = [env.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
    if not all(keys):
        print("Clé démo Capital.com absente des secrets")
        return
    client = CapitalClient(*keys)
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
    parser.add_argument("--mode", choices=["probe"], default="probe")
    parser.parse_args()
    probe_archives()
    probe_minutes(dict(os.environ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
