# Exploration : ce que donnent les idées

Du 26/12/2026 20:00 au 26/12/2026 22:00 (heure de Paris) : 6 trades sur 1 marchés, 0 passés en ordres réels sur le compte démo.

Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant 30 essais. « À couper » : t de -2,0 ou moins. « À confirmer » : t de 2,0 ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.

## Par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rattrapage | 3 | 3 | -0,145 % | +0,159 % | 0,303 % | 33 % | -1,9 | trop tôt |
| meneurs | 3 | 3 | -0,461 % | -0,159 % | 0,303 % | 0 % | -6,1 | trop tôt |

## Par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rattrapage, crypto | 3 | 3 | -0,145 % | +0,159 % | 0,303 % | 33 % | -1,9 | trop tôt |
| meneurs, crypto | 3 | 3 | -0,461 % | -0,159 % | 0,303 % | 0 % | -6,1 | trop tôt |

## Erreurs : ce que les trades perdants ont en commun

Un trade perd de deux façons : le cours part dans le mauvais sens, ou dans le bon mais de moins que l'écart payé à l'entrée. Chaque idée a son miroir, qui fait l'inverse au même instant : quand l'une part dans le mauvais sens, l'autre part dans le bon, et paie le même écart. Faire le contraire d'un trade perdant est donc déjà noté dans ces tableaux.

| Écart du marché | Trades | Perdants | Partis dans le mauvais sens | Bon sens, gain mangé par l'écart | Mouvement médian attrapé | Écart médian payé |
|---|---:|---:|---:|---:|---:|---:|
| 0,05 à 0,5 % | 6 | 5 (83 %) | 3 | 2 (40 % des perdants) | 0,087 % | 0,303 % |

### Contextes où une idée gagne

Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : écart achat-vente, moment de la journée, mouvement face à l'écart, mouvement face à l'habituel, sens du jour, côté des autres clients d'IG. Sur 0 cases jugées, 0 sont « à couper » et 0 gagnent nettement (net positif, t de 2,0 ou plus), ce qui arrive par hasard à environ 0,0 cases. Une case qui gagne ici est une piste de filtre, pas une règle : la colonne « Sur l'historique » dit ce que la même case donne dans le rejeu sur plusieurs mois (fast/replay.py), et c'est lui qui tranche.

Aucune case pour l'instant.

## Promotion vers le compte Règles

Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : 300 trades, 100 essais, 15 jours de bourse, un t d'au moins 3,0, un net positif sur chaque moitié de la période et sans son meilleur jour, 30 ordres réels au résultat servi positif, et pas de verdict « à couper » dans le rejeu sur l'historique.

Aucune case ne les remplit. Les plus proches :

| Case | Net moyen | t | Conditions remplies | Ce qui manque |
|---|---:|---:|---:|---|
| rattrapage, crypto | -0,145 % | -1,9 | 0 sur 9 | 3 trades sur 300 ; 3 essais sur 100 ; 1 jour sur 15 ; t de -1,9 pour 3,0 demandé ; une moitié de la période négative ; un seul jour de trades ; 0 ordre réel sur 30 ; à couper dans le rejeu sur l'historique |
| meneurs, crypto | -0,461 % | -6,1 | 0 sur 9 | 3 trades sur 300 ; 3 essais sur 100 ; 1 jour sur 15 ; t de -6,1 pour 3,0 demandé ; une moitié de la période négative ; un seul jour de trades ; 0 ordre réel sur 30 ; à couper dans le rejeu sur l'historique |

## Par jour

| Jour | Trades | Net moyen | Gagnants |
|---|---:|---:|---:|
| 2026-12-26 | 6 | -0,303 % | 17 % |

## Parcours : ce que les trades ont valu en route

« Jamais gagnant » : le trade n'a à aucun moment couvert son écart, l'entrée était mauvaise. « Gain rendu » : il a été gagnant puis a fini perdant, la sortie est en cause. Même au hasard une partie des trades rend son gain, et le miroir d'une idée a le rapport inverse. Le rapport entre le meilleur et le pire moment dit de quel côté penchent les entrées : 1 si elles ne disent rien. Il se lit avant frais et ne suffit pas : seul le net tranche.

| Idée | Trades | Perdants | dont jamais gagnants | dont gain rendu | Gardé par les gagnants | Meilleur moment | Pire moment | Rapport |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| meneurs | 3 | 100 % | 100 % | 0 % | n. d. % | +0,030 % | -0,418 % | 0,07 |
| rattrapage | 3 | 67 % | 33 % | 33 % | 64 % | +0,418 % | -0,030 % | 13,76 |
| toutes les idées | 6 | 83 % | 67 % | 17 % | 64 % | +0,224 % | -0,224 % | 1,00 |
