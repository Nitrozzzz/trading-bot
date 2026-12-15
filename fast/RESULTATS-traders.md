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

## Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point

18 marchés. Sélection du 19/12/2014 au 01/01/2023, contrôle du 01/01/2023 au 14/12/2026. 8 techniques, 954 lignes mesurées, 644 avec assez de jours pour être jugées. Retenues : 18 (le hasard seul en donnerait environ 0,9). Confirmées : 3 (pour 0,4 attendue par hasard).

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Mardi de rebond, version actions | 588 | +0,822 % | 0,303 % | +0,367 % | +1,3 | +0,544 % | +1,5 | +2,0 % | +4,1 % | -0,6 | positive, sous la barre |
| RSI(2) de Connors | 169 | +0,341 % | 0,043 % | +0,134 % | +0,6 | +0,267 % | +1,7 | +0,9 % | +2,8 % | +0,4 | positive, sous la barre |
| Variantes RSI de Connors | 163 | +0,400 % | 0,044 % | +0,082 % | +0,3 | +0,408 % | +2,7 | +0,5 % | +4,2 % | +0,5 | positive, sous la barre |
| Smash Day de Larry Williams | 218 | +0,132 % | 0,042 % | -0,241 % | -0,5 | -0,490 % | -0,8 | -2,3 % | -4,3 % | -0,6 | perd, mangée par les frais |
| Double 7 de Connors | 209 | +0,261 % | 0,044 % | -0,472 % | -0,8 | +0,396 % | +1,9 | -3,7 % | +5,4 % | -1,1 | ne tient pas |
| IBS : acheter une clôture dans le bas de la bougie | 1186 | +0,006 % | 0,047 % | -0,093 % | -1,5 | -0,027 % | -0,4 | -4,7 % | -1,3 % | -2,2 | perd, mangée par les frais |

### Toutes les lignes retenues sur la sélection, et ce qu'elles ont fait ensuite

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, TPS, achat en quatre fois, MU | 194 | +0,587 % | 0,014 % | +0,477 % | +6,3 | +0,635 % | +4,3 | +9,3 % | +14,9 % | +4,5 | confirmée |
| Variantes RSI de Connors, RSI-25, achat en deux fois, MU | 91 | +1,685 % | 0,036 % | +1,273 % | +4,3 | +2,018 % | +3,5 | +13,5 % | +19,7 % | +3,5 | confirmée |
| IBS : acheter une clôture dans le bas de la bougie, D : RSI(3) sous 10 et IBS sous 0,5, META | 58 | +2,209 % | 0,114 % | +1,727 % | +3,2 | +2,618 % | +2,4 | +9,1 % | +15,0 % | +3,4 | confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, MSFT | 204 | +0,207 % | 0,020 % | +0,320 % | +6,3 | -0,176 % | -1,4 | +7,1 % | -3,1 % | +1,4 | pas confirmée |
| Mardi de rebond, version actions, réglages de l'article, AAPL | 60 | +1,297 % | 0,092 % | +1,374 % | +4,9 | +0,807 % | +1,6 | +8,7 % | +5,5 % | +3,1 | pas confirmée |
| Double 7 de Connors, 10 jours, MSFT | 82 | +1,936 % | 0,103 % | +1,618 % | +4,6 | +1,324 % | +1,6 | +15,0 % | +9,0 % | +1,8 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, MSFT | 127 | +0,996 % | 0,103 % | +1,087 % | +4,2 | +0,082 % | +0,2 | +11,8 % | +0,9 % | +1,3 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, MSFT | 127 | +1,172 % | 0,103 % | +1,314 % | +4,1 | +0,158 % | +0,3 | +14,3 % | +1,7 % | +2,0 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, MSFT | 346 | +0,814 % | 0,103 % | +0,777 % | +4,0 | +0,139 % | +0,4 | +24,2 % | +3,5 % | +1,6 | pas confirmée |
| Variantes RSI de Connors, RSI cumulé sous 35, MSFT | 91 | +0,972 % | 0,103 % | +0,941 % | +3,9 | +0,252 % | +0,4 | +10,0 % | +1,7 % | +1,6 | pas confirmée |
| Double 7 de Connors, 7 jours, MSFT | 120 | +1,458 % | 0,103 % | +1,211 % | +3,7 | +0,931 % | +1,5 | +16,3 % | +8,8 % | +1,6 | pas confirmée |
| Variantes RSI de Connors, RSI-25, achat en deux fois, MSFT | 84 | +0,688 % | 0,051 % | +0,654 % | +3,5 | +0,291 % | +0,7 | +6,4 % | +2,1 % | +1,5 | pas confirmée |
| RSI(2) de Connors, RSI(2) sous 10, à la clôture, MSFT | 89 | +0,981 % | 0,103 % | +0,863 % | +3,5 | +0,545 % | +1,0 | +8,7 % | +3,7 % | +1,9 | pas confirmée |
| RSI(2) de Connors, sous 10, à l'ouverture suivante, MSFT | 89 | +0,849 % | 0,103 % | +0,735 % | +3,4 | +0,434 % | +0,8 | +7,4 % | +3,0 % | +1,5 | pas confirmée |
| Mardi de rebond, version actions, réglages de l'article, MSFT | 51 | +1,192 % | 0,103 % | +0,961 % | +3,4 | +1,167 % | +1,5 | +5,8 % | +4,7 % | +2,5 | pas confirmée |
| Variantes RSI de Connors, RSI cumulé sous 50, MSFT | 126 | +0,762 % | 0,103 % | +0,649 % | +3,2 | +0,283 % | +0,6 | +8,9 % | +3,0 % | +0,9 | pas confirmée |
| Double 7 de Connors, 5 jours, MSFT | 177 | +0,822 % | 0,103 % | +0,621 % | +3,2 | +0,359 % | +0,7 | +12,7 % | +4,4 % | +0,5 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, MSFT | 556 | +0,308 % | 0,102 % | +0,338 % | +3,1 | -0,153 % | -1,3 | +15,5 % | -7,3 % | +1,0 | pas confirmée |

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(2) de Connors, RSI(2) sous 10, à la clôture, MU | 74 | +1,851 % | 0,071 % | +1,526 % | +3,0 | +1,897 % | +1,7 | +12,6 % | +14,8 % | +1,8 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, AMZN | 227 | +0,230 % | 0,022 % | +0,250 % | +2,8 | +0,059 % | +0,4 | +5,9 % | +1,5 % | +0,8 | positive, sous la barre |
| Variantes RSI de Connors, RSI cumulé sous 35, META | 92 | +1,461 % | 0,113 % | +1,369 % | +2,7 | +0,842 % | +0,9 | +15,0 % | +6,2 % | +1,7 | positive, sous la barre |
| Variantes RSI de Connors, Trois jours de plus bas, AMZN | 58 | +0,902 % | 0,110 % | +1,043 % | +2,7 | +0,148 % | +0,3 | +6,2 % | +1,0 % | +0,9 | positive, sous la barre |
| Variantes RSI de Connors, Trois jours de plus bas, AAPL | 62 | +0,928 % | 0,091 % | +0,979 % | +2,6 | +0,292 % | +0,6 | +6,6 % | +1,9 % | +1,2 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, D : RSI(3) sous 10 et IBS sous 0,5, AAPL | 64 | +1,449 % | 0,092 % | +1,494 % | +2,6 | +0,816 % | +1,6 | +7,7 % | +6,5 % | +2,1 | positive, sous la barre |
| Variantes RSI de Connors, R3, actions | 316 | +1,124 % | 0,256 % | +1,224 % | +2,5 | +0,077 % | +0,1 | +3,4 % | +0,3 % | -0,4 | positive, sous la barre |
| Double 7 de Connors, 7 jours, MU | 93 | +2,950 % | 0,071 % | +1,833 % | +2,5 | +3,677 % | +2,2 | +17,3 % | +39,2 % | +1,1 | positive, sous la barre |
| RSI(2) de Connors, sous 10, stop à 3 ATR(10), MU | 74 | +1,564 % | 0,070 % | +1,371 % | +2,4 | +1,403 % | +1,0 | +11,3 % | +11,0 % | +1,2 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, AVGO | 357 | +0,754 % | 0,172 % | +0,546 % | +2,4 | +0,278 % | +0,6 | +17,0 % | +7,6 % | -3,9 | positive, sous la barre |
| Mardi de rebond, lundi en baisse et IBS sous 0,5 (hypothèse), MU | 199 | +0,593 % | 0,070 % | +0,651 % | +2,3 | +0,189 % | +0,5 | +11,0 % | +3,1 % | +1,5 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, D : RSI(3) sous 10 et IBS sous 0,5, MSFT | 50 | +1,032 % | 0,103 % | +0,896 % | +2,3 | +0,706 % | +2,2 | +3,6 % | +3,4 % | +1,9 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

695 lignes de plus (lots réunis seulement, pas marché par marché), 543 jugées. Retenues : 1 (environ 0,7 par hasard). Confirmées : 0 (pour 0,0 par hasard).

| Technique, réglage, lot, contexte | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, R3, actions, marché agité | 134 | +2,429 % | 0,299 % | +2,613 % | +3,2 | +1,133 % | +0,8 | +3,6 % | +2,0 % | +1,3 | pas confirmée |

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

## Contre-épreuve : les lignes confirmées, rejouées sur des marchés jamais regardés

Une règle qui ne gagne que sur les marchés où on l'a trouvée a de bonnes chances d'être un hasard. Chaque ligne confirmée sur les bougies journalières est rejouée ici, sans rien changer, sur les marchés hors univers de la même classe (d'autres cryptos, d'autres indices, d'autres devises, d'autres actions). Même lecture : sélection avant 2023, contrôle ensuite.

