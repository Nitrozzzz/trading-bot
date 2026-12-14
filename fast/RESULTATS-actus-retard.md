# Actus par action : quel flux sort l'info en premier

Écoute du 14/12/2026 12:04 au 17:34 UTC. Deux flux gratuits : Alpaca (flux en direct, toutes les actions) et Finnhub (une lecture par minute de 20 actions très traitées). Reçues : 722 dépêches d'Alpaca, 320 de Finnhub. Le texte des dépêches n'est pas gardé.

Le retard est l'heure de réception moins l'heure de publication donnée par le flux. Pour Finnhub il contient jusqu'à une minute d'attente entre deux lectures.

## Retard par flux

| Flux | Dépêches | Retard au milieu | 9 sur 10 sous | Sous une minute |
|---|---:|---:|---:|---:|
| alpaca | 722 | 51 s | 75 s | 68 % |
| finnhub | 320 | 105 min | 9,9 h | 0 % |

## Retard par source

| Flux | Source | Dépêches | Retard au milieu | 9 sur 10 sous | Sous une minute |
|---|---|---:|---:|---:|---:|
| alpaca | fiscal.ai | 722 | 51 s | 75 s | 68 % |
| finnhub | Yahoo | 241 | 86 min | 2,4 h | 0 % |
| finnhub | SeekingAlpha | 13 | 5,4 h | 5,4 h | 0 % |
| finnhub | Benzinga | 61 | 9,1 h | 21,9 h | 0 % |

## Qui annonce un événement le premier

Sur les 20 actions suivies par les deux flux. Un événement s'ouvre à la première dépêche d'une action restée 30 minutes sans dépêche. Dépêches reçues sur ces actions : alpaca 11, finnhub 320. Un flux qui parle peu de ces actions ouvre peu d'événements : ce tableau dit qui en parle, le retard ci-dessus dit qui est rapide.

| Premier flux | Événements | L'autre flux a suivi | Avance au milieu |
|---|---:|---:|---:|
| alpaca | 2 | 1 | 15,6 min |
| finnhub | 58 | 9 | 20,6 min |
