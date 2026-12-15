# Actus par action : le cours bouge-t-il après une dépêche

Historique des dépêches Alpaca croisé avec les cours à la minute de Capital.com, du 2026-12-14 au 2026-12-15 (2 jours de bourse, 392 actions). 3852 dépêches lues, 688 événements retenus : première dépêche d'une action cotée chez le courtier après 30 minutes de silence, publiée entre 09:30 et 14:55 à New York. Cours téléchargés pour 575 des 631 couples action et jour, tirés au hasard.

Tout est mesuré depuis l'heure d'arrivée, prise 90 secondes après l'heure de publication (le flux en direct livrait au pire en 87 secondes le 14/12/2026). Première réaction : mouvement des deux minutes qui suivent l'arrivée. Repère : la même action, le même jour, à une minute où c'est une autre action qui reçoit une dépêche, à plus d'une heure des siennes.

Contrôle de l'historique : 722 des 722 dépêches captées en direct (2026-12-14) s'y retrouvent, dont 722 à la même heure de publication (plus grand écart : 0 s).

## Le cours bouge-t-il

« Réagit » : première réaction de plus de 3 fois le mouvement habituel de l'action sur deux minutes. Les mouvements sont des moyennes en valeur absolue, sans sens.

| | Cas | Réagit | 5 min avant l'arrivée | Première réaction | 5 min après | 15 min après | 30 min après | 60 min après | Écart médian |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dépêches | 518 | 24,5 % | 0,297 % | 0,170 % | 0,250 % | 0,397 % | 0,519 % | 0,706 % | 0,377 % |
| Repère, sans dépêche | 1115 | 17,0 % | 0,206 % | 0,126 % | 0,210 % | 0,346 % | 0,445 % | 0,603 % | 0,345 % |

## Suivre la première réaction

Entrée deux minutes après l'arrivée, dans le sens de la première réaction, seulement quand le cours a réagi. Sortie 60 minutes plus tard. Net : écart achat-vente payé une fois. « Contre » : même entrée, sens inverse. Le t compte chaque entrée comme indépendante, ce qui le flatte les jours où tout le marché bouge ensemble.

| Dépêches | Entrées | Déjà fait 5 min avant | Première réaction | Écart | Brut 60 min | Net 15 min | Net 60 min | t | Gagnants | Sans la meilleure | Contre, net 60 min | t |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Toutes les dépêches | 126 | -0,028 % | 0,463 % | 0,558 % | +0,026 % | -0,829 % | -0,739 % | -6,5 | 21 % | -0,781 % | -0,791 % | -6,7 |
| Communiqués d'origine | 46 | -0,127 % | 0,588 % | 0,672 % | +0,000 % | -0,900 % | -0,869 % | -4,5 | 22 % | -0,937 % | -0,869 % | -4,7 |
| Reprises | 80 | +0,020 % | 0,391 % | 0,544 % | +0,040 % | -0,789 % | -0,665 % | -4,8 | 20 % | -0,730 % | -0,745 % | -4,9 |
| Écart de 0,5 % au plus | 53 | -0,086 % | 0,359 % | 0,335 % | -0,077 % | -0,260 % | -0,424 % | -3,1 | 25 % | -0,475 % | -0,270 % | -2,0 |
| Première moitié des jours | 51 | +0,083 % | 0,515 % | 0,525 % | -0,103 % | -0,863 % | -0,873 % | -5,4 | 20 % | -0,926 % | -0,668 % | -4,4 |
| Seconde moitié des jours | 75 | -0,130 % | 0,428 % | 0,617 % | +0,113 % | -0,807 % | -0,648 % | -4,1 | 21 % | -0,718 % | -0,874 % | -5,2 |
| Repère, sans dépêche | 186 | +0,127 % | 0,403 % | 0,514 % | -0,277 % | -0,714 % | -0,991 % | -10,0 | 19 % | -1,008 % | -0,436 % | -4,4 |

Non compté : le glissement à l'exécution, les frais de nuit, le sens donné par le texte de la dépêche (non lu).
