# Actus par action : le cours bouge-t-il après une dépêche

Historique des dépêches Alpaca croisé avec les cours à la minute de Capital.com, du 2026-07-20 au 2026-12-15 (107 jours de bourse, 1393 actions). 188819 dépêches lues, 32653 événements retenus : première dépêche d'une action cotée chez le courtier après 30 minutes de silence, publiée entre 09:30 et 14:55 à New York. Cours téléchargés pour 29551 des 29551 couples action et jour, tirés au hasard.

Tout est mesuré depuis l'heure d'arrivée, prise 90 secondes après l'heure de publication (le flux en direct livrait au pire en 87 secondes le 14/12/2026). Première réaction : mouvement des deux minutes qui suivent l'arrivée. Repère : la même action, le même jour, à une minute où c'est une autre action qui reçoit une dépêche, à plus d'une heure des siennes.

Contrôle de l'historique : 722 des 722 dépêches captées en direct (2026-12-14) s'y retrouvent, dont 722 à la même heure de publication (plus grand écart : 0 s).

## Le cours bouge-t-il

« Réagit » : première réaction de plus de 3 fois le mouvement habituel de l'action sur deux minutes. Les mouvements sont des moyennes en valeur absolue, sans sens.

| | Cas | Réagit | Réagit plus que l'écart | 5 min avant l'arrivée | Première réaction | 5 min après | 15 min après | 30 min après | 60 min après | Écart médian |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dépêches | 26088 | 26,1 % | 12,7 % | 0,232 % | 0,195 % | 0,278 % | 0,429 % | 0,547 % | 0,705 % | 0,336 % |
| Repère, sans dépêche | 56139 | 19,7 % | 10,1 % | 0,200 % | 0,152 % | 0,224 % | 0,356 % | 0,467 % | 0,608 % | 0,324 % |

## Suivre la première réaction

Entrée deux minutes après l'arrivée, dans le sens de la première réaction, seulement quand le cours a réagi. Sortie 60 minutes plus tard. Net : écart achat-vente payé une fois. « Contre » : même entrée, sens inverse. Le t compte chaque entrée comme indépendante, ce qui le flatte les jours où tout le marché bouge ensemble.

| Dépêches | Entrées | Déjà fait 5 min avant | Première réaction | Écart | Brut 60 min | Net 15 min | Net 60 min | t | Gagnants | Sans la meilleure | Contre, net 60 min | t |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Toutes les dépêches | 6754 | +0,023 % | 0,533 % | 0,504 % | +0,006 % | -0,669 % | -0,653 % | -29,4 | 29 % | -0,655 % | -0,665 % | -30,1 |
| Communiqués d'origine | 2128 | +0,065 % | 0,539 % | 0,538 % | +0,029 % | -0,699 % | -0,680 % | -18,2 | 30 % | -0,684 % | -0,738 % | -19,5 |
| Reprises | 4626 | +0,006 % | 0,531 % | 0,487 % | -0,004 % | -0,655 % | -0,641 % | -23,3 | 28 % | -0,644 % | -0,632 % | -23,3 |
| Écart de 0,5 % au plus | 3347 | +0,017 % | 0,418 % | 0,302 % | -0,012 % | -0,274 % | -0,299 % | -11,9 | 34 % | -0,302 % | -0,274 % | -10,9 |
| Première moitié des jours | 3200 | -0,014 % | 0,545 % | 0,463 % | -0,005 % | -0,611 % | -0,619 % | -18,5 | 29 % | -0,622 % | -0,608 % | -18,1 |
| Seconde moitié des jours | 3554 | +0,053 % | 0,523 % | 0,539 % | +0,017 % | -0,721 % | -0,684 % | -23,1 | 29 % | -0,688 % | -0,718 % | -24,7 |
| Réaction au-dessus de l'écart | 2563 | +0,063 % | 0,765 % | 0,321 % | +0,031 % | -0,397 % | -0,356 % | -8,5 | 38 % | -0,361 % | -0,419 % | -10,0 |
| Repère, sans dépêche | 10921 | +0,031 % | 0,467 % | 0,428 % | +0,006 % | -0,564 % | -0,574 % | -37,9 | 29 % | -0,575 % | -0,586 % | -38,4 |
| Repère, réaction au-dessus de l'écart | 4175 | +0,072 % | 0,636 % | 0,286 % | +0,028 % | -0,317 % | -0,310 % | -11,1 | 39 % | -0,314 % | -0,367 % | -13,1 |

Non compté : le glissement à l'exécution, les frais de nuit, le sens donné par le texte de la dépêche (non lu).
