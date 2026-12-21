"""Rapport lisible, réécrit à chaque passage dans state/RAPPORT.md."""

from __future__ import annotations

import datetime as dt
from pathlib import Path

from .state import read_csv

MODE_LABELS = {"paper": "simulé", "demo": "démonstration", "live": "réel"}
STATUS_LABELS = {
    "filled": "exécuté", "pending": "en attente", "rejected": "refusé", "skipped": "ignoré", "error": "erreur",
}


def _eur(x: float) -> str:
    return f"{x:,.2f} €".replace(",", " ").replace(".", ",")


def _pct(x: float) -> str:
    return f"{x * 100:+.1f} %".replace(".", ",")


def write_report(
    state_dir: Path,
    now: dt.datetime,
    cfg: dict,
    state: dict,
    snapshot: dict,
    notes: list[str],
) -> str:
    """`snapshot` : par courtier, {"capital", "cash", "positions": {id: Position}, "signals", "weights"}."""
    total = sum(b["capital"] for b in snapshot.values())
    initial = state.get("initial_equity") or 0.0
    peak = state.get("peak_equity") or 0.0
    names = {a["id"]: a["name"] for s in cfg["sleeves"].values() for a in s["assets"]}

    lines = [
        "# Rapport du bot",
        "",
        f"Dernier passage : {now.strftime('%d/%m/%Y %H:%M')} UTC.",
        "",
    ]
    if state.get("halted"):
        lines += [f"Le bot est à l'arrêt : {state.get('halt_reason')}", ""]

    whole = len(snapshot) == len(cfg["sleeves"])   # une poche manque : sa valeur manque aussi, comparer ferait croire à une perte
    lines += ["| | |", "| --- | --- |", f"| Valeur {'totale' if whole else 'des comptes lus'} | {_eur(total)} |"]
    if whole and initial > 0:
        lines.append(f"| Depuis le départ ({state.get('started')}) | {_pct(total / initial - 1)} |")
    if whole and peak > 0:
        lines.append(f"| Écart au plus haut | {_pct(total / peak - 1)} |")
    stake = state.get("stake") or 0.0
    if stake > 0:
        floor = float(cfg["risk"]["kill_switch_floor"]) * stake
        lines.append(f"| Mise de référence | {_eur(stake)} |")
        lines.append(f"| Plancher du coupe-circuit | {_eur(floor)} |")
    for broker, data in snapshot.items():
        mode = MODE_LABELS.get(cfg["mode"][broker], cfg["mode"][broker])
        lines.append(f"| {broker} ({mode}) | {_eur(data['capital'])}, dont {_eur(data['cash'])} en liquidités |")
    lines.append("")

    lines += ["## Positions et signaux", "",
              "| Actif | Valeur | Poids cible | Tendance | Momentum moyen | Volatilité |",
              "| --- | --- | --- | --- | --- | --- |"]
    for broker, data in snapshot.items():
        ids = sorted(set(data["positions"]) | set(data.get("signals", {})))
        for aid in ids:
            pos = data["positions"].get(aid)
            sig = data.get("signals", {}).get(aid)
            weight = data.get("weights", {}).get(aid)
            value = _eur(pos.value) if pos else "0"
            target = f"{weight * 100:.0f} %" if weight is not None else ""
            if sig:
                trend = f"{sig['strength'] * len(sig['momentum']):.0f}/{len(sig['momentum'])}"
                score = _pct(sig["score"])
                vol = f"{sig['vol'] * 100:.0f} %"
            else:
                trend, score, vol = "historique insuffisant", "", ""
            lines.append(f"| {names.get(aid, aid)} | {value} | {target} | {trend} | {score} | {vol} |")
    lines.append("")

    journal = read_csv(state_dir / "journal.csv")[-15:]
    lines += ["## Derniers ordres", ""]
    if journal:
        lines += ["| Date | Compte | Actif | Sens | Montant | Statut | Motif |",
                  "| --- | --- | --- | --- | --- | --- | --- |"]
        for row in reversed(journal):
            side = "achat" if row["side"] == "buy" else "vente"
            detail = row["reason"] + (f" ({row['message']})" if row["message"] else "")
            lines.append(
                f"| {row['timestamp'][:10]} | {row['broker']} | {names.get(row['asset'], row['asset'])} "
                f"| {side} | {_eur(float(row['value_eur']))} | {STATUS_LABELS.get(row['status'], row['status'])} "
                f"| {detail} |"
            )
    else:
        lines.append("Aucun ordre pour l'instant.")
    lines.append("")

    if notes:
        lines += ["## Notes du passage", ""] + [f"- {n}" for n in notes] + [""]

    text = "\n".join(lines)
    state_dir.mkdir(parents=True, exist_ok=True)
    (state_dir / "RAPPORT.md").write_text(text, encoding="utf-8")
    return text