| Ligne confirmée dans l'univers, puis où elle est rejouée | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses de suite, crypto, marché agité : rejouée sur crypto hors univers | 236 | +1,022 % | 0,503 % | -0,560 % | -0,2 | +0,562 % | +1,2 | -1,4 % | +4,6 % | +0,8 | trop peu de trades |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés, tendance haussière : rejouée sur tous les marchés hors univers | 2681 | +0,296 % | 0,054 % | +0,110 % | +1,9 | +0,293 % | +2,2 | +1,1 % | +5,8 % | +0,9 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, AMD : rejouée sur actions hors univers | 1772 | +0,285 % | 0,049 % | +0,115 % | +1,7 | +0,332 % | +1,3 | +1,9 % | +6,9 % | +0,3 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés : rejouée sur tous les marchés hors univers | 2754 | +0,325 % | 0,056 % | +0,123 % | +2,1 | +0,330 % | +2,3 | +1,3 % | +6,7 % | +1,2 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto, marché agité : rejouée sur crypto hors univers | 318 | +0,814 % | 0,103 % | +1,113 % | +1,6 | +0,610 % | +2,0 | +2,8 % | +6,8 % | +2,0 | trop peu de trades |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, NVDA : rejouée sur actions hors univers | 5330 | +0,277 % | 0,291 % | -0,069 % | -0,8 | -0,003 % | -0,0 | -3,3 % | -0,1 % | -2,9 | perd, mangée par les frais |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, US100 : rejouée sur indices hors univers | 680 | +0,073 % | 0,046 % | -0,229 % | -1,6 | +0,181 % | +1,7 | -6,4 % | +5,5 % | -1,9 | ne tient pas |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, tous les marchés, marché agité : rejouée sur tous les marchés hors univers | 2316 | +0,591 % | 0,287 % | +0,400 % | +1,5 | -0,195 % | -0,6 | +3,9 % | -2,8 % | -1,7 | ne tient pas |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés, marché agité : rejouée sur tous les marchés hors univers | 1218 | +0,559 % | 0,063 % | +0,225 % | +2,1 | +0,623 % | +2,2 | +0,9 % | +6,4 % | +1,8 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, BTCUSD : rejouée sur crypto hors univers | 615 | +0,568 % | 0,105 % | +0,393 % | +1,3 | +0,395 % | +1,9 | +4,5 % | +7,5 % | +1,6 | trop peu de trades |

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

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(2) sous 10, à la clôture, marchés de la source | 169 | +0,341 % | 0,043 % | +0,134 % | +0,6 | +0,267 % | +1,7 | +0,9 % | +2,8 % | +0,4 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, tous les marchés | 1071 | +0,645 % | 0,256 % | +0,320 % | +1,3 | +0,150 % | +0,5 | +1,4 % | +1,1 % | -1,4 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, crypto | 220 | +0,205 % | 0,500 % | -0,767 % | -0,4 | -0,521 % | -0,8 | -3,3 % | -3,5 % | -1,5 | trop peu de trades |
| RSI(2) sous 10, à la clôture, indices | 169 | +0,341 % | 0,043 % | +0,134 % | +0,6 | +0,267 % | +1,7 | +0,9 % | +2,8 % | +0,4 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, actions | 682 | +0,862 % | 0,230 % | +0,471 % | +1,8 | +0,560 % | +1,4 | +3,0 % | +4,4 % | -0,7 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, marchés de la source | 80 | +0,409 % | 0,048 % | -0,005 % | -0,0 | +0,550 % | +3,0 | -0,0 % | +2,8 % | +0,6 | ne tient pas |
| RSI(2) sous 5, à la clôture, tous les marchés | 541 | +0,689 % | 0,261 % | +0,270 % | +0,8 | +0,288 % | +0,6 | +0,6 % | +1,1 % | -0,8 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, crypto | 111 | +0,631 % | 0,502 % | -0,969 % | -0,5 | +0,072 % | +0,1 | -2,4 % | +0,2 % | -0,7 | trop peu de trades |
| RSI(2) sous 5, à la clôture, indices | 80 | +0,409 % | 0,048 % | -0,005 % | -0,0 | +0,550 % | +3,0 | -0,0 % | +2,8 % | +0,6 | ne tient pas |
| RSI(2) sous 5, à la clôture, actions | 350 | +0,771 % | 0,233 % | +0,453 % | +1,3 | +0,354 % | +0,6 | +1,6 % | +1,4 % | -0,7 | positive, sous la barre |
| sous 10, à l'ouverture suivante, marchés de la source | 169 | +0,309 % | 0,043 % | +0,102 % | +0,5 | +0,259 % | +1,6 | +0,7 % | +2,7 % | +0,3 | positive, sous la barre |
| sous 10, à l'ouverture suivante, tous les marchés | 1071 | +0,534 % | 0,256 % | +0,185 % | +0,7 | +0,082 % | +0,3 | +0,8 % | +0,6 % | -2,0 | positive, sous la barre |
| sous 10, à l'ouverture suivante, crypto | 220 | +0,206 % | 0,499 % | -0,766 % | -0,4 | -0,518 % | -0,8 | -3,3 % | -3,5 % | -1,5 | trop peu de trades |
| sous 10, à l'ouverture suivante, indices | 169 | +0,309 % | 0,043 % | +0,102 % | +0,5 | +0,259 % | +1,6 | +0,7 % | +2,7 % | +0,3 | positive, sous la barre |
| sous 10, à l'ouverture suivante, actions | 682 | +0,695 % | 0,230 % | +0,299 % | +1,2 | +0,426 % | +1,1 | +1,9 % | +3,3 % | -1,4 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), marchés de la source | 80 | +0,443 % | 0,048 % | -0,102 % | -0,3 | +0,749 % | +3,3 | -0,3 % | +3,9 % | +0,7 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), tous les marchés | 545 | +0,656 % | 0,265 % | +0,239 % | +0,7 | +0,267 % | +0,6 | +0,5 % | +1,0 % | -0,9 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), crypto | 111 | +0,609 % | 0,500 % | -0,965 % | -0,5 | +0,054 % | +0,1 | -2,4 % | +0,2 % | -0,7 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), indices | 80 | +0,443 % | 0,048 % | -0,102 % | -0,3 | +0,749 % | +3,3 | -0,3 % | +3,9 % | +0,7 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), actions | 354 | +0,718 % | 0,241 % | +0,432 % | +1,2 | +0,271 % | +0,4 | +1,5 % | +1,1 % | -0,8 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), marchés de la source | 179 | +0,226 % | 0,043 % | +0,068 % | +0,3 | +0,126 % | +0,7 | +0,5 % | +1,4 % | -0,2 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), tous les marchés | 1116 | +0,407 % | 0,254 % | +0,119 % | +0,4 | -0,092 % | -0,3 | +0,5 % | -0,7 % | -2,1 | ne tient pas |
| sous 10, stop à 3 ATR(10), crypto | 223 | -0,228 % | 0,500 % | -0,967 % | -0,4 | -0,983 % | -1,2 | -4,2 % | -6,8 % | -1,8 | trop peu de trades |
| sous 10, stop à 3 ATR(10), indices | 179 | +0,226 % | 0,043 % | +0,068 % | +0,3 | +0,126 % | +0,7 | +0,5 % | +1,4 % | -0,2 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), actions | 714 | +0,651 % | 0,230 % | +0,232 % | +0,7 | +0,426 % | +1,2 | +1,6 % | +3,4 % | -1,3 | positive, sous la barre |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, marchés de la source | 82 | -0,251 % | 0,050 % | -0,199 % | -0,5 | -1,584 % | -1,3 | -1,1 % | -3,1 % | -0,6 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, tous les marchés | 805 | -0,159 % | 0,388 % | +0,265 % | +0,6 | -1,421 % | -1,9 | +0,9 % | -7,8 % | -0,2 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, crypto | 367 | -0,462 % | 0,501 % | -0,159 % | -0,1 | -1,286 % | -1,5 | -1,7 % | -12,3 % | -0,8 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, indices | 82 | -0,251 % | 0,050 % | -0,199 % | -0,5 | -1,584 % | -1,3 | -1,1 % | -3,1 % | -0,6 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, actions | 356 | +0,175 % | 0,349 % | +0,604 % | +1,3 | -1,706 % | -1,8 | +2,2 % | -5,8 % | +1,0 | ne tient pas |
| vente : RSI(2) au-dessus de 95, marchés de la source | 49 | -0,201 % | 0,052 % | -0,258 % | -0,4 | -0,211 % | -0,3 | -0,8 % | -0,4 % | -0,4 | perd même sans frais |
| vente : RSI(2) au-dessus de 95, tous les marchés | 422 | -0,331 % | 0,392 % | +0,258 % | +0,4 | -1,741 % | -1,8 | +0,4 % | -5,1 % | -0,4 | ne tient pas |
| vente : RSI(2) au-dessus de 95, crypto | 190 | -0,833 % | 0,502 % | -0,119 % | -0,1 | -1,817 % | -1,6 | -0,7 % | -9,0 % | -0,9 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, indices | 49 | -0,201 % | 0,052 % | -0,258 % | -0,4 | -0,211 % | -0,3 | -0,8 % | -0,4 % | -0,4 | perd même sans frais |
| vente : RSI(2) au-dessus de 95, actions | 183 | +0,156 % | 0,369 % | +0,625 % | +1,0 | -1,700 % | -1,6 | +1,1 % | -3,2 % | +0,8 | ne tient pas |
| RSI(2) sous 10, à la clôture, MSFT (un des trois meilleurs marchés à la sélection) | 89 | +0,981 % | 0,103 % | +0,863 % | +3,5 | +0,545 % | +1,0 | +8,7 % | +3,7 % | +1,9 | pas confirmée |
| sous 10, à l'ouverture suivante, MSFT (un des trois meilleurs marchés à la sélection) | 89 | +0,849 % | 0,103 % | +0,735 % | +3,4 | +0,434 % | +0,8 | +7,4 % | +3,0 % | +1,5 | pas confirmée |
| RSI(2) sous 10, à la clôture, MU (un des trois meilleurs marchés à la sélection) | 74 | +1,851 % | 0,071 % | +1,526 % | +3,0 | +1,897 % | +1,7 | +12,6 % | +14,8 % | +1,8 | positive, sous la barre |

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

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A : IBS sous 0,2, un jour, marchés de la source | 1186 | +0,006 % | 0,047 % | -0,093 % | -1,5 | -0,027 % | -0,4 | -4,7 % | -1,3 % | -2,2 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, tous les marchés | 9276 | +0,174 % | 0,322 % | -0,157 % | -1,7 | -0,233 % | -2,0 | -5,9 % | -12,8 % | -4,3 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, crypto | 2760 | +0,047 % | 0,500 % | -0,513 % | -1,8 | -0,516 % | -2,6 | -36,8 % | -32,3 % | -3,7 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, indices | 1186 | +0,006 % | 0,047 % | -0,093 % | -1,5 | -0,027 % | -0,4 | -4,7 % | -1,3 % | -2,2 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, actions | 5330 | +0,277 % | 0,291 % | -0,069 % | -0,8 | -0,003 % | -0,0 | -3,3 % | -0,1 % | -2,9 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, marchés de la source | 1707 | +0,004 % | 0,044 % | -0,036 % | -0,9 | -0,046 % | -1,2 | -2,5 % | -3,5 % | -0,2 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, tous les marchés | 11180 | -0,070 % | 0,286 % | -0,232 % | -3,2 | -0,524 % | -5,7 | -10,3 % | -35,1 % | -4,1 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, crypto | 3149 | -0,212 % | 0,500 % | -0,618 % | -2,2 | -0,760 % | -4,6 | -45,6 % | -57,4 % | -4,3 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, indices | 1707 | +0,004 % | 0,044 % | -0,036 % | -0,9 | -0,046 % | -1,2 | -2,5 % | -3,5 % | -0,2 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, actions | 6324 | -0,019 % | 0,245 % | -0,186 % | -2,8 | -0,425 % | -4,3 | -11,0 % | -24,8 % | -1,9 | perd même sans frais |
| A exécutée à l'ouverture suivante, marchés de la source | 1186 | +0,020 % | 0,047 % | -0,070 % | -1,0 | -0,034 % | -0,5 | -3,6 % | -1,6 % | -2,2 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, tous les marchés | 9273 | +0,156 % | 0,322 % | -0,174 % | -1,8 | -0,252 % | -2,3 | -6,5 % | -13,8 % | -6,2 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, crypto | 2758 | +0,040 % | 0,500 % | -0,544 % | -1,8 | -0,510 % | -2,6 | -39,0 % | -31,9 % | -4,3 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, indices | 1186 | +0,020 % | 0,047 % | -0,070 % | -1,0 | -0,034 % | -0,5 | -3,6 % | -1,6 % | -2,2 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, actions | 5329 | +0,247 % | 0,291 % | -0,090 % | -1,0 | -0,048 % | -0,5 | -4,4 % | -2,5 % | -5,7 | perd, mangée par les frais |
| B : tenu jusqu'à un IBS de 0,8, marchés de la source | 680 | +0,073 % | 0,046 % | -0,229 % | -1,6 | +0,181 % | +1,7 | -6,4 % | +5,5 % | -1,9 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, tous les marchés | 5210 | +0,458 % | 0,307 % | +0,094 % | +0,5 | -0,184 % | -0,8 | +2,0 % | -5,6 % | -3,3 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, crypto | 1573 | +0,013 % | 0,500 % | -0,391 % | -0,6 | -0,997 % | -2,3 | -15,9 % | -35,7 % | -3,2 | perd, mangée par les frais |
| B : tenu jusqu'à un IBS de 0,8, indices | 680 | +0,073 % | 0,046 % | -0,229 % | -1,6 | +0,181 % | +1,7 | -6,4 % | +5,5 % | -1,9 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, actions | 2957 | +0,784 % | 0,264 % | +0,306 % | +1,7 | +0,576 % | +2,5 | +8,5 % | +15,4 % | -1,6 | positive, sous la barre |
| C : Quantitativo, marchés de la source | 271 | +0,281 % | 0,048 % | -0,081 % | -0,2 | +0,572 % | +3,2 | -1,0 % | +5,7 % | -0,0 | ne tient pas |
| C : Quantitativo, tous les marchés | 2055 | +0,830 % | 0,317 % | +0,311 % | +1,0 | +0,300 % | +0,7 | +2,6 % | +3,6 % | -1,1 | positive, sous la barre |
| C : Quantitativo, crypto | 597 | +0,772 % | 0,502 % | +0,145 % | +0,1 | -0,183 % | -0,2 | +2,2 % | -2,7 % | -0,9 | ne tient pas |
| C : Quantitativo, indices | 271 | +0,281 % | 0,048 % | -0,081 % | -0,2 | +0,572 % | +3,2 | -1,0 % | +5,7 % | -0,0 | ne tient pas |
| C : Quantitativo, actions | 1187 | +0,984 % | 0,286 % | +0,446 % | +1,6 | +0,766 % | +1,7 | +5,1 % | +8,1 % | -0,8 | positive, sous la barre |
| C exécutée à l'ouverture suivante, marchés de la source | 271 | +0,302 % | 0,048 % | -0,043 % | -0,1 | +0,556 % | +2,9 | -0,5 % | +5,6 % | -0,1 | ne tient pas |
| C exécutée à l'ouverture suivante, tous les marchés | 2055 | +0,891 % | 0,317 % | +0,447 % | +1,3 | +0,260 % | +0,6 | +3,8 % | +3,1 % | -1,3 | positive, sous la barre |
| C exécutée à l'ouverture suivante, crypto | 597 | +0,775 % | 0,502 % | +0,146 % | +0,1 | -0,179 % | -0,2 | +2,3 % | -2,6 % | -1,0 | ne tient pas |
| C exécutée à l'ouverture suivante, indices | 271 | +0,302 % | 0,048 % | -0,043 % | -0,1 | +0,556 % | +2,9 | -0,5 % | +5,6 % | -0,1 | ne tient pas |
| C exécutée à l'ouverture suivante, actions | 1187 | +1,084 % | 0,286 % | +0,637 % | +2,0 | +0,673 % | +1,5 | +7,3 % | +7,1 % | -0,9 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, marchés de la source | 106 | +0,012 % | 0,049 % | -0,467 % | -1,1 | +0,702 % | +3,6 | -2,3 % | +2,8 % | -0,7 | ne tient pas |
| D : RSI(3) sous 10 et IBS sous 0,5, tous les marchés | 925 | +1,780 % | 0,330 % | +0,258 % | +0,7 | +2,612 % | +1,1 | +0,9 % | +14,9 % | +0,8 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, crypto | 332 | +1,247 % | 0,503 % | +1,287 % | +1,0 | +0,053 % | +0,1 | +10,6 % | +0,4 % | +0,2 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, indices | 106 | +0,012 % | 0,049 % | -0,467 % | -1,1 | +0,702 % | +3,6 | -2,3 % | +2,8 % | -0,7 | ne tient pas |
| D : RSI(3) sous 10 et IBS sous 0,5, actions | 487 | +2,529 % | 0,273 % | +0,054 % | +0,2 | +6,340 % | +1,1 | +0,2 % | +29,1 % | +0,8 | positive, sous la barre |
| C exécutée à l'ouverture suivante, MSFT (un des trois meilleurs marchés à la sélection) | 127 | +0,996 % | 0,103 % | +1,087 % | +4,2 | +0,082 % | +0,2 | +11,8 % | +0,9 % | +1,3 | pas confirmée |
| C : Quantitativo, MSFT (un des trois meilleurs marchés à la sélection) | 127 | +1,172 % | 0,103 % | +1,314 % | +4,1 | +0,158 % | +0,3 | +14,3 % | +1,7 % | +2,0 | pas confirmée |
| B : tenu jusqu'à un IBS de 0,8, MSFT (un des trois meilleurs marchés à la sélection) | 346 | +0,814 % | 0,103 % | +0,777 % | +4,0 | +0,139 % | +0,4 | +24,2 % | +3,5 % | +1,6 | pas confirmée |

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

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| deux baisses de suite, tous les marchés | 5104 | +0,135 % | 0,263 % | -0,172 % | -2,2 | -0,160 % | -1,5 | -3,3 % | -5,9 % | -4,7 | perd, mangée par les frais |
| deux baisses de suite, crypto | 1023 | +0,077 % | 0,500 % | -1,142 % | -2,2 | -0,349 % | -1,6 | -21,0 % | -11,1 % | -2,8 | perd, mangée par les frais |
| deux baisses de suite, indices | 762 | +0,021 % | 0,043 % | -0,096 % | -1,5 | -0,005 % | -0,1 | -2,8 % | -0,3 % | -2,2 | perd, mangée par les frais |
| deux baisses de suite, actions | 3319 | +0,179 % | 0,240 % | -0,100 % | -1,3 | -0,084 % | -0,6 | -3,0 % | -3,3 % | -3,7 | perd, mangée par les frais |
| trois baisses de suite, tous les marchés | 2187 | +0,235 % | 0,271 % | -0,112 % | -0,8 | -0,038 % | -0,3 | -0,9 % | -0,6 % | -2,2 | perd, mangée par les frais |
| trois baisses de suite, crypto | 426 | +0,294 % | 0,501 % | -1,573 % | -1,5 | +0,033 % | +0,1 | -13,6 % | +0,4 % | -1,1 | trop peu de trades |
| trois baisses de suite, indices | 324 | +0,064 % | 0,045 % | -0,117 % | -1,2 | +0,096 % | +1,1 | -1,4 % | +2,0 % | -0,8 | ne tient pas |
| trois baisses de suite, actions | 1437 | +0,256 % | 0,254 % | +0,030 % | +0,2 | -0,113 % | -0,7 | +0,4 % | -2,0 % | -2,0 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, tous les marchés | 5180 | +0,195 % | 0,345 % | -0,297 % | -5,7 | +0,001 % | +0,0 | -5,7 % | +0,0 % | -1,6 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, crypto | 1794 | -0,018 % | 0,501 % | -0,568 % | -8,2 | -0,498 % | -144,7 | -21,4 % | -23,0 % | -28,8 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, indices | 592 | +0,096 % | 0,048 % | +0,065 % | +1,3 | -0,015 % | -0,4 | +1,6 % | -0,4 % | +0,2 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, actions | 2794 | +0,352 % | 0,308 % | -0,297 % | -4,2 | +0,652 % | +0,7 | -7,5 % | +18,0 % | -0,4 | ne tient pas |
| trois baisses de suite, AAPL (un des trois meilleurs marchés à la sélection) | 190 | +0,285 % | 0,091 % | +0,405 % | +2,9 | -0,169 % | -1,1 | +7,3 % | -3,6 % | +0,6 | ne tient pas |
| trois baisses de suite, MSFT (un des trois meilleurs marchés à la sélection) | 169 | +0,419 % | 0,102 % | +0,373 % | +2,2 | +0,103 % | +0,5 | +6,5 % | +1,5 % | +1,5 | positive, sous la barre |
| deux baisses de suite, MSFT (un des trois meilleurs marchés à la sélection) | 424 | +0,291 % | 0,102 % | +0,196 % | +2,2 | +0,076 % | +0,7 | +8,6 % | +2,8 % | +1,0 | positive, sous la barre |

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

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 7 jours, marchés de la source | 209 | +0,261 % | 0,044 % | -0,472 % | -0,8 | +0,396 % | +1,9 | -3,7 % | +5,4 % | -1,1 | ne tient pas |
| 7 jours, tous les marchés | 1319 | +0,666 % | 0,259 % | +0,098 % | +0,2 | +0,033 % | +0,1 | +0,5 % | +0,3 % | -3,3 | positive, sous la barre |
| 7 jours, crypto | 252 | -1,220 % | 0,497 % | -4,935 % | -1,5 | -1,902 % | -1,5 | -22,5 % | -15,1 % | -2,9 | trop peu de trades |
| 7 jours, indices | 209 | +0,261 % | 0,044 % | -0,472 % | -0,8 | +0,396 % | +1,9 | -3,7 % | +5,4 % | -1,1 | ne tient pas |
| 7 jours, actions | 858 | +1,318 % | 0,241 % | +0,614 % | +1,6 | +1,111 % | +2,0 | +4,9 % | +11,0 % | -1,8 | positive, sous la barre |
| 5 jours, marchés de la source | 302 | +0,190 % | 0,043 % | -0,253 % | -0,9 | +0,238 % | +1,4 | -3,1 % | +4,4 % | -1,4 | ne tient pas |
| 5 jours, tous les marchés | 1966 | +0,504 % | 0,261 % | +0,049 % | +0,2 | -0,031 % | -0,1 | +0,4 % | -0,4 % | -3,5 | ne tient pas |
| 5 jours, crypto | 391 | -0,344 % | 0,499 % | -2,029 % | -0,9 | -1,127 % | -1,4 | -14,9 % | -13,6 % | -2,4 | trop peu de trades |
| 5 jours, indices | 302 | +0,190 % | 0,043 % | -0,253 % | -0,9 | +0,238 % | +1,4 | -3,1 % | +4,4 % | -1,4 | ne tient pas |
| 5 jours, actions | 1273 | +0,839 % | 0,239 % | +0,297 % | +1,2 | +0,600 % | +1,7 | +3,5 % | +8,6 % | -2,5 | positive, sous la barre |
| 10 jours, marchés de la source | 144 | +0,544 % | 0,042 % | -0,408 % | -0,5 | +0,722 % | +3,0 | -2,3 % | +7,0 % | -0,7 | ne tient pas |
| 10 jours, tous les marchés | 891 | +0,807 % | 0,254 % | +0,156 % | +0,2 | -0,016 % | -0,0 | +0,5 % | -0,1 % | -3,2 | ne tient pas |
| 10 jours, crypto | 162 | -1,634 % | 0,496 % | -6,511 % | -1,4 | -2,481 % | -1,7 | -19,4 % | -12,8 % | -3,1 | trop peu de trades |
| 10 jours, indices | 144 | +0,544 % | 0,042 % | -0,408 % | -0,5 | +0,722 % | +3,0 | -2,3 % | +7,0 % | -0,7 | ne tient pas |
| 10 jours, actions | 585 | +1,548 % | 0,239 % | +0,790 % | +1,3 | +1,164 % | +1,6 | +4,5 % | +8,1 % | -1,9 | positive, sous la barre |
| 10 jours, MSFT (un des trois meilleurs marchés à la sélection) | 82 | +1,936 % | 0,103 % | +1,618 % | +4,6 | +1,324 % | +1,6 | +15,0 % | +9,0 % | +1,8 | pas confirmée |
| 7 jours, MSFT (un des trois meilleurs marchés à la sélection) | 120 | +1,458 % | 0,103 % | +1,211 % | +3,7 | +0,931 % | +1,5 | +16,3 % | +8,8 % | +1,6 | pas confirmée |
| 5 jours, MSFT (un des trois meilleurs marchés à la sélection) | 177 | +0,822 % | 0,103 % | +0,621 % | +3,2 | +0,359 % | +0,7 | +12,7 % | +4,4 % | +0,5 | pas confirmée |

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

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lundi en baisse, stop à 2 ATR(14), tous les marchés | 3847 | +0,476 % | 0,309 % | +0,006 % | +0,0 | +0,311 % | +0,5 | +0,1 % | +7,1 % | +0,1 | positive, sous la barre |
| lundi en baisse, stop à 2 ATR(14), crypto | 1087 | +0,168 % | 0,500 % | -0,260 % | -0,4 | -0,469 % | -1,4 | -7,1 % | -11,9 % | -1,6 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), indices | 571 | +0,042 % | 0,046 % | +0,023 % | +0,3 | -0,134 % | -1,6 | +0,6 % | -3,1 % | -0,9 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), actions | 2189 | +0,742 % | 0,283 % | +0,073 % | +0,4 | +1,158 % | +1,0 | +1,5 % | +24,2 % | +0,7 | positive, sous la barre |
| lundi en baisse, sans stop, tous les marchés | 3847 | +0,495 % | 0,309 % | +0,032 % | +0,2 | +0,319 % | +0,6 | +0,5 % | +7,3 % | +0,1 | positive, sous la barre |
| lundi en baisse, sans stop, crypto | 1087 | +0,191 % | 0,500 % | -0,228 % | -0,4 | -0,451 % | -1,4 | -6,2 % | -11,5 % | -1,6 | perd, mangée par les frais |
| lundi en baisse, sans stop, indices | 571 | +0,044 % | 0,046 % | +0,026 % | +0,3 | -0,133 % | -1,6 | +0,6 % | -3,0 % | -0,9 | ne tient pas |
| lundi en baisse, sans stop, actions | 2189 | +0,763 % | 0,283 % | +0,103 % | +0,5 | +1,160 % | +1,0 | +2,1 % | +24,2 % | +0,7 | positive, sous la barre |
| lundi en baisse et IBS sous 0,2 (hypothèse), tous les marchés | 1309 | +0,308 % | 0,308 % | +0,003 % | +0,0 | -0,085 % | -0,3 | +0,0 % | -0,7 % | -0,9 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), crypto | 381 | +0,074 % | 0,500 % | -0,625 % | -0,9 | -0,404 % | -0,8 | -6,5 % | -3,5 % | -1,4 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), indices | 182 | +0,125 % | 0,048 % | +0,130 % | +1,0 | -0,155 % | -1,0 | +1,1 % | -1,0 % | +0,2 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), actions | 746 | +0,472 % | 0,273 % | +0,157 % | +0,7 | +0,213 % | +0,8 | +1,1 % | +1,6 % | +0,1 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), tous les marchés | 2978 | +0,655 % | 0,312 % | +0,169 % | +0,8 | +0,495 % | +0,7 | +2,0 % | +9,0 % | +0,6 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), crypto | 894 | +0,267 % | 0,501 % | -0,080 % | -0,1 | -0,414 % | -1,2 | -1,8 % | -8,7 % | -1,3 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), indices | 417 | +0,095 % | 0,048 % | +0,094 % | +1,0 | -0,126 % | -1,5 | +1,7 % | -2,1 % | -0,1 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), actions | 1667 | +1,004 % | 0,276 % | +0,260 % | +1,1 | +1,555 % | +1,0 | +4,0 % | +25,2 % | +1,0 | positive, sous la barre |
| contrôle : tous les lundis, tous les marchés | 8211 | +0,236 % | 0,298 % | -0,052 % | -0,5 | -0,154 % | -0,5 | -1,7 % | -7,6 % | -1,6 | perd, mangée par les frais |
| contrôle : tous les lundis, crypto | 2140 | -0,097 % | 0,500 % | -0,342 % | -0,8 | -0,811 % | -3,7 | -16,6 % | -42,5 % | -3,7 | perd même sans frais |
| contrôle : tous les lundis, indices | 1213 | +0,064 % | 0,046 % | +0,022 % | +0,4 | -0,056 % | -1,1 | +1,1 % | -2,8 % | -0,9 | ne tient pas |
| contrôle : tous les lundis, actions | 4858 | +0,425 % | 0,273 % | -0,008 % | -0,1 | +0,390 % | +0,7 | -0,3 % | +18,5 % | -0,1 | ne tient pas |
| contrôle : mardi en baisse, tous les marchés | 4345 | +0,352 % | 0,307 % | -0,045 % | -0,3 | +0,087 % | +0,4 | -0,8 % | +2,3 % | -0,9 | ne tient pas |
| contrôle : mardi en baisse, crypto | 1125 | +0,618 % | 0,502 % | -0,043 % | -0,1 | +0,097 % | +0,3 | -1,0 % | +2,8 % | -0,1 | ne tient pas |
| contrôle : mardi en baisse, indices | 579 | +0,116 % | 0,045 % | +0,057 % | +0,9 | +0,032 % | +0,4 | +1,4 % | +0,8 % | +0,3 | positive, sous la barre |
| contrôle : mardi en baisse, actions | 2641 | +0,291 % | 0,282 % | -0,068 % | -0,6 | +0,091 % | +0,4 | -1,6 % | +2,3 % | -1,6 | ne tient pas |
| contrôle : mercredi en baisse, tous les marchés | 4190 | +0,022 % | 0,309 % | -0,051 % | -0,3 | -0,665 % | -3,2 | -0,8 % | -17,2 % | -3,3 | perd, mangée par les frais |
| contrôle : mercredi en baisse, crypto | 1074 | -0,244 % | 0,499 % | +0,575 % | +0,8 | -1,452 % | -4,1 | +14,0 % | -39,2 % | -2,6 | ne tient pas |
| contrôle : mercredi en baisse, indices | 568 | +0,057 % | 0,046 % | -0,074 % | -0,7 | +0,109 % | +1,3 | -1,7 % | +2,8 % | -0,6 | ne tient pas |
| contrôle : mercredi en baisse, actions | 2548 | +0,126 % | 0,287 % | -0,177 % | -1,2 | -0,197 % | -1,0 | -4,0 % | -5,0 % | -2,9 | perd, mangée par les frais |
| contrôle : jeudi en baisse, tous les marchés | 4348 | -0,018 % | 0,310 % | -0,362 % | -2,4 | -0,362 % | -1,7 | -6,2 % | -9,7 % | -3,8 | perd même sans frais |
| contrôle : jeudi en baisse, crypto | 1164 | -0,124 % | 0,500 % | -0,891 % | -1,3 | -0,599 % | -1,6 | -21,5 % | -17,8 % | -2,4 | perd même sans frais |
| contrôle : jeudi en baisse, indices | 583 | -0,023 % | 0,045 % | -0,109 % | -1,3 | -0,054 % | -0,5 | -2,8 % | -1,2 % | -1,8 | perd même sans frais |
| contrôle : jeudi en baisse, actions | 2601 | +0,031 % | 0,284 % | -0,314 % | -2,6 | -0,208 % | -1,1 | -7,4 % | -5,3 % | -4,3 | perd, mangée par les frais |
| contrôle : vendredi en baisse, tous les marchés | 4203 | +0,034 % | 0,299 % | -0,289 % | -2,2 | -0,392 % | -2,5 | -5,0 % | -9,6 % | -4,6 | perd, mangée par les frais |
| contrôle : vendredi en baisse, crypto | 1011 | -0,239 % | 0,499 % | -0,389 % | -0,8 | -1,039 % | -3,7 | -10,1 % | -24,8 % | -3,5 | perd même sans frais |
| contrôle : vendredi en baisse, indices | 568 | +0,049 % | 0,046 % | -0,167 % | -1,6 | +0,152 % | +1,7 | -4,0 % | +3,6 % | -1,3 | ne tient pas |
| contrôle : vendredi en baisse, actions | 2624 | +0,137 % | 0,277 % | -0,295 % | -2,1 | -0,041 % | -0,2 | -7,1 % | -1,0 % | -3,2 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), MU (un des trois meilleurs marchés à la sélection) | 199 | +0,593 % | 0,070 % | +0,651 % | +2,3 | +0,189 % | +0,5 | +11,0 % | +3,1 % | +1,5 | positive, sous la barre |
| contrôle : mardi en baisse, META (un des trois meilleurs marchés à la sélection) | 310 | +0,644 % | 0,113 % | +0,282 % | +2,0 | +0,992 % | +2,3 | +7,4 % | +25,5 % | +2,5 | positive, sous la barre |
| contrôle : mardi en baisse, MSFT (un des trois meilleurs marchés à la sélection) | 307 | +0,199 % | 0,102 % | +0,201 % | +1,8 | -0,200 % | -1,1 | +5,3 % | -5,1 % | -0,1 | ne tient pas |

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

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de l'article, marchés de la source | 588 | +0,822 % | 0,303 % | +0,367 % | +1,3 | +0,544 % | +1,5 | +2,0 % | +4,1 % | -0,6 | positive, sous la barre |
| réglages de l'article, tous les marchés | 909 | +0,511 % | 0,351 % | -0,042 % | -0,1 | +0,126 % | +0,3 | -0,1 % | +0,9 % | -1,4 | ne tient pas |
| réglages de l'article, crypto | 279 | -0,099 % | 0,498 % | -2,006 % | -0,8 | -0,438 % | -0,5 | -14,1 % | -3,6 % | -1,3 | trop peu de trades |
| réglages de l'article, indices | 42 | +0,208 % | 0,044 % | -0,361 % | -0,5 | +0,697 % | +1,3 | -0,8 % | +1,7 % | -0,1 | trop peu de trades |
| réglages de l'article, actions | 588 | +0,822 % | 0,303 % | +0,367 % | +1,3 | +0,544 % | +1,5 | +2,0 % | +4,1 % | -0,6 | positive, sous la barre |
| réglages de l'article, AAPL (un des trois meilleurs marchés à la sélection) | 60 | +1,297 % | 0,092 % | +1,374 % | +4,9 | +0,807 % | +1,6 | +8,7 % | +5,5 % | +3,1 | pas confirmée |
| réglages de l'article, MSFT (un des trois meilleurs marchés à la sélection) | 51 | +1,192 % | 0,103 % | +0,961 % | +3,4 | +1,167 % | +1,5 | +5,8 % | +4,7 % | +2,5 | pas confirmée |
| réglages de l'article, MU (un des trois meilleurs marchés à la sélection) | 78 | +1,218 % | 0,070 % | +0,953 % | +1,9 | +1,244 % | +1,2 | +7,5 % | +11,6 % | +1,0 | positive, sous la barre |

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

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI cumulé sous 35, marchés de la source | 163 | +0,400 % | 0,044 % | +0,082 % | +0,3 | +0,408 % | +2,7 | +0,5 % | +4,2 % | +0,5 | positive, sous la barre |
| RSI cumulé sous 35, tous les marchés | 1116 | +0,779 % | 0,258 % | +0,339 % | +1,2 | +0,363 % | +1,3 | +1,5 % | +2,9 % | -1,2 | positive, sous la barre |
| RSI cumulé sous 35, crypto | 231 | +0,751 % | 0,502 % | -0,945 % | -0,4 | +0,122 % | +0,2 | -3,8 % | +0,9 % | -0,9 | trop peu de trades |
| RSI cumulé sous 35, indices | 163 | +0,400 % | 0,044 % | +0,082 % | +0,3 | +0,408 % | +2,7 | +0,5 % | +4,2 % | +0,5 | positive, sous la barre |
| RSI cumulé sous 35, actions | 722 | +0,873 % | 0,228 % | +0,500 % | +1,7 | +0,518 % | +1,4 | +3,4 % | +4,2 % | -0,9 | positive, sous la barre |
| RSI cumulé sous 50, marchés de la source | 223 | +0,344 % | 0,043 % | +0,096 % | +0,4 | +0,282 % | +2,2 | +0,9 % | +3,8 % | +0,2 | positive, sous la barre |
| RSI cumulé sous 50, tous les marchés | 1482 | +0,554 % | 0,263 % | +0,022 % | +0,1 | +0,205 % | +0,8 | +0,1 % | +2,2 % | -2,5 | positive, sous la barre |
| RSI cumulé sous 50, crypto | 313 | +0,151 % | 0,500 % | -1,944 % | -0,8 | -0,412 % | -0,7 | -11,0 % | -4,0 % | -1,9 | trop peu de trades |
| RSI cumulé sous 50, indices | 223 | +0,344 % | 0,043 % | +0,096 % | +0,4 | +0,282 % | +2,2 | +0,9 % | +3,8 % | +0,2 | positive, sous la barre |
| RSI cumulé sous 50, actions | 946 | +0,736 % | 0,237 % | +0,193 % | +0,7 | +0,597 % | +1,7 | +1,7 % | +6,7 % | -1,7 | positive, sous la barre |
| R3, marchés de la source | 70 | +0,525 % | 0,048 % | +0,016 % | +0,0 | +0,679 % | +3,8 | +0,0 % | +3,1 % | +0,7 | trop peu de trades |
| R3, tous les marchés | 492 | +1,103 % | 0,279 % | +0,803 % | +2,0 | +0,478 % | +0,8 | +1,5 % | +1,8 % | -0,3 | positive, sous la barre |
| R3, crypto | 106 | +1,424 % | 0,504 % | -1,383 % | -0,6 | +1,059 % | +1,0 | -3,3 % | +3,5 % | +0,0 | trop peu de trades |
| R3, indices | 70 | +0,525 % | 0,048 % | +0,016 % | +0,0 | +0,679 % | +3,8 | +0,0 % | +3,1 % | +0,7 | trop peu de trades |
| R3, actions | 316 | +1,124 % | 0,256 % | +1,224 % | +2,5 | +0,077 % | +0,1 | +3,4 % | +0,3 % | -0,4 | positive, sous la barre |
| RSI-25, achat en deux fois, marchés de la source | 185 | +0,151 % | 0,021 % | -0,323 % | -0,6 | +0,434 % | +5,2 | -2,5 % | +5,0 % | -0,3 | ne tient pas |
| RSI-25, achat en deux fois, tous les marchés | 1208 | +0,444 % | 0,133 % | +0,010 % | +0,0 | +0,321 % | +1,2 | +0,0 % | +2,8 % | -1,4 | positive, sous la barre |
| RSI-25, achat en deux fois, crypto | 262 | +0,727 % | 0,252 % | +0,210 % | +0,2 | +0,186 % | +0,2 | +1,2 % | +1,5 % | -0,4 | trop peu de trades |
| RSI-25, achat en deux fois, indices | 185 | +0,151 % | 0,021 % | -0,323 % | -0,6 | +0,434 % | +5,2 | -2,5 % | +5,0 % | -0,3 | ne tient pas |
| RSI-25, achat en deux fois, actions | 761 | +0,418 % | 0,119 % | +0,060 % | +0,2 | +0,380 % | +1,2 | +0,4 % | +3,4 % | -1,6 | positive, sous la barre |
| TPS, achat en quatre fois, marchés de la source | 367 | +0,110 % | 0,008 % | +0,010 % | +0,2 | +0,142 % | +4,1 | +0,1 % | +3,4 % | +1,4 | positive, sous la barre |
| TPS, achat en quatre fois, tous les marchés | 2754 | +0,325 % | 0,056 % | +0,123 % | +2,1 | +0,330 % | +2,3 | +1,3 % | +6,7 % | +1,2 | positive, sous la barre |
| TPS, achat en quatre fois, crypto | 615 | +0,568 % | 0,105 % | +0,393 % | +1,3 | +0,395 % | +1,9 | +4,5 % | +7,5 % | +1,6 | trop peu de trades |
| TPS, achat en quatre fois, indices | 367 | +0,110 % | 0,008 % | +0,010 % | +0,2 | +0,142 % | +4,1 | +0,1 % | +3,4 % | +1,4 | positive, sous la barre |
| TPS, achat en quatre fois, actions | 1772 | +0,285 % | 0,049 % | +0,115 % | +1,7 | +0,332 % | +1,3 | +1,9 % | +6,9 % | +0,3 | positive, sous la barre |
| Trois jours de plus bas, marchés de la source | 96 | +0,355 % | 0,045 % | +0,060 % | +0,2 | +0,368 % | +1,6 | +0,2 % | +2,3 % | +0,3 | positive, sous la barre |
| Trois jours de plus bas, tous les marchés | 701 | +0,541 % | 0,262 % | +0,191 % | +0,6 | +0,097 % | +0,2 | +0,5 % | +0,5 % | -1,2 | positive, sous la barre |
| Trois jours de plus bas, crypto | 144 | -0,097 % | 0,500 % | -3,453 % | -1,3 | -0,230 % | -0,3 | -11,3 % | -1,0 % | -1,3 | trop peu de trades |
| Trois jours de plus bas, indices | 96 | +0,355 % | 0,045 % | +0,060 % | +0,2 | +0,368 % | +1,6 | +0,2 % | +2,3 % | +0,3 | positive, sous la barre |
| Trois jours de plus bas, actions | 461 | +0,779 % | 0,233 % | +0,571 % | +2,3 | +0,236 % | +0,5 | +2,4 % | +1,3 % | -0,5 | positive, sous la barre |
| TPS, achat en quatre fois, MU (un des trois meilleurs marchés à la sélection) | 194 | +0,587 % | 0,014 % | +0,477 % | +6,3 | +0,635 % | +4,3 | +9,3 % | +14,9 % | +4,5 | confirmée |
| TPS, achat en quatre fois, MSFT (un des trois meilleurs marchés à la sélection) | 204 | +0,207 % | 0,020 % | +0,320 % | +6,3 | -0,176 % | -1,4 | +7,1 % | -3,1 % | +1,4 | pas confirmée |
| RSI-25, achat en deux fois, MU (un des trois meilleurs marchés à la sélection) | 91 | +1,685 % | 0,036 % | +1,273 % | +4,3 | +2,018 % | +3,5 | +13,5 % | +19,7 % | +3,5 | confirmée |
| R3, actions, marché agité (adaptation retenue) | 134 | +2,429 % | 0,299 % | +2,613 % | +3,2 | +1,133 % | +0,8 | +3,6 % | +2,0 % | +1,3 | pas confirmée |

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

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus bas de 8 jours, retournement, marchés de la source | 218 | +0,132 % | 0,042 % | -0,241 % | -0,5 | -0,490 % | -0,8 | -2,3 % | -4,3 % | -0,6 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, tous les marchés | 1274 | -0,236 % | 0,296 % | -0,503 % | -0,6 | -2,410 % | -1,4 | -2,8 % | -16,2 % | -1,5 | perd même sans frais |
| plus bas de 8 jours, retournement, crypto | 291 | +3,192 % | 0,520 % | +5,493 % | +1,4 | -1,597 % | -0,4 | +48,6 % | -10,4 % | +0,3 | trop peu de trades |
| plus bas de 8 jours, retournement, indices | 218 | +0,132 % | 0,042 % | -0,241 % | -0,5 | -0,490 % | -0,8 | -2,3 % | -4,3 % | -0,6 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, actions | 765 | -1,646 % | 0,284 % | -1,879 % | -1,8 | -3,583 % | -1,4 | -14,0 % | -23,8 % | -2,4 | perd même sans frais |
| clôture la plus basse de 8 jours, retournement, marchés de la source | 264 | +0,215 % | 0,046 % | -0,294 % | -0,7 | +0,142 % | +0,3 | -3,3 % | +1,6 % | -0,3 | ne tient pas |
| clôture la plus basse de 8 jours, retournement, tous les marchés | 1558 | -0,395 % | 0,299 % | -1,589 % | -1,6 | -0,756 % | -0,7 | -10,5 % | -6,5 % | -1,9 | perd même sans frais |
| clôture la plus basse de 8 jours, retournement, crypto | 386 | +2,368 % | 0,517 % | +0,625 % | +0,1 | +0,780 % | +0,3 | +6,5 % | +7,1 % | +0,1 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, indices | 264 | +0,215 % | 0,046 % | -0,294 % | -0,7 | +0,142 % | +0,3 | -3,3 % | +1,6 % | -0,3 | ne tient pas |
| clôture la plus basse de 8 jours, retournement, actions | 908 | -1,747 % | 0,279 % | -2,477 % | -2,0 | -2,329 % | -1,7 | -21,7 % | -18,8 % | -2,6 | perd même sans frais |
| sans condition de jours, retournement, marchés de la source | 506 | -0,191 % | 0,043 % | -0,660 % | -3,3 | +0,235 % | +0,9 | -15,0 % | +4,3 % | -2,1 | ne tient pas |
| sans condition de jours, retournement, tous les marchés | 3127 | -0,375 % | 0,286 % | -0,995 % | -2,1 | -0,868 % | -1,2 | -13,5 % | -14,5 % | -2,4 | perd même sans frais |
| sans condition de jours, retournement, crypto | 729 | -0,311 % | 0,508 % | -1,491 % | -0,6 | -1,353 % | -0,9 | -25,6 % | -23,9 % | -1,0 | perd même sans frais |
| sans condition de jours, retournement, indices | 506 | -0,191 % | 0,043 % | -0,660 % | -3,3 | +0,235 % | +0,9 | -15,0 % | +4,3 % | -2,1 | ne tient pas |
| sans condition de jours, retournement, actions | 1892 | -0,449 % | 0,265 % | -0,995 % | -2,0 | -0,728 % | -1,0 | -18,5 % | -11,3 % | -2,3 | perd même sans frais |
| plus bas de 8 jours, achats seuls, marchés de la source | 108 | +0,955 % | 0,042 % | -0,242 % | -0,3 | +0,847 % | +1,7 | -1,1 % | +3,7 % | -1,4 | ne tient pas |
| plus bas de 8 jours, achats seuls, tous les marchés | 636 | +4,207 % | 0,296 % | +2,231 % | +1,3 | +3,105 % | +1,2 | +6,2 % | +10,5 % | -1,3 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, crypto | 145 | +9,538 % | 0,529 % | +10,139 % | +1,2 | +3,350 % | +0,4 | +47,4 % | +11,1 % | +0,2 | trop peu de trades |
| plus bas de 8 jours, achats seuls, indices | 108 | +0,955 % | 0,042 % | -0,242 % | -0,3 | +0,847 % | +1,7 | -1,1 % | +3,7 % | -1,4 | ne tient pas |
| plus bas de 8 jours, achats seuls, actions | 383 | +3,106 % | 0,279 % | +1,183 % | +0,8 | +3,569 % | +1,9 | +4,5 % | +11,9 % | -2,3 | positive, sous la barre |
| plus bas de 8 jours, ventes seules, marchés de la source | 110 | -0,676 % | 0,042 % | -0,240 % | -0,4 | -1,787 % | -1,9 | -1,2 % | -8,1 % | +0,6 | perd même sans frais |
| plus bas de 8 jours, ventes seules, tous les marchés | 638 | -4,666 % | 0,297 % | -3,257 % | -1,4 | -7,810 % | -2,3 | -9,1 % | -26,6 % | -0,3 | perd même sans frais |
| plus bas de 8 jours, ventes seules, crypto | 146 | -3,109 % | 0,511 % | +0,685 % | +0,1 | -6,378 % | -1,0 | +3,0 % | -21,6 % | +0,1 | trop peu de trades |
| plus bas de 8 jours, ventes seules, indices | 110 | -0,676 % | 0,042 % | -0,240 % | -0,4 | -1,787 % | -1,9 | -1,2 % | -8,1 % | +0,6 | perd même sans frais |
| plus bas de 8 jours, ventes seules, actions | 382 | -6,410 % | 0,288 % | -4,964 % | -2,7 | -10,674 % | -2,3 | -18,6 % | -36,0 % | -0,8 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, marchés de la source | 328 | +0,084 % | 0,041 % | +0,060 % | +0,5 | -0,225 % | -0,9 | +0,9 % | -2,7 % | +0,9 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, tous les marchés | 1928 | -0,882 % | 0,283 % | -0,552 % | -1,2 | -2,521 % | -2,6 | -4,7 % | -25,5 % | -2,4 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, crypto | 438 | -2,047 % | 0,511 % | -2,091 % | -0,7 | -3,248 % | -1,7 | -27,0 % | -32,2 % | -1,7 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, indices | 328 | +0,084 % | 0,041 % | +0,060 % | +0,5 | -0,225 % | -0,9 | +0,9 % | -2,7 % | +0,9 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, actions | 1162 | -0,716 % | 0,266 % | -0,407 % | -1,3 | -2,585 % | -1,9 | -4,6 % | -25,7 % | -1,8 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, MU (un des trois meilleurs marchés à la sélection) | 151 | -1,709 % | 0,071 % | +0,936 % | +2,4 | -10,374 % | -1,0 | +13,4 % | -98,6 % | -0,6 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, NL25 (un des trois meilleurs marchés à la sélection) | 182 | +0,200 % | 0,009 % | +0,189 % | +1,3 | +0,050 % | +0,2 | +3,1 % | +0,7 % | +2,4 | positive, sous la barre |
| plus bas de 8 jours, sortie à la première ouverture gagnante, AMZN (un des trois meilleurs marchés à la sélection) | 143 | +0,432 % | 0,110 % | +0,430 % | +1,3 | -0,163 % | -0,2 | +5,7 % | -1,6 % | +2,2 | ne tient pas |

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

