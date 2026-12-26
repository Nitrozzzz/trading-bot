"""Audit d'un compte démo : ce que le compte dit lui-même de quelques marchés nommés.

Usage : python -m fast.audit --account regles|explorateur --epics ON,SMH [--hours 24] [--close]

Lecture : positions ouvertes, ordres passés et mouvements d'argent sur ces marchés.
Avec --close, les positions ouvertes sur ces marchés sont fermées. C'est un geste
explicite : un bot ne ferme jamais seul une position qui n'est pas dans son journal.
Chez IG l'explorateur partage le compte des bots à règles : les deux noms lisent alors le
même compte, et --close ferme les positions de ces marchés quel que soit le bot qui les tient.

Les journaux d'exécution sont publics : seuls les marchés nommés sont montrés, jamais
le solde ni les autres positions du compte.
"""

from __future__ import annotations

import argparse

from fast import explore
from fast.capital import CapitalError, chosen_account
from fast.ig import client_from_env


def short(deal_id) -> str:
    """Fin d'un numéro d'ordre (le début est le même pour tous) : assez pour relier deux lignes entre elles."""
    return str(deal_id or "")[-8:]


def account_for(name: str) -> str | None:
    """Empreinte du compte nommé : celui des bots à règles, ou celui de l'explorateur quand il en a un à lui."""
    return (explore.load_config().get("account") if name == "explorateur" else None) or chosen_account()


def held(client, epics: set[str]) -> list[dict]:
    return [p for p in client.positions() if (p.get("market") or {}).get("epic") in epics]


def position_line(item: dict) -> dict:
    pos, market = item.get("position") or {}, item.get("market") or {}
    return {"marche": market.get("epic"), "sens": pos.get("direction"), "taille": pos.get("size"), "prix": pos.get("level"),
            "stop": pos.get("stopLevel"), "ouverte_utc": pos.get("createdDateUTC"), "ordre": short(pos.get("dealId"))}


def activity_line(row: dict) -> dict:
    details = row.get("details") or {}
    actions = [(a.get("actionType"), short(a.get("affectedDealId"))) for a in details.get("actions") or []]
    return {"heure_utc": row.get("dateUTC"), "marche": row.get("epic"), "type": row.get("type"), "statut": row.get("status"),
            "source": row.get("source"), "ordre": short(row.get("dealId")), "sens": details.get("direction"),
            "taille": details.get("size"), "prix": details.get("level"), "actions": actions}


def report(client, epics: set[str], hours: float = 24.0, say=print) -> dict:
    """Positions, ordres et mouvements d'argent du compte sur les marchés nommés."""
    everything = client.positions()
    mine = [p for p in everything if (p.get("market") or {}).get("epic") in epics]
    say(f"Positions ouvertes sur ces marchés : {len(mine)} (autres marchés : {len(everything) - len(mine)})")
    for item in mine:
        say("  ", position_line(item))
    rows = sorted((r for r in client.activity(int(hours * 3600)) if r.get("epic") in epics), key=lambda r: r.get("dateUTC", ""))
    say(f"Ordres des {hours:g} dernières heures sur ces marchés : {len(rows)}")
    if rows:
        say("   champs :", sorted(rows[0]), "| détails :", sorted(rows[0].get("details") or {}))
    for row in rows:
        say("  ", activity_line(row))
    names = set(epics)
    for epic in epics:
        try:
            names.add(((client.market(epic).get("instrument") or {}).get("name")))
        except CapitalError:
            pass
    moves = [t for t in client.transactions(int(hours * 3600)) if t.get("instrumentName") in names and t.get("transactionType") == "TRADE"]
    say(f"Résultats encaissés sur ces marchés : {len(moves)}")
    if moves:
        say("   champs :", sorted(moves[0]))
    for row in sorted(moves, key=lambda t: t.get("dateUtc", "")):
        say("  ", {"heure_utc": row.get("dateUtc"), "marche": row.get("instrumentName"), "montant": row.get("size"),
                    "devise": row.get("currency"), "note": row.get("note"), "ordre": short(row.get("dealId"))})
    return {"positions": len(mine), "ordres": len(rows), "resultats": len(moves)}


def close(client, epics: set[str], say=print) -> int:
    """Ferme les positions ouvertes sur les marchés nommés. Rend le nombre de positions encore ouvertes."""
    for item in held(client, epics):
        line = position_line(item)
        try:
            confirm = client.close_position(item["position"]["dealId"])
        except Exception as exc:   # coupure réseau comprise : les autres positions doivent quand même se fermer
            say("fermeture ratée", line["marche"], ":", exc)
            continue
        say("fermeture", line, "->", {k: confirm.get(k) for k in ("dealStatus", "status", "reason", "rejectReason", "level", "source")},
            "| ordres touchés :", [(a.get("status"), short(a.get("dealId"))) for a in confirm.get("affectedDeals") or []])
    left = held(client, epics)
    say(f"Positions encore ouvertes sur ces marchés : {len(left)}")
    return len(left)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--account", choices=["regles", "explorateur"], required=True)
    parser.add_argument("--epics", required=True, help="marchés à regarder, séparés par des virgules")
    parser.add_argument("--hours", type=float, default=24.0)
    parser.add_argument("--close", action="store_true", help="ferme les positions ouvertes sur ces marchés")
    args = parser.parse_args()
    epics = {e.strip() for e in args.epics.split(",") if e.strip()}
    client = client_from_env(account=account_for(args.account))
    print("Compte :", client.active_account(), "| marchés :", sorted(epics))
    left = close(client, epics) if args.close else 0
    report(client, epics, args.hours)
    return int(left > 0)   # fermeture demandée, position encore ouverte : échec


if __name__ == "__main__":
    raise SystemExit(main())
