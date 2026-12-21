"""Fichiers des bots et des bancs d'essai : états en JSON, journaux en CSV, bougies."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np
import pandas as pd


def read_json(path: Path, empty=None):
    """Contenu du fichier, ou `empty` ({} par défaut) s'il n'existe pas."""
    if not path.exists():
        return {} if empty is None else empty
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data, **options) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_suffix(".part")
    part.write_text(json.dumps(data, indent=1, ensure_ascii=False, **options) + "\n", encoding="utf-8")
    part.replace(path)   # d'un seul coup : un passage tué pendant l'écriture laisse l'état d'avant, entier


def append_row(path: Path, fields: list[str], row: dict) -> None:
    """Ajoute une ligne à un journal CSV, avec l'en-tête si le fichier est nouveau, et l'affiche."""
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        if new:
            writer.writeheader()
        writer.writerow(row)
    print(" | ".join(f"{k}={v}" for k, v in row.items() if v != ""))


def publish(report: Path, text: str, table_path: Path | None = None, table: pd.DataFrame | None = None) -> None:
    """Enregistre un rapport, avec son tableau s'il en a un, et l'affiche."""
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(text, encoding="utf-8")
    if table is not None and len(table):
        table_path.parent.mkdir(parents=True, exist_ok=True)
        table.round(4).to_csv(table_path, index=False)
    print(text)


def read_bars(path: Path) -> pd.DataFrame:
    """Bougies d'un fichier CSV, indexées par leur heure de début en UTC."""
    frame = pd.read_csv(path, index_col=0)
    frame.index = pd.to_datetime(frame.index, utc=True)
    return frame


def save_bars(path: Path, read) -> int:
    """Enregistre les bougies que rend `read` et les résume. Rend le nombre d'échecs : une source en panne ne bloque pas les autres."""
    name = path.name.split(".csv")[0]
    try:
        frame = read()
    except Exception as exc:
        print(f"{name}: échec ({exc})")
        return 1
    if frame.empty:
        print(f"{name}: aucune donnée")
        return 1
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, float_format="%.7g")
    spread = f", écart achat-vente médian {(frame['spread'] / frame['close']).median() * 100:.4f} %" if "spread" in frame else ""
    print(f"{name}: {len(frame)} bougies, du {frame.index[0]} au {frame.index[-1]}{spread}")
    return 0


def minute_files(folder: Path):
    """Cours à la minute téléchargés par fast/replay.py : (marché, classe d'actifs, bougies)."""
    kinds = read_json(folder / "classes.json")
    for path in sorted(folder.glob("*.csv.gz")):
        epic = path.name.removesuffix(".csv.gz")
        if kinds.get(epic):   # sinon ce n'est pas un fichier de cours : les trades du rejeu précédent sont gardés là aussi
            yield epic, kinds[epic], read_bars(path)


def days_of(index: pd.DatetimeIndex, zone: str = "UTC") -> np.ndarray:
    """Date de chaque heure dans ce fuseau, en jours depuis 1970."""
    return index.tz_convert(zone).tz_localize(None).to_numpy().astype("datetime64[D]").astype(np.int64)


def minutes_of(index: pd.DatetimeIndex) -> np.ndarray:
    """Minutes depuis 1970 (UTC), en entiers."""
    return index.tz_convert("UTC").tz_localize(None).to_numpy().astype("datetime64[m]").astype(np.int64)
