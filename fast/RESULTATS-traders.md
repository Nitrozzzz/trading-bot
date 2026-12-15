# Techniques de traders trouvées en ligne, mises en règles et mesurées

Des techniques décrites par des traders, des auteurs et des comptes suivis sur les réseaux, cherchées sur Internet le 15 décembre 2026, chacune codée avec les réglages de sa source puis jouée sur nos cours Capital.com. Ce fichier est écrit par `python -m fast.traders`. Aucun ordre n'est passé.

## Comment lire

Tout est compté comme en direct : écart achat-vente payé à l'entrée et à la sortie, nuits financées, une position à la fois par marché. Quand une bougie touche à la fois le stop et l'objectif, le stop passe. « Brut » : résultat moyen d'un trade sans aucuns frais. « Net » : après frais. « Par an » : somme des nets sur un an, par marché, sans levier. Sur les bougies journalières, l'écart compté est celui que le courtier cote aujourd'hui à minuit UTC, appliqué à toute la période : les premières années en sont un peu flattées.

Une ligne est retenue si elle gagne sur la période de sélection avec un t d'au moins 3 (30 jours de trades au moins), puis confirmée si elle gagne encore sur la période de contrôle, que la sélection n'a pas vue, avec un t d'au moins 2 (15 jours au moins). « t hors marché » : le même calcul une fois retiré ce qu'aurait rapporté le simple fait d'être dans le marché aussi longtemps, dans le même sens. Sous 2, une ligne qui gagne est « portée par le marché » : acheter un indice qui monte gagne quelle que soit la règle. « Gagne aussi au contrôle, trop court pour compter » : le contrôle va dans le même sens mais sur trop peu de semaines pour valoir confirmation.