### Veille d'annonce de la Fed

Source : David Lucca et Emanuel Moench (Fed de New York, Journal of Finance 2015) ; Kurov, Wolfe et Gilbert pour la suite (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html). 1994 à mars 2011, 131 réunions programmées : +0,49 % par annonce de 14 h la veille à 14 h (Sharpe 1,14), Sharpe 0,84 de clôture à clôture ; 0,29 à 0,52 % sur le DAX, le FTSE 100 et le CAC 40. Kurov, Wolfe et Gilbert : +0,05 % d'avril 2011 à 2019 (70 annonces), +0,09 % sur 2016-2019. Sans frais.

Règle codée : achat à la clôture du jour de bourse qui précède chaque annonce programmée de la Fed (8 par an, liste de federalreserve.gov, sans les réunions d'urgence), vente à la clôture du jour de l'annonce : la version « clôture à clôture » de l'étude. Sans stop ni filtre. Sur les bougies du courtier la clôture est à minuit UTC, après l'annonce de 14 h (New York) : la tenue prend aussi la réaction à l'annonce, pour les indices européens comme pour les américains. Sur les bougies de séance la clôture est celle de la bourse : deux heures après l'annonce pour les indices américains (comme dans l'étude), avant l'annonce pour les européens, qui mesurent alors la seule attente. Un jour où la bourse du marché est fermée ne compte pas (le courtier cote quand même). Contrôle : le même achat d'un jour, tous les autres jours. Coupe de l'étude selon la volatilité : faute de VIX, la volatilité des 20 derniers jours est comparée à sa médiane des 250 derniers jours (seuil de notre choix).

Relecture de la source : les deux études ont été lues (les 100 000 premiers caractères du rapport de la Fed) ; rien n'a été vérifié après 2019.

Pas encore mesurée sur ces cours.

### Veille d'annonce de la Fed, de 14 h à 14 h

Source : David Lucca et Emanuel Moench (Fed de New York, Journal of Finance 2015) ; Kurov, Wolfe et Gilbert pour la suite (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html). 1994 à mars 2011 : +0,49 % par annonce de 14 h la veille à 14 h, t au-dessus de 4,5, Sharpe 1,14. Kurov, Wolfe et Gilbert : +0,05 % d'avril 2011 à 2019, +0,09 % sur 2016-2019 (20 annonces). Sans frais.

Règle codée : heures de New York, indices américains. Achat à 14 h le jour de bourse qui précède une annonce programmée, vente à 14 h le jour de l'annonce : les heures de l'étude, écrites quand le communiqué sortait à 14 h 15. Il sort à 14 h depuis 2013 : la vente se fait au dernier cours d'avant 14 h. Deuxième réglage (adaptation du collecteur, absente de l'étude) : vente un quart d'heure avant l'annonce, à 13 h 45 sur les cours à la minute (bougies de 15 minutes), à 13 h 30 sur les bougies de 30 minutes, qui n'ont pas de clôture à 13 h 45. Troisième (fenêtre de Kurov, Wolfe et Gilbert après 2011) : achat à l'ouverture de la bourse la veille (9 h 30), même vente. Sans stop ni filtre.

Relecture de la source : les deux études ont été lues (les 100 000 premiers caractères du rapport de la Fed) ; rien n'a été vérifié après 2019.

Pas encore mesurée sur ces cours.

### Tournant du mois

Source : Lakonishok et Smidt (1988), McConnell et Xu (Financial Analysts Journal 2008), Quantpedia, Quantseeker (2025) (https://quantpedia.com/strategies/turn-of-the-month-in-equity-indexes). McConnell et Xu, 1926-2005 : +0,15 % par jour sur les quatre jours du tournant, à peu près zéro les autres jours ; présent dans 31 pays sur 35. Quantseeker 2025 (0,05 % de frais par ordre) : la fenêtre classique n'est plus significative sur les ETF américains ; la fenêtre large l'est encore sur la plupart des ETF d'actions (0,05 à 0,12 % par jour), mais rapporte moins par an que l'indice gardé.

Règle codée : chaque indice sur ses propres jours de bourse. Fenêtre classique : achat à la clôture de l'avant-dernier jour de bourse du mois, vente à la clôture du troisième jour de bourse du mois suivant (le dernier jour et les trois premiers). Fenêtre large d'Etula et al., reprise par Quantseeker : achat à la clôture du cinquième jour avant la fin du mois, même vente (les quatre derniers jours et les trois premiers, 7 jours). Sans stop ni filtre. Contrôle : chacun des jours hors de la fenêtre classique, acheté à la clôture précédente et vendu à sa clôture. Le rang d'un jour dans son mois vient des dates des bougies, jamais des cours. Clôture : minuit UTC sur les bougies du courtier, clôture de la bourse sur les bougies de séance. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : confirmé par deux relectures ; l'article de McConnell et Xu n'a été lu que par son résumé, les chiffres de Quantseeker sont dans des images.

Pas encore mesurée sur ces cours.

### Semaines paires du cycle de la Fed

Source : Anna Cieslak, Adair Morse et Annette Vissing-Jorgensen (Journal of Finance 2019) (https://stern.nyu.edu/sites/default/files/assets/documents/cycle_paper_cieslak_morse_vissingjorgensen.pdf). 1994-2013, rendement moyen sur 5 jours au-delà du taux sans risque : +0,57 % (semaine 0), +0,30 % (semaine 2), +0,42 % (semaine 4), +0,61 % (semaine 6) ; de 0 à -0,17 % les semaines impaires. Rester dehors les semaines impaires : Sharpe 0,8 contre 0,4 pour l'indice gardé. Sans frais.

Règle codée : jour 0 : le jour d'une annonce programmée de la Fed ; les jours se comptent en jours de bourse et le compte repart à chaque réunion. Achat à la clôture des jours -2, 8, 18 et 28, vente à la clôture des jours 3, 13, 23 et 33 : acheteur les semaines 0 (jours -1 à 3), 2 (9 à 13), 4 (19 à 23) et 6 (29 à 33), dehors le reste du temps. Dès la clôture du jour -2 d'une réunion, c'est son compte qui joue. Sans stop ni filtre. Chaque semaine paire est aussi jouée seule : la semaine 0 contient la veille de Fed, les semaines 2, 4 et 6 sont la part indépendante. Contrôle : chaque jour des semaines impaires (1, 3, 5), acheté à la clôture précédente et vendu à sa clôture. DE40, EU50 et UK100 sont une extension, hors de la source. Clôture : minuit UTC sur les bougies du courtier, clôture de la bourse sur les bougies de séance. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : définition des semaines, les huit moyennes et le Sharpe de 0,8 contre 0,4 confirmés ; le tableau de la stratégie et les indices étrangers étaient dans la fin non lue du PDF ; aucune reprise après 2013.

Pas encore mesurée sur ces cours.

### Veille de jour férié

Source : Hansen et Lunde (« Testing the significance of calendar effects »), résumés par Quantpedia (https://quantpedia.com/strategies/pre-holiday-effect). Dow Jones 1896-2002 : +0,239 % en moyenne le dernier jour de bourse avant un jour férié, environ 2,4 % par an sur une dizaine de trades.

Règle codée : achat à la clôture de l'avant-veille, vente à la clôture du dernier jour de bourse avant chaque jour férié de la liste de la source : nouvel an, Martin Luther King, Presidents' Day, vendredi saint, Memorial Day, 4 juillet, fête du travail, jour des élections, Thanksgiving, Noël (jours de fermeture de la bourse de New York). Le jour des élections n'est plus un jour de fermeture depuis 1984 et la source ne dit pas quelles années compter : il est joué chaque année (le mardi qui suit le premier lundi de novembre), et la règle est rejouée sans lui. Juneteenth, fermé depuis 2022, n'est pas dans la liste de la source. Sans stop ni filtre. Contrôle : le même achat d'un jour, tous les autres jours. Clôture : minuit UTC sur les bougies du courtier, clôture de la bourse sur les bougies de séance. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : confirmé sur la page Quantpedia ; l'étude n'a été lue que par son résumé, son échantillon s'arrête en 2002 et aucune reprise n'a été trouvée.

Pas encore mesurée sur ces cours.

### Veille de jour férié, version pétrole

Source : Quantpedia (note du 14 octobre 2024) (https://quantpedia.com/pre-holiday-effect-in-commodities/). ETF pétrole USO (depuis 2006) et essence UGA (depuis 2008), jusqu'en août 2024 : courbe décrite comme montant régulièrement ; aucun chiffre dans le texte, pas de frais.

Règle codée : achat à la clôture du cinquième jour de bourse avant un jour férié américain, vente à la clôture du dernier jour de bourse avant (4 jours tenus). Neuf fêtes, jours de fermeture complète de la bourse de New York : nouvel an, Martin Luther King, Presidents' Day, Memorial Day, Juneteenth (depuis 2022), 4 juillet, fête du travail, Thanksgiving, Noël. Les jours de bourse sont ceux de New York, où cote l'ETF de la source ; notre pétrole est un CFD sur le contrat à terme, pas cet ETF. Sans stop ni filtre. Contrôle : les autres jours, en tenues de 4 jours mises bout à bout. Clôture : minuit UTC sur les bougies du courtier, clôture de la bourse sur les bougies de séance. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : confirmé sur la page Quantpedia : tous les chiffres sont dans des images, aucun frais compté.

Pas encore mesurée sur ces cours.

### Semaine d'expiration des options

Source : Chris Stivers et Licheng Sun (Journal of Banking & Finance 2013), résumés par Quantpedia (https://quantpedia.com/strategies/option-expiration-week-effect). Actions du S&P 100, 1988-2010 : +0,528 % en moyenne la semaine du troisième vendredi du mois, environ 6,3 % par an pour 12 semaines (estimation de Quantpedia, sans frais) ; la semaine du quatrième vendredi est un peu faible.

Règle codée : achat à la clôture du dernier jour de bourse avant la semaine du troisième vendredi du mois, vente à la clôture du dernier jour de bourse de cette semaine (le vendredi d'expiration, le jeudi quand c'est un vendredi saint). La source achète les actions du S&P 100 : nous jouons les indices américains de grandes valeurs. Elle ne donne pas les heures : « rendement de la semaine » est lu de la clôture du vendredi à celle du vendredi suivant. Aussi jouée : la semaine d'après (celle du quatrième vendredi). Sans stop ni filtre. Contrôle : le même achat d'un jour, tous les jours hors de la semaine d'expiration. Clôture : minuit UTC sur les bougies du courtier, clôture de la bourse sur les bougies de séance. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : classique ajouté de mémoire puis contrôlé en ligne le 15 décembre 2026 : résumé de l'étude (RePEc) et page Quantpedia lus, l'étude elle-même non ouverte.

Pas encore mesurée sur ces cours.

### Indice américain de 1 h 30 à 3 h 30, heure de New York

Source : Nina Boyarchenko, Lars Larsen et Paul Whelan (Réserve fédérale de New York, « The Overnight Drift ») ; Oleg Bondarenko et Dmitriy Muravyev, résumés par Alpha Architect (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf). Contrat E-mini S&P 500, 1998-2020 : de 2 h à 3 h, +1,48 point de base par nuit (t de 7,1). Sharpe avant puis après frais : 2 h à 3 h, 1,1 puis -0,5 ; 1 h 30 à 3 h 30, 1,3 puis 0,3 ; 1 h 30 à 3 h 30 seulement après des ventes en fin de séance, 1,8 puis 1,1. Les auteurs : sans condition, « pas rentable en pratique ». Bondarenko et Muravyev, 2004-2018 : de 23 h 30 à 3 h 30, 7,6 % par an, Sharpe 1,67.

Règle codée : bougies de 15 minutes, heure de New York, sans stop : achat à l'ouverture de la bougie de 1 h 30, vente à l'ouverture de celle de 3 h 30, toutes les nuits cotées. Autres fenêtres des sources : 2 h à 3 h, et 23 h 30 à 3 h 30. Version conditionnelle : la source mesure le sens des ordres de 15 h 15 à 16 h 15, que nous n'avons pas ; à la place (notre hypothèse) la nuit n'est jouée que si l'indice a baissé de 15 h 15 à 16 h 15 lors de la dernière séance, datant de trois jours au plus ; second remplaçant : la séance de 9 h 30 à 16 h a clôturé sous son ouverture. Le filtre de Bondarenko et Muravyev (hausse du VIX) n'est pas codable. L'US Tech 100 est une extension.

Relecture de la source : deux relectures (les 100 000 premiers caractères du rapport de la Fed, les deux résumés d'Alpha Architect) ; échantillons arrêtés en 2018 et 2020.

Pas encore mesurée sur ces cours.

### Zone de bruit : garder la nuit les achats encore ouverts à la clôture

Source : Concretum Group (Carlo Zarattini), « Breaking the Rules of Intraday Trading », 26 mars 2026 (https://concretumgroup.com/breaking-the-rules-of-intraday-trading/). SPY, janvier 2006 à janvier 2026, sans frais. Achats vendus à la clôture : 7,3 % par an (Sharpe 0,76) ; gardés jusqu'à l'ouverture suivante : 13,4 % (0,97). Les ventes se dégradent la nuit (6,3 % à 1,5 %). Version mixte (achats gardés, ventes fermées) : environ 20 % par an, Sharpe 1,07, pire baisse -34,1 %.

Règle codée : notre règle de zone de bruit (fast/rules.py, réglages du bot sur l'US Tech 100 : bougies de 30 minutes, 14 jours, position coupée dès que le cours rentre dans la zone), entrées inchangées. Seul ajout, celui de la source : un achat encore ouvert pendant la dernière bougie n'est pas vendu à la clôture mais à l'ouverture de la séance suivante ; les ventes sont rachetées à la clôture. Un vendredi gardé paie trois nuits. Contrôles : tout fermé à la clôture (la règle du bot), et le miroir, ventes gardées la nuit, que la source dit perdant. Rejouée avec la sortie du bot sur l'Allemagne 40 (position tenue jusqu'à la fin de séance). Ce qui s'écarte : le signal de la source (bandes d'ATR autour de l'ouverture, sortie au retour à l'ouverture) n'est pas publié en entier et n'est pas recodé, c'est notre signal qui est joué ; ni dosage par la volatilité ni levier ; l'US 500 et l'Allemagne 40 sont des extensions.

Relecture de la source : date, marché, période et chiffres conformes ; le multiple d'ATR, sa durée et la taille des bougies ne sont pas publiés ; résultats du vendeur, sans frais.

Pas encore mesurée sur ces cours.

### Indice européen acheté en fin de séance, vendu à l'ouverture

Source : Andrea Unger (Unger Academy, stratégie « bias » sur le DAX) ; contrôles de Rene Berteit (stock3) et d'une note de STOXX (https://ungeracademy.com/blog/trading-dax-futures-eur122-000-in-2-years-with-these-strategies-explanation-rules). Unger, un contrat DAX : 173 trades depuis avril 2021, 56 % de gagnants, plus de 38 000 euros. stock3 : 4 499 nuits, environ 0,034 % brut par nuit, « pas utilisable tel quel ». STOXX, EURO STOXX 50, 2016-2025 : la nuit +12,9 % par an, la journée -4,3 % ; la nuit moins 2 points de base par jour, 7,3 %, sous l'indice gardé.

Règle codée : achat seul, chaque jour coté, sans stop ni filtre. À la minute (bougies de 15 minutes) : achat à 17 h 15, vente à 9 h le jour coté suivant, heure de Francfort (fuseau supposé, la source n'en donne pas). Bougies de 30 minutes, séance seule : 17 h 15 n'existe pas, l'achat se fait à la clôture de la séance (17 h 30) et la vente à l'ouverture de la séance suivante (9 h). Second réglage : achat à 17 h. L'US 500 et l'US Tech 100 servent de contrôle : achat à la clôture de 16 h (15 h 30 pour le second réglage), vente à l'ouverture de 9 h 30, heure de New York. Un vendredi paie trois nuits. Les jours fériés ne sont pas retirés.

Relecture de la source : entrée à 17 h 15 et sortie à 9 h confirmées ; le gain moyen par trade d'Unger ne colle pas avec ses totaux et sa phrase sur les frais se contredit.

Pas encore mesurée sur ces cours.

### Or acheté la nuit

Source : Istvan Oldemar Schuch Schuch (blog MQL5, 6 novembre 2026) ; mining.com (SK Options Trading) ; Quantified Strategies (https://www.mql5.com/en/blogs/post/779464). MQL5, or, 2011 à octobre 2026, écart et financement payés : 2 489 trades, +2,74 points de base par trade (t de 2,86) ; +0,07 jusqu'à mi-2020, +5,49 ensuite ; +1,56 avec le dimanche soir. Quantified Strategies, clôture à ouverture : environ +0,04 % par nuit, « sans doute pas jouable après frais ». mining.com, 2001-2010, sans frais : du fixing de l'après-midi à celui du matin, +947 %.

Règle codée : achat seul, sans stop, à l'ouverture des bougies de 30 minutes. Ligne principale (MQL5) : achat à 18 h, heure de New York, les lundi, mardi, mercredi et jeudi, vente à 3 h. Le même avec le dimanche soir. Fixings de Londres : achat à 15 h, vente à 10 h 30 le jour coté suivant, et le miroir de mining.com, vente à 10 h 30 rachetée à 15 h. Clôture à ouverture de la bourse : achat à 16 h, vente à 9 h 30, heure de New York. Contrôle : la journée, achat à 3 h, vente à 16 h 30. Un vendredi gardé paie trois nuits. Nos cours commencent en 2024, dans la période où la source dit que la règle marche : ce n'est pas un contrôle indépendant. L'argent est une extension.

Relecture de la source : chiffres conformes dans toutes les sources ; le résultat de MQL5 est un survivant parmi environ 49 000 essais, avec des jours choisis après coup, nul pendant ses neuf premières années.

Pas encore mesurée sur ces cours.

### Bitcoin au plus haut de 10 jours

Source : Quantpedia : Padysak et Vojtko (mars 2022), relu par Beluska (septembre 2024) (https://quantpedia.com/trend-following-and-mean-reversion-in-bitcoin/). Règle du plus haut ou du plus bas de 10 jours, novembre 2015 à février 2022, sans frais : 98,4 % par an, volatilité 47,8 %, pire baisse -37,7 %. Relecture de février 2022 à août 2024 : la règle du plus haut « tient toujours », 20 jours mieux que 10, celle du plus bas a échoué.

Règle codée : à la clôture de la bougie du jour (minuit UTC ; 18 h à New York sur les bougies refaites) : si cette clôture est la plus haute des 10 dernières, celle du jour comprise, le bitcoin est tenu jusqu'à la clôture suivante, sinon rien. Tant que la condition tient, la position reste ouverte. Sans stop. Aussi sur 20 jours. La formule de la source est dans une image : 10 clôtures, celle du jour comprise, est notre lecture. L'ether est une extension.

Relecture de la source : règles, dates et chiffres confirmés par deux relectures ; les chiffres de la règle du plus haut seule sont dans des images ; aucun frais.

Pas encore mesurée sur ces cours.

### Bitcoin au plus haut de 10 jours, tenu quand la bourse de New York est fermée

Source : Quantpedia : Dujava (novembre 2024), d'après Padysak et Vojtko (https://quantpedia.com/how-to-profitably-trade-bitcoins-overnight-sessions/). Hors échantillon depuis octobre 2021 : « plus de 35 % » pour une pire baisse d'environ -12 %, sans frais. Les trois nuits de la variante finale ont été choisies après avoir vu les résultats.

Règle codée : un jour où la bourse de New York ouvre, à 16 h : achat si le cours du bitcoin à 16 h est le plus haut des dix derniers relevés de 16 h (un par jour, week-ends compris, celui du jour compris) ; vente à 10 h le jour de bourse suivant (la source compte la séance de 10 h à 16 h). Un vendredi est donc tenu jusqu'au lundi, et un jour férié de la bourse est traversé (calendrier de NYSE en dur ; les clôtures avancées à 13 h sont ignorées). Sans stop. La source ne dit pas comment mesurer le plus haut de 10 jours en cours de journée : seconde lecture, le cours de 16 h est le plus haut des cours de demi-heure des 240 dernières heures. Variante finale de la source : seulement les nuits du vendredi, du lundi et du mardi. Vente à 9 h 30, l'ouverture réelle de la bourse. Contrôle : toutes les nuits, sans condition. L'ether est une extension.

Relecture de la source : règles et chiffres confirmés par deux relectures ; le chiffre hors échantillon tient en une phrase vague, aucun frais.

Pas encore mesurée sur ces cours.

### Rebond des perdants de la nuit entre indices

Source : Pasquale Della Corte, Robert Kosowski et Tianyu Wang (« Market Closure and Short-Term Reversal », 2015), résumé par CXO Advisory ; rejoué par Quant Returns (https://www.cxoadvisory.com/technical-trading/overnightintraday-return-reversal-trading/). Actions américaines, 1993-2014, sans frais : 1,68 % par jour, Sharpe de 24 (des chiffres qui sentent l'effet du premier cours coté). Paniers d'ETF de secteurs, 2007-2025 : 0,13 à 0,29 % par jour brut. Aucun chiffre lisible pour les indices.

Règle codée : trois paniers joués séparément : les quatre indices américains, les quatre européens, les huit actions. Chaque jour à l'ouverture de la séance : rendement de nuit de chaque marché (ouverture contre clôture de la veille) moins la moyenne du panier ; chaque marché est pesé par l'opposé de cet écart (les perdants de la nuit sont achetés, les gagnants vendus), le tout ramené à 100 % d'achats et 100 % de ventes ; tout est fermé à la clôture du jour. Sans stop ni filtre. Le signal lit l'ouverture qui sert aussi de prix d'entrée : la règle est rejouée avec une entrée à l'ouverture de la deuxième bougie de 30 minutes. Un jour n'est joué que si tout le panier cote ce jour-là et la veille. Les actions sont une extension (c'est le résultat le plus fort de l'étude).

Relecture de la source : règle, poids et périodes conformes ; l'étude elle-même n'a pas été ouverte, rien après frais.

Pas encore mesurée sur ces cours.

### Écart du week-end à contre-pied (devises et or)

Source : EarnForex (« Forex Gap Strategy ») ; FXNX (« Forex Weekend Gap Size: 500 Sunday Opens and Their Fill Rates ») (https://www.earnforex.com/forex-strategy/forex-gap-strategy). EarnForex : 1 612 pips en sept semaines sur le GBP/JPY (mai 2010), six signaux bons sur sept, rien d'autre. FXNX (https://fxnx.com/en/blog/forex-weekend-gap-size-500-sunday-opens-their-fill-rates) : 73 % des écarts comblés en 24 heures, 85 % sous un demi-ATR, 28 % au-dessus de 0,75 ATR ; aucun résultat de trading.

Règle codée : classique ajouté, deux sources en ligne. Écart : première cotation de la semaine contre la dernière du vendredi. EarnForex (ligne principale) : si l'écart vaut au moins 5 fois l'écart achat-vente moyen des cinq derniers jours, position contre l'écart à la reprise, ni stop ni objectif, fermée à la dernière clôture de la semaine. FXNX : écart entre 0,2 et 0,5 fois l'ATR(14) des journées, entrée contre l'écart, objectif à la clôture du vendredi, stop à 1,2 fois la distance entre l'entrée et cet objectif ; la source attend 35 à 45 minutes après la reprise : ici l'ouverture de la deuxième bougie de 30 minutes, si l'écart n'est pas déjà comblé ; elle ne donne pas de sortie au temps : fin de la première journée (notre choix, c'est sa fenêtre de 24 heures). Sur les bougies journalières, la reprise du dimanche est l'ouverture de la bougie du lundi, l'entrée FXNX se fait à cette ouverture, et l'écart achat-vente compté est l'habituel, plus étroit que celui de la reprise : ces lignes sont flattées. EarnForex recommande le GBP/JPY, que nous n'avons pas ; l'or est une extension.

Relecture de la source : règles lues en ligne le 15 décembre 2026 ; aucune des deux pages ne publie de test sérieux.

Pas encore mesurée sur ces cours.

### Plage asiatique des devises à contre-pied

Source : article MQL5 n° 4102, « Night trading during the Asian session: How to stay profitable » (robot BollingerBandsForFlat) (https://www.mql5.com/en/articles/4102). EUR/USD en bougies de 30 minutes, du 1er janvier au 3 novembre 2017, dépôt de 100 : +152 % en cours reconstruits, +48 % en cours réels, réglages optimisés sur cette même période.

Règle codée : classique ajouté. Bougies de 30 minutes, bandes de Bollinger à 2 écarts-types calculées sur les bougies closes. Ligne principale, réglages optimisés de l'article : bandes de 11 bougies, de 1 h à 11 h à Moscou (22 h à 8 h UTC), tous les jours sauf le mardi ; vente quand le cours touche la bande haute, achat sur la bande basse, objectif à 12 pips, stop à 14 pips, tout est fermé à la fin de la fenêtre. Ce qui s'écarte : l'article déclenche au marché quand le cours acheteur dépasse la bande d'environ 0,1 pip, ici un ordre à cours limité sur la bande ; son retournement sur signal inverse n'est pas repris ; le fuseau de son serveur n'est pas dit, Moscou est supposé. Second réglage, les conventions usuelles de ce genre de robot (de mémoire, sans source fiable) : bandes de 20 bougies, de minuit à 6 h GMT, objectif à la moyenne mobile, stop à 25 pips ; ces conventions parlent de bougies de 5 ou 15 minutes, jouées ici à 30 minutes. L'article juge l'EUR/USD le plus adapté ; GBP/USD et USD/JPY sont des extensions.

Relecture de la source : règle lue en ligne le 15 décembre 2026 ; dix mois de test, sur la période qui a servi à régler le robot.

Pas encore mesurée sur ces cours.
