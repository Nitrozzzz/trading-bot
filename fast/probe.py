"""Sonde de l'historique des cours : rejoue la lecture de bougies qu'un bot a faite à un instant donné.

Usage : python -m fast.probe --epic GOLD --at 2026-12-11T17:00:10,2026-12-11T17:00:44 [--days 35]

En direct : --at live:20:MINUTE (vingt lectures, une après chaque clôture de bougie d'une minute).

Lecture seule, aucun ordre, aucun compte. Pour chaque instant (UTC), la même demande que le bot complet
(35 jours de bougies de 30 minutes, fenêtre par fenêtre) : ce que le serveur rend pour chaque fenêtre et
les bougies des douze dernières heures. Sert à comprendre une décision prise sur un historique incomplet.
"""

from __future__ import annotations

import argparse
import os
import time

import pandas as pd

from .capital import MAX_BARS, RESOLUTION_MINUTES, CapitalClient


def windows(client, epic: str, resolution: str, end: pd.Timestamp, days: int, size: int = 900) -> list[dict]:
    """Chaque fenêtre de la lecture : ses bornes et les heures des bougies rendues."""
    step, cursor, found = pd.Timedelta(minutes=RESOLUTION_MINUTES[resolution]), end - pd.Timedelta(days=days), []
    while cursor < end:
        stop = min(cursor + step * size, end)
        data = client._get(f"/api/v1/prices/{epic}", {"resolution": resolution, "max": MAX_BARS, "from": f"{cursor:%Y-%m-%dT%H:%M:%S}",
                                                      "to": f"{stop:%Y-%m-%dT%H:%M:%S}"}, empty_statuses=(400, 404))
        stamps = [item["snapshotTimeUTC"] for item in (data or {}).get("prices", [])]
        found.append({"de": f"{cursor:%m-%d %H:%M:%S}", "a": f"{stop:%m-%d %H:%M:%S}", "bougies": len(stamps), "vide": client.last_miss if data is None else "",
                      "premiere": stamps[0][5:16] if stamps else "", "derniere": stamps[-1][5:16] if stamps else "", "heures": stamps})
        cursor = stop
    return found


def live(client, epic: str, resolution: str, reads: int, wait=time.sleep, say=print) -> list[int]:
    """Lectures en direct, cinq secondes après chaque clôture de bougie, comme les bots : combien de bougies de la réponse
    ont un cours acheteur au-dessus du vendeur. Le 14 décembre 2026, une lecture sur six rendait pour chaque bougie la
    moyenne de sa clôture et de celle de sa voisine : les deux côtés du prix décalés d'une bougie l'un par rapport à l'autre."""
    step, found = pd.Timedelta(minutes=RESOLUTION_MINUTES[resolution]), []
    for _ in range(reads):
        now = pd.Timestamp.now(tz="UTC")
        wait((now.ceil(step) - now).total_seconds() + 5)
        end = pd.Timestamp.now(tz="UTC").floor("s") - pd.Timedelta(seconds=5)
        data = client._get(f"/api/v1/prices/{epic}", {"resolution": resolution, "max": MAX_BARS, "from": f"{end - step * 900:%Y-%m-%dT%H:%M:%S}",
                                                      "to": f"{end:%Y-%m-%dT%H:%M:%S}"}, empty_statuses=(400, 404))
        closes = [(item["snapshotTimeUTC"][11:16], (item.get("closePrice") or {}).get("bid"), (item.get("closePrice") or {}).get("ask"))
                  for item in (data or {}).get("prices", [])]
        found.append(sum(1 for _, bid, ask in closes if bid is not None and ask is not None and ask < bid))
        say(f"{epic} {resolution} | lu à {pd.Timestamp.now(tz='UTC'):%H:%M:%S} | {len(closes)} bougies, {found[-1]} croisées | dernières (heure, acheteur, vendeur) : {closes[-3:]}")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--epic", required=True)
    parser.add_argument("--at", required=True, help="instants UTC, séparés par des virgules")
    parser.add_argument("--resolution", default="MINUTE_30")
    parser.add_argument("--days", type=int, default=35)
    args = parser.parse_args()
    keys = [os.environ.get(k) for k in ("CAPITAL_API_KEY", "CAPITAL_IDENTIFIER", "CAPITAL_API_PASSWORD")]
    if not all(keys):
        print("Clé démo Capital.com absente des secrets")
        return 1
    client = CapitalClient(*keys)
    if args.at.startswith("live"):   # live:20:MINUTE : vingt lectures en direct, une par clôture de bougie d'une minute
        _, reads, *resolution = args.at.split(":")
        live(client, args.epic, resolution[0] if resolution else args.resolution, int(reads))
        return 0
    for text in args.at.split(","):
        end = pd.Timestamp(text.strip(), tz="UTC")
        found = windows(client, args.epic, args.resolution, end, args.days)
        print(args.epic, "| lecture rejouée à", f"{end:%Y-%m-%d %H:%M:%S}", "UTC")
        for row in found:
            print("   fenêtre", {k: v for k, v in row.items() if k != "heures"})
        recent = sorted({stamp for row in found for stamp in row["heures"] if pd.Timestamp(stamp, tz="UTC") >= end - pd.Timedelta(hours=12)})
        print("   bougies des 12 dernières heures :", len(recent), [stamp[11:16] for stamp in recent])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