Pourquoi une ligne perd : « perd même sans frais » (l'idée ne donne rien), « perd, mangée par les frais » (elle gagne avant l'écart achat-vente et les nuits, plus après), « ne tient pas » (elle gagne sur une période et perd sur l'autre).

La « ligne principale » d'une technique réunit les marchés pour lesquels sa source la donne, avec les réglages de la source. Les autres lignes (autres marchés, autres réglages cités par la source) sont des essais de plus : sur plusieurs centaines de lignes, quelques-unes passent la barre par hasard, le rapport dit combien.

Les adaptations : chaque règle est aussi mesurée dans un seul contexte à la fois, connu avant le trade (marché au-dessus ou au-dessous de sa moyenne 200 jours la veille, marché calme ou agité par rapport à son habitude, achats seuls, ventes seules). Le contexte est choisi sur la période de sélection et jugé sur le contrôle, comme le reste.

## Bougies journalières du courtier (minuit à minuit UTC)

25 marchés. Sélection du 11/12/2014 au 01/01/2023, contrôle du 01/01/2023 au 06/12/2026. 9 techniques, 1355 lignes mesurées, 1111 avec assez de jours pour être jugées. Retenues : 18 (le hasard seul en donnerait environ 1,5). Confirmées : 5 (pour 0,4 attendue par hasard).

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Mardi de rebond | 1300 | +0,107 % | 0,014 % | +0,116 % | +1,6 | -0,037 % | -0,4 | +2,7 % | -0,7 % | +0,4 | ne tient pas |
| Mardi de rebond, version actions | 611 | +0,843 % | 0,298 % | +0,292 % | +0,9 | +0,664 % | +1,5 | +1,6 % | +6,3 % | -1,0 | positive, sous la barre |
| Variantes RSI de Connors | 674 | +0,244 % | 0,019 % | +0,067 % | +0,4 | +0,130 % | +0,9 | +0,4 % | +1,2 % | -0,6 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours | 1363 | +0,078 % | 0,016 % | +0,011 % | +0,2 | +0,078 % | +1,5 | +0,3 % | +2,9 % | +0,0 | positive, sous la barre |
| RSI(2) de Connors | 693 | +0,270 % | 0,019 % | +0,040 % | +0,2 | +0,251 % | +1,7 | +0,3 % | +2,6 % | -0,2 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie | 4470 | +0,086 % | 0,020 % | +0,010 % | +0,2 | +0,082 % | +1,7 | +0,5 % | +3,9 % | -0,1 | positive, sous la barre |
| Double 7 de Connors | 860 | +0,299 % | 0,020 % | -0,147 % | -0,3 | +0,245 % | +1,3 | -1,3 % | +3,0 % | -1,2 | ne tient pas |
| IBS entre indices : acheter le plus faible, vendre le plus fort | 12176 | +0,030 % | 0,020 % | -0,006 % | -1,0 | -0,003 % | -0,4 | -0,8 % | -0,4 % | -0,9 | perd, mangée par les frais |
| Smash Day de Larry Williams | 1266 | +0,061 % | 0,034 % | -0,427 % | -1,2 | -0,569 % | -1,4 | -3,0 % | -4,1 % | -0,8 | perd, mangée par les frais |

### Toutes les lignes retenues sur la sélection, et ce qu'elles ont fait ensuite

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, TPS, achat en quatre fois, AMD | 228 | +0,752 % | 0,018 % | +0,790 % | +4,0 | +0,560 % | +3,1 | +18,7 % | +12,3 % | +3,3 | confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés | 4601 | +0,219 % | 0,022 % | +0,175 % | +3,9 | +0,157 % | +3,0 | +2,5 % | +3,3 % | +1,0 | confirmée, portée par le marché |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, NVDA | 677 | +0,712 % | 0,090 % | +0,589 % | +3,8 | +0,588 % | +2,5 | +34,2 % | +31,6 % | +0,8 | confirmée, portée par le marché |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, US100 | 367 | +0,576 % | 0,006 % | +0,506 % | +3,6 | +0,425 % | +2,9 | +15,7 % | +12,8 % | +2,6 | confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, BTCUSD | 251 | +0,533 % | 0,013 % | +0,561 % | +3,1 | +0,354 % | +3,5 | +13,0 % | +10,4 % | +2,8 | confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, SHOP | 214 | +0,309 % | 0,130 % | +0,466 % | +4,3 | -0,398 % | -1,4 | +11,2 % | -8,5 % | -0,4 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, NVDA | 396 | +1,387 % | 0,091 % | +1,380 % | +4,2 | +0,762 % | +1,7 | +47,5 % | +23,7 % | -1,4 | pas confirmée |
| Mardi de rebond, lundi en baisse et IBS sous 0,5 (hypothèse), SMCI | 135 | +1,792 % | 0,535 % | +1,423 % | +4,1 | +1,001 % | +1,2 | +13,4 % | +15,8 % | +2,4 | pas confirmée |
| Mardi de rebond, lundi en baisse et IBS sous 0,2 (hypothèse), SMCI | 100 | +2,205 % | 0,536 % | +1,445 % | +4,1 | +2,076 % | +1,5 | +12,3 % | +17,5 % | +2,9 | pas confirmée |
| Smash Day de Larry Williams, plus bas de 8 jours, sortie à la première ouverture gagnante, EURUSD | 128 | +0,249 % | 0,006 % | +0,245 % | +3,9 | +0,092 % | +1,1 | +2,6 % | +1,1 % | +3,8 | pas confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, actions | 1304 | +0,384 % | 0,057 % | +0,345 % | +3,5 | +0,237 % | +1,6 | +4,0 % | +4,8 % | +0,0 | pas confirmée |
| Variantes RSI de Connors, R3, actions | 226 | +2,135 % | 0,290 % | +2,397 % | +3,5 | +1,060 % | +1,3 | +4,7 % | +4,3 % | +0,4 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, SMCI | 413 | +1,722 % | 0,535 % | +1,396 % | +3,2 | +0,091 % | +0,1 | +53,4 % | +2,5 % | +0,9 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, crypto | 1191 | +0,719 % | 0,075 % | +0,814 % | +3,2 | +0,119 % | +0,5 | +41,1 % | +6,1 % | +1,7 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, BTCUSD | 372 | +1,439 % | 0,068 % | +1,393 % | +3,1 | +0,433 % | +0,8 | +46,0 % | +13,0 % | +0,9 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, crypto | 726 | +1,496 % | 0,075 % | +1,548 % | +3,0 | +0,297 % | +0,7 | +48,3 % | +9,1 % | +0,1 | pas confirmée |
| Mardi de rebond, lundi en baisse, stop à 2 ATR(14), SMCI | 165 | +1,347 % | 0,534 % | +1,010 % | +3,0 | +0,547 % | +0,8 | +11,0 % | +11,3 % | +1,5 | pas confirmée |
| Mardi de rebond, lundi en baisse, sans stop, SMCI | 165 | +1,333 % | 0,534 % | +1,010 % | +3,0 | +0,518 % | +0,7 | +11,0 % | +10,6 % | +1,5 | pas confirmée |

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, tous les marchés | 8174 | +0,594 % | 0,115 % | +0,358 % | +3,0 | +0,363 % | +2,4 | +9,5 % | +10,5 % | -0,9 | positive, sous la barre |
| Variantes RSI de Connors, R3, AMD | 47 | +3,654 % | 0,093 % | +3,390 % | +2,9 | +3,473 % | +2,5 | +16,8 % | +17,8 % | +2,6 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto | 485 | +0,598 % | 0,014 % | +0,603 % | +2,9 | +0,425 % | +5,9 | +14,1 % | +11,3 % | +2,3 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, US100 | 561 | +0,262 % | 0,006 % | +0,229 % | +2,9 | +0,211 % | +2,3 | +10,6 % | +10,2 % | +2,5 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, A exécutée à l'ouverture suivante, US100 | 561 | +0,271 % | 0,006 % | +0,239 % | +2,9 | +0,220 % | +2,3 | +11,1 % | +10,6 % | +1,5 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, A exécutée à l'ouverture suivante, NVDA | 677 | +0,549 % | 0,091 % | +0,411 % | +2,8 | +0,463 % | +2,1 | +23,9 % | +24,9 % | -4,2 | positive, sous la barre |
| IBS entre indices : acheter le plus faible, vendre le plus fort, le plus bas contre le plus haut, DE40 | 1866 | +0,144 % | 0,032 % | +0,097 % | +2,8 | +0,092 % | +2,2 | +16,0 % | +12,7 % | +3,5 | positive, sous la barre |
| Variantes RSI de Connors, R3, tous les marchés | 786 | +1,047 % | 0,110 % | +0,899 % | +2,8 | +0,638 % | +2,0 | +2,1 % | +2,5 % | +0,4 | positive, sous la barre |
| Mardi de rebond, lundi en baisse et IBS sous 0,2 (hypothèse), RTY | 83 | +0,335 % | 0,018 % | +0,376 % | +2,7 | +0,117 % | +0,4 | +2,7 % | +0,9 % | +2,0 | positive, sous la barre |
| Variantes RSI de Connors, Trois jours de plus bas, AMD | 73 | +2,518 % | 0,093 % | +1,892 % | +2,7 | +3,003 % | +2,7 | +13,9 % | +23,4 % | +2,3 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, ETHUSD | 592 | +0,896 % | 0,083 % | +1,026 % | +2,6 | +0,245 % | +0,8 | +53,5 % | +13,2 % | +1,6 | positive, sous la barre |
| Mardi de rebond, version actions, réglages de l'article, NVDA | 88 | +1,705 % | 0,091 % | +1,416 % | +2,6 | +1,766 % | +2,9 | +12,2 % | +16,2 % | +0,4 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

1051 lignes de plus (lots réunis seulement, pas marché par marché), 982 jugées. Retenues : 14 (environ 1,3 par hasard). Confirmées : 5 (pour 0,3 par hasard).

| Technique, réglage, lot, contexte | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses de suite, crypto, marché agité | 160 | +1,989 % | 0,075 % | +2,145 % | +4,2 | +1,208 % | +2,8 | +20,2 % | +11,3 % | +4,3 | confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés, tendance haussière | 4449 | +0,210 % | 0,021 % | +0,175 % | +4,1 | +0,139 % | +2,7 | +2,4 % | +2,8 % | +0,9 | confirmée, portée par le marché |
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto, marché agité | 237 | +0,870 % | 0,015 % | +0,902 % | +3,9 | +0,583 % | +7,8 | +12,2 % | +8,0 % | +3,5 | confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, tous les marchés, marché agité | 3726 | +0,893 % | 0,120 % | +0,599 % | +3,2 | +0,777 % | +3,3 | +7,9 % | +9,8 % | +1,6 | confirmée, portée par le marché |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés, marché agité | 1893 | +0,322 % | 0,024 % | +0,236 % | +3,1 | +0,306 % | +4,5 | +1,4 % | +2,5 % | +2,3 | confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, crypto, marché agité | 106 | +4,000 % | 0,076 % | +5,362 % | +5,6 | +1,159 % | +1,5 | +24,5 % | +7,0 % | +3,7 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, crypto, marché agité | 123 | +2,864 % | 0,076 % | +4,048 % | +4,5 | +0,023 % | +0,0 | +21,1 % | +0,2 % | +1,3 | pas confirmée |
| Variantes RSI de Connors, RSI-25, achat en deux fois, crypto, marché agité | 101 | +2,423 % | 0,038 % | +2,381 % | +3,9 | +1,621 % | +4,4 | +14,7 % | +8,7 % | +2,5 | gagne aussi au contrôle, trop court pour compter |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, crypto, marché agité | 449 | +1,202 % | 0,075 % | +1,525 % | +3,7 | +0,388 % | +0,9 | +27,7 % | +9,5 % | +2,8 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, A exécutée à l'ouverture suivante, crypto, marché agité | 469 | +1,106 % | 0,075 % | +1,454 % | +3,5 | +0,274 % | +0,7 | +27,3 % | +7,1 % | +1,7 | pas confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, actions, tendance haussière | 1270 | +0,356 % | 0,056 % | +0,319 % | +3,4 | +0,211 % | +1,4 | +3,6 % | +4,2 % | -0,1 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, crypto, marché agité | 295 | +2,371 % | 0,076 % | +2,617 % | +3,3 | +1,088 % | +1,8 | +32,7 % | +16,4 % | +2,0 | pas confirmée |
| Smash Day de Larry Williams, plus bas de 8 jours, sortie à la première ouverture gagnante, crypto, tendance baissière | 69 | -0,582 % | 0,076 % | +1,959 % | +3,2 | -8,020 % | -1,0 | +7,8 % | -27,8 % | -0,8 | pas confirmée |
| Smash Day de Larry Williams, plus bas de 8 jours, sortie à la première ouverture gagnante, devises, marché agité | 145 | +0,317 % | 0,008 % | +0,327 % | +3,1 | +0,055 % | +0,3 | +1,5 % | +0,2 % | +2,9 | pas confirmée |

## Bougies du jour refaites sur la séance

25 marchés. Sélection du 01/01/2024 au 01/01/2026, contrôle du 01/01/2026 au 09/12/2026. 9 techniques, 1351 lignes mesurées, 533 avec assez de jours pour être jugées. Retenues : 5 (le hasard seul en donnerait environ 0,7). Confirmées : 0 (pour 0,1 attendue par hasard).

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Double 7 de Connors | 213 | +0,564 % | 0,014 % | +0,429 % | +1,1 | +0,126 % | +0,3 | +5,0 % | +1,9 % | -0,3 | trop peu de trades |
| Mardi de rebond, version actions | 134 | +1,022 % | 0,169 % | +0,590 % | +0,8 | +1,215 % | +1,4 | +5,6 % | +7,8 % | +0,3 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours | 278 | +0,072 % | 0,024 % | +0,006 % | +0,1 | +0,048 % | +0,3 | +0,2 % | +1,8 % | -0,4 | positive, sous la barre |
| Mardi de rebond | 290 | +0,029 % | 0,010 % | +0,009 % | +0,1 | -0,027 % | -0,1 | +0,2 % | -0,6 % | -0,6 | ne tient pas |
| RSI(2) de Connors | 174 | +0,247 % | 0,013 % | +0,025 % | +0,1 | +0,214 % | +0,7 | +0,2 % | +2,6 % | -0,2 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie | 1156 | +0,069 % | 0,016 % | -0,001 % | -0,0 | +0,066 % | +0,7 | -0,1 % | +3,6 % | -0,5 | ne tient pas |
| Variantes RSI de Connors | 169 | +0,280 % | 0,013 % | -0,136 % | -0,3 | +0,457 % | +2,4 | -1,3 % | +5,2 % | -0,2 | ne tient pas |
| Smash Day de Larry Williams | 398 | -0,075 % | 0,035 % | -0,664 % | -1,7 | -0,117 % | -0,1 | -6,6 % | -0,9 % | -0,5 | trop peu de trades |
| IBS entre indices : acheter le plus faible, vendre le plus fort | 3012 | +0,001 % | 0,015 % | -0,025 % | -2,0 | -0,042 % | -2,6 | -3,2 % | -5,4 % | -2,9 | perd, mangée par les frais |

### Toutes les lignes retenues sur la sélection, et ce qu'elles ont fait ensuite

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto | 94 | +0,607 % | 0,011 % | +0,600 % | +6,5 | +0,370 % | +4,1 | +17,8 % | +13,3 % | +6,4 | gagne aussi au contrôle, trop court pour compter |
| Variantes RSI de Connors, TPS, achat en quatre fois, BTCUSD | 59 | +0,475 % | 0,012 % | +0,436 % | +3,9 | +0,325 % | +4,3 | +18,0 % | +10,4 % | +3,5 | gagne aussi au contrôle, trop court pour compter |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, SHOP | 86 | +1,460 % | 0,215 % | +1,961 % | +3,5 | -0,833 % | -0,7 | +59,9 % | -25,9 % | +0,8 | pas confirmée |
| Mardi de rebond, contrôle : mercredi en baisse, GOLD | 68 | +0,361 % | 0,016 % | +0,462 % | +3,2 | +0,012 % | +0,0 | +11,1 % | +0,3 % | +1,6 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, MSTR | 43 | +3,245 % | 0,295 % | +5,115 % | +3,0 | -3,172 % | -0,9 | +86,7 % | -47,0 % | +1,2 | pas confirmée |

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Mardi de rebond, contrôle : mardi en baisse, SILVER | 70 | +0,634 % | 0,119 % | +0,584 % | +2,6 | +0,325 % | +0,4 | +14,2 % | +9,1 % | +1,3 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, tous les marchés | 966 | +0,862 % | 0,103 % | +0,875 % | +2,6 | +0,227 % | +0,5 | +11,0 % | +3,6 % | +0,7 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, tous les marchés | 966 | +0,900 % | 0,104 % | +0,818 % | +2,6 | +0,417 % | +1,0 | +10,3 % | +6,6 % | +1,2 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses de suite, matières premières | 104 | +0,746 % | 0,089 % | +0,941 % | +2,5 | +0,082 % | +0,1 | +13,3 % | +0,9 % | +1,6 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses, sans filtre, vente à l'ouverture suivante, US500 | 63 | +0,416 % | 0,008 % | +0,298 % | +2,5 | +0,494 % | +2,5 | +5,6 % | +15,4 % | +3,0 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés | 1041 | +0,270 % | 0,015 % | +0,211 % | +2,4 | +0,254 % | +3,1 | +3,8 % | +4,4 % | +2,0 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses, sans filtre, vente à l'ouverture suivante, NVDA | 71 | +1,154 % | 0,099 % | +0,925 % | +2,1 | +1,127 % | +1,1 | +18,4 % | +46,0 % | +1,7 | positive, sous la barre |
| Variantes RSI de Connors, R3, tous les marchés | 202 | +1,436 % | 0,074 % | +1,247 % | +2,1 | +1,149 % | +2,3 | +4,5 % | +3,8 % | +1,6 | positive, sous la barre |
| Mardi de rebond, contrôle : mardi en baisse, matières premières | 288 | +0,397 % | 0,090 % | +0,344 % | +2,0 | +0,181 % | +0,5 | +8,7 % | +4,6 % | +1,3 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours, deux baisses de suite, matières premières | 248 | +0,359 % | 0,084 % | +0,325 % | +1,8 | +0,130 % | +0,4 | +10,7 % | +3,2 % | +0,8 | positive, sous la barre |
| Mardi de rebond, contrôle : mercredi en baisse, EU50 | 76 | +0,258 % | 0,035 % | +0,315 % | +1,8 | +0,005 % | +0,0 | +7,6 % | +0,1 % | +1,2 | positive, sous la barre |
| Variantes RSI de Connors, RSI-25, achat en deux fois, tous les marchés | 500 | +0,548 % | 0,032 % | +0,524 % | +1,8 | +0,241 % | +0,7 | +4,4 % | +2,1 % | +0,4 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

1048 lignes de plus (lots réunis seulement, pas marché par marché), 479 jugées. Retenues : 1 (environ 0,6 par hasard). Confirmées : 0 (pour 0,0 par hasard).

| Technique, réglage, lot, contexte | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto, tendance haussière | 93 | +0,595 % | 0,011 % | +0,585 % | +6,2 | +0,370 % | +4,1 | +17,1 % | +13,3 % | +6,2 | gagne aussi au contrôle, trop court pour compter |

## Les techniques, une par une

### RSI(2) de Connors

Source : Larry Connors et Cesar Alvarez, repris par StockCharts, Krueger, Bergs, Backtrex (https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/rsi-2). Krueger : +0,35 % net par trade sur 2000-2018, +0,48 % sur 2019-2026 dont 0,15 % de simple hausse de l'indice ; rien à la vente. Backtrex : positif par trade, très loin derrière l'indice gardé sans rien faire.

Règle codée : clôture au-dessus de la moyenne 200 jours et RSI(2) sous 10 : achat à la clôture, sortie à la première clôture au-dessus de la moyenne 5 jours, sans stop. Variantes des sources : seuil 5, exécution à l'ouverture suivante, limite de 10 jours, stop à 3 ATR(10), et le miroir à la vente sous la moyenne 200 jours.

Relecture de la source : règle et chiffres confirmés par quatre relectures ; le livre de Connors n'a pas été ouvert.

Bougies journalières du courtier (minuit à minuit UTC) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(2) sous 10, à la clôture, marchés de la source | 693 | +0,270 % | 0,019 % | +0,040 % | +0,2 | +0,251 % | +1,7 | +0,3 % | +2,6 % | -0,2 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, tous les marchés | 1834 | +0,504 % | 0,110 % | +0,209 % | +1,1 | +0,347 % | +1,5 | +1,2 % | +2,9 % | -1,5 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, matières premières | 239 | -0,076 % | 0,075 % | +0,031 % | +0,1 | -0,680 % | -1,5 | +0,2 % | -4,1 % | -1,7 | ne tient pas |
| RSI(2) sous 10, à la clôture, crypto | 194 | +1,227 % | 0,075 % | +0,979 % | +1,1 | +0,831 % | +1,9 | +9,2 % | +8,7 % | +0,0 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, devises | 180 | -0,036 % | 0,008 % | -0,144 % | -1,2 | -0,033 % | -0,3 | -0,7 % | -0,2 % | -1,3 | perd même sans frais |
| RSI(2) sous 10, à la clôture, indices | 693 | +0,270 % | 0,019 % | +0,040 % | +0,2 | +0,251 % | +1,7 | +0,3 % | +2,6 % | -0,2 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, actions | 528 | +0,991 % | 0,292 % | +0,339 % | +0,7 | +0,831 % | +1,4 | +1,7 % | +6,7 % | -1,3 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, marchés de la source | 372 | +0,366 % | 0,018 % | +0,143 % | +0,5 | +0,337 % | +1,9 | +0,5 % | +1,9 % | +0,4 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, tous les marchés | 960 | +0,736 % | 0,113 % | +0,499 % | +2,1 | +0,510 % | +1,7 | +1,5 % | +2,2 % | +0,2 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, matières premières | 134 | +0,405 % | 0,075 % | +0,347 % | +0,9 | +0,072 % | +0,1 | +1,1 % | +0,2 % | +0,1 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, crypto | 94 | +1,853 % | 0,075 % | +1,542 % | +1,4 | +1,580 % | +2,9 | +7,2 % | +8,2 % | +0,9 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, devises | 97 | +0,017 % | 0,008 % | +0,030 % | +0,2 | -0,138 % | -0,8 | +0,1 % | -0,5 % | -0,4 | ne tient pas |
| RSI(2) sous 5, à la clôture, indices | 372 | +0,366 % | 0,018 % | +0,143 % | +0,5 | +0,337 % | +1,9 | +0,5 % | +1,9 % | +0,4 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, actions | 263 | +1,295 % | 0,319 % | +0,868 % | +1,5 | +0,818 % | +1,0 | +2,1 % | +3,3 % | -0,4 | positive, sous la barre |
| sous 10, à l'ouverture suivante, marchés de la source | 693 | +0,244 % | 0,019 % | +0,008 % | +0,0 | +0,252 % | +1,7 | +0,1 % | +2,6 % | -0,3 | positive, sous la barre |
| sous 10, à l'ouverture suivante, tous les marchés | 1834 | +0,452 % | 0,110 % | +0,113 % | +0,6 | +0,368 % | +1,6 | +0,6 % | +3,1 % | -1,7 | positive, sous la barre |
| sous 10, à l'ouverture suivante, matières premières | 239 | -0,028 % | 0,075 % | +0,061 % | +0,2 | -0,591 % | -1,3 | +0,3 % | -3,6 % | -1,5 | ne tient pas |
| sous 10, à l'ouverture suivante, crypto | 194 | +1,136 % | 0,075 % | +0,828 % | +1,0 | +0,829 % | +1,9 | +7,8 % | +8,7 % | -0,1 | positive, sous la barre |
| sous 10, à l'ouverture suivante, devises | 180 | -0,038 % | 0,008 % | -0,151 % | -1,3 | -0,022 % | -0,2 | -0,7 % | -0,2 % | -1,3 | perd même sans frais |
| sous 10, à l'ouverture suivante, indices | 693 | +0,244 % | 0,019 % | +0,008 % | +0,0 | +0,252 % | +1,7 | +0,1 % | +2,6 % | -0,3 | positive, sous la barre |
| sous 10, à l'ouverture suivante, actions | 528 | +0,858 % | 0,292 % | +0,081 % | +0,2 | +0,860 % | +1,4 | +0,4 % | +7,0 % | -1,5 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), marchés de la source | 372 | +0,373 % | 0,018 % | +0,148 % | +0,5 | +0,372 % | +2,2 | +0,5 % | +2,1 % | +0,5 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), tous les marchés | 963 | +0,735 % | 0,114 % | +0,450 % | +2,0 | +0,590 % | +1,8 | +1,3 % | +2,6 % | +0,3 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), matières premières | 134 | +0,323 % | 0,075 % | +0,238 % | +0,7 | +0,048 % | +0,1 | +0,8 % | +0,2 % | -0,1 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), crypto | 94 | +1,738 % | 0,075 % | +1,349 % | +1,3 | +1,579 % | +2,9 | +6,3 % | +8,2 % | +0,8 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), devises | 98 | -0,006 % | 0,008 % | +0,016 % | +0,1 | -0,157 % | -0,8 | +0,0 % | -0,6 % | -0,6 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), indices | 372 | +0,373 % | 0,018 % | +0,148 % | +0,5 | +0,372 % | +2,2 | +0,5 % | +2,1 % | +0,5 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), actions | 265 | +1,369 % | 0,322 % | +0,816 % | +1,5 | +1,066 % | +1,1 | +2,0 % | +4,3 % | -0,1 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), marchés de la source | 731 | +0,168 % | 0,019 % | -0,056 % | -0,3 | +0,188 % | +1,1 | -0,4 % | +2,0 % | -0,7 | ne tient pas |
| sous 10, stop à 3 ATR(10), tous les marchés | 1930 | +0,320 % | 0,109 % | +0,084 % | +0,4 | +0,130 % | +0,5 | +0,5 % | +1,1 % | -2,1 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), matières premières | 251 | -0,251 % | 0,073 % | -0,004 % | -0,0 | -1,053 % | -1,8 | -0,0 % | -6,6 % | -2,0 | perd même sans frais |
| sous 10, stop à 3 ATR(10), crypto | 207 | +0,851 % | 0,075 % | +0,571 % | +0,5 | +0,579 % | +1,1 | +5,8 % | +6,3 % | -0,3 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), devises | 190 | -0,041 % | 0,008 % | -0,132 % | -1,2 | -0,042 % | -0,4 | -0,7 % | -0,3 % | -1,3 | perd même sans frais |
| sous 10, stop à 3 ATR(10), indices | 731 | +0,168 % | 0,019 % | -0,056 % | -0,3 | +0,188 % | +1,1 | -0,4 % | +2,0 % | -0,7 | ne tient pas |
| sous 10, stop à 3 ATR(10), actions | 551 | +0,706 % | 0,292 % | +0,193 % | +0,4 | +0,421 % | +0,6 | +1,0 % | +3,5 % | -1,6 | positive, sous la barre |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, marchés de la source | 281 | -0,061 % | 0,023 % | +0,073 % | +0,2 | -0,866 % | -2,6 | +0,3 % | -1,3 % | +0,3 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, tous les marchés | 1120 | -0,301 % | 0,107 % | -0,143 % | -0,6 | -1,151 % | -1,9 | -0,6 % | -3,8 % | +0,0 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, matières premières | 210 | -0,170 % | 0,089 % | -0,716 % | -2,0 | +0,419 % | +0,8 | -3,4 % | +2,0 % | -0,5 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, crypto | 139 | -1,172 % | 0,075 % | -0,992 % | -0,9 | -1,689 % | -1,2 | -6,0 % | -11,9 % | -0,1 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, devises | 206 | +0,082 % | 0,008 % | +0,014 % | +0,1 | -0,021 % | -0,1 | +0,1 % | -0,1 % | +0,1 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, indices | 281 | -0,061 % | 0,023 % | +0,073 % | +0,2 | -0,866 % | -2,6 | +0,3 % | -1,3 % | +0,3 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, actions | 284 | -0,488 % | 0,291 % | +0,293 % | +0,5 | -2,693 % | -1,6 | +0,9 % | -8,8 % | +0,1 | ne tient pas |
| vente : RSI(2) au-dessus de 95, marchés de la source | 160 | +0,441 % | 0,023 % | +0,565 % | +1,4 | -0,301 % | -1,1 | +1,3 % | -0,3 % | +1,7 | ne tient pas |
| vente : RSI(2) au-dessus de 95, tous les marchés | 611 | +0,010 % | 0,110 % | +0,267 % | +0,9 | -1,128 % | -1,3 | +0,6 % | -2,0 % | +1,0 | ne tient pas |
| vente : RSI(2) au-dessus de 95, matières premières | 120 | +0,561 % | 0,090 % | +0,281 % | +0,6 | +0,689 % | +0,9 | +0,8 % | +1,6 % | +1,5 | positive, sous la barre |
| vente : RSI(2) au-dessus de 95, crypto | 79 | -2,277 % | 0,076 % | -3,142 % | -2,0 | -1,254 % | -0,8 | -9,9 % | -5,8 % | -1,1 | perd même sans frais |
| vente : RSI(2) au-dessus de 95, devises | 96 | +0,263 % | 0,008 % | +0,177 % | +1,3 | +0,244 % | +1,5 | +0,6 % | +0,5 % | +1,7 | positive, sous la barre |
| vente : RSI(2) au-dessus de 95, indices | 160 | +0,441 % | 0,023 % | +0,565 % | +1,4 | -0,301 % | -1,1 | +1,3 % | -0,3 % | +1,7 | ne tient pas |
| vente : RSI(2) au-dessus de 95, actions | 156 | +0,147 % | 0,294 % | +1,482 % | +2,2 | -3,137 % | -1,4 | +2,6 % | -5,5 % | +0,8 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), SHOP (un des trois meilleurs marchés à la sélection) | 52 | +1,738 % | 0,673 % | +1,954 % | +2,7 | -0,500 % | -0,4 | +10,9 % | -2,8 % | +0,3 | ne tient pas |
| RSI(2) sous 5, à la clôture, SHOP (un des trois meilleurs marchés à la sélection) | 51 | +1,529 % | 0,669 % | +1,480 % | +1,9 | -0,392 % | -0,3 | +8,2 % | -2,1 % | +0,0 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), US30 (un des trois meilleurs marchés à la sélection) | 68 | +0,427 % | 0,004 % | +0,398 % | +1,8 | +0,243 % | +0,9 | +2,7 % | +1,9 % | +1,1 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(2) sous 10, à la clôture, marchés de la source | 174 | +0,247 % | 0,013 % | +0,025 % | +0,1 | +0,214 % | +0,7 | +0,2 % | +2,6 % | -0,2 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, tous les marchés | 428 | +0,619 % | 0,069 % | +0,742 % | +1,6 | -0,067 % | -0,2 | +5,4 % | -0,5 % | +0,1 | ne tient pas |
| RSI(2) sous 10, à la clôture, matières premières | 49 | -0,267 % | 0,081 % | +0,388 % | +0,6 | -2,009 % | -1,2 | +2,6 % | -10,4 % | -1,3 | trop peu de trades |
| RSI(2) sous 10, à la clôture, crypto | 39 | +1,582 % | 0,066 % | +1,348 % | +1,5 | +1,198 % | +1,5 | +16,5 % | +19,2 % | +1,5 | trop peu de trades |
| RSI(2) sous 10, à la clôture, devises | 39 | +0,035 % | 0,055 % | -0,073 % | -0,5 | -0,065 % | -0,7 | -0,5 % | -0,5 % | -0,9 | trop peu de trades |
| RSI(2) sous 10, à la clôture, indices | 174 | +0,247 % | 0,013 % | +0,025 % | +0,1 | +0,214 % | +0,7 | +0,2 % | +2,6 % | -0,2 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, actions | 127 | +1,355 % | 0,145 % | +1,691 % | +1,3 | -0,073 % | -0,1 | +14,8 % | -0,5 % | +0,3 | ne tient pas |
| RSI(2) sous 5, à la clôture, marchés de la source | 98 | +0,289 % | 0,013 % | -0,130 % | -0,2 | +0,507 % | +2,0 | -0,7 % | +3,4 % | -0,0 | trop peu de trades |
| RSI(2) sous 5, à la clôture, tous les marchés | 231 | +1,032 % | 0,067 % | +0,974 % | +1,6 | +0,656 % | +2,0 | +3,8 % | +2,7 % | +1,1 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, matières premières | 27 | +1,781 % | 0,073 % | +2,886 % | +4,4 | -0,474 % | -0,3 | +10,3 % | -1,9 % | +1,5 | trop peu de trades |
| RSI(2) sous 5, à la clôture, crypto | 21 | +1,590 % | 0,063 % | +1,233 % | +1,2 | +1,827 % | n. d. | +8,7 % | +11,0 % | +1,1 | trop peu de trades |
| RSI(2) sous 5, à la clôture, devises | 20 | -0,071 % | 0,058 % | -0,115 % | -0,5 | -0,317 % | -2,1 | -0,4 % | -1,1 % | -1,4 | trop peu de trades |
| RSI(2) sous 5, à la clôture, indices | 98 | +0,289 % | 0,013 % | -0,130 % | -0,2 | +0,507 % | +2,0 | -0,7 % | +3,4 % | -0,0 | trop peu de trades |
| RSI(2) sous 5, à la clôture, actions | 65 | +1,999 % | 0,151 % | +1,860 % | +1,1 | +1,509 % | +1,9 | +7,8 % | +5,5 % | +0,8 | trop peu de trades |
| sous 10, à l'ouverture suivante, marchés de la source | 174 | +0,128 % | 0,013 % | -0,104 % | -0,2 | +0,167 % | +0,6 | -1,0 % | +2,0 % | -0,5 | ne tient pas |
| sous 10, à l'ouverture suivante, tous les marchés | 428 | +0,571 % | 0,069 % | +0,778 % | +1,8 | -0,164 % | -0,4 | +5,6 % | -1,2 % | +0,0 | ne tient pas |
| sous 10, à l'ouverture suivante, matières premières | 49 | -0,160 % | 0,084 % | +0,417 % | +0,6 | -1,712 % | -1,0 | +2,8 % | -8,8 % | -1,1 | trop peu de trades |
| sous 10, à l'ouverture suivante, crypto | 39 | +1,581 % | 0,066 % | +1,347 % | +1,5 | +1,197 % | +1,5 | +16,5 % | +19,2 % | +1,5 | trop peu de trades |
| sous 10, à l'ouverture suivante, devises | 39 | +0,050 % | 0,057 % | -0,073 % | -0,5 | -0,022 % | -0,2 | -0,5 % | -0,2 % | -0,8 | trop peu de trades |
| sous 10, à l'ouverture suivante, indices | 174 | +0,128 % | 0,013 % | -0,104 % | -0,2 | +0,167 % | +0,6 | -1,0 % | +2,0 % | -0,5 | ne tient pas |
| sous 10, à l'ouverture suivante, actions | 127 | +1,311 % | 0,143 % | +1,908 % | +1,6 | -0,499 % | -0,4 | +16,7 % | -3,2 % | +0,3 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), marchés de la source | 98 | +0,057 % | 0,013 % | -0,360 % | -0,5 | +0,317 % | +1,2 | -2,0 % | +2,1 % | -0,5 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), tous les marchés | 231 | +0,788 % | 0,067 % | +0,585 % | +1,0 | +0,705 % | +2,2 | +2,2 % | +3,0 % | +0,7 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), matières premières | 27 | +1,658 % | 0,073 % | +2,905 % | +4,5 | -0,783 % | -0,4 | +10,4 % | -3,1 % | +1,4 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), crypto | 21 | +1,588 % | 0,063 % | +1,231 % | +1,2 | +1,825 % | n. d. | +8,7 % | +11,0 % | +1,1 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), devises | 20 | -0,038 % | 0,063 % | -0,124 % | -0,6 | -0,205 % | -1,5 | -0,5 % | -0,7 % | -1,2 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), indices | 98 | +0,057 % | 0,013 % | -0,360 % | -0,5 | +0,317 % | +1,2 | -2,0 % | +2,1 % | -0,5 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), actions | 65 | +1,522 % | 0,150 % | +0,749 % | +0,5 | +2,095 % | +2,3 | +3,1 % | +7,7 % | +0,4 | trop peu de trades |
| sous 10, stop à 3 ATR(10), marchés de la source | 183 | +0,216 % | 0,013 % | +0,119 % | +0,4 | +0,068 % | +0,2 | +1,2 % | +0,9 % | -0,3 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), tous les marchés | 451 | +0,452 % | 0,069 % | +0,671 % | +1,6 | -0,337 % | -0,7 | +5,1 % | -2,7 % | -0,3 | ne tient pas |
| sous 10, stop à 3 ATR(10), matières premières | 52 | -0,950 % | 0,077 % | +0,193 % | +0,2 | -3,384 % | -1,7 | +1,4 % | -19,5 % | -1,7 | trop peu de trades |
| sous 10, stop à 3 ATR(10), crypto | 40 | +1,179 % | 0,066 % | +0,869 % | +0,8 | +1,198 % | +1,5 | +11,0 % | +19,2 % | +0,9 | trop peu de trades |
| sous 10, stop à 3 ATR(10), devises | 40 | -0,055 % | 0,055 % | -0,156 % | -0,8 | -0,159 % | -0,9 | -1,1 % | -1,2 % | -1,3 | trop peu de trades |
| sous 10, stop à 3 ATR(10), indices | 183 | +0,216 % | 0,013 % | +0,119 % | +0,4 | +0,068 % | +0,2 | +1,2 % | +0,9 % | -0,3 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), actions | 136 | +1,242 % | 0,148 % | +1,650 % | +1,5 | -0,166 % | -0,1 | +14,9 % | -1,2 % | +0,3 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, marchés de la source | 23 | -1,321 % | 0,016 % | -0,646 % | -1,5 | -2,410 % | -1,3 | -2,0 % | -4,1 % | -1,3 | trop peu de trades |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, tous les marchés | 208 | +0,236 % | 0,115 % | -0,030 % | -0,0 | +0,225 % | +0,3 | -0,1 % | +1,0 % | +0,3 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, matières premières | 37 | +0,723 % | 0,100 % | +0,445 % | +0,7 | +0,667 % | +1,1 | +2,0 % | +3,7 % | +1,4 | trop peu de trades |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, crypto | 44 | -0,134 % | 0,101 % | -0,149 % | -0,1 | -0,321 % | -0,3 | -1,3 % | -5,6 % | -0,3 | trop peu de trades |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, devises | 28 | -0,047 % | 0,050 % | -0,058 % | -0,2 | -0,370 % | -1,3 | -0,3 % | -1,8 % | -0,8 | trop peu de trades |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, indices | 23 | -1,321 % | 0,016 % | -0,646 % | -1,5 | -2,410 % | -1,3 | -2,0 % | -4,1 % | -1,3 | trop peu de trades |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, actions | 76 | +0,789 % | 0,184 % | +0,093 % | +0,0 | +0,939 % | +0,6 | +0,3 % | +6,0 % | +0,6 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, marchés de la source | 13 | +0,012 % | 0,016 % | -0,388 % | -1,0 | +0,858 % | +1,6 | -1,1 % | +2,3 % | +0,5 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, tous les marchés | 97 | +0,695 % | 0,125 % | +0,367 % | +0,2 | +0,713 % | +0,6 | +0,6 % | +1,9 % | +0,7 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, matières premières | 17 | +1,809 % | 0,116 % | +0,668 % | +0,6 | +2,171 % | +2,2 | +1,2 % | +6,7 % | +2,3 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, crypto | 24 | +1,183 % | 0,101 % | -0,664 % | -0,2 | +1,955 % | +2,5 | -2,1 % | +28,4 % | +0,8 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, devises | 10 | +0,477 % | 0,057 % | +0,555 % | +3,2 | -0,085 % | -0,2 | +1,3 % | -0,3 % | +1,9 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, indices | 13 | +0,012 % | 0,016 % | -0,388 % | -1,0 | +0,858 % | +1,6 | -1,1 % | +2,3 % | +0,5 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, actions | 33 | +0,102 % | 0,209 % | +1,217 % | +0,3 | -1,082 % | -0,7 | +2,2 % | -4,4 % | +0,1 | trop peu de trades |

### IBS : acheter une clôture dans le bas de la bougie

Source : Alexander Pagonidis (cité par Jonathan Kinlay), Quantitativo, script TradingView de Botnet101 (https://jonathankinlay.com/?p=2199). Pagonidis : +0,35 % le lendemain d'un IBS sous 0,2, -0,13 % après un IBS au-dessus de 0,8. Quantitativo sur le Nasdaq : +0,79 % par trade, 69 % de gagnants. Pandey et Joshi : le résultat s'inverse quand on exécute à l'ouverture suivante.

Règle codée : IBS = (clôture - bas) / (haut - bas). A : IBS sous 0,2, achat à la clôture, vente à la clôture suivante (et le miroir à la vente au-dessus de 0,8). B : tenu jusqu'à un IBS d'au moins 0,8. C (Quantitativo) : clôture sous le plus haut de 10 jours moins 2,5 fois l'amplitude moyenne de 25 jours et IBS sous 0,3, sortie quand la clôture dépasse le haut de la veille. D : RSI(3) sous 10 et IBS d'au plus 0,5, sortie au RSI(3) au-dessus de 40. A et C sont rejouées avec une exécution à l'ouverture suivante. Sans stop.

Relecture de la source : chiffres confirmés ; l'article de Pagonidis n'a été lu que de seconde main, l'étude de Pandey et Joshi est un travail d'étudiants sans frais.

Bougies journalières du courtier (minuit à minuit UTC) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A : IBS sous 0,2, un jour, marchés de la source | 4470 | +0,086 % | 0,020 % | +0,010 % | +0,2 | +0,082 % | +1,7 | +0,5 % | +3,9 % | -0,1 | positive, sous la barre |
| A : IBS sous 0,2, un jour, tous les marchés | 14409 | +0,215 % | 0,120 % | +0,078 % | +1,4 | +0,040 % | +0,5 | +3,6 % | +2,1 % | -1,1 | positive, sous la barre |
| A : IBS sous 0,2, un jour, matières premières | 2296 | +0,073 % | 0,082 % | -0,027 % | -0,4 | -0,036 % | -0,4 | -1,3 % | -1,9 % | -1,4 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, crypto | 1191 | +0,719 % | 0,075 % | +0,814 % | +3,2 | +0,119 % | +0,5 | +41,1 % | +6,1 % | +1,7 | pas confirmée |
| A : IBS sous 0,2, un jour, devises | 1807 | -0,004 % | 0,008 % | -0,037 % | -2,1 | +0,004 % | +0,2 | -1,9 % | +0,2 % | -1,7 | ne tient pas |
| A : IBS sous 0,2, un jour, indices | 4470 | +0,086 % | 0,020 % | +0,010 % | +0,2 | +0,082 % | +1,7 | +0,5 % | +3,9 % | -0,1 | positive, sous la barre |
| A : IBS sous 0,2, un jour, actions | 4645 | +0,366 % | 0,291 % | +0,049 % | +0,4 | +0,034 % | +0,2 | +2,2 % | +1,9 % | -2,0 | positive, sous la barre |
| A à la vente : IBS au-dessus de 0,8, marchés de la source | 6992 | +0,000 % | 0,020 % | -0,009 % | -0,3 | -0,042 % | -1,2 | -0,6 % | -3,0 % | +0,8 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, tous les marchés | 18945 | +0,005 % | 0,106 % | -0,087 % | -2,0 | -0,138 % | -2,5 | -5,4 % | -9,1 % | +0,3 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, matières premières | 2857 | +0,014 % | 0,078 % | -0,108 % | -1,8 | -0,032 % | -0,4 | -6,1 % | -2,1 % | -0,6 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, crypto | 1819 | -0,022 % | 0,075 % | -0,103 % | -0,6 | -0,082 % | -0,5 | -8,4 % | -5,5 % | +1,3 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, devises | 2128 | +0,002 % | 0,008 % | -0,013 % | -0,8 | -0,038 % | -2,0 | -0,7 % | -2,5 % | -1,6 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, indices | 6992 | +0,000 % | 0,020 % | -0,009 % | -0,3 | -0,042 % | -1,2 | -0,6 % | -3,0 % | +0,8 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, actions | 5149 | +0,019 % | 0,289 % | -0,212 % | -2,3 | -0,374 % | -2,6 | -10,8 % | -22,2 % | -0,4 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, marchés de la source | 4470 | +0,095 % | 0,020 % | +0,021 % | +0,4 | +0,090 % | +1,8 | +1,0 % | +4,2 % | -0,9 | positive, sous la barre |
| A exécutée à l'ouverture suivante, tous les marchés | 14406 | +0,160 % | 0,120 % | -0,002 % | -0,0 | +0,032 % | +0,5 | -0,1 % | +1,6 % | -4,8 | ne tient pas |
| A exécutée à l'ouverture suivante, matières premières | 2295 | +0,017 % | 0,082 % | -0,095 % | -1,3 | -0,072 % | -0,8 | -4,4 % | -3,8 % | -3,3 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, crypto | 1191 | +0,572 % | 0,075 % | +0,597 % | +2,4 | +0,112 % | +0,5 | +30,2 % | +5,8 % | -0,4 | positive, sous la barre |
| A exécutée à l'ouverture suivante, devises | 1805 | -0,010 % | 0,008 % | -0,044 % | -2,4 | +0,002 % | +0,1 | -2,2 % | +0,1 % | -2,1 | ne tient pas |
| A exécutée à l'ouverture suivante, indices | 4470 | +0,095 % | 0,020 % | +0,021 % | +0,4 | +0,090 % | +1,8 | +1,0 % | +4,2 % | -0,9 | positive, sous la barre |
| A exécutée à l'ouverture suivante, actions | 4645 | +0,254 % | 0,291 % | -0,125 % | -1,0 | +0,024 % | +0,2 | -5,7 % | +1,3 % | -5,6 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, marchés de la source | 2732 | +0,270 % | 0,020 % | +0,138 % | +1,3 | +0,156 % | +1,7 | +3,9 % | +4,5 % | +0,2 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, tous les marchés | 8174 | +0,594 % | 0,115 % | +0,358 % | +3,0 | +0,363 % | +2,4 | +9,5 % | +10,5 % | -0,9 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, matières premières | 1234 | +0,226 % | 0,082 % | +0,018 % | +0,1 | +0,111 % | +0,5 | +0,4 % | +3,1 % | -1,1 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, crypto | 726 | +1,496 % | 0,075 % | +1,548 % | +3,0 | +0,297 % | +0,7 | +48,3 % | +9,1 % | +0,1 | pas confirmée |
| B : tenu jusqu'à un IBS de 0,8, devises | 970 | +0,021 % | 0,008 % | -0,084 % | -1,6 | +0,055 % | +1,0 | -2,2 % | +1,6 % | -0,9 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, indices | 2732 | +0,270 % | 0,020 % | +0,138 % | +1,3 | +0,156 % | +1,7 | +3,9 % | +4,5 % | +0,2 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, actions | 2512 | +1,087 % | 0,288 % | +0,590 % | +2,5 | +0,818 % | +2,2 | +14,6 % | +24,0 % | -1,0 | positive, sous la barre |
| C : Quantitativo, marchés de la source | 985 | +0,391 % | 0,021 % | +0,104 % | +0,4 | +0,557 % | +3,1 | +1,1 % | +5,2 % | +0,4 | positive, sous la barre |
| C : Quantitativo, tous les marchés | 3179 | +0,673 % | 0,116 % | +0,285 % | +1,2 | +0,643 % | +2,7 | +3,0 % | +7,1 % | -0,8 | positive, sous la barre |
| C : Quantitativo, matières premières | 552 | +0,262 % | 0,080 % | -0,207 % | -0,7 | +0,573 % | +1,5 | -2,3 % | +7,3 % | -0,7 | ne tient pas |
| C : Quantitativo, crypto | 283 | +1,471 % | 0,075 % | +1,665 % | +2,2 | +0,057 % | +0,1 | +19,2 % | +0,8 % | -0,3 | positive, sous la barre |
| C : Quantitativo, devises | 367 | -0,047 % | 0,008 % | -0,153 % | -1,7 | -0,034 % | -0,4 | -1,6 % | -0,4 % | -1,7 | perd même sans frais |
| C : Quantitativo, indices | 985 | +0,391 % | 0,021 % | +0,104 % | +0,4 | +0,557 % | +3,1 | +1,1 % | +5,2 % | +0,4 | positive, sous la barre |
| C : Quantitativo, actions | 992 | +1,221 % | 0,282 % | +0,551 % | +1,3 | +1,110 % | +2,0 | +5,3 % | +13,5 % | -0,9 | positive, sous la barre |
| C exécutée à l'ouverture suivante, marchés de la source | 985 | +0,364 % | 0,021 % | +0,090 % | +0,4 | +0,506 % | +2,9 | +1,0 % | +4,7 % | +0,1 | positive, sous la barre |
| C exécutée à l'ouverture suivante, tous les marchés | 3177 | +0,657 % | 0,116 % | +0,279 % | +1,2 | +0,611 % | +2,6 | +2,9 % | +6,8 % | -1,5 | positive, sous la barre |
| C exécutée à l'ouverture suivante, matières premières | 552 | +0,282 % | 0,080 % | -0,159 % | -0,5 | +0,541 % | +1,4 | -1,8 % | +6,9 % | -0,8 | ne tient pas |
| C exécutée à l'ouverture suivante, crypto | 281 | +1,268 % | 0,075 % | +1,271 % | +1,7 | +0,167 % | +0,2 | +14,7 % | +2,3 % | -1,1 | positive, sous la barre |
| C exécutée à l'ouverture suivante, devises | 367 | -0,049 % | 0,008 % | -0,160 % | -1,8 | -0,023 % | -0,3 | -1,7 % | -0,2 % | -1,8 | perd même sans frais |
| C exécutée à l'ouverture suivante, indices | 985 | +0,364 % | 0,021 % | +0,090 % | +0,4 | +0,506 % | +2,9 | +1,0 % | +4,7 % | +0,1 | positive, sous la barre |
| C exécutée à l'ouverture suivante, actions | 992 | +1,246 % | 0,282 % | +0,638 % | +1,5 | +1,039 % | +1,9 | +6,2 % | +12,6 % | -1,5 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, marchés de la source | 474 | +0,515 % | 0,021 % | +0,208 % | +0,6 | +0,807 % | +3,3 | +1,1 % | +4,0 % | +1,1 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, tous les marchés | 1473 | +0,627 % | 0,109 % | +0,257 % | +1,2 | +0,707 % | +1,8 | +1,3 % | +3,5 % | +0,1 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, matières premières | 246 | +0,038 % | 0,079 % | -0,433 % | -1,3 | +0,480 % | +1,0 | -2,2 % | +2,5 % | -1,2 | ne tient pas |
| D : RSI(3) sous 10 et IBS sous 0,5, crypto | 150 | +1,125 % | 0,075 % | +1,461 % | +1,2 | -0,557 % | -0,5 | +9,6 % | -3,7 % | -0,2 | ne tient pas |
| D : RSI(3) sous 10 et IBS sous 0,5, devises | 213 | +0,150 % | 0,008 % | +0,105 % | +1,0 | +0,079 % | +0,6 | +0,7 % | +0,4 % | +1,2 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, indices | 474 | +0,515 % | 0,021 % | +0,208 % | +0,6 | +0,807 % | +3,3 | +1,1 % | +4,0 % | +1,1 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, actions | 390 | +1,204 % | 0,302 % | +0,391 % | +0,8 | +1,410 % | +1,4 | +1,5 % | +6,8 % | -0,0 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, NVDA (un des trois meilleurs marchés à la sélection) | 396 | +1,387 % | 0,091 % | +1,380 % | +4,2 | +0,762 % | +1,7 | +47,5 % | +23,7 % | -1,4 | pas confirmée |
| A : IBS sous 0,2, un jour, NVDA (un des trois meilleurs marchés à la sélection) | 677 | +0,712 % | 0,090 % | +0,589 % | +3,8 | +0,588 % | +2,5 | +34,2 % | +31,6 % | +0,8 | confirmée, portée par le marché |
| B : tenu jusqu'à un IBS de 0,8, US100 (un des trois meilleurs marchés à la sélection) | 367 | +0,576 % | 0,006 % | +0,506 % | +3,6 | +0,425 % | +2,9 | +15,7 % | +12,8 % | +2,6 | confirmée |
| A : IBS sous 0,2, un jour, crypto, marché agité (adaptation retenue) | 449 | +1,202 % | 0,075 % | +1,525 % | +3,7 | +0,388 % | +0,9 | +27,7 % | +9,5 % | +2,8 | pas confirmée |
| A exécutée à l'ouverture suivante, crypto, marché agité (adaptation retenue) | 469 | +1,106 % | 0,075 % | +1,454 % | +3,5 | +0,274 % | +0,7 | +27,3 % | +7,1 % | +1,7 | pas confirmée |
| B : tenu jusqu'à un IBS de 0,8, tous les marchés, marché agité (adaptation retenue) | 3726 | +0,893 % | 0,120 % | +0,599 % | +3,2 | +0,777 % | +3,3 | +7,9 % | +9,8 % | +1,6 | confirmée, portée par le marché |
| B : tenu jusqu'à un IBS de 0,8, crypto, marché agité (adaptation retenue) | 295 | +2,371 % | 0,076 % | +2,617 % | +3,3 | +1,088 % | +1,8 | +32,7 % | +16,4 % | +2,0 | pas confirmée |
| C : Quantitativo, crypto, marché agité (adaptation retenue) | 106 | +4,000 % | 0,076 % | +5,362 % | +5,6 | +1,159 % | +1,5 | +24,5 % | +7,0 % | +3,7 | pas confirmée |
| C exécutée à l'ouverture suivante, crypto, marché agité (adaptation retenue) | 123 | +2,864 % | 0,076 % | +4,048 % | +4,5 | +0,023 % | +0,0 | +21,1 % | +0,2 % | +1,3 | pas confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A : IBS sous 0,2, un jour, marchés de la source | 1156 | +0,069 % | 0,016 % | -0,001 % | -0,0 | +0,066 % | +0,7 | -0,1 % | +3,6 % | -0,5 | ne tient pas |
| A : IBS sous 0,2, un jour, tous les marchés | 3735 | +0,145 % | 0,105 % | +0,001 % | +0,0 | +0,027 % | +0,2 | +0,0 % | +1,5 % | -0,9 | positive, sous la barre |
| A : IBS sous 0,2, un jour, matières premières | 578 | +0,164 % | 0,104 % | +0,108 % | +0,9 | -0,103 % | -0,5 | +5,3 % | -5,3 % | -0,4 | ne tient pas |
| A : IBS sous 0,2, un jour, crypto | 292 | +0,057 % | 0,101 % | -0,083 % | -0,3 | -0,145 % | -0,3 | -3,9 % | -8,5 % | -0,5 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, devises | 422 | +0,010 % | 0,053 % | -0,048 % | -1,4 | -0,065 % | -2,1 | -2,2 % | -3,5 % | -2,3 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, indices | 1156 | +0,069 % | 0,016 % | -0,001 % | -0,0 | +0,066 % | +0,7 | -0,1 % | +3,6 % | -0,5 | ne tient pas |
| A : IBS sous 0,2, un jour, actions | 1287 | +0,268 % | 0,203 % | -0,012 % | -0,0 | +0,119 % | +0,4 | -0,6 % | +7,1 % | -0,7 | ne tient pas |
| A à la vente : IBS au-dessus de 0,8, marchés de la source | 1591 | -0,078 % | 0,015 % | -0,095 % | -2,1 | -0,089 % | -1,2 | -6,9 % | -5,3 % | -1,1 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, tous les marchés | 4753 | -0,058 % | 0,087 % | -0,173 % | -2,4 | -0,094 % | -0,7 | -11,8 % | -5,5 % | -0,8 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, matières premières | 790 | +0,032 % | 0,089 % | -0,100 % | -1,0 | -0,002 % | -0,0 | -7,1 % | -0,1 % | +0,3 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, crypto | 449 | -0,011 % | 0,106 % | -0,116 % | -0,6 | -0,120 % | -0,5 | -9,3 % | -8,5 % | -0,5 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, devises | 592 | +0,012 % | 0,050 % | -0,064 % | -2,2 | -0,031 % | -1,0 | -4,5 % | -2,0 % | -2,0 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, indices | 1591 | -0,078 % | 0,015 % | -0,095 % | -2,1 | -0,089 % | -1,2 | -6,9 % | -5,3 % | -1,1 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, actions | 1331 | -0,137 % | 0,183 % | -0,380 % | -2,0 | -0,174 % | -0,5 | -22,5 % | -9,2 % | -0,7 | perd même sans frais |
| A exécutée à l'ouverture suivante, marchés de la source | 1153 | +0,078 % | 0,016 % | +0,025 % | +0,4 | +0,039 % | +0,4 | +1,2 % | +2,2 % | -1,2 | positive, sous la barre |
| A exécutée à l'ouverture suivante, tous les marchés | 3728 | +0,130 % | 0,104 % | +0,005 % | +0,1 | -0,026 % | -0,2 | +0,3 % | -1,4 % | -2,3 | ne tient pas |
| A exécutée à l'ouverture suivante, matières premières | 578 | +0,118 % | 0,103 % | +0,066 % | +0,6 | -0,153 % | -0,6 | +3,2 % | -7,8 % | -1,4 | ne tient pas |
| A exécutée à l'ouverture suivante, crypto | 292 | +0,058 % | 0,101 % | -0,082 % | -0,3 | -0,145 % | -0,3 | -3,9 % | -8,5 % | -0,6 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, devises | 422 | -0,001 % | 0,052 % | -0,057 % | -1,7 | -0,076 % | -2,4 | -2,6 % | -4,0 % | -2,9 | perd même sans frais |
| A exécutée à l'ouverture suivante, indices | 1153 | +0,078 % | 0,016 % | +0,025 % | +0,4 | +0,039 % | +0,4 | +1,2 % | +2,2 % | -1,2 | positive, sous la barre |
| A exécutée à l'ouverture suivante, actions | 1283 | +0,241 % | 0,202 % | -0,001 % | -0,0 | +0,016 % | +0,1 | -0,1 % | +1,0 % | -1,8 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, marchés de la source | 647 | +0,235 % | 0,016 % | +0,067 % | +0,6 | +0,161 % | +0,6 | +1,9 % | +4,3 % | -0,8 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, tous les marchés | 2050 | +0,352 % | 0,098 % | +0,270 % | +1,1 | -0,200 % | -0,6 | +7,7 % | -5,4 % | -1,1 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, matières premières | 323 | +0,327 % | 0,097 % | +0,358 % | +1,2 | -0,336 % | -0,6 | +10,1 % | -8,9 % | -0,5 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, crypto | 192 | +0,159 % | 0,106 % | +0,169 % | +0,3 | -1,034 % | -1,1 | +5,6 % | -35,0 % | -0,6 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, devises | 242 | +0,060 % | 0,053 % | +0,013 % | +0,2 | -0,158 % | -1,7 | +0,4 % | -3,9 % | -0,9 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, indices | 647 | +0,235 % | 0,016 % | +0,067 % | +0,6 | +0,161 % | +0,6 | +1,9 % | +4,3 % | -0,8 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, actions | 646 | +0,648 % | 0,195 % | +0,560 % | +0,9 | -0,245 % | -0,3 | +15,7 % | -7,0 % | -0,9 | ne tient pas |
| C : Quantitativo, marchés de la source | 303 | +0,521 % | 0,016 % | +0,269 % | +1,1 | +0,569 % | +1,9 | +3,2 % | +10,2 % | +1,1 | positive, sous la barre |
| C : Quantitativo, tous les marchés | 966 | +0,900 % | 0,104 % | +0,818 % | +2,6 | +0,417 % | +1,0 | +10,3 % | +6,6 % | +1,2 | positive, sous la barre |
| C : Quantitativo, matières premières | 144 | +0,841 % | 0,096 % | +0,492 % | +0,9 | +0,858 % | +1,3 | +5,5 % | +14,3 % | +0,8 | positive, sous la barre |
| C : Quantitativo, crypto | 80 | +0,441 % | 0,097 % | +1,656 % | +2,2 | -3,565 % | -1,2 | +25,9 % | -51,2 % | -0,0 | ne tient pas |
| C : Quantitativo, devises | 90 | +0,155 % | 0,053 % | +0,073 % | +0,5 | -0,006 % | -0,0 | +0,8 % | -0,1 % | +0,2 | ne tient pas |
| C : Quantitativo, indices | 303 | +0,521 % | 0,016 % | +0,269 % | +1,1 | +0,569 % | +1,9 | +3,2 % | +10,2 % | +1,1 | positive, sous la barre |
| C : Quantitativo, actions | 349 | +1,552 % | 0,198 % | +1,367 % | +1,7 | +0,959 % | +1,2 | +20,4 % | +16,4 % | +0,8 | positive, sous la barre |
| C exécutée à l'ouverture suivante, marchés de la source | 303 | +0,525 % | 0,016 % | +0,350 % | +1,4 | +0,461 % | +1,5 | +4,2 % | +7,8 % | +0,9 | positive, sous la barre |
| C exécutée à l'ouverture suivante, tous les marchés | 966 | +0,862 % | 0,103 % | +0,875 % | +2,6 | +0,227 % | +0,5 | +11,0 % | +3,6 % | +0,7 | positive, sous la barre |
| C exécutée à l'ouverture suivante, matières premières | 144 | +0,813 % | 0,097 % | +0,462 % | +0,9 | +0,836 % | +1,3 | +5,1 % | +14,0 % | +0,6 | positive, sous la barre |
| C exécutée à l'ouverture suivante, crypto | 80 | +0,442 % | 0,097 % | +1,656 % | +2,2 | -3,564 % | -1,2 | +25,9 % | -51,2 % | -0,1 | ne tient pas |
| C exécutée à l'ouverture suivante, devises | 90 | +0,154 % | 0,055 % | +0,059 % | +0,4 | +0,012 % | +0,1 | +0,6 % | +0,2 % | +0,2 | positive, sous la barre |
| C exécutée à l'ouverture suivante, indices | 303 | +0,525 % | 0,016 % | +0,350 % | +1,4 | +0,461 % | +1,5 | +4,2 % | +7,8 % | +0,9 | positive, sous la barre |
| C exécutée à l'ouverture suivante, actions | 349 | +1,454 % | 0,196 % | +1,468 % | +1,8 | +0,515 % | +0,6 | +21,9 % | +8,9 % | +0,4 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, marchés de la source | 106 | +0,990 % | 0,014 % | +0,877 % | +2,1 | +0,890 % | +3,8 | +3,6 % | +5,6 % | +2,8 | trop peu de trades |
| D : RSI(3) sous 10 et IBS sous 0,5, tous les marchés | 355 | +0,829 % | 0,095 % | +0,746 % | +1,5 | +0,408 % | +0,6 | +3,3 % | +2,4 % | +0,8 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, matières premières | 48 | +1,325 % | 0,093 % | +1,458 % | +2,0 | +0,600 % | +0,4 | +5,8 % | +3,0 % | +1,3 | trop peu de trades |
| D : RSI(3) sous 10 et IBS sous 0,5, crypto | 51 | +0,505 % | 0,107 % | +1,999 % | +2,5 | -4,667 % | -2,1 | +18,9 % | -37,5 % | +0,1 | trop peu de trades |
| D : RSI(3) sous 10 et IBS sous 0,5, devises | 41 | +0,062 % | 0,050 % | +0,059 % | +0,2 | -0,148 % | -0,6 | +0,3 % | -1,0 % | -0,2 | trop peu de trades |
| D : RSI(3) sous 10 et IBS sous 0,5, indices | 106 | +0,990 % | 0,014 % | +0,877 % | +2,1 | +0,890 % | +3,8 | +3,6 % | +5,6 % | +2,8 | trop peu de trades |
| D : RSI(3) sous 10 et IBS sous 0,5, actions | 109 | +0,894 % | 0,184 % | -0,204 % | -0,2 | +1,728 % | +1,3 | -0,8 % | +10,8 % | -0,0 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, SHOP (un des trois meilleurs marchés à la sélection) | 86 | +1,460 % | 0,215 % | +1,961 % | +3,5 | -0,833 % | -0,7 | +59,9 % | -25,9 % | +0,8 | pas confirmée |
| C : Quantitativo, MSTR (un des trois meilleurs marchés à la sélection) | 43 | +3,245 % | 0,295 % | +5,115 % | +3,0 | -3,172 % | -0,9 | +86,7 % | -47,0 % | +1,2 | pas confirmée |
| B : tenu jusqu'à un IBS de 0,8, PLTR (un des trois meilleurs marchés à la sélection) | 78 | +2,362 % | 0,224 % | +2,878 % | +2,7 | -0,040 % | -0,0 | +82,1 % | -1,1 % | +0,6 | ne tient pas |

### IBS entre indices : acheter le plus faible, vendre le plus fort

Source : Aditya Pandey et Kunal Joshi (NYU Stern, arXiv 2306.12434) (https://arxiv.org/html/2306.12434v1). Sharpe de 2,9 à 3,9 de clôture à clôture sur 15 ETF de pays (2009-2019), sans frais ; -0,25 d'ouverture à ouverture.

Règle codée : chaque jour à la clôture, parmi les quatre indices américains puis parmi les quatre européens : achat de celui dont l'IBS est le plus bas, vente de celui dont l'IBS est le plus haut, sortie à la clôture suivante.

Relecture de la source : prépublication non relue par des pairs, tableau incohérent relevé par la relecture.

Bougies journalières du courtier (minuit à minuit UTC) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| le plus bas contre le plus haut, marchés de la source | 12176 | +0,030 % | 0,020 % | -0,006 % | -1,0 | -0,003 % | -0,4 | -0,8 % | -0,4 % | -0,9 | perd, mangée par les frais |
| le plus bas contre le plus haut, tous les marchés | 12176 | +0,030 % | 0,020 % | -0,006 % | -1,0 | -0,003 % | -0,4 | -0,8 % | -0,4 % | -0,9 | perd, mangée par les frais |
| le plus bas contre le plus haut, indices | 12176 | +0,030 % | 0,020 % | -0,006 % | -1,0 | -0,003 % | -0,4 | -0,8 % | -0,4 % | -0,9 | perd, mangée par les frais |
| le plus bas contre le plus haut, DE40 (un des trois meilleurs marchés à la sélection) | 1866 | +0,144 % | 0,032 % | +0,097 % | +2,8 | +0,092 % | +2,2 | +16,0 % | +12,7 % | +3,5 | positive, sous la barre |
| le plus bas contre le plus haut, US30 (un des trois meilleurs marchés à la sélection) | 1561 | +0,056 % | 0,004 % | +0,063 % | +1,6 | -0,013 % | -0,4 | +7,8 % | -1,9 % | +1,2 | ne tient pas |
| le plus bas contre le plus haut, FR40 (un des trois meilleurs marchés à la sélection) | 1373 | +0,039 % | 0,016 % | -0,003 % | -0,1 | +0,026 % | +0,6 | -0,3 % | +3,6 % | +0,3 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| le plus bas contre le plus haut, marchés de la source | 3012 | +0,001 % | 0,015 % | -0,025 % | -2,0 | -0,042 % | -2,6 | -3,2 % | -5,4 % | -2,9 | perd, mangée par les frais |
| le plus bas contre le plus haut, tous les marchés | 3012 | +0,001 % | 0,015 % | -0,025 % | -2,0 | -0,042 % | -2,6 | -3,2 % | -5,4 % | -2,9 | perd, mangée par les frais |
| le plus bas contre le plus haut, indices | 3012 | +0,001 % | 0,015 % | -0,025 % | -2,0 | -0,042 % | -2,6 | -3,2 % | -5,4 % | -2,9 | perd, mangée par les frais |
| le plus bas contre le plus haut, EU50 (un des trois meilleurs marchés à la sélection) | 288 | +0,054 % | 0,034 % | +0,109 % | +1,7 | -0,174 % | -2,1 | +10,0 % | -19,9 % | +0,2 | ne tient pas |
| le plus bas contre le plus haut, US500 (un des trois meilleurs marchés à la sélection) | 206 | +0,079 % | 0,008 % | +0,105 % | +1,5 | -0,046 % | -0,4 | +7,3 % | -3,5 % | +1,1 | ne tient pas |
| le plus bas contre le plus haut, DE40 (un des trois meilleurs marchés à la sélection) | 380 | +0,049 % | 0,007 % | +0,041 % | +0,8 | -0,002 % | -0,0 | +5,4 % | -0,2 % | +0,8 | ne tient pas |

### Baisses de suite au-dessus de la moyenne 200 jours

Source : Quantpedia (étude du 19 juin 2026), Quantified Strategies (https://quantpedia.com/testing-an-ai-assisted-research-workflow-for-multi-asset-pullback-strategy-discovery/). Quantpedia, six classes d'actifs, 2006-2025, sans frais : 9 % par an, Sharpe 0,95 (deux jours) ou 0,78 (trois jours) ; par actif seul, Sharpe de 0,1 à 0,2.

Règle codée : clôture au-dessus de la moyenne 200 jours et deux clôtures en baisse de suite (ou trois) : achat à la clôture, vente à la clôture suivante. Variante Quantified Strategies : trois baisses, sans filtre, vente à l'ouverture suivante. Le dosage par la volatilité de l'étude n'est pas repris.

Relecture de la source : règle confirmée ; elle sort d'une grille de 100 combinaisons, sans période de contrôle ni frais dans la source.

Bougies journalières du courtier (minuit à minuit UTC) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| deux baisses de suite, marchés de la source | 1363 | +0,078 % | 0,016 % | +0,011 % | +0,2 | +0,078 % | +1,5 | +0,3 % | +2,9 % | +0,0 | positive, sous la barre |
| deux baisses de suite, tous les marchés | 8443 | +0,165 % | 0,103 % | +0,044 % | +0,9 | +0,015 % | +0,3 | +1,1 % | +0,6 % | -2,6 | positive, sous la barre |
| deux baisses de suite, matières premières | 1226 | +0,150 % | 0,075 % | -0,028 % | -0,3 | +0,183 % | +1,7 | -0,8 % | +5,6 % | +0,0 | ne tient pas |
| deux baisses de suite, crypto | 885 | +0,393 % | 0,075 % | +0,291 % | +1,3 | +0,203 % | +1,4 | +12,5 % | +9,4 % | +0,1 | positive, sous la barre |
| deux baisses de suite, devises | 911 | +0,025 % | 0,008 % | +0,012 % | +0,7 | -0,004 % | -0,2 | +0,3 % | -0,1 % | +0,2 | ne tient pas |
| deux baisses de suite, indices | 3106 | +0,045 % | 0,019 % | -0,014 % | -0,3 | +0,004 % | +0,1 | -0,4 % | +0,2 % | -1,4 | ne tient pas |
| deux baisses de suite, actions | 2315 | +0,302 % | 0,277 % | +0,079 % | +0,7 | -0,088 % | -0,6 | +1,5 % | -3,4 % | -3,3 | ne tient pas |
| trois baisses de suite, marchés de la source | 567 | +0,028 % | 0,016 % | -0,084 % | -1,2 | +0,081 % | +1,1 | -1,0 % | +1,3 % | -0,9 | ne tient pas |
| trois baisses de suite, tous les marchés | 3506 | +0,252 % | 0,104 % | +0,126 % | +1,7 | +0,105 % | +1,3 | +1,3 % | +1,8 % | -0,4 | positive, sous la barre |
| trois baisses de suite, matières premières | 501 | +0,121 % | 0,075 % | -0,087 % | -0,7 | +0,192 % | +1,2 | -1,0 % | +2,5 % | -0,3 | ne tient pas |
| trois baisses de suite, crypto | 356 | +0,795 % | 0,075 % | +0,802 % | +2,0 | +0,449 % | +2,2 | +14,2 % | +8,7 % | +1,6 | positive, sous la barre |
| trois baisses de suite, devises | 391 | +0,043 % | 0,008 % | +0,012 % | +0,5 | +0,039 % | +1,2 | +0,1 % | +0,6 % | +1,1 | positive, sous la barre |
| trois baisses de suite, indices | 1265 | +0,063 % | 0,019 % | -0,023 % | -0,3 | +0,056 % | +1,0 | -0,3 % | +1,1 % | -0,6 | ne tient pas |
| trois baisses de suite, actions | 993 | +0,444 % | 0,275 % | +0,233 % | +1,4 | +0,055 % | +0,3 | +1,8 % | +1,0 % | -1,3 | positive, sous la barre |
| trois baisses, sans filtre, vente à l'ouverture suivante, marchés de la source | 1276 | +0,020 % | 0,018 % | +0,006 % | +0,3 | -0,022 % | -1,1 | +0,2 % | -0,6 % | -2,0 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, tous les marchés | 7433 | +0,032 % | 0,105 % | -0,079 % | -2,7 | -0,082 % | -2,3 | -1,8 % | -2,3 % | -8,2 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, matières premières | 1290 | +0,015 % | 0,083 % | -0,068 % | -2,0 | -0,086 % | -1,8 | -1,8 % | -2,3 % | -4,4 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, crypto | 796 | +0,110 % | 0,075 % | +0,102 % | +1,0 | -0,067 % | -9,4 | +3,2 % | -2,7 % | -3,5 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, devises | 1095 | -0,001 % | 0,008 % | -0,012 % | -7,2 | -0,012 % | -2,4 | -0,4 % | -0,4 % | -6,1 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, indices | 2232 | -0,001 % | 0,020 % | -0,022 % | -1,0 | -0,048 % | -1,5 | -0,5 % | -1,2 % | -3,9 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, actions | 2020 | +0,067 % | 0,277 % | -0,283 % | -2,9 | -0,142 % | -1,6 | -5,0 % | -4,1 % | -6,8 | perd, mangée par les frais |
| trois baisses de suite, EURUSD (un des trois meilleurs marchés à la sélection) | 131 | +0,032 % | 0,006 % | +0,076 % | +2,3 | -0,032 % | -0,7 | +0,8 % | -0,7 % | +0,6 | ne tient pas |
| trois baisses de suite, NVDA (un des trois meilleurs marchés à la sélection) | 172 | +0,822 % | 0,090 % | +0,727 % | +2,1 | +0,673 % | +2,5 | +9,2 % | +16,6 % | +0,1 | positive, sous la barre |
| trois baisses de suite, BTCUSD (un des trois meilleurs marchés à la sélection) | 184 | +0,719 % | 0,068 % | +0,860 % | +2,1 | +0,273 % | +1,2 | +14,4 % | +6,2 % | +1,7 | positive, sous la barre |
| trois baisses de suite, crypto, marché agité (adaptation retenue) | 160 | +1,989 % | 0,075 % | +2,145 % | +4,2 | +1,208 % | +2,8 | +20,2 % | +11,3 % | +4,3 | confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| deux baisses de suite, marchés de la source | 278 | +0,072 % | 0,024 % | +0,006 % | +0,1 | +0,048 % | +0,3 | +0,2 % | +1,8 % | -0,4 | positive, sous la barre |
| deux baisses de suite, tous les marchés | 1921 | +0,049 % | 0,071 % | -0,062 % | -0,5 | -0,039 % | -0,3 | -2,0 % | -1,2 % | -1,8 | perd, mangée par les frais |
| deux baisses de suite, matières premières | 248 | +0,359 % | 0,084 % | +0,325 % | +1,8 | +0,130 % | +0,4 | +10,7 % | +3,2 % | +0,8 | positive, sous la barre |
| deux baisses de suite, crypto | 155 | +0,144 % | 0,066 % | -0,039 % | -0,1 | +0,239 % | +0,7 | -1,9 % | +14,8 % | -0,2 | ne tient pas |
| deux baisses de suite, devises | 187 | +0,017 % | 0,054 % | -0,041 % | -0,7 | -0,062 % | -1,2 | -1,4 % | -1,4 % | -1,3 | perd, mangée par les frais |
| deux baisses de suite, indices | 744 | +0,078 % | 0,014 % | +0,020 % | +0,2 | +0,048 % | +0,6 | +0,8 % | +2,4 % | -0,2 | positive, sous la barre |
| deux baisses de suite, actions | 587 | -0,135 % | 0,144 % | -0,320 % | -1,2 | -0,296 % | -0,8 | -12,7 % | -8,2 % | -2,4 | perd même sans frais |
| trois baisses de suite, marchés de la source | 123 | +0,066 % | 0,026 % | -0,011 % | -0,1 | +0,062 % | +0,2 | -0,2 % | +1,0 % | -0,3 | ne tient pas |
| trois baisses de suite, tous les marchés | 863 | +0,175 % | 0,076 % | +0,077 % | +0,4 | +0,057 % | +0,4 | +1,1 % | +0,8 % | -0,3 | positive, sous la barre |
| trois baisses de suite, matières premières | 104 | +0,746 % | 0,089 % | +0,941 % | +2,5 | +0,082 % | +0,1 | +13,3 % | +0,9 % | +1,6 | positive, sous la barre |
| trois baisses de suite, crypto | 73 | +0,484 % | 0,063 % | +0,297 % | +0,7 | +0,598 % | +1,5 | +6,8 % | +18,0 % | +0,9 | positive, sous la barre |
| trois baisses de suite, devises | 80 | -0,002 % | 0,054 % | -0,080 % | -1,2 | -0,039 % | -0,5 | -1,2 % | -0,4 % | -1,4 | trop peu de trades |
| trois baisses de suite, indices | 314 | +0,100 % | 0,013 % | -0,045 % | -0,5 | +0,175 % | +1,5 | -0,8 % | +3,7 % | +0,2 | ne tient pas |
| trois baisses de suite, actions | 292 | +0,023 % | 0,147 % | -0,142 % | -0,4 | -0,183 % | -0,5 | -2,8 % | -2,6 % | -1,3 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, marchés de la source | 305 | +0,076 % | 0,033 % | -0,004 % | -0,1 | +0,091 % | +1,3 | -0,1 % | +2,6 % | -0,0 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, tous les marchés | 1951 | +0,223 % | 0,111 % | +0,041 % | +0,5 | +0,182 % | +1,4 | +1,0 % | +5,3 % | +0,1 | positive, sous la barre |
| trois baisses, sans filtre, vente à l'ouverture suivante, matières premières | 263 | +0,022 % | 0,101 % | -0,163 % | -3,7 | +0,055 % | +0,3 | -3,8 % | +1,2 % | -2,5 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, crypto | 221 | -0,000 % | 0,106 % | -0,118 % | -14,8 | -0,082 % | -35,6 | -4,3 % | -3,5 % | -9,9 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, devises | 243 | -0,000 % | 0,052 % | -0,055 % | -5,2 | -0,057 % | -9,5 | -1,5 % | -1,7 % | -8,1 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, indices | 507 | +0,173 % | 0,015 % | +0,087 % | +0,8 | +0,191 % | +2,4 | +1,7 % | +5,2 % | +1,0 | positive, sous la barre |
| trois baisses, sans filtre, vente à l'ouverture suivante, actions | 717 | +0,477 % | 0,203 % | +0,169 % | +0,9 | +0,381 % | +1,2 | +5,0 % | +12,8 % | +0,5 | positive, sous la barre |
| trois baisses, sans filtre, vente à l'ouverture suivante, US500 (un des trois meilleurs marchés à la sélection) | 63 | +0,416 % | 0,008 % | +0,298 % | +2,5 | +0,494 % | +2,5 | +5,6 % | +15,4 % | +3,0 | positive, sous la barre |
| trois baisses, sans filtre, vente à l'ouverture suivante, NVDA (un des trois meilleurs marchés à la sélection) | 71 | +1,154 % | 0,099 % | +0,925 % | +2,1 | +1,127 % | +1,1 | +18,4 % | +46,0 % | +1,7 | positive, sous la barre |
| deux baisses de suite, SILVER (un des trois meilleurs marchés à la sélection) | 68 | +0,432 % | 0,105 % | +0,219 % | +1,5 | +0,509 % | +0,7 | +9,4 % | +25,8 % | +0,8 | positive, sous la barre |

### Double 7 de Connors

Source : Larry Connors et Cesar Alvarez (chapitre 10), rejoué par StrategyQuant (https://strategyquant.com/blog/larry-connors-double-7-strategy-tested-on-spy-and-8-other-markets/). Livre, sans frais : S&P 500 depuis 1993, 153 trades, 80 % de gagnants, +0,85 % par trade. StrategyQuant jusqu'en 2026 : 333 trades, facteur de profit 2,35.

Règle codée : clôture au-dessus de la moyenne 200 jours et clôture la plus basse de 7 jours : achat à la clôture ; vente à la clôture la plus haute de 7 jours. Sans stop. 5 et 10 jours en contrôle de solidité.

Relecture de la source : chapitre du livre et article ouverts, règle et chiffres conformes ; ni frais ni période de contrôle.

Bougies journalières du courtier (minuit à minuit UTC) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 7 jours, marchés de la source | 860 | +0,299 % | 0,020 % | -0,147 % | -0,3 | +0,245 % | +1,3 | -1,3 % | +3,0 % | -1,2 | ne tient pas |
| 7 jours, tous les marchés | 2376 | +0,897 % | 0,123 % | +0,335 % | +1,1 | +0,773 % | +2,3 | +2,6 % | +7,8 % | -2,2 | positive, sous la barre |
| 7 jours, matières premières | 325 | +0,227 % | 0,073 % | -0,026 % | -0,1 | -0,056 % | -0,1 | -0,2 % | -0,4 % | -1,3 | perd, mangée par les frais |
| 7 jours, crypto | 234 | +1,766 % | 0,075 % | +1,398 % | +1,3 | +0,688 % | +0,9 | +16,2 % | +8,5 % | -1,4 | positive, sous la barre |
| 7 jours, devises | 230 | +0,027 % | 0,008 % | -0,083 % | -0,6 | -0,092 % | -0,7 | -0,5 % | -0,8 % | -1,1 | perd, mangée par les frais |
| 7 jours, indices | 860 | +0,299 % | 0,020 % | -0,147 % | -0,3 | +0,245 % | +1,3 | -1,3 % | +3,0 % | -1,2 | ne tient pas |
| 7 jours, actions | 727 | +1,900 % | 0,319 % | +0,831 % | +2,0 | +2,080 % | +2,5 | +6,2 % | +19,8 % | -1,5 | positive, sous la barre |
| 5 jours, marchés de la source | 1287 | +0,303 % | 0,020 % | +0,115 % | +0,7 | +0,090 % | +0,6 | +1,5 % | +1,5 % | -1,1 | positive, sous la barre |
| 5 jours, tous les marchés | 3532 | +0,584 % | 0,121 % | +0,214 % | +1,2 | +0,384 % | +1,7 | +2,5 % | +5,6 % | -3,0 | positive, sous la barre |
| 5 jours, matières premières | 473 | +0,212 % | 0,072 % | +0,038 % | +0,1 | -0,058 % | -0,1 | +0,4 % | -0,6 % | -1,3 | ne tient pas |
| 5 jours, crypto | 351 | +1,176 % | 0,075 % | +0,654 % | +0,9 | +0,826 % | +1,7 | +11,1 % | +15,4 % | -1,4 | positive, sous la barre |
| 5 jours, devises | 337 | +0,005 % | 0,008 % | -0,095 % | -0,9 | -0,050 % | -0,5 | -0,8 % | -0,6 % | -1,3 | perd, mangée par les frais |
| 5 jours, indices | 1287 | +0,303 % | 0,020 % | +0,115 % | +0,7 | +0,090 % | +0,6 | +1,5 % | +1,5 % | -1,1 | positive, sous la barre |
| 5 jours, actions | 1084 | +1,070 % | 0,313 % | +0,360 % | +1,2 | +0,927 % | +1,7 | +4,1 % | +12,9 % | -2,7 | positive, sous la barre |
| 10 jours, marchés de la source | 611 | +0,564 % | 0,020 % | +0,074 % | +0,1 | +0,344 % | +1,2 | +0,5 % | +2,7 % | -0,8 | positive, sous la barre |
| 10 jours, tous les marchés | 1606 | +1,134 % | 0,117 % | +0,519 % | +1,2 | +0,817 % | +2,3 | +2,8 % | +5,4 % | -2,6 | positive, sous la barre |
| 10 jours, matières premières | 223 | +0,348 % | 0,073 % | -0,240 % | -0,3 | +0,349 % | +0,4 | -1,2 % | +2,0 % | -1,3 | ne tient pas |
| 10 jours, crypto | 154 | +1,694 % | 0,075 % | +0,592 % | +0,4 | +1,033 % | +1,0 | +4,3 % | +9,0 % | -2,2 | positive, sous la barre |
| 10 jours, devises | 156 | +0,093 % | 0,008 % | -0,016 % | -0,1 | -0,140 % | -0,7 | -0,1 % | -0,9 % | -0,7 | perd, mangée par les frais |
| 10 jours, indices | 611 | +0,564 % | 0,020 % | +0,074 % | +0,1 | +0,344 % | +1,2 | +0,5 % | +2,7 % | -0,8 | positive, sous la barre |
| 10 jours, actions | 462 | +2,434 % | 0,319 % | +1,592 % | +2,5 | +1,995 % | +2,1 | +7,9 % | +11,5 % | -2,0 | positive, sous la barre |
| 10 jours, NVDA (un des trois meilleurs marchés à la sélection) | 83 | +3,862 % | 0,092 % | +2,979 % | +2,5 | +4,242 % | +5,2 | +24,6 % | +36,9 % | -1,7 | positive, sous la barre |
| 7 jours, AMD (un des trois meilleurs marchés à la sélection) | 109 | +2,994 % | 0,093 % | +2,560 % | +2,2 | +2,745 % | +2,5 | +27,3 % | +32,0 % | +0,7 | positive, sous la barre |
| 10 jours, AMD (un des trois meilleurs marchés à la sélection) | 66 | +4,124 % | 0,094 % | +4,201 % | +2,2 | +2,596 % | +1,5 | +28,9 % | +16,6 % | +0,3 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 7 jours, marchés de la source | 213 | +0,564 % | 0,014 % | +0,429 % | +1,1 | +0,126 % | +0,3 | +5,0 % | +1,9 % | -0,3 | trop peu de trades |
| 7 jours, tous les marchés | 524 | +0,895 % | 0,067 % | +0,790 % | +1,3 | +0,213 % | +0,4 | +7,1 % | +2,0 % | -0,6 | positive, sous la barre |
| 7 jours, matières premières | 70 | +0,885 % | 0,077 % | +1,409 % | +1,9 | -1,042 % | -0,6 | +13,8 % | -7,6 % | -0,4 | trop peu de trades |
| 7 jours, crypto | 44 | +0,479 % | 0,069 % | -1,172 % | -0,8 | +2,373 % | +1,5 | -14,3 % | +61,7 % | -0,5 | trop peu de trades |
| 7 jours, devises | 54 | +0,179 % | 0,061 % | +0,113 % | +0,7 | -0,119 % | -0,5 | +1,0 % | -1,2 % | -0,2 | trop peu de trades |
| 7 jours, indices | 213 | +0,564 % | 0,014 % | +0,429 % | +1,1 | +0,126 % | +0,3 | +5,0 % | +1,9 % | -0,3 | trop peu de trades |
| 7 jours, actions | 143 | +1,791 % | 0,141 % | +1,775 % | +1,3 | +0,536 % | +0,3 | +17,6 % | +3,7 % | -0,4 | trop peu de trades |
| 5 jours, marchés de la source | 306 | +0,342 % | 0,014 % | +0,112 % | +0,3 | +0,206 % | +0,7 | +1,9 % | +4,3 % | -0,4 | positive, sous la barre |
| 5 jours, tous les marchés | 763 | +0,601 % | 0,067 % | +0,691 % | +1,6 | -0,211 % | -0,5 | +9,2 % | -2,6 % | -0,7 | ne tient pas |
| 5 jours, matières premières | 95 | +0,619 % | 0,076 % | +1,006 % | +1,7 | -0,886 % | -0,7 | +13,3 % | -8,2 % | -0,5 | trop peu de trades |
| 5 jours, crypto | 64 | -0,040 % | 0,068 % | -0,176 % | -0,2 | -1,279 % | -0,4 | -3,1 % | -48,6 % | -0,7 | trop peu de trades |
| 5 jours, devises | 78 | +0,038 % | 0,054 % | +0,033 % | +0,3 | -0,266 % | -1,5 | +0,4 % | -3,0 % | -1,3 | trop peu de trades |
| 5 jours, indices | 306 | +0,342 % | 0,014 % | +0,112 % | +0,3 | +0,206 % | +0,7 | +1,9 % | +4,3 % | -0,4 | positive, sous la barre |
| 5 jours, actions | 220 | +1,342 % | 0,140 % | +1,637 % | +1,4 | -0,454 % | -0,4 | +26,1 % | -4,4 % | -0,2 | ne tient pas |
| 10 jours, marchés de la source | 136 | +0,692 % | 0,014 % | +0,567 % | +1,1 | -0,042 % | -0,1 | +4,3 % | -0,4 % | -0,6 | trop peu de trades |
| 10 jours, tous les marchés | 332 | +1,035 % | 0,062 % | +0,764 % | +1,0 | +0,251 % | +0,3 | +4,4 % | +1,4 % | -1,2 | trop peu de trades |
| 10 jours, matières premières | 49 | +1,326 % | 0,079 % | +2,511 % | +2,6 | -2,525 % | -0,7 | +17,4 % | -12,5 % | -0,3 | trop peu de trades |
| 10 jours, crypto | 28 | +0,849 % | 0,061 % | -0,977 % | -0,5 | +2,733 % | +1,0 | -8,0 % | +38,3 % | -0,6 | trop peu de trades |
| 10 jours, devises | 37 | +0,098 % | 0,055 % | -0,061 % | -0,2 | -0,195 % | -0,5 | -0,4 % | -1,4 % | -0,6 | trop peu de trades |
| 10 jours, indices | 136 | +0,692 % | 0,014 % | +0,567 % | +1,1 | -0,042 % | -0,1 | +4,3 % | -0,4 % | -0,6 | trop peu de trades |
| 10 jours, actions | 82 | +1,918 % | 0,136 % | +0,948 % | +0,4 | +2,212 % | +1,2 | +5,7 % | +8,4 % | -0,9 | trop peu de trades |

### Mardi de rebond

Source : Alpha Algo Trading Research, Quantified Strategies (règles payantes) (https://algotr.substack.com/p/turnaround-tuesday-the-one-day-edge). Alpha Algo, contrat S&P 500, 1997-2026 : facteur de profit 1,48. Quantified Strategies : 212 trades, +0,3 % par trade.

Règle codée : lundi qui clôture sous la clôture précédente : achat à la clôture du lundi, vente à la clôture suivante, stop à 2 ATR(14). Rejoué sans stop, avec un filtre IBS (seuils 0,2 et 0,5 : notre hypothèse, la source payante ne les donne pas), et en contrôle sur les quatre autres jours et sur tous les lundis.

Relecture de la source : seule la règle d'Alpha Algo est publique ; elle ne donne ni frais ni nombre de trades.

Bougies journalières du courtier (minuit à minuit UTC) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lundi en baisse, stop à 2 ATR(14), marchés de la source | 1300 | +0,107 % | 0,014 % | +0,116 % | +1,6 | -0,037 % | -0,4 | +2,7 % | -0,7 % | +0,4 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), tous les marchés | 6409 | +0,257 % | 0,102 % | -0,001 % | -0,0 | +0,399 % | +0,9 | -0,0 % | +8,8 % | +0,2 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), matières premières | 1174 | -0,026 % | 0,078 % | -0,142 % | -1,6 | -0,076 % | -0,6 | -3,4 % | -1,9 % | -2,4 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), crypto | 572 | +0,052 % | 0,075 % | -0,073 % | -0,2 | -0,100 % | -0,3 | -1,8 % | -2,5 % | -1,5 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), devises | 876 | -0,014 % | 0,008 % | -0,027 % | -1,1 | -0,038 % | -1,2 | -0,7 % | -0,9 % | -1,6 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), indices | 2165 | +0,073 % | 0,021 % | +0,079 % | +1,2 | -0,080 % | -1,0 | +1,8 % | -1,7 % | -0,1 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), actions | 1622 | +0,926 % | 0,286 % | +0,033 % | +0,2 | +1,560 % | +1,1 | +0,5 % | +31,6 % | +0,7 | positive, sous la barre |
| lundi en baisse, sans stop, marchés de la source | 1300 | +0,113 % | 0,014 % | +0,123 % | +1,7 | -0,035 % | -0,4 | +2,8 % | -0,7 % | +0,5 | ne tient pas |
| lundi en baisse, sans stop, tous les marchés | 6409 | +0,263 % | 0,102 % | +0,008 % | +0,1 | +0,400 % | +0,9 | +0,2 % | +8,8 % | +0,2 | positive, sous la barre |
| lundi en baisse, sans stop, matières premières | 1174 | -0,030 % | 0,078 % | -0,150 % | -1,7 | -0,072 % | -0,6 | -3,6 % | -1,8 % | -2,4 | perd même sans frais |
| lundi en baisse, sans stop, crypto | 572 | +0,083 % | 0,075 % | -0,040 % | -0,1 | -0,081 % | -0,3 | -1,0 % | -2,0 % | -1,3 | perd, mangée par les frais |
| lundi en baisse, sans stop, devises | 876 | -0,014 % | 0,008 % | -0,027 % | -1,1 | -0,036 % | -1,2 | -0,7 % | -0,8 % | -1,6 | perd même sans frais |
| lundi en baisse, sans stop, indices | 2165 | +0,077 % | 0,021 % | +0,084 % | +1,3 | -0,080 % | -1,0 | +2,0 % | -1,7 % | -0,1 | ne tient pas |
| lundi en baisse, sans stop, actions | 1622 | +0,937 % | 0,286 % | +0,056 % | +0,3 | +1,554 % | +1,1 | +0,9 % | +31,5 % | +0,7 | positive, sous la barre |
| lundi en baisse et IBS sous 0,2 (hypothèse), marchés de la source | 417 | +0,225 % | 0,015 % | +0,259 % | +2,5 | +0,026 % | +0,2 | +1,9 % | +0,2 % | +1,7 | positive, sous la barre |
| lundi en baisse et IBS sous 0,2 (hypothèse), tous les marchés | 2258 | +0,186 % | 0,114 % | -0,006 % | -0,1 | +0,162 % | +0,8 | -0,0 % | +1,3 % | -0,6 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), matières premières | 401 | -0,030 % | 0,080 % | -0,183 % | -1,5 | -0,017 % | -0,1 | -1,5 % | -0,2 % | -1,7 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), crypto | 165 | -0,438 % | 0,075 % | -0,862 % | -1,5 | +0,031 % | +0,1 | -6,2 % | +0,2 % | -1,9 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), devises | 307 | -0,059 % | 0,008 % | -0,100 % | -2,5 | -0,018 % | -0,4 | -0,9 % | -0,1 % | -2,4 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), indices | 722 | +0,166 % | 0,022 % | +0,197 % | +2,1 | -0,046 % | -0,4 | +1,5 % | -0,3 % | +1,1 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), actions | 663 | +0,608 % | 0,294 % | +0,139 % | +0,6 | +0,557 % | +1,2 | +0,9 % | +4,4 % | +0,3 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), marchés de la source | 996 | +0,148 % | 0,014 % | +0,151 % | +1,8 | +0,022 % | +0,2 | +2,6 % | +0,3 % | +1,0 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), tous les marchés | 4988 | +0,156 % | 0,102 % | +0,019 % | +0,2 | +0,058 % | +0,4 | +0,3 % | +1,0 % | -1,0 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), matières premières | 904 | -0,011 % | 0,077 % | -0,142 % | -1,4 | -0,027 % | -0,2 | -2,7 % | -0,5 % | -1,9 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), crypto | 448 | +0,098 % | 0,075 % | -0,073 % | -0,2 | +0,030 % | +0,1 | -1,4 % | +0,6 % | -1,1 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), devises | 715 | -0,018 % | 0,008 % | -0,037 % | -1,5 | -0,025 % | -0,8 | -0,8 % | -0,5 % | -1,7 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), indices | 1653 | +0,122 % | 0,021 % | +0,130 % | +1,8 | -0,034 % | -0,4 | +2,3 % | -0,6 % | +0,7 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), actions | 1268 | +0,439 % | 0,287 % | +0,052 % | +0,3 | +0,257 % | +0,8 | +0,6 % | +4,0 % | -0,6 | positive, sous la barre |
| contrôle : tous les lundis, marchés de la source | 3073 | +0,038 % | 0,014 % | -0,000 % | -0,0 | +0,007 % | +0,1 | -0,0 % | +0,3 % | -1,1 | ne tient pas |
| contrôle : tous les lundis, tous les marchés | 14256 | +0,138 % | 0,105 % | -0,032 % | -0,5 | +0,087 % | +0,4 | -1,5 % | +4,4 % | -1,2 | ne tient pas |
| contrôle : tous les lundis, matières premières | 2417 | +0,025 % | 0,079 % | -0,070 % | -1,0 | -0,069 % | -0,8 | -3,5 % | -3,6 % | -2,2 | perd, mangée par les frais |
| contrôle : tous les lundis, crypto | 1205 | +0,072 % | 0,075 % | +0,034 % | +0,2 | -0,258 % | -1,4 | +1,7 % | -13,6 % | -2,0 | ne tient pas |
| contrôle : tous les lundis, devises | 1875 | +0,006 % | 0,008 % | -0,013 % | -0,9 | -0,003 % | -0,2 | -0,7 % | -0,2 % | -1,0 | perd, mangée par les frais |
| contrôle : tous les lundis, indices | 4906 | +0,033 % | 0,020 % | -0,002 % | -0,0 | -0,023 % | -0,4 | -0,1 % | -1,2 % | -1,3 | perd, mangée par les frais |
| contrôle : tous les lundis, actions | 3853 | +0,427 % | 0,287 % | -0,079 % | -0,6 | +0,427 % | +0,7 | -2,9 % | +20,3 % | -0,5 | ne tient pas |
| contrôle : mardi en baisse, marchés de la source | 1504 | +0,127 % | 0,014 % | +0,093 % | +1,3 | +0,089 % | +0,7 | +2,3 % | +2,3 % | +0,7 | positive, sous la barre |
| contrôle : mardi en baisse, tous les marchés | 7154 | +0,220 % | 0,104 % | +0,067 % | +0,9 | +0,140 % | +0,9 | +1,5 % | +3,7 % | -0,2 | positive, sous la barre |
| contrôle : mardi en baisse, matières premières | 1200 | +0,179 % | 0,079 % | +0,086 % | +1,0 | +0,082 % | +0,6 | +2,1 % | +2,1 % | +0,5 | positive, sous la barre |
| contrôle : mardi en baisse, crypto | 607 | +0,538 % | 0,075 % | +0,415 % | +1,2 | +0,378 % | +1,3 | +10,3 % | +10,7 % | +0,6 | positive, sous la barre |
| contrôle : mardi en baisse, devises | 955 | -0,005 % | 0,008 % | -0,012 % | -0,5 | -0,040 % | -1,5 | -0,3 % | -1,0 % | -1,2 | perd même sans frais |
| contrôle : mardi en baisse, indices | 2401 | +0,116 % | 0,020 % | +0,069 % | +1,1 | +0,084 % | +0,7 | +1,7 % | +2,2 % | +0,6 | positive, sous la barre |
| contrôle : mardi en baisse, actions | 1991 | +0,380 % | 0,276 % | -0,019 % | -0,1 | +0,224 % | +0,7 | -0,4 % | +6,0 % | -0,9 | ne tient pas |
| contrôle : mercredi en baisse, marchés de la source | 1401 | +0,045 % | 0,014 % | -0,010 % | -0,1 | +0,045 % | +0,5 | -0,2 % | +1,1 % | -0,5 | ne tient pas |
| contrôle : mercredi en baisse, tous les marchés | 6811 | +0,059 % | 0,106 % | -0,004 % | -0,0 | -0,183 % | -1,5 | -0,1 % | -4,7 % | -2,3 | perd, mangée par les frais |
| contrôle : mercredi en baisse, matières premières | 1175 | +0,098 % | 0,081 % | -0,023 % | -0,3 | +0,050 % | +0,4 | -0,5 % | +1,3 % | -0,7 | ne tient pas |
| contrôle : mercredi en baisse, crypto | 572 | +0,143 % | 0,075 % | +0,288 % | +0,8 | -0,497 % | -1,5 | +6,7 % | -13,1 % | -0,9 | ne tient pas |
| contrôle : mercredi en baisse, devises | 911 | -0,019 % | 0,008 % | -0,021 % | -0,8 | -0,064 % | -2,0 | -0,5 % | -1,7 % | -1,8 | perd même sans frais |
| contrôle : mercredi en baisse, indices | 2228 | +0,046 % | 0,020 % | -0,028 % | -0,3 | +0,063 % | +0,8 | -0,6 % | +1,6 % | -0,5 | ne tient pas |
| contrôle : mercredi en baisse, actions | 1925 | +0,061 % | 0,275 % | -0,046 % | -0,2 | -0,497 % | -1,9 | -0,8 % | -13,0 % | -3,0 | perd, mangée par les frais |
| contrôle : jeudi en baisse, marchés de la source | 1464 | +0,003 % | 0,014 % | -0,002 % | -0,0 | -0,099 % | -0,8 | -0,0 % | -2,5 % | -1,2 | perd, mangée par les frais |
| contrôle : jeudi en baisse, tous les marchés | 7111 | +0,040 % | 0,106 % | -0,087 % | -1,1 | -0,094 % | -0,6 | -2,0 % | -2,4 % | -2,8 | perd, mangée par les frais |
| contrôle : jeudi en baisse, matières premières | 1224 | +0,071 % | 0,082 % | -0,009 % | -0,1 | -0,066 % | -0,4 | -0,2 % | -1,7 % | -1,0 | perd, mangée par les frais |
| contrôle : jeudi en baisse, crypto | 628 | -0,006 % | 0,075 % | -0,058 % | -0,2 | -0,287 % | -1,0 | -1,5 % | -8,6 % | -1,7 | perd même sans frais |
| contrôle : jeudi en baisse, devises | 940 | -0,017 % | 0,008 % | -0,054 % | -2,3 | +0,011 % | +0,4 | -1,4 % | +0,3 % | -1,8 | ne tient pas |
| contrôle : jeudi en baisse, indices | 2342 | +0,002 % | 0,020 % | -0,015 % | -0,2 | -0,098 % | -0,9 | -0,4 % | -2,3 % | -1,3 | perd, mangée par les frais |
| contrôle : jeudi en baisse, actions | 1977 | +0,108 % | 0,280 % | -0,278 % | -1,6 | -0,089 % | -0,3 | -4,9 % | -2,4 % | -2,8 | perd, mangée par les frais |
| contrôle : vendredi en baisse, marchés de la source | 1421 | +0,140 % | 0,014 % | -0,033 % | -0,3 | +0,250 % | +3,2 | -0,8 % | +6,2 % | +0,2 | ne tient pas |
| contrôle : vendredi en baisse, tous les marchés | 6869 | +0,188 % | 0,105 % | -0,086 % | -1,0 | +0,235 % | +2,1 | -1,9 % | +5,7 % | -1,2 | ne tient pas |
| contrôle : vendredi en baisse, matières premières | 1151 | +0,116 % | 0,080 % | -0,113 % | -1,1 | +0,209 % | +1,3 | -2,7 % | +5,0 % | -0,6 | ne tient pas |
| contrôle : vendredi en baisse, crypto | 571 | +0,236 % | 0,075 % | +0,300 % | +1,3 | -0,283 % | -1,5 | +7,1 % | -7,2 % | -0,9 | ne tient pas |
| contrôle : vendredi en baisse, devises | 936 | +0,038 % | 0,008 % | -0,012 % | -0,6 | +0,047 % | +1,6 | -0,3 % | +1,2 % | +0,3 | ne tient pas |
| contrôle : vendredi en baisse, indices | 2263 | +0,117 % | 0,020 % | -0,070 % | -0,7 | +0,229 % | +3,2 | -1,6 % | +5,7 % | -0,1 | ne tient pas |
| contrôle : vendredi en baisse, actions | 1948 | +0,371 % | 0,274 % | -0,251 % | -1,2 | +0,459 % | +1,7 | -4,6 % | +11,3 % | -1,3 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), SMCI (un des trois meilleurs marchés à la sélection) | 135 | +1,792 % | 0,535 % | +1,423 % | +4,1 | +1,001 % | +1,2 | +13,4 % | +15,8 % | +2,4 | pas confirmée |
| lundi en baisse et IBS sous 0,2 (hypothèse), SMCI (un des trois meilleurs marchés à la sélection) | 100 | +2,205 % | 0,536 % | +1,445 % | +4,1 | +2,076 % | +1,5 | +12,3 % | +17,5 % | +2,9 | pas confirmée |
| lundi en baisse, sans stop, SMCI (un des trois meilleurs marchés à la sélection) | 165 | +1,333 % | 0,534 % | +1,010 % | +3,0 | +0,518 % | +0,7 | +11,0 % | +10,6 % | +1,5 | pas confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lundi en baisse, stop à 2 ATR(14), marchés de la source | 290 | +0,029 % | 0,010 % | +0,009 % | +0,1 | -0,027 % | -0,1 | +0,2 % | -0,6 % | -0,6 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), tous les marchés | 1597 | +0,030 % | 0,096 % | -0,100 % | -0,6 | -0,058 % | -0,3 | -2,2 % | -1,3 % | -1,4 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), matières premières | 287 | +0,177 % | 0,092 % | +0,067 % | +0,4 | +0,077 % | +0,2 | +1,6 % | +2,0 % | -0,1 | positive, sous la barre |
| lundi en baisse, stop à 2 ATR(14), crypto | 124 | -0,213 % | 0,102 % | -0,383 % | -0,8 | -0,350 % | -0,5 | -9,1 % | -6,4 % | -1,0 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), devises | 197 | +0,003 % | 0,052 % | -0,065 % | -1,6 | -0,039 % | -0,7 | -1,5 % | -0,9 % | -1,9 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), indices | 499 | +0,035 % | 0,016 % | +0,033 % | +0,4 | -0,081 % | -0,5 | +0,7 % | -1,8 % | -0,6 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), actions | 490 | +0,012 % | 0,195 % | -0,261 % | -0,7 | -0,069 % | -0,1 | -5,7 % | -1,4 % | -1,3 | perd, mangée par les frais |
| lundi en baisse, sans stop, marchés de la source | 290 | +0,033 % | 0,010 % | +0,009 % | +0,1 | -0,016 % | -0,1 | +0,2 % | -0,4 % | -0,6 | ne tient pas |
| lundi en baisse, sans stop, tous les marchés | 1597 | +0,030 % | 0,096 % | -0,098 % | -0,6 | -0,066 % | -0,3 | -2,2 % | -1,4 % | -1,4 | perd, mangée par les frais |
| lundi en baisse, sans stop, matières premières | 287 | +0,177 % | 0,092 % | +0,067 % | +0,4 | +0,077 % | +0,2 | +1,6 % | +2,0 % | -0,1 | positive, sous la barre |
| lundi en baisse, sans stop, crypto | 124 | -0,153 % | 0,102 % | -0,312 % | -0,6 | -0,333 % | -0,5 | -7,4 % | -6,0 % | -0,9 | perd même sans frais |
| lundi en baisse, sans stop, devises | 197 | +0,005 % | 0,052 % | -0,065 % | -1,6 | -0,032 % | -0,6 | -1,5 % | -0,7 % | -1,9 | perd, mangée par les frais |
| lundi en baisse, sans stop, indices | 499 | +0,031 % | 0,016 % | +0,035 % | +0,4 | -0,096 % | -0,5 | +0,8 % | -2,2 % | -0,6 | ne tient pas |
| lundi en baisse, sans stop, actions | 490 | -0,001 % | 0,195 % | -0,273 % | -0,7 | -0,086 % | -0,2 | -6,0 % | -1,7 % | -1,3 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), marchés de la source | 82 | -0,085 % | 0,010 % | -0,185 % | -1,4 | -0,011 % | -0,0 | -1,0 % | -0,1 % | -1,3 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), tous les marchés | 532 | +0,024 % | 0,103 % | -0,240 % | -1,0 | +0,150 % | +0,6 | -1,7 % | +1,2 % | -1,1 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), matières premières | 90 | -0,045 % | 0,101 % | -0,316 % | -1,1 | +0,147 % | +0,4 | -2,5 % | +1,4 % | -1,1 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), crypto | 37 | -0,226 % | 0,099 % | -0,339 % | -0,3 | -0,466 % | -0,4 | -2,0 % | -3,9 % | -0,5 | trop peu de trades |
| lundi en baisse et IBS sous 0,2 (hypothèse), devises | 74 | +0,048 % | 0,055 % | -0,020 % | -0,3 | -0,008 % | -0,1 | -0,2 % | -0,1 % | -0,4 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), indices | 154 | -0,107 % | 0,016 % | -0,169 % | -1,3 | -0,103 % | -0,4 | -1,1 % | -0,8 % | -1,5 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), actions | 177 | +0,215 % | 0,202 % | -0,330 % | -0,6 | +0,588 % | +1,1 | -2,5 % | +5,1 % | -0,5 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), marchés de la source | 203 | +0,000 % | 0,010 % | -0,058 % | -0,4 | +0,017 % | +0,1 | -0,8 % | +0,3 % | -0,7 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), tous les marchés | 1164 | +0,026 % | 0,097 % | -0,169 % | -0,9 | +0,063 % | +0,2 | -2,7 % | +1,0 % | -1,2 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), matières premières | 217 | +0,171 % | 0,093 % | +0,023 % | +0,1 | +0,142 % | +0,4 | +0,4 % | +3,0 % | -0,2 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), crypto | 103 | +0,025 % | 0,102 % | -0,178 % | -0,3 | -0,021 % | -0,0 | -3,5 % | -0,3 % | -0,4 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), devises | 156 | -0,010 % | 0,051 % | -0,077 % | -1,8 | -0,051 % | -0,8 | -1,4 % | -0,9 % | -2,2 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), indices | 340 | -0,020 % | 0,016 % | -0,025 % | -0,2 | -0,124 % | -0,6 | -0,4 % | -2,0 % | -1,0 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), actions | 348 | -0,003 % | 0,198 % | -0,467 % | -1,0 | +0,264 % | +0,4 | -6,9 % | +4,3 % | -1,1 | ne tient pas |
| contrôle : tous les lundis, marchés de la source | 760 | +0,000 % | 0,010 % | -0,043 % | -0,6 | -0,008 % | -0,1 | -2,3 % | -0,4 % | -1,5 | perd, mangée par les frais |
| contrôle : tous les lundis, tous les marchés | 3711 | -0,045 % | 0,090 % | -0,144 % | -1,2 | -0,190 % | -1,1 | -7,3 % | -9,7 % | -2,6 | perd même sans frais |
| contrôle : tous les lundis, matières premières | 612 | +0,087 % | 0,091 % | -0,042 % | -0,3 | +0,027 % | +0,1 | -2,2 % | +1,4 % | -1,0 | ne tient pas |
| contrôle : tous les lundis, crypto | 308 | -0,390 % | 0,104 % | -0,478 % | -1,7 | -0,726 % | -2,1 | -25,2 % | -38,7 % | -2,6 | perd même sans frais |
| contrôle : tous les lundis, devises | 459 | +0,015 % | 0,052 % | -0,055 % | -2,6 | -0,024 % | -0,9 | -2,9 % | -1,3 % | -3,1 | perd, mangée par les frais |
| contrôle : tous les lundis, indices | 1213 | -0,011 % | 0,015 % | -0,057 % | -0,9 | -0,031 % | -0,3 | -3,0 % | -1,6 % | -1,8 | perd même sans frais |
| contrôle : tous les lundis, actions | 1119 | -0,085 % | 0,184 % | -0,238 % | -0,8 | -0,406 % | -1,0 | -11,6 % | -19,8 % | -2,0 | perd même sans frais |
| contrôle : mardi en baisse, marchés de la source | 375 | +0,155 % | 0,010 % | +0,161 % | +0,9 | +0,039 % | +0,2 | +4,2 % | +1,1 % | +0,5 | positive, sous la barre |
| contrôle : mardi en baisse, tous les marchés | 1919 | +0,221 % | 0,096 % | +0,256 % | +1,1 | -0,227 % | -0,9 | +6,8 % | -6,1 % | +0,1 | ne tient pas |
| contrôle : mardi en baisse, matières premières | 288 | +0,397 % | 0,090 % | +0,344 % | +2,0 | +0,181 % | +0,5 | +8,7 % | +4,6 % | +1,3 | positive, sous la barre |
| contrôle : mardi en baisse, crypto | 172 | +0,450 % | 0,102 % | +0,674 % | +1,6 | -0,479 % | -0,9 | +19,7 % | -15,1 % | +0,8 | ne tient pas |
| contrôle : mardi en baisse, devises | 222 | -0,001 % | 0,046 % | -0,030 % | -0,7 | -0,110 % | -2,0 | -0,8 % | -2,7 % | -1,8 | perd même sans frais |
| contrôle : mardi en baisse, indices | 591 | +0,167 % | 0,015 % | +0,147 % | +1,2 | +0,095 % | +0,6 | +3,8 % | +2,6 % | +0,8 | positive, sous la barre |
| contrôle : mardi en baisse, actions | 646 | +0,206 % | 0,189 % | +0,312 % | +0,6 | -0,656 % | -1,3 | +8,6 % | -19,7 % | -0,5 | ne tient pas |
| contrôle : mercredi en baisse, marchés de la source | 342 | +0,145 % | 0,011 % | +0,143 % | +1,4 | +0,052 % | +0,3 | +3,2 % | +1,3 % | +0,6 | positive, sous la barre |
| contrôle : mercredi en baisse, tous les marchés | 1790 | +0,052 % | 0,099 % | -0,017 % | -0,1 | -0,177 % | -0,6 | -0,4 % | -4,7 % | -1,1 | perd, mangée par les frais |
| contrôle : mercredi en baisse, matières premières | 280 | +0,262 % | 0,092 % | +0,129 % | +0,8 | +0,213 % | +0,7 | +3,2 % | +5,0 % | +0,5 | positive, sous la barre |
| contrôle : mercredi en baisse, crypto | 151 | -0,379 % | 0,115 % | -0,268 % | -0,7 | -1,213 % | -1,8 | -7,1 % | -31,0 % | -1,8 | perd même sans frais |
| contrôle : mercredi en baisse, devises | 220 | -0,038 % | 0,046 % | -0,086 % | -1,9 | -0,101 % | -1,5 | -2,1 % | -2,9 % | -2,6 | perd même sans frais |
| contrôle : mercredi en baisse, indices | 554 | +0,168 % | 0,016 % | +0,175 % | +1,7 | +0,041 % | +0,3 | +4,0 % | +1,1 % | +0,9 | positive, sous la barre |
| contrôle : mercredi en baisse, actions | 585 | -0,013 % | 0,198 % | -0,181 % | -0,5 | -0,339 % | -0,6 | -4,4 % | -9,3 % | -1,3 | perd même sans frais |
| contrôle : jeudi en baisse, marchés de la source | 348 | -0,139 % | 0,010 % | -0,163 % | -0,8 | -0,191 % | -0,8 | -3,8 % | -5,1 % | -1,5 | perd même sans frais |
| contrôle : jeudi en baisse, tous les marchés | 1869 | -0,044 % | 0,100 % | -0,096 % | -0,5 | -0,305 % | -0,8 | -2,4 % | -8,8 % | -1,4 | perd même sans frais |
| contrôle : jeudi en baisse, matières premières | 281 | -0,108 % | 0,097 % | -0,198 % | -1,1 | -0,262 % | -0,5 | -4,6 % | -7,2 % | -1,4 | perd même sans frais |
| contrôle : jeudi en baisse, crypto | 176 | -0,280 % | 0,097 % | -0,199 % | -0,5 | -0,905 % | -1,2 | -5,9 % | -30,1 % | -1,2 | perd même sans frais |
| contrôle : jeudi en baisse, devises | 232 | +0,039 % | 0,054 % | -0,006 % | -0,2 | -0,056 % | -1,1 | -0,2 % | -1,6 % | -1,0 | perd, mangée par les frais |
| contrôle : jeudi en baisse, indices | 540 | -0,149 % | 0,014 % | -0,229 % | -1,3 | -0,115 % | -0,6 | -5,0 % | -3,2 % | -1,8 | perd même sans frais |
| contrôle : jeudi en baisse, actions | 640 | +0,108 % | 0,192 % | +0,049 % | +0,1 | -0,425 % | -0,6 | +1,3 % | -12,6 % | -0,8 | ne tient pas |
| contrôle : vendredi en baisse, marchés de la source | 345 | +0,287 % | 0,011 % | +0,159 % | +1,2 | +0,309 % | +1,5 | +3,7 % | +7,9 % | +1,4 | positive, sous la barre |
| contrôle : vendredi en baisse, tous les marchés | 1835 | +0,351 % | 0,096 % | +0,231 % | +1,4 | +0,130 % | +0,4 | +5,8 % | +3,4 % | +0,8 | positive, sous la barre |
| contrôle : vendredi en baisse, matières premières | 290 | +0,334 % | 0,093 % | +0,385 % | +1,9 | -0,222 % | -0,5 | +9,8 % | -5,4 % | +0,5 | ne tient pas |
| contrôle : vendredi en baisse, crypto | 157 | -0,172 % | 0,101 % | -0,163 % | -0,6 | -0,621 % | -1,2 | -4,1 % | -20,4 % | -1,4 | perd même sans frais |
| contrôle : vendredi en baisse, devises | 233 | +0,086 % | 0,061 % | -0,003 % | -0,1 | +0,008 % | +0,1 | -0,1 % | +0,2 % | -0,2 | ne tient pas |
| contrôle : vendredi en baisse, indices | 578 | +0,242 % | 0,016 % | +0,127 % | +1,1 | +0,228 % | +1,4 | +3,2 % | +5,8 % | +1,2 | positive, sous la barre |
| contrôle : vendredi en baisse, actions | 577 | +0,719 % | 0,191 % | +0,457 % | +1,1 | +0,469 % | +0,7 | +11,0 % | +12,5 % | +0,8 | positive, sous la barre |
| contrôle : mercredi en baisse, GOLD (un des trois meilleurs marchés à la sélection) | 68 | +0,361 % | 0,016 % | +0,462 % | +3,2 | +0,012 % | +0,0 | +11,1 % | +0,3 % | +1,6 | pas confirmée |
| lundi en baisse et IBS sous 0,5 (hypothèse), GOLD (un des trois meilleurs marchés à la sélection) | 54 | +0,156 % | 0,017 % | +0,249 % | +2,7 | -0,106 % | -0,4 | +4,4 % | -2,5 % | +0,4 | ne tient pas |
| contrôle : mardi en baisse, SILVER (un des trois meilleurs marchés à la sélection) | 70 | +0,634 % | 0,119 % | +0,584 % | +2,6 | +0,325 % | +0,4 | +14,2 % | +9,1 % | +1,3 | positive, sous la barre |

### Mardi de rebond, version actions

Source : StrategyQuant (Ellie Souckova) (https://strategyquant.com/blog/tuesday-reversal-strategy-tested-on-nasdaq-100-and-sp-500-stocks/). Actions du Nasdaq 100, 20 ans, 0,1 % de frais : environ 5 900 trades, 66 % de gagnants, facteur de profit 1,35.

Règle codée : lundi qui clôture à moins de 99 % de son ouverture, au-dessus de la moyenne 200 jours de la veille : achat à l'ouverture suivante ; sortie quand la clôture dépasse celle d'il y a deux jours, ou après 10 jours. Sans stop.

Relecture de la source : règle lue dans l'article.

Bougies journalières du courtier (minuit à minuit UTC) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de l'article, marchés de la source | 611 | +0,843 % | 0,298 % | +0,292 % | +0,9 | +0,664 % | +1,5 | +1,6 % | +6,3 % | -1,0 | positive, sous la barre |
| réglages de l'article, tous les marchés | 1278 | +0,515 % | 0,175 % | +0,112 % | +0,4 | +0,453 % | +1,5 | +0,5 % | +2,5 % | -1,4 | positive, sous la barre |
| réglages de l'article, matières premières | 238 | +0,313 % | 0,094 % | +0,026 % | +0,1 | +0,395 % | +1,0 | +0,1 % | +2,4 % | +0,1 | positive, sous la barre |
| réglages de l'article, crypto | 201 | +0,015 % | 0,075 % | -0,526 % | -0,6 | +0,301 % | +0,6 | -5,6 % | +2,8 % | -1,6 | ne tient pas |
| réglages de l'article, devises | 7 | -0,217 % | 0,008 % | -0,057 % | -0,1 | -0,759 % | n. d. | -0,0 % | -0,4 % | -0,7 | trop peu de trades |
| réglages de l'article, indices | 221 | +0,305 % | 0,019 % | +0,386 % | +1,0 | -0,132 % | -0,4 | +1,0 % | -0,3 % | +0,3 | ne tient pas |
| réglages de l'article, actions | 611 | +0,843 % | 0,298 % | +0,292 % | +0,9 | +0,664 % | +1,5 | +1,6 % | +6,3 % | -1,0 | positive, sous la barre |
| réglages de l'article, NVDA (un des trois meilleurs marchés à la sélection) | 88 | +1,705 % | 0,091 % | +1,416 % | +2,6 | +1,766 % | +2,9 | +12,2 % | +16,2 % | +0,4 | positive, sous la barre |
| réglages de l'article, OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 69 | +0,650 % | 0,047 % | +0,838 % | +1,6 | -0,090 % | -0,1 | +6,6 % | -0,6 % | +1,0 | ne tient pas |
| réglages de l'article, SMCI (un des trois meilleurs marchés à la sélection) | 74 | +1,359 % | 0,536 % | +0,817 % | +1,5 | +0,679 % | +0,5 | +4,8 % | +6,3 % | +0,2 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de l'article, marchés de la source | 134 | +1,022 % | 0,169 % | +0,590 % | +0,8 | +1,215 % | +1,4 | +5,6 % | +7,8 % | +0,3 | positive, sous la barre |
| réglages de l'article, tous les marchés | 265 | +0,848 % | 0,117 % | +0,507 % | +1,2 | +0,998 % | +1,6 | +2,6 % | +4,1 % | +0,6 | positive, sous la barre |
| réglages de l'article, matières premières | 70 | +0,848 % | 0,086 % | +0,400 % | +0,6 | +1,175 % | +1,4 | +3,4 % | +10,1 % | +0,7 | trop peu de trades |
| réglages de l'article, crypto | 32 | +0,955 % | 0,064 % | +1,013 % | +1,2 | -0,824 % | -1,1 | +10,7 % | -8,2 % | +0,8 | trop peu de trades |
| réglages de l'article, devises | 2 | -0,754 % | 0,039 % | -0,095 % | n. d. | -1,581 % | n. d. | -0,2 % | -3,2 % | n. d. | trop peu de trades |
| réglages de l'article, indices | 27 | -0,017 % | 0,015 % | -0,291 % | -0,7 | +0,512 % | +0,4 | -0,6 % | +0,6 % | -0,5 | trop peu de trades |
| réglages de l'article, actions | 134 | +1,022 % | 0,169 % | +0,590 % | +0,8 | +1,215 % | +1,4 | +5,6 % | +7,8 % | +0,3 | positive, sous la barre |

### Variantes RSI de Connors

Source : Larry Connors et Cesar Alvarez, repris par Autochartist, WH SelfInvest, TuringTrader (https://trader.autochartist.com/?p=66427). RSI cumulé, S&P 500 1993-2007 : 50 trades, 88 % de gagnants, +1,26 % par trade. RSI-25, 2009-2017 : 62 trades, 97 % de gagnants, +1,32 %. Tous sans frais, chiffres du vendeur.

Règle codée : toujours au-dessus de la moyenne 200 jours, à la clôture, sans stop. RSI cumulé : RSI(2) du jour plus celui de la veille sous 35 (ou 50), sortie au RSI(2) au-dessus de 65. R3 : RSI(2) en baisse trois jours de suite, parti de sous 60, arrivé sous 10, sortie au-dessus de 70. RSI-25 : RSI(4) sous 25, une moitié ; l'autre moitié s'il passe sous 20 ; sortie au-dessus de 55. TPS : RSI(2) sous 25 deux jours de suite, 10 % de la position, puis 20, 30 et 40 % à chaque clôture sous le dernier prix d'achat ; sortie au RSI(2) au-dessus de 70. Trois jours : sous la moyenne 5 jours après trois bougies au haut et au bas plus bas que la veille, sortie au-dessus de la moyenne 5 jours. À compter comme une seule idée avec le RSI(2).

Relecture de la source : règles confirmées ; R3 sur 11 à 17 trades seulement, TPS et Trois jours sans chiffres lisibles.

Bougies journalières du courtier (minuit à minuit UTC) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI cumulé sous 35, marchés de la source | 674 | +0,244 % | 0,019 % | +0,067 % | +0,4 | +0,130 % | +0,9 | +0,4 % | +1,2 % | -0,6 | positive, sous la barre |
| RSI cumulé sous 35, tous les marchés | 1845 | +0,529 % | 0,109 % | +0,327 % | +1,6 | +0,216 % | +1,0 | +1,9 % | +1,8 % | -1,8 | positive, sous la barre |
| RSI cumulé sous 35, matières premières | 260 | +0,106 % | 0,074 % | +0,028 % | +0,1 | -0,242 % | -0,5 | +0,2 % | -1,6 % | -1,1 | ne tient pas |
| RSI cumulé sous 35, crypto | 198 | +1,587 % | 0,075 % | +1,095 % | +1,1 | +1,490 % | +3,3 | +10,8 % | +15,4 % | +0,3 | positive, sous la barre |
| RSI cumulé sous 35, devises | 182 | +0,010 % | 0,008 % | -0,076 % | -0,7 | -0,029 % | -0,2 | -0,4 % | -0,2 % | -0,8 | perd, mangée par les frais |
| RSI cumulé sous 35, indices | 674 | +0,244 % | 0,019 % | +0,067 % | +0,4 | +0,130 % | +0,9 | +0,4 % | +1,2 % | -0,6 | positive, sous la barre |
| RSI cumulé sous 35, actions | 531 | +0,881 % | 0,287 % | +0,647 % | +1,4 | +0,192 % | +0,3 | +3,2 % | +1,5 % | -1,9 | positive, sous la barre |
| RSI cumulé sous 50, marchés de la source | 946 | +0,245 % | 0,019 % | +0,074 % | +0,4 | +0,135 % | +1,0 | +0,7 % | +1,8 % | -0,6 | positive, sous la barre |
| RSI cumulé sous 50, tous les marchés | 2554 | +0,530 % | 0,106 % | +0,294 % | +1,7 | +0,275 % | +1,4 | +2,4 % | +3,1 % | -2,0 | positive, sous la barre |
| RSI cumulé sous 50, matières premières | 359 | +0,223 % | 0,074 % | +0,113 % | +0,4 | -0,070 % | -0,2 | +1,0 % | -0,6 % | -0,8 | ne tient pas |
| RSI cumulé sous 50, crypto | 272 | +1,146 % | 0,075 % | +0,812 % | +1,0 | +0,792 % | +2,0 | +10,9 % | +11,5 % | -0,4 | positive, sous la barre |
| RSI cumulé sous 50, devises | 265 | -0,019 % | 0,008 % | -0,145 % | -1,3 | +0,005 % | +0,0 | -1,0 % | +0,1 % | -1,2 | ne tient pas |
| RSI cumulé sous 50, indices | 946 | +0,245 % | 0,019 % | +0,074 % | +0,4 | +0,135 % | +1,0 | +0,7 % | +1,8 % | -0,6 | positive, sous la barre |
| RSI cumulé sous 50, actions | 712 | +1,033 % | 0,287 % | +0,665 % | +1,6 | +0,511 % | +0,9 | +4,4 % | +5,5 % | -1,9 | positive, sous la barre |
| R3, marchés de la source | 270 | +0,176 % | 0,019 % | -0,319 % | -0,7 | +0,378 % | +1,4 | -0,8 % | +1,6 % | -0,7 | ne tient pas |
| R3, tous les marchés | 786 | +1,047 % | 0,110 % | +0,899 % | +2,8 | +0,638 % | +2,0 | +2,1 % | +2,5 % | +0,4 | positive, sous la barre |
| R3, matières premières | 116 | +0,246 % | 0,078 % | +0,169 % | +0,3 | -0,138 % | -0,2 | +0,4 % | -0,4 % | -0,6 | ne tient pas |
| R3, crypto | 84 | +3,021 % | 0,076 % | +2,926 % | +1,8 | +2,204 % | +3,2 | +12,8 % | +9,5 % | +1,2 | positive, sous la barre |
| R3, devises | 90 | +0,117 % | 0,008 % | +0,187 % | +1,3 | -0,116 % | -0,6 | +0,5 % | -0,5 % | +0,3 | ne tient pas |
| R3, indices | 270 | +0,176 % | 0,019 % | -0,319 % | -0,7 | +0,378 % | +1,4 | -0,8 % | +1,6 % | -0,7 | ne tient pas |
| R3, actions | 226 | +2,135 % | 0,290 % | +2,397 % | +3,5 | +1,060 % | +1,3 | +4,7 % | +4,3 % | +0,4 | pas confirmée |
| RSI-25, achat en deux fois, marchés de la source | 832 | +0,159 % | 0,010 % | -0,067 % | -0,2 | +0,204 % | +1,7 | -0,6 % | +2,4 % | -0,4 | ne tient pas |
| RSI-25, achat en deux fois, tous les marchés | 2160 | +0,485 % | 0,054 % | +0,231 % | +1,1 | +0,446 % | +3,0 | +1,6 % | +4,3 % | -0,7 | positive, sous la barre |
| RSI-25, achat en deux fois, matières premières | 305 | +0,193 % | 0,037 % | +0,033 % | +0,1 | +0,148 % | +0,5 | +0,2 % | +1,1 % | -0,6 | positive, sous la barre |
| RSI-25, achat en deux fois, crypto | 220 | +1,525 % | 0,038 % | +1,334 % | +2,4 | +1,178 % | +4,6 | +14,3 % | +13,9 % | +1,0 | positive, sous la barre |
| RSI-25, achat en deux fois, devises | 219 | +0,029 % | 0,004 % | +0,036 % | +0,4 | -0,088 % | -0,9 | +0,2 % | -0,8 % | -0,5 | ne tient pas |
| RSI-25, achat en deux fois, indices | 832 | +0,159 % | 0,010 % | -0,067 % | -0,2 | +0,204 % | +1,7 | -0,6 % | +2,4 % | -0,4 | ne tient pas |
| RSI-25, achat en deux fois, actions | 584 | +0,880 % | 0,149 % | +0,412 % | +1,4 | +0,841 % | +2,0 | +2,2 % | +7,5 % | -1,2 | positive, sous la barre |
| TPS, achat en quatre fois, marchés de la source | 1616 | +0,085 % | 0,004 % | +0,013 % | +0,2 | +0,102 % | +2,7 | +0,2 % | +2,4 % | +0,3 | positive, sous la barre |
| TPS, achat en quatre fois, tous les marchés | 4601 | +0,219 % | 0,022 % | +0,175 % | +3,9 | +0,157 % | +3,0 | +2,5 % | +3,3 % | +1,0 | confirmée, portée par le marché |
| TPS, achat en quatre fois, matières premières | 690 | +0,104 % | 0,016 % | +0,070 % | +0,7 | +0,054 % | +0,7 | +1,1 % | +1,0 % | +0,1 | positive, sous la barre |
| TPS, achat en quatre fois, crypto | 485 | +0,598 % | 0,014 % | +0,603 % | +2,9 | +0,425 % | +5,9 | +14,1 % | +11,3 % | +2,3 | positive, sous la barre |
| TPS, achat en quatre fois, devises | 506 | +0,016 % | 0,002 % | +0,009 % | +0,3 | -0,009 % | -0,3 | +0,1 % | -0,2 % | -0,1 | ne tient pas |
| TPS, achat en quatre fois, indices | 1616 | +0,085 % | 0,004 % | +0,013 % | +0,2 | +0,102 % | +2,7 | +0,2 % | +2,4 % | +0,3 | positive, sous la barre |
| TPS, achat en quatre fois, actions | 1304 | +0,384 % | 0,057 % | +0,345 % | +3,5 | +0,237 % | +1,6 | +4,0 % | +4,8 % | +0,0 | pas confirmée |
| Trois jours de plus bas, marchés de la source | 406 | +0,279 % | 0,018 % | +0,138 % | +0,8 | +0,177 % | +1,3 | +0,5 % | +1,1 % | +0,1 | positive, sous la barre |
| Trois jours de plus bas, tous les marchés | 1209 | +0,677 % | 0,107 % | +0,495 % | +2,5 | +0,430 % | +1,9 | +1,8 % | +2,5 % | +0,0 | positive, sous la barre |
| Trois jours de plus bas, matières premières | 191 | -0,060 % | 0,083 % | -0,031 % | -0,1 | -0,549 % | -1,0 | -0,1 % | -2,6 % | -1,4 | perd même sans frais |
| Trois jours de plus bas, crypto | 110 | +2,672 % | 0,076 % | +2,718 % | +2,3 | +1,849 % | +2,8 | +15,7 % | +9,6 % | +2,0 | positive, sous la barre |
| Trois jours de plus bas, devises | 134 | -0,101 % | 0,008 % | -0,209 % | -1,4 | -0,082 % | -0,7 | -0,7 % | -0,5 % | -1,6 | perd même sans frais |
| Trois jours de plus bas, indices | 406 | +0,279 % | 0,018 % | +0,138 % | +0,8 | +0,177 % | +1,3 | +0,5 % | +1,1 % | +0,1 | positive, sous la barre |
| Trois jours de plus bas, actions | 368 | +1,186 % | 0,264 % | +0,706 % | +1,5 | +0,893 % | +1,7 | +2,0 % | +6,0 % | -0,5 | positive, sous la barre |
| TPS, achat en quatre fois, SHOP (un des trois meilleurs marchés à la sélection) | 214 | +0,309 % | 0,130 % | +0,466 % | +4,3 | -0,398 % | -1,4 | +11,2 % | -8,5 % | -0,4 | pas confirmée |
| TPS, achat en quatre fois, AMD (un des trois meilleurs marchés à la sélection) | 228 | +0,752 % | 0,018 % | +0,790 % | +4,0 | +0,560 % | +3,1 | +18,7 % | +12,3 % | +3,3 | confirmée |
| TPS, achat en quatre fois, BTCUSD (un des trois meilleurs marchés à la sélection) | 251 | +0,533 % | 0,013 % | +0,561 % | +3,1 | +0,354 % | +3,5 | +13,0 % | +10,4 % | +2,8 | confirmée |
| RSI-25, achat en deux fois, crypto, marché agité (adaptation retenue) | 101 | +2,423 % | 0,038 % | +2,381 % | +3,9 | +1,621 % | +4,4 | +14,7 % | +8,7 % | +2,5 | gagne aussi au contrôle, trop court pour compter |
| TPS, achat en quatre fois, tous les marchés, tendance haussière (adaptation retenue) | 4449 | +0,210 % | 0,021 % | +0,175 % | +4,1 | +0,139 % | +2,7 | +2,4 % | +2,8 % | +0,9 | confirmée, portée par le marché |
| TPS, achat en quatre fois, tous les marchés, marché agité (adaptation retenue) | 1893 | +0,322 % | 0,024 % | +0,236 % | +3,1 | +0,306 % | +4,5 | +1,4 % | +2,5 % | +2,3 | confirmée |
| TPS, achat en quatre fois, crypto, marché agité (adaptation retenue) | 237 | +0,870 % | 0,015 % | +0,902 % | +3,9 | +0,583 % | +7,8 | +12,2 % | +8,0 % | +3,5 | confirmée |
| TPS, achat en quatre fois, actions, tendance haussière (adaptation retenue) | 1270 | +0,356 % | 0,056 % | +0,319 % | +3,4 | +0,211 % | +1,4 | +3,6 % | +4,2 % | -0,1 | pas confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI cumulé sous 35, marchés de la source | 169 | +0,280 % | 0,013 % | -0,136 % | -0,3 | +0,457 % | +2,4 | -1,3 % | +5,2 % | -0,2 | ne tient pas |
| RSI cumulé sous 35, tous les marchés | 411 | +0,681 % | 0,067 % | +0,535 % | +1,1 | +0,374 % | +0,8 | +3,9 % | +2,6 % | +0,1 | positive, sous la barre |
| RSI cumulé sous 35, matières premières | 48 | +0,344 % | 0,084 % | +0,912 % | +1,5 | -1,378 % | -0,8 | +6,2 % | -6,8 % | -0,6 | trop peu de trades |
| RSI cumulé sous 35, crypto | 41 | +2,435 % | 0,063 % | +2,223 % | +3,2 | +1,853 % | +2,4 | +28,5 % | +33,4 % | +3,3 | trop peu de trades |
| RSI cumulé sous 35, devises | 37 | +0,026 % | 0,056 % | -0,108 % | -0,7 | -0,051 % | -0,3 | -0,7 % | -0,3 % | -1,0 | trop peu de trades |
| RSI cumulé sous 35, indices | 169 | +0,280 % | 0,013 % | -0,136 % | -0,3 | +0,457 % | +2,4 | -1,3 % | +5,2 % | -0,2 | ne tient pas |
| RSI cumulé sous 35, actions | 116 | +0,995 % | 0,144 % | +0,687 % | +0,5 | +0,719 % | +0,5 | +5,5 % | +4,1 % | -0,2 | trop peu de trades |
| RSI cumulé sous 50, marchés de la source | 233 | +0,348 % | 0,014 % | +0,065 % | +0,2 | +0,376 % | +1,8 | +0,9 % | +5,9 % | +0,1 | positive, sous la barre |
| RSI cumulé sous 50, tous les marchés | 574 | +0,623 % | 0,067 % | +0,452 % | +1,1 | +0,364 % | +1,1 | +4,5 % | +3,6 % | -0,0 | positive, sous la barre |
| RSI cumulé sous 50, matières premières | 68 | +0,496 % | 0,080 % | +0,662 % | +1,0 | -0,308 % | -0,3 | +5,8 % | -2,4 % | -0,4 | trop peu de trades |
| RSI cumulé sous 50, crypto | 55 | +1,352 % | 0,067 % | +1,124 % | +1,6 | +0,679 % | +0,3 | +18,6 % | +17,6 % | +1,1 | positive, sous la barre |
| RSI cumulé sous 50, devises | 55 | +0,087 % | 0,051 % | +0,037 % | +0,3 | -0,116 % | -0,9 | +0,4 % | -1,1 % | -0,4 | trop peu de trades |
| RSI cumulé sous 50, indices | 233 | +0,348 % | 0,014 % | +0,065 % | +0,2 | +0,376 % | +1,8 | +0,9 % | +5,9 % | +0,1 | positive, sous la barre |
| RSI cumulé sous 50, actions | 163 | +1,003 % | 0,141 % | +0,702 % | +0,6 | +0,738 % | +0,7 | +7,8 % | +6,0 % | -0,2 | trop peu de trades |
| R3, marchés de la source | 77 | +0,444 % | 0,014 % | -0,020 % | -0,0 | +0,628 % | +2,2 | -0,1 % | +3,1 % | +0,1 | trop peu de trades |
| R3, tous les marchés | 202 | +1,436 % | 0,074 % | +1,247 % | +2,1 | +1,149 % | +2,3 | +4,5 % | +3,8 % | +1,6 | positive, sous la barre |
| R3, matières premières | 25 | +1,853 % | 0,092 % | +2,292 % | +3,6 | +0,694 % | +0,6 | +7,3 % | +2,5 % | +1,9 | trop peu de trades |
| R3, crypto | 15 | +2,176 % | 0,059 % | +1,958 % | +1,6 | +1,344 % | n. d. | +9,8 % | +8,1 % | +1,5 | trop peu de trades |
| R3, devises | 17 | +0,046 % | 0,052 % | -0,174 % | -0,8 | +0,260 % | n. d. | -0,7 % | +1,4 % | -0,5 | trop peu de trades |
| R3, indices | 77 | +0,444 % | 0,014 % | -0,020 % | -0,0 | +0,628 % | +2,2 | -0,1 % | +3,1 % | +0,1 | trop peu de trades |
| R3, actions | 68 | +2,590 % | 0,144 % | +2,280 % | +1,6 | +2,321 % | +1,5 | +11,0 % | +7,7 % | +1,1 | trop peu de trades |
| RSI-25, achat en deux fois, marchés de la source | 202 | +0,226 % | 0,007 % | +0,051 % | +0,2 | +0,175 % | +0,8 | +0,5 % | +2,6 % | -0,2 | trop peu de trades |
| RSI-25, achat en deux fois, tous les marchés | 500 | +0,548 % | 0,032 % | +0,524 % | +1,8 | +0,241 % | +0,7 | +4,4 % | +2,1 % | +0,4 | positive, sous la barre |
| RSI-25, achat en deux fois, matières premières | 64 | +0,595 % | 0,040 % | +0,964 % | +3,6 | -0,256 % | -0,3 | +8,0 % | -1,9 % | +0,5 | trop peu de trades |
| RSI-25, achat en deux fois, crypto | 47 | +1,358 % | 0,031 % | +1,277 % | +3,7 | +0,484 % | +0,5 | +19,5 % | +7,8 % | +3,1 | trop peu de trades |
| RSI-25, achat en deux fois, devises | 53 | +0,095 % | 0,027 % | +0,000 % | +0,0 | +0,070 % | +0,6 | +0,0 % | +0,7 % | +0,2 | trop peu de trades |
| RSI-25, achat en deux fois, indices | 202 | +0,226 % | 0,007 % | +0,051 % | +0,2 | +0,175 % | +0,8 | +0,5 % | +2,6 % | -0,2 | trop peu de trades |
| RSI-25, achat en deux fois, actions | 134 | +0,907 % | 0,067 % | +0,753 % | +0,9 | +0,662 % | +0,6 | +6,7 % | +4,8 % | -0,1 | trop peu de trades |
| TPS, achat en quatre fois, marchés de la source | 394 | +0,100 % | 0,003 % | +0,013 % | +0,2 | +0,138 % | +3,0 | +0,3 % | +3,4 % | +0,5 | trop peu de trades |
| TPS, achat en quatre fois, tous les marchés | 1041 | +0,270 % | 0,015 % | +0,211 % | +2,4 | +0,254 % | +3,1 | +3,8 % | +4,4 % | +2,0 | positive, sous la barre |
| TPS, achat en quatre fois, matières premières | 136 | +0,246 % | 0,018 % | +0,274 % | +2,7 | +0,095 % | +0,5 | +4,7 % | +1,5 % | +0,9 | trop peu de trades |
| TPS, achat en quatre fois, crypto | 94 | +0,607 % | 0,011 % | +0,600 % | +6,5 | +0,370 % | +4,1 | +17,8 % | +13,3 % | +6,4 | gagne aussi au contrôle, trop court pour compter |
| TPS, achat en quatre fois, devises | 105 | +0,046 % | 0,012 % | +0,001 % | +0,0 | +0,053 % | +1,2 | +0,0 % | +1,0 % | +0,7 | trop peu de trades |
| TPS, achat en quatre fois, indices | 394 | +0,100 % | 0,003 % | +0,013 % | +0,2 | +0,138 % | +3,0 | +0,3 % | +3,4 % | +0,5 | trop peu de trades |
| TPS, achat en quatre fois, actions | 312 | +0,468 % | 0,030 % | +0,323 % | +1,3 | +0,555 % | +2,2 | +6,6 % | +8,9 % | +1,1 | trop peu de trades |
| Trois jours de plus bas, marchés de la source | 88 | -0,060 % | 0,013 % | -0,499 % | -0,8 | +0,184 % | +0,6 | -2,6 % | +1,1 % | -1,0 | trop peu de trades |
| Trois jours de plus bas, tous les marchés | 288 | +0,524 % | 0,085 % | +0,435 % | +0,9 | +0,151 % | +0,3 | +2,2 % | +0,7 % | -0,2 | positive, sous la barre |
| Trois jours de plus bas, matières premières | 42 | -0,171 % | 0,091 % | +0,305 % | +0,4 | -1,527 % | -0,9 | +1,8 % | -8,0 % | -1,0 | trop peu de trades |
| Trois jours de plus bas, crypto | 24 | +1,729 % | 0,066 % | +1,222 % | +1,2 | +3,303 % | n. d. | +10,1 % | +19,8 % | +1,3 | trop peu de trades |
| Trois jours de plus bas, devises | 33 | +0,220 % | 0,056 % | +0,253 % | +2,0 | -0,227 % | -1,0 | +1,6 % | -1,0 % | +1,0 | trop peu de trades |
| Trois jours de plus bas, indices | 88 | -0,060 % | 0,013 % | -0,499 % | -0,8 | +0,184 % | +0,6 | -2,6 % | +1,1 % | -1,0 | trop peu de trades |
| Trois jours de plus bas, actions | 101 | +1,134 % | 0,160 % | +1,085 % | +0,8 | +0,556 % | +0,5 | +6,5 % | +3,6 % | +0,1 | trop peu de trades |
| TPS, achat en quatre fois, BTCUSD (un des trois meilleurs marchés à la sélection) | 59 | +0,475 % | 0,012 % | +0,436 % | +3,9 | +0,325 % | +4,3 | +18,0 % | +10,4 % | +3,5 | gagne aussi au contrôle, trop court pour compter |
| TPS, achat en quatre fois, crypto, tendance haussière (adaptation retenue) | 93 | +0,595 % | 0,011 % | +0,585 % | +6,2 | +0,370 % | +4,1 | +17,1 % | +13,3 % | +6,2 | gagne aussi au contrôle, trop court pour compter |

### Smash Day de Larry Williams

Source : Larry Williams (Long-Term Secrets to Short-Term Trading), rejoué par The Rogue Quant (https://roguequant.substack.com/p/i-backtested-larry-williams-trading). Rogue Quant, contrats à terme 2014-2024 : S&P 500 à l'achat 80 % de gagnants sur peu de trades, or gagnant à l'achat seulement, euro des deux côtés, blé décevant ; un stop dégrade presque tout.

Règle codée : une journée clôture sous le bas de la veille (et son bas est le plus bas de 8 jours) : le lendemain seulement, achat stop à son plus haut. Miroir à la vente. Sortie sur le signal inverse, qui retourne la position. L'article ne dit pas clairement où entrent les 8 jours : les deux lectures sont jouées (plus bas, ou clôture la plus basse), ainsi que la version sans cette condition, chaque sens seul, et la sortie de Williams à la première ouverture gagnante.

Relecture de la source : période, frais et règle confirmés par trois relectures ; code payant, livre non ouvert.

Bougies journalières du courtier (minuit à minuit UTC) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus bas de 8 jours, retournement, marchés de la source | 1266 | +0,061 % | 0,034 % | -0,427 % | -1,2 | -0,569 % | -1,4 | -3,0 % | -4,1 % | -0,8 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, tous les marchés | 1972 | -1,696 % | 0,114 % | -2,795 % | -2,7 | -1,503 % | -2,7 | -18,2 % | -10,3 % | -1,9 | perd même sans frais |
| plus bas de 8 jours, retournement, matières premières | 327 | -0,054 % | 0,083 % | -0,761 % | -0,8 | -0,888 % | -0,7 | -5,3 % | -6,0 % | -0,6 | perd même sans frais |
| plus bas de 8 jours, retournement, crypto | 125 | -17,144 % | 0,086 % | -30,271 % | -2,1 | +3,672 % | +1,1 | -161,2 % | +21,2 % | -1,7 | ne tient pas |
| plus bas de 8 jours, retournement, devises | 222 | +0,574 % | 0,008 % | +0,189 % | +0,7 | -0,338 % | -1,0 | +1,2 % | -2,4 % | +0,3 | ne tient pas |
| plus bas de 8 jours, retournement, indices | 717 | -0,045 % | 0,020 % | -0,458 % | -1,2 | -0,505 % | -1,4 | -3,4 % | -3,9 % | -0,7 | perd même sans frais |
| plus bas de 8 jours, retournement, actions | 581 | -2,202 % | 0,294 % | -2,081 % | -1,8 | -4,382 % | -2,2 | -12,1 % | -29,6 % | -0,7 | perd même sans frais |
| clôture la plus basse de 8 jours, retournement, marchés de la source | 1438 | +0,199 % | 0,034 % | -0,087 % | -0,3 | -0,646 % | -1,4 | -0,7 % | -5,4 % | -0,1 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, tous les marchés | 2303 | -0,532 % | 0,113 % | -1,129 % | -1,8 | -1,125 % | -1,4 | -8,6 % | -9,1 % | -0,7 | perd même sans frais |
| clôture la plus basse de 8 jours, retournement, matières premières | 367 | +0,051 % | 0,084 % | -0,234 % | -0,3 | -1,496 % | -0,9 | -1,9 % | -11,0 % | -0,4 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, crypto | 201 | -2,668 % | 0,080 % | -7,467 % | -1,5 | +4,379 % | +1,7 | -66,4 % | +37,8 % | -0,5 | ne tient pas |
| clôture la plus basse de 8 jours, retournement, devises | 274 | +0,538 % | 0,008 % | +0,168 % | +0,7 | -0,109 % | -0,5 | +1,2 % | -1,0 % | +0,6 | ne tient pas |
| clôture la plus basse de 8 jours, retournement, indices | 797 | +0,150 % | 0,020 % | -0,101 % | -0,3 | -0,487 % | -1,3 | -0,8 % | -4,3 % | +0,2 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, actions | 664 | -1,468 % | 0,293 % | -1,388 % | -1,2 | -3,557 % | -1,7 | -9,3 % | -27,0 % | -0,5 | perd même sans frais |
| sans condition de jours, retournement, marchés de la source | 2876 | +0,009 % | 0,035 % | -0,245 % | -1,7 | -0,304 % | -1,3 | -4,0 % | -4,6 % | -1,6 | perd, mangée par les frais |
| sans condition de jours, retournement, tous les marchés | 4621 | -0,029 % | 0,111 % | -0,419 % | -1,6 | -0,360 % | -0,9 | -6,4 % | -5,8 % | -0,7 | perd même sans frais |
| sans condition de jours, retournement, matières premières | 719 | +0,072 % | 0,085 % | -0,269 % | -0,6 | -0,440 % | -0,5 | -4,2 % | -6,2 % | -0,6 | perd, mangée par les frais |
| sans condition de jours, retournement, crypto | 393 | -0,708 % | 0,078 % | -2,425 % | -1,1 | +0,982 % | +0,7 | -41,4 % | +17,2 % | -0,4 | ne tient pas |
| sans condition de jours, retournement, devises | 466 | +0,215 % | 0,008 % | -0,075 % | -0,5 | -0,078 % | -0,6 | -0,9 % | -1,3 % | -0,6 | perd, mangée par les frais |
| sans condition de jours, retournement, indices | 1691 | -0,074 % | 0,021 % | -0,274 % | -1,8 | -0,329 % | -1,6 | -5,1 % | -5,2 % | -1,7 | perd même sans frais |
| sans condition de jours, retournement, actions | 1352 | +0,085 % | 0,284 % | -0,186 % | -0,3 | -0,767 % | -0,8 | -2,3 % | -13,3 % | +0,0 | perd, mangée par les frais |
| plus bas de 8 jours, achats seuls, marchés de la source | 631 | +1,241 % | 0,034 % | +0,337 % | +0,9 | +0,858 % | +1,6 | +1,2 % | +3,0 % | -1,4 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, tous les marchés | 984 | +2,813 % | 0,112 % | +1,376 % | +2,2 | +2,630 % | +3,2 | +4,5 % | +9,0 % | -2,5 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, matières premières | 164 | +1,655 % | 0,082 % | +0,637 % | +0,6 | +1,578 % | +0,9 | +2,3 % | +5,4 % | -0,5 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, crypto | 63 | +9,589 % | 0,079 % | +5,526 % | +0,9 | +7,739 % | +1,4 | +15,0 % | +23,5 % | -1,3 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, devises | 111 | +0,706 % | 0,008 % | +0,280 % | +0,9 | +0,341 % | +1,1 | +0,9 % | +1,3 % | +1,5 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, indices | 356 | +1,218 % | 0,020 % | +0,213 % | +0,5 | +0,705 % | +1,8 | +0,8 % | +2,7 % | -2,0 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, actions | 290 | +4,763 % | 0,290 % | +2,807 % | +2,1 | +5,125 % | +2,5 | +8,2 % | +17,2 % | -1,9 | positive, sous la barre |
| plus bas de 8 jours, ventes seules, marchés de la source | 635 | -1,111 % | 0,034 % | -1,185 % | -1,5 | -1,990 % | -3,6 | -4,2 % | -7,2 % | +0,1 | perd même sans frais |
| plus bas de 8 jours, ventes seules, tous les marchés | 988 | -6,188 % | 0,116 % | -6,959 % | -3,1 | -5,598 % | -3,7 | -22,7 % | -19,4 % | -0,8 | perd même sans frais |
| plus bas de 8 jours, ventes seules, matières premières | 163 | -1,773 % | 0,083 % | -2,158 % | -1,4 | -3,401 % | -2,2 | -7,6 % | -12,5 % | -0,3 | perd même sans frais |
| plus bas de 8 jours, ventes seules, crypto | 62 | -44,308 % | 0,092 % | -66,940 % | -2,3 | -0,394 % | -0,1 | -182,3 % | -1,2 % | -1,3 | trop peu de trades |
| plus bas de 8 jours, ventes seules, devises | 111 | +0,443 % | 0,008 % | +0,098 % | +0,2 | -1,018 % | -2,2 | +0,3 % | -3,7 % | -0,6 | ne tient pas |
| plus bas de 8 jours, ventes seules, indices | 361 | -1,291 % | 0,020 % | -1,122 % | -1,6 | -1,695 % | -2,7 | -4,3 % | -6,6 % | +0,7 | perd même sans frais |
| plus bas de 8 jours, ventes seules, actions | 291 | -9,143 % | 0,298 % | -6,994 % | -2,6 | -13,709 % | -3,2 | -20,3 % | -47,1 % | +0,6 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, marchés de la source | 1995 | +0,042 % | 0,034 % | -0,078 % | -0,7 | -0,074 % | -0,5 | -0,9 % | -0,8 % | +0,4 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, tous les marchés | 3078 | -0,553 % | 0,109 % | -1,065 % | -2,5 | -0,176 % | -0,6 | -10,6 % | -1,9 % | -1,2 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, matières premières | 504 | +0,147 % | 0,085 % | -0,080 % | -0,3 | -0,022 % | -0,1 | -0,9 % | -0,2 % | +0,2 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, crypto | 203 | -7,401 % | 0,077 % | -10,127 % | -1,8 | -2,264 % | -0,9 | -91,6 % | -18,5 % | -1,8 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, devises | 364 | +0,199 % | 0,008 % | +0,104 % | +1,2 | +0,103 % | +1,3 | +1,0 % | +1,2 % | +1,7 | positive, sous la barre |
| plus bas de 8 jours, sortie à la première ouverture gagnante, indices | 1127 | -0,056 % | 0,020 % | -0,132 % | -1,0 | -0,160 % | -1,0 | -1,6 % | -1,9 % | -0,0 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, actions | 880 | -0,322 % | 0,286 % | -1,152 % | -1,9 | -0,001 % | -0,0 | -9,4 % | -0,0 % | +0,8 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, EURUSD (un des trois meilleurs marchés à la sélection) | 128 | +0,249 % | 0,006 % | +0,245 % | +3,9 | +0,092 % | +1,1 | +2,6 % | +1,1 % | +3,8 | pas confirmée |
| plus bas de 8 jours, retournement, EURUSD (un des trois meilleurs marchés à la sélection) | 78 | +0,900 % | 0,006 % | +0,854 % | +2,3 | -0,475 % | -1,1 | +5,6 % | -3,7 % | +1,4 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, RTY (un des trois meilleurs marchés à la sélection) | 151 | +0,476 % | 0,018 % | +0,336 % | +2,0 | +0,499 % | +2,5 | +4,4 % | +6,2 % | +2,8 | positive, sous la barre |
| plus bas de 8 jours, sortie à la première ouverture gagnante, crypto, tendance baissière (adaptation retenue) | 69 | -0,582 % | 0,076 % | +1,959 % | +3,2 | -8,020 % | -1,0 | +7,8 % | -27,8 % | -0,8 | pas confirmée |
| plus bas de 8 jours, sortie à la première ouverture gagnante, devises, marché agité (adaptation retenue) | 145 | +0,317 % | 0,008 % | +0,327 % | +3,1 | +0,055 % | +0,3 | +1,5 % | +0,2 % | +2,9 | pas confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus bas de 8 jours, retournement, marchés de la source | 398 | -0,075 % | 0,035 % | -0,664 % | -1,7 | -0,117 % | -0,1 | -6,6 % | -0,9 % | -0,5 | trop peu de trades |
| plus bas de 8 jours, retournement, tous les marchés | 678 | +0,125 % | 0,091 % | -0,809 % | -1,3 | +0,598 % | +0,6 | -7,8 % | +5,4 % | +0,5 | trop peu de trades |
| plus bas de 8 jours, retournement, matières premières | 78 | -0,569 % | 0,093 % | -1,774 % | -1,1 | -0,208 % | -0,1 | -12,6 % | -1,3 % | +0,1 | trop peu de trades |
| plus bas de 8 jours, retournement, crypto | 34 | +10,375 % | 0,089 % | +8,923 % | +3,0 | +8,787 % | +1,0 | +56,5 % | +75,3 % | +3,6 | trop peu de trades |
| plus bas de 8 jours, retournement, devises | 49 | +0,268 % | 0,053 % | -0,263 % | -1,3 | -0,922 % | -1,2 | -2,0 % | -3,3 % | -0,2 | trop peu de trades |
| plus bas de 8 jours, retournement, indices | 271 | +0,006 % | 0,015 % | -0,441 % | -1,1 | -0,025 % | -0,0 | -5,5 % | -0,3 % | -0,7 | trop peu de trades |
| plus bas de 8 jours, retournement, actions | 246 | -0,970 % | 0,182 % | -2,557 % | -1,4 | +0,511 % | +0,2 | -25,9 % | +6,3 % | -0,3 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, marchés de la source | 450 | +0,043 % | 0,037 % | -0,710 % | -1,7 | +0,432 % | +0,4 | -7,4 % | +4,6 % | +0,1 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, tous les marchés | 757 | +0,035 % | 0,090 % | -0,630 % | -0,8 | -0,046 % | -0,1 | -6,5 % | -0,5 % | +0,3 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, matières premières | 90 | +0,535 % | 0,097 % | -1,934 % | -1,1 | +2,693 % | +0,8 | -13,8 % | +26,5 % | +0,7 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, crypto | 55 | +7,512 % | 0,090 % | +9,580 % | +4,1 | -0,798 % | -0,2 | +98,6 % | -10,3 % | +3,7 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, devises | 61 | +0,283 % | 0,056 % | -0,143 % | -0,5 | -0,753 % | -1,7 | -1,3 % | -4,1 % | -0,0 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, indices | 299 | -0,154 % | 0,015 % | -0,516 % | -1,8 | -0,251 % | -0,3 | -6,7 % | -3,4 % | -0,9 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, actions | 252 | -1,610 % | 0,186 % | -2,995 % | -1,5 | -0,639 % | -0,5 | -30,3 % | -8,4 % | -0,9 | trop peu de trades |
| sans condition de jours, retournement, marchés de la source | 961 | +0,039 % | 0,034 % | -0,062 % | -0,4 | -0,428 % | -0,8 | -1,4 % | -9,0 % | -0,5 | perd, mangée par les frais |
| sans condition de jours, retournement, tous les marchés | 1672 | +0,289 % | 0,092 % | +0,168 % | +0,4 | -0,313 % | -0,6 | +3,8 % | -7,3 % | +0,4 | ne tient pas |
| sans condition de jours, retournement, matières premières | 175 | +0,309 % | 0,095 % | +0,161 % | +0,1 | -0,563 % | -0,3 | +2,3 % | -9,5 % | +0,2 | trop peu de trades |
| sans condition de jours, retournement, crypto | 96 | +5,151 % | 0,107 % | +5,392 % | +3,0 | +2,982 % | +1,1 | +89,9 % | +57,2 % | +3,2 | trop peu de trades |
| sans condition de jours, retournement, devises | 108 | +0,205 % | 0,053 % | -0,015 % | -0,1 | -0,586 % | -1,8 | -0,2 % | -5,6 % | -0,2 | perd, mangée par les frais |
| sans condition de jours, retournement, indices | 678 | -0,057 % | 0,016 % | -0,124 % | -0,6 | -0,369 % | -1,3 | -3,7 % | -10,6 % | -1,1 | perd même sans frais |
| sans condition de jours, retournement, actions | 615 | -0,080 % | 0,181 % | -0,290 % | -0,3 | -0,642 % | -0,7 | -7,4 % | -18,5 % | -0,4 | perd même sans frais |
| plus bas de 8 jours, achats seuls, marchés de la source | 200 | +1,313 % | 0,035 % | +0,813 % | +1,8 | +0,370 % | +0,3 | +4,1 % | +1,5 % | -1,1 | trop peu de trades |
| plus bas de 8 jours, achats seuls, tous les marchés | 338 | +2,656 % | 0,090 % | +2,251 % | +2,3 | +0,929 % | +0,6 | +11,0 % | +4,2 % | -0,2 | trop peu de trades |
| plus bas de 8 jours, achats seuls, matières premières | 40 | +2,560 % | 0,092 % | +2,169 % | +1,3 | +1,181 % | +0,2 | +7,9 % | +4,0 % | -0,3 | trop peu de trades |
| plus bas de 8 jours, achats seuls, crypto | 16 | +11,826 % | 0,088 % | +11,818 % | +2,1 | +2,025 % | +0,2 | +36,7 % | +14,0 % | +1,9 | trop peu de trades |
| plus bas de 8 jours, achats seuls, devises | 24 | +0,638 % | 0,053 % | +0,453 % | +1,3 | -0,828 % | -0,9 | +1,7 % | -1,5 % | +0,5 | trop peu de trades |
| plus bas de 8 jours, achats seuls, indices | 136 | +1,066 % | 0,015 % | +0,502 % | +1,1 | +0,208 % | +0,3 | +3,2 % | +1,1 % | -1,5 | trop peu de trades |
| plus bas de 8 jours, achats seuls, actions | 122 | +3,654 % | 0,180 % | +3,596 % | +1,3 | +1,491 % | +0,5 | +18,7 % | +9,0 % | -0,3 | trop peu de trades |
| plus bas de 8 jours, ventes seules, marchés de la source | 198 | -1,477 % | 0,035 % | -2,141 % | -4,5 | -0,623 % | -0,4 | -10,9 % | -2,6 % | +0,5 | trop peu de trades |
| plus bas de 8 jours, ventes seules, tous les marchés | 340 | -2,391 % | 0,092 % | -3,844 % | -2,8 | +0,266 % | +0,1 | -18,7 % | +1,3 % | +0,7 | trop peu de trades |
| plus bas de 8 jours, ventes seules, matières premières | 38 | -3,863 % | 0,094 % | -5,863 % | -3,3 | -1,723 % | -0,3 | -21,7 % | -7,8 % | +0,4 | trop peu de trades |
| plus bas de 8 jours, ventes seules, crypto | 18 | +9,085 % | 0,091 % | +6,474 % | +1,8 | +15,548 % | +1,2 | +22,2 % | +73,6 % | +3,4 | trop peu de trades |
| plus bas de 8 jours, ventes seules, devises | 25 | -0,087 % | 0,052 % | -0,946 % | -1,9 | -1,017 % | -0,9 | -4,4 % | -2,1 % | -0,5 | trop peu de trades |
| plus bas de 8 jours, ventes seules, indices | 135 | -1,062 % | 0,015 % | -1,384 % | -2,4 | -0,264 % | -0,2 | -8,8 % | -1,5 % | +0,4 | trop peu de trades |
| plus bas de 8 jours, ventes seules, actions | 124 | -5,518 % | 0,184 % | -8,709 % | -2,6 | -0,425 % | -0,1 | -44,1 % | -2,8 % | -0,1 | trop peu de trades |
| plus bas de 8 jours, sortie à la première ouverture gagnante, marchés de la source | 601 | -0,015 % | 0,035 % | -0,209 % | -1,0 | +0,032 % | +0,1 | -2,9 % | +0,4 % | +0,6 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, tous les marchés | 997 | -0,247 % | 0,095 % | -0,588 % | -1,8 | -0,124 % | -0,2 | -7,9 % | -1,8 % | -0,3 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, matières premières | 123 | -0,228 % | 0,090 % | -0,681 % | -0,9 | +0,184 % | +0,2 | -7,5 % | +1,8 % | +0,7 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, crypto | 54 | +0,438 % | 0,091 % | +0,058 % | +0,1 | +0,100 % | +0,1 | +0,6 % | +0,8 % | +0,6 | positive, sous la barre |
| plus bas de 8 jours, sortie à la première ouverture gagnante, devises | 84 | +0,201 % | 0,054 % | -0,012 % | -0,1 | +0,228 % | +2,5 | -0,1 % | +2,2 % | +1,6 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, indices | 394 | +0,006 % | 0,015 % | -0,100 % | -0,6 | -0,046 % | -0,2 | -1,7 % | -0,8 % | -0,1 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, actions | 342 | -0,764 % | 0,200 % | -1,464 % | -1,5 | -0,366 % | -0,4 | -19,5 % | -6,7 % | -0,7 | perd même sans frais |
| sans condition de jours, retournement, TSLA (un des trois meilleurs marchés à la sélection) | 88 | +1,368 % | 0,068 % | +2,125 % | +1,5 | -1,721 % | -1,4 | +72,4 % | -44,0 % | +1,1 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, DE40 (un des trois meilleurs marchés à la sélection) | 52 | +0,198 % | 0,007 % | +0,214 % | +1,1 | +0,034 % | +0,1 | +3,7 % | +0,8 % | +1,6 | positive, sous la barre |
| plus bas de 8 jours, sortie à la première ouverture gagnante, TSLA (un des trois meilleurs marchés à la sélection) | 55 | +1,047 % | 0,068 % | +1,145 % | +1,0 | +0,487 % | +0,5 | +22,7 % | +11,0 % | +1,0 | positive, sous la barre |
