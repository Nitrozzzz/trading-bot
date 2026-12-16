# Techniques de traders trouvées en ligne, mises en règles et mesurées

Des techniques décrites par des traders, des auteurs et des comptes suivis sur les réseaux, cherchées sur Internet le 15 décembre 2026, chacune codée avec les réglages de sa source puis jouée sur nos cours Capital.com. Ce fichier est écrit par `python -m fast.traders`. Aucun ordre n'est passé.

## Comment lire

Tout est compté comme en direct : écart achat-vente payé à l'entrée et à la sortie, nuits financées, une position à la fois par marché. Quand une bougie touche à la fois le stop et l'objectif, le stop passe. « Brut » : résultat moyen d'un trade sans aucuns frais. « Net » : après frais. « Par an » : somme des nets sur un an, par marché, sans levier. Sur les bougies journalières, l'écart compté est celui que le courtier cote aujourd'hui à minuit UTC, appliqué à toute la période : les premières années en sont un peu flattées.

Les bougies journalières du courtier ne sont pas les mêmes sur toute la période : jusqu'à fin 2018 pour la plupart des marchés (fin 2023 pour l'Allemagne 40) ce sont des bougies de séance, ensuite elles vont de minuit à minuit UTC et leur clôture tombe en soirée à New York. Une règle « à la clôture » ne mesure donc pas tout à fait la même chose avant et après ; les bougies du jour refaites sur la séance (trois ans) servent de recoupement.

Une ligne est retenue si elle gagne sur la période de sélection avec un t d'au moins 3 (30 jours de trades au moins), puis confirmée si elle gagne encore sur la période de contrôle, que la sélection n'a pas vue, avec un t d'au moins 2 (15 jours au moins). « t hors marché » : le même calcul une fois retiré ce qu'aurait rapporté le simple fait d'être dans le marché aussi longtemps, dans le même sens. Sous 2, une ligne qui gagne est « portée par le marché » : acheter un indice qui monte gagne quelle que soit la règle. « Gagne aussi au contrôle, trop court pour compter » : le contrôle va dans le même sens mais sur trop peu de semaines pour valoir confirmation.

Pourquoi une ligne perd : « perd même sans frais » (l'idée ne donne rien), « perd, mangée par les frais » (elle gagne avant l'écart achat-vente et les nuits, plus après), « ne tient pas » (elle gagne sur une période et perd sur l'autre).

La « ligne principale » d'une technique réunit les marchés pour lesquels sa source la donne, avec les réglages de la source. Les autres lignes (autres marchés, autres réglages cités par la source) sont des essais de plus : sur plusieurs centaines de lignes, quelques-unes passent la barre par hasard, le rapport dit combien.

Les adaptations : chaque règle est aussi mesurée dans un seul contexte à la fois, connu avant le trade (marché au-dessus ou au-dessous de sa moyenne 200 jours la veille, marché calme ou agité par rapport à son habitude, achats seuls, ventes seules). Le contexte est choisi sur la période de sélection et jugé sur le contrôle, comme le reste.

## Bougies journalières du courtier (douze ans)

25 marchés. Sélection du 11/12/2014 au 01/01/2023, contrôle du 01/01/2023 au 06/12/2026. 30 techniques, 2315 lignes mesurées, 1792 avec assez de jours pour être jugées. Retenues : 24 (le hasard seul en donnerait environ 2,4). Confirmées : 5 (pour 0,5 attendue par hasard).

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Bitcoin au plus haut de 10 jours | 427 | +1,028 % | 0,068 % | +1,099 % | +2,4 | +0,329 % | +1,0 | +39,5 % | +12,7 % | +1,5 | positive, sous la barre |
| Bougies japonaises avec filtre de tendance | 192 | +1,758 % | 0,296 % | +2,571 % | +2,1 | -0,196 % | -0,1 | +4,8 % | -0,7 % | -2,1 | ne tient pas |
| Veille de jour férié | 476 | +0,179 % | 0,009 % | +0,163 % | +1,7 | +0,097 % | +1,1 | +1,6 % | +1,0 % | +1,3 | positive, sous la barre |
| Mardi de rebond | 1300 | +0,107 % | 0,014 % | +0,116 % | +1,6 | -0,037 % | -0,4 | +2,7 % | -0,7 % | +0,4 | ne tient pas |
| Ichimoku : sortie du nuage confirmée par les trois signaux | 286 | +13,138 % | 0,044 % | +17,386 % | +1,6 | +0,640 % | +0,4 | +85,4 % | +3,3 % | +1,5 | positive, sous la barre |
| Veille d'annonce de la Fed | 754 | +0,150 % | 0,020 % | +0,158 % | +1,2 | +0,002 % | +0,0 | +1,3 % | +0,0 % | +0,7 | positive, sous la barre |
| Cassure de volatilité de Larry Williams | 12328 | +0,038 % | 0,020 % | +0,026 % | +1,0 | -0,058 % | -1,6 | +3,3 % | -7,4 % | -0,2 | ne tient pas |
| Veille de jour férié, version pétrole | 100 | +0,675 % | 0,047 % | +0,566 % | +1,0 | +0,528 % | +0,8 | +4,7 % | +4,6 % | +0,9 | positive, sous la barre |
| Mardi de rebond, version actions | 611 | +0,843 % | 0,298 % | +0,292 % | +0,9 | +0,664 % | +1,5 | +1,6 % | +6,3 % | -1,0 | positive, sous la barre |
| Écart du week-end à contre-pied (devises et or) | 975 | +0,080 % | 0,008 % | +0,045 % | +0,7 | -0,017 % | -0,2 | +1,2 % | -0,5 % | +0,4 | ne tient pas |
| NR7 acheté à la clôture | 370 | +0,155 % | 0,008 % | +0,064 % | +0,7 | -0,005 % | -0,0 | +2,1 % | -0,1 % | -1,3 | ne tient pas |
| Variantes RSI de Connors | 674 | +0,244 % | 0,019 % | +0,067 % | +0,4 | +0,130 % | +0,9 | +0,4 % | +1,2 % | -0,6 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours | 1363 | +0,078 % | 0,016 % | +0,011 % | +0,2 | +0,078 % | +1,5 | +0,3 % | +2,9 % | +0,0 | positive, sous la barre |
| Jour extérieur de Larry Williams | 309 | +0,106 % | 0,020 % | +0,023 % | +0,2 | +0,137 % | +1,1 | +0,1 % | +0,5 % | +0,0 | positive, sous la barre |
| RSI(2) de Connors | 693 | +0,270 % | 0,019 % | +0,040 % | +0,2 | +0,251 % | +1,7 | +0,3 % | +2,6 % | -0,2 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie | 4470 | +0,086 % | 0,020 % | +0,010 % | +0,2 | +0,082 % | +1,7 | +0,5 % | +3,9 % | -0,1 | positive, sous la barre |
| Semaines paires du cycle de la Fed | 590 | +0,304 % | 0,007 % | +0,028 % | +0,2 | +0,397 % | +1,7 | +0,7 % | +9,8 % | -1,0 | positive, sous la barre |
| TTM Squeeze de John Carter | 1247 | +0,274 % | 0,099 % | +0,039 % | +0,1 | -0,032 % | -0,1 | +0,2 % | -0,2 % | -0,8 | ne tient pas |
| NR7 de Bulkowski : sortie de la figure de 7 jours | 390 | +0,275 % | 0,284 % | +0,113 % | +0,1 | -1,849 % | -0,7 | +0,4 % | -8,4 % | -1,0 | ne tient pas |
| Supertrend (ATR 10, multiplicateur 3) : toujours en position, retournée à chaque signal | 78 | +0,503 % | 0,011 % | -0,135 % | -0,3 | -0,416 % | -0,4 | -0,9 % | -3,1 % | -1,2 | perd, mangée par les frais |
| Double 7 de Connors | 860 | +0,299 % | 0,020 % | -0,147 % | -0,3 | +0,245 % | +1,3 | -1,3 % | +3,0 % | -1,2 | ne tient pas |
| Cassure d'un jour intérieur | 8087 | +0,087 % | 0,091 % | -0,038 % | -0,6 | -0,042 % | -0,6 | -1,0 % | -1,3 % | -1,5 | perd, mangée par les frais |
| Cassure d'une action meneuse après une consolidation serrée (Qullamaggie) | 75 | -0,135 % | 0,207 % | -0,592 % | -0,6 | -0,201 % | -0,2 | -0,4 % | -0,2 % | -1,5 | trop peu de trades |
| Tournant du mois | 1152 | +0,101 % | 0,020 % | -0,134 % | -0,6 | +0,114 % | +0,4 | -1,6 % | +1,4 % | -1,3 | ne tient pas |
| Semaine d'expiration des options | 432 | -0,016 % | 0,006 % | -0,230 % | -0,8 | -0,063 % | -0,2 | -2,8 % | -0,8 % | -2,0 | perd même sans frais |
| IBS entre indices : acheter le plus faible, vendre le plus fort | 12176 | +0,030 % | 0,020 % | -0,006 % | -1,0 | -0,003 % | -0,4 | -0,8 % | -0,4 % | -0,9 | perd, mangée par les frais |
| Smash Day de Larry Williams | 1266 | +0,061 % | 0,034 % | -0,427 % | -1,2 | -0,569 % | -1,4 | -3,0 % | -4,1 % | -0,8 | perd, mangée par les frais |
| NR7 et « stretch » de Crabel | 3677 | -0,055 % | 0,034 % | -0,131 % | -1,7 | -0,248 % | -2,3 | -2,7 % | -5,1 % | -2,9 | perd même sans frais |
| Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 | 800 | -0,415 % | 0,034 % | -0,487 % | -2,2 | -0,641 % | -2,5 | -2,1 % | -3,0 % | -3,3 | perd même sans frais |
| Turtle Soup Plus One | 1541 | -0,171 % | 0,098 % | -0,403 % | -2,4 | -0,170 % | -0,6 | -2,2 % | -1,0 % | -1,5 | perd même sans frais |

### Toutes les lignes retenues sur la sélection, et ce qu'elles ont fait ensuite

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, TPS, achat en quatre fois, AMD | 228 | +0,752 % | 0,018 % | +0,790 % | +4,0 | +0,560 % | +3,1 | +18,7 % | +12,3 % | +3,3 | confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés | 4601 | +0,219 % | 0,022 % | +0,175 % | +3,9 | +0,157 % | +3,0 | +2,5 % | +3,3 % | +1,0 | confirmée, portée par le marché |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, NVDA | 677 | +0,712 % | 0,090 % | +0,589 % | +3,8 | +0,588 % | +2,5 | +34,2 % | +31,6 % | +0,8 | confirmée, portée par le marché |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, US100 | 367 | +0,576 % | 0,006 % | +0,506 % | +3,6 | +0,425 % | +2,9 | +15,7 % | +12,8 % | +2,6 | confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, BTCUSD | 251 | +0,533 % | 0,013 % | +0,561 % | +3,1 | +0,354 % | +3,5 | +13,0 % | +10,4 % | +2,8 | confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 20 jours, tous les marchés | 573 | +2,054 % | 0,075 % | +2,677 % | +4,5 | +0,301 % | +0,7 | +64,3 % | +8,1 % | +3,3 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 20 jours, crypto | 573 | +2,054 % | 0,075 % | +2,677 % | +4,5 | +0,301 % | +0,7 | +64,3 % | +8,1 % | +3,3 | pas confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, SHOP | 214 | +0,309 % | 0,130 % | +0,466 % | +4,3 | -0,398 % | -1,4 | +11,2 % | -8,5 % | -0,4 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, NVDA | 396 | +1,387 % | 0,091 % | +1,380 % | +4,2 | +0,762 % | +1,7 | +47,5 % | +23,7 % | -1,4 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 10 jours, tous les marchés | 791 | +1,548 % | 0,075 % | +1,876 % | +4,2 | +0,337 % | +0,9 | +62,3 % | +11,9 % | +2,7 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 10 jours, crypto | 791 | +1,548 % | 0,075 % | +1,876 % | +4,2 | +0,337 % | +0,9 | +62,3 % | +11,9 % | +2,7 | pas confirmée |
| Mardi de rebond, lundi en baisse et IBS sous 0,5 (hypothèse), SMCI | 135 | +1,792 % | 0,535 % | +1,423 % | +4,1 | +1,001 % | +1,2 | +13,4 % | +15,8 % | +2,4 | pas confirmée |
| Mardi de rebond, lundi en baisse et IBS sous 0,2 (hypothèse), SMCI | 100 | +2,205 % | 0,536 % | +1,445 % | +4,1 | +2,076 % | +1,5 | +12,3 % | +17,5 % | +2,9 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 20 jours, ETHUSD | 263 | +2,889 % | 0,083 % | +4,087 % | +4,0 | +0,091 % | +0,2 | +97,4 % | +2,3 % | +3,0 | pas confirmée |
| Smash Day de Larry Williams, plus bas de 8 jours, sortie à la première ouverture gagnante, EURUSD | 128 | +0,249 % | 0,006 % | +0,245 % | +3,9 | +0,092 % | +1,1 | +2,6 % | +1,1 % | +3,8 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 10 jours, ETHUSD | 364 | +2,158 % | 0,083 % | +2,794 % | +3,7 | +0,346 % | +0,7 | +91,0 % | +11,4 % | +2,5 | pas confirmée |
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

2252 lignes de plus (lots réunis seulement, pas marché par marché), 2002 jugées. Retenues : 30 (environ 2,7 par hasard). Confirmées : 6 (pour 0,7 par hasard).

| Technique, réglage, lot, contexte | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés, ventes seules | 2522 | +0,216 % | 0,021 % | +0,227 % | +5,4 | +0,111 % | +2,1 | +4,4 % | +2,1 % | +8,1 | confirmée |
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses de suite, crypto, marché agité | 160 | +1,989 % | 0,075 % | +2,145 % | +4,2 | +1,208 % | +2,8 | +20,2 % | +11,3 % | +4,3 | confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés, tendance haussière | 4449 | +0,210 % | 0,021 % | +0,175 % | +4,1 | +0,139 % | +2,7 | +2,4 % | +2,8 % | +0,9 | confirmée, portée par le marché |
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto, marché agité | 237 | +0,870 % | 0,015 % | +0,902 % | +3,9 | +0,583 % | +7,8 | +12,2 % | +8,0 % | +3,5 | confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, tous les marchés, marché agité | 3726 | +0,893 % | 0,120 % | +0,599 % | +3,2 | +0,777 % | +3,3 | +7,9 % | +9,8 % | +1,6 | confirmée, portée par le marché |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés, marché agité | 1893 | +0,322 % | 0,024 % | +0,236 % | +3,1 | +0,306 % | +4,5 | +1,4 % | +2,5 % | +2,3 | confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, crypto, marché agité | 106 | +4,000 % | 0,076 % | +5,362 % | +5,6 | +1,159 % | +1,5 | +24,5 % | +7,0 % | +3,7 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 20 jours, tous les marchés, tendance haussière | 386 | +2,571 % | 0,075 % | +3,635 % | +4,5 | +0,093 % | +0,2 | +72,4 % | +1,8 % | +3,4 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 20 jours, crypto, tendance haussière | 386 | +2,571 % | 0,075 % | +3,635 % | +4,5 | +0,093 % | +0,2 | +72,4 % | +1,8 % | +3,4 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, crypto, marché agité | 123 | +2,864 % | 0,076 % | +4,048 % | +4,5 | +0,023 % | +0,0 | +21,1 % | +0,2 % | +1,3 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 10 jours, tous les marchés, tendance haussière | 501 | +2,004 % | 0,075 % | +2,822 % | +4,3 | +0,004 % | +0,0 | +72,6 % | +0,1 % | +2,9 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 10 jours, crypto, tendance haussière | 501 | +2,004 % | 0,075 % | +2,822 % | +4,3 | +0,004 % | +0,0 | +72,6 % | +0,1 % | +2,9 | pas confirmée |
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source, ventes seules | 1833 | +0,183 % | 0,021 % | +0,212 % | +4,2 | +0,058 % | +1,0 | +4,1 % | +1,1 % | +6,4 | pas confirmée |
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, indices, ventes seules | 1833 | +0,183 % | 0,021 % | +0,212 % | +4,2 | +0,058 % | +1,0 | +4,1 % | +1,1 % | +6,4 | pas confirmée |
| Variantes RSI de Connors, RSI-25, achat en deux fois, crypto, marché agité | 101 | +2,423 % | 0,038 % | +2,381 % | +3,9 | +1,621 % | +4,4 | +14,7 % | +8,7 % | +2,5 | gagne aussi au contrôle, trop court pour compter |
| Cassure de volatilité de Larry Williams, k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), tous les marchés, ventes seules | 7342 | +0,149 % | 0,021 % | +0,143 % | +3,9 | +0,075 % | +1,4 | +8,1 % | +4,1 % | +7,1 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, crypto, marché agité | 449 | +1,202 % | 0,075 % | +1,525 % | +3,7 | +0,388 % | +0,9 | +27,7 % | +9,5 % | +2,8 | pas confirmée |
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières, ventes seules | 460 | +0,408 % | 0,029 % | +0,377 % | +3,6 | +0,320 % | +1,8 | +7,6 % | +5,8 % | +5,1 | pas confirmée |
| Cassure de volatilité de Larry Williams, k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source, ventes seules | 5465 | +0,136 % | 0,020 % | +0,150 % | +3,6 | +0,043 % | +0,6 | +8,7 % | +2,4 % | +6,1 | pas confirmée |
| Cassure de volatilité de Larry Williams, k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), indices, ventes seules | 5465 | +0,136 % | 0,020 % | +0,150 % | +3,6 | +0,043 % | +0,6 | +8,7 % | +2,4 % | +6,1 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, A exécutée à l'ouverture suivante, crypto, marché agité | 469 | +1,106 % | 0,075 % | +1,454 % | +3,5 | +0,274 % | +0,7 | +27,3 % | +7,1 % | +1,7 | pas confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, actions, tendance haussière | 1270 | +0,356 % | 0,056 % | +0,319 % | +3,4 | +0,211 % | +1,4 | +3,6 % | +4,2 % | -0,1 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 20 jours, tous les marchés, marché calme | 354 | +1,926 % | 0,075 % | +2,179 % | +3,3 | +0,852 % | +1,4 | +33,7 % | +14,0 % | +2,6 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 20 jours, crypto, marché calme | 354 | +1,926 % | 0,075 % | +2,179 % | +3,3 | +0,852 % | +1,4 | +33,7 % | +14,0 % | +2,6 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, crypto, marché agité | 295 | +2,371 % | 0,076 % | +2,617 % | +3,3 | +1,088 % | +1,8 | +32,7 % | +16,4 % | +2,0 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 10 jours, tous les marchés, marché calme | 465 | +1,628 % | 0,075 % | +1,665 % | +3,2 | +0,950 % | +1,8 | +34,4 % | +19,1 % | +2,5 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 10 jours, crypto, marché calme | 465 | +1,628 % | 0,075 % | +1,665 % | +3,2 | +0,950 % | +1,8 | +34,4 % | +19,1 % | +2,5 | pas confirmée |
| Smash Day de Larry Williams, plus bas de 8 jours, sortie à la première ouverture gagnante, crypto, tendance baissière | 69 | -0,582 % | 0,076 % | +1,959 % | +3,2 | -8,020 % | -1,0 | +7,8 % | -27,8 % | -0,8 | pas confirmée |
| Smash Day de Larry Williams, plus bas de 8 jours, sortie à la première ouverture gagnante, devises, marché agité | 145 | +0,317 % | 0,008 % | +0,327 % | +3,1 | +0,055 % | +0,3 | +1,5 % | +0,2 % | +2,9 | pas confirmée |
| Bitcoin au plus haut de 10 jours, plus haut de 10 jours, marchés de la source, tendance haussière | 279 | +1,526 % | 0,068 % | +2,062 % | +3,0 | +0,091 % | +0,2 | +58,2 % | +2,5 % | +2,1 | pas confirmée |

## Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point

41 marchés. Sélection du 19/12/2014 au 01/01/2023, contrôle du 01/01/2023 au 14/12/2026. 21 techniques, 3015 lignes mesurées, 2133 avec assez de jours pour être jugées. Retenues : 20 (le hasard seul en donnerait environ 2,9). Confirmées : 3 (pour 0,5 attendue par hasard).

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| TTM Squeeze de John Carter | 2129 | +1,012 % | 0,266 % | +1,261 % | +1,6 | -0,388 % | -0,9 | +4,9 % | -2,1 % | +0,9 | ne tient pas |
| Ichimoku : sortie du nuage confirmée par les trois signaux | 912 | +6,378 % | 0,284 % | +7,427 % | +1,0 | +1,773 % | +0,6 | +30,1 % | +10,4 % | +1,5 | positive, sous la barre |
| Écart du week-end à contre-pied (devises et or) | 1650 | +0,102 % | 0,015 % | +0,051 % | +0,9 | +0,013 % | +0,2 | +1,0 % | +0,3 % | +0,9 | positive, sous la barre |
| Mardi de rebond, version actions | 808 | +0,699 % | 0,326 % | +0,213 % | +0,7 | +0,407 % | +1,2 | +1,0 % | +2,9 % | -1,1 | positive, sous la barre |
| RSI(2) de Connors | 570 | +0,250 % | 0,043 % | +0,046 % | +0,2 | +0,156 % | +1,0 | +0,3 % | +1,5 % | -0,2 | positive, sous la barre |
| Bougies japonaises avec filtre de tendance | 340 | +0,751 % | 0,271 % | -0,164 % | -0,3 | +0,565 % | +0,7 | -0,3 % | +1,7 % | -3,0 | ne tient pas |
| NR7 de Bulkowski : sortie de la figure de 7 jours | 705 | +0,628 % | 0,209 % | -0,460 % | -0,4 | +0,307 % | +0,2 | -2,2 % | +1,3 % | -1,3 | ne tient pas |
| Variantes RSI de Connors | 547 | +0,201 % | 0,044 % | -0,168 % | -0,5 | +0,266 % | +1,8 | -1,1 % | +2,5 % | -0,5 | ne tient pas |
| Jour extérieur de Larry Williams | 225 | +0,042 % | 0,047 % | -0,049 % | -0,6 | +0,027 % | +0,2 | -0,1 % | +0,1 % | -1,0 | ne tient pas |
| Double 7 de Connors | 687 | +0,136 % | 0,043 % | -0,407 % | -1,0 | +0,108 % | +0,5 | -3,1 % | +1,2 % | -2,0 | ne tient pas |
| IBS : acheter une clôture dans le bas de la bougie | 4150 | +0,044 % | 0,046 % | -0,050 % | -1,1 | +0,001 % | +0,0 | -2,5 % | +0,1 % | -1,9 | ne tient pas |
| Smash Day de Larry Williams | 1475 | +0,139 % | 0,079 % | -0,461 % | -1,4 | -0,554 % | -1,2 | -3,3 % | -3,6 % | -1,4 | perd, mangée par les frais |
| Cassure de volatilité de Larry Williams | 10893 | +0,031 % | 0,046 % | -0,043 % | -2,1 | -0,013 % | -0,4 | -5,7 % | -1,6 % | -2,1 | perd, mangée par les frais |
| Cassure d'un jour intérieur | 12677 | +0,056 % | 0,252 % | -0,189 % | -2,3 | -0,295 % | -4,6 | -4,3 % | -9,4 % | -3,9 | perd, mangée par les frais |
| NR7 et « stretch » de Crabel | 4307 | -0,076 % | 0,077 % | -0,178 % | -2,5 | -0,325 % | -4,7 | -3,5 % | -6,9 % | -4,6 | perd même sans frais |
| Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 | 867 | -0,314 % | 0,086 % | -0,490 % | -3,2 | -0,494 % | -1,9 | -2,0 % | -2,0 % | -4,0 | perd même sans frais |
| Turtle Soup Plus One | 2195 | -0,182 % | 0,155 % | -0,520 % | -3,4 | -0,152 % | -0,8 | -3,0 % | -1,0 % | -2,8 | perd même sans frais |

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
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, XRPUSD | 181 | +6,111 % | 0,515 % | +7,253 % | +3,5 | +0,634 % | +0,6 | +118,0 % | +9,1 % | +0,6 | pas confirmée |
| RSI(2) de Connors, RSI(2) sous 10, à la clôture, MSFT | 89 | +0,981 % | 0,103 % | +0,863 % | +3,5 | +0,545 % | +1,0 | +8,7 % | +3,7 % | +1,9 | pas confirmée |
| RSI(2) de Connors, sous 10, à l'ouverture suivante, MSFT | 89 | +0,849 % | 0,103 % | +0,735 % | +3,4 | +0,434 % | +0,8 | +7,4 % | +3,0 % | +1,5 | pas confirmée |
| Mardi de rebond, version actions, réglages de l'article, MSFT | 51 | +1,192 % | 0,103 % | +0,961 % | +3,4 | +1,167 % | +1,5 | +5,8 % | +4,7 % | +2,5 | pas confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, OIL_BRENT | 141 | +0,260 % | 0,018 % | +0,372 % | +3,3 | -0,117 % | -0,6 | +5,8 % | -1,6 % | +1,7 | pas confirmée |
| Variantes RSI de Connors, RSI cumulé sous 50, MSFT | 126 | +0,762 % | 0,103 % | +0,649 % | +3,2 | +0,283 % | +0,6 | +8,9 % | +3,0 % | +0,9 | pas confirmée |
| Double 7 de Connors, 5 jours, MSFT | 177 | +0,822 % | 0,103 % | +0,621 % | +3,2 | +0,359 % | +0,7 | +12,7 % | +4,4 % | +0,5 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, MSFT | 556 | +0,308 % | 0,102 % | +0,338 % | +3,1 | -0,153 % | -1,3 | +15,5 % | -7,3 % | +1,0 | pas confirmée |

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(2) de Connors, RSI(2) sous 10, à la clôture, MU | 74 | +1,851 % | 0,071 % | +1,526 % | +3,0 | +1,897 % | +1,7 | +12,6 % | +14,8 % | +1,8 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, LTCUSD | 190 | +0,669 % | 0,098 % | +0,702 % | +3,0 | +0,188 % | +1,0 | +11,5 % | +3,6 % | -1,3 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, crypto | 1083 | +2,604 % | 0,506 % | +3,710 % | +2,9 | +0,058 % | +0,1 | +24,1 % | +0,9 % | +0,1 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, XRPUSD | 181 | +5,432 % | 0,516 % | +6,277 % | +2,9 | +0,631 % | +0,6 | +102,1 % | +9,1 % | -0,3 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, AMZN | 227 | +0,230 % | 0,022 % | +0,250 % | +2,8 | +0,059 % | +0,4 | +5,9 % | +1,5 % | +0,8 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, crypto | 1083 | +2,478 % | 0,508 % | +3,432 % | +2,8 | +0,061 % | +0,1 | +22,3 % | +0,9 % | -0,6 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, LTCUSD | 153 | +7,158 % | 0,518 % | +9,510 % | +2,8 | +0,655 % | +0,6 | +120,8 % | +9,5 % | +0,9 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, LTCUSD | 153 | +7,005 % | 0,527 % | +9,260 % | +2,7 | +0,652 % | +0,6 | +117,7 % | +9,5 % | +0,5 | positive, sous la barre |
| Variantes RSI de Connors, RSI cumulé sous 35, META | 92 | +1,461 % | 0,113 % | +1,369 % | +2,7 | +0,842 % | +0,9 | +15,0 % | +6,2 % | +1,7 | positive, sous la barre |
| Mardi de rebond, contrôle : mardi en baisse, IT40 | 278 | +0,237 % | 0,030 % | +0,252 % | +2,7 | +0,036 % | +0,2 | +6,0 % | +0,8 % | +1,8 | positive, sous la barre |
| Variantes RSI de Connors, Trois jours de plus bas, AMZN | 58 | +0,902 % | 0,110 % | +1,043 % | +2,7 | +0,148 % | +0,3 | +6,2 % | +1,0 % | +0,9 | positive, sous la barre |
| Variantes RSI de Connors, Trois jours de plus bas, AAPL | 62 | +0,928 % | 0,091 % | +0,979 % | +2,6 | +0,292 % | +0,6 | +6,6 % | +1,9 % | +1,2 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

1831 lignes de plus (lots réunis seulement, pas marché par marché), 1715 jugées. Retenues : 6 (environ 2,3 par hasard). Confirmées : 3 (pour 0,1 par hasard).

| Technique, réglage, lot, contexte | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source, ventes seules | 1635 | +0,245 % | 0,046 % | +0,210 % | +5,1 | +0,174 % | +3,2 | +4,2 % | +3,2 % | +8,0 | confirmée |
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés, ventes seules | 1635 | +0,245 % | 0,046 % | +0,210 % | +5,1 | +0,174 % | +3,2 | +4,2 % | +3,2 % | +8,0 | confirmée |
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, indices, ventes seules | 1635 | +0,245 % | 0,046 % | +0,210 % | +5,1 | +0,174 % | +3,2 | +4,2 % | +3,2 % | +8,0 | confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, crypto, marché agité | 448 | +3,945 % | 0,515 % | +5,715 % | +3,2 | +1,299 % | +1,4 | +14,0 % | +9,0 % | +1,3 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, crypto, marché agité | 397 | +4,203 % | 0,510 % | +6,266 % | +3,1 | +1,453 % | +1,6 | +13,3 % | +9,1 % | +1,8 | pas confirmée |
| Variantes RSI de Connors, R3, actions, marché agité | 200 | +1,972 % | 0,309 % | +1,907 % | +3,0 | +0,909 % | +0,7 | +2,6 % | +1,5 % | +0,9 | pas confirmée |

## Bougies du jour refaites sur la séance

25 marchés. Sélection du 01/01/2024 au 01/01/2026, contrôle du 01/01/2026 au 09/12/2026. 30 techniques, 2313 lignes mesurées, 836 avec assez de jours pour être jugées. Retenues : 5 (le hasard seul en donnerait environ 1,1). Confirmées : 0 (pour 0,1 attendue par hasard).

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Cassure d'une action meneuse après une consolidation serrée (Qullamaggie) | 15 | +1,949 % | 0,077 % | +2,676 % | +1,2 | -1,712 % | n. d. | +4,0 % | -3,4 % | +0,7 | trop peu de trades |
| Double 7 de Connors | 213 | +0,564 % | 0,014 % | +0,429 % | +1,1 | +0,126 % | +0,3 | +5,0 % | +1,9 % | -0,3 | trop peu de trades |
| Bitcoin au plus haut de 10 jours | 94 | +0,558 % | 0,103 % | +0,454 % | +1,1 | -0,048 % | -0,1 | +17,2 % | -1,4 % | +0,6 | ne tient pas |
| NR7 acheté à la clôture | 95 | +0,168 % | 0,009 % | +0,122 % | +1,0 | -0,097 % | -0,4 | +4,4 % | -2,7 % | -1,0 | ne tient pas |
| Veille de jour férié, version pétrole | 25 | -0,058 % | 0,059 % | +0,596 % | +0,9 | -2,225 % | -1,4 | +5,5 % | -18,3 % | -0,5 | trop peu de trades |
| Mardi de rebond, version actions | 134 | +1,022 % | 0,169 % | +0,590 % | +0,8 | +1,215 % | +1,4 | +5,6 % | +7,8 % | +0,3 | positive, sous la barre |
| Veille de jour férié | 112 | +0,079 % | 0,011 % | +0,059 % | +0,4 | -0,005 % | -0,0 | +0,6 % | -0,0 % | -0,2 | trop peu de trades |
| Semaine d'expiration des options | 105 | -0,094 % | 0,007 % | +0,160 % | +0,4 | -1,154 % | -1,2 | +2,0 % | -15,1 % | -1,3 | trop peu de trades |
| Ichimoku : sortie du nuage confirmée par les trois signaux | 68 | +1,761 % | 0,079 % | +0,993 % | +0,4 | -0,869 % | -0,5 | +5,4 % | -4,5 % | +0,2 | trop peu de trades |
| Écart d'ouverture comblé sur les indices | 1511 | +0,003 % | 0,008 % | +0,009 % | +0,3 | -0,036 % | -0,8 | +2,3 % | -9,3 % | +0,3 | ne tient pas |
| NR7 et « stretch » de Crabel | 898 | +0,014 % | 0,043 % | +0,025 % | +0,2 | -0,394 % | -1,9 | +0,5 % | -8,2 % | -1,4 | ne tient pas |
| Veille d'annonce de la Fed | 181 | -0,094 % | 0,015 % | +0,021 % | +0,1 | -0,470 % | -2,5 | +0,2 % | -4,4 % | -1,3 | trop peu de trades |
| Semaines paires du cycle de la Fed | 142 | +0,288 % | 0,008 % | +0,038 % | +0,1 | +0,348 % | +0,8 | +1,0 % | +8,7 % | -0,6 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours | 278 | +0,072 % | 0,024 % | +0,006 % | +0,1 | +0,048 % | +0,3 | +0,2 % | +1,8 % | -0,4 | positive, sous la barre |
| Mardi de rebond | 290 | +0,029 % | 0,010 % | +0,009 % | +0,1 | -0,027 % | -0,1 | +0,2 % | -0,6 % | -0,6 | ne tient pas |
| RSI(2) de Connors | 174 | +0,247 % | 0,013 % | +0,025 % | +0,1 | +0,214 % | +0,7 | +0,2 % | +2,6 % | -0,2 | positive, sous la barre |
| Cassure d'un jour intérieur | 2068 | +0,065 % | 0,093 % | +0,002 % | +0,0 | -0,196 % | -1,0 | +0,1 % | -5,5 % | -1,2 | ne tient pas |
| IBS : acheter une clôture dans le bas de la bougie | 1156 | +0,069 % | 0,016 % | -0,001 % | -0,0 | +0,066 % | +0,7 | -0,1 % | +3,6 % | -0,5 | ne tient pas |
| Supertrend (ATR 10, multiplicateur 3) : toujours en position, retournée à chaque signal | 14 | +1,182 % | 0,019 % | -0,127 % | -0,1 | +3,642 % | n. d. | -1,0 % | +14,1 % | -0,7 | trop peu de trades |
| Bougies japonaises avec filtre de tendance | 41 | -1,663 % | 0,143 % | -0,569 % | -0,2 | -4,331 % | -1,5 | -1,5 % | -10,8 % | -2,2 | trop peu de trades |
| Variantes RSI de Connors | 169 | +0,280 % | 0,013 % | -0,136 % | -0,3 | +0,457 % | +2,4 | -1,3 % | +5,2 % | -0,2 | ne tient pas |
| Cassure de volatilité de Larry Williams | 3110 | +0,023 % | 0,015 % | -0,015 % | -0,4 | +0,001 % | +0,0 | -2,0 % | +0,1 % | -0,4 | ne tient pas |
| Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 | 162 | -0,521 % | 0,051 % | -0,152 % | -0,4 | -1,498 % | -2,3 | -0,6 % | -6,6 % | -2,3 | perd même sans frais |
| Tournant du mois | 280 | +0,213 % | 0,015 % | -0,261 % | -0,7 | +0,770 % | +1,4 | -3,3 % | +10,2 % | -0,5 | trop peu de trades |
| Turtle Soup Plus One | 404 | -0,143 % | 0,086 % | -0,576 % | -1,2 | +0,226 % | +0,5 | -3,3 % | +1,7 % | -0,5 | ne tient pas |
| TTM Squeeze de John Carter | 288 | -0,185 % | 0,079 % | -0,633 % | -1,3 | -0,068 % | -0,1 | -2,4 % | -0,3 % | -1,6 | perd même sans frais |
| Jour extérieur de Larry Williams | 61 | -0,130 % | 0,017 % | -0,189 % | -1,6 | -0,094 % | -0,3 | -0,6 % | -0,2 % | -2,1 | trop peu de trades |
| NR7 de Bulkowski : sortie de la figure de 7 jours | 136 | -3,698 % | 0,199 % | -3,837 % | -1,7 | -5,530 % | -2,3 | -22,9 % | -34,2 % | -2,7 | trop peu de trades |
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
| Cassure d'un jour intérieur, objectif à 2 fois l'amplitude, MSTR | 60 | +2,823 % | 0,270 % | +3,666 % | +2,2 | +0,058 % | +0,0 | +78,1 % | +1,4 % | +1,9 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses, sans filtre, vente à l'ouverture suivante, NVDA | 71 | +1,154 % | 0,099 % | +0,925 % | +2,1 | +1,127 % | +1,1 | +18,4 % | +46,0 % | +1,7 | positive, sous la barre |
| Variantes RSI de Connors, R3, tous les marchés | 202 | +1,436 % | 0,074 % | +1,247 % | +2,1 | +1,149 % | +2,3 | +4,5 % | +3,8 % | +1,6 | positive, sous la barre |
| Mardi de rebond, contrôle : mardi en baisse, matières premières | 288 | +0,397 % | 0,090 % | +0,344 % | +2,0 | +0,181 % | +0,5 | +8,7 % | +4,6 % | +1,3 | positive, sous la barre |
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, GOLD | 146 | +0,219 % | 0,016 % | +0,220 % | +1,9 | +0,105 % | +0,4 | +11,1 % | +5,2 % | +1,2 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours, deux baisses de suite, matières premières | 248 | +0,359 % | 0,084 % | +0,325 % | +1,8 | +0,130 % | +0,4 | +10,7 % | +3,2 % | +0,8 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

2204 lignes de plus (lots réunis seulement, pas marché par marché), 903 jugées. Retenues : 1 (environ 1,2 par hasard). Confirmées : 0 (pour 0,0 par hasard).

| Technique, réglage, lot, contexte | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto, tendance haussière | 93 | +0,595 % | 0,011 % | +0,585 % | +6,2 | +0,370 % | +4,1 | +17,1 % | +13,3 % | +6,2 | gagne aussi au contrôle, trop court pour compter |

## Bougies de 30 minutes

25 marchés. Sélection du 01/01/2024 au 01/01/2026, contrôle du 01/01/2026 au 10/12/2026. 25 techniques, 880 lignes mesurées, 605 avec assez de jours pour être jugées. Retenues : 2 (le hasard seul en donnerait environ 0,8). Confirmées : 0 (pour 0,0 attendue par hasard).

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Or acheté la nuit | 608 | +0,063 % | 0,012 % | +0,055 % | +2,3 | +0,042 % | +0,5 | +11,3 % | +8,8 % | +0,5 | positive, sous la barre |
| Cassure de volatilité, version WH SelfInvest dans la séance | 3642 | +0,023 % | 0,008 % | +0,026 % | +2,1 | -0,008 % | -0,4 | +6,4 % | -2,1 % | +1,3 | ne tient pas |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture | 577 | +0,065 % | 0,008 % | +0,052 % | +1,7 | +0,048 % | +1,0 | +10,5 % | +10,1 % | +1,9 | positive, sous la barre |
| Veille d'annonce de la Fed, de 14 h à 14 h | 92 | +0,134 % | 0,010 % | +0,227 % | +1,5 | -0,186 % | -0,9 | +2,0 % | -1,7 % | +0,3 | trop peu de trades |
| Plage de l'or avant Londres | 904 | +0,069 % | 0,012 % | +0,030 % | +1,4 | +0,148 % | +2,2 | +10,6 % | +32,8 % | +2,3 | positive, sous la barre |
| Supertrend (ATR 10, multiplicateur 3) sur l'or en bougies de 4 heures | 113 | +0,680 % | 0,012 % | +0,294 % | +1,3 | +1,240 % | +1,3 | +12,3 % | +42,0 % | +1,7 | positive, sous la barre |
| Indice européen acheté en fin de séance, vendu à l'ouverture | 758 | +0,054 % | 0,007 % | +0,034 % | +1,0 | -0,023 % | -0,5 | +8,8 % | -6,1 % | +0,4 | ne tient pas |
| Bitcoin au plus haut de 10 jours, tenu quand la bourse de New York est fermée | 151 | +0,217 % | 0,098 % | +0,153 % | +0,7 | -0,309 % | -0,8 | +9,1 % | -15,5 % | -0,2 | ne tient pas |
| Cassure d'une action meneuse après une consolidation serrée (Qullamaggie) | 7 | +0,690 % | 0,075 % | +1,275 % | +0,7 | -3,862 % | n. d. | +1,4 % | -3,9 % | -0,1 | trop peu de trades |
| NR7 et « stretch » de Crabel | 900 | +0,024 % | 0,032 % | +0,044 % | +0,3 | -0,369 % | -1,8 | +0,9 % | -7,7 % | -1,1 | ne tient pas |
| Oops de Larry Williams : l'écart d'ouverture qui échoue | 185 | +0,008 % | 0,007 % | +0,012 % | +0,2 | -0,050 % | -0,6 | +0,8 % | -2,8 % | +0,2 | ne tient pas |
| Cassure de volatilité de Larry Williams | 3355 | +0,022 % | 0,014 % | -0,011 % | -0,3 | -0,004 % | -0,1 | -1,6 % | -0,6 % | -0,1 | perd, mangée par les frais |
| Bandes VWAP à contre-pied : retour au VWAP depuis 2 écarts-types | 257 | -0,009 % | 0,008 % | -0,010 % | -0,5 | -0,035 % | -0,9 | -0,5 % | -1,4 % | -0,9 | perd même sans frais |
| Faux franchissement du plus haut ou du plus bas de la veille (pétrole) | 593 | +0,009 % | 0,050 % | -0,046 % | -0,6 | -0,042 % | -0,3 | -9,0 % | -9,1 % | -0,6 | perd, mangée par les frais |
| Rebond des perdants de la nuit entre indices | 5984 | +0,006 % | 0,007 % | -0,003 % | -0,7 | +0,003 % | +0,5 | -0,8 % | +0,8 % | -0,0 | ne tient pas |
| TTM Squeeze en bougies de 30 minutes | 4133 | +0,012 % | 0,011 % | -0,007 % | -0,7 | +0,009 % | +0,6 | -0,9 % | +1,1 % | -0,5 | ne tient pas |
| Écart du week-end à contre-pied (devises et or) | 217 | +0,008 % | 0,052 % | -0,089 % | -0,8 | -0,095 % | -0,7 | -2,0 % | -3,0 % | -1,2 | perd, mangée par les frais |
| Tendance VWAP de Zarattini et Aziz : acheteur au-dessus du VWAP de la séance, vendeur dessous | 1972 | +0,000 % | 0,008 % | -0,014 % | -0,9 | +0,004 % | +0,2 | -9,4 % | +3,0 % | -1,0 | ne tient pas |
| Turtle Soup Plus One | 402 | -0,132 % | 0,070 % | -0,544 % | -1,2 | +0,238 % | +0,6 | -3,1 % | +1,8 % | -0,4 | ne tient pas |
| Faux franchissement du plus haut ou du plus bas de la veille (or, Allemagne 40) | 735 | -0,012 % | 0,011 % | -0,044 % | -1,4 | +0,016 % | +0,2 | -5,5 % | +2,0 % | -0,4 | ne tient pas |
| Plage asiatique des devises à contre-pied | 1437 | +0,002 % | 0,006 % | -0,005 % | -1,5 | -0,004 % | -0,9 | -2,3 % | -2,0 % | -1,7 | perd, mangée par les frais |
| Turtle Soup : la fausse cassure du plus bas de 20 jours | 740 | -0,102 % | 0,060 % | -0,227 % | -1,6 | -0,081 % | -0,5 | -2,4 % | -1,0 % | -1,4 | perd même sans frais |
| Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 (bougies de 30 minutes) | 4287 | -0,035 % | 0,011 % | -0,047 % | -2,8 | -0,058 % | -3,5 | -5,7 % | -7,2 % | -4,1 | perd même sans frais |
| Points pivots | 4914 | -0,015 % | 0,013 % | -0,030 % | -3,0 | -0,027 % | -1,9 | -4,5 % | -4,1 % | -3,2 | perd même sans frais |
| 80-20 de Linda Raschke | 794 | -0,051 % | 0,017 % | -0,079 % | -3,3 | -0,047 % | -0,9 | -2,1 % | -1,4 % | -2,7 | perd même sans frais |

### Toutes les lignes retenues sur la sélection, et ce qu'elles ont fait ensuite

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Or acheté la nuit, 15 h à 10 h 30 le lendemain (Londres), marchés de la source | 759 | +0,070 % | 0,012 % | +0,116 % | +3,1 | -0,129 % | -1,2 | +29,9 % | -33,5 % | -0,8 | pas confirmée |
| Or acheté la nuit, 15 h à 10 h 30 le lendemain (Londres), GOLD | 759 | +0,070 % | 0,012 % | +0,116 % | +3,1 | -0,129 % | -1,2 | +29,9 % | -33,5 % | -0,8 | pas confirmée |

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Or acheté la nuit, 18 h à 3 h, dimanche soir compris, marchés de la source | 761 | +0,057 % | 0,012 % | +0,058 % | +2,5 | +0,015 % | +0,2 | +15,1 % | +3,8 % | +0,3 | positive, sous la barre |
| Or acheté la nuit, 18 h à 3 h, dimanche soir compris, GOLD | 761 | +0,057 % | 0,012 % | +0,058 % | +2,5 | +0,015 % | +0,2 | +15,1 % | +3,8 % | +0,3 | positive, sous la barre |
| Or acheté la nuit, 16 h à 9 h 30 le lendemain (New York), GOLD | 732 | +0,099 % | 0,013 % | +0,093 % | +2,5 | +0,004 % | +0,0 | +23,3 % | +1,0 % | -0,0 | positive, sous la barre |
| Or acheté la nuit, 16 h à 9 h 30 le lendemain (New York), marchés de la source | 732 | +0,099 % | 0,013 % | +0,093 % | +2,5 | +0,004 % | +0,0 | +23,3 % | +1,0 % | -0,0 | positive, sous la barre |
| Or acheté la nuit, 18 h à 3 h (New York), du lundi au jeudi, marchés de la source | 608 | +0,063 % | 0,012 % | +0,055 % | +2,3 | +0,042 % | +0,5 | +11,3 % | +8,8 % | +0,5 | positive, sous la barre |
| Or acheté la nuit, 18 h à 3 h (New York), du lundi au jeudi, GOLD | 608 | +0,063 % | 0,012 % | +0,055 % | +2,3 | +0,042 % | +0,5 | +11,3 % | +8,8 % | +0,5 | positive, sous la barre |
| Plage de l'or avant Londres, A, première cassure seulement (non confirmé), GOLD | 625 | +0,121 % | 0,012 % | +0,075 % | +2,2 | +0,219 % | +2,4 | +17,9 % | +35,1 % | +3,1 | positive, sous la barre |
| Plage de l'or avant Londres, A, première cassure seulement (non confirmé), marchés de la source | 625 | +0,121 % | 0,012 % | +0,075 % | +2,2 | +0,219 % | +2,4 | +17,9 % | +35,1 % | +3,1 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, DE40 | 513 | +0,065 % | 0,007 % | +0,063 % | +2,0 | +0,046 % | +0,9 | +11,1 % | +8,8 % | +2,0 | positive, sous la barre |
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, GOLD | 148 | +0,216 % | 0,013 % | +0,221 % | +2,0 | +0,102 % | +0,4 | +11,4 % | +5,1 % | +1,6 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, achats gardés la nuit, position tenue jusqu'à la fin de séance, indices | 1426 | +0,078 % | 0,008 % | +0,064 % | +1,9 | +0,039 % | +0,8 | +10,5 % | +6,7 % | +1,8 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, achats gardés la nuit, position tenue jusqu'à la fin de séance, tous les marchés | 1426 | +0,078 % | 0,008 % | +0,064 % | +1,9 | +0,039 % | +0,8 | +10,5 % | +6,7 % | +1,8 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

1560 lignes de plus (lots réunis seulement, pas marché par marché), 1165 jugées. Retenues : 9 (environ 1,6 par hasard). Confirmées : 0 (pour 0,2 par hasard).

| Technique, réglage, lot, contexte | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Or acheté la nuit, 15 h à 10 h 30 le lendemain (Londres), marchés de la source, marché calme | 253 | +0,069 % | 0,011 % | +0,153 % | +3,5 | -0,203 % | -1,5 | +20,6 % | -49,9 % | -0,7 | pas confirmée |
| Supertrend (ATR 10, multiplicateur 3) sur l'or en bougies de 4 heures, bougies de 4 heures calées sur minuit UTC, marchés de la source, achats seuls | 56 | +1,257 % | 0,012 % | +1,258 % | +3,2 | +0,667 % | +0,5 | +27,0 % | +11,4 % | +1,0 | pas confirmée |
| Supertrend (ATR 10, multiplicateur 3) sur l'or en bougies de 4 heures, bougies de 4 heures calées sur minuit UTC, matières premières, achats seuls | 56 | +1,257 % | 0,012 % | +1,258 % | +3,2 | +0,667 % | +0,5 | +27,0 % | +11,4 % | +1,0 | pas confirmée |
| Or acheté la nuit, 15 h à 10 h 30 le lendemain (Londres), tous les marchés, tendance haussière | 850 | +0,189 % | 0,042 % | +0,201 % | +3,2 | -0,075 % | -0,3 | +50,7 % | -13,4 % | +0,3 | pas confirmée |
| Or acheté la nuit, 15 h à 10 h 30 le lendemain (Londres), matières premières, tendance haussière | 850 | +0,189 % | 0,042 % | +0,201 % | +3,2 | -0,075 % | -0,3 | +50,7 % | -13,4 % | +0,3 | pas confirmée |
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières, achats seuls | 145 | +0,419 % | 0,031 % | +0,426 % | +3,2 | +0,226 % | +0,6 | +11,0 % | +5,5 % | +2,1 | pas confirmée |
| Plage de l'or avant Londres, A, première cassure seulement (non confirmé), marchés de la source, achats seuls | 328 | +0,139 % | 0,012 % | +0,125 % | +3,0 | +0,134 % | +1,1 | +16,5 % | +9,8 % | +1,8 | pas confirmée |
| Supertrend (ATR 10, multiplicateur 3) sur l'or en bougies de 4 heures, bougies de 4 heures calées sur 22 h UTC, marchés de la source, achats seuls | 53 | +1,413 % | 0,012 % | +1,354 % | +3,0 | +0,939 % | +0,6 | +28,3 % | +15,9 % | +1,0 | pas confirmée |
| Supertrend (ATR 10, multiplicateur 3) sur l'or en bougies de 4 heures, bougies de 4 heures calées sur 22 h UTC, matières premières, achats seuls | 53 | +1,413 % | 0,012 % | +1,354 % | +3,0 | +0,939 % | +0,6 | +28,3 % | +15,9 % | +1,0 | pas confirmée |

## Contre-épreuve : les lignes confirmées, rejouées sur des marchés jamais regardés

Une règle qui ne gagne que sur les marchés où on l'a trouvée a de bonnes chances d'être un hasard. Chaque ligne confirmée sur les bougies journalières est rejouée ici, sans rien changer, sur les marchés hors univers de la même classe (d'autres cryptos, d'autres indices, d'autres devises, d'autres actions). Même lecture : sélection avant 2023, contrôle ensuite.

| Ligne confirmée dans l'univers, puis où elle est rejouée | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés, ventes seules : rejouée sur tous les marchés hors univers | 1635 | +0,245 % | 0,046 % | +0,210 % | +5,1 | +0,174 % | +3,2 | +4,2 % | +3,2 % | +8,0 | confirmée |
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses de suite, crypto, marché agité : rejouée sur crypto hors univers | 469 | +1,095 % | 0,503 % | +0,943 % | +1,3 | +0,330 % | +0,8 | +2,1 % | +2,8 % | +0,5 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés, tendance haussière : rejouée sur tous les marchés hors univers | 6463 | +0,169 % | 0,044 % | +0,057 % | +1,3 | +0,133 % | +1,6 | +0,7 % | +2,4 % | -0,9 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, AMD : rejouée sur actions hors univers | 2425 | +0,181 % | 0,055 % | +0,071 % | +1,0 | +0,124 % | +0,6 | +1,1 % | +2,5 % | -0,8 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés : rejouée sur tous les marchés hors univers | 6660 | +0,186 % | 0,046 % | +0,065 % | +1,5 | +0,159 % | +1,9 | +0,8 % | +2,9 % | -0,6 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto, marché agité : rejouée sur crypto hors univers | 639 | +0,818 % | 0,101 % | +0,757 % | +2,5 | +0,608 % | +2,5 | +2,3 % | +7,0 % | +1,6 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, NVDA : rejouée sur actions hors univers | 7463 | +0,254 % | 0,325 % | -0,120 % | -1,4 | -0,075 % | -0,6 | -5,6 % | -3,8 % | -3,9 | perd, mangée par les frais |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, US100 : rejouée sur indices hors univers | 2403 | +0,087 % | 0,045 % | -0,143 % | -1,4 | +0,073 % | +0,8 | -4,1 % | +2,2 % | -2,2 | ne tient pas |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, tous les marchés, marché agité : rejouée sur tous les marchés hors univers | 5418 | +0,526 % | 0,229 % | +0,274 % | +1,4 | -0,042 % | -0,2 | +3,0 % | -0,5 % | -2,5 | ne tient pas |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés, marché agité : rejouée sur tous les marchés hors univers | 2970 | +0,343 % | 0,052 % | +0,126 % | +1,7 | +0,400 % | +2,6 | +0,7 % | +3,5 % | +1,2 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, BTCUSD : rejouée sur crypto hors univers | 1177 | +0,576 % | 0,104 % | +0,443 % | +2,4 | +0,385 % | +2,3 | +2,5 % | +7,7 % | +0,4 | positive, sous la barre |

## Les techniques, une par une

### RSI(2) de Connors

Source : Larry Connors et Cesar Alvarez, repris par StockCharts, Krueger, Bergs, Backtrex (https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/rsi-2). Krueger : +0,35 % net par trade sur 2000-2018, +0,48 % sur 2019-2026 dont 0,15 % de simple hausse de l'indice ; rien à la vente. Backtrex : positif par trade, très loin derrière l'indice gardé sans rien faire.

Règle codée : clôture au-dessus de la moyenne 200 jours et RSI(2) sous 10 : achat à la clôture, sortie à la première clôture au-dessus de la moyenne 5 jours, sans stop. Variantes des sources : seuil 5, exécution à l'ouverture suivante, limite de 10 jours, stop à 3 ATR(10), et le miroir à la vente sous la moyenne 200 jours.

Relecture de la source : règle et chiffres confirmés par quatre relectures ; le livre de Connors n'a pas été ouvert.

Bougies journalières du courtier (douze ans) :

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
| RSI(2) sous 10, à la clôture, marchés de la source | 570 | +0,250 % | 0,043 % | +0,046 % | +0,2 | +0,156 % | +1,0 | +0,3 % | +1,5 % | -0,2 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, tous les marchés | 2618 | +0,385 % | 0,209 % | +0,062 % | +0,4 | +0,024 % | +0,1 | +0,3 % | +0,2 % | -3,2 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, matières premières | 212 | -0,015 % | 0,274 % | -0,078 % | -0,2 | -0,995 % | -1,7 | -0,4 % | -4,6 % | -1,7 | perd même sans frais |
| RSI(2) sous 10, à la clôture, crypto | 439 | +0,559 % | 0,501 % | -0,550 % | -0,5 | -0,015 % | -0,0 | -1,2 % | -0,1 % | -2,8 | perd, mangée par les frais |
| RSI(2) sous 10, à la clôture, devises | 458 | +0,084 % | 0,017 % | -0,031 % | -0,5 | +0,108 % | +0,9 | -0,2 % | +0,7 % | +0,2 | ne tient pas |
| RSI(2) sous 10, à la clôture, indices | 570 | +0,250 % | 0,043 % | +0,046 % | +0,2 | +0,156 % | +1,0 | +0,3 % | +1,5 % | -0,2 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, actions | 939 | +0,624 % | 0,251 % | +0,326 % | +1,3 | +0,122 % | +0,3 | +2,0 % | +0,9 % | -1,6 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, marchés de la source | 297 | +0,225 % | 0,045 % | -0,023 % | -0,1 | +0,186 % | +1,0 | -0,1 % | +0,9 % | -0,2 | ne tient pas |
| RSI(2) sous 5, à la clôture, tous les marchés | 1324 | +0,407 % | 0,207 % | +0,081 % | +0,3 | +0,055 % | +0,2 | +0,2 % | +0,2 % | -2,1 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, matières premières | 107 | -0,036 % | 0,270 % | -0,512 % | -0,8 | -0,209 % | -0,4 | -1,5 % | -0,5 % | -1,1 | perd même sans frais |
| RSI(2) sous 5, à la clôture, crypto | 210 | +1,381 % | 0,503 % | +0,786 % | +0,6 | +0,518 % | +0,7 | +0,9 % | +1,8 % | -1,0 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, devises | 220 | +0,040 % | 0,016 % | -0,024 % | -0,2 | -0,030 % | -0,2 | -0,1 % | -0,1 % | -0,3 | perd, mangée par les frais |
| RSI(2) sous 5, à la clôture, indices | 297 | +0,225 % | 0,045 % | -0,023 % | -0,1 | +0,186 % | +1,0 | -0,1 % | +0,9 % | -0,2 | ne tient pas |
| RSI(2) sous 5, à la clôture, actions | 490 | +0,362 % | 0,250 % | +0,141 % | +0,4 | -0,257 % | -0,4 | +0,4 % | -1,0 % | -1,9 | ne tient pas |
| sous 10, à l'ouverture suivante, marchés de la source | 570 | +0,218 % | 0,043 % | +0,004 % | +0,0 | +0,159 % | +1,0 | +0,0 % | +1,5 % | -0,4 | positive, sous la barre |
| sous 10, à l'ouverture suivante, tous les marchés | 2618 | +0,354 % | 0,209 % | +0,059 % | +0,4 | -0,027 % | -0,1 | +0,3 % | -0,2 % | -3,5 | ne tient pas |
| sous 10, à l'ouverture suivante, matières premières | 212 | -0,010 % | 0,274 % | -0,084 % | -0,2 | -0,946 % | -1,7 | -0,4 % | -4,4 % | -1,6 | perd même sans frais |
| sous 10, à l'ouverture suivante, crypto | 439 | +0,602 % | 0,501 % | -0,444 % | -0,4 | -0,006 % | -0,0 | -1,0 % | -0,0 % | -2,7 | perd, mangée par les frais |
| sous 10, à l'ouverture suivante, devises | 458 | +0,083 % | 0,017 % | -0,031 % | -0,5 | +0,117 % | +1,0 | -0,2 % | +0,7 % | +0,2 | ne tient pas |
| sous 10, à l'ouverture suivante, indices | 570 | +0,218 % | 0,043 % | +0,004 % | +0,0 | +0,159 % | +1,0 | +0,0 % | +1,5 % | -0,4 | positive, sous la barre |
| sous 10, à l'ouverture suivante, actions | 939 | +0,536 % | 0,251 % | +0,315 % | +1,2 | -0,057 % | -0,1 | +1,9 % | -0,4 % | -2,0 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), marchés de la source | 297 | +0,249 % | 0,045 % | -0,023 % | -0,1 | +0,266 % | +1,4 | -0,1 % | +1,3 % | -0,1 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), tous les marchés | 1330 | +0,453 % | 0,211 % | +0,198 % | +0,8 | +0,024 % | +0,1 | +0,5 % | +0,1 % | -1,9 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), matières premières | 107 | +0,010 % | 0,270 % | -0,400 % | -0,6 | -0,248 % | -0,4 | -1,2 % | -0,6 % | -1,0 | perd, mangée par les frais |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), crypto | 210 | +1,501 % | 0,503 % | +1,130 % | +0,8 | +0,507 % | +0,7 | +1,3 % | +1,8 % | -0,8 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), devises | 220 | +0,022 % | 0,016 % | -0,032 % | -0,3 | -0,054 % | -0,3 | -0,1 % | -0,2 % | -0,5 | perd, mangée par les frais |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), indices | 297 | +0,249 % | 0,045 % | -0,023 % | -0,1 | +0,266 % | +1,4 | -0,1 % | +1,3 % | -0,1 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), actions | 496 | +0,420 % | 0,260 % | +0,326 % | +1,0 | -0,367 % | -0,6 | +1,0 % | -1,5 % | -1,7 | ne tient pas |
| sous 10, stop à 3 ATR(10), marchés de la source | 600 | +0,229 % | 0,043 % | +0,101 % | +0,7 | +0,077 % | +0,5 | +0,7 % | +0,8 % | -0,2 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), tous les marchés | 2728 | +0,264 % | 0,208 % | -0,021 % | -0,1 | -0,112 % | -0,5 | -0,1 % | -0,8 % | -3,7 | perd, mangée par les frais |
| sous 10, stop à 3 ATR(10), matières premières | 219 | +0,119 % | 0,271 % | +0,085 % | +0,3 | -0,866 % | -1,8 | +0,5 % | -4,2 % | -1,5 | ne tient pas |
| sous 10, stop à 3 ATR(10), crypto | 453 | +0,101 % | 0,501 % | -0,981 % | -0,8 | -0,453 % | -0,7 | -2,2 % | -3,5 % | -3,1 | perd, mangée par les frais |
| sous 10, stop à 3 ATR(10), devises | 472 | +0,081 % | 0,016 % | -0,044 % | -0,7 | +0,132 % | +1,5 | -0,3 % | +0,8 % | +0,3 | ne tient pas |
| sous 10, stop à 3 ATR(10), indices | 600 | +0,229 % | 0,043 % | +0,101 % | +0,7 | +0,077 % | +0,5 | +0,7 % | +0,8 % | -0,2 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), actions | 984 | +0,480 % | 0,251 % | +0,156 % | +0,5 | +0,050 % | +0,1 | +1,0 % | +0,4 % | -2,0 | positive, sous la barre |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, marchés de la source | 310 | -0,084 % | 0,052 % | +0,005 % | +0,0 | -0,792 % | -1,9 | +0,0 % | -1,6 % | -0,1 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, tous les marchés | 2098 | -0,338 % | 0,287 % | -0,392 % | -1,3 | -1,030 % | -2,0 | -1,7 % | -5,3 % | -0,3 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, matières premières | 216 | +0,076 % | 0,301 % | -0,631 % | -1,7 | +0,260 % | +0,7 | -2,9 % | +1,4 % | -0,7 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, crypto | 619 | -1,134 % | 0,503 % | -1,579 % | -1,5 | -1,679 % | -1,8 | -5,7 % | -15,3 % | -0,6 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, devises | 423 | +0,018 % | 0,017 % | -0,118 % | -1,1 | +0,004 % | +0,0 | -0,6 % | +0,0 % | -1,0 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, indices | 310 | -0,084 % | 0,052 % | +0,005 % | +0,0 | -0,792 % | -1,9 | +0,0 % | -1,6 % | -0,1 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, actions | 530 | -0,009 % | 0,381 % | +0,099 % | +0,2 | -1,250 % | -1,3 | +0,4 % | -4,7 % | +0,7 | ne tient pas |
| vente : RSI(2) au-dessus de 95, marchés de la source | 173 | -0,005 % | 0,053 % | +0,035 % | +0,1 | -0,453 % | -0,8 | +0,1 % | -0,5 % | +0,1 | ne tient pas |
| vente : RSI(2) au-dessus de 95, tous les marchés | 1127 | -0,298 % | 0,282 % | -0,256 % | -0,7 | -1,137 % | -1,7 | -0,6 % | -3,1 % | -0,1 | perd même sans frais |
| vente : RSI(2) au-dessus de 95, matières premières | 120 | +0,404 % | 0,272 % | -0,120 % | -0,3 | +0,407 % | +0,9 | -0,3 % | +1,1 % | +0,6 | ne tient pas |
| vente : RSI(2) au-dessus de 95, crypto | 315 | -1,354 % | 0,503 % | -1,715 % | -1,2 | -1,955 % | -1,8 | -3,1 % | -9,3 % | -0,7 | perd même sans frais |
| vente : RSI(2) au-dessus de 95, devises | 240 | +0,172 % | 0,017 % | +0,110 % | +0,8 | +0,042 % | +0,4 | +0,3 % | +0,1 % | +0,8 | positive, sous la barre |
| vente : RSI(2) au-dessus de 95, indices | 173 | -0,005 % | 0,053 % | +0,035 % | +0,1 | -0,453 % | -0,8 | +0,1 % | -0,5 % | +0,1 | ne tient pas |
| vente : RSI(2) au-dessus de 95, actions | 279 | +0,004 % | 0,407 % | +0,181 % | +0,3 | -1,448 % | -1,1 | +0,3 % | -2,8 % | +0,5 | ne tient pas |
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

Bougies journalières du courtier (douze ans) :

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
| A : IBS sous 0,2, un jour, marchés de la source | 4150 | +0,044 % | 0,046 % | -0,050 % | -1,1 | +0,001 % | +0,0 | -2,5 % | +0,1 % | -1,9 | ne tient pas |
| A : IBS sous 0,2, un jour, tous les marchés | 22602 | +0,230 % | 0,248 % | +0,019 % | +0,2 | -0,172 % | -2,3 | +0,8 % | -9,0 % | -3,2 | ne tient pas |
| A : IBS sous 0,2, un jour, matières premières | 2090 | +0,160 % | 0,284 % | -0,180 % | -2,1 | -0,093 % | -1,0 | -7,3 % | -4,6 % | -2,8 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, crypto | 4648 | +0,600 % | 0,501 % | +0,584 % | +1,4 | -0,477 % | -2,6 | +16,8 % | -28,9 % | -1,3 | ne tient pas |
| A : IBS sous 0,2, un jour, devises | 4251 | -0,003 % | 0,017 % | -0,029 % | -2,2 | -0,036 % | -2,1 | -1,5 % | -1,8 % | -3,0 | perd même sans frais |
| A : IBS sous 0,2, un jour, indices | 4150 | +0,044 % | 0,046 % | -0,050 % | -1,1 | +0,001 % | +0,0 | -2,5 % | +0,1 % | -1,9 | ne tient pas |
| A : IBS sous 0,2, un jour, actions | 7463 | +0,254 % | 0,325 % | -0,120 % | -1,4 | -0,075 % | -0,6 | -5,6 % | -3,8 % | -3,9 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, marchés de la source | 5920 | +0,006 % | 0,044 % | -0,029 % | -1,0 | -0,054 % | -1,6 | -2,0 % | -3,9 % | -0,3 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, tous les marchés | 27184 | -0,019 % | 0,225 % | -0,189 % | -3,5 | -0,344 % | -5,9 | -9,6 % | -22,1 % | -3,1 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, matières premières | 2533 | +0,044 % | 0,278 % | -0,301 % | -5,1 | -0,157 % | -1,7 | -15,5 % | -8,8 % | -4,3 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, crypto | 5510 | -0,116 % | 0,500 % | -0,523 % | -2,0 | -0,700 % | -4,5 | -17,3 % | -51,8 % | -2,0 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, devises | 4566 | +0,011 % | 0,016 % | -0,026 % | -1,9 | -0,015 % | -1,0 | -1,4 % | -0,9 % | -2,0 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, indices | 5920 | +0,006 % | 0,044 % | -0,029 % | -1,0 | -0,054 % | -1,6 | -2,0 % | -3,9 % | -0,3 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, actions | 8655 | -0,007 % | 0,269 % | -0,197 % | -3,0 | -0,429 % | -4,8 | -10,8 % | -24,7 % | -2,3 | perd même sans frais |
| A exécutée à l'ouverture suivante, marchés de la source | 4150 | +0,048 % | 0,046 % | -0,043 % | -0,8 | -0,003 % | -0,1 | -2,1 % | -0,1 % | -2,3 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, tous les marchés | 22597 | +0,183 % | 0,248 % | -0,050 % | -0,7 | -0,181 % | -2,6 | -2,2 % | -9,5 % | -6,5 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, matières premières | 2089 | +0,085 % | 0,284 % | -0,281 % | -3,4 | -0,123 % | -1,3 | -11,5 % | -6,1 % | -4,5 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, crypto | 4646 | +0,463 % | 0,503 % | +0,294 % | +0,8 | -0,474 % | -2,6 | +8,5 % | -28,7 % | -3,7 | ne tient pas |
| A exécutée à l'ouverture suivante, devises | 4251 | -0,011 % | 0,017 % | -0,037 % | -2,7 | -0,043 % | -2,5 | -1,9 % | -2,1 % | -3,6 | perd même sans frais |
| A exécutée à l'ouverture suivante, indices | 4150 | +0,048 % | 0,046 % | -0,043 % | -0,8 | -0,003 % | -0,1 | -2,1 % | -0,1 % | -2,3 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, actions | 7461 | +0,220 % | 0,325 % | -0,159 % | -1,8 | -0,094 % | -0,9 | -7,4 % | -4,8 % | -6,9 | perd, mangée par les frais |
| B : tenu jusqu'à un IBS de 0,8, marchés de la source | 2403 | +0,087 % | 0,045 % | -0,143 % | -1,4 | +0,073 % | +0,8 | -4,1 % | +2,2 % | -2,2 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, tous les marchés | 12450 | +0,640 % | 0,239 % | +0,485 % | +2,1 | -0,133 % | -0,8 | +11,4 % | -3,9 % | -2,0 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, matières premières | 1129 | +0,288 % | 0,273 % | -0,093 % | -0,5 | -0,084 % | -0,3 | -2,1 % | -2,3 % | -1,4 | perd, mangée par les frais |
| B : tenu jusqu'à un IBS de 0,8, crypto | 2685 | +1,463 % | 0,504 % | +2,296 % | +2,0 | -0,841 % | -2,1 | +38,0 % | -29,6 % | -1,3 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, devises | 2172 | +0,037 % | 0,017 % | -0,052 % | -1,4 | +0,000 % | +0,0 | -1,3 % | +0,0 % | -1,2 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, indices | 2403 | +0,087 % | 0,045 % | -0,143 % | -1,4 | +0,073 % | +0,8 | -4,1 % | +2,2 % | -2,2 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, actions | 4061 | +0,842 % | 0,289 % | +0,427 % | +1,4 | +0,386 % | +1,6 | +11,1 % | +10,1 % | -1,4 | positive, sous la barre |
| C : Quantitativo, marchés de la source | 998 | +0,326 % | 0,047 % | +0,035 % | +0,2 | +0,424 % | +2,5 | +0,4 % | +4,6 % | +0,3 | positive, sous la barre |
| C : Quantitativo, tous les marchés | 5165 | +1,053 % | 0,252 % | +0,849 % | +2,4 | +0,251 % | +1,0 | +8,5 % | +3,0 % | -0,2 | positive, sous la barre |
| C : Quantitativo, matières premières | 478 | +0,158 % | 0,288 % | -0,554 % | -1,4 | +0,205 % | +0,6 | -5,0 % | +2,5 % | -1,4 | ne tient pas |
| C : Quantitativo, crypto | 1083 | +2,604 % | 0,506 % | +3,710 % | +2,9 | +0,058 % | +0,1 | +24,1 % | +0,9 % | +0,1 | positive, sous la barre |
| C : Quantitativo, devises | 873 | +0,018 % | 0,017 % | -0,082 % | -1,2 | -0,015 % | -0,2 | -0,9 % | -0,2 % | -1,1 | perd, mangée par les frais |
| C : Quantitativo, indices | 998 | +0,326 % | 0,047 % | +0,035 % | +0,2 | +0,424 % | +2,5 | +0,4 % | +4,6 % | +0,3 | positive, sous la barre |
| C : Quantitativo, actions | 1733 | +1,271 % | 0,320 % | +0,924 % | +1,2 | +0,506 % | +1,2 | +10,4 % | +5,7 % | -0,1 | positive, sous la barre |
| C exécutée à l'ouverture suivante, marchés de la source | 998 | +0,308 % | 0,047 % | +0,022 % | +0,1 | +0,400 % | +2,4 | +0,3 % | +4,4 % | +0,0 | positive, sous la barre |
| C exécutée à l'ouverture suivante, tous les marchés | 5165 | +1,102 % | 0,253 % | +0,946 % | +2,4 | +0,221 % | +0,9 | +9,4 % | +2,6 % | -0,5 | positive, sous la barre |
| C exécutée à l'ouverture suivante, matières premières | 478 | +0,042 % | 0,288 % | -0,691 % | -1,8 | +0,126 % | +0,4 | -6,3 % | +1,6 % | -2,0 | ne tient pas |
| C exécutée à l'ouverture suivante, crypto | 1083 | +2,478 % | 0,508 % | +3,432 % | +2,8 | +0,061 % | +0,1 | +22,3 % | +0,9 % | -0,6 | positive, sous la barre |
| C exécutée à l'ouverture suivante, devises | 873 | +0,008 % | 0,017 % | -0,096 % | -1,4 | -0,014 % | -0,2 | -1,0 % | -0,1 % | -1,3 | perd, mangée par les frais |
| C exécutée à l'ouverture suivante, indices | 998 | +0,308 % | 0,047 % | +0,022 % | +0,1 | +0,400 % | +2,4 | +0,3 % | +4,4 % | +0,0 | positive, sous la barre |
| C exécutée à l'ouverture suivante, actions | 1733 | +1,542 % | 0,322 % | +1,362 % | +1,4 | +0,438 % | +1,0 | +15,4 % | +4,9 % | +0,1 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, marchés de la source | 409 | +0,335 % | 0,046 % | +0,011 % | +0,0 | +0,554 % | +2,9 | +0,1 % | +2,6 % | +0,4 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, tous les marchés | 2398 | +1,970 % | 0,259 % | +1,798 % | +1,7 | +1,169 % | +1,1 | +8,3 % | +6,4 % | +1,3 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, matières premières | 231 | -0,199 % | 0,305 % | -0,923 % | -1,8 | -0,071 % | -0,2 | -4,2 % | -0,4 % | -2,0 | perd même sans frais |
| D : RSI(3) sous 10 et IBS sous 0,5, crypto | 583 | +3,808 % | 0,509 % | +6,122 % | +1,7 | -0,006 % | -0,0 | +22,6 % | -0,0 % | +1,0 | ne tient pas |
| D : RSI(3) sous 10 et IBS sous 0,5, devises | 473 | +0,015 % | 0,017 % | -0,030 % | -0,4 | -0,102 % | -1,0 | -0,2 % | -0,5 % | -0,8 | perd, mangée par les frais |
| D : RSI(3) sous 10 et IBS sous 0,5, indices | 409 | +0,335 % | 0,046 % | +0,011 % | +0,0 | +0,554 % | +2,9 | +0,1 % | +2,6 % | +0,4 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, actions | 702 | +3,426 % | 0,322 % | +2,371 % | +0,9 | +4,052 % | +1,1 | +10,4 % | +19,4 % | +1,1 | positive, sous la barre |
| C exécutée à l'ouverture suivante, MSFT (un des trois meilleurs marchés à la sélection) | 127 | +0,996 % | 0,103 % | +1,087 % | +4,2 | +0,082 % | +0,2 | +11,8 % | +0,9 % | +1,3 | pas confirmée |
| C : Quantitativo, MSFT (un des trois meilleurs marchés à la sélection) | 127 | +1,172 % | 0,103 % | +1,314 % | +4,1 | +0,158 % | +0,3 | +14,3 % | +1,7 % | +2,0 | pas confirmée |
| B : tenu jusqu'à un IBS de 0,8, MSFT (un des trois meilleurs marchés à la sélection) | 346 | +0,814 % | 0,103 % | +0,777 % | +4,0 | +0,139 % | +0,4 | +24,2 % | +3,5 % | +1,6 | pas confirmée |
| C : Quantitativo, crypto, marché agité (adaptation retenue) | 397 | +4,203 % | 0,510 % | +6,266 % | +3,1 | +1,453 % | +1,6 | +13,3 % | +9,1 % | +1,8 | pas confirmée |
| C exécutée à l'ouverture suivante, crypto, marché agité (adaptation retenue) | 448 | +3,945 % | 0,515 % | +5,715 % | +3,2 | +1,299 % | +1,4 | +14,0 % | +9,0 % | +1,3 | pas confirmée |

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

Bougies journalières du courtier (douze ans) :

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

Bougies journalières du courtier (douze ans) :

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
| deux baisses de suite, tous les marchés | 12196 | +0,114 % | 0,217 % | -0,127 % | -2,3 | -0,147 % | -2,2 | -2,9 % | -4,9 % | -6,3 | perd, mangée par les frais |
| deux baisses de suite, matières premières | 1050 | +0,110 % | 0,289 % | -0,251 % | -3,3 | -0,103 % | -0,8 | -6,5 % | -2,4 % | -3,6 | perd, mangée par les frais |
| deux baisses de suite, crypto | 2016 | +0,256 % | 0,501 % | -0,197 % | -0,7 | -0,369 % | -2,0 | -2,0 % | -12,3 % | -4,1 | perd, mangée par les frais |
| deux baisses de suite, devises | 2099 | +0,018 % | 0,017 % | -0,023 % | -1,6 | +0,012 % | +0,6 | -0,6 % | +0,3 % | -1,0 | ne tient pas |
| deux baisses de suite, indices | 2481 | +0,033 % | 0,043 % | -0,065 % | -1,5 | -0,014 % | -0,3 | -1,8 % | -0,6 % | -2,6 | perd, mangée par les frais |
| deux baisses de suite, actions | 4550 | +0,141 % | 0,263 % | -0,160 % | -2,0 | -0,147 % | -1,3 | -4,5 % | -5,5 % | -4,7 | perd, mangée par les frais |
| trois baisses de suite, tous les marchés | 5202 | +0,175 % | 0,224 % | -0,084 % | -1,0 | -0,078 % | -0,9 | -0,8 % | -1,1 % | -3,5 | perd, mangée par les frais |
| trois baisses de suite, matières premières | 425 | +0,045 % | 0,296 % | -0,351 % | -2,8 | -0,123 % | -0,6 | -3,7 % | -1,2 % | -2,8 | perd, mangée par les frais |
| trois baisses de suite, crypto | 834 | +0,488 % | 0,501 % | -0,068 % | -0,1 | -0,079 % | -0,3 | -0,3 % | -1,1 % | -1,7 | perd, mangée par les frais |
| trois baisses de suite, devises | 901 | +0,017 % | 0,017 % | +0,002 % | +0,1 | -0,032 % | -1,0 | +0,0 % | -0,4 % | -0,7 | ne tient pas |
| trois baisses de suite, indices | 1025 | +0,073 % | 0,045 % | -0,060 % | -1,1 | +0,062 % | +1,0 | -0,7 % | +1,1 % | -1,0 | ne tient pas |
| trois baisses de suite, actions | 2017 | +0,196 % | 0,278 % | -0,077 % | -0,6 | -0,166 % | -1,2 | -1,0 % | -2,8 % | -2,9 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, tous les marchés | 13051 | +0,085 % | 0,269 % | -0,234 % | -8,0 | -0,123 % | -0,7 | -5,6 % | -3,9 % | -4,4 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, matières premières | 1277 | -0,000 % | 0,313 % | -0,310 % | -6,9 | -0,342 % | -12,0 | -8,0 % | -9,8 % | -11,3 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, crypto | 3020 | +0,002 % | 0,501 % | -0,500 % | -7,9 | -0,498 % | -153,4 | -8,2 % | -22,5 % | -27,3 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, devises | 2468 | -0,001 % | 0,017 % | -0,022 % | -9,7 | -0,021 % | -5,8 | -0,7 % | -0,6 % | -11,3 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, indices | 2101 | +0,039 % | 0,049 % | -0,007 % | -0,2 | -0,046 % | -2,0 | -0,2 % | -1,2 % | -2,1 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, actions | 4185 | +0,244 % | 0,347 % | -0,339 % | -4,9 | +0,304 % | +0,5 | -8,9 % | +8,8 % | -1,3 | ne tient pas |
| trois baisses de suite, AAPL (un des trois meilleurs marchés à la sélection) | 190 | +0,285 % | 0,091 % | +0,405 % | +2,9 | -0,169 % | -1,1 | +7,3 % | -3,6 % | +0,6 | ne tient pas |
| trois baisses de suite, USDCAD (un des trois meilleurs marchés à la sélection) | 145 | +0,069 % | 0,014 % | +0,113 % | +2,4 | -0,049 % | -1,1 | +1,3 % | -0,8 % | +1,1 | ne tient pas |
| trois baisses de suite, MSFT (un des trois meilleurs marchés à la sélection) | 169 | +0,419 % | 0,102 % | +0,373 % | +2,2 | +0,103 % | +0,5 | +6,5 % | +1,5 % | +1,5 | positive, sous la barre |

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

Bougies journalières du courtier (douze ans) :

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
| 7 jours, marchés de la source | 687 | +0,136 % | 0,043 % | -0,407 % | -1,0 | +0,108 % | +0,5 | -3,1 % | +1,2 % | -2,0 | ne tient pas |
| 7 jours, tous les marchés | 3212 | +0,418 % | 0,210 % | -0,197 % | -0,7 | +0,051 % | +0,2 | -1,2 % | +0,5 % | -5,1 | ne tient pas |
| 7 jours, matières premières | 291 | +0,460 % | 0,288 % | +0,065 % | +0,2 | -0,211 % | -0,3 | +0,5 % | -1,4 % | -1,0 | ne tient pas |
| 7 jours, crypto | 509 | -0,247 % | 0,499 % | -2,466 % | -1,7 | -0,827 % | -0,9 | -6,0 % | -7,2 % | -5,0 | perd même sans frais |
| 7 jours, devises | 568 | -0,005 % | 0,017 % | -0,201 % | -2,0 | -0,015 % | -0,1 | -1,4 % | -0,1 % | -1,8 | perd même sans frais |
| 7 jours, indices | 687 | +0,136 % | 0,043 % | -0,407 % | -1,0 | +0,108 % | +0,5 | -3,1 % | +1,2 % | -2,0 | ne tient pas |
| 7 jours, actions | 1157 | +1,075 % | 0,258 % | +0,433 % | +1,1 | +0,720 % | +1,3 | +3,2 % | +6,8 % | -2,3 | positive, sous la barre |
| 5 jours, marchés de la source | 1013 | +0,132 % | 0,043 % | -0,234 % | -0,9 | +0,091 % | +0,6 | -2,7 % | +1,5 % | -1,7 | ne tient pas |
| 5 jours, tous les marchés | 4757 | +0,320 % | 0,212 % | -0,136 % | -0,7 | -0,042 % | -0,2 | -1,2 % | -0,5 % | -5,7 | perd, mangée par les frais |
| 5 jours, matières premières | 426 | +0,045 % | 0,295 % | -0,372 % | -1,3 | -0,427 % | -0,9 | -4,0 % | -4,0 % | -2,4 | perd, mangée par les frais |
| 5 jours, crypto | 778 | +0,219 % | 0,500 % | -0,850 % | -0,9 | -0,631 % | -1,0 | -3,2 % | -8,2 % | -4,8 | perd, mangée par les frais |
| 5 jours, devises | 817 | -0,031 % | 0,017 % | -0,151 % | -2,2 | -0,080 % | -0,8 | -1,5 % | -0,9 % | -2,4 | perd même sans frais |
| 5 jours, indices | 1013 | +0,132 % | 0,043 % | -0,234 % | -0,9 | +0,091 % | +0,6 | -2,7 % | +1,5 % | -1,7 | ne tient pas |
| 5 jours, actions | 1723 | +0,710 % | 0,254 % | +0,183 % | +0,7 | +0,398 % | +1,1 | +2,0 % | +5,4 % | -3,0 | positive, sous la barre |
| 10 jours, marchés de la source | 488 | +0,393 % | 0,043 % | -0,377 % | -0,8 | +0,442 % | +1,9 | -2,1 % | +3,6 % | -1,4 | ne tient pas |
| 10 jours, tous les marchés | 2177 | +0,527 % | 0,205 % | -0,139 % | -0,3 | -0,055 % | -0,1 | -0,6 % | -0,3 % | -5,1 | perd, mangée par les frais |
| 10 jours, matières premières | 189 | +0,436 % | 0,281 % | +0,033 % | +0,1 | -0,467 % | -0,5 | +0,2 % | -2,1 % | -1,3 | ne tient pas |
| 10 jours, crypto | 336 | -0,457 % | 0,499 % | -3,021 % | -1,5 | -1,292 % | -1,1 | -5,2 % | -7,3 % | -5,3 | perd même sans frais |
| 10 jours, devises | 385 | +0,072 % | 0,016 % | -0,177 % | -1,5 | +0,025 % | +0,1 | -0,8 % | +0,1 % | -1,2 | ne tient pas |
| 10 jours, indices | 488 | +0,393 % | 0,043 % | -0,377 % | -0,8 | +0,442 % | +1,9 | -2,1 % | +3,6 % | -1,4 | ne tient pas |
| 10 jours, actions | 779 | +1,282 % | 0,254 % | +0,758 % | +1,2 | +0,483 % | +0,7 | +3,7 % | +3,1 % | -2,5 | positive, sous la barre |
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

Bougies journalières du courtier (douze ans) :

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
| lundi en baisse, stop à 2 ATR(14), tous les marchés | 10090 | +0,329 % | 0,238 % | +0,085 % | +0,4 | +0,025 % | +0,1 | +1,7 % | +0,6 % | -0,3 | positive, sous la barre |
| lundi en baisse, stop à 2 ATR(14), matières premières | 1081 | -0,087 % | 0,291 % | -0,366 % | -3,8 | -0,449 % | -3,4 | -8,2 % | -10,5 % | -5,5 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), crypto | 1937 | +0,127 % | 0,500 % | -0,424 % | -1,1 | -0,444 % | -1,5 | -5,2 % | -11,3 % | -3,0 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), devises | 2040 | -0,007 % | 0,017 % | -0,030 % | -1,7 | -0,036 % | -1,4 | -0,7 % | -0,9 % | -2,2 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), indices | 1903 | +0,059 % | 0,046 % | +0,049 % | +0,7 | -0,132 % | -1,7 | +1,1 % | -2,9 % | -0,7 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), actions | 3129 | +0,981 % | 0,317 % | +0,573 % | +0,8 | +0,760 % | +0,9 | +11,4 % | +15,8 % | +0,9 | positive, sous la barre |
| lundi en baisse, sans stop, tous les marchés | 10090 | +0,342 % | 0,238 % | +0,101 % | +0,4 | +0,034 % | +0,1 | +2,0 % | +0,8 % | -0,2 | positive, sous la barre |
| lundi en baisse, sans stop, matières premières | 1081 | -0,077 % | 0,291 % | -0,350 % | -3,8 | -0,449 % | -3,4 | -7,8 % | -10,5 % | -5,5 | perd même sans frais |
| lundi en baisse, sans stop, crypto | 1937 | +0,165 % | 0,500 % | -0,370 % | -0,9 | -0,425 % | -1,4 | -4,5 % | -10,8 % | -2,9 | perd, mangée par les frais |
| lundi en baisse, sans stop, devises | 2040 | -0,005 % | 0,017 % | -0,030 % | -1,7 | -0,030 % | -1,2 | -0,7 % | -0,7 % | -2,1 | perd même sans frais |
| lundi en baisse, sans stop, indices | 1903 | +0,058 % | 0,046 % | +0,046 % | +0,7 | -0,130 % | -1,7 | +1,1 % | -2,8 % | -0,7 | ne tient pas |
| lundi en baisse, sans stop, actions | 3129 | +0,995 % | 0,317 % | +0,591 % | +0,9 | +0,766 % | +0,9 | +11,8 % | +15,9 % | +0,9 | positive, sous la barre |
| lundi en baisse et IBS sous 0,2 (hypothèse), tous les marchés | 3424 | +0,194 % | 0,234 % | -0,080 % | -0,6 | -0,040 % | -0,2 | -0,5 % | -0,3 % | -1,8 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), matières premières | 360 | +0,042 % | 0,279 % | -0,330 % | -2,1 | -0,111 % | -0,6 | -2,4 % | -0,9 % | -2,4 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), crypto | 662 | +0,093 % | 0,500 % | -0,687 % | -1,3 | -0,246 % | -0,5 | -3,0 % | -2,1 % | -2,1 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), devises | 705 | -0,007 % | 0,017 % | -0,025 % | -0,9 | -0,048 % | -1,3 | -0,2 % | -0,4 % | -1,5 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), indices | 657 | +0,133 % | 0,046 % | +0,098 % | +1,1 | -0,013 % | -0,1 | +0,8 % | -0,1 % | +0,5 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), actions | 1040 | +0,486 % | 0,313 % | +0,146 % | +0,6 | +0,158 % | +0,7 | +1,0 % | +1,1 % | -0,1 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), tous les marchés | 7888 | +0,453 % | 0,240 % | +0,210 % | +0,7 | +0,141 % | +0,4 | +3,2 % | +2,6 % | +0,3 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), matières premières | 871 | -0,043 % | 0,297 % | -0,326 % | -3,2 | -0,409 % | -2,8 | -5,7 % | -8,2 % | -4,6 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), crypto | 1580 | +0,284 % | 0,501 % | -0,254 % | -0,6 | -0,301 % | -1,0 | -2,5 % | -6,3 % | -2,3 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), devises | 1661 | +0,001 % | 0,017 % | -0,027 % | -1,4 | -0,019 % | -0,8 | -0,5 % | -0,4 % | -1,6 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), indices | 1393 | +0,078 % | 0,047 % | +0,058 % | +0,8 | -0,097 % | -1,3 | +1,0 % | -1,5 % | -0,4 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), actions | 2383 | +1,282 % | 0,313 % | +0,886 % | +1,0 | +1,039 % | +0,9 | +13,4 % | +16,5 % | +1,1 | positive, sous la barre |
| contrôle : tous les lundis, tous les marchés | 21645 | +0,261 % | 0,230 % | +0,117 % | +0,6 | -0,183 % | -1,3 | +4,8 % | -9,2 % | -0,9 | ne tient pas |
| contrôle : tous les lundis, matières premières | 2317 | -0,011 % | 0,300 % | -0,308 % | -4,3 | -0,360 % | -3,9 | -14,4 % | -18,8 % | -6,3 | perd même sans frais |
| contrôle : tous les lundis, crypto | 3857 | +0,477 % | 0,501 % | +0,694 % | +0,7 | -0,767 % | -3,7 | +15,9 % | -40,2 % | -0,8 | ne tient pas |
| contrôle : tous les lundis, devises | 4375 | +0,009 % | 0,017 % | -0,014 % | -1,3 | -0,018 % | -1,4 | -0,7 % | -0,9 % | -1,9 | perd, mangée par les frais |
| contrôle : tous les lundis, indices | 4228 | +0,045 % | 0,046 % | +0,001 % | +0,0 | -0,069 % | -1,3 | +0,0 % | -3,6 % | -1,5 | ne tient pas |
| contrôle : tous les lundis, actions | 6868 | +0,523 % | 0,303 % | +0,187 % | +0,6 | +0,211 % | +0,5 | +8,0 % | +10,0 % | +0,1 | positive, sous la barre |
| contrôle : mardi en baisse, tous les marchés | 11162 | +0,292 % | 0,240 % | +0,044 % | +0,4 | -0,002 % | -0,0 | +0,9 % | -0,0 % | -1,1 | ne tient pas |
| contrôle : mardi en baisse, matières premières | 1160 | +0,122 % | 0,302 % | -0,159 % | -1,9 | -0,260 % | -1,8 | -3,7 % | -6,9 % | -3,0 | perd, mangée par les frais |
| contrôle : mardi en baisse, crypto | 2015 | +0,931 % | 0,502 % | +0,732 % | +1,0 | +0,073 % | +0,2 | +8,4 % | +2,1 % | +0,2 | positive, sous la barre |
| contrôle : mardi en baisse, devises | 2136 | +0,004 % | 0,017 % | -0,015 % | -0,9 | -0,033 % | -1,2 | -0,4 % | -0,8 % | -1,5 | perd, mangée par les frais |
| contrôle : mardi en baisse, indices | 2099 | +0,098 % | 0,046 % | +0,048 % | +0,9 | -0,004 % | -0,0 | +1,2 % | -0,1 % | +0,0 | ne tient pas |
| contrôle : mardi en baisse, actions | 3752 | +0,275 % | 0,315 % | -0,117 % | -1,0 | +0,035 % | +0,2 | -2,7 % | +0,9 % | -2,2 | ne tient pas |
| contrôle : mercredi en baisse, tous les marchés | 10811 | +0,025 % | 0,240 % | -0,132 % | -1,2 | -0,413 % | -3,0 | -2,7 % | -10,7 % | -4,2 | perd, mangée par les frais |
| contrôle : mercredi en baisse, matières premières | 1153 | +0,078 % | 0,301 % | -0,277 % | -2,5 | -0,175 % | -1,4 | -6,3 % | -4,7 % | -3,2 | perd, mangée par les frais |
| contrôle : mercredi en baisse, crypto | 1919 | -0,141 % | 0,500 % | -0,006 % | -0,0 | -1,280 % | -3,6 | -0,1 % | -34,3 % | -3,5 | perd même sans frais |
| contrôle : mercredi en baisse, devises | 2127 | -0,020 % | 0,017 % | -0,055 % | -2,5 | -0,025 % | -1,0 | -1,4 % | -0,6 % | -2,8 | perd même sans frais |
| contrôle : mercredi en baisse, indices | 1981 | +0,038 % | 0,046 % | -0,083 % | -1,0 | +0,067 % | +0,9 | -1,9 % | +1,7 % | -1,0 | ne tient pas |
| contrôle : mercredi en baisse, actions | 3631 | +0,115 % | 0,320 % | -0,209 % | -1,5 | -0,257 % | -1,3 | -4,6 % | -6,6 % | -3,5 | perd, mangée par les frais |
| contrôle : jeudi en baisse, tous les marchés | 11180 | +0,002 % | 0,241 % | -0,252 % | -2,9 | -0,288 % | -1,9 | -5,3 % | -7,6 % | -4,9 | perd, mangée par les frais |
| contrôle : jeudi en baisse, matières premières | 1156 | -0,086 % | 0,308 % | -0,353 % | -4,2 | -0,531 % | -3,4 | -8,5 % | -13,2 % | -5,8 | perd même sans frais |
| contrôle : jeudi en baisse, crypto | 2044 | +0,098 % | 0,500 % | -0,369 % | -0,9 | -0,538 % | -1,5 | -4,2 % | -15,7 % | -2,9 | perd, mangée par les frais |
| contrôle : jeudi en baisse, devises | 2203 | +0,000 % | 0,017 % | -0,036 % | -1,8 | -0,002 % | -0,1 | -0,9 % | -0,1 % | -1,7 | perd, mangée par les frais |
| contrôle : jeudi en baisse, indices | 2046 | -0,017 % | 0,047 % | -0,096 % | -1,4 | -0,071 % | -0,8 | -2,4 % | -1,7 % | -2,1 | perd même sans frais |
| contrôle : jeudi en baisse, actions | 3731 | -0,012 % | 0,316 % | -0,400 % | -3,3 | -0,265 % | -1,5 | -9,2 % | -7,0 % | -5,2 | perd même sans frais |
| contrôle : vendredi en baisse, tous les marchés | 10855 | +0,087 % | 0,234 % | -0,210 % | -2,6 | -0,191 % | -1,9 | -4,4 % | -4,7 % | -5,2 | perd, mangée par les frais |
| contrôle : vendredi en baisse, matières premières | 1136 | +0,120 % | 0,301 % | -0,361 % | -3,4 | +0,009 % | +0,1 | -8,2 % | +0,2 % | -3,2 | ne tient pas |
| contrôle : vendredi en baisse, crypto | 1791 | +0,033 % | 0,500 % | -0,118 % | -0,4 | -0,932 % | -3,5 | -1,3 % | -22,0 % | -4,1 | perd, mangée par les frais |
| contrôle : vendredi en baisse, devises | 2157 | +0,055 % | 0,017 % | +0,009 % | +0,5 | +0,024 % | +1,2 | +0,2 % | +0,6 % | +1,0 | positive, sous la barre |
| contrôle : vendredi en baisse, indices | 1987 | +0,075 % | 0,047 % | -0,137 % | -1,6 | +0,169 % | +2,2 | -3,3 % | +3,9 % | -1,1 | ne tient pas |
| contrôle : vendredi en baisse, actions | 3784 | +0,127 % | 0,310 % | -0,369 % | -2,6 | -0,030 % | -0,2 | -8,8 % | -0,8 % | -3,7 | perd, mangée par les frais |
| contrôle : mardi en baisse, IT40 (un des trois meilleurs marchés à la sélection) | 278 | +0,237 % | 0,030 % | +0,252 % | +2,7 | +0,036 % | +0,2 | +6,0 % | +0,8 % | +1,8 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), MU (un des trois meilleurs marchés à la sélection) | 199 | +0,593 % | 0,070 % | +0,651 % | +2,3 | +0,189 % | +0,5 | +11,0 % | +3,1 % | +1,5 | positive, sous la barre |
| contrôle : vendredi en baisse, EURJPY (un des trois meilleurs marchés à la sélection) | 319 | +0,119 % | 0,012 % | +0,079 % | +2,2 | +0,091 % | +2,2 | +2,2 % | +2,2 % | +2,7 | positive, sous la barre |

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

Bougies journalières du courtier (douze ans) :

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
| réglages de l'article, marchés de la source | 808 | +0,699 % | 0,326 % | +0,213 % | +0,7 | +0,407 % | +1,2 | +1,0 % | +2,9 % | -1,1 | positive, sous la barre |
| réglages de l'article, tous les marchés | 1789 | +0,318 % | 0,350 % | -0,392 % | -1,2 | +0,135 % | +0,4 | -1,3 % | +0,7 % | -3,0 | ne tient pas |
| réglages de l'article, matières premières | 235 | -0,103 % | 0,334 % | -0,565 % | -1,5 | -0,355 % | -0,8 | -3,2 % | -2,0 % | -2,1 | perd même sans frais |
| réglages de l'article, crypto | 552 | -0,012 % | 0,499 % | -1,712 % | -1,6 | -0,063 % | -0,1 | -5,2 % | -0,6 % | -2,9 | perd même sans frais |
| réglages de l'article, devises | 31 | +0,414 % | 0,017 % | +0,395 % | +1,4 | -0,012 % | n. d. | +0,3 % | -0,0 % | +1,4 | trop peu de trades |
| réglages de l'article, indices | 163 | +0,132 % | 0,047 % | -0,206 % | -0,4 | +0,284 % | +0,8 | -0,5 % | +0,8 % | -0,3 | ne tient pas |
| réglages de l'article, actions | 808 | +0,699 % | 0,326 % | +0,213 % | +0,7 | +0,407 % | +1,2 | +1,0 % | +2,9 % | -1,1 | positive, sous la barre |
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

Bougies journalières du courtier (douze ans) :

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
| RSI cumulé sous 35, marchés de la source | 547 | +0,201 % | 0,044 % | -0,168 % | -0,5 | +0,266 % | +1,8 | -1,1 % | +2,5 % | -0,5 | ne tient pas |
| RSI cumulé sous 35, tous les marchés | 2641 | +0,462 % | 0,214 % | +0,066 % | +0,3 | +0,138 % | +0,7 | +0,3 % | +1,0 % | -3,2 | positive, sous la barre |
| RSI cumulé sous 35, matières premières | 225 | +0,169 % | 0,289 % | -0,048 % | -0,1 | -0,554 % | -1,2 | -0,3 % | -2,9 % | -1,3 | perd, mangée par les frais |
| RSI cumulé sous 35, crypto | 438 | +0,925 % | 0,502 % | -0,292 % | -0,3 | +0,320 % | +0,6 | -0,6 % | +2,4 % | -2,6 | ne tient pas |
| RSI cumulé sous 35, devises | 458 | +0,060 % | 0,017 % | -0,055 % | -0,7 | +0,061 % | +0,6 | -0,3 % | +0,4 % | -0,3 | ne tient pas |
| RSI cumulé sous 35, indices | 547 | +0,201 % | 0,044 % | -0,168 % | -0,5 | +0,266 % | +1,8 | -1,1 % | +2,5 % | -0,5 | ne tient pas |
| RSI cumulé sous 35, actions | 973 | +0,657 % | 0,254 % | +0,361 % | +1,1 | +0,096 % | +0,2 | +2,3 % | +0,7 % | -1,8 | positive, sous la barre |
| RSI cumulé sous 50, marchés de la source | 764 | +0,169 % | 0,043 % | -0,067 % | -0,2 | +0,085 % | +0,6 | -0,6 % | +1,0 % | -0,8 | ne tient pas |
| RSI cumulé sous 50, tous les marchés | 3623 | +0,314 % | 0,213 % | -0,120 % | -0,7 | +0,036 % | +0,2 | -0,8 % | +0,4 % | -4,8 | ne tient pas |
| RSI cumulé sous 50, matières premières | 331 | +0,148 % | 0,290 % | -0,133 % | -0,5 | -0,463 % | -1,0 | -1,1 % | -3,4 % | -1,6 | perd, mangée par les frais |
| RSI cumulé sous 50, crypto | 610 | +0,335 % | 0,501 % | -0,970 % | -1,0 | -0,215 % | -0,4 | -2,9 % | -2,2 % | -4,0 | perd, mangée par les frais |
| RSI cumulé sous 50, devises | 636 | +0,060 % | 0,017 % | -0,044 % | -0,7 | +0,044 % | +0,6 | -0,3 % | +0,4 % | -0,4 | ne tient pas |
| RSI cumulé sous 50, indices | 764 | +0,169 % | 0,043 % | -0,067 % | -0,2 | +0,085 % | +0,6 | -0,6 % | +1,0 % | -0,8 | ne tient pas |
| RSI cumulé sous 50, actions | 1282 | +0,558 % | 0,256 % | +0,057 % | +0,2 | +0,294 % | +0,8 | +0,5 % | +3,1 % | -2,5 | positive, sous la barre |
| R3, marchés de la source | 227 | +0,129 % | 0,048 % | -0,586 % | -0,8 | +0,531 % | +3,3 | -1,6 % | +2,1 % | -0,6 | ne tient pas |
| R3, tous les marchés | 1177 | +0,740 % | 0,226 % | +0,415 % | +1,3 | +0,252 % | +0,7 | +0,9 % | +0,8 % | -1,5 | positive, sous la barre |
| R3, matières premières | 93 | +0,091 % | 0,301 % | -0,265 % | -0,4 | -0,503 % | -0,7 | -0,6 % | -1,1 % | -1,1 | perd, mangée par les frais |
| R3, crypto | 195 | +2,083 % | 0,505 % | +1,339 % | +0,7 | +1,161 % | +1,5 | +1,3 % | +3,9 % | -0,9 | positive, sous la barre |
| R3, devises | 214 | +0,090 % | 0,016 % | +0,103 % | +1,0 | -0,180 % | -0,8 | +0,3 % | -0,5 % | +0,0 | ne tient pas |
| R3, indices | 227 | +0,129 % | 0,048 % | -0,586 % | -0,8 | +0,531 % | +3,3 | -1,6 % | +2,1 % | -0,6 | ne tient pas |
| R3, actions | 448 | +0,909 % | 0,280 % | +0,971 % | +2,2 | -0,205 % | -0,2 | +2,7 % | -0,8 % | -0,9 | ne tient pas |
| RSI-25, achat en deux fois, marchés de la source | 638 | +0,133 % | 0,021 % | -0,134 % | -0,4 | +0,197 % | +2,0 | -1,0 % | +2,0 % | -0,5 | ne tient pas |
| RSI-25, achat en deux fois, tous les marchés | 2985 | +0,333 % | 0,107 % | +0,067 % | +0,3 | +0,148 % | +0,9 | +0,4 % | +1,2 % | -2,7 | positive, sous la barre |
| RSI-25, achat en deux fois, matières premières | 256 | +0,114 % | 0,138 % | +0,048 % | +0,2 | -0,385 % | -1,3 | +0,3 % | -2,4 % | -1,2 | ne tient pas |
| RSI-25, achat en deux fois, crypto | 522 | +1,041 % | 0,253 % | +0,662 % | +1,0 | +0,435 % | +0,8 | +1,8 % | +3,8 % | -1,9 | positive, sous la barre |
| RSI-25, achat en deux fois, devises | 529 | +0,055 % | 0,008 % | +0,008 % | +0,1 | -0,008 % | -0,1 | +0,1 % | -0,1 % | -0,0 | ne tient pas |
| RSI-25, achat en deux fois, indices | 638 | +0,133 % | 0,021 % | -0,134 % | -0,4 | +0,197 % | +2,0 | -1,0 % | +2,0 % | -0,5 | ne tient pas |
| RSI-25, achat en deux fois, actions | 1040 | +0,296 % | 0,128 % | +0,031 % | +0,1 | +0,084 % | +0,3 | +0,2 % | +0,7 % | -2,3 | positive, sous la barre |
| TPS, achat en quatre fois, marchés de la source | 1294 | +0,053 % | 0,009 % | -0,076 % | -0,7 | +0,121 % | +4,7 | -1,1 % | +2,7 % | -0,2 | ne tient pas |
| TPS, achat en quatre fois, tous les marchés | 6660 | +0,186 % | 0,046 % | +0,065 % | +1,5 | +0,159 % | +1,9 | +0,8 % | +2,9 % | -0,6 | positive, sous la barre |
| TPS, achat en quatre fois, matières premières | 563 | +0,078 % | 0,057 % | +0,021 % | +0,2 | -0,043 % | -0,4 | +0,3 % | -0,6 % | -0,6 | ne tient pas |
| TPS, achat en quatre fois, crypto | 1177 | +0,576 % | 0,104 % | +0,443 % | +2,4 | +0,385 % | +2,3 | +2,5 % | +7,7 % | +0,4 | positive, sous la barre |
| TPS, achat en quatre fois, devises | 1201 | +0,009 % | 0,003 % | +0,002 % | +0,1 | -0,027 % | -0,8 | +0,0 % | -0,4 % | -0,5 | ne tient pas |
| TPS, achat en quatre fois, indices | 1294 | +0,053 % | 0,009 % | -0,076 % | -0,7 | +0,121 % | +4,7 | -1,1 % | +2,7 % | -0,2 | ne tient pas |
| TPS, achat en quatre fois, actions | 2425 | +0,181 % | 0,055 % | +0,071 % | +1,0 | +0,124 % | +0,6 | +1,1 % | +2,5 % | -0,8 | positive, sous la barre |
| Trois jours de plus bas, marchés de la source | 356 | +0,287 % | 0,042 % | -0,030 % | -0,1 | +0,366 % | +2,6 | -0,1 % | +2,2 % | +0,2 | ne tient pas |
| Trois jours de plus bas, tous les marchés | 1707 | +0,348 % | 0,206 % | +0,093 % | +0,5 | -0,053 % | -0,2 | +0,3 % | -0,3 % | -2,3 | ne tient pas |
| Trois jours de plus bas, matières premières | 141 | +0,406 % | 0,266 % | +0,579 % | +1,7 | -0,748 % | -1,4 | +1,9 % | -2,7 % | -0,2 | ne tient pas |
| Trois jours de plus bas, crypto | 267 | +0,459 % | 0,501 % | -1,275 % | -0,8 | +0,205 % | +0,3 | -1,6 % | +1,0 % | -1,9 | ne tient pas |
| Trois jours de plus bas, devises | 310 | -0,019 % | 0,017 % | -0,061 % | -0,8 | -0,118 % | -1,0 | -0,2 % | -0,5 % | -1,2 | perd même sans frais |
| Trois jours de plus bas, indices | 356 | +0,287 % | 0,042 % | -0,030 % | -0,1 | +0,366 % | +2,6 | -0,1 % | +2,2 % | +0,2 | ne tient pas |
| Trois jours de plus bas, actions | 633 | +0,504 % | 0,254 % | +0,442 % | +1,8 | -0,319 % | -0,5 | +1,8 % | -1,6 % | -1,5 | ne tient pas |
| TPS, achat en quatre fois, MU (un des trois meilleurs marchés à la sélection) | 194 | +0,587 % | 0,014 % | +0,477 % | +6,3 | +0,635 % | +4,3 | +9,3 % | +14,9 % | +4,5 | confirmée |
| TPS, achat en quatre fois, MSFT (un des trois meilleurs marchés à la sélection) | 204 | +0,207 % | 0,020 % | +0,320 % | +6,3 | -0,176 % | -1,4 | +7,1 % | -3,1 % | +1,4 | pas confirmée |
| RSI-25, achat en deux fois, MU (un des trois meilleurs marchés à la sélection) | 91 | +1,685 % | 0,036 % | +1,273 % | +4,3 | +2,018 % | +3,5 | +13,5 % | +19,7 % | +3,5 | confirmée |
| R3, actions, marché agité (adaptation retenue) | 200 | +1,972 % | 0,309 % | +1,907 % | +3,0 | +0,909 % | +0,7 | +2,6 % | +1,5 % | +0,9 | pas confirmée |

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

Bougies journalières du courtier (douze ans) :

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
| plus bas de 8 jours, retournement, marchés de la source | 1475 | +0,139 % | 0,079 % | -0,461 % | -1,4 | -0,554 % | -1,2 | -3,3 % | -3,6 % | -1,4 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, tous les marchés | 3048 | +0,812 % | 0,233 % | +0,557 % | +0,5 | -1,334 % | -1,2 | +3,4 % | -8,8 % | +0,5 | ne tient pas |
| plus bas de 8 jours, retournement, matières premières | 253 | -0,467 % | 0,295 % | -1,861 % | -1,7 | -1,143 % | -0,6 | -9,9 % | -6,1 % | -1,5 | perd même sans frais |
| plus bas de 8 jours, retournement, crypto | 485 | +6,524 % | 0,536 % | +8,544 % | +1,2 | +0,413 % | +0,1 | +27,1 % | +2,6 % | +1,8 | positive, sous la barre |
| plus bas de 8 jours, retournement, devises | 486 | +0,106 % | 0,017 % | -0,428 % | -1,9 | -0,725 % | -3,7 | -2,5 % | -4,5 % | -3,0 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, indices | 736 | +0,370 % | 0,045 % | -0,032 % | -0,1 | -0,180 % | -0,4 | -0,3 % | -1,4 % | +0,3 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, actions | 1088 | -0,823 % | 0,308 % | -0,718 % | -0,6 | -3,467 % | -1,9 | -5,0 % | -24,8 % | -1,8 | perd même sans frais |
| clôture la plus basse de 8 jours, retournement, marchés de la source | 1738 | +0,171 % | 0,081 % | -0,367 % | -1,6 | -0,377 % | -1,0 | -3,0 % | -3,0 % | -1,4 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, tous les marchés | 3684 | +0,654 % | 0,241 % | +0,235 % | +0,3 | -0,872 % | -1,1 | +1,7 % | -7,2 % | +0,0 | ne tient pas |
| clôture la plus basse de 8 jours, retournement, matières premières | 312 | -0,106 % | 0,295 % | -1,064 % | -1,3 | -1,184 % | -0,8 | -6,9 % | -8,1 % | -1,3 | perd même sans frais |
| clôture la plus basse de 8 jours, retournement, crypto | 681 | +5,103 % | 0,527 % | +6,271 % | +1,1 | +0,719 % | +0,3 | +27,3 % | +6,4 % | +1,6 | positive, sous la barre |
| clôture la plus basse de 8 jours, retournement, devises | 604 | +0,204 % | 0,017 % | -0,236 % | -1,1 | -0,453 % | -3,7 | -1,7 % | -3,6 % | -2,0 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, indices | 822 | +0,252 % | 0,046 % | -0,209 % | -0,7 | +0,047 % | +0,1 | -2,2 % | +0,4 % | +0,1 | ne tient pas |
| clôture la plus basse de 8 jours, retournement, actions | 1265 | -1,077 % | 0,307 % | -1,327 % | -1,1 | -2,841 % | -2,3 | -10,8 % | -23,4 % | -2,2 | perd même sans frais |
| sans condition de jours, retournement, marchés de la source | 3406 | -0,014 % | 0,077 % | -0,386 % | -3,9 | -0,226 % | -1,1 | -6,3 % | -3,4 % | -3,2 | perd même sans frais |
| sans condition de jours, retournement, tous les marchés | 7408 | +0,087 % | 0,231 % | -0,302 % | -0,7 | -0,668 % | -1,6 | -4,4 % | -10,8 % | -0,9 | perd, mangée par les frais |
| sans condition de jours, retournement, matières premières | 591 | -0,181 % | 0,282 % | -0,652 % | -1,4 | -1,188 % | -1,5 | -7,9 % | -15,3 % | -1,9 | perd même sans frais |
| sans condition de jours, retournement, crypto | 1250 | +1,500 % | 0,515 % | +2,040 % | +0,6 | -1,017 % | -0,8 | +15,3 % | -17,4 % | +0,8 | ne tient pas |
| sans condition de jours, retournement, devises | 1099 | +0,075 % | 0,017 % | -0,260 % | -2,8 | -0,158 % | -1,5 | -3,2 % | -2,3 % | -3,1 | perd, mangée par les frais |
| sans condition de jours, retournement, indices | 1716 | -0,013 % | 0,045 % | -0,374 % | -3,1 | +0,132 % | +0,6 | -8,3 % | +2,3 % | -1,8 | ne tient pas |
| sans condition de jours, retournement, actions | 2752 | -0,430 % | 0,291 % | -0,918 % | -1,7 | -0,947 % | -1,7 | -16,7 % | -16,0 % | -2,5 | perd même sans frais |
| plus bas de 8 jours, achats seuls, marchés de la source | 737 | +0,853 % | 0,079 % | -0,085 % | -0,2 | +0,437 % | +0,9 | -0,3 % | +1,4 % | -1,5 | ne tient pas |
| plus bas de 8 jours, achats seuls, tous les marchés | 1524 | +4,709 % | 0,236 % | +3,878 % | +1,9 | +2,245 % | +1,2 | +11,8 % | +7,4 % | -1,0 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, matières premières | 127 | +1,184 % | 0,294 % | -0,129 % | -0,1 | +0,341 % | +0,2 | -0,3 % | +0,9 % | -1,1 | ne tient pas |
| plus bas de 8 jours, achats seuls, crypto | 243 | +18,567 % | 0,555 % | +23,951 % | +1,7 | +5,760 % | +0,8 | +38,8 % | +18,3 % | -0,1 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, devises | 243 | +0,197 % | 0,017 % | -0,276 % | -1,3 | -0,284 % | -0,9 | -0,8 % | -0,9 % | -1,5 | perd, mangée par les frais |
| plus bas de 8 jours, achats seuls, indices | 367 | +1,172 % | 0,045 % | +0,043 % | +0,1 | +1,070 % | +2,8 | +0,2 % | +4,1 % | -0,9 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, actions | 544 | +3,743 % | 0,307 % | +2,531 % | +1,1 | +2,231 % | +1,5 | +8,9 % | +8,0 % | -1,9 | positive, sous la barre |
| plus bas de 8 jours, ventes seules, marchés de la source | 738 | -0,573 % | 0,078 % | -0,835 % | -1,6 | -1,550 % | -1,9 | -3,0 % | -5,0 % | -0,6 | perd même sans frais |
| plus bas de 8 jours, ventes seules, tous les marchés | 1524 | -3,086 % | 0,230 % | -2,783 % | -2,0 | -4,872 % | -2,4 | -8,4 % | -16,1 % | +1,9 | perd même sans frais |
| plus bas de 8 jours, ventes seules, matières premières | 126 | -2,131 % | 0,296 % | -3,594 % | -2,3 | -2,662 % | -1,0 | -9,6 % | -7,7 % | -1,3 | perd même sans frais |
| plus bas de 8 jours, ventes seules, crypto | 242 | -5,570 % | 0,517 % | -7,372 % | -1,0 | -4,801 % | -0,9 | -11,8 % | -15,4 % | +2,9 | perd même sans frais |
| plus bas de 8 jours, ventes seules, devises | 243 | +0,015 % | 0,017 % | -0,578 % | -1,8 | -1,178 % | -4,8 | -1,7 % | -3,6 % | -3,0 | perd, mangée par les frais |
| plus bas de 8 jours, ventes seules, indices | 369 | -0,428 % | 0,045 % | -0,107 % | -0,2 | -1,405 % | -1,7 | -0,5 % | -5,4 % | +1,3 | perd même sans frais |
| plus bas de 8 jours, ventes seules, actions | 544 | -5,389 % | 0,308 % | -4,003 % | -2,3 | -9,039 % | -2,6 | -14,0 % | -33,2 % | -0,3 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, marchés de la source | 2302 | +0,050 % | 0,079 % | -0,078 % | -0,9 | -0,218 % | -1,2 | -0,9 % | -2,2 % | -0,7 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, tous les marchés | 4697 | -0,426 % | 0,222 % | -0,429 % | -1,3 | -1,396 % | -3,1 | -4,0 % | -14,1 % | -2,3 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, matières premières | 423 | -0,112 % | 0,284 % | -0,436 % | -1,2 | -0,779 % | -0,9 | -4,0 % | -6,6 % | -1,4 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, crypto | 771 | -1,872 % | 0,511 % | -2,777 % | -1,4 | -2,429 % | -1,9 | -13,7 % | -24,1 % | -1,5 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, devises | 803 | +0,117 % | 0,017 % | +0,015 % | +0,2 | -0,027 % | -0,4 | +0,1 % | -0,3 % | +0,3 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, indices | 1076 | +0,064 % | 0,045 % | -0,005 % | -0,1 | -0,152 % | -0,8 | -0,1 % | -1,7 % | +0,6 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, actions | 1624 | -0,415 % | 0,286 % | -0,116 % | -0,2 | -2,264 % | -2,3 | -1,2 % | -23,2 % | -1,7 | perd même sans frais |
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

Source : David Lucca et Emanuel Moench (Fed de New York, Journal of Finance 2015) ; Kurov, Wolfe et Gilbert pour la suite (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html). 1994 à mars 2011, 131 réunions programmées : +0,49 % par annonce de 14 h la veille à 14 h (Sharpe 1,14), Sharpe 0,84 de clôture à clôture ; 0,29 à 0,52 % sur le DAX, le FTSE 100 et le CAC 40. Kurov, Wolfe et Gilbert (24 heures finissant 15 minutes avant l'annonce) : +0,05 % d'avril 2011 à 2019 (70 annonces) ; +0,09 % sur 2016-2019 pour les 20 annonces suivies d'une conférence de presse. Sans frais.

Règle codée : achat à la clôture du jour de bourse qui précède chaque annonce programmée de la Fed (8 par an, liste de federalreserve.gov, sans les réunions d'urgence), vente à la clôture du jour de l'annonce : la version « clôture à clôture » de l'étude. Sans stop ni filtre. Quand la clôture est celle de la bourse (bougies de séance ; bougies journalières du courtier jusqu'à fin 2018, fin 2023 pour le DE40), elle tombe deux heures après l'annonce de 14 h (New York) pour les indices américains, comme dans l'étude, et avant l'annonce pour les européens, qui mesurent alors la seule attente. Ensuite les bougies journalières du courtier ferment à minuit UTC, cinq à six heures après l'annonce : la tenue prend aussi la réaction, pour les indices européens comme pour les américains. Un jour où la bourse du marché est fermée ne compte pas (le courtier cote quand même) : les annonces du 1er mai 2019 et 2024 ne sont pas jouées à Paris, à Francfort ni sur l'Euro Stoxx 50. Contrôle : le même achat d'un jour, tous les autres jours. Coupe de l'étude selon la volatilité : faute de VIX, la volatilité des 20 derniers jours est comparée à sa médiane des 250 derniers jours (seuil de notre choix).

Relecture de la source : les deux études ont été lues (les 100 000 premiers caractères du rapport de la Fed) ; rien n'a été vérifié après 2019.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| veille de chaque annonce, clôture à clôture, marchés de la source | 754 | +0,150 % | 0,020 % | +0,158 % | +1,2 | +0,002 % | +0,0 | +1,3 % | +0,0 % | +0,7 | positive, sous la barre |
| veille de chaque annonce, clôture à clôture, tous les marchés | 754 | +0,150 % | 0,020 % | +0,158 % | +1,2 | +0,002 % | +0,0 | +1,3 % | +0,0 % | +0,7 | positive, sous la barre |
| veille de chaque annonce, clôture à clôture, indices | 754 | +0,150 % | 0,020 % | +0,158 % | +1,2 | +0,002 % | +0,0 | +1,3 % | +0,0 % | +0,7 | positive, sous la barre |
| contrôle : tous les autres jours, marchés de la source | 23471 | +0,036 % | 0,020 % | -0,027 % | -1,1 | +0,007 % | +0,3 | -6,6 % | +1,6 % | -3,1 | ne tient pas |
| contrôle : tous les autres jours, tous les marchés | 23471 | +0,036 % | 0,020 % | -0,027 % | -1,1 | +0,007 % | +0,3 | -6,6 % | +1,6 % | -3,1 | ne tient pas |
| contrôle : tous les autres jours, indices | 23471 | +0,036 % | 0,020 % | -0,027 % | -1,1 | +0,007 % | +0,3 | -6,6 % | +1,6 % | -3,1 | ne tient pas |
| après une volatilité forte (seuil : notre hypothèse), marchés de la source | 316 | +0,286 % | 0,021 % | +0,302 % | +1,3 | +0,137 % | +0,8 | +1,1 % | +0,5 % | +1,3 | positive, sous la barre |
| après une volatilité forte (seuil : notre hypothèse), tous les marchés | 316 | +0,286 % | 0,021 % | +0,302 % | +1,3 | +0,137 % | +0,8 | +1,1 % | +0,5 % | +1,3 | positive, sous la barre |
| après une volatilité forte (seuil : notre hypothèse), indices | 316 | +0,286 % | 0,021 % | +0,302 % | +1,3 | +0,137 % | +0,8 | +1,1 % | +0,5 % | +1,3 | positive, sous la barre |
| après une volatilité faible (seuil : notre hypothèse), marchés de la source | 366 | +0,012 % | 0,020 % | +0,017 % | +0,1 | -0,114 % | -0,5 | +0,1 % | -0,5 % | -0,5 | ne tient pas |
| après une volatilité faible (seuil : notre hypothèse), tous les marchés | 366 | +0,012 % | 0,020 % | +0,017 % | +0,1 | -0,114 % | -0,5 | +0,1 % | -0,5 % | -0,5 | ne tient pas |
| après une volatilité faible (seuil : notre hypothèse), indices | 366 | +0,012 % | 0,020 % | +0,017 % | +0,1 | -0,114 % | -0,5 | +0,1 % | -0,5 % | -0,5 | ne tient pas |
| veille de chaque annonce, clôture à clôture, FR40 (un des trois meilleurs marchés à la sélection) | 93 | +0,153 % | 0,016 % | +0,224 % | +1,6 | -0,115 % | -1,0 | +1,8 % | -0,9 % | +0,8 | ne tient pas |
| veille de chaque annonce, clôture à clôture, DE40 (un des trois meilleurs marchés à la sélection) | 93 | +0,234 % | 0,032 % | +0,210 % | +1,6 | +0,114 % | +0,8 | +1,7 % | +0,9 % | +1,4 | positive, sous la barre |
| veille de chaque annonce, clôture à clôture, US100 (un des trois meilleurs marchés à la sélection) | 95 | +0,275 % | 0,006 % | +0,230 % | +1,2 | +0,282 % | +1,0 | +1,8 % | +2,3 % | +1,1 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| veille de chaque annonce, clôture à clôture, marchés de la source | 181 | -0,094 % | 0,015 % | +0,021 % | +0,1 | -0,470 % | -2,5 | +0,2 % | -4,4 % | -1,3 | trop peu de trades |
| veille de chaque annonce, clôture à clôture, tous les marchés | 181 | -0,094 % | 0,015 % | +0,021 % | +0,1 | -0,470 % | -2,5 | +0,2 % | -4,4 % | -1,3 | trop peu de trades |
| veille de chaque annonce, clôture à clôture, indices | 181 | -0,094 % | 0,015 % | +0,021 % | +0,1 | -0,470 % | -2,5 | +0,2 % | -4,4 % | -1,3 | trop peu de trades |
| contrôle : tous les autres jours, marchés de la source | 5737 | +0,056 % | 0,015 % | +0,012 % | +0,4 | +0,004 % | +0,1 | +3,0 % | +0,9 % | -1,5 | positive, sous la barre |
| contrôle : tous les autres jours, tous les marchés | 5737 | +0,056 % | 0,015 % | +0,012 % | +0,4 | +0,004 % | +0,1 | +3,0 % | +0,9 % | -1,5 | positive, sous la barre |
| contrôle : tous les autres jours, indices | 5737 | +0,056 % | 0,015 % | +0,012 % | +0,4 | +0,004 % | +0,1 | +3,0 % | +0,9 % | -1,5 | positive, sous la barre |
| après une volatilité forte (seuil : notre hypothèse), marchés de la source | 58 | -0,123 % | 0,013 % | +0,202 % | +0,9 | -0,472 % | -3,1 | +0,8 % | -2,4 % | -1,2 | trop peu de trades |
| après une volatilité forte (seuil : notre hypothèse), tous les marchés | 58 | -0,123 % | 0,013 % | +0,202 % | +0,9 | -0,472 % | -3,1 | +0,8 % | -2,4 % | -1,2 | trop peu de trades |
| après une volatilité forte (seuil : notre hypothèse), indices | 58 | -0,123 % | 0,013 % | +0,202 % | +0,9 | -0,472 % | -3,1 | +0,8 % | -2,4 % | -1,2 | trop peu de trades |
| après une volatilité faible (seuil : notre hypothèse), marchés de la source | 58 | -0,171 % | 0,014 % | -0,009 % | -0,2 | -0,467 % | -1,8 | -0,0 % | -2,0 % | -2,2 | trop peu de trades |
| après une volatilité faible (seuil : notre hypothèse), tous les marchés | 58 | -0,171 % | 0,014 % | -0,009 % | -0,2 | -0,467 % | -1,8 | -0,0 % | -2,0 % | -2,2 | trop peu de trades |
| après une volatilité faible (seuil : notre hypothèse), indices | 58 | -0,171 % | 0,014 % | -0,009 % | -0,2 | -0,467 % | -1,8 | -0,0 % | -2,0 % | -2,2 | trop peu de trades |
| contrôle : tous les autres jours, US500 (un des trois meilleurs marchés à la sélection) | 711 | +0,071 % | 0,008 % | +0,040 % | +1,0 | +0,013 % | +0,2 | +9,6 % | +3,3 % | -1,0 | positive, sous la barre |
| contrôle : tous les autres jours, DE40 (un des trois meilleurs marchés à la sélection) | 722 | +0,063 % | 0,007 % | +0,039 % | +1,0 | -0,005 % | -0,1 | +9,5 % | -1,3 % | -1,2 | ne tient pas |
| contrôle : tous les autres jours, US100 (un des trois meilleurs marchés à la sélection) | 711 | +0,079 % | 0,008 % | +0,049 % | +1,0 | +0,015 % | +0,2 | +11,9 % | +3,7 % | -0,8 | positive, sous la barre |

### Veille d'annonce de la Fed, de 14 h à 14 h

Source : David Lucca et Emanuel Moench (Fed de New York, Journal of Finance 2015) ; Kurov, Wolfe et Gilbert pour la suite (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html). 1994 à mars 2011 : +0,49 % par annonce de 14 h la veille à 14 h, t au-dessus de 4,5, Sharpe 1,14. Kurov, Wolfe et Gilbert (24 heures finissant 15 minutes avant l'annonce) : +0,05 % d'avril 2011 à 2019 (70 annonces) ; +0,09 % sur 2016-2019 pour les 20 annonces suivies d'une conférence de presse. Sans frais.

Règle codée : heures de New York, indices américains. Achat à 14 h la veille d'une annonce programmée (si ce jour manque dans les cours, pas de trade), vente à 14 h le jour de l'annonce : les heures de l'étude, écrites quand le communiqué sortait à 14 h 15. Il sort à 14 h depuis 2013 : la vente se fait au dernier cours d'avant 14 h, sans la marge d'un quart d'heure que l'étude avait (sur nos bougies, la réaction ne commence qu'à la bougie de 14 h). Deuxième réglage (adaptation du collecteur ; Kurov, Wolfe et Gilbert s'arrêtent eux aussi 15 minutes avant l'annonce) : vente un quart d'heure avant l'annonce, à 13 h 45 sur les cours à la minute (bougies de 15 minutes), à 13 h 30 sur les bougies de 30 minutes, qui n'ont pas de clôture à 13 h 45. Troisième (fenêtre de Kurov, Wolfe et Gilbert après 2011) : achat à l'ouverture de la bourse la veille (9 h 30), même vente. Sans stop ni filtre. Si la bougie de vente manque, la vente se fait à la clôture de la suivante. Contrôle : tous les autres jours de bourse, de 14 h à 14 h le jour de bourse suivant.

Relecture de la source : les deux études ont été lues (les 100 000 premiers caractères du rapport de la Fed) ; rien n'a été vérifié après 2019.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 14 h la veille, 14 h le jour de l'annonce, marchés de la source | 92 | +0,134 % | 0,010 % | +0,227 % | +1,5 | -0,186 % | -0,9 | +2,0 % | -1,7 % | +0,3 | trop peu de trades |
| 14 h la veille, 14 h le jour de l'annonce, tous les marchés | 92 | +0,134 % | 0,010 % | +0,227 % | +1,5 | -0,186 % | -0,9 | +2,0 % | -1,7 % | +0,3 | trop peu de trades |
| 14 h la veille, 14 h le jour de l'annonce, indices | 92 | +0,134 % | 0,010 % | +0,227 % | +1,5 | -0,186 % | -0,9 | +2,0 % | -1,7 % | +0,3 | trop peu de trades |
| 14 h la veille, un quart d'heure avant l'annonce, marchés de la source | 92 | +0,113 % | 0,010 % | +0,232 % | +1,4 | -0,267 % | -1,2 | +2,0 % | -2,5 % | +0,2 | trop peu de trades |
| 14 h la veille, un quart d'heure avant l'annonce, tous les marchés | 92 | +0,113 % | 0,010 % | +0,232 % | +1,4 | -0,267 % | -1,2 | +2,0 % | -2,5 % | +0,2 | trop peu de trades |
| 14 h la veille, un quart d'heure avant l'annonce, indices | 92 | +0,113 % | 0,010 % | +0,232 % | +1,4 | -0,267 % | -1,2 | +2,0 % | -2,5 % | +0,2 | trop peu de trades |
| ouverture de la veille, un quart d'heure avant l'annonce (Kurov), marchés de la source | 92 | +0,030 % | 0,010 % | +0,153 % | +0,8 | -0,356 % | -1,6 | +1,3 % | -3,3 % | -0,6 | trop peu de trades |
| ouverture de la veille, un quart d'heure avant l'annonce (Kurov), tous les marchés | 92 | +0,030 % | 0,010 % | +0,153 % | +0,8 | -0,356 % | -1,6 | +1,3 % | -3,3 % | -0,6 | trop peu de trades |
| ouverture de la veille, un quart d'heure avant l'annonce (Kurov), indices | 92 | +0,030 % | 0,010 % | +0,153 % | +0,8 | -0,356 % | -1,6 | +1,3 % | -3,3 % | -0,6 | trop peu de trades |
| contrôle : tous les autres jours, de 14 h à 14 h, marchés de la source | 2835 | +0,056 % | 0,011 % | +0,018 % | +0,4 | +0,004 % | +0,1 | +4,3 % | +0,9 % | -1,3 | positive, sous la barre |
| contrôle : tous les autres jours, de 14 h à 14 h, tous les marchés | 2835 | +0,056 % | 0,011 % | +0,018 % | +0,4 | +0,004 % | +0,1 | +4,3 % | +0,9 % | -1,3 | positive, sous la barre |
| contrôle : tous les autres jours, de 14 h à 14 h, indices | 2835 | +0,056 % | 0,011 % | +0,018 % | +0,4 | +0,004 % | +0,1 | +4,3 % | +0,9 % | -1,3 | positive, sous la barre |
| contrôle : tous les autres jours, de 14 h à 14 h, US100 (un des trois meilleurs marchés à la sélection) | 709 | +0,072 % | 0,008 % | +0,045 % | +0,9 | +0,002 % | +0,0 | +10,8 % | +0,5 % | -1,0 | positive, sous la barre |
| contrôle : tous les autres jours, de 14 h à 14 h, US500 (un des trois meilleurs marchés à la sélection) | 708 | +0,063 % | 0,008 % | +0,033 % | +0,9 | +0,001 % | +0,0 | +8,0 % | +0,3 % | -1,3 | positive, sous la barre |
| contrôle : tous les autres jours, de 14 h à 14 h, US30 (un des trois meilleurs marchés à la sélection) | 709 | +0,045 % | 0,005 % | +0,010 % | +0,3 | +0,004 % | +0,1 | +2,3 % | +0,9 % | -1,2 | positive, sous la barre |

### Tournant du mois

Source : Lakonishok et Smidt (1988), McConnell et Xu (Financial Analysts Journal 2008), Quantpedia, Quantseeker (2025) (https://quantpedia.com/strategies/turn-of-the-month-in-equity-indexes). McConnell et Xu, 1926-2005 : +0,15 % par jour sur les quatre jours du tournant, à peu près zéro les autres jours ; présent dans 31 pays sur 35. Quantseeker 2025 (0,05 % de frais par ordre) : la fenêtre classique n'est plus significative sur les ETF américains ; la fenêtre large l'est encore sur la plupart des ETF d'actions (0,05 à 0,12 % par jour), mais rapporte moins par an que l'indice gardé.

Règle codée : chaque indice sur ses propres jours de bourse. Fenêtre classique : achat à la clôture de l'avant-dernier jour de bourse du mois, vente à la clôture du troisième jour de bourse du mois suivant (le dernier jour et les trois premiers). Fenêtre large d'Etula et al., reprise par Quantseeker : achat à la clôture du cinquième jour avant la fin du mois, même vente (les quatre derniers jours et les trois premiers, 7 jours). Sans stop ni filtre. Contrôle : chacun des jours hors de la fenêtre classique, acheté à la clôture précédente et vendu à sa clôture. Le rang d'un jour dans son mois vient des dates des bougies, jamais des cours. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : confirmé par deux relectures ; l'article de McConnell et Xu n'a été lu que par son résumé, les chiffres de Quantseeker sont dans des images.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| fenêtre classique : dernier jour et trois premiers, marchés de la source | 1152 | +0,101 % | 0,020 % | -0,134 % | -0,6 | +0,114 % | +0,4 | -1,6 % | +1,4 % | -1,3 | ne tient pas |
| fenêtre classique : dernier jour et trois premiers, tous les marchés | 1152 | +0,101 % | 0,020 % | -0,134 % | -0,6 | +0,114 % | +0,4 | -1,6 % | +1,4 % | -1,3 | ne tient pas |
| fenêtre classique : dernier jour et trois premiers, indices | 1152 | +0,101 % | 0,020 % | -0,134 % | -0,6 | +0,114 % | +0,4 | -1,6 % | +1,4 % | -1,3 | ne tient pas |
| fenêtre large : quatre derniers jours et trois premiers, marchés de la source | 1152 | +0,330 % | 0,020 % | -0,004 % | -0,0 | +0,264 % | +0,9 | -0,0 % | +3,2 % | -1,1 | ne tient pas |
| fenêtre large : quatre derniers jours et trois premiers, tous les marchés | 1152 | +0,330 % | 0,020 % | -0,004 % | -0,0 | +0,264 % | +0,9 | -0,0 % | +3,2 % | -1,1 | ne tient pas |
| fenêtre large : quatre derniers jours et trois premiers, indices | 1152 | +0,330 % | 0,020 % | -0,004 % | -0,0 | +0,264 % | +0,9 | -0,0 % | +3,2 % | -1,1 | ne tient pas |
| contrôle : les autres jours du mois, marchés de la source | 19527 | +0,043 % | 0,020 % | -0,014 % | -0,5 | +0,004 % | +0,1 | -3,0 % | +0,7 % | -2,4 | ne tient pas |
| contrôle : les autres jours du mois, tous les marchés | 19527 | +0,043 % | 0,020 % | -0,014 % | -0,5 | +0,004 % | +0,1 | -3,0 % | +0,7 % | -2,4 | ne tient pas |
| contrôle : les autres jours du mois, indices | 19527 | +0,043 % | 0,020 % | -0,014 % | -0,5 | +0,004 % | +0,1 | -3,0 % | +0,7 % | -2,4 | ne tient pas |
| fenêtre large : quatre derniers jours et trois premiers, US30 (un des trois meilleurs marchés à la sélection) | 144 | +0,470 % | 0,004 % | +0,207 % | +0,8 | +0,304 % | +1,1 | +2,5 % | +3,7 % | -0,3 | positive, sous la barre |
| fenêtre large : quatre derniers jours et trois premiers, US500 (un des trois meilleurs marchés à la sélection) | 144 | +0,494 % | 0,008 % | +0,209 % | +0,8 | +0,360 % | +1,2 | +2,5 % | +4,4 % | -0,4 | positive, sous la barre |
| fenêtre large : quatre derniers jours et trois premiers, US100 (un des trois meilleurs marchés à la sélection) | 144 | +0,620 % | 0,006 % | +0,242 % | +0,7 | +0,682 % | +1,6 | +2,9 % | +8,4 % | -0,5 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| fenêtre classique : dernier jour et trois premiers, marchés de la source | 280 | +0,213 % | 0,015 % | -0,261 % | -0,7 | +0,770 % | +1,4 | -3,3 % | +10,2 % | -0,5 | trop peu de trades |
| fenêtre classique : dernier jour et trois premiers, tous les marchés | 280 | +0,213 % | 0,015 % | -0,261 % | -0,7 | +0,770 % | +1,4 | -3,3 % | +10,2 % | -0,5 | trop peu de trades |
| fenêtre classique : dernier jour et trois premiers, indices | 280 | +0,213 % | 0,015 % | -0,261 % | -0,7 | +0,770 % | +1,4 | -3,3 % | +10,2 % | -0,5 | trop peu de trades |
| fenêtre large : quatre derniers jours et trois premiers, marchés de la source | 280 | +0,382 % | 0,015 % | -0,142 % | -0,3 | +0,753 % | +1,6 | -1,8 % | +10,0 % | -0,7 | trop peu de trades |
| fenêtre large : quatre derniers jours et trois premiers, tous les marchés | 280 | +0,382 % | 0,015 % | -0,142 % | -0,3 | +0,753 % | +1,6 | -1,8 % | +10,0 % | -0,7 | trop peu de trades |
| fenêtre large : quatre derniers jours et trois premiers, indices | 280 | +0,382 % | 0,015 % | -0,142 % | -0,3 | +0,753 % | +1,6 | -1,8 % | +10,0 % | -0,7 | trop peu de trades |
| contrôle : les autres jours du mois, marchés de la source | 4634 | +0,051 % | 0,015 % | +0,036 % | +1,0 | -0,061 % | -1,1 | +7,5 % | -12,9 % | -1,6 | ne tient pas |
| contrôle : les autres jours du mois, tous les marchés | 4634 | +0,051 % | 0,015 % | +0,036 % | +1,0 | -0,061 % | -1,1 | +7,5 % | -12,9 % | -1,6 | ne tient pas |
| contrôle : les autres jours du mois, indices | 4634 | +0,051 % | 0,015 % | +0,036 % | +1,0 | -0,061 % | -1,1 | +7,5 % | -12,9 % | -1,6 | ne tient pas |
| contrôle : les autres jours du mois, DE40 (un des trois meilleurs marchés à la sélection) | 583 | +0,062 % | 0,007 % | +0,066 % | +1,6 | -0,062 % | -0,9 | +13,8 % | -13,2 % | -1,1 | ne tient pas |
| contrôle : les autres jours du mois, US500 (un des trois meilleurs marchés à la sélection) | 574 | +0,056 % | 0,007 % | +0,055 % | +1,3 | -0,062 % | -1,0 | +11,3 % | -13,0 % | -1,2 | ne tient pas |
| contrôle : les autres jours du mois, US100 (un des trois meilleurs marchés à la sélection) | 574 | +0,059 % | 0,008 % | +0,054 % | +1,0 | -0,056 % | -0,6 | +11,2 % | -11,7 % | -1,1 | ne tient pas |

### Semaines paires du cycle de la Fed

Source : Anna Cieslak, Adair Morse et Annette Vissing-Jorgensen (Journal of Finance 2019) (https://stern.nyu.edu/sites/default/files/assets/documents/cycle_paper_cieslak_morse_vissingjorgensen.pdf). 1994-2013, rendement moyen sur 5 jours au-delà du taux sans risque : +0,57 % (semaine 0), +0,30 % (semaine 2), +0,42 % (semaine 4), +0,61 % (semaine 6) ; de 0 à -0,17 % les semaines impaires. Rester dehors les semaines impaires : Sharpe 0,8 contre 0,4 pour l'indice gardé. Sans frais.

Règle codée : jour 0 : le jour d'une annonce programmée de la Fed. Comme dans l'étude, les jours se comptent en jours de semaine, jours fériés compris (dix jours font deux semaines de calendrier ; un jour férié garde son rang, on n'y traite pas), et un jour à six jours ou moins de l'annonce suivante compte pour elle (jours -6 à -1). Acheteur les semaines 0 (jours -1 à 3), 2 (9 à 13), 4 (19 à 23) et 6 (29 à 33) : achat à la clôture du dernier jour de bourse d'avant la semaine (jours -2, 8, 18, 28), vente à la clôture de son dernier jour de bourse (jours 3, 13, 23, 33). Dehors le reste du temps, semaine -1 comprise (jours -6 à -2). La semaine 6 n'existe donc que si deux annonces sont à plus de sept semaines l'une de l'autre, une fois par an environ : elle compte peu de trades. Sans stop ni filtre. Chaque semaine paire est aussi jouée seule : la semaine 0 contient la veille de Fed, les semaines 2, 4 et 6 sont la part indépendante. Contrôle : chaque jour des semaines impaires (-1, 1, 3, 5), acheté à la clôture précédente et vendu à sa clôture. Écarts : rendement brut de l'indice, pas l'excès sur le taux sans risque de l'étude ; le tableau de sa stratégie n'a pas pu être lu, le classement des jours vient de son graphique 1 et de sa note 5. DE40, EU50 et UK100 sont une extension, hors de la source. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : définition des semaines, les huit moyennes et le Sharpe de 0,8 contre 0,4 confirmés. Relu le 15 décembre 2026 pour le compte des jours : le graphique 1 « omet les week-ends et met le rendement à zéro les jours fériés », n'utilise pas depuis l'ancienne réunion un jour situé à six jours ou moins de la suivante, et seuls 3 jours en 20 ans tombent en semaine 7. Le tableau de la stratégie et les indices étrangers étaient dans la fin non lue du PDF ; aucune reprise après 2013.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| semaines 0, 2, 4 et 6, marchés de la source | 590 | +0,304 % | 0,007 % | +0,028 % | +0,2 | +0,397 % | +1,7 | +0,7 % | +9,8 % | -1,0 | positive, sous la barre |
| semaines 0, 2, 4 et 6, tous les marchés | 1475 | +0,197 % | 0,025 % | -0,063 % | -0,4 | +0,196 % | +1,1 | -1,6 % | +4,9 % | -1,4 | ne tient pas |
| semaines 0, 2, 4 et 6, indices | 1475 | +0,197 % | 0,025 % | -0,063 % | -0,4 | +0,196 % | +1,1 | -1,6 % | +4,9 % | -1,4 | ne tient pas |
| semaine 0 seule, marchés de la source | 190 | +0,263 % | 0,007 % | -0,188 % | -0,5 | +0,703 % | +1,7 | -1,5 % | +5,8 % | -0,7 | ne tient pas |
| semaine 0 seule, tous les marchés | 475 | +0,082 % | 0,025 % | -0,219 % | -0,7 | +0,156 % | +0,6 | -1,8 % | +1,3 % | -1,3 | ne tient pas |
| semaine 0 seule, indices | 475 | +0,082 % | 0,025 % | -0,219 % | -0,7 | +0,156 % | +0,6 | -1,8 % | +1,3 % | -1,3 | ne tient pas |
| semaine 2 seule, marchés de la source | 190 | +0,436 % | 0,007 % | +0,328 % | +1,4 | +0,195 % | +0,4 | +2,6 % | +1,6 % | +0,0 | positive, sous la barre |
| semaine 2 seule, tous les marchés | 475 | +0,360 % | 0,025 % | +0,202 % | +0,9 | +0,151 % | +0,4 | +1,6 % | +1,3 % | -0,1 | positive, sous la barre |
| semaine 2 seule, indices | 475 | +0,360 % | 0,025 % | +0,202 % | +0,9 | +0,151 % | +0,4 | +1,6 % | +1,3 % | -0,1 | positive, sous la barre |
| semaine 4 seule, marchés de la source | 190 | +0,300 % | 0,007 % | +0,056 % | +0,2 | +0,318 % | +0,9 | +0,5 % | +2,6 % | -0,7 | positive, sous la barre |
| semaine 4 seule, tous les marchés | 475 | +0,281 % | 0,025 % | +0,007 % | +0,0 | +0,303 % | +1,3 | +0,1 % | +2,5 % | -0,5 | positive, sous la barre |
| semaine 4 seule, indices | 475 | +0,281 % | 0,025 % | +0,007 % | +0,0 | +0,303 % | +1,3 | +0,1 % | +2,5 % | -0,5 | positive, sous la barre |
| semaine 6 seule, marchés de la source | 20 | -0,526 % | 0,007 % | -0,871 % | -0,5 | +0,047 % | n. d. | -1,0 % | +0,1 % | -0,6 | trop peu de trades |
| semaine 6 seule, tous les marchés | 50 | -1,070 % | 0,025 % | -1,480 % | -0,7 | -0,205 % | n. d. | -1,7 % | -0,4 % | -0,8 | trop peu de trades |
| semaine 6 seule, indices | 50 | -1,070 % | 0,025 % | -1,480 % | -0,7 | -0,205 % | n. d. | -1,7 % | -0,4 % | -0,8 | trop peu de trades |
| semaines 2, 4 et 6, marchés de la source | 400 | +0,323 % | 0,007 % | +0,130 % | +0,7 | +0,251 % | +0,9 | +2,2 % | +4,2 % | -0,7 | positive, sous la barre |
| semaines 2, 4 et 6, tous les marchés | 1000 | +0,251 % | 0,025 % | +0,011 % | +0,1 | +0,215 % | +0,9 | +0,2 % | +3,6 % | -0,8 | positive, sous la barre |
| semaines 2, 4 et 6, indices | 1000 | +0,251 % | 0,025 % | +0,011 % | +0,1 | +0,215 % | +0,9 | +0,2 % | +3,6 % | -0,8 | positive, sous la barre |
| contrôle : les jours des semaines impaires, marchés de la source | 3182 | +0,045 % | 0,007 % | -0,004 % | -0,1 | +0,024 % | +0,5 | -0,5 % | +3,2 % | -1,9 | ne tient pas |
| contrôle : les jours des semaines impaires, tous les marchés | 8003 | +0,032 % | 0,025 % | -0,038 % | -1,1 | +0,001 % | +0,0 | -5,0 % | +0,1 % | -2,7 | ne tient pas |
| contrôle : les jours des semaines impaires, indices | 8003 | +0,032 % | 0,025 % | -0,038 % | -1,1 | +0,001 % | +0,0 | -5,0 % | +0,1 % | -2,7 | ne tient pas |
| semaine 2 seule, US100 (un des trois meilleurs marchés à la sélection) | 95 | +0,509 % | 0,006 % | +0,397 % | +1,5 | +0,280 % | +0,6 | +3,2 % | +2,3 % | +0,1 | positive, sous la barre |
| semaine 2 seule, US500 (un des trois meilleurs marchés à la sélection) | 95 | +0,362 % | 0,008 % | +0,259 % | +1,2 | +0,111 % | +0,3 | +2,1 % | +0,9 % | -0,1 | positive, sous la barre |
| semaines 2, 4 et 6, US100 (un des trois meilleurs marchés à la sélection) | 200 | +0,399 % | 0,006 % | +0,220 % | +1,1 | +0,300 % | +1,0 | +3,7 % | +5,0 % | -0,5 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| semaines 0, 2, 4 et 6, marchés de la source | 142 | +0,288 % | 0,008 % | +0,038 % | +0,1 | +0,348 % | +0,8 | +1,0 % | +8,7 % | -0,6 | positive, sous la barre |
| semaines 0, 2, 4 et 6, tous les marchés | 355 | +0,173 % | 0,016 % | -0,084 % | -0,3 | +0,213 % | +0,7 | -2,1 % | +5,3 % | -1,2 | ne tient pas |
| semaines 0, 2, 4 et 6, indices | 355 | +0,173 % | 0,016 % | -0,084 % | -0,3 | +0,213 % | +0,7 | -2,1 % | +5,3 % | -1,2 | ne tient pas |
| semaine 0 seule, marchés de la source | 46 | +0,458 % | 0,008 % | +0,426 % | +0,7 | +0,001 % | +0,0 | +3,7 % | +0,0 % | -0,1 | trop peu de trades |
| semaine 0 seule, tous les marchés | 115 | -0,053 % | 0,016 % | -0,296 % | -0,7 | -0,054 % | -0,1 | -2,5 % | -0,5 % | -1,5 | trop peu de trades |
| semaine 0 seule, indices | 115 | -0,053 % | 0,016 % | -0,296 % | -0,7 | -0,054 % | -0,1 | -2,5 % | -0,5 % | -1,5 | trop peu de trades |
| semaine 2 seule, marchés de la source | 46 | +0,068 % | 0,008 % | -0,258 % | -0,3 | +0,320 % | +0,4 | -2,2 % | +3,0 % | -0,6 | trop peu de trades |
| semaine 2 seule, tous les marchés | 115 | +0,145 % | 0,016 % | -0,214 % | -0,3 | +0,424 % | +0,7 | -1,8 % | +4,0 % | -0,5 | trop peu de trades |
| semaine 2 seule, indices | 115 | +0,145 % | 0,016 % | -0,214 % | -0,3 | +0,424 % | +0,7 | -1,8 % | +4,0 % | -0,5 | trop peu de trades |
| semaine 4 seule, marchés de la source | 48 | +0,325 % | 0,008 % | -0,085 % | -0,2 | +0,678 % | +0,9 | -0,7 % | +6,2 % | -0,3 | trop peu de trades |
| semaine 4 seule, tous les marchés | 120 | +0,428 % | 0,016 % | +0,261 % | +0,9 | +0,262 % | +0,6 | +2,2 % | +2,4 % | -0,1 | trop peu de trades |
| semaine 4 seule, indices | 120 | +0,428 % | 0,016 % | +0,261 % | +0,9 | +0,262 % | +0,6 | +2,2 % | +2,4 % | -0,1 | trop peu de trades |
| semaine 6 seule, marchés de la source | 2 | +0,571 % | 0,008 % | +0,541 % | n. d. | n. d. % | n. d. | +2,2 % | n. d. % | n. d. | trop peu de trades |
| semaine 6 seule, tous les marchés | 5 | -0,084 % | 0,018 % | -0,123 % | n. d. | n. d. % | n. d. | -0,5 % | n. d. % | n. d. | trop peu de trades |
| semaine 6 seule, indices | 5 | -0,084 % | 0,018 % | -0,123 % | n. d. | n. d. % | n. d. | -0,5 % | n. d. % | n. d. | trop peu de trades |
| semaines 2, 4 et 6, marchés de la source | 96 | +0,207 % | 0,008 % | -0,149 % | -0,3 | +0,511 % | +0,9 | -2,5 % | +8,7 % | -0,7 | ne tient pas |
| semaines 2, 4 et 6, tous les marchés | 240 | +0,281 % | 0,016 % | +0,019 % | +0,0 | +0,337 % | +0,9 | +0,3 % | +5,7 % | -0,5 | positive, sous la barre |
| semaines 2, 4 et 6, indices | 240 | +0,281 % | 0,016 % | +0,019 % | +0,0 | +0,337 % | +0,9 | +0,3 % | +5,7 % | -0,5 | positive, sous la barre |
| contrôle : les jours des semaines impaires, marchés de la source | 804 | +0,077 % | 0,008 % | +0,081 % | +1,2 | -0,061 % | -0,7 | +11,1 % | -8,5 % | -0,6 | ne tient pas |
| contrôle : les jours des semaines impaires, tous les marchés | 2019 | +0,080 % | 0,016 % | +0,068 % | +1,5 | -0,045 % | -0,6 | +9,4 % | -6,4 % | -0,7 | ne tient pas |
| contrôle : les jours des semaines impaires, indices | 2019 | +0,080 % | 0,016 % | +0,068 % | +1,5 | -0,045 % | -0,6 | +9,4 % | -6,4 % | -0,7 | ne tient pas |
| contrôle : les jours des semaines impaires, DE40 (un des trois meilleurs marchés à la sélection) | 405 | +0,083 % | 0,007 % | +0,097 % | +1,9 | -0,067 % | -0,7 | +13,3 % | -9,5 % | -0,4 | ne tient pas |
| contrôle : les jours des semaines impaires, UK100 (un des trois meilleurs marchés à la sélection) | 403 | +0,080 % | 0,022 % | +0,049 % | +1,4 | -0,020 % | -0,3 | +6,7 % | -2,8 % | -0,8 | ne tient pas |
| contrôle : les jours des semaines impaires, US500 (un des trois meilleurs marchés à la sélection) | 402 | +0,075 % | 0,008 % | +0,077 % | +1,4 | -0,055 % | -0,7 | +10,6 % | -7,6 % | -0,6 | ne tient pas |

### Veille de jour férié

Source : Hansen et Lunde (« Testing the significance of calendar effects »), résumés par Quantpedia (https://quantpedia.com/strategies/pre-holiday-effect). Dow Jones 1896-2002 : +0,239 % en moyenne le dernier jour de bourse avant un jour férié, environ 2,4 % par an sur une dizaine de trades.

Règle codée : achat à la clôture de l'avant-veille, vente à la clôture du dernier jour de bourse avant chaque jour férié de la liste de la source : nouvel an, Martin Luther King, Presidents' Day, vendredi saint, Memorial Day, 4 juillet, fête du travail, jour des élections, Thanksgiving, Noël (jours de fermeture de la bourse de New York). Le jour des élections n'est plus un jour de fermeture de la bourse et la source ne dit pas quelles années compter : il est joué chaque année (le mardi qui suit le premier lundi de novembre), et la règle est rejouée sans lui. Juneteenth, fermé depuis 2022, n'est pas dans la liste de la source. Sans stop ni filtre. Contrôle : le même achat d'un jour, tous les autres jours. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : confirmé sur la page Quantpedia ; l'étude n'a été lue que par son résumé, son échantillon s'arrête en 2002 et aucune reprise n'a été trouvée.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| liste de la source, jour des élections compris, marchés de la source | 476 | +0,179 % | 0,009 % | +0,163 % | +1,7 | +0,097 % | +1,1 | +1,6 % | +1,0 % | +1,3 | positive, sous la barre |
| liste de la source, jour des élections compris, tous les marchés | 476 | +0,179 % | 0,009 % | +0,163 % | +1,7 | +0,097 % | +1,1 | +1,6 % | +1,0 % | +1,3 | positive, sous la barre |
| liste de la source, jour des élections compris, indices | 476 | +0,179 % | 0,009 % | +0,163 % | +1,7 | +0,097 % | +1,1 | +1,6 % | +1,0 % | +1,3 | positive, sous la barre |
| sans le jour des élections, marchés de la source | 428 | +0,138 % | 0,009 % | +0,088 % | +0,9 | +0,143 % | +1,5 | +0,8 % | +1,3 % | +0,8 | positive, sous la barre |
| sans le jour des élections, tous les marchés | 428 | +0,138 % | 0,009 % | +0,088 % | +0,9 | +0,143 % | +1,5 | +0,8 % | +1,3 % | +0,8 | positive, sous la barre |
| sans le jour des élections, indices | 428 | +0,138 % | 0,009 % | +0,088 % | +0,9 | +0,143 % | +1,5 | +0,8 % | +1,3 % | +0,8 | positive, sous la barre |
| contrôle : tous les autres jours, marchés de la source | 11562 | +0,045 % | 0,009 % | -0,008 % | -0,3 | +0,026 % | +0,9 | -1,8 % | +6,4 % | -2,3 | ne tient pas |
| contrôle : tous les autres jours, tous les marchés | 11562 | +0,045 % | 0,009 % | -0,008 % | -0,3 | +0,026 % | +0,9 | -1,8 % | +6,4 % | -2,3 | ne tient pas |
| contrôle : tous les autres jours, indices | 11562 | +0,045 % | 0,009 % | -0,008 % | -0,3 | +0,026 % | +0,9 | -1,8 % | +6,4 % | -2,3 | ne tient pas |
| liste de la source, jour des élections compris, RTY (un des trois meilleurs marchés à la sélection) | 119 | +0,265 % | 0,018 % | +0,236 % | +2,0 | +0,185 % | +1,6 | +2,4 % | +1,8 % | +2,0 | positive, sous la barre |
| liste de la source, jour des élections compris, US500 (un des trois meilleurs marchés à la sélection) | 119 | +0,176 % | 0,008 % | +0,165 % | +1,7 | +0,087 % | +1,0 | +1,7 % | +0,9 % | +1,3 | positive, sous la barre |
| liste de la source, jour des élections compris, US30 (un des trois meilleurs marchés à la sélection) | 119 | +0,128 % | 0,004 % | +0,121 % | +1,3 | +0,042 % | +0,5 | +1,2 % | +0,4 % | +0,8 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| liste de la source, jour des élections compris, marchés de la source | 112 | +0,079 % | 0,011 % | +0,059 % | +0,4 | -0,005 % | -0,0 | +0,6 % | -0,0 % | -0,2 | trop peu de trades |
| liste de la source, jour des élections compris, tous les marchés | 112 | +0,079 % | 0,011 % | +0,059 % | +0,4 | -0,005 % | -0,0 | +0,6 % | -0,0 % | -0,2 | trop peu de trades |
| liste de la source, jour des élections compris, indices | 112 | +0,079 % | 0,011 % | +0,059 % | +0,4 | -0,005 % | -0,0 | +0,6 % | -0,0 % | -0,2 | trop peu de trades |
| sans le jour des élections, marchés de la source | 100 | +0,110 % | 0,011 % | +0,084 % | +0,6 | +0,058 % | +0,5 | +0,8 % | +0,5 % | +0,2 | trop peu de trades |
| sans le jour des élections, tous les marchés | 100 | +0,110 % | 0,011 % | +0,084 % | +0,6 | +0,058 % | +0,5 | +0,8 % | +0,5 % | +0,2 | trop peu de trades |
| sans le jour des élections, indices | 100 | +0,110 % | 0,011 % | +0,084 % | +0,6 | +0,058 % | +0,5 | +0,8 % | +0,5 % | +0,2 | trop peu de trades |
| contrôle : tous les autres jours, marchés de la source | 2824 | +0,058 % | 0,011 % | +0,024 % | +0,6 | -0,004 % | -0,1 | +5,9 % | -1,0 % | -1,2 | ne tient pas |
| contrôle : tous les autres jours, tous les marchés | 2824 | +0,058 % | 0,011 % | +0,024 % | +0,6 | -0,004 % | -0,1 | +5,9 % | -1,0 % | -1,2 | ne tient pas |
| contrôle : tous les autres jours, indices | 2824 | +0,058 % | 0,011 % | +0,024 % | +0,6 | -0,004 % | -0,1 | +5,9 % | -1,0 % | -1,2 | ne tient pas |
| contrôle : tous les autres jours, US100 (un des trois meilleurs marchés à la sélection) | 706 | +0,078 % | 0,008 % | +0,049 % | +0,9 | +0,015 % | +0,2 | +11,7 % | +3,7 % | -0,8 | positive, sous la barre |
| contrôle : tous les autres jours, US500 (un des trois meilleurs marchés à la sélection) | 706 | +0,063 % | 0,008 % | +0,035 % | +0,9 | -0,001 % | -0,0 | +8,4 % | -0,3 % | -1,2 | ne tient pas |
| contrôle : tous les autres jours, US30 (un des trois meilleurs marchés à la sélection) | 706 | +0,046 % | 0,005 % | +0,021 % | +0,6 | -0,018 % | -0,3 | +5,1 % | -4,3 % | -1,2 | ne tient pas |

### Veille de jour férié, version pétrole

Source : Quantpedia (note du 14 octobre 2024) (https://quantpedia.com/pre-holiday-effect-in-commodities/). ETF pétrole USO (depuis 2006) et essence UGA (depuis 2008), jusqu'en août 2024 : courbe décrite comme montant régulièrement ; aucun chiffre dans le texte, pas de frais.

Règle codée : achat à la clôture du cinquième jour de bourse avant un jour férié américain, vente à la clôture du dernier jour de bourse avant (4 jours tenus). Neuf fêtes, jours de fermeture complète de la bourse de New York : nouvel an, Martin Luther King, Presidents' Day, Memorial Day, Juneteenth (depuis 2022), 4 juillet, fête du travail, Thanksgiving, Noël. Les jours de bourse sont ceux de New York, où cote l'ETF de la source ; notre pétrole est un CFD sur le contrat à terme, pas cet ETF. Sans stop ni filtre. Contrôle : les autres jours, en tenues de 4 jours mises bout à bout. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : confirmé sur la page Quantpedia : tous les chiffres sont dans des images, aucun frais compté.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| du cinquième jour avant la fête à la veille, marchés de la source | 100 | +0,675 % | 0,047 % | +0,566 % | +1,0 | +0,528 % | +0,8 | +4,7 % | +4,6 % | +0,9 | positive, sous la barre |
| du cinquième jour avant la fête à la veille, tous les marchés | 100 | +0,675 % | 0,047 % | +0,566 % | +1,0 | +0,528 % | +0,8 | +4,7 % | +4,6 % | +0,9 | positive, sous la barre |
| du cinquième jour avant la fête à la veille, matières premières | 100 | +0,675 % | 0,047 % | +0,566 % | +1,0 | +0,528 % | +0,8 | +4,7 % | +4,6 % | +0,9 | positive, sous la barre |
| contrôle : les autres jours, par 4, marchés de la source | 715 | +0,129 % | 0,047 % | +0,019 % | +0,1 | -0,036 % | -0,1 | +1,2 % | -2,2 % | -0,9 | ne tient pas |
| contrôle : les autres jours, par 4, tous les marchés | 715 | +0,129 % | 0,047 % | +0,019 % | +0,1 | -0,036 % | -0,1 | +1,2 % | -2,2 % | -0,9 | ne tient pas |
| contrôle : les autres jours, par 4, matières premières | 715 | +0,129 % | 0,047 % | +0,019 % | +0,1 | -0,036 % | -0,1 | +1,2 % | -2,2 % | -0,9 | ne tient pas |
| du cinquième jour avant la fête à la veille, OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 100 | +0,675 % | 0,047 % | +0,566 % | +1,0 | +0,528 % | +0,8 | +4,7 % | +4,6 % | +0,9 | positive, sous la barre |
| contrôle : les autres jours, par 4, OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 715 | +0,129 % | 0,047 % | +0,019 % | +0,1 | -0,036 % | -0,1 | +1,2 % | -2,2 % | -0,9 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| du cinquième jour avant la fête à la veille, marchés de la source | 25 | -0,058 % | 0,059 % | +0,596 % | +0,9 | -2,225 % | -1,4 | +5,5 % | -18,3 % | -0,5 | trop peu de trades |
| du cinquième jour avant la fête à la veille, tous les marchés | 25 | -0,058 % | 0,059 % | +0,596 % | +0,9 | -2,225 % | -1,4 | +5,5 % | -18,3 % | -0,5 | trop peu de trades |
| du cinquième jour avant la fête à la veille, matières premières | 25 | -0,058 % | 0,059 % | +0,596 % | +0,9 | -2,225 % | -1,4 | +5,5 % | -18,3 % | -0,5 | trop peu de trades |
| contrôle : les autres jours, par 4, marchés de la source | 176 | +0,165 % | 0,057 % | -0,367 % | -1,2 | +0,898 % | +1,0 | -22,4 % | +54,6 % | -0,4 | ne tient pas |
| contrôle : les autres jours, par 4, tous les marchés | 176 | +0,165 % | 0,057 % | -0,367 % | -1,2 | +0,898 % | +1,0 | -22,4 % | +54,6 % | -0,4 | ne tient pas |
| contrôle : les autres jours, par 4, matières premières | 176 | +0,165 % | 0,057 % | -0,367 % | -1,2 | +0,898 % | +1,0 | -22,4 % | +54,6 % | -0,4 | ne tient pas |
| contrôle : les autres jours, par 4, OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 176 | +0,165 % | 0,057 % | -0,367 % | -1,2 | +0,898 % | +1,0 | -22,4 % | +54,6 % | -0,4 | ne tient pas |

### Semaine d'expiration des options

Source : Chris Stivers et Licheng Sun (Journal of Banking & Finance 2013), résumés par Quantpedia (https://quantpedia.com/strategies/option-expiration-week-effect). Actions du S&P 100, 1988-2010 : +0,528 % en moyenne la semaine du troisième vendredi du mois, environ 6,3 % par an pour 12 semaines (estimation de Quantpedia, sans frais) ; la semaine du quatrième vendredi est un peu faible.

Règle codée : achat à la clôture du dernier jour de bourse avant la semaine du troisième vendredi du mois, vente à la clôture du dernier jour de bourse de cette semaine (le vendredi d'expiration, le jeudi quand c'est un vendredi saint). La source achète les actions du S&P 100 : nous jouons les indices américains de grandes valeurs. Elle ne donne pas les heures : « rendement de la semaine » est lu de la clôture du vendredi à celle du vendredi suivant. Aussi jouée : la semaine d'après (celle du quatrième vendredi). Sans stop ni filtre. Contrôle : le même achat d'un jour, tous les jours hors de la semaine d'expiration. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : classique ajouté de mémoire puis contrôlé en ligne le 15 décembre 2026 : résumé de l'étude (RePEc) et page Quantpedia lus, l'étude elle-même non ouverte.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| semaine du troisième vendredi, marchés de la source | 432 | -0,016 % | 0,006 % | -0,230 % | -0,8 | -0,063 % | -0,2 | -2,8 % | -0,8 % | -2,0 | perd même sans frais |
| semaine du troisième vendredi, tous les marchés | 432 | -0,016 % | 0,006 % | -0,230 % | -0,8 | -0,063 % | -0,2 | -2,8 % | -0,8 % | -2,0 | perd même sans frais |
| semaine du troisième vendredi, indices | 432 | -0,016 % | 0,006 % | -0,230 % | -0,8 | -0,063 % | -0,2 | -2,8 % | -0,8 % | -2,0 | perd même sans frais |
| semaine suivante (quatrième vendredi), marchés de la source | 432 | +0,435 % | 0,006 % | +0,223 % | +0,8 | +0,383 % | +1,4 | +2,7 % | +4,7 % | +0,1 | positive, sous la barre |
| semaine suivante (quatrième vendredi), tous les marchés | 432 | +0,435 % | 0,006 % | +0,223 % | +0,8 | +0,383 % | +1,4 | +2,7 % | +4,7 % | +0,1 | positive, sous la barre |
| semaine suivante (quatrième vendredi), indices | 432 | +0,435 % | 0,006 % | +0,223 % | +0,8 | +0,383 % | +1,4 | +2,7 % | +4,7 % | +0,1 | positive, sous la barre |
| contrôle : tous les autres jours, marchés de la source | 6921 | +0,072 % | 0,006 % | +0,024 % | +0,8 | +0,053 % | +1,7 | +4,6 % | +10,3 % | -0,9 | positive, sous la barre |
| contrôle : tous les autres jours, tous les marchés | 6921 | +0,072 % | 0,006 % | +0,024 % | +0,8 | +0,053 % | +1,7 | +4,6 % | +10,3 % | -0,9 | positive, sous la barre |
| contrôle : tous les autres jours, indices | 6921 | +0,072 % | 0,006 % | +0,024 % | +0,8 | +0,053 % | +1,7 | +4,6 % | +10,3 % | -0,9 | positive, sous la barre |
| semaine suivante (quatrième vendredi), US100 (un des trois meilleurs marchés à la sélection) | 144 | +0,584 % | 0,006 % | +0,359 % | +1,2 | +0,555 % | +1,5 | +4,4 % | +6,8 % | +0,4 | positive, sous la barre |
| contrôle : tous les autres jours, US100 (un des trois meilleurs marchés à la sélection) | 2307 | +0,090 % | 0,006 % | +0,031 % | +1,0 | +0,093 % | +2,2 | +6,0 % | +17,9 % | -0,8 | positive, sous la barre |
| contrôle : tous les autres jours, US30 (un des trois meilleurs marchés à la sélection) | 2307 | +0,058 % | 0,004 % | +0,022 % | +0,8 | +0,021 % | +0,8 | +4,3 % | +4,1 % | -0,9 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| semaine du troisième vendredi, marchés de la source | 105 | -0,094 % | 0,007 % | +0,160 % | +0,4 | -1,154 % | -1,2 | +2,0 % | -15,1 % | -1,3 | trop peu de trades |
| semaine du troisième vendredi, tous les marchés | 105 | -0,094 % | 0,007 % | +0,160 % | +0,4 | -1,154 % | -1,2 | +2,0 % | -15,1 % | -1,3 | trop peu de trades |
| semaine du troisième vendredi, indices | 105 | -0,094 % | 0,007 % | +0,160 % | +0,4 | -1,154 % | -1,2 | +2,0 % | -15,1 % | -1,3 | trop peu de trades |
| semaine suivante (quatrième vendredi), marchés de la source | 105 | +0,733 % | 0,007 % | +0,756 % | +2,1 | +0,165 % | +0,2 | +9,5 % | +2,2 % | +0,9 | trop peu de trades |
| semaine suivante (quatrième vendredi), tous les marchés | 105 | +0,733 % | 0,007 % | +0,756 % | +2,1 | +0,165 % | +0,2 | +9,5 % | +2,2 % | +0,9 | trop peu de trades |
| semaine suivante (quatrième vendredi), indices | 105 | +0,733 % | 0,007 % | +0,756 % | +2,1 | +0,165 % | +0,2 | +9,5 % | +2,2 % | +0,9 | trop peu de trades |
| contrôle : tous les autres jours, marchés de la source | 1698 | +0,086 % | 0,007 % | +0,038 % | +0,9 | +0,067 % | +1,0 | +7,3 % | +13,1 % | -0,4 | positive, sous la barre |
| contrôle : tous les autres jours, tous les marchés | 1698 | +0,086 % | 0,007 % | +0,038 % | +0,9 | +0,067 % | +1,0 | +7,3 % | +13,1 % | -0,4 | positive, sous la barre |
| contrôle : tous les autres jours, indices | 1698 | +0,086 % | 0,007 % | +0,038 % | +0,9 | +0,067 % | +1,0 | +7,3 % | +13,1 % | -0,4 | positive, sous la barre |
| contrôle : tous les autres jours, US100 (un des trois meilleurs marchés à la sélection) | 566 | +0,118 % | 0,008 % | +0,069 % | +1,3 | +0,098 % | +0,9 | +13,3 % | +19,1 % | +0,1 | positive, sous la barre |
| contrôle : tous les autres jours, US500 (un des trois meilleurs marchés à la sélection) | 566 | +0,084 % | 0,008 % | +0,040 % | +1,0 | +0,054 % | +0,8 | +7,7 % | +10,6 % | -0,5 | positive, sous la barre |
| contrôle : tous les autres jours, US30 (un des trois meilleurs marchés à la sélection) | 566 | +0,055 % | 0,005 % | +0,004 % | +0,1 | +0,048 % | +0,8 | +0,8 % | +9,5 % | -0,8 | positive, sous la barre |

### Indice américain de 1 h 30 à 3 h 30, heure de New York

Source : Nina Boyarchenko, Lars Larsen et Paul Whelan (Réserve fédérale de New York, « The Overnight Drift ») ; Oleg Bondarenko et Dmitriy Muravyev, résumés par Alpha Architect (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf). Contrat E-mini S&P 500, 1998-2020 : de 2 h à 3 h, +1,48 point de base par nuit (t de 7,1). Sharpe avant puis après frais : 2 h à 3 h, 1,1 puis -0,5 ; 1 h 30 à 3 h 30, 1,3 puis 0,3 ; 1 h 30 à 3 h 30 seulement après des ventes en fin de séance, 1,8 puis 1,1. Les auteurs : sans condition, « pas rentable en pratique ». Bondarenko et Muravyev, 2004-2018 : de 23 h 30 à 3 h 30, 7,6 % par an, Sharpe 1,67.

Règle codée : bougies de 15 minutes, heure de New York, sans stop : achat à l'ouverture de la bougie de 1 h 30, vente à l'ouverture de celle de 3 h 30, toutes les nuits cotées (si la bougie de vente manque, la première des trois heures suivantes). Autres fenêtres des sources : 2 h à 3 h, et 23 h 30 à 3 h 30. Version conditionnelle : la source mesure le sens des ordres de 15 h 15 à 16 h 15, que nous n'avons pas ; à la place (notre hypothèse) la nuit n'est jouée que si l'indice a baissé de 15 h 15 à 16 h 15 lors de la dernière séance, datant de trois jours au plus ; second remplaçant : la séance de 9 h 30 à 16 h a clôturé sous son ouverture. Le filtre de Bondarenko et Muravyev (hausse du VIX) n'est pas codable. L'US Tech 100 est une extension.

Relecture de la source : deux relectures (les 100 000 premiers caractères du rapport de la Fed, les deux résumés d'Alpha Architect) ; échantillons arrêtés en 2018 et 2020.

Pas encore mesurée sur ces cours.

### Zone de bruit : garder la nuit les achats encore ouverts à la clôture

Source : Concretum Group (Carlo Zarattini), « Breaking the Rules of Intraday Trading », 26 mars 2026 (https://concretumgroup.com/breaking-the-rules-of-intraday-trading/). SPY, janvier 2006 à janvier 2026, sans frais. Achats vendus à la clôture : 7,3 % par an (Sharpe 0,76) ; gardés jusqu'à l'ouverture suivante : 13,4 % (0,97). Les ventes se dégradent la nuit (6,3 % à 1,5 %). Version mixte (achats gardés, ventes fermées) : environ 20 % par an, Sharpe 1,07, pire baisse -34,1 %.

Règle codée : notre règle de zone de bruit (fast/rules.py, réglages du bot sur l'US Tech 100 : bougies de 30 minutes, 14 jours, position coupée dès que le cours rentre dans la zone), entrées inchangées. Seul ajout, celui de la source : un achat encore ouvert pendant la dernière bougie n'est pas vendu à la clôture mais à l'ouverture de la séance suivante ; les ventes sont rachetées à la clôture. Un vendredi gardé paie trois nuits. Contrôles : tout fermé à la clôture (la règle du bot), et le miroir, ventes gardées la nuit, que la source dit perdant. Rejouée avec la sortie du bot sur l'Allemagne 40 (position tenue jusqu'à la fin de séance). Ce qui s'écarte : le signal de la source (bandes d'ATR autour de l'ouverture, sortie au retour à l'ouverture) n'est pas publié en entier et n'est pas recodé, c'est notre signal qui est joué ; ni dosage par la volatilité ni levier ; l'US 500 et l'Allemagne 40 sont des extensions.

Relecture de la source : date, marché, période et chiffres conformes ; le multiple d'ATR, sa durée et la taille des bougies ne sont pas publiés ; résultats du vendeur, sans frais.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achats gardés la nuit, marchés de la source | 577 | +0,065 % | 0,008 % | +0,052 % | +1,7 | +0,048 % | +1,0 | +10,5 % | +10,1 % | +1,9 | positive, sous la barre |
| achats gardés la nuit, tous les marchés | 1990 | +0,041 % | 0,007 % | +0,031 % | +1,8 | +0,021 % | +0,9 | +7,0 % | +5,2 % | +1,8 | positive, sous la barre |
| achats gardés la nuit, indices | 1990 | +0,041 % | 0,007 % | +0,031 % | +1,8 | +0,021 % | +0,9 | +7,0 % | +5,2 % | +1,8 | positive, sous la barre |
| contrôle : tout fermé à la clôture, marchés de la source | 577 | +0,054 % | 0,008 % | +0,051 % | +1,5 | +0,037 % | +0,8 | +10,2 % | +7,6 % | +1,7 | positive, sous la barre |
| contrôle : tout fermé à la clôture, tous les marchés | 1990 | +0,031 % | 0,007 % | +0,029 % | +1,7 | +0,014 % | +0,6 | +6,5 % | +3,4 % | +1,7 | positive, sous la barre |
| contrôle : tout fermé à la clôture, indices | 1990 | +0,031 % | 0,007 % | +0,029 % | +1,7 | +0,014 % | +0,6 | +6,5 % | +3,4 % | +1,7 | positive, sous la barre |
| miroir : ventes gardées la nuit, marchés de la source | 577 | +0,021 % | 0,008 % | +0,035 % | +0,9 | -0,031 % | -0,6 | +6,9 % | -6,5 % | +0,4 | ne tient pas |
| miroir : ventes gardées la nuit, tous les marchés | 1990 | +0,020 % | 0,007 % | +0,025 % | +1,0 | -0,013 % | -0,5 | +5,7 % | -3,2 % | +0,6 | ne tient pas |
| miroir : ventes gardées la nuit, indices | 1990 | +0,020 % | 0,007 % | +0,025 % | +1,0 | -0,013 % | -0,5 | +5,7 % | -3,2 % | +0,6 | ne tient pas |
| achats gardés la nuit, position tenue jusqu'à la fin de séance, marchés de la source | 427 | +0,112 % | 0,008 % | +0,095 % | +1,6 | +0,077 % | +0,9 | +14,2 % | +11,7 % | +1,7 | positive, sous la barre |
| achats gardés la nuit, position tenue jusqu'à la fin de séance, tous les marchés | 1426 | +0,078 % | 0,008 % | +0,064 % | +1,9 | +0,039 % | +0,8 | +10,5 % | +6,7 % | +1,8 | positive, sous la barre |
| achats gardés la nuit, position tenue jusqu'à la fin de séance, indices | 1426 | +0,078 % | 0,008 % | +0,064 % | +1,9 | +0,039 % | +0,8 | +10,5 % | +6,7 % | +1,8 | positive, sous la barre |
| contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, marchés de la source | 427 | +0,083 % | 0,008 % | +0,069 % | +1,2 | +0,086 % | +1,2 | +10,3 % | +13,1 % | +1,6 | positive, sous la barre |
| contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, tous les marchés | 1426 | +0,056 % | 0,008 % | +0,053 % | +1,7 | +0,040 % | +1,0 | +8,6 % | +6,8 % | +1,9 | positive, sous la barre |
| contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, indices | 1426 | +0,056 % | 0,008 % | +0,053 % | +1,7 | +0,040 % | +1,0 | +8,6 % | +6,8 % | +1,9 | positive, sous la barre |
| contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, DE40 (un des trois meilleurs marchés à la sélection) | 513 | +0,065 % | 0,007 % | +0,063 % | +2,0 | +0,046 % | +0,9 | +11,1 % | +8,8 % | +2,0 | positive, sous la barre |
| contrôle : tout fermé à la clôture, DE40 (un des trois meilleurs marchés à la sélection) | 760 | +0,033 % | 0,007 % | +0,031 % | +1,8 | +0,017 % | +0,7 | +8,1 % | +4,8 % | +1,7 | positive, sous la barre |
| achats gardés la nuit, US100 (un des trois meilleurs marchés à la sélection) | 577 | +0,065 % | 0,008 % | +0,052 % | +1,7 | +0,048 % | +1,0 | +10,5 % | +10,1 % | +1,9 | positive, sous la barre |

### Indice européen acheté en fin de séance, vendu à l'ouverture

Source : Andrea Unger (Unger Academy, stratégie « bias » sur le DAX) ; contrôles de Rene Berteit (stock3) et d'une note de STOXX (https://ungeracademy.com/blog/trading-dax-futures-eur122-000-in-2-years-with-these-strategies-explanation-rules). Unger, un contrat DAX : 173 trades depuis avril 2021, 56 % de gagnants, plus de 38 000 euros. stock3 : 4 499 nuits, environ 0,034 % brut par nuit, « pas utilisable tel quel ». STOXX, EURO STOXX 50, 2016-2025 : la nuit +12,9 % par an, la journée -4,3 % ; la nuit moins 2 points de base par jour, 7,3 %, sous l'indice gardé.

Règle codée : achat seul, chaque jour coté, sans stop ni filtre. À la minute (bougies de 15 minutes) : achat à 17 h 15, vente à 9 h le jour coté suivant, heure de Francfort (fuseau supposé, la source n'en donne pas). Bougies de 30 minutes, séance seule : 17 h 15 n'existe pas, l'achat se fait à la clôture de la séance (17 h 30) et la vente à l'ouverture de la séance suivante (9 h). Second réglage : achat à 17 h. L'US 500 et l'US Tech 100 servent de contrôle : achat à la clôture de 16 h (15 h 30 pour le second réglage), vente à l'ouverture de 9 h 30, heure de New York. Un vendredi paie trois nuits. Les jours fériés ne sont pas retirés. La source compte 173 trades en deux ans environ, bien moins qu'un par jour, sans donner de filtre : ici chaque jour coté.

Relecture de la source : entrée à 17 h 15 et sortie à 9 h confirmées ; le gain moyen par trade d'Unger ne colle pas avec ses totaux et sa phrase sur les frais se contredit.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, marchés de la source | 758 | +0,054 % | 0,007 % | +0,034 % | +1,0 | -0,023 % | -0,5 | +8,8 % | -6,1 % | +0,4 | ne tient pas |
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, tous les marchés | 3779 | +0,049 % | 0,014 % | +0,012 % | +0,4 | -0,016 % | -0,4 | +3,2 % | -4,2 % | -0,0 | ne tient pas |
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, indices | 3779 | +0,049 % | 0,014 % | +0,012 % | +0,4 | -0,016 % | -0,4 | +3,2 % | -4,2 % | -0,0 | ne tient pas |
| achat à 17 h, vente à 9 h, marchés de la source | 758 | +0,052 % | 0,007 % | +0,042 % | +1,3 | -0,047 % | -0,9 | +11,0 % | -12,2 % | +0,2 | ne tient pas |
| achat à 17 h, vente à 9 h, tous les marchés | 3779 | +0,047 % | 0,014 % | +0,016 % | +0,6 | -0,028 % | -0,7 | +4,1 % | -7,4 % | -0,2 | ne tient pas |
| achat à 17 h, vente à 9 h, indices | 3779 | +0,047 % | 0,014 % | +0,016 % | +0,6 | -0,028 % | -0,7 | +4,1 % | -7,4 % | -0,2 | ne tient pas |
| achat à 17 h, vente à 9 h, DE40 (un des trois meilleurs marchés à la sélection) | 758 | +0,052 % | 0,007 % | +0,042 % | +1,3 | -0,047 % | -0,9 | +11,0 % | -12,2 % | +0,2 | ne tient pas |
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, US100 (un des trois meilleurs marchés à la sélection) | 757 | +0,071 % | 0,008 % | +0,043 % | +1,2 | +0,007 % | +0,1 | +11,2 % | +1,9 % | +0,8 | positive, sous la barre |
| achat à 17 h, vente à 9 h, US100 (un des trois meilleurs marchés à la sélection) | 757 | +0,075 % | 0,008 % | +0,044 % | +1,2 | +0,017 % | +0,2 | +11,5 % | +4,4 % | +0,7 | positive, sous la barre |

### Or acheté la nuit

Source : Istvan Oldemar Schuch Schuch (blog MQL5, 6 novembre 2026) ; mining.com (SK Options Trading) ; Quantified Strategies (https://www.mql5.com/en/blogs/post/779464). MQL5, or, 2011 à octobre 2026, écart et financement payés : 2 489 trades, +2,74 points de base par trade (t de 2,86) ; +0,07 jusqu'à mi-2020, +5,49 ensuite ; +1,56 avec le dimanche soir. Quantified Strategies, clôture à ouverture : environ +0,04 % par nuit, « sans doute pas jouable après frais ». mining.com, 2001-2010, sans frais : du fixing de l'après-midi à celui du matin, +947 %.

Règle codée : achat seul, sans stop, à l'ouverture des bougies de 30 minutes. Ligne principale (MQL5) : achat à 18 h, heure de New York, les lundi, mardi, mercredi et jeudi, vente à 3 h. Le même avec le dimanche soir. Fixings de Londres : achat à 15 h, vente à 10 h 30 le jour coté suivant, et le miroir de mining.com, vente à 10 h 30 rachetée à 15 h. Clôture à ouverture de la bourse : achat à 16 h, vente à 9 h 30, heure de New York. Contrôle : la journée, achat à 3 h, vente à 16 h 30. Si la bougie de vente manque (fermeture avancée, jour férié), la vente se fait à la première bougie des trois heures suivantes : pour le contrôle, c'est parfois la reprise de 18 h. L'écart achat-vente payé à 18 h est celui de la fin de cette bougie (18 h 30), le seul que nos bougies gardent : celui de la reprise elle-même peut être plus large. Un vendredi gardé paie trois nuits. Nos cours commencent en 2024, dans la période où la source dit que la règle marche : ce n'est pas un contrôle indépendant. L'argent est une extension.

Relecture de la source : chiffres conformes dans toutes les sources ; le résultat de MQL5 est un survivant parmi environ 49 000 essais, avec des jours choisis après coup, nul pendant ses neuf premières années.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 18 h à 3 h (New York), du lundi au jeudi, marchés de la source | 608 | +0,063 % | 0,012 % | +0,055 % | +2,3 | +0,042 % | +0,5 | +11,3 % | +8,8 % | +0,5 | positive, sous la barre |
| 18 h à 3 h (New York), du lundi au jeudi, tous les marchés | 1216 | +0,054 % | 0,051 % | +0,011 % | +0,4 | -0,013 % | -0,1 | +2,3 % | -2,6 % | -0,9 | ne tient pas |
| 18 h à 3 h (New York), du lundi au jeudi, matières premières | 1216 | +0,054 % | 0,051 % | +0,011 % | +0,4 | -0,013 % | -0,1 | +2,3 % | -2,6 % | -0,9 | ne tient pas |
| 18 h à 3 h, dimanche soir compris, marchés de la source | 761 | +0,057 % | 0,012 % | +0,058 % | +2,5 | +0,015 % | +0,2 | +15,1 % | +3,8 % | +0,3 | positive, sous la barre |
| 18 h à 3 h, dimanche soir compris, tous les marchés | 1521 | +0,065 % | 0,052 % | +0,024 % | +0,8 | -0,008 % | -0,1 | +6,1 % | -2,1 % | -0,7 | ne tient pas |
| 18 h à 3 h, dimanche soir compris, matières premières | 1521 | +0,065 % | 0,052 % | +0,024 % | +0,8 | -0,008 % | -0,1 | +6,1 % | -2,1 % | -0,7 | ne tient pas |
| 15 h à 10 h 30 le lendemain (Londres), marchés de la source | 759 | +0,070 % | 0,012 % | +0,116 % | +3,1 | -0,129 % | -1,2 | +29,9 % | -33,5 % | -0,8 | pas confirmée |
| 15 h à 10 h 30 le lendemain (Londres), tous les marchés | 1517 | +0,101 % | 0,044 % | +0,139 % | +2,9 | -0,186 % | -1,2 | +35,9 % | -48,4 % | -0,9 | ne tient pas |
| 15 h à 10 h 30 le lendemain (Londres), matières premières | 1517 | +0,101 % | 0,044 % | +0,139 % | +2,9 | -0,186 % | -1,2 | +35,9 % | -48,4 % | -0,9 | ne tient pas |
| miroir : vente de 10 h 30 à 15 h (Londres), marchés de la source | 760 | -0,018 % | 0,012 % | -0,013 % | -0,5 | -0,065 % | -1,2 | -3,4 % | -16,9 % | -0,4 | perd même sans frais |
| miroir : vente de 10 h 30 à 15 h (Londres), tous les marchés | 1520 | -0,004 % | 0,044 % | -0,031 % | -1,0 | -0,084 % | -1,0 | -8,1 % | -21,8 % | -0,7 | perd même sans frais |
| miroir : vente de 10 h 30 à 15 h (Londres), matières premières | 1520 | -0,004 % | 0,044 % | -0,031 % | -1,0 | -0,084 % | -1,0 | -8,1 % | -21,8 % | -0,7 | perd même sans frais |
| 16 h à 9 h 30 le lendemain (New York), marchés de la source | 732 | +0,099 % | 0,013 % | +0,093 % | +2,5 | +0,004 % | +0,0 | +23,3 % | +1,0 % | -0,0 | positive, sous la barre |
| 16 h à 9 h 30 le lendemain (New York), tous les marchés | 1465 | +0,111 % | 0,050 % | +0,080 % | +1,7 | -0,046 % | -0,3 | +20,0 % | -11,6 % | -0,7 | ne tient pas |
| 16 h à 9 h 30 le lendemain (New York), matières premières | 1465 | +0,111 % | 0,050 % | +0,080 % | +1,7 | -0,046 % | -0,3 | +20,0 % | -11,6 % | -0,7 | ne tient pas |
| contrôle : la journée, 3 h à 16 h 30 (New York), marchés de la source | 760 | +0,006 % | 0,013 % | +0,047 % | +1,2 | -0,124 % | -1,4 | +12,2 % | -32,4 % | -1,6 | ne tient pas |
| contrôle : la journée, 3 h à 16 h 30 (New York), tous les marchés | 1520 | +0,003 % | 0,054 % | +0,044 % | +0,9 | -0,255 % | -1,9 | +11,5 % | -66,4 % | -2,1 | ne tient pas |
| contrôle : la journée, 3 h à 16 h 30 (New York), matières premières | 1520 | +0,003 % | 0,054 % | +0,044 % | +0,9 | -0,255 % | -1,9 | +11,5 % | -66,4 % | -2,1 | ne tient pas |
| 15 h à 10 h 30 le lendemain (Londres), GOLD (un des trois meilleurs marchés à la sélection) | 759 | +0,070 % | 0,012 % | +0,116 % | +3,1 | -0,129 % | -1,2 | +29,9 % | -33,5 % | -0,8 | pas confirmée |
| 18 h à 3 h, dimanche soir compris, GOLD (un des trois meilleurs marchés à la sélection) | 761 | +0,057 % | 0,012 % | +0,058 % | +2,5 | +0,015 % | +0,2 | +15,1 % | +3,8 % | +0,3 | positive, sous la barre |
| 16 h à 9 h 30 le lendemain (New York), GOLD (un des trois meilleurs marchés à la sélection) | 732 | +0,099 % | 0,013 % | +0,093 % | +2,5 | +0,004 % | +0,0 | +23,3 % | +1,0 % | -0,0 | positive, sous la barre |
| 15 h à 10 h 30 le lendemain (Londres), marchés de la source, marché calme (adaptation retenue) | 253 | +0,069 % | 0,011 % | +0,153 % | +3,5 | -0,203 % | -1,5 | +20,6 % | -49,9 % | -0,7 | pas confirmée |
| 15 h à 10 h 30 le lendemain (Londres), tous les marchés, tendance haussière (adaptation retenue) | 850 | +0,189 % | 0,042 % | +0,201 % | +3,2 | -0,075 % | -0,3 | +50,7 % | -13,4 % | +0,3 | pas confirmée |
| 15 h à 10 h 30 le lendemain (Londres), matières premières, tendance haussière (adaptation retenue) | 850 | +0,189 % | 0,042 % | +0,201 % | +3,2 | -0,075 % | -0,3 | +50,7 % | -13,4 % | +0,3 | pas confirmée |

### Bitcoin au plus haut de 10 jours

Source : Quantpedia : Padysak et Vojtko (mars 2022), relu par Beluska (septembre 2024) (https://quantpedia.com/trend-following-and-mean-reversion-in-bitcoin/). Règle du plus haut ou du plus bas de 10 jours, novembre 2015 à février 2022, sans frais : 98,4 % par an, volatilité 47,8 %, pire baisse -37,7 %. Relecture de février 2022 à août 2024 : la règle du plus haut « tient toujours », 20 jours mieux que 10, celle du plus bas a échoué.

Règle codée : à la clôture de la bougie du jour (minuit UTC ; 18 h à New York sur les bougies refaites) : si cette clôture est la plus haute des 10 dernières, celle du jour comprise, le bitcoin est tenu jusqu'à la clôture suivante, sinon rien. Tant que la condition tient, la position reste ouverte. Sans stop. Aussi sur 20 jours. La formule de la source est dans une image : 10 clôtures, celle du jour comprise, est notre lecture. L'ether est une extension.

Relecture de la source : règles, dates et chiffres confirmés par deux relectures ; les chiffres de la règle du plus haut seule sont dans des images ; aucun frais.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus haut de 10 jours, marchés de la source | 427 | +1,028 % | 0,068 % | +1,099 % | +2,4 | +0,329 % | +1,0 | +39,5 % | +12,7 % | +1,5 | positive, sous la barre |
| plus haut de 10 jours, tous les marchés | 791 | +1,548 % | 0,075 % | +1,876 % | +4,2 | +0,337 % | +0,9 | +62,3 % | +11,9 % | +2,7 | pas confirmée |
| plus haut de 10 jours, crypto | 791 | +1,548 % | 0,075 % | +1,876 % | +4,2 | +0,337 % | +0,9 | +62,3 % | +11,9 % | +2,7 | pas confirmée |
| plus haut de 20 jours, marchés de la source | 310 | +1,346 % | 0,068 % | +1,496 % | +2,5 | +0,485 % | +1,1 | +39,1 % | +14,0 % | +1,8 | positive, sous la barre |
| plus haut de 20 jours, tous les marchés | 573 | +2,054 % | 0,075 % | +2,677 % | +4,5 | +0,301 % | +0,7 | +64,3 % | +8,1 % | +3,3 | pas confirmée |
| plus haut de 20 jours, crypto | 573 | +2,054 % | 0,075 % | +2,677 % | +4,5 | +0,301 % | +0,7 | +64,3 % | +8,1 % | +3,3 | pas confirmée |
| plus haut de 20 jours, ETHUSD (un des trois meilleurs marchés à la sélection) | 263 | +2,889 % | 0,083 % | +4,087 % | +4,0 | +0,091 % | +0,2 | +97,4 % | +2,3 % | +3,0 | pas confirmée |
| plus haut de 10 jours, ETHUSD (un des trois meilleurs marchés à la sélection) | 364 | +2,158 % | 0,083 % | +2,794 % | +3,7 | +0,346 % | +0,7 | +91,0 % | +11,4 % | +2,5 | pas confirmée |
| plus haut de 20 jours, BTCUSD (un des trois meilleurs marchés à la sélection) | 310 | +1,346 % | 0,068 % | +1,496 % | +2,5 | +0,485 % | +1,1 | +39,1 % | +14,0 % | +1,8 | positive, sous la barre |
| plus haut de 10 jours, marchés de la source, tendance haussière (adaptation retenue) | 279 | +1,526 % | 0,068 % | +2,062 % | +3,0 | +0,091 % | +0,2 | +58,2 % | +2,5 % | +2,1 | pas confirmée |
| plus haut de 10 jours, tous les marchés, tendance haussière (adaptation retenue) | 501 | +2,004 % | 0,075 % | +2,822 % | +4,3 | +0,004 % | +0,0 | +72,6 % | +0,1 % | +2,9 | pas confirmée |
| plus haut de 10 jours, tous les marchés, marché calme (adaptation retenue) | 465 | +1,628 % | 0,075 % | +1,665 % | +3,2 | +0,950 % | +1,8 | +34,4 % | +19,1 % | +2,5 | pas confirmée |
| plus haut de 10 jours, crypto, tendance haussière (adaptation retenue) | 501 | +2,004 % | 0,075 % | +2,822 % | +4,3 | +0,004 % | +0,0 | +72,6 % | +0,1 % | +2,9 | pas confirmée |
| plus haut de 10 jours, crypto, marché calme (adaptation retenue) | 465 | +1,628 % | 0,075 % | +1,665 % | +3,2 | +0,950 % | +1,8 | +34,4 % | +19,1 % | +2,5 | pas confirmée |
| plus haut de 20 jours, tous les marchés, tendance haussière (adaptation retenue) | 386 | +2,571 % | 0,075 % | +3,635 % | +4,5 | +0,093 % | +0,2 | +72,4 % | +1,8 % | +3,4 | pas confirmée |
| plus haut de 20 jours, tous les marchés, marché calme (adaptation retenue) | 354 | +1,926 % | 0,075 % | +2,179 % | +3,3 | +0,852 % | +1,4 | +33,7 % | +14,0 % | +2,6 | pas confirmée |
| plus haut de 20 jours, crypto, tendance haussière (adaptation retenue) | 386 | +2,571 % | 0,075 % | +3,635 % | +4,5 | +0,093 % | +0,2 | +72,4 % | +1,8 % | +3,4 | pas confirmée |
| plus haut de 20 jours, crypto, marché calme (adaptation retenue) | 354 | +1,926 % | 0,075 % | +2,179 % | +3,3 | +0,852 % | +1,4 | +33,7 % | +14,0 % | +2,6 | pas confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus haut de 10 jours, marchés de la source | 94 | +0,558 % | 0,103 % | +0,454 % | +1,1 | -0,048 % | -0,1 | +17,2 % | -1,4 % | +0,6 | ne tient pas |
| plus haut de 10 jours, tous les marchés | 184 | +0,417 % | 0,109 % | +0,323 % | +0,7 | -0,186 % | -0,3 | +11,3 % | -5,5 % | +0,3 | ne tient pas |
| plus haut de 10 jours, crypto | 184 | +0,417 % | 0,109 % | +0,323 % | +0,7 | -0,186 % | -0,3 | +11,3 % | -5,5 % | +0,3 | ne tient pas |
| plus haut de 20 jours, marchés de la source | 70 | +0,573 % | 0,103 % | +0,525 % | +1,0 | -0,223 % | -0,3 | +16,8 % | -5,3 % | +0,5 | ne tient pas |
| plus haut de 20 jours, tous les marchés | 131 | +0,564 % | 0,107 % | +0,535 % | +0,9 | -0,223 % | -0,4 | +14,0 % | -5,4 % | +0,5 | ne tient pas |
| plus haut de 20 jours, crypto | 131 | +0,564 % | 0,107 % | +0,535 % | +0,9 | -0,223 % | -0,4 | +14,0 % | -5,4 % | +0,5 | ne tient pas |
| plus haut de 10 jours, BTCUSD (un des trois meilleurs marchés à la sélection) | 94 | +0,558 % | 0,103 % | +0,454 % | +1,1 | -0,048 % | -0,1 | +17,2 % | -1,4 % | +0,6 | ne tient pas |
| plus haut de 20 jours, BTCUSD (un des trois meilleurs marchés à la sélection) | 70 | +0,573 % | 0,103 % | +0,525 % | +1,0 | -0,223 % | -0,3 | +16,8 % | -5,3 % | +0,5 | ne tient pas |
| plus haut de 20 jours, ETHUSD (un des trois meilleurs marchés à la sélection) | 61 | +0,552 % | 0,112 % | +0,546 % | +0,5 | -0,224 % | -0,3 | +12,8 % | -5,7 % | +0,3 | ne tient pas |

### Bitcoin au plus haut de 10 jours, tenu quand la bourse de New York est fermée

Source : Quantpedia : Dujava (novembre 2024), d'après Padysak et Vojtko (https://quantpedia.com/how-to-profitably-trade-bitcoins-overnight-sessions/). Hors échantillon depuis octobre 2021 : « plus de 35 % » pour une pire baisse d'environ -12 %, sans frais ; la phrase ne dit pas pour quelle version, et semble parler de la règle de base (achat à 16 h, tenu un jour de bourse entier). Les chiffres de la version de nuit sont dans des images. Les trois nuits de la variante finale ont été choisies après avoir vu les résultats.

Règle codée : un jour où la bourse de New York ouvre, à 16 h : achat si le cours du bitcoin à 16 h est le plus haut des dix derniers relevés de 16 h (un par jour, week-ends compris, celui du jour compris) ; vente à 10 h le jour de bourse suivant (la source compte la séance de 10 h à 16 h). Un vendredi est donc tenu jusqu'au lundi, et un jour férié de la bourse est traversé (calendrier de NYSE en dur ; les clôtures avancées à 13 h sont ignorées). Sans stop. La source ne dit pas comment mesurer le plus haut de 10 jours en cours de journée : seconde lecture, le cours de 16 h est le plus haut des cours de demi-heure des 240 dernières heures. Variante finale de la source : seulement les nuits du vendredi, du lundi et du mardi. Vente à 9 h 30, l'ouverture réelle de la bourse. Contrôle : toutes les nuits, sans condition. L'ether est une extension.

Relecture de la source : règles et chiffres confirmés par deux relectures ; le chiffre hors échantillon tient en une phrase vague, aucun frais.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| au plus haut de 10 jours à 16 h, vendu à 10 h, marchés de la source | 151 | +0,217 % | 0,098 % | +0,153 % | +0,7 | -0,309 % | -0,8 | +9,1 % | -15,5 % | -0,2 | ne tient pas |
| au plus haut de 10 jours à 16 h, vendu à 10 h, tous les marchés | 274 | +0,279 % | 0,105 % | +0,279 % | +1,2 | -0,472 % | -1,2 | +14,8 % | -20,0 % | +0,1 | ne tient pas |
| au plus haut de 10 jours à 16 h, vendu à 10 h, crypto | 274 | +0,279 % | 0,105 % | +0,279 % | +1,2 | -0,472 % | -1,2 | +14,8 % | -20,0 % | +0,1 | ne tient pas |
| au plus haut des 240 dernières heures, marchés de la source | 24 | -0,390 % | 0,110 % | -0,312 % | -0,7 | -1,901 % | -3,2 | -3,8 % | -11,1 % | -1,6 | trop peu de trades |
| au plus haut des 240 dernières heures, tous les marchés | 48 | +0,576 % | 0,113 % | +0,342 % | +0,7 | +0,643 % | +0,4 | +3,9 % | +2,8 % | +0,6 | positive, sous la barre |
| au plus haut des 240 dernières heures, crypto | 48 | +0,576 % | 0,113 % | +0,342 % | +0,7 | +0,643 % | +0,4 | +3,9 % | +2,8 % | +0,6 | positive, sous la barre |
| seulement les nuits du vendredi, du lundi et du mardi, marchés de la source | 93 | +0,148 % | 0,102 % | +0,044 % | +0,2 | -0,314 % | -0,8 | +1,6 % | -10,8 % | -0,6 | ne tient pas |
| seulement les nuits du vendredi, du lundi et du mardi, tous les marchés | 167 | +0,200 % | 0,108 % | +0,150 % | +0,5 | -0,478 % | -1,1 | +5,0 % | -13,9 % | -0,3 | ne tient pas |
| seulement les nuits du vendredi, du lundi et du mardi, crypto | 167 | +0,200 % | 0,108 % | +0,150 % | +0,5 | -0,478 % | -1,1 | +5,0 % | -13,9 % | -0,3 | ne tient pas |
| vendu à 9 h 30, marchés de la source | 151 | +0,189 % | 0,098 % | +0,108 % | +0,6 | -0,287 % | -0,8 | +6,4 % | -14,4 % | -0,4 | ne tient pas |
| vendu à 9 h 30, tous les marchés | 274 | +0,284 % | 0,105 % | +0,239 % | +1,1 | -0,338 % | -0,9 | +12,7 % | -14,3 % | +0,2 | ne tient pas |
| vendu à 9 h 30, crypto | 274 | +0,284 % | 0,105 % | +0,239 % | +1,1 | -0,338 % | -0,9 | +12,7 % | -14,3 % | +0,2 | ne tient pas |
| contrôle : toutes les nuits, sans condition, marchés de la source | 737 | +0,091 % | 0,095 % | +0,030 % | +0,3 | -0,361 % | -2,2 | +7,6 % | -91,2 % | -1,6 | ne tient pas |
| contrôle : toutes les nuits, sans condition, tous les marchés | 1474 | +0,105 % | 0,104 % | +0,052 % | +0,4 | -0,391 % | -2,2 | +13,2 % | -98,8 % | -1,2 | ne tient pas |
| contrôle : toutes les nuits, sans condition, crypto | 1474 | +0,105 % | 0,104 % | +0,052 % | +0,4 | -0,391 % | -2,2 | +13,2 % | -98,8 % | -1,2 | ne tient pas |
| au plus haut de 10 jours à 16 h, vendu à 10 h, ETHUSD (un des trois meilleurs marchés à la sélection) | 123 | +0,356 % | 0,114 % | +0,430 % | +1,2 | -0,681 % | -1,4 | +20,7 % | -25,2 % | +0,3 | ne tient pas |
| vendu à 9 h 30, ETHUSD (un des trois meilleurs marchés à la sélection) | 123 | +0,401 % | 0,114 % | +0,397 % | +1,1 | -0,404 % | -0,9 | +19,1 % | -15,0 % | +0,5 | ne tient pas |
| au plus haut de 10 jours à 16 h, vendu à 10 h, BTCUSD (un des trois meilleurs marchés à la sélection) | 151 | +0,217 % | 0,098 % | +0,153 % | +0,7 | -0,309 % | -0,8 | +9,1 % | -15,5 % | -0,2 | ne tient pas |

### Rebond des perdants de la nuit entre indices

Source : Pasquale Della Corte, Robert Kosowski et Tianyu Wang (« Market Closure and Short-Term Reversal », 2015), résumé par CXO Advisory ; rejoué par Quant Returns (https://www.cxoadvisory.com/technical-trading/overnightintraday-return-reversal-trading/). Actions américaines, 1993-2014, sans frais : 1,68 % par jour, Sharpe de 24 (des chiffres qui sentent l'effet du premier cours coté). Paniers d'ETF de secteurs, 2007-2025 : 0,13 à 0,29 % par jour brut. Aucun chiffre lisible pour les indices.

Règle codée : trois paniers joués séparément : les quatre indices américains, les quatre européens, les huit actions. Chaque jour à l'ouverture de la séance : rendement de nuit de chaque marché (ouverture contre clôture de la veille) moins la moyenne du panier ; chaque marché est pesé par l'opposé de cet écart (les perdants de la nuit sont achetés, les gagnants vendus), le tout ramené à 100 % d'achats et 100 % de ventes ; tout est fermé à la clôture du jour. Sans stop ni filtre. Le signal lit l'ouverture qui sert aussi de prix d'entrée : la règle est rejouée avec une entrée à l'ouverture de la deuxième bougie de 30 minutes. Un jour n'est joué que si tout le panier cote la veille et ouvre ce jour-là à la même minute. Les jours fériés où un indice cote sans que sa bourse ouvre ne sont pas retirés (une vingtaine de jours sur 756 pour les indices américains). Les actions sont une extension (c'est le résultat le plus fort de l'étude).

Relecture de la source : règle, poids et périodes conformes ; l'étude elle-même n'a pas été ouverte, rien après frais.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| entrée à l'ouverture, marchés de la source | 5984 | +0,006 % | 0,007 % | -0,003 % | -0,7 | +0,003 % | +0,5 | -0,8 % | +0,8 % | -0,0 | ne tient pas |
| entrée à l'ouverture, tous les marchés | 11832 | -0,020 % | 0,025 % | -0,041 % | -4,0 | -0,054 % | -3,8 | -10,3 % | -13,8 % | -5,3 | perd même sans frais |
| entrée à l'ouverture, indices | 5984 | +0,006 % | 0,007 % | -0,003 % | -0,7 | +0,003 % | +0,5 | -0,8 % | +0,8 % | -0,0 | ne tient pas |
| entrée à l'ouverture, actions | 5848 | -0,047 % | 0,043 % | -0,080 % | -4,0 | -0,113 % | -4,1 | -19,9 % | -28,5 % | -5,5 | perd même sans frais |
| contrôle : entrée à l'ouverture de la deuxième bougie, marchés de la source | 5984 | +0,000 % | 0,007 % | -0,007 % | -2,0 | -0,005 % | -1,1 | -1,9 % | -1,4 % | -2,0 | perd, mangée par les frais |
| contrôle : entrée à l'ouverture de la deuxième bougie, tous les marchés | 11832 | -0,013 % | 0,024 % | -0,036 % | -4,7 | -0,040 % | -3,9 | -9,1 % | -10,2 % | -5,8 | perd même sans frais |
| contrôle : entrée à l'ouverture de la deuxième bougie, indices | 5984 | +0,000 % | 0,007 % | -0,007 % | -2,0 | -0,005 % | -1,1 | -1,9 % | -1,4 % | -2,0 | perd, mangée par les frais |
| contrôle : entrée à l'ouverture de la deuxième bougie, actions | 5848 | -0,027 % | 0,041 % | -0,066 % | -4,4 | -0,075 % | -3,7 | -16,3 % | -19,0 % | -5,6 | perd même sans frais |
| entrée à l'ouverture, US30 (un des trois meilleurs marchés à la sélection) | 756 | +0,032 % | 0,003 % | +0,029 % | +1,4 | +0,029 % | +1,0 | +7,5 % | +7,4 % | +1,6 | positive, sous la barre |
| contrôle : entrée à l'ouverture de la deuxième bougie, US30 (un des trois meilleurs marchés à la sélection) | 756 | +0,026 % | 0,003 % | +0,024 % | +1,3 | +0,022 % | +0,9 | +6,2 % | +5,6 % | +1,4 | positive, sous la barre |
| entrée à l'ouverture, RTY (un des trois meilleurs marchés à la sélection) | 756 | +0,048 % | 0,014 % | +0,043 % | +1,2 | +0,015 % | +0,4 | +11,2 % | +4,0 % | +1,3 | positive, sous la barre |

### Écart du week-end à contre-pied (devises et or)

Source : EarnForex (« Forex Gap Strategy ») ; FXNX (« Forex Weekend Gap Size: 500 Sunday Opens and Their Fill Rates ») (https://www.earnforex.com/forex-strategy/forex-gap-strategy). EarnForex : 1 612 pips en sept semaines sur le GBP/JPY (mai 2010), six signaux bons sur sept, rien d'autre. FXNX (https://fxnx.com/en/blog/forex-weekend-gap-size-500-sunday-opens-their-fill-rates) : 73 % des écarts comblés en 24 heures, 85 % sous un demi-ATR, 28 % au-dessus de 0,75 ATR ; aucun résultat de trading.

Règle codée : classique ajouté, deux sources en ligne. Écart : première cotation de la semaine contre la dernière du vendredi. EarnForex (ligne principale) : si l'écart vaut au moins 5 fois l'écart achat-vente moyen des cinq derniers jours, position contre l'écart à la reprise, ni stop ni objectif, fermée à la dernière clôture de la semaine. FXNX : écart entre 0,2 et 0,5 fois l'ATR(14) des journées, entrée contre l'écart, objectif à la clôture du vendredi, stop à 1,2 fois la distance entre l'entrée et cet objectif (la page se contredit : ailleurs elle mesure cette distance à la reprise) ; la source attend 35 à 45 minutes après la reprise : ici l'ouverture de la deuxième bougie de 30 minutes, si l'écart n'est pas déjà comblé ; elle ne donne pas de sortie au temps : fin de la première journée (notre choix, c'est sa fenêtre de 24 heures). Sur les bougies journalières, la reprise du dimanche est l'ouverture de la bougie du lundi, l'entrée FXNX se fait à cette ouverture, et l'écart achat-vente compté est l'habituel, plus étroit que celui de la reprise : ces lignes sont flattées ; à l'inverse, quand la bougie du lundi touche le stop et l'objectif de FXNX, le moteur compte le stop, ce qui noircit cette ligne-là : pour FXNX, la mesure à 30 minutes fait foi. EarnForex recommande le GBP/JPY, que nous n'avons pas ; l'or est une extension.

Relecture de la source : règles lues en ligne le 15 décembre 2026 ; aucune des deux pages ne publie de test sérieux.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, marchés de la source | 975 | +0,080 % | 0,008 % | +0,045 % | +0,7 | -0,017 % | -0,2 | +1,2 % | -0,5 % | +0,4 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, tous les marchés | 1388 | +0,055 % | 0,009 % | +0,057 % | +0,9 | -0,133 % | -1,5 | +1,6 % | -4,0 % | -0,2 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, matières premières | 413 | -0,003 % | 0,011 % | +0,083 % | +0,7 | -0,444 % | -1,8 | +3,0 % | -14,4 % | -0,7 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, devises | 975 | +0,080 % | 0,008 % | +0,045 % | +0,7 | -0,017 % | -0,2 | +1,2 % | -0,5 % | +0,4 | ne tient pas |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, marchés de la source | 188 | -0,043 % | 0,008 % | -0,053 % | -1,7 | -0,050 % | -1,4 | -0,2 % | -0,3 % | -2,3 | perd même sans frais |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, tous les marchés | 279 | -0,053 % | 0,009 % | -0,046 % | -1,6 | -0,091 % | -2,0 | -0,3 % | -0,6 % | -2,5 | perd même sans frais |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, matières premières | 91 | -0,073 % | 0,011 % | -0,033 % | -0,6 | -0,208 % | -1,5 | -0,3 % | -1,4 % | -1,4 | perd même sans frais |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, devises | 188 | -0,043 % | 0,008 % | -0,053 % | -1,7 | -0,050 % | -1,4 | -0,2 % | -0,3 % | -2,3 | perd même sans frais |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, USDJPY (un des trois meilleurs marchés à la sélection) | 344 | +0,193 % | 0,008 % | +0,165 % | +1,9 | +0,085 % | +0,7 | +4,6 % | +2,6 % | +1,8 | positive, sous la barre |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, GOLD (un des trois meilleurs marchés à la sélection) | 413 | -0,003 % | 0,011 % | +0,083 % | +0,7 | -0,444 % | -1,8 | +3,0 % | -14,4 % | -0,7 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, EURUSD (un des trois meilleurs marchés à la sélection) | 352 | +0,008 % | 0,006 % | -0,006 % | -0,1 | -0,120 % | -1,4 | -0,2 % | -4,0 % | -0,7 | perd, mangée par les frais |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, marchés de la source | 1650 | +0,102 % | 0,015 % | +0,051 % | +0,9 | +0,013 % | +0,2 | +1,0 % | +0,3 % | +0,9 | positive, sous la barre |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, tous les marchés | 1650 | +0,102 % | 0,015 % | +0,051 % | +0,9 | +0,013 % | +0,2 | +1,0 % | +0,3 % | +0,9 | positive, sous la barre |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, devises | 1650 | +0,102 % | 0,015 % | +0,051 % | +0,9 | +0,013 % | +0,2 | +1,0 % | +0,3 % | +0,9 | positive, sous la barre |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, marchés de la source | 510 | -0,027 % | 0,017 % | -0,057 % | -2,6 | -0,024 % | -1,2 | -0,3 % | -0,2 % | -2,8 | perd même sans frais |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, tous les marchés | 510 | -0,027 % | 0,017 % | -0,057 % | -2,6 | -0,024 % | -1,2 | -0,3 % | -0,2 % | -2,8 | perd même sans frais |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, devises | 510 | -0,027 % | 0,017 % | -0,057 % | -2,6 | -0,024 % | -1,2 | -0,3 % | -0,2 % | -2,8 | perd même sans frais |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, GBPJPY (un des trois meilleurs marchés à la sélection) | 278 | +0,276 % | 0,014 % | +0,232 % | +1,9 | +0,178 % | +1,8 | +5,4 % | +4,3 % | +2,2 | positive, sous la barre |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, EURJPY (un des trois meilleurs marchés à la sélection) | 276 | +0,158 % | 0,012 % | +0,130 % | +1,3 | +0,036 % | +0,3 | +3,0 % | +0,9 % | +1,2 | positive, sous la barre |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, NZDUSD (un des trois meilleurs marchés à la sélection) | 176 | +0,141 % | 0,027 % | +0,144 % | +0,9 | -0,156 % | -0,7 | +2,4 % | -1,8 % | +0,6 | ne tient pas |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, marchés de la source | 217 | +0,008 % | 0,052 % | -0,089 % | -0,8 | -0,095 % | -0,7 | -2,0 % | -3,0 % | -1,2 | perd, mangée par les frais |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, tous les marchés | 311 | -0,115 % | 0,041 % | -0,026 % | -0,2 | -0,480 % | -2,7 | -0,6 % | -16,4 % | -1,7 | perd même sans frais |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, matières premières | 94 | -0,401 % | 0,014 % | +0,120 % | +0,3 | -1,342 % | -2,4 | +3,5 % | -56,6 % | -1,4 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, devises | 217 | +0,008 % | 0,052 % | -0,089 % | -0,8 | -0,095 % | -0,7 | -2,0 % | -3,0 % | -1,2 | perd, mangée par les frais |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, marchés de la source | 46 | +0,023 % | 0,028 % | -0,055 % | -0,8 | +0,040 % | +0,9 | -0,3 % | +0,4 % | -0,3 | trop peu de trades |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, tous les marchés | 67 | -0,051 % | 0,023 % | -0,053 % | -0,8 | -0,108 % | -0,6 | -0,3 % | -1,0 % | -0,9 | trop peu de trades |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, matières premières | 21 | -0,215 % | 0,013 % | -0,048 % | -0,4 | -0,392 % | -0,8 | -0,3 % | -4,9 % | -0,9 | trop peu de trades |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, devises | 46 | +0,023 % | 0,028 % | -0,055 % | -0,8 | +0,040 % | +0,9 | -0,3 % | +0,4 % | -0,3 | trop peu de trades |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, GOLD (un des trois meilleurs marchés à la sélection) | 94 | -0,401 % | 0,014 % | +0,120 % | +0,3 | -1,342 % | -2,4 | +3,5 % | -56,6 % | -1,4 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, USDJPY (un des trois meilleurs marchés à la sélection) | 75 | +0,042 % | 0,042 % | -0,083 % | -0,5 | +0,024 % | +0,1 | -2,1 % | +0,7 % | -0,5 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, EURUSD (un des trois meilleurs marchés à la sélection) | 90 | -0,103 % | 0,040 % | -0,196 % | -1,2 | -0,187 % | -1,3 | -5,6 % | -7,4 % | -1,7 | perd même sans frais |

### Plage asiatique des devises à contre-pied

Source : article MQL5 n° 4102, « Night trading during the Asian session: How to stay profitable » (robot BollingerBandsForFlat) (https://www.mql5.com/en/articles/4102). EUR/USD en bougies de 30 minutes, du 1er janvier au 3 novembre 2017, dépôt de 100 : +152 % en cours reconstruits, +48 % en cours réels, réglages optimisés sur cette même période.

Règle codée : classique ajouté. Bougies de 30 minutes, bandes de Bollinger à 2 écarts-types calculées sur les bougies closes. Ligne principale, réglages optimisés de l'article : bandes de 11 bougies, de 1 h à 11 h à Moscou (22 h à 8 h UTC), tous les jours sauf le mardi ; vente quand le cours touche la bande haute, achat sur la bande basse, objectif à 12 pips, stop à 14 pips, tout est fermé à la fin de la fenêtre. Ce qui s'écarte : l'article déclenche au marché quand le cours acheteur dépasse la bande d'environ 0,1 pip, ici un ordre à cours limité sur la bande ; son retournement sur signal inverse n'est pas repris ; l'article donne ses heures en heure de Moscou, mais le robot lit l'heure du serveur du courtier, supposée ici égale à celle de Moscou (UTC+3 toute l'année). Second réglage, les conventions usuelles de ce genre de robot (de mémoire, sans source fiable) : bandes de 20 bougies, de minuit à 6 h GMT, objectif à la moyenne mobile, stop à 25 pips ; ces conventions parlent de bougies de 5 ou 15 minutes, jouées ici à 30 minutes. L'article juge l'EUR/USD le plus adapté ; GBP/USD et USD/JPY sont des extensions.

Relecture de la source : règle lue en ligne le 15 décembre 2026 ; dix mois de test, sur la période qui a servi à régler le robot.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de l'article : 11 bougies, 1 h à 11 h à Moscou, marchés de la source | 1437 | +0,002 % | 0,006 % | -0,005 % | -1,5 | -0,004 % | -0,9 | -2,3 % | -2,0 % | -1,7 | perd, mangée par les frais |
| réglages de l'article : 11 bougies, 1 h à 11 h à Moscou, tous les marchés | 6022 | -0,005 % | 0,008 % | -0,014 % | -8,8 | -0,010 % | -4,2 | -10,1 % | -6,5 % | -9,6 | perd même sans frais |
| réglages de l'article : 11 bougies, 1 h à 11 h à Moscou, devises | 6022 | -0,005 % | 0,008 % | -0,014 % | -8,8 | -0,010 % | -4,2 | -10,1 % | -6,5 % | -9,6 | perd même sans frais |
| conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne, marchés de la source | 834 | -0,002 % | 0,006 % | -0,007 % | -1,8 | -0,008 % | -1,6 | -2,0 % | -2,3 % | -2,3 | perd même sans frais |
| conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne, tous les marchés | 3119 | -0,006 % | 0,008 % | -0,014 % | -4,5 | -0,012 % | -3,1 | -5,2 % | -4,0 % | -5,5 | perd même sans frais |
| conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne, devises | 3119 | -0,006 % | 0,008 % | -0,014 % | -4,5 | -0,012 % | -3,1 | -5,2 % | -4,0 % | -5,5 | perd même sans frais |
| réglages de l'article : 11 bougies, 1 h à 11 h à Moscou, EURUSD (un des trois meilleurs marchés à la sélection) | 1437 | +0,002 % | 0,006 % | -0,005 % | -1,5 | -0,004 % | -0,9 | -2,3 % | -2,0 % | -1,7 | perd, mangée par les frais |
| conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne, EURUSD (un des trois meilleurs marchés à la sélection) | 834 | -0,002 % | 0,006 % | -0,007 % | -1,8 | -0,008 % | -1,6 | -2,0 % | -2,3 % | -2,3 | perd même sans frais |
| conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne, USDJPY (un des trois meilleurs marchés à la sélection) | 1422 | -0,009 % | 0,007 % | -0,017 % | -3,8 | -0,015 % | -2,3 | -9,0 % | -6,3 % | -4,4 | perd même sans frais |

### Oops de Larry Williams : l'écart d'ouverture qui échoue

Source : Larry Williams ; rejoué par Andrea Unger (Unger Academy, 4 juin 2025) et par Oxfordstrat (https://ungeracademy.com/?p=7737). Unger, contrat DAX, 2010 à mi-2025 : tout écart, environ 163 000 euros nets, pire baisse 45 000, 230 euros par trade ; écart d'au moins 15 points, 400 euros par trade ; l'achat nettement meilleur que la vente ; en perte en 2023, 2024 et 2025. Oxfordstrat (https://oxfordstrat.com/?p=4503), 42 contrats à terme, 1980-2011 : note D, la plus basse.

Règle codée : la séance ouvre sous le plus bas de la séance de la veille : achat stop à ce plus bas, valable la journée. Elle ouvre au-dessus du plus haut de la veille : vente stop à ce plus haut. Ligne principale (Unger) : sortie à la première ouverture de séance où le trade gagne, stop de 2 000 euros par contrat, soit 80 points de DAX : 80 points tels quels sur l'Allemagne 40 ; sur les autres marchés, la même part du cours pour un DAX à 12 000, son niveau moyen de 2010 à 2025, soit 0,67 % de la clôture de la veille (notre conversion). Le second réglage d'Unger, un écart d'au moins 15 points (0,125 % du cours), est codé (réglage gap) mais n'est pas une ligne mesurée : les cours fabriqués des tests n'ont aucun écart de cette taille. Oxfordstrat : sortie à la clôture du jour d'entrée, ou du cinquième jour (n = 1 et n = 5 de son « n-ième jour à la clôture », balayé de 1 à 40 ; compter le jour d'entrée comme le premier est notre lecture), stop à 6 ATR(20) de la veille. Cette règle n'a de sens que sur une vraie ouverture de bourse : elle n'est pas jouée sur les bougies de minuit à minuit. Elle n'est pas jouée non plus sur les bougies de séance, qui couvrent la même période : un plus bas du jour sous le stop y compterait comme un stop même s'il précède l'entrée. Bougies de 30 minutes : l'entrée est servie dans la demi-heure qui touche le niveau (pas dans la dernière de la séance), la position est ensuite suivie de séance en séance. Quand cette demi-heure passe aussi au-delà du stop, on ne sait pas lequel est venu d'abord et le pire est compté, un stop (26 trades sur 185 sur l'Allemagne 40, dont 9 sûrs : la bougie clôture au-delà du stop) ; ce pire cas noircit le résultat. Une exception : si la demi-heure a ouvert au-delà du stop (la séance ouvre plus de 80 points sous le plus bas de la veille, puis y remonte), le cours qui touche le stop précède l'entrée, et le trade n'est compté stoppé que si la bougie clôture au-delà (10 trades sur 185 échappent ainsi à un stop que le moteur aurait compté). Unger joue la séance du contrat, de 8 h à 22 h ; ici la séance au comptant. Les autres indices et les actions sont des extensions.

Relecture de la source : règles, stop, séance et chiffres des deux scénarios d'Unger confirmés, ainsi que la baisse depuis 2022 ; ses frais ne sont pas dits ; les statistiques d'Oxfordstrat sont dans des images.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Unger : première ouverture gagnante, stop de 80 points de DAX, marchés de la source | 185 | +0,008 % | 0,007 % | +0,012 % | +0,2 | -0,050 % | -0,6 | +0,8 % | -2,8 % | +0,2 | ne tient pas |
| Unger : première ouverture gagnante, stop de 80 points de DAX, tous les marchés | 2443 | +0,081 % | 0,053 % | -0,007 % | -0,1 | +0,081 % | +1,2 | -0,4 % | +4,2 % | +0,8 | ne tient pas |
| Unger : première ouverture gagnante, stop de 80 points de DAX, indices | 1475 | +0,052 % | 0,014 % | +0,012 % | +0,3 | +0,060 % | +1,1 | +0,8 % | +3,9 % | +1,3 | positive, sous la barre |
| Unger : première ouverture gagnante, stop de 80 points de DAX, actions | 968 | +0,126 % | 0,112 % | -0,036 % | -0,4 | +0,114 % | +0,9 | -1,5 % | +4,6 % | +0,2 | ne tient pas |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), marchés de la source | 188 | -0,023 % | 0,007 % | -0,072 % | -1,2 | +0,076 % | +0,9 | -5,0 % | +4,4 % | -0,2 | ne tient pas |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), tous les marchés | 2837 | +0,094 % | 0,082 % | +0,050 % | +0,7 | -0,070 % | -0,7 | +3,0 % | -4,3 % | +0,6 | ne tient pas |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), indices | 1541 | +0,026 % | 0,015 % | -0,008 % | -0,2 | +0,053 % | +1,2 | -0,5 % | +3,5 % | +0,9 | ne tient pas |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), actions | 1296 | +0,175 % | 0,163 % | +0,119 % | +0,8 | -0,213 % | -1,1 | +6,6 % | -12,1 % | +0,5 | ne tient pas |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), marchés de la source | 93 | -0,240 % | 0,007 % | -0,506 % | -1,7 | +0,284 % | +0,7 | -17,6 % | +8,2 % | -0,5 | ne tient pas |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), tous les marchés | 1452 | +0,115 % | 0,084 % | +0,018 % | +0,1 | -0,115 % | -0,3 | +0,6 % | -3,6 % | +0,4 | ne tient pas |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), indices | 756 | +0,069 % | 0,015 % | -0,059 % | -0,5 | +0,141 % | +0,9 | -1,9 % | +4,6 % | +0,7 | ne tient pas |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), actions | 696 | +0,165 % | 0,160 % | +0,102 % | +0,2 | -0,400 % | -0,5 | +3,1 % | -11,7 % | +0,3 | ne tient pas |
| Unger : première ouverture gagnante, stop de 80 points de DAX, FR40 (un des trois meilleurs marchés à la sélection) | 179 | +0,152 % | 0,012 % | +0,128 % | +1,8 | +0,122 % | +1,1 | +8,2 % | +7,3 % | +2,1 | positive, sous la barre |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), PLTR (un des trois meilleurs marchés à la sélection) | 172 | +0,404 % | 0,217 % | +0,312 % | +1,3 | -0,158 % | -0,4 | +20,2 % | -8,3 % | +1,2 | ne tient pas |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), PLTR (un des trois meilleurs marchés à la sélection) | 87 | +1,844 % | 0,217 % | +1,716 % | +1,2 | +1,140 % | +0,7 | +55,5 % | +31,8 % | +1,5 | positive, sous la barre |

### Plage de l'or avant Londres

Source : Rene Balke (YouTube, 5 août 2025), rejoué par Trader's Second Brain ; Shanawaz Pinjori (blog MQL5, 13 octobre 2026, vendeur du robot « Gold London Range Breakout ») (https://traderssecondbrain.com/strategies/gold-time-range-breakout). Trader's Second Brain, règle de Balke, or, trois ans : 793 trades, 54 % de gagnants, facteur de profit 1,40, +128 %, pire baisse -13,5 %. Pinjori (https://www.mql5.com/en/blogs/post/777540), or, janvier 2023 à septembre 2026 : 715 trades, facteur de profit 1,38, pire baisse 17,3 % ; 1,61 sur 157 trades en 2026. Contre-exemple : la même idée sur le GBP/USD, 2016-2026, -60 %, facteur de profit 0,72 (Backtrex).

Règle codée : A (Balke) : plage = plus haut et plus bas de 3 h 05 à 6 h 05, heure du serveur ; ensuite achat stop au plus haut et vente stop au plus bas, stop à 1 % du prix d'entrée, pas d'objectif, tout est fermé à 18 h 55 ; journée sautée si la plage dépasse 1 % ; un achat et une vente au plus par jour, joués à part parce qu'ils peuvent être ouverts ensemble chez la source. Deux ajouts non confirmés (résumé automatique de la vidéo), chacun à part : seule la première cassure est jouée ; plage entre 0,15 et 0,85 % du cours. B (Pinjori) : plage de 3 h à 8 h ; à 8 h, achat stop au-dessus et vente stop au-dessous, le premier servi annule l'autre, un trade par jour ; stop de l'autre côté de la plage, plafonné à 0,6 % ; objectif à 2,5 fois le risque ; stop ramené au prix d'entrée une fois 1,5 fois le risque gagné (dès la bougie suivante) ; fermé à 21 h ; journée sautée si la plage fait moins de 0,30 % ou plus de 1,60 %. La « petite marge » de Pinjori n'est pas chiffrée : zéro, puis un écart achat-vente. Aucune source ne donne le fuseau du serveur : l'horloge habituelle des courtiers MetaTrader est supposée (New York plus 7 heures, soit UTC+2 l'hiver et UTC+3 l'été, deux heures de plus qu'à Londres), et les mêmes heures sont rejouées en UTC. Bougies de 30 minutes : 3 h 05, 6 h 05 et 18 h 55 deviennent 3 h, 6 h et 19 h ; à la minute (bougies de 5 minutes) les heures sont exactes. Une journée dont une bougie de la plage manque est sautée. Contrôle : l'or simplement acheté à la fin de la plage A et vendu à 18 h 55. Nos cours de 2024 à 2026 sont la période de test des sources et celle de la hausse de l'or : seuls les ventes, le contrôle et les autres marchés (argent, EUR/USD, GBP/USD, des extensions) apprennent quelque chose.

Relecture de la source : règles et chiffres confirmés pour les deux versions ; ni fuseau du serveur, ni écart achat-vente, ni dates de test chez Trader's Second Brain ; « compte réel vérifié » n'est qu'un titre de vidéo.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, marchés de la source | 904 | +0,069 % | 0,012 % | +0,030 % | +1,4 | +0,148 % | +2,2 | +10,6 % | +32,8 % | +2,3 | positive, sous la barre |
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, tous les marchés | 3908 | +0,016 % | 0,018 % | -0,010 % | -0,9 | +0,020 % | +1,2 | -3,7 % | +5,4 % | -0,5 | ne tient pas |
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, matières premières | 1431 | +0,041 % | 0,036 % | -0,016 % | -0,6 | +0,119 % | +1,7 | -4,8 % | +14,3 % | -0,1 | ne tient pas |
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, devises | 2477 | +0,001 % | 0,008 % | -0,006 % | -1,0 | -0,008 % | -1,1 | -2,6 % | -3,4 % | -1,5 | perd, mangée par les frais |
| A, horloge UTC, marchés de la source | 1120 | +0,022 % | 0,012 % | +0,013 % | +0,6 | +0,003 % | +0,1 | +5,1 % | +1,1 % | +0,3 | positive, sous la barre |
| A, horloge UTC, tous les marchés | 4485 | +0,006 % | 0,021 % | -0,015 % | -1,3 | -0,017 % | -0,9 | -5,9 % | -5,7 % | -1,8 | perd, mangée par les frais |
| A, horloge UTC, matières premières | 1911 | +0,005 % | 0,039 % | -0,032 % | -1,4 | -0,039 % | -0,7 | -12,0 % | -8,6 % | -1,8 | perd, mangée par les frais |
| A, horloge UTC, devises | 2574 | +0,006 % | 0,008 % | +0,000 % | +0,0 | -0,007 % | -1,0 | +0,1 % | -2,9 % | -0,4 | ne tient pas |
| A, première cassure seulement (non confirmé), marchés de la source | 625 | +0,121 % | 0,012 % | +0,075 % | +2,2 | +0,219 % | +2,4 | +17,9 % | +35,1 % | +3,1 | positive, sous la barre |
| A, première cassure seulement (non confirmé), tous les marchés | 2484 | +0,031 % | 0,018 % | +0,005 % | +0,3 | +0,037 % | +1,4 | +1,1 % | +6,4 % | +0,6 | positive, sous la barre |
| A, première cassure seulement (non confirmé), matières premières | 960 | +0,077 % | 0,035 % | +0,016 % | +0,4 | +0,176 % | +1,9 | +3,1 % | +15,0 % | +1,0 | positive, sous la barre |
| A, première cassure seulement (non confirmé), devises | 1524 | +0,003 % | 0,008 % | -0,004 % | -0,3 | -0,008 % | -0,5 | -1,0 % | -2,1 % | -0,5 | perd, mangée par les frais |
| A, plage entre 0,15 et 0,85 % (non confirmé), marchés de la source | 807 | +0,058 % | 0,012 % | +0,024 % | +1,1 | +0,127 % | +1,8 | +7,7 % | +23,1 % | +1,9 | positive, sous la barre |
| A, plage entre 0,15 et 0,85 % (non confirmé), tous les marchés | 2113 | +0,016 % | 0,023 % | -0,017 % | -1,1 | +0,030 % | +1,0 | -3,6 % | +3,6 % | -0,7 | ne tient pas |
| A, plage entre 0,15 et 0,85 % (non confirmé), matières premières | 1237 | +0,033 % | 0,034 % | -0,020 % | -0,8 | +0,105 % | +1,5 | -5,2 % | +10,1 % | -0,3 | ne tient pas |
| A, plage entre 0,15 et 0,85 % (non confirmé), devises | 876 | -0,007 % | 0,008 % | -0,013 % | -1,0 | -0,019 % | -1,2 | -1,9 % | -2,9 % | -1,5 | perd même sans frais |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, marchés de la source | 624 | +0,079 % | 0,012 % | +0,048 % | +1,6 | +0,106 % | +2,0 | +10,2 % | +23,2 % | +2,2 | positive, sous la barre |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, tous les marchés | 1236 | +0,043 % | 0,038 % | -0,010 % | -0,4 | +0,052 % | +1,1 | -1,2 % | +4,1 % | -0,2 | ne tient pas |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, matières premières | 1101 | +0,051 % | 0,042 % | -0,008 % | -0,3 | +0,064 % | +1,2 | -1,7 % | +9,1 % | -0,0 | ne tient pas |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, devises | 135 | -0,026 % | 0,008 % | -0,027 % | -0,5 | -0,058 % | -0,9 | -0,8 % | -1,0 % | -0,8 | perd même sans frais |
| B, horloge UTC, marchés de la source | 660 | +0,015 % | 0,012 % | +0,026 % | +0,9 | -0,043 % | -0,9 | +5,6 % | -10,3 % | -0,2 | ne tient pas |
| B, horloge UTC, tous les marchés | 1493 | -0,012 % | 0,037 % | -0,045 % | -2,1 | -0,062 % | -1,5 | -6,3 % | -6,2 % | -3,0 | perd même sans frais |
| B, horloge UTC, matières premières | 1194 | -0,010 % | 0,042 % | -0,045 % | -1,8 | -0,070 % | -1,4 | -10,0 % | -11,9 % | -2,7 | perd même sans frais |
| B, horloge UTC, devises | 299 | -0,022 % | 0,016 % | -0,043 % | -1,6 | -0,018 % | -0,4 | -2,7 % | -0,7 % | -1,6 | perd même sans frais |
| B, marge d'un écart achat-vente, marchés de la source | 623 | +0,085 % | 0,012 % | +0,056 % | +1,8 | +0,110 % | +2,0 | +11,8 % | +24,2 % | +2,4 | positive, sous la barre |
| B, marge d'un écart achat-vente, tous les marchés | 1233 | +0,041 % | 0,038 % | -0,016 % | -0,6 | +0,065 % | +1,3 | -1,9 % | +5,1 % | -0,2 | ne tient pas |
| B, marge d'un écart achat-vente, matières premières | 1098 | +0,051 % | 0,041 % | -0,013 % | -0,5 | +0,079 % | +1,5 | -2,6 % | +11,2 % | -0,0 | ne tient pas |
| B, marge d'un écart achat-vente, devises | 135 | -0,037 % | 0,009 % | -0,041 % | -0,8 | -0,065 % | -1,0 | -1,2 % | -1,1 % | -1,2 | perd même sans frais |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, marchés de la source | 761 | +0,013 % | 0,012 % | +0,040 % | +1,1 | -0,081 % | -0,9 | +10,4 % | -21,0 % | -1,3 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, tous les marchés | 3050 | +0,012 % | 0,027 % | +0,016 % | +0,6 | -0,083 % | -1,2 | +4,3 % | -21,7 % | -1,6 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, matières premières | 1522 | +0,025 % | 0,047 % | +0,035 % | +0,7 | -0,145 % | -1,1 | +9,2 % | -37,8 % | -1,5 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, devises | 1528 | -0,001 % | 0,008 % | -0,003 % | -0,2 | -0,022 % | -1,2 | -0,7 % | -5,7 % | -0,8 | perd même sans frais |
| A, première cassure seulement (non confirmé), GOLD (un des trois meilleurs marchés à la sélection) | 625 | +0,121 % | 0,012 % | +0,075 % | +2,2 | +0,219 % | +2,4 | +17,9 % | +35,1 % | +3,1 | positive, sous la barre |
| B, marge d'un écart achat-vente, GOLD (un des trois meilleurs marchés à la sélection) | 623 | +0,085 % | 0,012 % | +0,056 % | +1,8 | +0,110 % | +2,0 | +11,8 % | +24,2 % | +2,4 | positive, sous la barre |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, GOLD (un des trois meilleurs marchés à la sélection) | 624 | +0,079 % | 0,012 % | +0,048 % | +1,6 | +0,106 % | +2,0 | +10,2 % | +23,2 % | +2,2 | positive, sous la barre |
| A, première cassure seulement (non confirmé), marchés de la source, achats seuls (adaptation retenue) | 328 | +0,139 % | 0,012 % | +0,125 % | +3,0 | +0,134 % | +1,1 | +16,5 % | +9,8 % | +1,8 | pas confirmée |

### Faux franchissement du plus haut ou du plus bas de la veille (pétrole)

Source : Andrea Unger (Unger Academy, article repris par Benzinga le 5 mai 2025) (https://benzinga.com/z/45202553). Contrat pétrole, bougies de 30 minutes, 2010-2024, frais non précisés : règle de base 2 989 trades, 33 dollars par trade (environ 0,05 % du contrat, la taille de notre écart achat-vente) ; 64 avec le filtre de volume ; 78 avec stop à 1 400 dollars et objectif à 1 800 ; 98 avec un filtre de figure au coefficient non publié.

Règle codée : bougies de 30 minutes, journée de 18 h à 17 h (New York). Une bougie passe au-dessus du plus haut de la veille et la bougie suivante clôture dessous : vente à cette clôture. Miroir à l'achat sous le plus bas de la veille. Stop à 1,50 dollar le baril (1 500 dollars par contrat de 1 000 barils), tout est fermé à la fin de la journée (17 h), aucune entrée dans la dernière bougie. Second réglage, optimisé par la source : stop à 1,40 dollar, objectif à 1,80. La source ne dit pas si l'entrée se fait à la clôture de la bougie ou à l'ouverture suivante (c'est le même cours à l'écart près), ni si « repasse dessous » est une clôture : c'est notre lecture. Le filtre de volume (volume de la bougie de cassure sous sa moyenne de 15 bougies) n'est pas codé : nos bougies de pétrole n'ont pas de volume. Le filtre de figure n'est pas publié en entier.

Relecture de la source : règles du pétrole et tous les chiffres confirmés ; résultats du promoteur, optimisés sur les mêmes données.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle de base, stop à 1,50 dollar, marchés de la source | 593 | +0,009 % | 0,050 % | -0,046 % | -0,6 | -0,042 % | -0,3 | -9,0 % | -9,1 % | -0,6 | perd, mangée par les frais |
| règle de base, stop à 1,50 dollar, tous les marchés | 593 | +0,009 % | 0,050 % | -0,046 % | -0,6 | -0,042 % | -0,3 | -9,0 % | -9,1 % | -0,6 | perd, mangée par les frais |
| règle de base, stop à 1,50 dollar, matières premières | 593 | +0,009 % | 0,050 % | -0,046 % | -0,6 | -0,042 % | -0,3 | -9,0 % | -9,1 % | -0,6 | perd, mangée par les frais |
| stop à 1,40 dollar et objectif à 1,80 (optimisés par la source), marchés de la source | 638 | -0,024 % | 0,050 % | -0,055 % | -0,8 | -0,116 % | -1,2 | -11,3 % | -28,5 % | -1,4 | perd même sans frais |
| stop à 1,40 dollar et objectif à 1,80 (optimisés par la source), tous les marchés | 638 | -0,024 % | 0,050 % | -0,055 % | -0,8 | -0,116 % | -1,2 | -11,3 % | -28,5 % | -1,4 | perd même sans frais |
| stop à 1,40 dollar et objectif à 1,80 (optimisés par la source), matières premières | 638 | -0,024 % | 0,050 % | -0,055 % | -0,8 | -0,116 % | -1,2 | -11,3 % | -28,5 % | -1,4 | perd même sans frais |
| règle de base, stop à 1,50 dollar, OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 593 | +0,009 % | 0,050 % | -0,046 % | -0,6 | -0,042 % | -0,3 | -9,0 % | -9,1 % | -0,6 | perd, mangée par les frais |
| stop à 1,40 dollar et objectif à 1,80 (optimisés par la source), OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 638 | -0,024 % | 0,050 % | -0,055 % | -0,8 | -0,116 % | -1,2 | -11,3 % | -28,5 % | -1,4 | perd même sans frais |

### Faux franchissement du plus haut ou du plus bas de la veille (or, Allemagne 40)

Source : Andrea Unger (Unger Academy, stratégies à contre-tendance sur l'or et le DAX) (https://ungeracademy.com/blog/intraday-strategies-on-gold-that-trade-against-the-trend-or-or-rules-performance). Or, bougies de 15 minutes : environ 135 dollars par trade, hors échantillon depuis 2018, sans tableau ; les frais ne sont pas précisés pour cette règle. DAX : « marche plutôt bien », sans chiffre.

Règle codée : une bougie clôture au-dessus du plus haut de la veille, puis la première bougie qui clôture dessous : vente à cette clôture. Miroir à l'achat sous le plus bas de la veille. Tout est fermé à la fin de la journée, aucune entrée dans la dernière bougie. La source ne publie ni stop, ni objectif, ni fenêtre horaire : sans stop ni objectif, toute la séance (notre choix, pour ne rien inventer). Or : journée de 18 h à 17 h, New York (la source ne dit pas où elle coupe la journée). Allemagne 40 : séance au comptant de 9 h à 17 h 30, veille et jour ; la source joue le contrat, coté plus longtemps. Bougies de 15 minutes sur les cours à la minute (celles de la source), de 30 minutes sinon. Le résultat par heure d'entrée, demandé par la relecture, n'est pas dans ce tableau.

Relecture de la source : la page, transcription d'une vidéo, décrit l'entrée en termes généraux (cassure du plus haut de la veille puis retour dessous) : « clôture au-dessus puis clôture dessous » est la lecture de la relecture ; stop, objectif et fenêtre non publiés, aucun tableau : des affirmations non vérifiées.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| clôture au-dessus puis clôture dessous, sans stop, marchés de la source | 735 | -0,012 % | 0,011 % | -0,044 % | -1,4 | +0,016 % | +0,2 | -5,5 % | +2,0 % | -0,4 | ne tient pas |
| clôture au-dessus puis clôture dessous, sans stop, tous les marchés | 735 | -0,012 % | 0,011 % | -0,044 % | -1,4 | +0,016 % | +0,2 | -5,5 % | +2,0 % | -0,4 | ne tient pas |
| clôture au-dessus puis clôture dessous, sans stop, matières premières | 417 | -0,011 % | 0,014 % | -0,040 % | -0,8 | -0,007 % | -0,1 | -5,7 % | -1,0 % | -0,3 | perd même sans frais |
| clôture au-dessus puis clôture dessous, sans stop, indices | 318 | -0,012 % | 0,007 % | -0,049 % | -1,4 | +0,046 % | +0,8 | -5,4 % | +5,0 % | -0,4 | ne tient pas |
| clôture au-dessus puis clôture dessous, sans stop, GOLD (un des trois meilleurs marchés à la sélection) | 417 | -0,011 % | 0,014 % | -0,040 % | -0,8 | -0,007 % | -0,1 | -5,7 % | -1,0 % | -0,3 | perd même sans frais |
| clôture au-dessus puis clôture dessous, sans stop, DE40 (un des trois meilleurs marchés à la sélection) | 318 | -0,012 % | 0,007 % | -0,049 % | -1,4 | +0,046 % | +0,8 | -5,4 % | +5,0 % | -0,4 | ne tient pas |

### 80-20 de Linda Raschke

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995) (https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf). Le livre ne donne aucune statistique.

Règle codée : la veille a ouvert dans les 20 % du haut de son amplitude et clôturé dans les 20 % du bas. Aujourd'hui, une fois le cours passé d'au moins 5 ticks sous le plus bas de la veille (le livre dit 5 à 15, à titre indicatif), achat stop au plus bas de la veille ; stop « près du plus bas du jour », dit le livre : un tick sous le plus bas du jour connu à ce moment, comme pour Turtle Soup (notre chiffrage) ; sortie à la clôture du jour, aucune entrée dans la dernière bougie. L'ordre est consommé à sa première touche, même si le trade est refusé parce que le stop est à moins de trois écarts achat-vente. Miroir à la vente. Un tick est compté 0,01 % du cours (0,05 point du contrat S&P 500 de 1995, vers 500 points : notre conversion). Le stop remonté à la main pour protéger le gain n'est pas codé. Le livre parle de la séance de jour : c'est le cas pour les indices ; l'or et le pétrole sont joués sur la journée de 18 h à 17 h (New York). Deux limites des bougies de 30 minutes, qui noircissent le résultat : l'ordre n'existe qu'à partir de la bougie qui suit le passage sous le plus bas, si bien qu'un retour dans la même demi-heure est servi plus tard et plus haut, à l'ouverture de la suivante (26 % des entrées sur nos cours) ; et quand la demi-heure d'entrée marque aussi un nouveau plus bas, on ne sait pas lequel est venu d'abord et le moteur compte un stop (32 % des trades). Des bougies plus fines trancheraient.

Relecture de la source : règles conformes au livre.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages du livre, 5 ticks, marchés de la source | 794 | -0,051 % | 0,017 % | -0,079 % | -3,3 | -0,047 % | -0,9 | -2,1 % | -1,4 % | -2,7 | perd même sans frais |
| réglages du livre, 5 ticks, tous les marchés | 794 | -0,051 % | 0,017 % | -0,079 % | -3,3 | -0,047 % | -0,9 | -2,1 % | -1,4 % | -2,7 | perd même sans frais |
| réglages du livre, 5 ticks, matières premières | 210 | -0,015 % | 0,028 % | -0,095 % | -1,6 | +0,063 % | +0,4 | -3,5 % | +2,4 % | -0,5 | ne tient pas |
| réglages du livre, 5 ticks, indices | 584 | -0,064 % | 0,013 % | -0,073 % | -3,0 | -0,085 % | -2,4 | -1,8 % | -2,3 % | -3,6 | perd même sans frais |
| réglages du livre, 5 ticks, US30 (un des trois meilleurs marchés à la sélection) | 63 | -0,022 % | 0,005 % | +0,011 % | +0,2 | -0,097 % | -1,1 | +0,2 % | -2,3 % | -0,5 | ne tient pas |
| réglages du livre, 5 ticks, US500 (un des trois meilleurs marchés à la sélection) | 80 | -0,050 % | 0,008 % | -0,024 % | -0,6 | -0,142 % | -3,7 | -0,8 % | -3,7 % | -1,5 | perd même sans frais |
| réglages du livre, 5 ticks, UK100 (un des trois meilleurs marchés à la sélection) | 74 | -0,061 % | 0,014 % | -0,092 % | -0,8 | -0,057 % | -1,4 | -2,0 % | -2,4 % | -1,0 | perd même sans frais |

### Cassure de volatilité de Larry Williams

Source : Larry Williams (Long-Term Secrets to Short-Term Trading, chapitre 4) ; script TradingView de Jayadev Rana ; article de Michael Wang (https://www.tradingview.com/script/ZHInQrDP-Larry-Williams-Volatility-Breakout-Jayadev-Rana/). Aucun résultat chiffré lisible dans les sources.

Règle codée : niveau haut = ouverture du jour + k fois l'amplitude de la veille (plus haut moins plus bas), niveau bas = ouverture - k fois cette amplitude ; achat stop en haut, vente stop en bas, un signal par jour. Ligne principale (script de Rana) : k = 0,5, sortie à la première ouverture de journée où le trade gagne (une option du script), stop au niveau opposé (le script place son stop à un multiple de l'amplitude sous l'entrée, multiple illisible sur sa page : le niveau opposé, soit 1 fois l'amplitude, est la lecture de la relecture). Wang (https://www.tradingview.com/chart/TSLA/vlvAMwqN-Volatility-Breakout-Trading-Explained/) : achat seul au-dessus de la clôture de la veille + 0,6 fois l'amplitude, vente à l'ouverture du lendemain, sans stop. Filtre du script, facultatif : seulement après une barre « étroite ou intérieure », lue ici NR7 ou jour intérieur (la page ne nomme pas le NR7). Le chapitre de Williams n'a pas été lu. Ouverture du jour : celle de la bourse sur les bougies de séance et de 30 minutes ; minuit UTC sur les bougies du courtier, ce qui n'est pas l'ouverture de la bourse (mesure grossière sur 12 ans) ; 18 h à New York (17 h pour l'euro) pour l'or, le pétrole et l'EUR/USD, notre choix, la source n'en dit rien. Quand les deux niveaux sont touchés le même jour, c'est une perte quel que soit l'ordre (le stop est le niveau opposé) : les bougies du jour suffisent.

Relecture de la source : réglages conformes à chaque page ; aucune source ne montre de résultat lisible ; k et le prix de référence changent d'une source à l'autre.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source | 12328 | +0,038 % | 0,020 % | +0,026 % | +1,0 | -0,058 % | -1,6 | +3,3 % | -7,4 % | -0,2 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), tous les marchés | 16669 | +0,037 % | 0,020 % | +0,006 % | +0,3 | -0,024 % | -0,8 | +0,8 % | -3,1 % | -0,4 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), matières premières | 2888 | +0,054 % | 0,029 % | -0,051 % | -1,0 | +0,098 % | +1,3 | -6,1 % | +12,2 % | -0,2 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), devises | 1453 | -0,003 % | 0,006 % | -0,047 % | -2,8 | +0,007 % | +0,3 | -5,6 % | +0,9 % | -2,1 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), indices | 12328 | +0,038 % | 0,020 % | +0,026 % | +1,0 | -0,058 % | -1,6 | +3,3 % | -7,4 % | -0,2 | ne tient pas |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), marchés de la source | 9223 | +0,037 % | 0,020 % | -0,009 % | -0,4 | -0,023 % | -0,8 | -0,9 % | -2,1 % | -4,6 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), tous les marchés | 12526 | +0,036 % | 0,020 % | -0,015 % | -0,7 | -0,003 % | -0,1 | -1,4 % | -0,3 % | -5,0 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), matières premières | 2205 | +0,060 % | 0,029 % | -0,024 % | -0,6 | +0,079 % | +1,1 | -2,2 % | +7,4 % | -2,2 | ne tient pas |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), devises | 1098 | -0,016 % | 0,006 % | -0,044 % | -2,9 | -0,010 % | -0,5 | -4,0 % | -0,9 % | -2,2 | perd même sans frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), indices | 9223 | +0,037 % | 0,020 % | -0,009 % | -0,4 | -0,023 % | -0,8 | -0,9 % | -2,1 % | -4,6 | perd, mangée par les frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source | 4712 | +0,008 % | 0,020 % | +0,006 % | +0,2 | -0,096 % | -2,4 | +0,3 % | -4,6 % | -1,5 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés | 6493 | +0,026 % | 0,020 % | +0,010 % | +0,4 | -0,051 % | -1,5 | +0,5 % | -2,5 % | -0,9 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières | 1177 | +0,118 % | 0,028 % | +0,059 % | +0,9 | +0,097 % | +1,1 | +2,9 % | +4,8 % | +1,2 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, devises | 604 | -0,015 % | 0,006 % | -0,049 % | -2,1 | -0,006 % | -0,2 | -2,4 % | -0,3 % | -1,8 | perd même sans frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, indices | 4712 | +0,008 % | 0,020 % | +0,006 % | +0,2 | -0,096 % | -2,4 | +0,3 % | -4,6 % | -1,5 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), US100 (un des trois meilleurs marchés à la sélection) | 1600 | +0,085 % | 0,006 % | +0,083 % | +1,9 | +0,015 % | +0,2 | +11,1 % | +2,0 % | +1,4 | positive, sous la barre |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), US500 (un des trois meilleurs marchés à la sélection) | 1576 | +0,071 % | 0,008 % | +0,071 % | +1,6 | -0,013 % | -0,3 | +9,4 % | -1,7 % | +1,2 | ne tient pas |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), GOLD (un des trois meilleurs marchés à la sélection) | 1120 | +0,113 % | 0,011 % | +0,045 % | +1,6 | +0,149 % | +3,2 | +4,2 % | +14,3 % | -0,2 | positive, sous la barre |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source, ventes seules (adaptation retenue) | 5465 | +0,136 % | 0,020 % | +0,150 % | +3,6 | +0,043 % | +0,6 | +8,7 % | +2,4 % | +6,1 | pas confirmée |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), tous les marchés, ventes seules (adaptation retenue) | 7342 | +0,149 % | 0,021 % | +0,143 % | +3,9 | +0,075 % | +1,4 | +8,1 % | +4,1 % | +7,1 | pas confirmée |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), indices, ventes seules (adaptation retenue) | 5465 | +0,136 % | 0,020 % | +0,150 % | +3,6 | +0,043 % | +0,6 | +8,7 % | +2,4 % | +6,1 | pas confirmée |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source, ventes seules (adaptation retenue) | 1833 | +0,183 % | 0,021 % | +0,212 % | +4,2 | +0,058 % | +1,0 | +4,1 % | +1,1 % | +6,4 | pas confirmée |
| k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés, ventes seules (adaptation retenue) | 2522 | +0,216 % | 0,021 % | +0,227 % | +5,4 | +0,111 % | +2,1 | +4,4 % | +2,1 % | +8,1 | confirmée |
| k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières, ventes seules (adaptation retenue) | 460 | +0,408 % | 0,029 % | +0,377 % | +3,6 | +0,320 % | +1,8 | +7,6 % | +5,8 % | +5,1 | pas confirmée |
| k = 0,5, seulement après un NR7 ou un jour intérieur, indices, ventes seules (adaptation retenue) | 1833 | +0,183 % | 0,021 % | +0,212 % | +4,2 | +0,058 % | +1,0 | +4,1 % | +1,1 % | +6,4 | pas confirmée |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source | 10893 | +0,031 % | 0,046 % | -0,043 % | -2,1 | -0,013 % | -0,4 | -5,7 % | -1,6 % | -2,1 | perd, mangée par les frais |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), tous les marchés | 10893 | +0,031 % | 0,046 % | -0,043 % | -2,1 | -0,013 % | -0,4 | -5,7 % | -1,6 % | -2,1 | perd, mangée par les frais |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), indices | 10893 | +0,031 % | 0,046 % | -0,043 % | -2,1 | -0,013 % | -0,4 | -5,7 % | -1,6 % | -2,1 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), marchés de la source | 8346 | +0,045 % | 0,046 % | -0,039 % | -1,7 | -0,015 % | -0,6 | -4,0 % | -1,5 % | -5,0 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), tous les marchés | 8346 | +0,045 % | 0,046 % | -0,039 % | -1,7 | -0,015 % | -0,6 | -4,0 % | -1,5 % | -5,0 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), indices | 8346 | +0,045 % | 0,046 % | -0,039 % | -1,7 | -0,015 % | -0,6 | -4,0 % | -1,5 % | -5,0 | perd, mangée par les frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source | 3979 | +0,058 % | 0,046 % | +0,008 % | +0,4 | -0,026 % | -0,8 | +0,4 % | -1,3 % | -0,4 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés | 3979 | +0,058 % | 0,046 % | +0,008 % | +0,4 | -0,026 % | -0,8 | +0,4 % | -1,3 % | -0,4 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, indices | 3979 | +0,058 % | 0,046 % | +0,008 % | +0,4 | -0,026 % | -0,8 | +0,4 % | -1,3 % | -0,4 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, J225 (un des trois meilleurs marchés à la sélection) | 605 | +0,098 % | 0,016 % | +0,110 % | +2,0 | -0,027 % | -0,3 | +5,8 % | -1,3 % | +1,3 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, AU200 (un des trois meilleurs marchés à la sélection) | 579 | +0,117 % | 0,045 % | +0,084 % | +1,9 | -0,007 % | -0,1 | +4,1 % | -0,3 % | +1,4 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), AU200 (un des trois meilleurs marchés à la sélection) | 1569 | +0,082 % | 0,045 % | +0,032 % | +1,0 | -0,022 % | -0,5 | +4,4 % | -2,7 % | +0,5 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source, ventes seules (adaptation retenue) | 1635 | +0,245 % | 0,046 % | +0,210 % | +5,1 | +0,174 % | +3,2 | +4,2 % | +3,2 % | +8,0 | confirmée |
| k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés, ventes seules (adaptation retenue) | 1635 | +0,245 % | 0,046 % | +0,210 % | +5,1 | +0,174 % | +3,2 | +4,2 % | +3,2 % | +8,0 | confirmée |
| k = 0,5, seulement après un NR7 ou un jour intérieur, indices, ventes seules (adaptation retenue) | 1635 | +0,245 % | 0,046 % | +0,210 % | +5,1 | +0,174 % | +3,2 | +4,2 % | +3,2 % | +8,0 | confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source | 3110 | +0,023 % | 0,015 % | -0,015 % | -0,4 | +0,001 % | +0,0 | -2,0 % | +0,1 % | -0,4 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), tous les marchés | 4197 | +0,042 % | 0,021 % | -0,010 % | -0,3 | +0,031 % | +0,5 | -1,3 % | +4,0 % | -0,1 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), matières premières | 735 | +0,124 % | 0,037 % | +0,008 % | +0,1 | +0,184 % | +0,8 | +1,1 % | +22,3 % | +0,4 | positive, sous la barre |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), devises | 352 | +0,043 % | 0,037 % | -0,007 % | -0,2 | -0,015 % | -0,4 | -0,9 % | -1,8 % | -0,6 | perd, mangée par les frais |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), indices | 3110 | +0,023 % | 0,015 % | -0,015 % | -0,4 | +0,001 % | +0,0 | -2,0 % | +0,1 % | -0,4 | ne tient pas |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), marchés de la source | 2682 | +0,017 % | 0,015 % | -0,015 % | -0,4 | -0,057 % | -0,9 | -1,7 % | -6,7 % | -4,0 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), tous les marchés | 3498 | +0,036 % | 0,020 % | -0,011 % | -0,4 | -0,013 % | -0,2 | -1,2 % | -1,4 % | -4,0 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), matières premières | 550 | +0,143 % | 0,035 % | +0,018 % | +0,3 | +0,250 % | +1,0 | +1,8 % | +21,9 % | -0,7 | positive, sous la barre |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), devises | 266 | -0,001 % | 0,037 % | -0,029 % | -1,2 | -0,079 % | -2,2 | -2,8 % | -6,9 % | -2,3 | perd même sans frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), indices | 2682 | +0,017 % | 0,015 % | -0,015 % | -0,4 | -0,057 % | -0,9 | -1,7 % | -6,7 % | -4,0 | perd, mangée par les frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source | 1084 | -0,038 % | 0,015 % | -0,066 % | -1,5 | -0,074 % | -1,1 | -3,1 % | -3,3 % | -2,2 | perd même sans frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés | 1524 | +0,012 % | 0,021 % | -0,026 % | -0,7 | -0,021 % | -0,3 | -1,2 % | -1,0 % | -1,1 | perd, mangée par les frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières | 291 | +0,181 % | 0,036 % | +0,110 % | +1,0 | +0,160 % | +0,6 | +5,4 % | +8,3 % | +0,8 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, devises | 149 | +0,053 % | 0,037 % | +0,016 % | +0,3 | -0,013 % | -0,3 | +0,8 % | -0,7 % | -0,0 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, indices | 1084 | -0,038 % | 0,015 % | -0,066 % | -1,5 | -0,074 % | -1,1 | -3,1 % | -3,3 % | -2,2 | perd même sans frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, GOLD (un des trois meilleurs marchés à la sélection) | 146 | +0,219 % | 0,016 % | +0,220 % | +1,9 | +0,105 % | +0,4 | +11,1 % | +5,2 % | +1,2 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, DE40 (un des trois meilleurs marchés à la sélection) | 139 | +0,050 % | 0,008 % | +0,160 % | +1,5 | -0,235 % | -1,9 | +7,4 % | -12,1 % | +0,2 | ne tient pas |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), GOLD (un des trois meilleurs marchés à la sélection) | 287 | +0,142 % | 0,016 % | +0,085 % | +1,4 | +0,161 % | +1,2 | +9,0 % | +13,1 % | -1,7 | positive, sous la barre |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source | 3355 | +0,022 % | 0,014 % | -0,011 % | -0,3 | -0,004 % | -0,1 | -1,6 % | -0,6 % | -0,1 | perd, mangée par les frais |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), tous les marchés | 4466 | +0,038 % | 0,017 % | -0,004 % | -0,1 | +0,018 % | +0,3 | -0,6 % | +2,4 % | +0,2 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), matières premières | 757 | +0,105 % | 0,032 % | +0,014 % | +0,2 | +0,127 % | +0,5 | +1,8 % | +15,6 % | +0,5 | positive, sous la barre |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), devises | 354 | +0,047 % | 0,016 % | +0,020 % | +0,7 | +0,002 % | +0,0 | +2,5 % | +0,2 % | +0,6 | positive, sous la barre |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), indices | 3355 | +0,022 % | 0,014 % | -0,011 % | -0,3 | -0,004 % | -0,1 | -1,6 % | -0,6 % | -0,1 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), marchés de la source | 2682 | +0,017 % | 0,014 % | -0,013 % | -0,4 | -0,056 % | -0,9 | -1,5 % | -6,5 % | -2,2 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), tous les marchés | 3498 | +0,036 % | 0,017 % | -0,008 % | -0,2 | -0,011 % | -0,2 | -0,8 % | -1,1 % | -1,7 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), matières premières | 550 | +0,143 % | 0,030 % | +0,023 % | +0,3 | +0,253 % | +1,1 | +2,2 % | +22,2 % | +0,6 | positive, sous la barre |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), devises | 266 | -0,002 % | 0,021 % | -0,012 % | -0,5 | -0,064 % | -1,8 | -1,2 % | -5,6 % | -1,3 | perd même sans frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), indices | 2682 | +0,017 % | 0,014 % | -0,013 % | -0,4 | -0,056 % | -0,9 | -1,5 % | -6,5 % | -2,2 | perd, mangée par les frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source | 1100 | -0,034 % | 0,013 % | -0,058 % | -1,3 | -0,072 % | -1,1 | -2,8 % | -3,2 % | -1,7 | perd même sans frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés | 1544 | +0,022 % | 0,017 % | -0,006 % | -0,1 | -0,019 % | -0,3 | -0,3 % | -0,9 % | -0,3 | perd, mangée par les frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières | 294 | +0,217 % | 0,031 % | +0,172 % | +1,4 | +0,157 % | +0,6 | +8,6 % | +8,1 % | +1,3 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, devises | 150 | +0,052 % | 0,015 % | +0,041 % | +0,9 | -0,002 % | -0,0 | +2,1 % | -0,1 % | +0,7 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, indices | 1100 | -0,034 % | 0,013 % | -0,058 % | -1,3 | -0,072 % | -1,1 | -2,8 % | -3,2 % | -1,7 | perd même sans frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, GOLD (un des trois meilleurs marchés à la sélection) | 148 | +0,216 % | 0,013 % | +0,221 % | +2,0 | +0,102 % | +0,4 | +11,4 % | +5,1 % | +1,6 | positive, sous la barre |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), GOLD (un des trois meilleurs marchés à la sélection) | 287 | +0,142 % | 0,013 % | +0,088 % | +1,5 | +0,163 % | +1,3 | +9,4 % | +13,3 % | +1,1 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, DE40 (un des trois meilleurs marchés à la sélection) | 140 | +0,044 % | 0,008 % | +0,159 % | +1,5 | -0,260 % | -2,1 | +7,5 % | -13,2 % | +0,3 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières, achats seuls (adaptation retenue) | 145 | +0,419 % | 0,031 % | +0,426 % | +3,2 | +0,226 % | +0,6 | +11,0 % | +5,5 % | +2,1 | pas confirmée |

### Cassure de volatilité, version WH SelfInvest dans la séance

Source : WH SelfInvest (stratégie gratuite « Volatility Break-out Larry Williams ») (https://www.whselfinvest.de/en-de/trading-platform/free-trading-strategies/tradingsystem/56-volatility-break-out-larry-williams-free). Tests « sur plusieurs années » sur DAX, Dow, Nasdaq, S&P 500, CAC 40 et Bund : « aucun n'est négatif », chiffres dans des images seulement.

Règle codée : niveaux = ouverture du jour plus et moins 0,25 fois l'amplitude de la veille ; achat stop en haut, vente stop en bas, un signal par jour ; objectif et stop à 2 fois la distance de cassure (soit 0,5 fois l'amplitude de la veille : la page dit « 2 fois la taille de la plage de cassure », lue ainsi) ; sinon fermé à la fin de la séance, aucune entrée dans la dernière bougie. La source ferme à 21 h 59 et part de l'ouverture de 14 h 30 ou 15 h 30 pour les marchés américains ; ici la séance au comptant de chaque indice (17 h 30 pour l'Europe). Elle joue en bougies de 5 minutes, ici 30. Or, pétrole et EUR/USD : journée de 18 h (17 h) à New York, notre choix.

Relecture de la source : réglages conformes à la page ; aucun chiffre lisible.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, marchés de la source | 3642 | +0,023 % | 0,008 % | +0,026 % | +2,1 | -0,008 % | -0,4 | +6,4 % | -2,1 % | +1,3 | ne tient pas |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, tous les marchés | 8084 | +0,009 % | 0,016 % | -0,007 % | -0,7 | -0,007 % | -0,4 | -1,8 % | -1,9 % | -0,9 | perd, mangée par les frais |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, matières premières | 1492 | -0,006 % | 0,031 % | -0,045 % | -1,5 | -0,023 % | -0,3 | -11,4 % | -6,0 % | -1,2 | perd même sans frais |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, devises | 740 | +0,002 % | 0,009 % | -0,009 % | -0,7 | -0,005 % | -0,3 | -2,3 % | -1,3 % | -0,8 | perd, mangée par les frais |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, indices | 5852 | +0,014 % | 0,014 % | +0,003 % | +0,2 | -0,004 % | -0,2 | +0,6 % | -0,9 % | -0,1 | ne tient pas |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, DE40 (un des trois meilleurs marchés à la sélection) | 734 | +0,040 % | 0,007 % | +0,049 % | +2,3 | -0,001 % | -0,0 | +12,2 % | -0,1 % | +1,7 | ne tient pas |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, US100 (un des trois meilleurs marchés à la sélection) | 723 | +0,040 % | 0,008 % | +0,044 % | +1,6 | +0,007 % | +0,2 | +10,8 % | +1,8 % | +1,3 | positive, sous la barre |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, US500 (un des trois meilleurs marchés à la sélection) | 728 | +0,022 % | 0,008 % | +0,019 % | +0,8 | +0,006 % | +0,2 | +4,7 % | +1,4 % | +0,7 | positive, sous la barre |

### NR7 et « stretch » de Crabel

Source : Toby Crabel (Day Trading with Short Term Price Patterns and Opening Range Breakout), rejoué par Oxfordstrat (https://oxfordstrat.com/trading-strategies/narrow-range/). Oxfordstrat, 42 contrats à terme, 1980 à février 2013 : note C (chiffres dans des images).

Règle codée : jour de préparation : l'amplitude des N derniers jours est la plus étroite des fenêtres de N jours des 20 derniers jours. Deux réglages fixés : N = 1 sur 7 jours (le NR7 classique) et N = 4 sur 20 jours ; Oxfordstrat balaie N de 2 à 19. Le lendemain : « stretch » = 2 fois la moyenne sur 10 jours du plus petit de (plus haut - ouverture) et (ouverture - plus bas) ; achat stop à l'ouverture + stretch, vente stop à l'ouverture - stretch ; le premier touché fait la position, l'autre niveau devient son stop ; sortie à la clôture du dixième jour, celui de l'entrée compris (Oxfordstrat dit « n-ième jour », n = 10 : compter le jour d'entrée est notre lecture). Les deux niveaux touchés le même jour sur des bougies du jour : une perte, comme chez Oxfordstrat. Son stop de secours à 6 ATR(20) n'est pas codé : l'autre niveau est toujours plus près. Ouverture du jour : minuit UTC sur les bougies du courtier, la bourse sur les autres.

Relecture de la source : Oxfordstrat teste l'amplitude étroite de N jours de Crabel, pas le NR7 lui-même ; chiffres dans des images.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7 : le jour le plus étroit de 7, marchés de la source | 3677 | -0,055 % | 0,034 % | -0,131 % | -1,7 | -0,248 % | -2,3 | -2,7 % | -5,1 % | -2,9 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, tous les marchés | 5790 | +0,153 % | 0,097 % | +0,018 % | +0,2 | -0,129 % | -0,7 | +0,3 % | -2,7 % | -0,8 | ne tient pas |
| NR7 : le jour le plus étroit de 7, matières premières | 985 | -0,081 % | 0,079 % | -0,228 % | -1,3 | -0,294 % | -1,0 | -4,7 % | -6,3 % | -1,7 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, crypto | 666 | +0,583 % | 0,075 % | +0,912 % | +1,6 | -0,754 % | -2,0 | +25,8 % | -21,8 % | +1,0 | ne tient pas |
| NR7 : le jour le plus étroit de 7, devises | 716 | +0,003 % | 0,008 % | -0,108 % | -2,0 | -0,023 % | -0,4 | -2,1 % | -0,5 % | -1,9 | perd, mangée par les frais |
| NR7 : le jour le plus étroit de 7, indices | 1976 | -0,063 % | 0,020 % | -0,092 % | -1,0 | -0,313 % | -2,9 | -1,9 % | -6,2 % | -2,4 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, actions | 1447 | +0,485 % | 0,268 % | -0,012 % | -0,0 | +0,337 % | +0,6 | -0,2 % | +6,5 % | -0,1 | ne tient pas |
| 4 jours les plus étroits de 20, marchés de la source | 2003 | +0,180 % | 0,032 % | +0,032 % | +0,3 | +0,136 % | +1,1 | +0,4 % | +1,5 % | +0,6 | positive, sous la barre |
| 4 jours les plus étroits de 20, tous les marchés | 3133 | +0,243 % | 0,093 % | +0,095 % | +0,7 | -0,016 % | -0,1 | +1,0 % | -0,2 % | -0,0 | ne tient pas |
| 4 jours les plus étroits de 20, matières premières | 517 | +0,459 % | 0,077 % | +0,112 % | +0,4 | +0,655 % | +1,5 | +1,2 % | +6,9 % | +1,1 | positive, sous la barre |
| 4 jours les plus étroits de 20, crypto | 371 | +0,763 % | 0,075 % | +0,699 % | +0,9 | +0,166 % | +0,2 | +11,2 % | +2,7 % | +0,8 | positive, sous la barre |
| 4 jours les plus étroits de 20, devises | 414 | -0,018 % | 0,008 % | -0,107 % | -1,5 | -0,073 % | -0,7 | -1,2 % | -0,9 % | -1,6 | perd même sans frais |
| 4 jours les plus étroits de 20, indices | 1072 | +0,123 % | 0,020 % | +0,045 % | +0,3 | -0,033 % | -0,2 | +0,5 % | -0,4 % | -0,0 | ne tient pas |
| 4 jours les plus étroits de 20, actions | 759 | +0,153 % | 0,262 % | -0,055 % | -0,2 | -0,384 % | -0,8 | -0,4 % | -4,0 % | -1,3 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, RTY (un des trois meilleurs marchés à la sélection) | 143 | +0,372 % | 0,018 % | +0,576 % | +1,7 | -0,235 % | -0,6 | +6,9 % | -3,1 % | +1,3 | ne tient pas |
| NR7 : le jour le plus étroit de 7, ETHUSD (un des trois meilleurs marchés à la sélection) | 325 | +0,932 % | 0,083 % | +1,501 % | +1,6 | -0,908 % | -1,6 | +44,2 % | -25,5 % | +1,3 | ne tient pas |
| 4 jours les plus étroits de 20, OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 133 | +0,438 % | 0,047 % | +0,897 % | +1,5 | -1,120 % | -1,8 | +10,5 % | -11,6 % | +0,5 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7 : le jour le plus étroit de 7, marchés de la source | 4307 | -0,076 % | 0,077 % | -0,178 % | -2,5 | -0,325 % | -4,7 | -3,5 % | -6,9 % | -4,6 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, tous les marchés | 9124 | +0,063 % | 0,239 % | -0,075 % | -0,5 | -0,564 % | -3,8 | -1,3 % | -12,6 % | -2,2 | perd, mangée par les frais |
| NR7 : le jour le plus étroit de 7, matières premières | 846 | -0,348 % | 0,263 % | -0,628 % | -2,9 | -0,817 % | -3,2 | -10,3 % | -17,1 % | -4,2 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, crypto | 2009 | +0,352 % | 0,501 % | +0,467 % | +0,7 | -0,903 % | -2,3 | +5,5 % | -25,4 % | -0,6 | ne tient pas |
| NR7 : le jour le plus étroit de 7, devises | 1710 | +0,009 % | 0,017 % | -0,049 % | -1,0 | -0,135 % | -2,8 | -1,0 % | -2,9 % | -2,3 | perd, mangée par les frais |
| NR7 : le jour le plus étroit de 7, indices | 1751 | -0,027 % | 0,046 % | -0,102 % | -1,1 | -0,242 % | -2,7 | -2,1 % | -5,2 % | -2,4 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, actions | 2808 | +0,069 % | 0,300 % | -0,185 % | -0,7 | -0,547 % | -1,9 | -3,2 % | -10,6 % | -1,4 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, marchés de la source | 2330 | +0,031 % | 0,076 % | -0,079 % | -1,1 | -0,216 % | -2,4 | -0,9 % | -2,4 % | -2,5 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, tous les marchés | 4962 | -0,031 % | 0,241 % | -0,405 % | -1,2 | -0,313 % | -1,7 | -3,8 % | -3,7 % | -1,6 | perd même sans frais |
| 4 jours les plus étroits de 20, matières premières | 439 | -0,072 % | 0,266 % | -0,271 % | -1,1 | -0,708 % | -1,9 | -2,3 % | -7,7 % | -2,3 | perd même sans frais |
| 4 jours les plus étroits de 20, crypto | 1112 | +0,344 % | 0,500 % | +0,040 % | +0,1 | -0,622 % | -1,2 | +0,3 % | -9,5 % | -0,4 | ne tient pas |
| 4 jours les plus étroits de 20, devises | 965 | -0,055 % | 0,017 % | -0,133 % | -2,6 | -0,162 % | -3,1 | -1,6 % | -1,9 % | -3,7 | perd même sans frais |
| 4 jours les plus étroits de 20, indices | 926 | +0,169 % | 0,047 % | +0,061 % | +0,5 | -0,001 % | -0,0 | +0,7 % | -0,0 % | +0,2 | ne tient pas |
| 4 jours les plus étroits de 20, actions | 1520 | -0,399 % | 0,303 % | -1,152 % | -1,2 | -0,110 % | -0,3 | -11,0 % | -1,2 % | -1,2 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, AMZN (un des trois meilleurs marchés à la sélection) | 223 | +0,724 % | 0,110 % | +0,567 % | +1,5 | +0,427 % | +0,7 | +11,0 % | +7,8 % | +1,6 | positive, sous la barre |
| 4 jours les plus étroits de 20, AAPL (un des trois meilleurs marchés à la sélection) | 130 | +0,417 % | 0,091 % | +0,484 % | +1,3 | -0,221 % | -0,4 | +5,3 % | -2,6 % | +0,6 | ne tient pas |
| 4 jours les plus étroits de 20, IT40 (un des trois meilleurs marchés à la sélection) | 121 | +0,652 % | 0,030 % | +0,438 % | +1,3 | +0,739 % | +1,5 | +4,5 % | +7,8 % | +1,9 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7 : le jour le plus étroit de 7, marchés de la source | 898 | +0,014 % | 0,043 % | +0,025 % | +0,2 | -0,394 % | -1,9 | +0,5 % | -8,2 % | -1,4 | ne tient pas |
| NR7 : le jour le plus étroit de 7, tous les marchés | 1560 | -0,089 % | 0,096 % | -0,007 % | -0,0 | -0,801 % | -3,0 | -0,2 % | -17,5 % | -1,6 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, matières premières | 239 | -0,022 % | 0,092 % | +0,329 % | +0,8 | -1,275 % | -2,0 | +6,7 % | -28,8 % | -1,0 | ne tient pas |
| NR7 : le jour le plus étroit de 7, crypto | 165 | -0,788 % | 0,102 % | -0,951 % | -1,7 | -1,166 % | -1,3 | -27,8 % | -34,2 % | -2,2 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, devises | 177 | +0,109 % | 0,052 % | +0,087 % | +0,9 | -0,244 % | -2,7 | +1,8 % | -5,3 % | -0,5 | ne tient pas |
| NR7 : le jour le plus étroit de 7, indices | 482 | -0,002 % | 0,015 % | -0,141 % | -1,1 | +0,030 % | +0,1 | -3,0 % | +0,6 % | -0,9 | ne tient pas |
| NR7 : le jour le plus étroit de 7, actions | 497 | -0,044 % | 0,188 % | +0,261 % | +0,5 | -1,378 % | -1,9 | +5,5 % | -32,4 % | -0,5 | ne tient pas |
| 4 jours les plus étroits de 20, marchés de la source | 483 | +0,007 % | 0,041 % | +0,036 % | +0,2 | -0,412 % | -1,7 | +0,4 % | -4,7 % | -0,9 | ne tient pas |
| 4 jours les plus étroits de 20, tous les marchés | 817 | +0,040 % | 0,088 % | -0,160 % | -0,6 | -0,075 % | -0,2 | -1,8 % | -0,9 % | -0,9 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, matières premières | 125 | +0,035 % | 0,087 % | +0,279 % | +0,5 | -0,905 % | -1,4 | +3,0 % | -11,2 % | -0,5 | ne tient pas |
| 4 jours les plus étroits de 20, crypto | 88 | -0,464 % | 0,097 % | -1,128 % | -1,4 | -0,091 % | -0,1 | -15,0 % | -2,1 % | -1,2 | perd même sans frais |
| 4 jours les plus étroits de 20, devises | 98 | +0,083 % | 0,053 % | +0,030 % | +0,2 | -0,182 % | -1,4 | +0,3 % | -2,4 % | -0,3 | ne tient pas |
| 4 jours les plus étroits de 20, indices | 260 | -0,036 % | 0,015 % | -0,069 % | -0,4 | -0,223 % | -1,1 | -0,8 % | -2,6 % | -0,9 | perd même sans frais |
| 4 jours les plus étroits de 20, actions | 246 | +0,285 % | 0,179 % | -0,252 % | -0,4 | +0,544 % | +0,5 | -2,6 % | +6,6 % | -0,2 | ne tient pas |
| NR7 : le jour le plus étroit de 7, MSTR (un des trois meilleurs marchés à la sélection) | 62 | +1,949 % | 0,291 % | +3,054 % | +1,3 | -1,286 % | -0,6 | +64,9 % | -30,9 % | +1,0 | ne tient pas |
| NR7 : le jour le plus étroit de 7, GBPUSD (un des trois meilleurs marchés à la sélection) | 61 | +0,210 % | 0,073 % | +0,124 % | +1,0 | -0,120 % | -0,6 | +2,8 % | -2,5 % | +0,3 | ne tient pas |
| NR7 : le jour le plus étroit de 7, EU50 (un des trois meilleurs marchés à la sélection) | 58 | +0,182 % | 0,035 % | +0,323 % | +1,0 | -0,481 % | -1,2 | +6,8 % | -10,8 % | +0,3 | ne tient pas |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7 : le jour le plus étroit de 7, marchés de la source | 900 | +0,024 % | 0,032 % | +0,044 % | +0,3 | -0,369 % | -1,8 | +0,9 % | -7,7 % | -1,1 | ne tient pas |
| NR7 : le jour le plus étroit de 7, tous les marchés | 1569 | -0,043 % | 0,085 % | +0,069 % | +0,3 | -0,789 % | -3,0 | +1,5 % | -17,3 % | -1,3 | ne tient pas |
| NR7 : le jour le plus étroit de 7, matières premières | 240 | -0,001 % | 0,083 % | +0,334 % | +0,8 | -1,182 % | -1,9 | +6,8 % | -27,0 % | -0,8 | ne tient pas |
| NR7 : le jour le plus étroit de 7, crypto | 165 | -0,802 % | 0,101 % | -0,938 % | -1,7 | -1,237 % | -1,4 | -27,2 % | -36,7 % | -2,3 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, devises | 181 | +0,112 % | 0,013 % | +0,127 % | +1,4 | -0,203 % | -2,2 | +2,7 % | -4,4 % | +0,1 | ne tient pas |
| NR7 : le jour le plus étroit de 7, indices | 479 | +0,004 % | 0,014 % | -0,126 % | -1,0 | +0,017 % | +0,1 | -2,7 % | +0,3 % | -0,9 | ne tient pas |
| NR7 : le jour le plus étroit de 7, actions | 504 | +0,086 % | 0,173 % | +0,452 % | +0,8 | -1,366 % | -1,8 | +9,8 % | -31,9 % | -0,3 | ne tient pas |
| 4 jours les plus étroits de 20, marchés de la source | 487 | +0,034 % | 0,030 % | +0,077 % | +0,4 | -0,375 % | -1,8 | +0,9 % | -4,4 % | -0,6 | ne tient pas |
| 4 jours les plus étroits de 20, tous les marchés | 824 | +0,113 % | 0,077 % | -0,008 % | -0,0 | -0,122 % | -0,3 | -0,1 % | -1,5 % | -0,5 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, matières premières | 126 | +0,070 % | 0,078 % | +0,312 % | +0,5 | -0,857 % | -1,3 | +3,4 % | -10,6 % | -0,3 | ne tient pas |
| 4 jours les plus étroits de 20, crypto | 88 | -0,204 % | 0,097 % | -0,689 % | -0,7 | -0,094 % | -0,1 | -9,2 % | -2,2 % | -0,8 | perd même sans frais |
| 4 jours les plus étroits de 20, devises | 100 | +0,131 % | 0,011 % | +0,095 % | +0,6 | -0,041 % | -0,3 | +1,1 % | -0,6 % | +0,4 | ne tient pas |
| 4 jours les plus étroits de 20, indices | 261 | -0,021 % | 0,013 % | -0,036 % | -0,2 | -0,240 % | -1,1 | -0,4 % | -2,9 % | -0,7 | perd même sans frais |
| 4 jours les plus étroits de 20, actions | 249 | +0,379 % | 0,161 % | +0,034 % | +0,0 | +0,339 % | +0,3 | +0,4 % | +4,1 % | -0,0 | positive, sous la barre |
| NR7 : le jour le plus étroit de 7, GBPUSD (un des trois meilleurs marchés à la sélection) | 63 | +0,229 % | 0,018 % | +0,201 % | +1,7 | -0,059 % | -0,3 | +4,7 % | -1,2 % | +1,1 | ne tient pas |
| NR7 : le jour le plus étroit de 7, NVDA (un des trois meilleurs marchés à la sélection) | 60 | +0,786 % | 0,078 % | +0,989 % | +1,0 | -0,232 % | -0,2 | +21,4 % | -5,0 % | +0,2 | ne tient pas |
| NR7 : le jour le plus étroit de 7, EU50 (un des trois meilleurs marchés à la sélection) | 58 | +0,183 % | 0,035 % | +0,318 % | +0,9 | -0,481 % | -1,2 | +6,6 % | -10,8 % | +0,2 | ne tient pas |

### NR7 acheté à la clôture

Source : Quantified Strategies (https://quantifiedstrategies.substack.com/p/nr7-trading-strategy-the-narrow-range-b35). Règle donnée pour le SPY depuis 1993, sans aucun chiffre dans le texte ; sur le GLD (règles payantes) : 445 trades, +0,3 % par trade.

Règle codée : l'amplitude du jour est la plus étroite des 7 derniers jours : achat à la clôture ; vente à la première clôture au-dessus du plus haut de la veille. Achat seul, sans stop. Les autres indices sont des extensions.

Relecture de la source : règle lue sur la page ; aucun chiffre pour le SPY.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7, vente au-dessus du plus haut de la veille, marchés de la source | 370 | +0,155 % | 0,008 % | +0,064 % | +0,7 | -0,005 % | -0,0 | +2,1 % | -0,1 % | -1,3 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, tous les marchés | 2912 | +0,202 % | 0,020 % | +0,113 % | +1,6 | -0,014 % | -0,2 | +3,5 % | -0,4 % | -1,1 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, indices | 2912 | +0,202 % | 0,020 % | +0,113 % | +1,6 | -0,014 % | -0,2 | +3,5 % | -0,4 % | -1,1 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, FR40 (un des trois meilleurs marchés à la sélection) | 367 | +0,283 % | 0,016 % | +0,218 % | +2,2 | +0,039 % | +0,3 | +6,8 % | +1,1 % | +0,8 | positive, sous la barre |
| NR7, vente au-dessus du plus haut de la veille, RTY (un des trois meilleurs marchés à la sélection) | 346 | +0,262 % | 0,018 % | +0,203 % | +1,6 | -0,050 % | -0,2 | +6,2 % | -1,3 % | -0,1 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, US100 (un des trois meilleurs marchés à la sélection) | 376 | +0,234 % | 0,006 % | +0,192 % | +1,5 | -0,054 % | -0,3 | +6,4 % | -1,5 % | -1,0 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7, vente au-dessus du plus haut de la veille, tous les marchés | 2468 | +0,138 % | 0,045 % | -0,082 % | -1,0 | +0,117 % | +1,6 | -2,4 % | +3,5 % | -1,9 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, indices | 2468 | +0,138 % | 0,045 % | -0,082 % | -1,0 | +0,117 % | +1,6 | -2,4 % | +3,5 % | -1,9 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, NL25 (un des trois meilleurs marchés à la sélection) | 360 | +0,202 % | 0,009 % | +0,085 % | +0,6 | +0,089 % | +0,8 | +2,7 % | +2,5 % | -0,4 | positive, sous la barre |
| NR7, vente au-dessus du plus haut de la veille, J225 (un des trois meilleurs marchés à la sélection) | 380 | +0,266 % | 0,016 % | +0,026 % | +0,2 | +0,418 % | +3,2 | +0,9 % | +12,6 % | -0,0 | positive, sous la barre |
| NR7, vente au-dessus du plus haut de la veille, IT40 (un des trois meilleurs marchés à la sélection) | 362 | +0,171 % | 0,030 % | +0,025 % | +0,2 | +0,067 % | +0,5 | +0,7 % | +2,1 % | -0,8 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7, vente au-dessus du plus haut de la veille, marchés de la source | 95 | +0,168 % | 0,009 % | +0,122 % | +1,0 | -0,097 % | -0,4 | +4,4 % | -2,7 % | -1,0 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, tous les marchés | 702 | +0,128 % | 0,016 % | +0,040 % | +0,4 | -0,056 % | -0,3 | +1,3 % | -1,6 % | -1,7 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, indices | 702 | +0,128 % | 0,016 % | +0,040 % | +0,4 | -0,056 % | -0,3 | +1,3 % | -1,6 % | -1,7 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, DE40 (un des trois meilleurs marchés à la sélection) | 88 | +0,270 % | 0,008 % | +0,308 % | +2,4 | -0,152 % | -0,4 | +9,7 % | -4,7 % | -0,0 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, US500 (un des trois meilleurs marchés à la sélection) | 95 | +0,168 % | 0,009 % | +0,122 % | +1,0 | -0,097 % | -0,4 | +4,4 % | -2,7 % | -1,0 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, US30 (un des trois meilleurs marchés à la sélection) | 86 | +0,251 % | 0,006 % | +0,127 % | +0,8 | +0,227 % | +1,1 | +4,0 % | +6,6 % | +0,2 | positive, sous la barre |

### NR7 de Bulkowski : sortie de la figure de 7 jours

Source : Thomas Bulkowski (ThePatternSite) (https://thepatternsite.com/nr7.html). 1 201 actions, 1990-2013, 29 021 trades de 10 000 dollars : sortie par le haut en marché haussier +78,79 dollars nets, 57 % de gagnants ; les trois autres cas perdent. Avec objectif à deux hauteurs : l'action moyenne fait mieux que la figure en tendance haussière (138 dollars contre 116).

Règle codée : figure = les 7 jours qui finissent par un NR7 (amplitude plus étroite que celle des six jours d'avant) ; haut et bas de la figure = plus haut et plus bas de ces 7 jours, hauteur = l'écart entre les deux. Première clôture au-dessus du haut : achat à l'ouverture suivante, objectif au haut plus deux hauteurs, stop au bas de la figure. Miroir à la vente sous le bas. La figure vaut jusqu'à sa première sortie ou jusqu'au NR7 suivant. La relecture parlait du haut de la bougie NR7 : la page dit bien les 7 jours. La source mesure l'entrée à l'ouverture jusqu'au sommet suivant, connu après coup ; l'objectif et le stop viennent de ses tableaux 4 à 6, dont la seconde ligne reprend l'entrée : ordre stop au-dessus du haut de la figure tant qu'aucun cours n'en est sorti, achats seuls. Pas d'entrée si la journée ouvre déjà au-delà de l'objectif. Le centime de marge est ignoré. Les indices sont une extension.

Relecture de la source : seule source avec des règles NR7 exactes et des chiffres lisibles ; résultats médiocres hors d'un cas sur quatre.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| clôture hors de la figure, entrée à l'ouverture suivante, marchés de la source | 390 | +0,275 % | 0,284 % | +0,113 % | +0,1 | -1,849 % | -0,7 | +0,4 % | -8,4 % | -1,0 | ne tient pas |
| clôture hors de la figure, entrée à l'ouverture suivante, tous les marchés | 838 | +0,431 % | 0,143 % | -0,313 % | -0,4 | -1,200 % | -0,8 | -1,4 % | -5,4 % | -2,5 | perd, mangée par les frais |
| clôture hors de la figure, entrée à l'ouverture suivante, indices | 448 | +0,567 % | 0,020 % | -0,660 % | -0,9 | -0,561 % | -0,6 | -3,2 % | -2,6 % | -3,2 | perd, mangée par les frais |
| clôture hors de la figure, entrée à l'ouverture suivante, actions | 390 | +0,275 % | 0,284 % | +0,113 % | +0,1 | -1,849 % | -0,7 | +0,4 % | -8,4 % | -1,0 | ne tient pas |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), marchés de la source | 418 | +4,663 % | 0,295 % | +2,019 % | +1,2 | +5,939 % | +2,0 | +8,5 % | +28,5 % | -2,1 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), tous les marchés | 765 | +3,353 % | 0,170 % | +0,839 % | +0,7 | +4,135 % | +1,7 | +3,5 % | +16,1 % | -2,6 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), indices | 347 | +1,775 % | 0,020 % | -0,410 % | -0,4 | +1,232 % | +1,0 | -1,6 % | +3,7 % | -2,6 | ne tient pas |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), actions | 418 | +4,663 % | 0,295 % | +2,019 % | +1,2 | +5,939 % | +2,0 | +8,5 % | +28,5 % | -2,1 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), NVDA (un des trois meilleurs marchés à la sélection) | 51 | +9,509 % | 0,095 % | +5,769 % | +2,1 | +28,551 % | +8,1 | +33,9 % | +151,1 % | -1,1 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), AMD (un des trois meilleurs marchés à la sélection) | 75 | +5,061 % | 0,095 % | +4,742 % | +1,6 | +3,223 % | +0,7 | +29,4 % | +21,9 % | -0,7 | positive, sous la barre |
| clôture hors de la figure, entrée à l'ouverture suivante, TSLA (un des trois meilleurs marchés à la sélection) | 67 | +0,066 % | 0,052 % | +4,548 % | +1,3 | -10,728 % | -2,2 | +25,9 % | -62,1 % | +0,1 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| clôture hors de la figure, entrée à l'ouverture suivante, marchés de la source | 705 | +0,628 % | 0,209 % | -0,460 % | -0,4 | +0,307 % | +0,2 | -2,2 % | +1,3 % | -1,3 | ne tient pas |
| clôture hors de la figure, entrée à l'ouverture suivante, tous les marchés | 1114 | +0,334 % | 0,149 % | -0,872 % | -1,1 | +0,055 % | +0,1 | -4,3 % | +0,2 % | -2,5 | ne tient pas |
| clôture hors de la figure, entrée à l'ouverture suivante, indices | 409 | -0,173 % | 0,046 % | -1,556 % | -2,5 | -0,421 % | -0,4 | -8,3 % | -1,8 % | -4,2 | perd même sans frais |
| clôture hors de la figure, entrée à l'ouverture suivante, actions | 705 | +0,628 % | 0,209 % | -0,460 % | -0,4 | +0,307 % | +0,2 | -2,2 % | +1,3 % | -1,3 | ne tient pas |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), marchés de la source | 667 | +3,354 % | 0,317 % | +1,270 % | +1,0 | +3,215 % | +1,9 | +5,5 % | +14,2 % | -3,3 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), tous les marchés | 979 | +2,642 % | 0,232 % | +0,474 % | +0,4 | +2,429 % | +1,4 | +2,0 % | +9,9 % | -3,3 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), indices | 312 | +1,121 % | 0,050 % | -1,158 % | -1,2 | +0,595 % | +0,4 | -4,5 % | +2,1 % | -3,1 | ne tient pas |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), actions | 667 | +3,354 % | 0,317 % | +1,270 % | +1,0 | +3,215 % | +1,9 | +5,5 % | +14,2 % | -3,3 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), NFLX (un des trois meilleurs marchés à la sélection) | 55 | +4,022 % | 0,262 % | +4,114 % | +1,6 | -0,200 % | -0,1 | +18,7 % | -1,1 % | -0,9 | ne tient pas |
| clôture hors de la figure, entrée à l'ouverture suivante, MSFT (un des trois meilleurs marchés à la sélection) | 60 | +2,794 % | 0,105 % | +1,620 % | +1,2 | +2,831 % | +1,0 | +9,4 % | +13,2 % | +0,7 | positive, sous la barre |
| clôture hors de la figure, entrée à l'ouverture suivante, AMZN (un des trois meilleurs marchés à la sélection) | 54 | +4,210 % | 0,113 % | +2,507 % | +1,1 | +6,064 % | +1,5 | +13,8 % | +23,7 % | +0,8 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| clôture hors de la figure, entrée à l'ouverture suivante, marchés de la source | 136 | -3,698 % | 0,199 % | -3,837 % | -1,7 | -5,530 % | -2,3 | -22,9 % | -34,2 % | -2,7 | trop peu de trades |
| clôture hors de la figure, entrée à l'ouverture suivante, tous les marchés | 251 | -1,433 % | 0,115 % | -1,552 % | -1,1 | -3,793 % | -2,4 | -8,6 % | -21,3 % | -3,0 | trop peu de trades |
| clôture hors de la figure, entrée à l'ouverture suivante, indices | 115 | +1,245 % | 0,014 % | +1,110 % | +1,1 | -1,670 % | -0,9 | +5,7 % | -8,7 % | -1,5 | trop peu de trades |
| clôture hors de la figure, entrée à l'ouverture suivante, actions | 136 | -3,698 % | 0,199 % | -3,837 % | -1,7 | -5,530 % | -2,3 | -22,9 % | -34,2 % | -2,7 | trop peu de trades |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), marchés de la source | 117 | +2,250 % | 0,181 % | +1,361 % | +0,5 | +0,745 % | +0,2 | +7,7 % | +3,5 % | -1,8 | trop peu de trades |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), tous les marchés | 199 | +2,276 % | 0,112 % | +1,402 % | +0,8 | -0,177 % | -0,1 | +6,7 % | -0,7 % | -2,1 | trop peu de trades |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), indices | 82 | +2,315 % | 0,015 % | +1,461 % | +1,0 | -1,475 % | -0,7 | +5,9 % | -4,9 % | -2,4 | trop peu de trades |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), actions | 117 | +2,250 % | 0,181 % | +1,361 % | +0,5 | +0,745 % | +0,2 | +7,7 % | +3,5 % | -1,8 | trop peu de trades |

### Écart d'ouverture comblé sur les indices

Source : Dicton de particuliers ; test de MyPivots (contrat S&P 500, 2002-2004) ; statistiques de TradingStats réunies par le blog Thor (24 novembre 2026) (https://mypivots.com/gapfill). MyPivots, 2002-2004, 514 trades sans stop : 77 % de gagnants, +0,57 point net par trade, la plus grosse perte 24,5 points. TradingStats, Nasdaq 2015-2025 : 60,3 % des écarts comblés à la clôture ; 77,8 % sous 0,3 ATR (une marche au hasard donne 81,3 %) ; 70,4 % quand l'ouverture est dans l'amplitude de la veille. Thor (https://thortradecopier.com/blog/do-gaps-always-fill) : « un taux de comblement n'est pas un avantage ».

Règle codée : écart = ouverture de la séance moins clôture de la séance de la veille. A (MyPivots, la seule règle testée par une source) : chaque écart est pris à contre-pied à l'ouverture (vente d'un écart à la hausse, achat d'un écart à la baisse), objectif à la clôture de la veille, sinon sortie à la clôture de la séance, sans stop. B : objectif à la moitié de l'écart. C, deux cases des statistiques (un codage du compilateur, pas une règle de source) : écart de moins de 0,3 fois l'ATR(14) des séances (durée supposée, la source ne la donne pas) ; ouverture dans l'amplitude de la veille. Jouée sur les bougies de séance seulement : sans stop, l'objectif est touché ou non dans la journée et les bougies de 30 minutes donneraient les mêmes trades ; les bougies de minuit à minuit n'ont pas d'écart d'ouverture. Le taux de comblement d'une marche au hasard n'est pas calculé ici.

Relecture de la source : chaque statistique est conforme ; les sources publient des fréquences, pas une espérance ; le seul test est celui de MyPivots, sur deux ans.

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A : tout écart, objectif à la clôture de la veille, marchés de la source | 1511 | +0,003 % | 0,008 % | +0,009 % | +0,3 | -0,036 % | -0,8 | +2,3 % | -9,3 % | +0,3 | ne tient pas |
| A : tout écart, objectif à la clôture de la veille, tous les marchés | 4526 | +0,015 % | 0,014 % | +0,008 % | +0,5 | -0,014 % | -0,6 | +2,1 % | -3,5 % | +0,6 | ne tient pas |
| A : tout écart, objectif à la clôture de la veille, indices | 4526 | +0,015 % | 0,014 % | +0,008 % | +0,5 | -0,014 % | -0,6 | +2,1 % | -3,5 % | +0,6 | ne tient pas |
| B : objectif à la moitié de l'écart, marchés de la source | 1511 | -0,008 % | 0,008 % | -0,009 % | -0,4 | -0,032 % | -0,9 | -2,3 % | -8,3 % | -0,3 | perd même sans frais |
| B : objectif à la moitié de l'écart, tous les marchés | 4526 | +0,007 % | 0,014 % | -0,003 % | -0,2 | -0,016 % | -0,8 | -0,7 % | -4,0 % | +0,0 | perd, mangée par les frais |
| B : objectif à la moitié de l'écart, indices | 4526 | +0,007 % | 0,014 % | -0,003 % | -0,2 | -0,016 % | -0,8 | -0,7 % | -4,0 % | +0,0 | perd, mangée par les frais |
| C : écart de moins de 0,3 ATR(14), marchés de la source | 792 | -0,012 % | 0,009 % | -0,010 % | -0,5 | -0,047 % | -1,3 | -1,5 % | -5,9 % | -0,6 | perd même sans frais |
| C : écart de moins de 0,3 ATR(14), tous les marchés | 2458 | -0,005 % | 0,014 % | -0,021 % | -1,7 | -0,013 % | -0,8 | -3,1 % | -1,8 % | -1,3 | perd même sans frais |
| C : écart de moins de 0,3 ATR(14), indices | 2458 | -0,005 % | 0,014 % | -0,021 % | -1,7 | -0,013 % | -0,8 | -3,1 % | -1,8 % | -1,3 | perd même sans frais |
| C : ouverture dans l'amplitude de la veille, marchés de la source | 873 | -0,021 % | 0,008 % | -0,017 % | -0,6 | -0,057 % | -1,2 | -2,6 % | -8,2 % | -0,9 | perd même sans frais |
| C : ouverture dans l'amplitude de la veille, tous les marchés | 2668 | -0,012 % | 0,013 % | -0,022 % | -1,5 | -0,034 % | -1,5 | -3,3 % | -5,2 % | -1,8 | perd même sans frais |
| C : ouverture dans l'amplitude de la veille, indices | 2668 | -0,012 % | 0,013 % | -0,022 % | -1,5 | -0,034 % | -1,5 | -3,3 % | -5,2 % | -1,8 | perd même sans frais |
| A : tout écart, objectif à la clôture de la veille, RTY (un des trois meilleurs marchés à la sélection) | 756 | +0,061 % | 0,023 % | +0,057 % | +1,8 | -0,001 % | -0,0 | +14,8 % | -0,3 % | +1,7 | ne tient pas |
| B : objectif à la moitié de l'écart, RTY (un des trois meilleurs marchés à la sélection) | 756 | +0,056 % | 0,023 % | +0,037 % | +1,5 | +0,025 % | +0,8 | +9,5 % | +6,5 % | +1,9 | positive, sous la barre |
| C : écart de moins de 0,3 ATR(14), US500 (un des trois meilleurs marchés à la sélection) | 400 | -0,001 % | 0,008 % | +0,016 % | +0,8 | -0,068 % | -1,5 | +2,3 % | -8,9 % | -0,0 | ne tient pas |

### TTM Squeeze de John Carter

Source : John Carter (Mastering the Trade), décrit par StockCharts ChartSchool et TrendSpider (https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/ttm-squeeze). Aucun chiffre : « une des façons les plus fiables » de prendre une cassure tôt.

Règle codée : compression tant que les bandes de Bollinger (20 bougies, 2 écarts-types) sont à l'intérieur des canaux de Keltner (moyenne de 20 bougies, exponentielle par convention, la page ne le dit pas ; 1,5 fois l'ATR(20)). Signal : première bougie hors compression après au moins une bougie de compression. Élan = droite de régression sur 20 bougies de (clôture moins la moyenne du milieu du canal de Donchian 20 et de la moyenne 20). Achat à la clôture si l'élan est positif et monte, vente s'il est négatif et baisse. Sortie de Carter : deux bougies de suite où l'élan recule. Stop (TrendSpider, celui de Carter n'est pas donné) : le plus bas de la compression pour un achat, son plus haut pour une vente. Les filtres facultatifs de TrendSpider n'ont pas de réglage et sont laissés de côté.

Relecture de la source : description conforme sur les deux pages ; le livre de Carter n'a pas été ouvert ; aucune statistique.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de Carter d'après StockCharts, marchés de la source | 1247 | +0,274 % | 0,099 % | +0,039 % | +0,1 | -0,032 % | -0,1 | +0,2 % | -0,2 % | -0,8 | ne tient pas |
| réglages de Carter d'après StockCharts, tous les marchés | 1247 | +0,274 % | 0,099 % | +0,039 % | +0,1 | -0,032 % | -0,1 | +0,2 % | -0,2 % | -0,8 | ne tient pas |
| réglages de Carter d'après StockCharts, matières premières | 212 | +0,527 % | 0,076 % | +0,584 % | +1,0 | -0,246 % | -0,3 | +2,6 % | -1,2 % | +0,5 | ne tient pas |
| réglages de Carter d'après StockCharts, crypto | 158 | +2,046 % | 0,076 % | +1,884 % | +1,2 | +1,321 % | +0,9 | +12,2 % | +10,2 % | +1,3 | positive, sous la barre |
| réglages de Carter d'après StockCharts, devises | 178 | -0,005 % | 0,008 % | -0,042 % | -0,4 | -0,326 % | -1,9 | -0,2 % | -1,4 % | -1,5 | perd même sans frais |
| réglages de Carter d'après StockCharts, indices | 413 | -0,249 % | 0,022 % | -0,452 % | -1,7 | -0,380 % | -2,0 | -1,8 % | -2,0 % | -2,9 | perd même sans frais |
| réglages de Carter d'après StockCharts, actions | 286 | +0,035 % | 0,299 % | -0,732 % | -1,0 | +0,020 % | +0,0 | -1,9 % | +0,1 % | -1,4 | ne tient pas |
| réglages de Carter d'après StockCharts, BTCUSD (un des trois meilleurs marchés à la sélection) | 79 | +2,773 % | 0,069 % | +3,187 % | +1,7 | +0,786 % | +0,4 | +22,2 % | +5,4 % | +1,6 | positive, sous la barre |
| réglages de Carter d'après StockCharts, NATURALGAS (un des trois meilleurs marchés à la sélection) | 52 | +1,451 % | 0,161 % | +2,391 % | +1,4 | -0,869 % | -0,5 | +10,0 % | -5,1 % | +0,9 | ne tient pas |
| réglages de Carter d'après StockCharts, US30 (un des trois meilleurs marchés à la sélection) | 60 | +0,298 % | 0,004 % | +0,344 % | +0,9 | -0,204 % | -0,6 | +1,5 % | -1,4 % | -0,1 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de Carter d'après StockCharts, marchés de la source | 2129 | +1,012 % | 0,266 % | +1,261 % | +1,6 | -0,388 % | -0,9 | +4,9 % | -2,1 % | +0,9 | ne tient pas |
| réglages de Carter d'après StockCharts, tous les marchés | 2129 | +1,012 % | 0,266 % | +1,261 % | +1,6 | -0,388 % | -0,9 | +4,9 % | -2,1 % | +0,9 | ne tient pas |
| réglages de Carter d'après StockCharts, matières premières | 243 | -0,373 % | 0,286 % | -0,892 % | -2,3 | -0,649 % | -1,1 | -4,5 % | -3,7 % | -2,8 | perd même sans frais |
| réglages de Carter d'après StockCharts, crypto | 558 | +4,125 % | 0,511 % | +7,420 % | +1,9 | -0,089 % | -0,1 | +25,0 % | -0,7 % | +1,6 | ne tient pas |
| réglages de Carter d'après StockCharts, devises | 436 | -0,037 % | 0,017 % | -0,097 % | -1,0 | -0,291 % | -2,8 | -0,5 % | -1,5 % | -2,3 | perd même sans frais |
| réglages de Carter d'après StockCharts, indices | 332 | -0,118 % | 0,048 % | -0,205 % | -1,0 | -0,477 % | -2,4 | -0,8 % | -2,3 % | -2,7 | perd même sans frais |
| réglages de Carter d'après StockCharts, actions | 560 | -0,004 % | 0,336 % | -0,355 % | -0,7 | -0,707 % | -0,8 | -1,2 % | -3,1 % | -1,4 | perd même sans frais |
| réglages de Carter d'après StockCharts, XRPUSD (un des trois meilleurs marchés à la sélection) | 93 | +14,890 % | 0,541 % | +26,251 % | +2,0 | -0,689 % | -0,4 | +187,7 % | -7,6 % | +1,9 | ne tient pas |
| réglages de Carter d'après StockCharts, RIOT (un des trois meilleurs marchés à la sélection) | 52 | -0,670 % | 1,176 % | +1,012 % | +0,4 | -7,572 % | -3,0 | +4,8 % | -36,7 % | -0,9 | ne tient pas |
| réglages de Carter d'après StockCharts, LTCUSD (un des trois meilleurs marchés à la sélection) | 98 | +1,163 % | 0,504 % | +1,175 % | +0,3 | -1,131 % | -0,7 | +10,1 % | -10,5 % | -0,5 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de Carter d'après StockCharts, marchés de la source | 288 | -0,185 % | 0,079 % | -0,633 % | -1,3 | -0,068 % | -0,1 | -2,4 % | -0,3 % | -1,6 | perd même sans frais |
| réglages de Carter d'après StockCharts, tous les marchés | 288 | -0,185 % | 0,079 % | -0,633 % | -1,3 | -0,068 % | -0,1 | -2,4 % | -0,3 % | -1,6 | perd même sans frais |
| réglages de Carter d'après StockCharts, matières premières | 55 | +0,340 % | 0,092 % | -0,899 % | -0,9 | +2,144 % | +1,0 | -4,7 % | +12,2 % | -0,5 | trop peu de trades |
| réglages de Carter d'après StockCharts, crypto | 39 | +0,716 % | 0,091 % | -0,024 % | -0,0 | +1,354 % | +0,5 | -0,2 % | +10,7 % | +0,6 | trop peu de trades |
| réglages de Carter d'après StockCharts, devises | 33 | -0,402 % | 0,052 % | -0,718 % | -3,3 | -0,285 % | -1,4 | -3,0 % | -1,3 % | -3,7 | trop peu de trades |
| réglages de Carter d'après StockCharts, indices | 93 | -0,357 % | 0,015 % | -0,256 % | -0,7 | -0,816 % | -3,3 | -0,9 % | -4,9 % | -2,4 | trop peu de trades |
| réglages de Carter d'après StockCharts, actions | 68 | -0,787 % | 0,163 % | -1,217 % | -0,6 | -0,935 % | -0,4 | -3,4 % | -4,3 % | -1,2 | trop peu de trades |

### TTM Squeeze en bougies de 30 minutes

Source : John Carter (Mastering the Trade), décrit par StockCharts ChartSchool et TrendSpider (https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/ttm-squeeze). Aucun chiffre.

Règle codée : la même règle que sur les bougies du jour, en bougies de 30 minutes. Pour un indice, les bougies de la séance se suivent d'un jour à l'autre sans la nuit, et une position n'est pas fermée en fin de séance : les sources n'en parlent pas.

Relecture de la source : description conforme sur les deux pages ; aucune statistique.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de Carter d'après StockCharts, marchés de la source | 4133 | +0,012 % | 0,011 % | -0,007 % | -0,7 | +0,009 % | +0,6 | -0,9 % | +1,1 % | -0,5 | ne tient pas |
| réglages de Carter d'après StockCharts, tous les marchés | 4133 | +0,012 % | 0,011 % | -0,007 % | -0,7 | +0,009 % | +0,6 | -0,9 % | +1,1 % | -0,5 | ne tient pas |
| réglages de Carter d'après StockCharts, matières premières | 699 | +0,013 % | 0,012 % | -0,022 % | -1,2 | +0,044 % | +0,8 | -5,3 % | +10,2 % | -0,2 | ne tient pas |
| réglages de Carter d'après StockCharts, devises | 2304 | +0,002 % | 0,009 % | -0,009 % | -1,6 | -0,008 % | -1,2 | -2,3 % | -2,1 % | -2,1 | perd, mangée par les frais |
| réglages de Carter d'après StockCharts, indices | 1130 | +0,031 % | 0,014 % | +0,004 % | +0,1 | +0,025 % | +0,5 | +0,2 % | +1,1 % | +0,2 | positive, sous la barre |
| réglages de Carter d'après StockCharts, FR40 (un des trois meilleurs marchés à la sélection) | 159 | +0,073 % | 0,011 % | +0,035 % | +0,6 | +0,092 % | +1,2 | +1,8 % | +5,7 % | +1,1 | positive, sous la barre |
| réglages de Carter d'après StockCharts, US100 (un des trois meilleurs marchés à la sélection) | 130 | +0,096 % | 0,008 % | +0,041 % | +0,4 | +0,189 % | +0,8 | +2,1 % | +7,1 % | +0,8 | positive, sous la barre |
| réglages de Carter d'après StockCharts, US30 (un des trois meilleurs marchés à la sélection) | 123 | -0,017 % | 0,005 % | +0,026 % | +0,4 | -0,146 % | -1,6 | +1,1 % | -7,1 % | -0,7 | ne tient pas |

### Turtle Soup : la fausse cassure du plus bas de 20 jours

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995) (https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf). Le livre ne donne aucune statistique.

Règle codée : le plus bas des 20 journées précédentes date d'au moins 4 séances. Aujourd'hui, une fois le cours passé sous ce plus bas, achat stop 5 ticks au-dessus (le livre dit 5 à 10), valable la journée et consommé à sa première touche, même si le trade est refusé parce que le stop est à moins de trois écarts achat-vente ; stop un tick sous le plus bas du jour connu à ce moment. Miroir à la vente sur le plus haut de 20 jours. Un tick est compté 0,01 % du cours (notre conversion). Le livre suit la position avec un stop remonté à la main, sans chiffre : à la place, sortie à la clôture du 4e jour, celui de l'entrée compris, puis du 2e et du 6e (la fenêtre de 2 à 6 bougies que le livre donne pour la version Plus One ; 4 est le milieu, notre choix). La seconde entrée permise après un stop le premier ou le deuxième jour n'est pas codée. L'ordre dépend de ce que le cours a fait dans la journée : la règle ne se joue pas sur des bougies du jour. Deux limites des bougies de 30 minutes, qui noircissent le résultat : l'ordre n'existe qu'à partir de la bougie qui suit la chute, si bien qu'un retour dans la même demi-heure est servi plus tard et plus haut, à l'ouverture de la suivante (39 % des entrées sur nos cours) ; et quand la demi-heure d'entrée marque aussi un nouveau plus bas, on ne sait pas lequel est venu d'abord et le moteur compte un stop (32 % des trades). La règle est donc aussi jouée sur les cours à la minute, en bougies de 5 minutes ; un indice ou une action y cote aussi la nuit, et sa journée va alors de 18 h à 18 h, heure de New York, comme celle des autres marchés.

Relecture de la source : règles conformes au livre sur chaque réglage ; aucun test indépendant de cette version.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie à la clôture du 4e jour, marchés de la source | 740 | -0,102 % | 0,060 % | -0,227 % | -1,6 | -0,081 % | -0,5 | -2,4 % | -1,0 % | -1,4 | perd même sans frais |
| sortie à la clôture du 4e jour, tous les marchés | 833 | -0,089 % | 0,064 % | -0,203 % | -1,5 | -0,104 % | -0,7 | -2,2 % | -1,4 % | -1,4 | perd même sans frais |
| sortie à la clôture du 4e jour, matières premières | 108 | -0,051 % | 0,068 % | +0,073 % | +0,3 | -0,485 % | -0,9 | +0,7 % | -5,5 % | -0,3 | ne tient pas |
| sortie à la clôture du 4e jour, crypto | 93 | +0,016 % | 0,091 % | -0,006 % | -0,0 | -0,274 % | -0,9 | -0,1 % | -5,4 % | -0,4 | perd, mangée par les frais |
| sortie à la clôture du 4e jour, devises | 95 | -0,100 % | 0,010 % | -0,150 % | -4,2 | -0,027 % | -0,4 | -1,9 % | -0,2 % | -3,6 | perd même sans frais |
| sortie à la clôture du 4e jour, indices | 292 | -0,109 % | 0,012 % | -0,212 % | -3,5 | -0,005 % | -0,1 | -2,5 % | -0,1 % | -2,3 | perd même sans frais |
| sortie à la clôture du 4e jour, actions | 245 | -0,117 % | 0,134 % | -0,412 % | -1,0 | -0,013 % | -0,0 | -4,2 % | -0,2 % | -0,8 | perd même sans frais |
| sortie à la clôture du 2e jour, marchés de la source | 746 | -0,089 % | 0,060 % | -0,184 % | -1,9 | -0,103 % | -1,0 | -2,0 % | -1,3 % | -1,9 | perd même sans frais |
| sortie à la clôture du 2e jour, tous les marchés | 840 | -0,092 % | 0,063 % | -0,202 % | -2,2 | -0,095 % | -1,0 | -2,2 % | -1,2 % | -2,2 | perd même sans frais |
| sortie à la clôture du 2e jour, matières premières | 109 | -0,054 % | 0,068 % | +0,143 % | +0,7 | -0,580 % | -1,3 | +1,3 % | -6,8 % | -0,5 | ne tient pas |
| sortie à la clôture du 2e jour, crypto | 94 | -0,117 % | 0,091 % | -0,353 % | -1,5 | -0,031 % | -0,1 | -5,6 % | -0,6 % | -1,3 | perd même sans frais |
| sortie à la clôture du 2e jour, devises | 96 | -0,112 % | 0,011 % | -0,163 % | -6,5 | -0,027 % | -0,6 | -2,0 % | -0,2 % | -5,4 | perd même sans frais |
| sortie à la clôture du 2e jour, indices | 293 | +0,030 % | 0,012 % | -0,044 % | -0,9 | +0,104 % | +1,3 | -0,5 % | +1,7 % | +0,5 | ne tient pas |
| sortie à la clôture du 2e jour, actions | 248 | -0,237 % | 0,132 % | -0,495 % | -1,8 | -0,170 % | -0,7 | -5,1 % | -2,1 % | -1,8 | perd même sans frais |
| sortie à la clôture du 6e jour, marchés de la source | 733 | -0,121 % | 0,060 % | -0,190 % | -1,0 | -0,209 % | -1,4 | -2,0 % | -2,6 % | -1,2 | perd même sans frais |
| sortie à la clôture du 6e jour, tous les marchés | 825 | -0,059 % | 0,063 % | -0,099 % | -0,5 | -0,215 % | -1,5 | -1,1 % | -2,8 % | -0,9 | perd même sans frais |
| sortie à la clôture du 6e jour, matières premières | 108 | -0,200 % | 0,068 % | -0,187 % | -0,8 | -0,458 % | -0,8 | -1,7 % | -5,2 % | -0,7 | perd même sans frais |
| sortie à la clôture du 6e jour, crypto | 92 | +0,433 % | 0,091 % | +0,661 % | +0,9 | -0,263 % | -0,6 | +10,1 % | -5,2 % | +0,6 | ne tient pas |
| sortie à la clôture du 6e jour, devises | 93 | -0,081 % | 0,009 % | -0,137 % | -3,1 | +0,012 % | +0,1 | -1,7 % | +0,1 % | -2,4 | ne tient pas |
| sortie à la clôture du 6e jour, indices | 291 | -0,156 % | 0,012 % | -0,256 % | -4,5 | -0,066 % | -0,6 | -3,0 % | -1,0 % | -2,9 | perd même sans frais |
| sortie à la clôture du 6e jour, actions | 241 | -0,059 % | 0,133 % | -0,139 % | -0,2 | -0,333 % | -0,8 | -1,4 % | -4,0 % | -0,4 | perd même sans frais |
| sortie à la clôture du 6e jour, BTCUSD (un des trois meilleurs marchés à la sélection) | 53 | -0,022 % | 0,085 % | -0,156 % | -0,4 | -0,165 % | -0,3 | -3,0 % | -3,6 % | -0,4 | perd même sans frais |
| sortie à la clôture du 2e jour, BTCUSD (un des trois meilleurs marchés à la sélection) | 54 | -0,187 % | 0,087 % | -0,350 % | -1,3 | -0,206 % | -0,6 | -6,9 % | -4,5 % | -1,4 | perd même sans frais |
| sortie à la clôture du 4e jour, BTCUSD (un des trois meilleurs marchés à la sélection) | 54 | -0,295 % | 0,087 % | -0,636 % | -2,5 | -0,026 % | -0,1 | -12,6 % | -0,6 % | -1,7 | perd même sans frais |

### Turtle Soup Plus One

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995), rejoué par Oxfordstrat (https://oxfordstrat.com/?p=5614). Le livre ne donne aucune statistique. Oxfordstrat, 42 contrats à terme, 1980-2011 : note D, la plus basse, pour les deux sorties testées.

Règle codée : jour 1 : nouveau plus bas de 20 jours, l'ancien plus bas datant d'au moins 3 séances, et clôture à ce niveau ou dessous. Jour 2 seulement : achat stop à l'ancien plus bas ; stop un tick sous le plus bas des jours 1 et 2. Miroir à la vente. Un tick est compté 0,01 % du cours (notre conversion). Le livre prend une partie du gain en 2 à 6 bougies puis suit le reste, sans chiffre : sortie à la clôture du 4e jour, celui de l'entrée compris (le milieu, notre choix), puis du 2e et du 6e. Ligne principale, le codage d'Oxfordstrat, le seul testé : stop à 6 ATR(20) du prix d'entrée et sortie au temps. Dernière ligne : le stop du livre, où le plus bas du jour 2 est celui connu au moment de l'ordre ; elle n'est jouée que sur les bougies de 30 minutes, une bougie du jour ne disant pas si le creux du jour 2 précède l'entrée.

Relecture de la source : règles du livre conformes ; Oxfordstrat ne teste que cette version, chiffres dans des images.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| stop à 6 ATR(20), sortie à la clôture du 4e jour, marchés de la source | 1541 | -0,171 % | 0,098 % | -0,403 % | -2,4 | -0,170 % | -0,6 | -2,2 % | -1,0 % | -1,5 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, tous les marchés | 1719 | -0,202 % | 0,096 % | -0,508 % | -2,8 | -0,069 % | -0,3 | -2,8 % | -0,4 % | -1,6 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, matières premières | 262 | +0,151 % | 0,079 % | -0,041 % | -0,1 | +0,109 % | +0,2 | -0,2 % | +0,6 % | +0,2 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, crypto | 178 | -0,467 % | 0,075 % | -1,409 % | -1,5 | +0,817 % | +1,1 | -10,6 % | +6,7 % | -0,6 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, devises | 249 | +0,091 % | 0,008 % | +0,065 % | +0,6 | -0,035 % | -0,3 | +0,4 % | -0,3 % | +0,4 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, indices | 628 | -0,094 % | 0,021 % | -0,193 % | -1,4 | -0,096 % | -0,6 | -1,3 % | -0,6 % | -1,3 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, actions | 402 | -0,665 % | 0,288 % | -1,369 % | -2,6 | -0,473 % | -0,5 | -5,1 % | -2,5 % | -1,4 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, marchés de la source | 1561 | -0,216 % | 0,098 % | -0,307 % | -2,6 | -0,396 % | -2,1 | -1,7 % | -2,4 % | -2,9 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, tous les marchés | 1744 | -0,224 % | 0,096 % | -0,365 % | -2,9 | -0,308 % | -1,8 | -2,1 % | -1,9 % | -2,8 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, matières premières | 264 | -0,162 % | 0,079 % | -0,252 % | -1,2 | -0,313 % | -0,8 | -1,5 % | -1,7 % | -1,3 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, crypto | 183 | -0,286 % | 0,075 % | -0,851 % | -1,4 | +0,460 % | +1,1 | -6,7 % | +3,8 % | -0,7 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, devises | 251 | +0,019 % | 0,008 % | -0,014 % | -0,2 | -0,014 % | -0,2 | -0,1 % | -0,1 % | -0,2 | perd, mangée par les frais |
| stop à 6 ATR(20), clôture du 2e jour, indices | 637 | -0,114 % | 0,021 % | -0,221 % | -2,2 | -0,021 % | -0,2 | -1,5 % | -0,1 % | -1,9 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, actions | 409 | -0,556 % | 0,287 % | -0,692 % | -1,9 | -1,110 % | -2,0 | -2,6 % | -6,0 % | -2,3 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, marchés de la source | 1473 | -0,247 % | 0,100 % | -0,519 % | -2,5 | -0,257 % | -0,7 | -2,7 % | -1,5 % | -1,6 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, tous les marchés | 1645 | -0,388 % | 0,097 % | -0,803 % | -3,5 | -0,142 % | -0,5 | -4,3 % | -0,8 % | -2,2 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, matières premières | 252 | -0,040 % | 0,079 % | -0,486 % | -1,4 | +0,405 % | +0,6 | -2,7 % | +2,0 % | -0,5 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, crypto | 172 | -1,597 % | 0,075 % | -3,256 % | -2,5 | +0,827 % | +0,9 | -23,4 % | +6,7 % | -1,7 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, devises | 235 | +0,045 % | 0,008 % | +0,012 % | +0,1 | -0,137 % | -1,0 | +0,1 % | -1,0 % | -0,3 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, indices | 596 | -0,093 % | 0,021 % | -0,261 % | -1,3 | -0,036 % | -0,2 | -1,7 % | -0,2 % | -1,0 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, actions | 390 | -0,793 % | 0,291 % | -1,330 % | -2,0 | -0,904 % | -0,9 | -4,8 % | -4,6 % | -1,3 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, EURUSD (un des trois meilleurs marchés à la sélection) | 82 | +0,260 % | 0,006 % | +0,392 % | +2,1 | -0,110 % | -0,6 | +2,4 % | -1,0 % | +1,2 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, UK100 (un des trois meilleurs marchés à la sélection) | 72 | +0,090 % | 0,029 % | +0,295 % | +1,3 | -0,418 % | -1,6 | +1,7 % | -2,9 % | +0,3 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, EURUSD (un des trois meilleurs marchés à la sélection) | 88 | +0,181 % | 0,006 % | +0,202 % | +1,3 | +0,009 % | +0,1 | +1,3 % | +0,1 % | +1,1 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| stop à 6 ATR(20), sortie à la clôture du 4e jour, marchés de la source | 2195 | -0,182 % | 0,155 % | -0,520 % | -3,4 | -0,152 % | -0,8 | -3,0 % | -1,0 % | -2,8 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, tous les marchés | 2714 | -0,259 % | 0,222 % | -0,663 % | -3,4 | -0,366 % | -1,8 | -3,4 % | -2,4 % | -3,4 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, matières premières | 271 | -0,077 % | 0,292 % | -0,316 % | -1,0 | -0,657 % | -1,4 | -1,8 % | -4,2 % | -1,5 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, crypto | 519 | -0,587 % | 0,503 % | -1,493 % | -1,7 | -0,976 % | -1,5 | -4,9 % | -6,9 % | -2,1 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, devises | 523 | -0,034 % | 0,017 % | -0,177 % | -2,3 | +0,019 % | +0,2 | -1,0 % | +0,1 % | -1,7 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, indices | 540 | -0,060 % | 0,045 % | -0,216 % | -1,6 | -0,032 % | -0,2 | -1,4 % | -0,2 % | -1,1 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, actions | 861 | -0,381 % | 0,266 % | -0,978 % | -3,1 | -0,175 % | -0,4 | -5,3 % | -1,1 % | -2,3 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, marchés de la source | 2235 | -0,130 % | 0,154 % | -0,359 % | -3,6 | -0,218 % | -1,8 | -2,1 % | -1,4 % | -3,6 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, tous les marchés | 2765 | -0,221 % | 0,221 % | -0,497 % | -4,1 | -0,439 % | -2,6 | -2,6 % | -3,0 % | -4,5 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, matières premières | 274 | -0,042 % | 0,292 % | -0,235 % | -1,0 | -0,607 % | -1,8 | -1,3 % | -3,9 % | -1,8 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, crypto | 530 | -0,606 % | 0,504 % | -1,300 % | -2,1 | -1,065 % | -2,0 | -4,3 % | -7,7 % | -2,9 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, devises | 530 | -0,022 % | 0,017 % | -0,104 % | -2,2 | +0,006 % | +0,1 | -0,6 % | +0,0 % | -1,6 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, indices | 550 | -0,062 % | 0,045 % | -0,207 % | -2,0 | +0,015 % | +0,1 | -1,4 % | +0,1 % | -1,4 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, actions | 881 | -0,265 % | 0,263 % | -0,646 % | -3,4 | -0,378 % | -1,4 | -3,6 % | -2,3 % | -3,2 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, marchés de la source | 2118 | -0,084 % | 0,156 % | -0,441 % | -2,4 | -0,096 % | -0,4 | -2,4 % | -0,6 % | -1,7 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, tous les marchés | 2618 | -0,218 % | 0,222 % | -0,582 % | -2,5 | -0,475 % | -1,7 | -2,9 % | -3,0 % | -2,6 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, matières premières | 263 | +0,137 % | 0,288 % | -0,216 % | -0,6 | -0,332 % | -0,6 | -1,2 % | -2,0 % | -0,7 | perd, mangée par les frais |
| stop à 6 ATR(20), clôture du 6e jour, crypto | 500 | -0,788 % | 0,504 % | -1,399 % | -1,1 | -1,557 % | -1,8 | -4,4 % | -10,6 % | -1,9 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, devises | 496 | -0,038 % | 0,017 % | -0,179 % | -2,0 | -0,061 % | -0,6 | -1,0 % | -0,4 % | -1,8 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, indices | 525 | -0,073 % | 0,045 % | -0,261 % | -1,5 | -0,060 % | -0,3 | -1,6 % | -0,4 % | -1,0 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, actions | 834 | -0,187 % | 0,267 % | -0,777 % | -2,1 | -0,065 % | -0,1 | -4,1 % | -0,4 % | -1,3 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, AU200 (un des trois meilleurs marchés à la sélection) | 74 | +0,230 % | 0,045 % | +0,370 % | +1,2 | -0,257 % | -0,9 | +2,3 % | -1,9 % | +0,7 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, NFLX (un des trois meilleurs marchés à la sélection) | 71 | +0,031 % | 0,258 % | +0,391 % | +1,1 | -1,581 % | -3,4 | +2,4 % | -9,7 % | -0,7 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, MSFT (un des trois meilleurs marchés à la sélection) | 66 | +0,090 % | 0,102 % | +0,448 % | +1,1 | -0,993 % | -1,6 | +2,6 % | -5,9 % | +0,1 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| stop à 6 ATR(20), sortie à la clôture du 4e jour, marchés de la source | 404 | -0,143 % | 0,086 % | -0,576 % | -1,2 | +0,226 % | +0,5 | -3,3 % | +1,7 % | -0,5 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, tous les marchés | 449 | -0,057 % | 0,087 % | -0,426 % | -1,1 | +0,177 % | +0,5 | -2,5 % | +1,4 % | -0,3 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, matières premières | 57 | +0,523 % | 0,099 % | -0,252 % | -0,3 | +1,284 % | +1,0 | -1,2 % | +8,7 % | +0,7 | trop peu de trades |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, crypto | 45 | +0,715 % | 0,097 % | +1,024 % | +0,7 | -0,212 % | -0,2 | +7,7 % | -2,4 % | +0,6 | trop peu de trades |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, devises | 65 | -0,032 % | 0,050 % | -0,122 % | -1,0 | -0,143 % | -0,6 | -1,0 % | -1,0 % | -1,0 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, indices | 152 | -0,140 % | 0,015 % | -0,272 % | -1,1 | -0,065 % | -0,2 | -1,7 % | -0,5 % | -0,8 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, actions | 130 | -0,493 % | 0,181 % | -1,380 % | -1,0 | +0,206 % | +0,2 | -7,0 % | +1,6 % | -0,5 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, marchés de la source | 411 | -0,180 % | 0,082 % | -0,748 % | -2,7 | +0,482 % | +1,5 | -4,3 % | +3,7 % | -1,0 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, tous les marchés | 457 | -0,131 % | 0,084 % | -0,720 % | -2,8 | +0,533 % | +1,8 | -4,2 % | +4,2 % | -0,9 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, matières premières | 57 | -0,206 % | 0,099 % | -0,054 % | -0,1 | -0,727 % | -0,7 | -0,3 % | -4,9 % | -0,5 | trop peu de trades |
| stop à 6 ATR(20), clôture du 2e jour, crypto | 46 | +0,308 % | 0,096 % | -0,438 % | -0,6 | +0,926 % | +1,6 | -3,3 % | +10,9 % | +0,3 | trop peu de trades |
| stop à 6 ATR(20), clôture du 2e jour, devises | 65 | +0,038 % | 0,047 % | -0,000 % | -0,0 | -0,095 % | -0,4 | -0,0 % | -0,7 % | -0,2 | perd, mangée par les frais |
| stop à 6 ATR(20), clôture du 2e jour, indices | 156 | +0,013 % | 0,015 % | -0,057 % | -0,6 | +0,052 % | +0,3 | -0,4 % | +0,4 % | +0,1 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, actions | 133 | -0,501 % | 0,171 % | -2,373 % | -2,7 | +1,628 % | +2,2 | -12,1 % | +12,8 % | -0,9 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, marchés de la source | 387 | -0,249 % | 0,087 % | -0,892 % | -1,8 | +0,382 % | +0,6 | -4,9 % | +2,7 % | -0,6 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, tous les marchés | 431 | -0,099 % | 0,088 % | -0,643 % | -1,5 | +0,333 % | +0,7 | -3,6 % | +2,4 % | -0,4 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, matières premières | 55 | +0,570 % | 0,103 % | -0,557 % | -0,6 | +1,773 % | +1,2 | -2,5 % | +11,5 % | +0,6 | trop peu de trades |
| stop à 6 ATR(20), clôture du 6e jour, crypto | 44 | +1,221 % | 0,098 % | +1,664 % | +1,3 | -0,070 % | -0,0 | +12,5 % | -0,7 % | +1,0 | trop peu de trades |
| stop à 6 ATR(20), clôture du 6e jour, devises | 63 | -0,111 % | 0,049 % | -0,295 % | -1,4 | -0,097 % | -0,4 | -2,3 % | -0,7 % | -1,2 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, indices | 141 | -0,191 % | 0,015 % | -0,404 % | -1,0 | -0,052 % | -0,1 | -2,4 % | -0,4 % | -0,7 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, actions | 128 | -0,732 % | 0,177 % | -1,969 % | -1,3 | +0,403 % | +0,3 | -9,8 % | +3,0 % | -0,6 | ne tient pas |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| stop à 6 ATR(20), sortie à la clôture du 4e jour, marchés de la source | 402 | -0,132 % | 0,070 % | -0,544 % | -1,2 | +0,238 % | +0,6 | -3,1 % | +1,8 % | -0,4 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, tous les marchés | 447 | -0,047 % | 0,073 % | -0,396 % | -1,0 | +0,188 % | +0,5 | -2,3 % | +1,4 % | -0,3 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, matières premières | 57 | +0,523 % | 0,090 % | -0,246 % | -0,3 | +1,296 % | +1,0 | -1,1 % | +8,8 % | +0,7 | trop peu de trades |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, crypto | 45 | +0,715 % | 0,097 % | +1,024 % | +0,7 | -0,212 % | -0,2 | +7,7 % | -2,4 % | +0,6 | trop peu de trades |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, devises | 65 | -0,032 % | 0,025 % | -0,099 % | -0,8 | -0,115 % | -0,4 | -0,8 % | -0,8 % | -0,8 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, indices | 152 | -0,140 % | 0,015 % | -0,271 % | -1,1 | -0,065 % | -0,2 | -1,7 % | -0,5 % | -0,8 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, actions | 128 | -0,466 % | 0,150 % | -1,311 % | -0,9 | +0,224 % | +0,2 | -6,4 % | +1,7 % | -0,5 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, marchés de la source | 409 | -0,168 % | 0,068 % | -0,716 % | -2,6 | +0,493 % | +1,6 | -4,1 % | +3,8 % | -0,9 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, tous les marchés | 455 | -0,120 % | 0,071 % | -0,690 % | -2,7 | +0,542 % | +1,8 | -4,0 % | +4,3 % | -0,8 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, matières premières | 57 | -0,206 % | 0,093 % | -0,047 % | -0,1 | -0,721 % | -0,7 | -0,2 % | -4,9 % | -0,6 | trop peu de trades |
| stop à 6 ATR(20), clôture du 2e jour, crypto | 46 | +0,308 % | 0,096 % | -0,438 % | -0,6 | +0,926 % | +1,6 | -3,3 % | +10,9 % | +0,3 | trop peu de trades |
| stop à 6 ATR(20), clôture du 2e jour, devises | 65 | +0,038 % | 0,023 % | +0,022 % | +0,3 | -0,070 % | -0,3 | +0,2 % | -0,5 % | +0,0 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, indices | 156 | +0,013 % | 0,014 % | -0,056 % | -0,6 | +0,053 % | +0,3 | -0,4 % | +0,4 % | +0,0 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, actions | 131 | -0,469 % | 0,143 % | -2,326 % | -2,6 | +1,647 % | +2,2 | -11,6 % | +13,0 % | -0,8 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, marchés de la source | 385 | -0,229 % | 0,069 % | -0,844 % | -1,7 | +0,396 % | +0,7 | -4,6 % | +2,8 % | -0,5 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, tous les marchés | 429 | -0,080 % | 0,072 % | -0,598 % | -1,4 | +0,345 % | +0,7 | -3,3 % | +2,5 % | -0,3 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, matières premières | 55 | +0,570 % | 0,095 % | -0,550 % | -0,5 | +1,782 % | +1,2 | -2,5 % | +11,5 % | +0,6 | trop peu de trades |
| stop à 6 ATR(20), clôture du 6e jour, crypto | 44 | +1,221 % | 0,098 % | +1,664 % | +1,3 | -0,070 % | -0,0 | +12,4 % | -0,7 % | +1,0 | trop peu de trades |
| stop à 6 ATR(20), clôture du 6e jour, devises | 63 | -0,111 % | 0,024 % | -0,271 % | -1,3 | -0,073 % | -0,3 | -2,1 % | -0,5 % | -1,1 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, indices | 141 | -0,191 % | 0,015 % | -0,403 % | -1,0 | -0,052 % | -0,1 | -2,4 % | -0,4 % | -0,7 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, actions | 126 | -0,678 % | 0,142 % | -1,860 % | -1,2 | +0,429 % | +0,3 | -9,0 % | +3,2 % | -0,5 | ne tient pas |
| stop du livre, clôture du 4e jour (30 minutes seulement), marchés de la source | 399 | -0,292 % | 0,069 % | -0,731 % | -2,9 | +0,162 % | +0,5 | -4,1 % | +1,2 % | -1,7 | ne tient pas |
| stop du livre, clôture du 4e jour (30 minutes seulement), tous les marchés | 445 | -0,244 % | 0,072 % | -0,654 % | -2,6 | +0,137 % | +0,5 | -3,7 % | +1,0 % | -1,6 | ne tient pas |
| stop du livre, clôture du 4e jour (30 minutes seulement), matières premières | 55 | -0,047 % | 0,090 % | -0,050 % | -0,1 | -0,339 % | -0,3 | -0,2 % | -2,2 % | -0,2 | trop peu de trades |
| stop du livre, clôture du 4e jour (30 minutes seulement), crypto | 46 | +0,180 % | 0,096 % | +0,065 % | +0,1 | -0,050 % | -0,1 | +0,5 % | -0,6 % | -0,0 | trop peu de trades |
| stop du livre, clôture du 4e jour (30 minutes seulement), devises | 59 | -0,091 % | 0,016 % | -0,131 % | -1,9 | -0,125 % | -0,6 | -1,0 % | -0,9 % | -1,5 | perd même sans frais |
| stop du livre, clôture du 4e jour (30 minutes seulement), indices | 155 | -0,102 % | 0,014 % | -0,148 % | -1,3 | -0,132 % | -0,6 | -0,9 % | -1,1 % | -1,1 | perd même sans frais |
| stop du livre, clôture du 4e jour (30 minutes seulement), actions | 130 | -0,714 % | 0,149 % | -2,130 % | -2,6 | +0,755 % | +1,1 | -10,5 % | +5,7 % | -1,4 | ne tient pas |

### Points pivots

Source : BabyPips (School of Pipsology) ; formules de StockCharts ChartSchool (https://www.babypips.com/learn/forex/range-trading-with-pivot-points). Aucun test dans les sources : des niveaux « qui peuvent servir » de support et de résistance.

Règle codée : classique ajouté, règles lues en ligne le 15 décembre 2026. Pivot P = (plus haut + plus bas + clôture de la veille) / 3 ; R1 = 2P - plus bas ; S1 = 2P - plus haut ; R2 = P + amplitude ; S2 = P - amplitude (StockCharts). Ligne principale, le jeu de la plage de BabyPips : vente à cours limité sur R1 avec stop à R2, achat sur S1 avec stop à S2 (son stop « prudent »), objectif au pivot. Seconde règle, la cassure (https://www.babypips.com/learn/forex/playing-the-breaks-with-pivot-points) : une bougie de 30 minutes clôture au-delà de R1 (ou de S1), entrée à cette clôture, objectif au niveau suivant (R2 ou S2). Nos choix, que la source laisse libres : une entrée par journée ; pour la plage, seulement si la journée ouvre entre S1 et R1 ; pour la cassure, stop au pivot (la source dit « au-delà du niveau cassé ») ; tout est fermé à la fin de la journée, aucune entrée dans la dernière bougie. Veille : la séance au comptant pour un indice ou une action (les plateformes prennent d'ordinaire la journée entière du contrat), la journée de 18 h (17 h pour les devises) à New York pour le reste. Le simple biais « acheteur au-dessus du pivot » n'est pas une règle complète et n'est pas joué.

Relecture de la source : formules et conseils lus sur les pages ; BabyPips les donne comme des possibilités, sans test.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plage : vente sur R1, achat sur S1, objectif au pivot, marchés de la source | 4914 | -0,015 % | 0,013 % | -0,030 % | -3,0 | -0,027 % | -1,9 | -4,5 % | -4,1 % | -3,2 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, tous les marchés | 11896 | -0,048 % | 0,077 % | -0,111 % | -5,4 | -0,161 % | -5,7 | -18,0 % | -26,0 % | -7,5 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, matières premières | 2252 | -0,031 % | 0,080 % | -0,104 % | -3,0 | -0,131 % | -1,6 | -20,1 % | -24,8 % | -3,2 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, crypto | 1533 | -0,127 % | 0,103 % | -0,235 % | -3,9 | -0,251 % | -2,9 | -61,2 % | -66,7 % | -4,8 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, devises | 1686 | -0,011 % | 0,012 % | -0,025 % | -2,8 | -0,022 % | -2,0 | -4,8 % | -4,2 % | -3,4 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, indices | 3228 | -0,018 % | 0,014 % | -0,032 % | -2,3 | -0,029 % | -1,4 | -4,4 % | -4,1 % | -2,3 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, actions | 3197 | -0,073 % | 0,160 % | -0,179 % | -3,0 | -0,351 % | -4,9 | -24,7 % | -47,0 % | -4,9 | perd même sans frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, marchés de la source | 5058 | -0,001 % | 0,013 % | -0,010 % | -1,2 | -0,025 % | -2,0 | -1,5 % | -4,0 % | -2,5 | perd même sans frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, tous les marchés | 11715 | +0,013 % | 0,075 % | -0,068 % | -4,1 | -0,054 % | -2,5 | -10,7 % | -8,8 % | -5,0 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, matières premières | 2077 | +0,039 % | 0,080 % | -0,034 % | -1,0 | -0,061 % | -0,9 | -6,0 % | -10,8 % | -1,5 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, crypto | 1385 | +0,031 % | 0,104 % | -0,109 % | -1,9 | -0,024 % | -0,3 | -25,9 % | -5,7 % | -1,8 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, devises | 1525 | +0,001 % | 0,012 % | -0,010 % | -1,3 | -0,016 % | -1,5 | -1,8 % | -2,7 % | -1,9 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, indices | 3533 | -0,002 % | 0,014 % | -0,010 % | -0,9 | -0,029 % | -1,7 | -1,4 % | -4,5 % | -2,1 | perd même sans frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, actions | 3195 | +0,010 % | 0,156 % | -0,164 % | -3,7 | -0,109 % | -2,0 | -22,1 % | -15,4 % | -4,2 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, DE40 (un des trois meilleurs marchés à la sélection) | 447 | +0,013 % | 0,007 % | +0,037 % | +1,8 | -0,056 % | -1,5 | +5,5 % | -8,9 % | +0,1 | ne tient pas |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, RTY (un des trois meilleurs marchés à la sélection) | 445 | +0,039 % | 0,021 % | +0,034 % | +1,1 | -0,015 % | -0,4 | +5,1 % | -2,4 % | +0,7 | ne tient pas |
| plage : vente sur R1, achat sur S1, objectif au pivot, UK100 (un des trois meilleurs marchés à la sélection) | 422 | +0,017 % | 0,013 % | +0,010 % | +0,6 | -0,007 % | -0,2 | +1,4 % | -1,1 % | +0,6 | ne tient pas |

### Jour extérieur de Larry Williams

Source : Larry Williams (Long-Term Secrets to Short-Term Trading), résumé par Options Trading IQ (https://optionstradingiq.com/long-term-secrets-to-short-term-trading/). Williams tient pour haussière cette figure que les manuels disent baissière ; la page ne donne aucun chiffre.

Règle codée : classique ajouté, règle lue en ligne le 15 décembre 2026. Jour extérieur : plus haut au-dessus de celui de la veille, plus bas dessous, et clôture sous le plus bas de la veille. Si le lendemain ouvre sous cette clôture et n'est pas un jeudi : achat à l'ouverture ; sortie à la première ouverture où le trade gagne. La page ne donne pas le montant du stop en argent de Williams : 0,67 % du cours, soit les 80 points de DAX qu'Unger emploie pour l'Oops du même auteur, rapportés à un DAX à 12 000 (notre choix ; sans stop, une position perdante resterait ouverte jusqu'à redevenir gagnante). Seconde ligne, la règle retenue de mémoire : achat à l'ouverture suivante, sans condition d'ouverture ni de jour. Sur les bougies du courtier, l'ouverture de minuit UTC suit la clôture sans pause : la condition d'ouverture plus basse n'y veut presque rien dire, seule la mesure sur les bougies de séance compte pour la première ligne. Le livre n'a pas été ouvert.

Relecture de la source : règle lue dans un résumé du livre, sans chiffre ; le pourcentage de gagnants annoncé par Williams n'a pas été retrouvé en ligne.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ouverture sous la clôture, sauf le jeudi, marchés de la source | 309 | +0,106 % | 0,020 % | +0,023 % | +0,2 | +0,137 % | +1,1 | +0,1 % | +0,5 % | +0,0 | positive, sous la barre |
| ouverture sous la clôture, sauf le jeudi, tous les marchés | 718 | +0,079 % | 0,044 % | +0,036 % | +0,5 | -0,004 % | -0,1 | +0,1 % | -0,0 % | -1,9 | ne tient pas |
| ouverture sous la clôture, sauf le jeudi, matières premières | 130 | -0,015 % | 0,072 % | -0,082 % | -0,7 | -0,123 % | -0,7 | -0,2 % | -0,4 % | -1,7 | perd même sans frais |
| ouverture sous la clôture, sauf le jeudi, crypto | 90 | +0,247 % | 0,074 % | +0,203 % | +0,7 | +0,102 % | +0,4 | +0,7 % | +0,5 % | -0,5 | positive, sous la barre |
| ouverture sous la clôture, sauf le jeudi, devises | 104 | -0,014 % | 0,008 % | -0,044 % | -0,7 | -0,020 % | -0,3 | -0,1 % | -0,1 % | -0,8 | perd même sans frais |
| ouverture sous la clôture, sauf le jeudi, indices | 309 | +0,106 % | 0,020 % | +0,023 % | +0,2 | +0,137 % | +1,1 | +0,1 % | +0,5 % | +0,0 | positive, sous la barre |
| ouverture sous la clôture, sauf le jeudi, actions | 85 | +0,060 % | 0,100 % | +0,247 % | +0,7 | -0,374 % | -2,0 | +0,4 % | -1,0 % | -2,3 | ne tient pas |
| sans condition d'ouverture ni de jour, marchés de la source | 834 | +0,084 % | 0,020 % | +0,008 % | +0,1 | +0,111 % | +1,4 | +0,1 % | +1,1 % | -0,4 | positive, sous la barre |
| sans condition d'ouverture ni de jour, tous les marchés | 1993 | +0,053 % | 0,045 % | -0,020 % | -0,5 | +0,017 % | +0,3 | -0,1 % | +0,2 % | -4,0 | ne tient pas |
| sans condition d'ouverture ni de jour, matières premières | 376 | -0,004 % | 0,075 % | -0,094 % | -1,3 | -0,075 % | -0,5 | -0,7 % | -0,7 % | -2,4 | perd même sans frais |
| sans condition d'ouverture ni de jour, crypto | 233 | +0,142 % | 0,074 % | +0,075 % | +0,4 | +0,010 % | +0,1 | +0,7 % | +0,1 % | -1,9 | positive, sous la barre |
| sans condition d'ouverture ni de jour, devises | 292 | +0,006 % | 0,008 % | -0,044 % | -1,1 | +0,038 % | +0,7 | -0,3 % | +0,4 % | -0,5 | ne tient pas |
| sans condition d'ouverture ni de jour, indices | 834 | +0,084 % | 0,020 % | +0,008 % | +0,1 | +0,111 % | +1,4 | +0,1 % | +1,1 % | -0,4 | positive, sous la barre |
| sans condition d'ouverture ni de jour, actions | 258 | +0,008 % | 0,096 % | -0,066 % | -0,4 | -0,117 % | -0,5 | -0,3 % | -1,1 % | -3,9 | perd, mangée par les frais |
| sans condition d'ouverture ni de jour, EU50 (un des trois meilleurs marchés à la sélection) | 110 | +0,280 % | 0,049 % | +0,248 % | +2,4 | +0,129 % | +0,9 | +2,4 % | +1,5 % | +1,9 | positive, sous la barre |
| sans condition d'ouverture ni de jour, US30 (un des trois meilleurs marchés à la sélection) | 106 | +0,156 % | 0,004 % | +0,102 % | +1,0 | +0,180 % | +1,6 | +0,8 % | +1,8 % | +0,8 | positive, sous la barre |
| sans condition d'ouverture ni de jour, BTCUSD (un des trois meilleurs marchés à la sélection) | 133 | +0,231 % | 0,068 % | +0,189 % | +0,8 | +0,059 % | +0,2 | +2,1 % | +0,7 % | -0,6 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ouverture sous la clôture, sauf le jeudi, marchés de la source | 225 | +0,042 % | 0,047 % | -0,049 % | -0,6 | +0,027 % | +0,2 | -0,1 % | +0,1 % | -1,0 | ne tient pas |
| ouverture sous la clôture, sauf le jeudi, tous les marchés | 752 | +0,080 % | 0,062 % | +0,030 % | +0,5 | -0,042 % | -0,6 | +0,1 % | -0,1 % | -1,8 | ne tient pas |
| ouverture sous la clôture, sauf le jeudi, matières premières | 63 | +0,044 % | 0,066 % | -0,037 % | -0,2 | -0,022 % | -0,1 | -0,1 % | -0,1 % | -0,5 | perd, mangée par les frais |
| ouverture sous la clôture, sauf le jeudi, devises | 231 | -0,005 % | 0,017 % | -0,020 % | -0,4 | -0,062 % | -1,1 | -0,0 % | -0,2 % | -0,9 | perd même sans frais |
| ouverture sous la clôture, sauf le jeudi, indices | 225 | +0,042 % | 0,047 % | -0,049 % | -0,6 | +0,027 % | +0,2 | -0,1 % | +0,1 % | -1,0 | ne tient pas |
| ouverture sous la clôture, sauf le jeudi, actions | 233 | +0,211 % | 0,121 % | +0,189 % | +1,3 | -0,081 % | -0,5 | +0,4 % | -0,2 % | -1,2 | ne tient pas |
| sans condition d'ouverture ni de jour, marchés de la source | 595 | +0,044 % | 0,044 % | -0,004 % | -0,1 | -0,044 % | -0,7 | -0,0 % | -0,3 % | -1,5 | perd, mangée par les frais |
| sans condition d'ouverture ni de jour, tous les marchés | 2081 | -0,006 % | 0,060 % | -0,044 % | -1,3 | -0,139 % | -3,5 | -0,3 % | -1,1 % | -6,1 | perd même sans frais |
| sans condition d'ouverture ni de jour, matières premières | 183 | -0,101 % | 0,065 % | -0,104 % | -1,0 | -0,291 % | -2,6 | -0,7 % | -2,6 % | -3,0 | perd même sans frais |
| sans condition d'ouverture ni de jour, devises | 652 | -0,040 % | 0,017 % | -0,089 % | -2,9 | -0,032 % | -0,8 | -0,7 % | -0,3 % | -2,9 | perd même sans frais |
| sans condition d'ouverture ni de jour, indices | 595 | +0,044 % | 0,044 % | -0,004 % | -0,1 | -0,044 % | -0,7 | -0,0 % | -0,3 % | -1,5 | perd, mangée par les frais |
| sans condition d'ouverture ni de jour, actions | 651 | +0,007 % | 0,117 % | -0,018 % | -0,2 | -0,269 % | -3,3 | -0,1 % | -2,0 % | -5,4 | perd, mangée par les frais |
| sans condition d'ouverture ni de jour, J225 (un des trois meilleurs marchés à la sélection) | 78 | +0,120 % | 0,016 % | +0,162 % | +1,0 | -0,035 % | -0,2 | +1,0 % | -0,3 % | +0,1 | ne tient pas |
| sans condition d'ouverture ni de jour, MU (un des trois meilleurs marchés à la sélection) | 82 | +0,217 % | 0,070 % | +0,242 % | +0,8 | +0,005 % | +0,0 | +1,4 % | +0,1 % | -0,4 | positive, sous la barre |
| sans condition d'ouverture ni de jour, SP35 (un des trois meilleurs marchés à la sélection) | 90 | +0,188 % | 0,082 % | +0,099 % | +0,8 | +0,057 % | +0,3 | +0,8 % | +0,4 % | +0,4 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ouverture sous la clôture, sauf le jeudi, marchés de la source | 61 | -0,130 % | 0,017 % | -0,189 % | -1,6 | -0,094 % | -0,3 | -0,6 % | -0,2 % | -2,1 | trop peu de trades |
| ouverture sous la clôture, sauf le jeudi, tous les marchés | 179 | +0,005 % | 0,065 % | -0,064 % | -0,6 | -0,100 % | -0,4 | -0,2 % | -0,2 % | -1,9 | perd, mangée par les frais |
| ouverture sous la clôture, sauf le jeudi, matières premières | 27 | +0,781 % | 0,085 % | +0,686 % | +1,5 | +0,677 % | +0,6 | +2,3 % | +1,6 % | +1,3 | trop peu de trades |
| ouverture sous la clôture, sauf le jeudi, crypto | 23 | +0,346 % | 0,078 % | +0,241 % | +0,5 | +0,276 % | +0,3 | +1,2 % | +2,9 % | +0,5 | trop peu de trades |
| ouverture sous la clôture, sauf le jeudi, devises | 26 | +0,045 % | 0,051 % | +0,061 % | +0,5 | -0,127 % | -0,8 | +0,2 % | -0,5 % | -0,3 | trop peu de trades |
| ouverture sous la clôture, sauf le jeudi, indices | 61 | -0,130 % | 0,017 % | -0,189 % | -1,6 | -0,094 % | -0,3 | -0,6 % | -0,2 % | -2,1 | trop peu de trades |
| ouverture sous la clôture, sauf le jeudi, actions | 42 | -0,511 % | 0,126 % | -0,595 % | -3,8 | -0,798 % | -25,7 | -1,3 % | -1,1 % | -6,9 | trop peu de trades |
| sans condition d'ouverture ni de jour, marchés de la source | 185 | +0,013 % | 0,015 % | -0,012 % | -0,1 | -0,056 % | -0,4 | -0,1 % | -0,4 % | -1,6 | perd, mangée par les frais |
| sans condition d'ouverture ni de jour, tous les marchés | 533 | -0,000 % | 0,063 % | -0,068 % | -1,0 | -0,099 % | -1,0 | -0,5 % | -0,7 % | -3,5 | perd même sans frais |
| sans condition d'ouverture ni de jour, matières premières | 88 | +0,272 % | 0,087 % | +0,275 % | +1,3 | -0,056 % | -0,2 | +2,2 % | -0,4 % | +0,3 | ne tient pas |
| sans condition d'ouverture ni de jour, crypto | 64 | -0,031 % | 0,089 % | -0,092 % | -0,4 | -0,205 % | -0,6 | -1,1 % | -4,0 % | -0,8 | perd même sans frais |
| sans condition d'ouverture ni de jour, devises | 71 | +0,030 % | 0,051 % | -0,058 % | -0,7 | +0,006 % | +0,1 | -0,4 % | +0,1 % | -0,6 | ne tient pas |
| sans condition d'ouverture ni de jour, indices | 185 | +0,013 % | 0,015 % | -0,012 % | -0,1 | -0,056 % | -0,4 | -0,1 % | -0,4 % | -1,6 | perd, mangée par les frais |
| sans condition d'ouverture ni de jour, actions | 125 | -0,212 % | 0,111 % | -0,361 % | -2,6 | -0,227 % | -0,8 | -2,2 % | -1,0 % | -4,7 | perd même sans frais |

### Cassure d'un jour intérieur

Source : script TradingView « Inside Day Breakout Strategy » (waranyutrkm) (https://www.tradingview.com/script/E7jfjUgH-Inside-Day-Breakout-Strategy/). Aucun test dans la source.

Règle codée : classique ajouté, règle lue en ligne le 15 décembre 2026. Jour intérieur : plus haut sous celui de la veille et plus bas au-dessus. Le lendemain seulement : achat stop à son plus haut, vente stop à son plus bas ; le stop est l'autre côté du jour intérieur. L'objectif du script, facultatif, est un multiple non donné de l'ATR du jour : à la place, 1 fois puis 2 fois l'amplitude du jour intérieur, la convention usuelle (de mémoire). Le script peut aussi tout fermer en fin de séance (une option) ; ici pas de sortie au temps : la position tient jusqu'au stop ou à l'objectif. Les deux côtés touchés le même jour : le moteur compte un stop.

Relecture de la source : règle lue sur la page du script ; ses réglages par défaut n'y sont pas donnés.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| objectif à 1 fois l'amplitude, marchés de la source | 8087 | +0,087 % | 0,091 % | -0,038 % | -0,6 | -0,042 % | -0,6 | -1,0 % | -1,3 % | -1,5 | perd, mangée par les frais |
| objectif à 1 fois l'amplitude, tous les marchés | 8087 | +0,087 % | 0,091 % | -0,038 % | -0,6 | -0,042 % | -0,6 | -1,0 % | -1,3 % | -1,5 | perd, mangée par les frais |
| objectif à 1 fois l'amplitude, matières premières | 1333 | -0,001 % | 0,073 % | -0,046 % | -0,4 | -0,220 % | -1,4 | -1,3 % | -6,2 % | -1,3 | perd même sans frais |
| objectif à 1 fois l'amplitude, crypto | 1196 | +0,408 % | 0,075 % | +0,424 % | +1,6 | -0,008 % | -0,0 | +20,8 % | -0,5 % | +1,1 | ne tient pas |
| objectif à 1 fois l'amplitude, devises | 1114 | +0,002 % | 0,008 % | -0,029 % | -1,1 | -0,023 % | -0,7 | -0,9 % | -0,7 % | -1,3 | perd, mangée par les frais |
| objectif à 1 fois l'amplitude, indices | 2576 | -0,047 % | 0,020 % | -0,062 % | -1,1 | -0,181 % | -2,8 | -1,7 % | -4,8 % | -2,8 | perd même sans frais |
| objectif à 1 fois l'amplitude, actions | 1868 | +0,181 % | 0,262 % | -0,346 % | -1,8 | +0,157 % | +0,8 | -5,4 % | +4,3 % | -1,2 | ne tient pas |
| objectif à 2 fois l'amplitude, marchés de la source | 6867 | +0,146 % | 0,094 % | -0,013 % | -0,1 | -0,019 % | -0,2 | -0,3 % | -0,5 % | -0,8 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, tous les marchés | 6867 | +0,146 % | 0,094 % | -0,013 % | -0,1 | -0,019 % | -0,2 | -0,3 % | -0,5 % | -0,8 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, matières premières | 1162 | +0,003 % | 0,073 % | -0,023 % | -0,2 | -0,326 % | -1,4 | -0,6 % | -8,0 % | -1,0 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, crypto | 998 | +0,482 % | 0,075 % | +0,586 % | +1,4 | -0,196 % | -0,8 | +23,6 % | -9,4 % | +0,6 | ne tient pas |
| objectif à 2 fois l'amplitude, devises | 909 | -0,003 % | 0,008 % | -0,051 % | -1,3 | -0,063 % | -1,3 | -1,3 % | -1,7 % | -1,9 | perd même sans frais |
| objectif à 2 fois l'amplitude, indices | 2176 | -0,025 % | 0,020 % | -0,109 % | -1,2 | -0,143 % | -1,6 | -2,5 % | -3,2 % | -2,7 | perd même sans frais |
| objectif à 2 fois l'amplitude, actions | 1622 | +0,356 % | 0,266 % | -0,242 % | -0,9 | +0,363 % | +1,3 | -3,3 % | +8,6 % | +0,0 | ne tient pas |
| objectif à 2 fois l'amplitude, TSLA (un des trois meilleurs marchés à la sélection) | 274 | +1,036 % | 0,051 % | +1,045 % | +2,2 | +0,674 % | +0,9 | +24,0 % | +16,1 % | +2,1 | positive, sous la barre |
| objectif à 1 fois l'amplitude, ETHUSD (un des trois meilleurs marchés à la sélection) | 577 | +0,647 % | 0,083 % | +0,860 % | +1,9 | -0,108 % | -0,4 | +42,2 % | -6,0 % | +1,4 | ne tient pas |
| objectif à 1 fois l'amplitude, TSLA (un des trois meilleurs marchés à la sélection) | 325 | +0,663 % | 0,051 % | +0,506 % | +1,6 | +0,719 % | +1,5 | +13,6 % | +20,7 % | +2,0 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| objectif à 1 fois l'amplitude, marchés de la source | 12677 | +0,056 % | 0,252 % | -0,189 % | -2,3 | -0,295 % | -4,6 | -4,3 % | -9,4 % | -3,9 | perd, mangée par les frais |
| objectif à 1 fois l'amplitude, tous les marchés | 12677 | +0,056 % | 0,252 % | -0,189 % | -2,3 | -0,295 % | -4,6 | -4,3 % | -9,4 % | -3,9 | perd, mangée par les frais |
| objectif à 1 fois l'amplitude, matières premières | 1046 | -0,103 % | 0,253 % | -0,425 % | -3,8 | -0,331 % | -2,1 | -8,7 % | -8,3 % | -4,4 | perd même sans frais |
| objectif à 1 fois l'amplitude, crypto | 3405 | +0,233 % | 0,501 % | -0,219 % | -0,7 | -0,414 % | -2,9 | -4,4 % | -19,5 % | -1,6 | perd, mangée par les frais |
| objectif à 1 fois l'amplitude, devises | 2447 | -0,022 % | 0,017 % | -0,063 % | -3,1 | -0,052 % | -1,9 | -1,8 % | -1,6 % | -3,7 | perd même sans frais |
| objectif à 1 fois l'amplitude, indices | 2075 | +0,041 % | 0,046 % | -0,023 % | -0,5 | -0,063 % | -1,0 | -0,6 % | -1,6 % | -1,4 | perd, mangée par les frais |
| objectif à 1 fois l'amplitude, actions | 3704 | -0,003 % | 0,293 % | -0,290 % | -2,6 | -0,385 % | -2,8 | -6,4 % | -10,5 % | -3,6 | perd même sans frais |
| objectif à 2 fois l'amplitude, marchés de la source | 10774 | +0,022 % | 0,249 % | -0,269 % | -2,4 | -0,328 % | -3,2 | -5,2 % | -8,9 % | -2,8 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, tous les marchés | 10774 | +0,022 % | 0,249 % | -0,269 % | -2,4 | -0,328 % | -3,2 | -5,2 % | -8,9 % | -2,8 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, matières premières | 895 | -0,245 % | 0,259 % | -0,532 % | -3,1 | -0,632 % | -2,9 | -9,4 % | -13,4 % | -4,5 | perd même sans frais |
| objectif à 2 fois l'amplitude, crypto | 2803 | +0,200 % | 0,502 % | -0,375 % | -0,8 | -0,415 % | -1,8 | -6,0 % | -16,5 % | -0,7 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, devises | 2079 | -0,028 % | 0,017 % | -0,100 % | -3,4 | -0,060 % | -1,7 | -2,4 % | -1,6 % | -3,9 | perd même sans frais |
| objectif à 2 fois l'amplitude, indices | 1789 | +0,083 % | 0,045 % | -0,044 % | -0,6 | +0,009 % | +0,1 | -0,9 % | +0,2 % | -1,1 | ne tient pas |
| objectif à 2 fois l'amplitude, actions | 3208 | -0,060 % | 0,290 % | -0,379 % | -2,2 | -0,453 % | -2,3 | -7,3 % | -10,6 % | -2,7 | perd même sans frais |
| objectif à 1 fois l'amplitude, MU (un des trois meilleurs marchés à la sélection) | 319 | +0,236 % | 0,070 % | +0,459 % | +1,8 | -0,447 % | -1,0 | +12,1 % | -12,8 % | +0,7 | ne tient pas |
| objectif à 1 fois l'amplitude, BCHUSD (un des trois meilleurs marchés à la sélection) | 454 | +0,414 % | 0,501 % | +0,666 % | +1,3 | -1,130 % | -2,7 | +31,1 % | -58,4 % | -0,2 | ne tient pas |
| objectif à 1 fois l'amplitude, J225 (un des trois meilleurs marchés à la sélection) | 312 | +0,235 % | 0,016 % | +0,147 % | +1,3 | +0,250 % | +1,4 | +3,7 % | +7,4 % | +1,6 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| objectif à 1 fois l'amplitude, marchés de la source | 2068 | +0,065 % | 0,093 % | +0,002 % | +0,0 | -0,196 % | -1,0 | +0,1 % | -5,5 % | -1,2 | ne tient pas |
| objectif à 1 fois l'amplitude, tous les marchés | 2068 | +0,065 % | 0,093 % | +0,002 % | +0,0 | -0,196 % | -1,0 | +0,1 % | -5,5 % | -1,2 | ne tient pas |
| objectif à 1 fois l'amplitude, matières premières | 335 | -0,331 % | 0,085 % | -0,099 % | -0,5 | -1,140 % | -2,5 | -2,8 % | -34,7 % | -2,3 | perd même sans frais |
| objectif à 1 fois l'amplitude, crypto | 317 | +0,070 % | 0,105 % | -0,200 % | -0,8 | +0,139 % | +0,4 | -10,5 % | +8,0 % | -0,5 | ne tient pas |
| objectif à 1 fois l'amplitude, devises | 279 | -0,004 % | 0,051 % | -0,058 % | -1,0 | -0,113 % | -1,9 | -1,8 % | -3,9 % | -1,8 | perd même sans frais |
| objectif à 1 fois l'amplitude, indices | 545 | -0,119 % | 0,015 % | -0,120 % | -1,0 | -0,291 % | -2,7 | -2,9 % | -6,5 % | -2,5 | perd même sans frais |
| objectif à 1 fois l'amplitude, actions | 592 | +0,487 % | 0,181 % | +0,295 % | +1,1 | +0,241 % | +0,4 | +7,8 % | +5,9 % | +0,6 | positive, sous la barre |
| objectif à 2 fois l'amplitude, marchés de la source | 1782 | +0,019 % | 0,091 % | -0,141 % | -1,0 | -0,120 % | -0,5 | -3,5 % | -2,8 % | -1,9 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, tous les marchés | 1782 | +0,019 % | 0,091 % | -0,141 % | -1,0 | -0,120 % | -0,5 | -3,5 % | -2,8 % | -1,9 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, matières premières | 288 | -0,307 % | 0,084 % | -0,021 % | -0,1 | -1,276 % | -2,1 | -0,5 % | -33,9 % | -1,6 | perd même sans frais |
| objectif à 2 fois l'amplitude, crypto | 268 | -0,102 % | 0,104 % | -0,615 % | -1,8 | +0,332 % | +0,5 | -27,7 % | +16,3 % | -1,2 | ne tient pas |
| objectif à 2 fois l'amplitude, devises | 221 | -0,087 % | 0,051 % | -0,206 % | -2,7 | -0,135 % | -1,4 | -5,3 % | -3,4 % | -3,2 | perd même sans frais |
| objectif à 2 fois l'amplitude, indices | 493 | -0,105 % | 0,015 % | -0,151 % | -1,1 | -0,274 % | -2,1 | -3,3 % | -5,6 % | -2,7 | perd même sans frais |
| objectif à 2 fois l'amplitude, actions | 512 | +0,430 % | 0,180 % | +0,066 % | +0,2 | +0,512 % | +0,7 | +1,5 % | +10,9 % | -0,1 | positive, sous la barre |
| objectif à 1 fois l'amplitude, TSLA (un des trois meilleurs marchés à la sélection) | 74 | +1,379 % | 0,067 % | +1,987 % | +2,7 | -0,180 % | -0,2 | +50,6 % | -4,9 % | +2,2 | ne tient pas |
| objectif à 2 fois l'amplitude, MSTR (un des trois meilleurs marchés à la sélection) | 60 | +2,823 % | 0,270 % | +3,666 % | +2,2 | +0,058 % | +0,0 | +78,1 % | +1,4 % | +1,9 | positive, sous la barre |
| objectif à 2 fois l'amplitude, GOLD (un des trois meilleurs marchés à la sélection) | 84 | +0,460 % | 0,018 % | +0,416 % | +1,7 | +0,356 % | +0,6 | +12,8 % | +9,9 % | +1,3 | positive, sous la barre |

### Bougies japonaises avec filtre de tendance

Source : Thomas Bulkowski (ThePatternSite, Encyclopedia of Candlestick Charts) (https://thepatternsite.com/BullEngulfing.html). Avalement haussier : retournement à la hausse dans 63 % des cas, 84e sur 103 figures pour la performance. Marteau (https://thepatternsite.com/Hammer.html) : 60 % des cas, « pas loin du hasard », 65e sur 103.

Règle codée : classique ajouté, définitions lues en ligne le 15 décembre 2026. Avalement haussier (Bulkowski) : une bougie noire puis une bougie blanche qui ouvre sous la clôture de la noire et clôture au-dessus de son ouverture, après une baisse. Son conseil : seulement quand la tendance de fond monte. Ligne principale : la clôture de la bougie noire est sous sa moyenne 10 jours (la baisse) et celle de la blanche au-dessus de la moyenne 200 jours (la tendance de fond) ; achat à la clôture, vente 10 jours plus tard, l'horizon des statistiques de Bulkowski, sans stop. Ensuite : avec un stop au plus bas de la figure (convention usuelle) ; sans la moyenne 200 jours ; le marteau (corps non nul, ombre basse d'au moins 2 fois le corps, ombre haute d'au plus 10 % de la bougie, clôture de la veille sous sa moyenne 10 jours) ; l'avalement baissier, miroir vendu sous la moyenne 200 jours. Bulkowski ne publie pas sa mesure de la tendance : les moyennes 10 et 200 jours et le seuil de 10 % sont des conventions, pas les siennes. Sur un marché coté jour et nuit, l'ouverture colle à la clôture de la veille et « ouvrir sous la clôture » ne tient qu'à un souffle.

Relecture de la source : définitions et pourcentages lus sur les pages ; ses statistiques comptent une clôture au-dessus de la figure, pas un résultat de trade.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, marchés de la source | 192 | +1,758 % | 0,296 % | +2,571 % | +2,1 | -0,196 % | -0,1 | +4,8 % | -0,7 % | -2,1 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, tous les marchés | 860 | +0,976 % | 0,094 % | +1,201 % | +2,0 | -0,137 % | -0,3 | +3,0 % | -0,6 % | -1,7 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, matières premières | 120 | +0,238 % | 0,068 % | +0,138 % | +0,1 | -0,374 % | -0,3 | +0,4 % | -1,1 % | -0,7 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, crypto | 119 | +2,814 % | 0,076 % | +3,979 % | +1,6 | -0,543 % | -0,4 | +22,7 % | -3,5 % | -0,1 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, devises | 124 | +0,061 % | 0,008 % | -0,194 % | -1,0 | +0,105 % | +0,6 | -0,6 % | +0,5 % | -0,7 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, indices | 305 | +0,428 % | 0,019 % | +0,207 % | +0,5 | +0,002 % | +0,0 | +0,5 % | +0,0 % | -1,4 | positive, sous la barre |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, actions | 192 | +1,758 % | 0,296 % | +2,571 % | +2,1 | -0,196 % | -0,1 | +4,8 % | -0,7 % | -2,1 | ne tient pas |
| le même, stop au plus bas de la figure, marchés de la source | 202 | +0,994 % | 0,288 % | +2,249 % | +2,4 | -1,098 % | -1,1 | +4,3 % | -3,9 % | -2,6 | ne tient pas |
| le même, stop au plus bas de la figure, tous les marchés | 954 | +0,581 % | 0,090 % | +0,990 % | +2,6 | -0,429 % | -1,3 | +2,7 % | -2,0 % | -2,2 | ne tient pas |
| le même, stop au plus bas de la figure, matières premières | 136 | +0,316 % | 0,069 % | +0,429 % | +0,6 | -0,417 % | -0,5 | +1,3 % | -1,3 % | -0,4 | ne tient pas |
| le même, stop au plus bas de la figure, crypto | 131 | +1,731 % | 0,076 % | +2,725 % | +1,5 | -0,705 % | -0,7 | +16,9 % | -5,2 % | -0,3 | ne tient pas |
| le même, stop au plus bas de la figure, devises | 149 | -0,017 % | 0,008 % | -0,121 % | -1,0 | -0,054 % | -0,4 | -0,4 % | -0,3 % | -1,2 | perd même sans frais |
| le même, stop au plus bas de la figure, indices | 336 | +0,255 % | 0,020 % | +0,220 % | +0,8 | -0,107 % | -0,6 | +0,6 % | -0,6 % | -1,6 | ne tient pas |
| le même, stop au plus bas de la figure, actions | 202 | +0,994 % | 0,288 % | +2,249 % | +2,4 | -1,098 % | -1,1 | +4,3 % | -3,9 % | -2,6 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, marchés de la source | 325 | +2,143 % | 0,292 % | +2,036 % | +1,7 | +0,892 % | +0,7 | +5,8 % | +4,3 % | -1,2 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, tous les marchés | 1526 | +0,901 % | 0,094 % | +0,676 % | +1,3 | +0,224 % | +0,5 | +3,1 % | +1,4 % | -1,7 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, matières premières | 268 | +0,193 % | 0,078 % | +0,162 % | +0,3 | -0,581 % | -0,7 | +0,9 % | -3,6 % | -1,1 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, crypto | 222 | +2,066 % | 0,076 % | +1,867 % | +1,2 | +0,570 % | +0,5 | +16,9 % | +6,3 % | -1,0 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, devises | 238 | -0,009 % | 0,008 % | -0,158 % | -1,3 | -0,077 % | -0,5 | -1,0 % | -0,6 % | -1,5 | perd même sans frais |
| avalement haussier sans la moyenne 200 jours, indices | 473 | +0,360 % | 0,019 % | -0,020 % | -0,0 | +0,102 % | +0,3 | -0,1 % | +0,6 % | -1,0 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, actions | 325 | +2,143 % | 0,292 % | +2,036 % | +1,7 | +0,892 % | +0,7 | +5,8 % | +4,3 % | -1,2 | positive, sous la barre |
| marteau après une baisse, tendance de fond haussière, marchés de la source | 124 | +2,018 % | 0,256 % | +0,776 % | +0,4 | +2,403 % | +1,0 | +1,0 % | +4,3 % | -1,0 | positive, sous la barre |
| marteau après une baisse, tendance de fond haussière, tous les marchés | 451 | +1,376 % | 0,099 % | +1,058 % | +1,5 | +0,804 % | +1,0 | +1,5 % | +1,6 % | -0,7 | positive, sous la barre |
| marteau après une baisse, tendance de fond haussière, matières premières | 55 | +1,650 % | 0,081 % | +2,165 % | +1,8 | -0,174 % | -0,1 | +3,0 % | -0,2 % | +0,8 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, crypto | 58 | +3,542 % | 0,076 % | +4,098 % | +1,7 | +1,195 % | +0,4 | +11,2 % | +4,1 % | +0,3 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, devises | 32 | -0,548 % | 0,008 % | -1,249 % | -1,2 | -0,440 % | -1,6 | -0,5 % | -1,2 % | -2,0 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, indices | 182 | +0,504 % | 0,020 % | +0,167 % | +0,4 | +0,181 % | +0,4 | +0,3 % | +0,4 % | -0,8 | positive, sous la barre |
| marteau après une baisse, tendance de fond haussière, actions | 124 | +2,018 % | 0,256 % | +0,776 % | +0,4 | +2,403 % | +1,0 | +1,0 % | +4,3 % | -1,0 | positive, sous la barre |
| avalement baissier après une hausse, sous la moyenne 200 jours, marchés de la source | 114 | -2,540 % | 0,254 % | -2,077 % | -1,1 | -3,648 % | -1,4 | -2,3 % | -6,1 % | -0,6 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, tous les marchés | 514 | -0,881 % | 0,093 % | -0,308 % | -0,5 | -2,434 % | -2,2 | -0,6 % | -4,4 % | -0,3 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, matières premières | 126 | -0,789 % | 0,082 % | +0,056 % | +0,1 | -2,674 % | -2,2 | +0,1 % | -8,8 % | -0,8 | ne tient pas |
| avalement baissier après une hausse, sous la moyenne 200 jours, crypto | 63 | -1,308 % | 0,076 % | -0,545 % | -0,2 | -2,196 % | -0,9 | -1,4 % | -12,4 % | +0,4 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, devises | 88 | +0,070 % | 0,008 % | -0,017 % | -0,1 | -0,428 % | -1,1 | -0,1 % | -0,9 % | -0,7 | perd, mangée par les frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, indices | 123 | +0,102 % | 0,023 % | +0,391 % | +0,5 | -1,210 % | -1,1 | +0,7 % | -0,9 % | +0,6 | ne tient pas |
| avalement baissier après une hausse, sous la moyenne 200 jours, actions | 114 | -2,540 % | 0,254 % | -2,077 % | -1,1 | -3,648 % | -1,4 | -2,3 % | -6,1 % | -0,6 | perd même sans frais |
| avalement haussier sans la moyenne 200 jours, AMD (un des trois meilleurs marchés à la sélection) | 51 | +3,478 % | 0,093 % | +3,971 % | +1,9 | +0,897 % | +0,3 | +18,0 % | +4,1 % | +0,4 | positive, sous la barre |
| le même, stop au plus bas de la figure, SHOP (un des trois meilleurs marchés à la sélection) | 48 | +3,266 % | 0,675 % | +2,074 % | +1,6 | +3,033 % | +1,2 | +13,1 % | +16,4 % | +0,7 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, GOLD (un des trois meilleurs marchés à la sélection) | 73 | +0,819 % | 0,011 % | +0,572 % | +1,4 | +0,673 % | +0,7 | +4,0 % | +3,1 % | +0,6 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, marchés de la source | 340 | +0,751 % | 0,271 % | -0,164 % | -0,3 | +0,565 % | +0,7 | -0,3 % | +1,7 % | -3,0 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, tous les marchés | 1236 | +0,348 % | 0,229 % | +0,046 % | +0,1 | -0,483 % | -1,0 | +0,1 % | -1,9 % | -3,7 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, matières premières | 132 | +0,233 % | 0,292 % | -0,836 % | -0,8 | +0,752 % | +0,9 | -2,8 % | +2,4 % | -0,9 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, crypto | 278 | +0,237 % | 0,500 % | +0,874 % | +0,3 | -1,841 % | -1,2 | +1,2 % | -8,8 % | -2,9 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, devises | 245 | +0,029 % | 0,016 % | -0,060 % | -0,4 | -0,150 % | -0,9 | -0,2 % | -0,6 % | -1,2 | perd, mangée par les frais |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, indices | 241 | +0,294 % | 0,041 % | +0,458 % | +1,5 | -0,543 % | -1,7 | +1,1 % | -2,5 % | -1,9 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, actions | 340 | +0,751 % | 0,271 % | -0,164 % | -0,3 | +0,565 % | +0,7 | -0,3 % | +1,7 % | -3,0 | ne tient pas |
| le même, stop au plus bas de la figure, marchés de la source | 376 | -0,169 % | 0,273 % | -0,752 % | -1,3 | -0,505 % | -0,8 | -1,6 % | -1,8 % | -4,2 | perd même sans frais |
| le même, stop au plus bas de la figure, tous les marchés | 1350 | +0,207 % | 0,228 % | +0,055 % | +0,1 | -0,491 % | -1,4 | +0,1 % | -2,1 % | -3,7 | ne tient pas |
| le même, stop au plus bas de la figure, matières premières | 139 | +0,587 % | 0,276 % | -0,319 % | -0,6 | +1,044 % | +2,2 | -1,1 % | +3,5 % | -0,2 | ne tient pas |
| le même, stop au plus bas de la figure, crypto | 302 | +0,751 % | 0,501 % | +1,790 % | +0,7 | -1,167 % | -1,2 | +2,8 % | -6,0 % | -2,1 | ne tient pas |
| le même, stop au plus bas de la figure, devises | 273 | +0,053 % | 0,016 % | -0,014 % | -0,1 | -0,048 % | -0,4 | -0,0 % | -0,2 % | -0,6 | perd, mangée par les frais |
| le même, stop au plus bas de la figure, indices | 260 | +0,077 % | 0,041 % | +0,194 % | +0,8 | -0,466 % | -2,0 | +0,5 % | -2,4 % | -2,5 | ne tient pas |
| le même, stop au plus bas de la figure, actions | 376 | -0,169 % | 0,273 % | -0,752 % | -1,3 | -0,505 % | -0,8 | -1,6 % | -1,8 % | -4,2 | perd même sans frais |
| avalement haussier sans la moyenne 200 jours, marchés de la source | 606 | +2,918 % | 0,329 % | +3,423 % | +0,8 | +0,236 % | +0,3 | +12,7 % | +1,1 % | +0,2 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, tous les marchés | 2525 | +1,066 % | 0,266 % | +1,040 % | +0,8 | -0,322 % | -0,7 | +4,5 % | -2,2 % | -1,2 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, matières premières | 284 | +0,398 % | 0,299 % | -0,039 % | -0,1 | -0,226 % | -0,4 | -0,2 % | -1,7 % | -0,8 | perd, mangée par les frais |
| avalement haussier sans la moyenne 200 jours, crypto | 719 | +0,867 % | 0,502 % | +0,488 % | +0,3 | -0,838 % | -0,7 | +2,2 % | -8,6 % | -3,2 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, devises | 521 | -0,043 % | 0,016 % | -0,290 % | -2,8 | +0,015 % | +0,1 | -1,7 % | +0,1 % | -2,3 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, indices | 395 | +0,531 % | 0,045 % | +0,493 % | +1,2 | -0,295 % | -1,0 | +2,1 % | -1,7 % | -0,5 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, actions | 606 | +2,918 % | 0,329 % | +3,423 % | +0,8 | +0,236 % | +0,3 | +12,7 % | +1,1 % | +0,2 | positive, sous la barre |
| marteau après une baisse, tendance de fond haussière, marchés de la source | 222 | -0,019 % | 0,255 % | -0,673 % | -0,6 | -0,459 % | -0,4 | -1,0 % | -0,8 % | -2,8 | perd même sans frais |
| marteau après une baisse, tendance de fond haussière, tous les marchés | 613 | -0,446 % | 0,235 % | -0,598 % | -0,8 | -1,538 % | -1,8 | -0,7 % | -2,8 % | -4,4 | perd même sans frais |
| marteau après une baisse, tendance de fond haussière, matières premières | 40 | -1,818 % | 0,290 % | -2,638 % | -1,5 | -1,969 % | -1,7 | -2,3 % | -2,8 % | -2,4 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, crypto | 140 | -2,187 % | 0,494 % | -1,767 % | -0,6 | -4,102 % | -1,8 | -1,2 % | -10,2 % | -3,8 | perd même sans frais |
| marteau après une baisse, tendance de fond haussière, devises | 64 | +0,209 % | 0,015 % | +0,027 % | +0,1 | +0,137 % | +0,6 | +0,0 % | +0,2 % | +0,3 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, indices | 147 | +0,657 % | 0,040 % | +0,468 % | +1,4 | +0,081 % | +0,2 | +0,9 % | +0,2 % | -0,3 | positive, sous la barre |
| marteau après une baisse, tendance de fond haussière, actions | 222 | -0,019 % | 0,255 % | -0,673 % | -0,6 | -0,459 % | -0,4 | -1,0 % | -0,8 % | -2,8 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, marchés de la source | 201 | -0,312 % | 0,379 % | -1,130 % | -0,7 | +0,149 % | +0,1 | -1,6 % | +0,2 % | +0,9 | ne tient pas |
| avalement baissier après une hausse, sous la moyenne 200 jours, tous les marchés | 1057 | -0,234 % | 0,298 % | -0,621 % | -1,0 | -0,537 % | -0,7 | -1,3 % | -1,5 % | +1,3 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, matières premières | 129 | +0,239 % | 0,326 % | -0,378 % | -0,5 | -0,064 % | -0,1 | -1,0 % | -0,2 % | -0,1 | perd, mangée par les frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, crypto | 371 | -0,365 % | 0,501 % | -0,856 % | -0,4 | -0,873 % | -0,7 | -1,9 % | -4,8 % | +1,3 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, devises | 225 | -0,272 % | 0,017 % | -0,454 % | -2,1 | -0,462 % | -2,8 | -1,3 % | -1,3 % | -3,0 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, indices | 131 | -0,146 % | 0,050 % | -0,035 % | -0,1 | -0,846 % | -1,1 | -0,1 % | -0,8 % | +0,0 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, actions | 201 | -0,312 % | 0,379 % | -1,130 % | -0,7 | +0,149 % | +0,1 | -1,6 % | +0,2 % | +0,9 | ne tient pas |
| le même, stop au plus bas de la figure, LTCUSD (un des trois meilleurs marchés à la sélection) | 53 | +3,996 % | 0,510 % | +4,487 % | +1,4 | -0,603 % | -0,2 | +24,9 % | -2,4 % | -1,6 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, J225 (un des trois meilleurs marchés à la sélection) | 71 | +0,914 % | 0,016 % | +0,901 % | +1,3 | -0,061 % | -0,1 | +6,1 % | -0,4 % | +0,2 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, MSFT (un des trois meilleurs marchés à la sélection) | 43 | +1,624 % | 0,103 % | +0,972 % | +1,2 | +1,869 % | +2,0 | +4,0 % | +6,0 % | +0,5 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, marchés de la source | 41 | -1,663 % | 0,143 % | -0,569 % | -0,2 | -4,331 % | -1,5 | -1,5 % | -10,8 % | -2,2 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, tous les marchés | 161 | -0,370 % | 0,071 % | -0,161 % | -0,1 | -1,724 % | -1,5 | -0,5 % | -5,0 % | -2,2 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, matières premières | 20 | +2,653 % | 0,089 % | +1,397 % | +1,0 | +6,166 % | +1,0 | +4,8 % | +18,8 % | +0,4 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, crypto | 25 | -1,477 % | 0,058 % | -1,003 % | -0,4 | -6,768 % | -2,2 | -9,9 % | -67,7 % | -1,5 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, devises | 25 | -0,007 % | 0,062 % | -0,135 % | -0,4 | -0,253 % | -0,8 | -0,6 % | -1,0 % | -1,1 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, indices | 50 | -0,149 % | 0,015 % | -0,106 % | -0,1 | -0,829 % | -1,3 | -0,3 % | -3,5 % | -1,9 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, actions | 41 | -1,663 % | 0,143 % | -0,569 % | -0,2 | -4,331 % | -1,5 | -1,5 % | -10,8 % | -2,2 | trop peu de trades |
| le même, stop au plus bas de la figure, marchés de la source | 46 | -1,842 % | 0,139 % | -0,851 % | -0,5 | -3,837 % | -2,2 | -2,5 % | -11,2 % | -3,0 | trop peu de trades |
| le même, stop au plus bas de la figure, tous les marchés | 180 | -0,426 % | 0,070 % | -0,250 % | -0,3 | -1,299 % | -1,7 | -0,9 % | -4,3 % | -2,2 | perd même sans frais |
| le même, stop au plus bas de la figure, matières premières | 21 | +2,192 % | 0,092 % | +0,600 % | +0,4 | +7,662 % | +1,7 | +2,2 % | +23,3 % | +0,5 | trop peu de trades |
| le même, stop au plus bas de la figure, crypto | 26 | -0,789 % | 0,060 % | -0,769 % | -0,4 | -2,417 % | -6,5 | -7,6 % | -29,0 % | -1,1 | trop peu de trades |
| le même, stop au plus bas de la figure, devises | 31 | -0,080 % | 0,058 % | -0,236 % | -0,9 | -0,182 % | -0,9 | -1,2 % | -0,9 % | -1,6 | trop peu de trades |
| le même, stop au plus bas de la figure, indices | 56 | -0,266 % | 0,014 % | +0,170 % | +0,3 | -1,055 % | -2,3 | +0,5 % | -5,0 % | -2,0 | trop peu de trades |
| le même, stop au plus bas de la figure, actions | 46 | -1,842 % | 0,139 % | -0,851 % | -0,5 | -3,837 % | -2,2 | -2,5 % | -11,2 % | -3,0 | trop peu de trades |
| avalement haussier sans la moyenne 200 jours, marchés de la source | 77 | -0,375 % | 0,179 % | +0,229 % | +0,1 | -2,350 % | -0,8 | +0,7 % | -11,3 % | -1,6 | trop peu de trades |
| avalement haussier sans la moyenne 200 jours, tous les marchés | 340 | -0,017 % | 0,090 % | -0,079 % | -0,1 | -1,094 % | -0,9 | -0,4 % | -5,8 % | -1,9 | perd même sans frais |
| avalement haussier sans la moyenne 200 jours, matières premières | 57 | +0,993 % | 0,092 % | +0,638 % | +0,8 | +0,829 % | +0,3 | +3,5 % | +3,9 % | -0,2 | trop peu de trades |
| avalement haussier sans la moyenne 200 jours, crypto | 75 | -0,763 % | 0,095 % | -1,431 % | -0,9 | -1,561 % | -0,6 | -17,9 % | -23,1 % | -1,2 | perd même sans frais |
| avalement haussier sans la moyenne 200 jours, devises | 57 | -0,062 % | 0,054 % | -0,124 % | -0,6 | -0,437 % | -1,7 | -0,8 % | -3,1 % | -1,8 | trop peu de trades |
| avalement haussier sans la moyenne 200 jours, indices | 74 | +0,367 % | 0,017 % | +0,410 % | +0,9 | -0,624 % | -1,0 | +1,3 % | -2,6 % | -1,1 | trop peu de trades |
| avalement haussier sans la moyenne 200 jours, actions | 77 | -0,375 % | 0,179 % | +0,229 % | +0,1 | -2,350 % | -0,8 | +0,7 % | -11,3 % | -1,6 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, marchés de la source | 21 | +1,736 % | 0,147 % | +4,920 % | +0,6 | -6,020 % | -1,8 | +9,4 % | -7,3 % | -0,2 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, tous les marchés | 97 | +0,163 % | 0,067 % | +0,692 % | +0,3 | -2,082 % | -1,7 | +1,5 % | -3,4 % | -0,8 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, matières premières | 12 | -0,686 % | 0,120 % | +2,006 % | +0,7 | -5,257 % | -1,0 | +4,9 % | -14,2 % | -0,9 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, crypto | 11 | -4,424 % | 0,086 % | -5,238 % | -1,3 | -4,644 % | n. d. | -26,7 % | -18,6 % | -1,7 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, devises | 7 | +0,290 % | 0,048 % | +0,164 % | +0,5 | +0,040 % | n. d. | +0,3 % | +0,1 % | +0,2 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, indices | 46 | +0,745 % | 0,014 % | +0,278 % | +0,4 | +0,688 % | +1,2 | +1,0 % | +2,1 % | -0,2 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, actions | 21 | +1,736 % | 0,147 % | +4,920 % | +0,6 | -6,020 % | -1,8 | +9,4 % | -7,3 % | -0,2 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, marchés de la source | 22 | +2,348 % | 0,150 % | +5,255 % | +0,9 | +0,451 % | +0,3 | +5,3 % | +1,3 % | +1,0 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, tous les marchés | 99 | -0,452 % | 0,094 % | -1,328 % | -0,8 | +0,084 % | +0,1 | -2,4 % | +0,2 % | -0,5 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, matières premières | 26 | -1,225 % | 0,094 % | +0,604 % | +0,2 | -2,996 % | -1,0 | +1,4 % | -13,7 % | -0,6 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, crypto | 26 | -2,491 % | 0,102 % | -6,951 % | -1,6 | +3,349 % | +0,9 | -40,2 % | +31,6 % | -0,9 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, devises | 17 | -0,182 % | 0,047 % | -0,423 % | -0,9 | -0,367 % | -0,8 | -1,2 % | -2,1 % | -1,2 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, indices | 8 | +0,420 % | 0,016 % | -0,950 % | -0,8 | +4,465 % | n. d. | -2,1 % | +8,9 % | +0,6 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, actions | 22 | +2,348 % | 0,150 % | +5,255 % | +0,9 | +0,451 % | +0,3 | +5,3 % | +1,3 % | +1,0 | trop peu de trades |

### Trou de 9 h 30 : entrée au milieu du trou, objectif à 4 fois le risque (bougies d'une minute)

Source : Craig Percoco (YouTube, « My SIMPLE 9:30AM Open Scalping Strategy [300 Trade Backtest] »), règles transcrites et rejouées par Trader's Second Brain (https://traderssecondbrain.com/strategies/9-30-open-fair-value-gap-scalp-nasdaq). Trader's Second Brain, contrat Micro Nasdaq-100, trois dernières années : 698 trades (environ 4,5 par semaine), 31 % de gagnants, facteur de profit 1,19, +64 %, pire baisse -15,3 %, gain annuel en recul (+25,5, +21,7 puis +16,9 milliers de dollars). Tient aussi sur Alphabet, Nvidia, Amazon et le Russell 2000 : 5 marchés sur 34.

Règle codée : heure de New York. Après l'ouverture de 9 h 30, le premier trou de trois bougies dans le sens du départ : à la hausse, le bas de la troisième bougie est au-dessus du haut de la première ; à la baisse, le miroir. Ordre à cours limité au milieu du trou, stop au bas de la bougie du milieu (à son haut pour une vente), objectif à 4 fois le risque, un trade par jour. Nos lectures, que la source ne tranche pas : les trois bougies se suivent sans coupure et tiennent entre 9 h 30 et 10 h ; « sens du départ » : la troisième bougie clôture au-dessus (achat) ou au-dessous (vente) de l'ouverture de 9 h 30, un trou dans l'autre sens est ignoré et le suivant attendu ; l'ordre reste posé jusqu'à la fin de la séance ; sans stop ni objectif touché, sortie à la clôture de 16 h. L'invalidation « trou entièrement comblé avant l'entrée » ne peut pas jouer avec un ordre posé d'avance : le cours passe par le milieu avant de combler le trou. Les conditions de la vidéo absentes du test de Trader's Second Brain (niveaux tracés avant 9 h 30, changement de caractère, gestion à la cassure de structure) ne sont pas codées. La source ne dit pas la taille des bougies de son test principal (la vidéo parle de 1 ou 5 minutes ; la page dit seulement que son application rejoue la règle en 1 et 15 minutes) : la règle est jouée en bougies d'une minute et de 5 minutes (deux fiches) ; trois bougies de 15 minutes ne tiennent pas dans la première demi-heure. Le moteur annule un trade dont le stop est à moins de 3 écarts achat-vente : avec un stop d'une seule bougie, des jours sautent. Les jours fériés de la bourse de New York sont retirés, les séances écourtées à 13 h sont jouées comme les autres. US 500, Wall Street 30, Russell 2000 et Nvidia : contrôles.

Relecture de la source : règles, invalidations et tableau par marché relus sur la page de Trader's Second Brain le 15 décembre 2026 ; la vidéo n'a pas été ouverte ; taille des bougies, frais et dates du test non publiés.

Pas encore mesurée sur ces cours.

### Trou de 9 h 30 : entrée au milieu du trou, objectif à 4 fois le risque (bougies de 5 minutes)

Source : Craig Percoco (YouTube, « My SIMPLE 9:30AM Open Scalping Strategy [300 Trade Backtest] »), règles transcrites et rejouées par Trader's Second Brain (https://traderssecondbrain.com/strategies/9-30-open-fair-value-gap-scalp-nasdaq). Trader's Second Brain, contrat Micro Nasdaq-100, trois dernières années : 698 trades (environ 4,5 par semaine), 31 % de gagnants, facteur de profit 1,19, +64 %, pire baisse -15,3 %, gain annuel en recul (+25,5, +21,7 puis +16,9 milliers de dollars). Tient aussi sur Alphabet, Nvidia, Amazon et le Russell 2000 : 5 marchés sur 34.

Règle codée : heure de New York. Après l'ouverture de 9 h 30, le premier trou de trois bougies dans le sens du départ : à la hausse, le bas de la troisième bougie est au-dessus du haut de la première ; à la baisse, le miroir. Ordre à cours limité au milieu du trou, stop au bas de la bougie du milieu (à son haut pour une vente), objectif à 4 fois le risque, un trade par jour. Nos lectures, que la source ne tranche pas : les trois bougies se suivent sans coupure et tiennent entre 9 h 30 et 10 h ; « sens du départ » : la troisième bougie clôture au-dessus (achat) ou au-dessous (vente) de l'ouverture de 9 h 30, un trou dans l'autre sens est ignoré et le suivant attendu ; l'ordre reste posé jusqu'à la fin de la séance ; sans stop ni objectif touché, sortie à la clôture de 16 h. L'invalidation « trou entièrement comblé avant l'entrée » ne peut pas jouer avec un ordre posé d'avance : le cours passe par le milieu avant de combler le trou. Les conditions de la vidéo absentes du test de Trader's Second Brain (niveaux tracés avant 9 h 30, changement de caractère, gestion à la cassure de structure) ne sont pas codées. La source ne dit pas la taille des bougies de son test principal (la vidéo parle de 1 ou 5 minutes ; la page dit seulement que son application rejoue la règle en 1 et 15 minutes) : la règle est jouée en bougies d'une minute et de 5 minutes (deux fiches) ; trois bougies de 15 minutes ne tiennent pas dans la première demi-heure. Le moteur annule un trade dont le stop est à moins de 3 écarts achat-vente : avec un stop d'une seule bougie, des jours sautent. Les jours fériés de la bourse de New York sont retirés, les séances écourtées à 13 h sont jouées comme les autres. US 500, Wall Street 30, Russell 2000 et Nvidia : contrôles.

Relecture de la source : règles, invalidations et tableau par marché relus sur la page de Trader's Second Brain le 15 décembre 2026 ; la vidéo n'a pas été ouverte ; taille des bougies, frais et dates du test non publiés.

Pas encore mesurée sur ces cours.

### Tendance VWAP de Zarattini et Aziz : acheteur au-dessus du VWAP de la séance, vendeur dessous

Source : Carlo Zarattini (Concretum) et Andrew Aziz (Bear Bull Traders), article SSRN 4631351 (2023) (https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/). QQQ, janvier 2018 à septembre 2023, « net de commissions », sans écart achat-vente : +671 %, Sharpe 2,1, pire baisse 9,4 % (le QQQ gardé : +126 %). Réplication publique sur QuantConnect, même période, sans écart : +593 %, Sharpe 1,75, 24 387 ordres, 17 % de gagnants ; son auteur parle d'un Sharpe d'environ 0,7 hors échantillon et d'un coût d'équilibre sous 1 point de base par aller-retour.

Règle codée : séance de 9 h 30 à 16 h, heure de New York (9 h à 17 h 30 pour l'Allemagne 40). VWAP : moyenne du cours typique (haut + bas + clôture) / 3 des bougies de la séance, repartie de zéro à l'ouverture, pesée par le volume. La première bougie est sautée. Ensuite, à chaque clôture de bougie : au-dessus du VWAP, acheteur ; dessous, vendeur ; exécution à l'ouverture de la bougie suivante, position retournée à chaque croisement, sans stop. À la minute, bougies d'une minute, à plat à 15 h 59 (une minute avant la clôture). En bougies de 30 minutes : la même règle, donc bien plus lente, à plat à la clôture. Ce qui s'écarte : l'article n'a pas été lu, la taille des bougies, la minute d'attente et la sortie à 15 h 59 viennent du code de la réplication ; le volume est celui du courtier (un nombre de cotations), pas celui de la bourse, d'où la variante sans pondération ; rien n'est comparable aux chiffres de l'article. Bande morte : un réplicateur n'entre pas tant que le cours est trop près du VWAP, sans publier la distance ; 0,1 % est notre réglage (au-delà, on se place ; dedans, on garde la position). Les jours où la bourse est fermée sont retirés (le courtier cote quand même l'indice) ; les séances écourtées à 13 h, trois par an à New York, sont jouées jusqu'au bout. US 500 et Allemagne 40 : extensions.

Relecture de la source : chiffres conformes aux pages des auteurs ; règle relue dans le code de la réplication QuantConnect le 15 décembre 2026 (une minute, cours typique pesé par le volume, première bougie sautée, exécution à l'ouverture suivante, à plat une minute avant la clôture, pas de bande morte) ; le PDF de l'article n'a pas été lu.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| VWAP pesé par le volume du courtier, marchés de la source | 1972 | +0,000 % | 0,008 % | -0,014 % | -0,9 | +0,004 % | +0,2 | -9,4 % | +3,0 % | -1,0 | ne tient pas |
| VWAP pesé par le volume du courtier, tous les marchés | 6327 | +0,008 % | 0,008 % | +0,001 % | +0,1 | +0,000 % | +0,0 | +0,6 % | +0,1 % | -0,2 | positive, sous la barre |
| VWAP pesé par le volume du courtier, indices | 6327 | +0,008 % | 0,008 % | +0,001 % | +0,1 | +0,000 % | +0,0 | +0,6 % | +0,1 % | -0,2 | positive, sous la barre |
| sans pondération, marchés de la source | 2009 | -0,003 % | 0,008 % | -0,015 % | -1,1 | -0,001 % | -0,0 | -10,6 % | -0,4 % | -1,2 | perd même sans frais |
| sans pondération, tous les marchés | 6621 | +0,007 % | 0,008 % | -0,000 % | -0,0 | -0,001 % | -0,1 | -0,1 % | -0,7 % | -0,4 | perd, mangée par les frais |
| sans pondération, indices | 6621 | +0,007 % | 0,008 % | -0,000 % | -0,0 | -0,001 % | -0,1 | -0,1 % | -0,7 % | -0,4 | perd, mangée par les frais |
| bande morte de 0,1 % autour du VWAP (notre réglage), marchés de la source | 1260 | +0,007 % | 0,008 % | -0,009 % | -0,4 | +0,015 % | +0,5 | -3,9 % | +6,3 % | -0,3 | ne tient pas |
| bande morte de 0,1 % autour du VWAP (notre réglage), tous les marchés | 3684 | +0,012 % | 0,008 % | +0,003 % | +0,2 | +0,007 % | +0,4 | +1,1 % | +3,1 % | +0,0 | positive, sous la barre |
| bande morte de 0,1 % autour du VWAP (notre réglage), indices | 3684 | +0,012 % | 0,008 % | +0,003 % | +0,2 | +0,007 % | +0,4 | +1,1 % | +3,1 % | +0,0 | positive, sous la barre |
| VWAP pesé par le volume du courtier, DE40 (un des trois meilleurs marchés à la sélection) | 2473 | +0,013 % | 0,007 % | +0,010 % | +1,1 | -0,003 % | -0,2 | +8,5 % | -2,9 % | +0,5 | ne tient pas |
| bande morte de 0,1 % autour du VWAP (notre réglage), DE40 (un des trois meilleurs marchés à la sélection) | 1329 | +0,016 % | 0,007 % | +0,013 % | +0,8 | +0,001 % | +0,0 | +5,8 % | +0,4 % | +0,5 | positive, sous la barre |
| sans pondération, DE40 (un des trois meilleurs marchés à la sélection) | 2627 | +0,010 % | 0,007 % | +0,006 % | +0,7 | -0,003 % | -0,2 | +5,1 % | -2,4 % | +0,2 | ne tient pas |

### Supertrend (ATR 10, multiplicateur 3) : toujours en position, retournée à chaque signal

Source : script TradingView « SuperTrend STRATEGY » de KivancOzbilgic, repris par de nombreuses chaînes YouTube ; test indépendant de Truong Pham (HackerNoon, 7 octobre 2026) (https://hackernoon.com/the-truth-about-tradingviews-supertrend-strategy-after-67-years-of-backtesting). HackerNoon, or, janvier 2020 à septembre 2026, écart payé, nuits non financées. Bougies de 4 heures : 267 trades, facteur de profit 1,97, mais 1,09 en 2020-2021, 1,02 en 2022-2023 et 3,19 depuis 2024 (97 % du gain). Bougies de 15 minutes 1,03, d'une heure 1,11, du jour 0,93 (63 trades, perdant). Le NZD/USD perd de 15 minutes à 4 heures.

Règle codée : deux lignes à 3 ATR(10) de Wilder de part et d'autre du milieu de la bougie, (haut + bas) / 2 ; la ligne basse ne peut que monter tant que la tendance monte, la ligne haute ne peut que descendre tant qu'elle baisse. Une bougie clôture au-dessus de la ligne haute : achat ; sous la ligne basse : vente. Exécution à l'ouverture de la bougie suivante, position retournée à chaque signal, ni stop ni objectif. Ici sur les bougies du jour, où la source perd sur l'or ; l'or est la ligne principale, les 24 autres marchés sont des extensions. Le financement des nuits est compté (la source l'ignore). Ce qui s'écarte : la source joue des cotations Exness, dont la semaine compte une courte bougie du dimanche soir ; nos bougies du jour n'en ont pas. De janvier 2020 à septembre 2026 elle compte 63 trades sur l'or, nous 46.

Relecture de la source : règle et chiffres relus sur HackerNoon le 15 décembre 2026, découpage par période compris.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ATR 10, multiplicateur 3, marchés de la source | 78 | +0,503 % | 0,011 % | -0,135 % | -0,3 | -0,416 % | -0,4 | -0,9 % | -3,1 % | -1,2 | perd, mangée par les frais |
| ATR 10, multiplicateur 3, tous les marchés | 2096 | +2,780 % | 0,109 % | +2,892 % | +1,4 | +0,224 % | +0,3 | +20,4 % | +1,6 % | +1,2 | positive, sous la barre |
| ATR 10, multiplicateur 3, matières premières | 319 | +0,496 % | 0,082 % | -0,438 % | -0,5 | +0,061 % | +0,0 | -3,1 % | +0,4 % | -0,6 | ne tient pas |
| ATR 10, multiplicateur 3, crypto | 188 | +24,996 % | 0,086 % | +40,592 % | +1,7 | -1,719 % | -1,1 | +299,8 % | -18,5 % | +1,7 | ne tient pas |
| ATR 10, multiplicateur 3, devises | 261 | -0,299 % | 0,008 % | -0,913 % | -4,2 | -0,507 % | -1,5 | -7,3 % | -3,3 % | -4,4 | perd même sans frais |
| ATR 10, multiplicateur 3, indices | 746 | -0,539 % | 0,021 % | -1,110 % | -3,1 | -1,144 % | -2,4 | -9,1 % | -8,4 % | -4,9 | perd même sans frais |
| ATR 10, multiplicateur 3, actions | 582 | +2,489 % | 0,291 % | +1,003 % | +0,5 | +2,690 % | +1,2 | +5,8 % | +18,7 % | +0,3 | positive, sous la barre |
| ATR 10, multiplicateur 3, ETHUSD (un des trois meilleurs marchés à la sélection) | 84 | +49,593 % | 0,104 % | +83,263 % | +1,6 | -1,492 % | -0,6 | +573,6 % | -15,0 % | +1,6 | ne tient pas |
| ATR 10, multiplicateur 3, BTCUSD (un des trois meilleurs marchés à la sélection) | 104 | +5,130 % | 0,071 % | +7,403 % | +1,4 | -1,913 % | -0,9 | +61,5 % | -22,2 % | +1,1 | ne tient pas |
| ATR 10, multiplicateur 3, TSLA (un des trois meilleurs marchés à la sélection) | 89 | +4,460 % | 0,052 % | +4,962 % | +1,2 | +1,240 % | +0,4 | +40,6 % | +8,5 % | +1,3 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ATR 10, multiplicateur 3, tous les marchés | 3152 | +1,482 % | 0,240 % | +1,185 % | +0,5 | -0,530 % | -0,6 | +7,2 % | -3,9 % | +0,5 | ne tient pas |
| ATR 10, multiplicateur 3, matières premières | 274 | +0,238 % | 0,297 % | -0,507 % | -0,5 | -1,569 % | -1,0 | -2,9 % | -10,1 % | -1,3 | perd, mangée par les frais |
| ATR 10, multiplicateur 3, crypto | 604 | +7,633 % | 0,538 % | +11,579 % | +0,8 | +1,244 % | +0,4 | +41,0 % | +11,0 % | +1,2 | positive, sous la barre |
| ATR 10, multiplicateur 3, devises | 576 | -0,289 % | 0,017 % | -0,804 % | -5,0 | -0,872 % | -3,4 | -5,8 % | -5,8 % | -6,3 | perd même sans frais |
| ATR 10, multiplicateur 3, indices | 681 | -0,560 % | 0,044 % | -0,976 % | -2,8 | -1,471 % | -3,0 | -8,2 % | -11,6 % | -5,0 | perd même sans frais |
| ATR 10, multiplicateur 3, actions | 1017 | +0,536 % | 0,304 % | +0,025 % | +0,0 | -1,146 % | -0,8 | +0,2 % | -8,2 % | -0,5 | ne tient pas |
| ATR 10, multiplicateur 3, AAPL (un des trois meilleurs marchés à la sélection) | 79 | +2,045 % | 0,093 % | +1,464 % | +0,9 | +0,830 % | +0,5 | +10,5 % | +5,7 % | +0,7 | positive, sous la barre |
| ATR 10, multiplicateur 3, XRPUSD (un des trois meilleurs marchés à la sélection) | 98 | +30,697 % | 0,636 % | +39,117 % | +0,8 | +4,725 % | +0,4 | +351,2 % | +38,1 % | +1,1 | positive, sous la barre |
| ATR 10, multiplicateur 3, META (un des trois meilleurs marchés à la sélection) | 77 | +2,178 % | 0,115 % | +2,497 % | +0,8 | -1,103 % | -0,7 | +17,2 % | -8,7 % | +0,3 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ATR 10, multiplicateur 3, marchés de la source | 14 | +1,182 % | 0,019 % | -0,127 % | -0,1 | +3,642 % | n. d. | -1,0 % | +14,1 % | -0,7 | trop peu de trades |
| ATR 10, multiplicateur 3, tous les marchés | 514 | +0,551 % | 0,098 % | +0,469 % | +0,6 | -1,768 % | -0,8 | +3,6 % | -11,9 % | -0,7 | trop peu de trades |
| ATR 10, multiplicateur 3, matières premières | 63 | +1,572 % | 0,098 % | +1,958 % | +1,0 | -2,580 % | -1,0 | +12,0 % | -13,9 % | -0,6 | trop peu de trades |
| ATR 10, multiplicateur 3, crypto | 54 | +0,733 % | 0,115 % | -1,224 % | -0,5 | +1,561 % | +0,3 | -14,2 % | +21,1 % | -0,0 | trop peu de trades |
| ATR 10, multiplicateur 3, devises | 51 | +0,064 % | 0,056 % | -0,085 % | -0,1 | -1,435 % | -8,8 | -0,5 % | -10,0 % | -1,4 | trop peu de trades |
| ATR 10, multiplicateur 3, indices | 186 | -0,484 % | 0,015 % | -1,153 % | -1,6 | -0,668 % | -0,6 | -11,7 % | -4,6 % | -2,2 | trop peu de trades |
| ATR 10, multiplicateur 3, actions | 160 | +1,446 % | 0,204 % | +2,686 % | +1,1 | -3,557 % | -1,1 | +19,4 % | -26,6 % | +0,2 | trop peu de trades |

### Supertrend (ATR 10, multiplicateur 3) sur l'or en bougies de 4 heures

Source : script TradingView « SuperTrend STRATEGY » de KivancOzbilgic, repris par de nombreuses chaînes YouTube ; test indépendant de Truong Pham (HackerNoon, 7 octobre 2026) (https://hackernoon.com/the-truth-about-tradingviews-supertrend-strategy-after-67-years-of-backtesting). HackerNoon, or, janvier 2020 à septembre 2026, écart payé, nuits non financées. Bougies de 4 heures : 267 trades, facteur de profit 1,97, mais 1,09 en 2020-2021, 1,02 en 2022-2023 et 3,19 depuis 2024 (97 % du gain). Bougies de 15 minutes 1,03, d'une heure 1,11, du jour 0,93 (63 trades, perdant). Le NZD/USD perd de 15 minutes à 4 heures.

Règle codée : la même règle que sur les bougies du jour, sur des bougies de 4 heures refaites à partir des bougies de 30 minutes ; l'ordre part à l'ouverture de la première bougie de 30 minutes qui suit. La source ne dit pas comment ses bougies de 4 heures sont calées : calées sur minuit UTC, puis sur 22 h UTC. Nos cours vont de 2024 à 2026, exactement la période où la source trouve tout son gain (facteur de profit 3,19) : seule, cette ligne ne prouve rien. Les trois devises sont des extensions (la source perd sur le NZD/USD, que nous n'avons pas). Le financement des nuits est compté.

Relecture de la source : règle et chiffres relus sur HackerNoon le 15 décembre 2026, découpage par période compris.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| bougies de 4 heures calées sur minuit UTC, marchés de la source | 113 | +0,680 % | 0,012 % | +0,294 % | +1,3 | +1,240 % | +1,3 | +12,3 % | +42,0 % | +1,7 | positive, sous la barre |
| bougies de 4 heures calées sur minuit UTC, tous les marchés | 478 | +0,169 % | 0,010 % | +0,053 % | +0,7 | +0,088 % | +0,5 | +2,2 % | +3,7 % | +0,6 | positive, sous la barre |
| bougies de 4 heures calées sur minuit UTC, matières premières | 113 | +0,680 % | 0,012 % | +0,294 % | +1,3 | +1,240 % | +1,3 | +12,3 % | +42,0 % | +1,7 | positive, sous la barre |
| bougies de 4 heures calées sur minuit UTC, devises | 365 | +0,011 % | 0,009 % | -0,030 % | -0,4 | -0,190 % | -1,9 | -1,3 % | -8,7 % | -1,5 | perd, mangée par les frais |
| bougies de 4 heures calées sur 22 h UTC, marchés de la source | 107 | +0,790 % | 0,012 % | +0,336 % | +1,2 | +1,533 % | +1,5 | +13,4 % | +50,8 % | +1,7 | positive, sous la barre |
| bougies de 4 heures calées sur 22 h UTC, tous les marchés | 458 | +0,225 % | 0,010 % | +0,053 % | +0,5 | +0,269 % | +1,2 | +2,2 % | +9,9 % | +1,0 | positive, sous la barre |
| bougies de 4 heures calées sur 22 h UTC, matières premières | 107 | +0,790 % | 0,012 % | +0,336 % | +1,2 | +1,533 % | +1,5 | +13,4 % | +50,8 % | +1,7 | positive, sous la barre |
| bougies de 4 heures calées sur 22 h UTC, devises | 351 | +0,052 % | 0,009 % | -0,038 % | -0,5 | -0,068 % | -0,6 | -1,6 % | -2,7 % | -0,8 | perd, mangée par les frais |
| bougies de 4 heures calées sur minuit UTC, GOLD (un des trois meilleurs marchés à la sélection) | 113 | +0,680 % | 0,012 % | +0,294 % | +1,3 | +1,240 % | +1,3 | +12,3 % | +42,0 % | +1,7 | positive, sous la barre |
| bougies de 4 heures calées sur 22 h UTC, GOLD (un des trois meilleurs marchés à la sélection) | 107 | +0,790 % | 0,012 % | +0,336 % | +1,2 | +1,533 % | +1,5 | +13,4 % | +50,8 % | +1,7 | positive, sous la barre |
| bougies de 4 heures calées sur minuit UTC, USDJPY (un des trois meilleurs marchés à la sélection) | 113 | +0,130 % | 0,010 % | +0,128 % | +1,0 | -0,166 % | -0,9 | +5,0 % | -7,2 % | +0,3 | ne tient pas |
| bougies de 4 heures calées sur minuit UTC, marchés de la source, achats seuls (adaptation retenue) | 56 | +1,257 % | 0,012 % | +1,258 % | +3,2 | +0,667 % | +0,5 | +27,0 % | +11,4 % | +1,0 | pas confirmée |
| bougies de 4 heures calées sur minuit UTC, matières premières, achats seuls (adaptation retenue) | 56 | +1,257 % | 0,012 % | +1,258 % | +3,2 | +0,667 % | +0,5 | +27,0 % | +11,4 % | +1,0 | pas confirmée |
| bougies de 4 heures calées sur 22 h UTC, marchés de la source, achats seuls (adaptation retenue) | 53 | +1,413 % | 0,012 % | +1,354 % | +3,0 | +0,939 % | +0,6 | +28,3 % | +15,9 % | +1,0 | pas confirmée |
| bougies de 4 heures calées sur 22 h UTC, matières premières, achats seuls (adaptation retenue) | 53 | +1,413 % | 0,012 % | +1,354 % | +3,0 | +0,939 % | +0,6 | +28,3 % | +15,9 % | +1,0 | pas confirmée |

### Cassure d'une action meneuse après une consolidation serrée (Qullamaggie)

Source : Kristjan Kullamägi (« Qullamaggie », son site) ; Martin Luk et Mark Minervini (US Investing Championship) ; modèle de Niv Goren (Stonks Capital, 17 février 2025) (https://qullamaggie.com/my-3-timeless-setups-that-have-made-me-tens-of-millions/). Kullamägi, déclaré par lui : 25 à 30 % de gagnants, des gains de 10 à 20 fois le risque. Luk en 2024, selon Financial Wisdom : 104 gagnants, 319 perdants, +15 % contre -3 % en moyenne. Modèle de Stonks Capital, fin 2007 à 2025 : 19 % par an, pire baisse -21 %, 2 382 trades ; il écrit que le stop d'un ATR et la vente partielle au troisième jour « ne marchaient pas » et les a changés.

Règle codée : nos 8 actions seulement : le tri des meilleures actions du marché, auquel ces traders attribuent l'essentiel du gain, n'est pas reproductible. Seule la figure d'entrée est jouée. Préparation, lue à la clôture de la veille sur les bougies du jour. La source dit : hausse de 30 à 100 % en 1 à 3 mois, puis 2 semaines à 2 mois de consolidation ordonnée, creux de plus en plus hauts, amplitude qui se resserre, le long des moyennes 10 et 20 jours qui montent ; elle ne chiffre rien d'autre. Nos seuils : clôture à 30 % au moins au-dessus du plus bas des 63 dernières séances ; le plus haut des 42 dernières séances date de plus de 10 séances (c'est le haut de la consolidation) et vient après ce plus bas (la hausse d'abord, la consolidation ensuite : une action qui remonte d'un trou sous un ancien sommet n'est pas la figure) ; le plus bas des 5 dernières séances est au-dessus de celui des 5 précédentes ; amplitude moyenne des 5 dernières séances sous celle des 20 dernières ; clôture au-dessus des moyennes 10 et 20 jours, toutes deux plus hautes que la veille. Entrée : achat stop au haut de la consolidation, le lendemain. Stop : la source dit le bas du jour, jamais plus loin qu'une amplitude moyenne ; sur une bougie du jour, le bas au moment de l'entrée n'est pas connu, le stop est donc à un ATR(14) sous l'entrée, et une journée de cassure dont le bas est à plus d'un ATR sous l'entrée est comptée stoppée, même si ce bas a précédé l'entrée (le pire cas, comme le moteur) ; les bougies de 30 minutes n'ont pas ce biais. Sortie : la source vend un tiers à la moitié après 3 à 5 jours ; ici la moitié à la clôture du troisième jour après l'entrée, stop du reste remonté au prix d'entrée ; tout est vendu à la première clôture sous la moyenne 10 jours (20 jours en second réglage), dès le jour de l'entrée. En bougies de 30 minutes : achat stop au plus haut de la première heure (la source cite 1, 5 ou 60 minutes) s'il dépasse le haut de la consolidation, sinon à ce dernier, après la première heure ; stop au bas du jour au moment de l'entrée, à un ATR au plus. Filtre de Stonks Capital : seulement si l'US 500 clôture au-dessus de sa moyenne exponentielle 140 jours (bougies du jour supposées). Non codés : la plage d'ouverture de 5 minutes, la variante de Martin Luk (moyennes exponentielles 9, 21 et 50 « qui convergent », sans chiffre).

Relecture de la source : page de Kullamägi relue le 15 décembre 2026 (les 100 000 premiers caractères) : figure, entrée, stop et sortie conformes ; aucun seuil chiffré pour « ordonnée » ou « resserrée » ; compte non audité ; le modèle de Stonks Capital ne publie ni ses seuils ni ses frais.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie sous la moyenne 10 jours, marchés de la source | 75 | -0,135 % | 0,207 % | -0,592 % | -0,6 | -0,201 % | -0,2 | -0,4 % | -0,2 % | -1,5 | trop peu de trades |
| sortie sous la moyenne 10 jours, tous les marchés | 75 | -0,135 % | 0,207 % | -0,592 % | -0,6 | -0,201 % | -0,2 | -0,4 % | -0,2 % | -1,5 | trop peu de trades |
| sortie sous la moyenne 10 jours, actions | 75 | -0,135 % | 0,207 % | -0,592 % | -0,6 | -0,201 % | -0,2 | -0,4 % | -0,2 % | -1,5 | trop peu de trades |
| sortie sous la moyenne 20 jours, marchés de la source | 74 | +1,172 % | 0,208 % | +2,086 % | +0,6 | -0,408 % | -0,5 | +1,4 % | -0,5 % | +0,1 | trop peu de trades |
| sortie sous la moyenne 20 jours, tous les marchés | 74 | +1,172 % | 0,208 % | +2,086 % | +0,6 | -0,408 % | -0,5 | +1,4 % | -0,5 % | +0,1 | trop peu de trades |
| sortie sous la moyenne 20 jours, actions | 74 | +1,172 % | 0,208 % | +2,086 % | +0,6 | -0,408 % | -0,5 | +1,4 % | -0,5 % | +0,1 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), marchés de la source | 72 | -0,231 % | 0,204 % | -0,469 % | -0,5 | -0,522 % | -0,5 | -0,3 % | -0,6 % | -1,6 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), tous les marchés | 72 | -0,231 % | 0,204 % | -0,469 % | -0,5 | -0,522 % | -0,5 | -0,3 % | -0,6 % | -1,6 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), actions | 72 | -0,231 % | 0,204 % | -0,469 % | -0,5 | -0,522 % | -0,5 | -0,3 % | -0,6 % | -1,6 | trop peu de trades |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie sous la moyenne 10 jours, marchés de la source | 15 | +1,949 % | 0,077 % | +2,676 % | +1,2 | -1,712 % | n. d. | +4,0 % | -3,4 % | +0,7 | trop peu de trades |
| sortie sous la moyenne 10 jours, tous les marchés | 15 | +1,949 % | 0,077 % | +2,676 % | +1,2 | -1,712 % | n. d. | +4,0 % | -3,4 % | +0,7 | trop peu de trades |
| sortie sous la moyenne 10 jours, actions | 15 | +1,949 % | 0,077 % | +2,676 % | +1,2 | -1,712 % | n. d. | +4,0 % | -3,4 % | +0,7 | trop peu de trades |
| sortie sous la moyenne 20 jours, marchés de la source | 15 | +1,138 % | 0,078 % | +1,647 % | +1,1 | -1,712 % | n. d. | +2,4 % | -3,4 % | +0,2 | trop peu de trades |
| sortie sous la moyenne 20 jours, tous les marchés | 15 | +1,138 % | 0,078 % | +1,647 % | +1,1 | -1,712 % | n. d. | +2,4 % | -3,4 % | +0,2 | trop peu de trades |
| sortie sous la moyenne 20 jours, actions | 15 | +1,138 % | 0,078 % | +1,647 % | +1,1 | -1,712 % | n. d. | +2,4 % | -3,4 % | +0,2 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), marchés de la source | 11 | -0,567 % | 0,088 % | -0,329 % | -0,4 | -1,712 % | n. d. | -1,4 % | -3,4 % | -1,6 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), tous les marchés | 11 | -0,567 % | 0,088 % | -0,329 % | -0,4 | -1,712 % | n. d. | -1,4 % | -3,4 % | -1,6 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), actions | 11 | -0,567 % | 0,088 % | -0,329 % | -0,4 | -1,712 % | n. d. | -1,4 % | -3,4 % | -1,6 | trop peu de trades |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie sous la moyenne 10 jours, marchés de la source | 7 | +0,690 % | 0,075 % | +1,275 % | +0,7 | -3,862 % | n. d. | +1,4 % | -3,9 % | -0,1 | trop peu de trades |
| sortie sous la moyenne 10 jours, tous les marchés | 7 | +0,690 % | 0,075 % | +1,275 % | +0,7 | -3,862 % | n. d. | +1,4 % | -3,9 % | -0,1 | trop peu de trades |
| sortie sous la moyenne 10 jours, actions | 7 | +0,690 % | 0,075 % | +1,275 % | +0,7 | -3,862 % | n. d. | +1,4 % | -3,9 % | -0,1 | trop peu de trades |
| sortie sous la moyenne 20 jours, marchés de la source | 7 | +0,125 % | 0,073 % | +0,604 % | +0,4 | -3,862 % | n. d. | +0,7 % | -3,9 % | -0,8 | trop peu de trades |
| sortie sous la moyenne 20 jours, tous les marchés | 7 | +0,125 % | 0,073 % | +0,604 % | +0,4 | -3,862 % | n. d. | +0,7 % | -3,9 % | -0,8 | trop peu de trades |
| sortie sous la moyenne 20 jours, actions | 7 | +0,125 % | 0,073 % | +0,604 % | +0,4 | -3,862 % | n. d. | +0,7 % | -3,9 % | -0,8 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), marchés de la source | 4 | -1,116 % | 0,086 % | -0,393 % | n. d. | -3,862 % | n. d. | -1,4 % | -5,1 % | -1,1 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), tous les marchés | 4 | -1,116 % | 0,086 % | -0,393 % | n. d. | -3,862 % | n. d. | -1,4 % | -5,1 % | -1,1 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), actions | 4 | -1,116 % | 0,086 % | -0,393 % | n. d. | -3,862 % | n. d. | -1,4 % | -5,1 % | -1,1 | trop peu de trades |

### Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995) ; version codée différente de Pineify (https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf). Aucun résultat annoncé, ni par le livre ni par Pineify, qui écrit que ses règles n'ont pas été testées.

Règle codée : règle du livre, à l'achat (la vente est le miroir). L'ADX(14) est au-dessus de 30 et monte, la bougie entière au-dessus de la moyenne exponentielle 20 : le marché est « armé ». Première bougie qui touche ensuite la moyenne (bas au niveau de la moyenne ou dessous) : à partir de la bougie suivante, achat stop au plus haut de la bougie précédente, redescendu de bougie en bougie tant qu'il n'est pas servi. Stop au plus bas du repli (du contact à la bougie qui précède l'entrée), objectif au plus haut atteint depuis que l'ADX a passé 30. Stoppé : une seule réentrée, achat stop au prix de la première entrée. Après un trade, il faut un nouvel armement. Nos encodages, là où le livre ne chiffre rien : le sens se lit sur la place de la bougie par rapport à la moyenne ; l'armement tombe si l'ADX repasse sous 30 avant le contact ; l'ordre part le lendemain du contact (dans une bougie, on ne sait pas si le contact précède le dépassement du haut de la veille) ; pas d'ordre tant que le haut de la veille n'est pas sous l'objectif, et si une bougie d'après le contact revoit l'objectif sans que l'ordre ait été servi, ce repli est abandonné ; l'ordre de réentrée est retiré si une bougie clôture sous le creux enfoncé ; le livre « remonte le stop à mesure des gains » sans dire comment : le stop reste fixe ; le nouvel armement est exigé après tout trade, gagnant ou non. Comme dans le moteur, un ordre servi en cours de bougie est compté stoppé si la même bougie descend aussi jusqu'au stop, même quand ce bas a précédé l'entrée : près d'un trade sur cinq sort ainsi dès sa bougie d'entrée, et sur 2024-2026, où les bougies de 30 minutes donnent l'ordre des cours, 16 de ces 35 stops en bougies du jour sont faux. La mesure penche donc du côté de la perte. Seconde version, celle de Pineify, achats seuls : armé quand l'ADX croise 30 à la hausse avec la clôture au-dessus de la moyenne, la moyenne plus haute que trois bougies avant et un plus haut de 20 bougies ; dans les dix bougies, une bougie touche la moyenne et clôture dessus, son haut sous le plus haut atteint depuis l'armement (l'objectif) ; dans les trois suivantes, une clôture au-dessus du haut de cette bougie : achat à l'ouverture suivante, stop au bas de la bougie du contact (la source dit un échelon dessous), sortie à la clôture de la cinquième bougie après celle de l'entrée ; une clôture sous la moyenne, un bas sous celui du contact ou un haut à l'objectif avant l'entrée annulent tout.

Relecture de la source : les six règles du livre relues dans le PDF le 15 décembre 2026 ; la page de Pineify relue en entier (elle ne publie pas de code) ; aucun test publié d'aucune version.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle du livre, achats et ventes, marchés de la source | 800 | -0,415 % | 0,034 % | -0,487 % | -2,2 | -0,641 % | -2,5 | -2,1 % | -3,0 % | -3,3 | perd même sans frais |
| règle du livre, achats et ventes, tous les marchés | 1349 | -0,617 % | 0,112 % | -0,933 % | -3,0 | -0,743 % | -2,3 | -4,2 % | -3,5 % | -4,4 | perd même sans frais |
| règle du livre, achats et ventes, matières premières | 235 | -0,954 % | 0,077 % | -0,843 % | -1,9 | -1,678 % | -2,4 | -4,2 % | -8,8 % | -3,2 | perd même sans frais |
| règle du livre, achats et ventes, crypto | 204 | -0,698 % | 0,076 % | -1,296 % | -0,9 | -0,780 % | -1,0 | -11,6 % | -6,9 % | -1,6 | perd même sans frais |
| règle du livre, achats et ventes, devises | 174 | +0,019 % | 0,008 % | -0,216 % | -1,3 | +0,064 % | +0,4 | -1,0 % | +0,4 % | -1,0 | ne tient pas |
| règle du livre, achats et ventes, indices | 391 | -0,283 % | 0,020 % | -0,390 % | -1,2 | -0,342 % | -1,6 | -1,6 % | -1,4 % | -1,6 | perd même sans frais |
| règle du livre, achats et ventes, actions | 345 | -1,039 % | 0,314 % | -1,763 % | -2,8 | -0,950 % | -1,1 | -6,3 % | -3,8 % | -3,5 | perd même sans frais |
| version de Pineify, achats seuls, marchés de la source | 18 | -0,379 % | 0,041 % | -0,765 % | -0,7 | -0,223 % | -0,5 | -0,1 % | -0,1 % | -1,1 | trop peu de trades |
| version de Pineify, achats seuls, tous les marchés | 27 | -0,971 % | 0,125 % | -1,315 % | -1,3 | -0,916 % | -1,1 | -0,3 % | -0,2 % | -2,1 | trop peu de trades |
| version de Pineify, achats seuls, matières premières | 5 | -1,723 % | 0,102 % | -1,720 % | -0,8 | -2,515 % | n. d. | -0,8 % | -3,4 % | -1,2 | trop peu de trades |
| version de Pineify, achats seuls, crypto | 2 | +2,399 % | 0,083 % | +2,131 % | n. d. | n. d. % | n. d. | +1,2 % | n. d. % | n. d. | trop peu de trades |
| version de Pineify, achats seuls, indices | 13 | +0,138 % | 0,018 % | +0,190 % | +1,1 | +0,032 % | +0,1 | +0,0 % | +0,0 % | -0,1 | trop peu de trades |
| version de Pineify, achats seuls, actions | 7 | -3,455 % | 0,353 % | -3,196 % | -2,4 | -7,852 % | n. d. | -0,7 % | -6,3 % | -3,3 | trop peu de trades |
| règle du livre, achats et ventes, BTCUSD (un des trois meilleurs marchés à la sélection) | 102 | -0,001 % | 0,068 % | -0,102 % | -0,1 | -1,153 % | -1,4 | -0,9 % | -10,3 % | -0,5 | perd même sans frais |
| règle du livre, achats et ventes, US100 (un des trois meilleurs marchés à la sélection) | 56 | -0,273 % | 0,006 % | -0,211 % | -0,3 | -0,624 % | -1,0 | -1,1 % | -2,6 % | -0,6 | perd même sans frais |
| règle du livre, achats et ventes, US500 (un des trois meilleurs marchés à la sélection) | 54 | -0,240 % | 0,008 % | -0,226 % | -0,4 | -0,381 % | -1,0 | -1,1 % | -2,4 % | -0,5 | perd même sans frais |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle du livre, achats et ventes, marchés de la source | 867 | -0,314 % | 0,086 % | -0,490 % | -3,2 | -0,494 % | -1,9 | -2,0 % | -2,0 % | -4,0 | perd même sans frais |
| règle du livre, achats et ventes, tous les marchés | 2056 | -0,346 % | 0,266 % | -0,776 % | -1,8 | -0,715 % | -2,1 | -2,9 % | -3,8 % | -2,0 | perd même sans frais |
| règle du livre, achats et ventes, matières premières | 182 | -0,722 % | 0,298 % | -1,322 % | -2,8 | -0,863 % | -0,9 | -5,0 % | -3,7 % | -2,6 | perd même sans frais |
| règle du livre, achats et ventes, crypto | 546 | +0,160 % | 0,502 % | -0,745 % | -0,4 | -0,459 % | -0,6 | -2,2 % | -3,7 % | -0,2 | perd, mangée par les frais |
| règle du livre, achats et ventes, devises | 383 | -0,150 % | 0,017 % | -0,240 % | -2,9 | -0,252 % | -2,6 | -1,2 % | -1,1 % | -3,8 | perd même sans frais |
| règle du livre, achats et ventes, indices | 302 | -0,276 % | 0,046 % | -0,342 % | -1,4 | -0,532 % | -2,3 | -1,3 % | -1,9 % | -2,5 | perd même sans frais |
| règle du livre, achats et ventes, actions | 643 | -0,819 % | 0,309 % | -1,229 % | -2,3 | -1,275 % | -2,7 | -4,7 % | -6,4 % | -4,2 | perd même sans frais |
| version de Pineify, achats seuls, marchés de la source | 17 | -0,881 % | 0,079 % | -1,305 % | -2,6 | -0,702 % | -0,9 | -0,2 % | -0,2 % | -2,4 | trop peu de trades |
| version de Pineify, achats seuls, tous les marchés | 36 | -0,442 % | 0,226 % | +0,545 % | +0,4 | -2,215 % | -1,8 | +0,1 % | -0,6 % | -1,3 | trop peu de trades |
| version de Pineify, achats seuls, matières premières | 5 | -0,753 % | 0,223 % | -3,289 % | n. d. | +0,462 % | +0,3 | -1,6 % | +0,3 % | -1,0 | trop peu de trades |
| version de Pineify, achats seuls, crypto | 5 | +4,963 % | 0,519 % | +14,211 % | n. d. | -2,295 % | -0,3 | +1,9 % | -1,1 % | +0,5 | trop peu de trades |
| version de Pineify, achats seuls, devises | 6 | -0,313 % | 0,020 % | -0,260 % | -0,5 | -0,571 % | n. d. | -0,1 % | -0,2 % | -1,1 | trop peu de trades |
| version de Pineify, achats seuls, indices | 6 | -1,557 % | 0,019 % | -1,376 % | -1,8 | -1,952 % | -1,3 | -0,2 % | -0,6 % | -2,3 | trop peu de trades |
| version de Pineify, achats seuls, actions | 14 | -1,839 % | 0,299 % | -0,790 % | -0,6 | -4,194 % | -3,3 | -0,1 % | -1,0 % | -3,0 | trop peu de trades |
| règle du livre, achats et ventes, BCHUSD (un des trois meilleurs marchés à la sélection) | 64 | +2,208 % | 0,515 % | +4,499 % | +1,0 | -2,333 % | -1,6 | +33,1 % | -17,8 % | +0,6 | ne tient pas |
| règle du livre, achats et ventes, NFLX (un des trois meilleurs marchés à la sélection) | 68 | +0,972 % | 0,258 % | +0,994 % | +0,9 | -0,041 % | -0,1 | +5,3 % | -0,3 % | +0,3 | ne tient pas |
| règle du livre, achats et ventes, AMZN (un des trois meilleurs marchés à la sélection) | 56 | +0,236 % | 0,110 % | +0,938 % | +0,7 | -1,510 % | -1,8 | +4,3 % | -9,4 % | -0,1 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle du livre, achats et ventes, marchés de la source | 162 | -0,521 % | 0,051 % | -0,152 % | -0,4 | -1,498 % | -2,3 | -0,6 % | -6,6 % | -2,3 | perd même sans frais |
| règle du livre, achats et ventes, tous les marchés | 274 | -0,896 % | 0,100 % | -0,658 % | -1,3 | -1,949 % | -3,0 | -2,6 % | -7,8 % | -3,1 | perd même sans frais |
| règle du livre, achats et ventes, matières premières | 58 | -1,718 % | 0,082 % | -1,272 % | -1,6 | -2,892 % | -2,0 | -6,4 % | -18,1 % | -2,9 | trop peu de trades |
| règle du livre, achats et ventes, crypto | 47 | -1,727 % | 0,087 % | -1,217 % | -1,0 | -3,387 % | -2,6 | -11,2 % | -34,4 % | -2,0 | trop peu de trades |
| règle du livre, achats et ventes, devises | 47 | +0,202 % | 0,056 % | +0,478 % | +1,7 | -0,459 % | -3,1 | +2,5 % | -3,6 % | +0,4 | trop peu de trades |
| règle du livre, achats et ventes, indices | 57 | +0,100 % | 0,015 % | +0,416 % | +0,7 | -0,870 % | -1,0 | +1,3 % | -2,5 % | -0,1 | trop peu de trades |
| règle du livre, achats et ventes, actions | 65 | -1,227 % | 0,231 % | -1,337 % | -0,8 | -2,320 % | -1,1 | -4,5 % | -5,1 % | -1,6 | perd même sans frais |
| version de Pineify, achats seuls, marchés de la source | 3 | +0,038 % | 0,029 % | +1,126 % | n. d. | -2,523 % | n. d. | +3,0 % | -3,4 % | n. d. | trop peu de trades |
| version de Pineify, achats seuls, tous les marchés | 4 | -1,564 % | 0,081 % | -1,457 % | n. d. | -2,523 % | n. d. | -4,4 % | -2,5 % | -0,9 | trop peu de trades |
| version de Pineify, achats seuls, matières premières | 1 | -2,341 % | 0,062 % | n. d. % | n. d. | -2,523 % | n. d. | n. d. % | -10,1 % | n. d. | trop peu de trades |
| version de Pineify, achats seuls, indices | 2 | +1,227 % | 0,012 % | +1,126 % | n. d. | n. d. % | n. d. | +4,5 % | n. d. % | n. d. | trop peu de trades |
| version de Pineify, achats seuls, actions | 1 | -6,367 % | 0,236 % | -6,625 % | n. d. | n. d. % | n. d. | -26,5 % | n. d. % | n. d. | trop peu de trades |

### Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 (bougies de 30 minutes)

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995) ; version codée différente de Pineify (https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf). Aucun résultat annoncé, ni par le livre ni par Pineify, qui écrit que ses règles n'ont pas été testées.

Règle codée : règle du livre, à l'achat (la vente est le miroir). L'ADX(14) est au-dessus de 30 et monte, la bougie entière au-dessus de la moyenne exponentielle 20 : le marché est « armé ». Première bougie qui touche ensuite la moyenne (bas au niveau de la moyenne ou dessous) : à partir de la bougie suivante, achat stop au plus haut de la bougie précédente, redescendu de bougie en bougie tant qu'il n'est pas servi. Stop au plus bas du repli (du contact à la bougie qui précède l'entrée), objectif au plus haut atteint depuis que l'ADX a passé 30. Stoppé : une seule réentrée, achat stop au prix de la première entrée. Après un trade, il faut un nouvel armement. Nos encodages, là où le livre ne chiffre rien : le sens se lit sur la place de la bougie par rapport à la moyenne ; l'armement tombe si l'ADX repasse sous 30 avant le contact ; l'ordre part le lendemain du contact (dans une bougie, on ne sait pas si le contact précède le dépassement du haut de la veille) ; pas d'ordre tant que le haut de la veille n'est pas sous l'objectif, et si une bougie d'après le contact revoit l'objectif sans que l'ordre ait été servi, ce repli est abandonné ; l'ordre de réentrée est retiré si une bougie clôture sous le creux enfoncé ; le livre « remonte le stop à mesure des gains » sans dire comment : le stop reste fixe ; le nouvel armement est exigé après tout trade, gagnant ou non. Comme dans le moteur, un ordre servi en cours de bougie est compté stoppé si la même bougie descend aussi jusqu'au stop, même quand ce bas a précédé l'entrée : près d'un trade sur cinq sort ainsi dès sa bougie d'entrée, et sur 2024-2026, où les bougies de 30 minutes donnent l'ordre des cours, 16 de ces 35 stops en bougies du jour sont faux. La mesure penche donc du côté de la perte. Seconde version, celle de Pineify, achats seuls : armé quand l'ADX croise 30 à la hausse avec la clôture au-dessus de la moyenne, la moyenne plus haute que trois bougies avant et un plus haut de 20 bougies ; dans les dix bougies, une bougie touche la moyenne et clôture dessus, son haut sous le plus haut atteint depuis l'armement (l'objectif) ; dans les trois suivantes, une clôture au-dessus du haut de cette bougie : achat à l'ouverture suivante, stop au bas de la bougie du contact (la source dit un échelon dessous), sortie à la clôture de la cinquième bougie après celle de l'entrée ; une clôture sous la moyenne, un bas sous celui du contact ou un haut à l'objectif avant l'entrée annulent tout.

Relecture de la source : les six règles du livre relues dans le PDF le 15 décembre 2026 ; la page de Pineify relue en entier (elle ne publie pas de code) ; aucun test publié d'aucune version.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle du livre, achats et ventes, marchés de la source | 4287 | -0,035 % | 0,011 % | -0,047 % | -2,8 | -0,058 % | -3,5 | -5,7 % | -7,2 % | -4,1 | perd même sans frais |
| règle du livre, achats et ventes, tous les marchés | 4287 | -0,035 % | 0,011 % | -0,047 % | -2,8 | -0,058 % | -3,5 | -5,7 % | -7,2 % | -4,1 | perd même sans frais |
| règle du livre, achats et ventes, matières premières | 682 | -0,009 % | 0,012 % | -0,009 % | -0,5 | -0,051 % | -1,2 | -2,0 % | -13,1 % | -1,4 | perd même sans frais |
| règle du livre, achats et ventes, devises | 1860 | -0,009 % | 0,008 % | -0,019 % | -3,3 | -0,022 % | -3,5 | -4,0 % | -4,6 % | -4,5 | perd même sans frais |
| règle du livre, achats et ventes, indices | 1745 | -0,073 % | 0,014 % | -0,093 % | -2,2 | -0,098 % | -2,7 | -6,8 % | -7,6 % | -3,1 | perd même sans frais |
| version de Pineify, achats seuls, marchés de la source | 70 | -0,018 % | 0,013 % | -0,038 % | -1,1 | -0,027 % | -0,5 | -0,1 % | -0,1 % | -1,3 | perd même sans frais |
| version de Pineify, achats seuls, tous les marchés | 70 | -0,018 % | 0,013 % | -0,038 % | -1,1 | -0,027 % | -0,5 | -0,1 % | -0,1 % | -1,3 | perd même sans frais |
| version de Pineify, achats seuls, matières premières | 12 | -0,083 % | 0,015 % | -0,006 % | -0,1 | -0,556 % | n. d. | -0,1 % | -4,4 % | -1,3 | trop peu de trades |
| version de Pineify, achats seuls, devises | 32 | -0,007 % | 0,009 % | -0,029 % | -1,0 | +0,005 % | +0,3 | -0,1 % | +0,0 % | -0,9 | trop peu de trades |
| version de Pineify, achats seuls, indices | 26 | -0,001 % | 0,017 % | -0,073 % | -0,8 | +0,029 % | +0,2 | -0,1 % | +0,1 % | -0,5 | trop peu de trades |
| règle du livre, achats et ventes, US30 (un des trois meilleurs marchés à la sélection) | 185 | -0,004 % | 0,005 % | -0,010 % | -0,1 | -0,047 % | -0,5 | -0,6 % | -2,9 % | -0,5 | perd même sans frais |
| règle du livre, achats et ventes, UK100 (un des trois meilleurs marchés à la sélection) | 238 | -0,005 % | 0,012 % | -0,018 % | -0,4 | -0,031 % | -0,6 | -1,4 % | -2,7 % | -0,8 | perd même sans frais |
| règle du livre, achats et ventes, GOLD (un des trois meilleurs marchés à la sélection) | 682 | -0,009 % | 0,012 % | -0,009 % | -0,5 | -0,051 % | -1,2 | -2,0 % | -13,1 % | -1,4 | perd même sans frais |

### Ichimoku : sortie du nuage confirmée par les trois signaux

Source : script TradingView « Ichimoku Kinko Hyo: Basic Strategy » ; formules de StockCharts ChartSchool (https://www.tradingview.com/script/XZcsLIEW-Ichimoku-Kinko-Hyo-Basic-Strategy/). Aucun résultat annoncé : ni la page du script ni StockCharts ne publient de test.

Règle codée : classique ajouté. Réglages usuels 9, 26, 52, décalage de 26 (formules de StockCharts, https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/ichimoku-cloud). Tenkan : milieu du plus haut et du plus bas de 9 bougies ; Kijun : de 26 bougies ; le nuage du jour va de la moyenne de Tenkan et Kijun au milieu des 52 bougies, tous deux calculés il y a 26 bougies. Achat quand les trois signaux du script sont haussiers à la clôture : clôture au-dessus du nuage, Tenkan au-dessus de Kijun, clôture au-dessus du cours d'il y a 26 bougies (la « lagging span », qui ne décale rien vers l'avenir) ; vente sur le miroir ; exécution à l'ouverture suivante. Ligne principale, le réglage par défaut du script : la position est gardée jusqu'au signal inverse, qui la retourne. Second réglage, la convention usuelle (de mémoire, sans source fiable) : sortie à l'ouverture qui suit une clôture du mauvais côté de Kijun, et pas d'entrée tant que la clôture est de ce côté. Ce qui s'écarte : le code du script n'a pas pu être lu, seule sa description ; exiger les trois signaux à la fois est notre lecture ; bougies du jour seulement, pas de 4 heures. Devises et crypto, où la méthode est la plus suivie, font la ligne principale.

Relecture de la source : description du script et formules de StockCharts lues en ligne le 15 décembre 2026 ; aucun test publié.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardée jusqu'au signal inverse, marchés de la source | 286 | +13,138 % | 0,044 % | +17,386 % | +1,6 | +0,640 % | +0,4 | +85,4 % | +3,3 % | +1,5 | positive, sous la barre |
| gardée jusqu'au signal inverse, tous les marchés | 1344 | +3,405 % | 0,121 % | +3,230 % | +1,2 | -0,060 % | -0,0 | +15,1 % | -0,3 % | +0,4 | ne tient pas |
| gardée jusqu'au signal inverse, matières premières | 219 | +0,830 % | 0,083 % | -0,807 % | -0,7 | +1,055 % | +0,3 | -4,1 % | +4,7 % | -0,4 | ne tient pas |
| gardée jusqu'au signal inverse, crypto | 127 | +29,074 % | 0,089 % | +39,647 % | +1,6 | +2,292 % | +0,6 | +218,8 % | +14,0 % | +1,6 | positive, sous la barre |
| gardée jusqu'au signal inverse, devises | 159 | +0,410 % | 0,008 % | -0,211 % | -0,5 | -0,706 % | -1,8 | -1,0 % | -3,5 % | -1,5 | perd, mangée par les frais |
| gardée jusqu'au signal inverse, indices | 446 | -0,524 % | 0,021 % | -1,707 % | -3,2 | -1,697 % | -2,6 | -8,7 % | -7,2 % | -6,8 | perd même sans frais |
| gardée jusqu'au signal inverse, actions | 393 | +2,214 % | 0,311 % | +1,260 % | +0,4 | +0,440 % | +0,1 | +5,0 % | +2,1 % | -1,1 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), marchés de la source | 696 | +6,135 % | 0,039 % | +8,295 % | +1,4 | +0,190 % | +0,3 | +101,4 % | +2,2 % | +1,4 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), tous les marchés | 3150 | +1,665 % | 0,108 % | +1,776 % | +1,3 | +0,221 % | +0,4 | +18,7 % | +2,5 % | +0,8 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), matières premières | 514 | +0,198 % | 0,081 % | +0,067 % | +0,1 | -0,573 % | -0,9 | +0,7 % | -6,7 % | -0,7 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), crypto | 300 | +14,252 % | 0,080 % | +20,760 % | +1,5 | +0,648 % | +0,5 | +261,0 % | +9,2 % | +1,5 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), devises | 396 | -0,014 % | 0,008 % | -0,221 % | -1,7 | -0,240 % | -1,7 | -2,7 % | -2,4 % | -2,5 | perd même sans frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), indices | 1084 | -0,241 % | 0,021 % | -0,623 % | -2,4 | -0,551 % | -2,7 | -7,1 % | -6,6 % | -5,0 | perd même sans frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), actions | 856 | +1,326 % | 0,293 % | +0,242 % | +0,2 | +1,558 % | +1,0 | +2,1 % | +16,5 % | -0,7 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), BTCUSD (un des trois meilleurs marchés à la sélection) | 159 | +4,741 % | 0,070 % | +5,997 % | +2,0 | +0,272 % | +0,2 | +81,7 % | +4,0 % | +1,7 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), ETHUSD (un des trois meilleurs marchés à la sélection) | 141 | +24,977 % | 0,093 % | +38,206 % | +1,2 | +1,038 % | +0,6 | +468,7 % | +14,5 % | +1,3 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), NVDA (un des trois meilleurs marchés à la sélection) | 107 | +3,820 % | 0,093 % | +1,645 % | +1,0 | +7,529 % | +1,3 | +16,8 % | +61,8 % | -1,5 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardée jusqu'au signal inverse, marchés de la source | 912 | +6,378 % | 0,284 % | +7,427 % | +1,0 | +1,773 % | +0,6 | +30,1 % | +10,4 % | +1,5 | positive, sous la barre |
| gardée jusqu'au signal inverse, tous les marchés | 2160 | +3,519 % | 0,251 % | +3,447 % | +1,1 | +0,218 % | +0,1 | +14,7 % | +1,1 % | +1,3 | positive, sous la barre |
| gardée jusqu'au signal inverse, matières premières | 206 | +0,484 % | 0,286 % | -0,482 % | -0,5 | -1,607 % | -0,7 | -2,2 % | -7,6 % | -1,1 | perd, mangée par les frais |
| gardée jusqu'au signal inverse, crypto | 467 | +12,975 % | 0,538 % | +19,673 % | +1,0 | +3,327 % | +0,8 | +57,1 % | +22,0 % | +1,6 | positive, sous la barre |
| gardée jusqu'au signal inverse, devises | 445 | -0,545 % | 0,017 % | -1,274 % | -7,7 | -1,080 % | -5,2 | -7,3 % | -5,4 % | -10,1 | perd même sans frais |
| gardée jusqu'au signal inverse, indices | 409 | -0,939 % | 0,045 % | -2,042 % | -4,9 | -1,883 % | -3,4 | -10,8 % | -8,9 % | -8,6 | perd même sans frais |
| gardée jusqu'au signal inverse, actions | 633 | +3,269 % | 0,325 % | +3,407 % | +1,1 | -0,655 % | -0,2 | +13,6 % | -3,1 % | +0,6 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), marchés de la source | 2093 | +1,163 % | 0,280 % | +0,824 % | +0,9 | +0,357 % | +0,4 | +7,1 % | +5,2 % | +1,7 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), tous les marchés | 5177 | +0,339 % | 0,242 % | -0,205 % | -0,4 | -0,155 % | -0,3 | -2,0 % | -2,0 % | -0,3 | perd, mangée par les frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), matières premières | 504 | +0,100 % | 0,297 % | -0,245 % | -0,6 | -0,887 % | -1,5 | -2,6 % | -10,5 % | -1,7 | perd, mangée par les frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), crypto | 1120 | +2,314 % | 0,508 % | +2,414 % | +1,1 | +0,740 % | +0,5 | +15,3 % | +12,0 % | +2,0 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), devises | 973 | -0,162 % | 0,017 % | -0,364 % | -5,1 | -0,387 % | -4,5 | -4,4 % | -4,6 % | -7,3 | perd même sans frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), indices | 1027 | -0,440 % | 0,045 % | -0,772 % | -3,5 | -0,744 % | -3,3 | -9,7 % | -9,4 % | -6,0 | perd même sans frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), actions | 1553 | -0,178 % | 0,303 % | -0,977 % | -0,9 | -0,433 % | -0,6 | -9,6 % | -4,8 % | -1,5 | perd même sans frais |
| gardée jusqu'au signal inverse, LTCUSD (un des trois meilleurs marchés à la sélection) | 77 | +11,877 % | 0,543 % | +20,360 % | +1,2 | -5,806 % | -1,6 | +123,6 % | -49,7 % | +1,2 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), BCHUSD (un des trois meilleurs marchés à la sélection) | 148 | +1,490 % | 0,504 % | +2,679 % | +1,0 | -1,259 % | -0,7 | +37,8 % | -24,5 % | +0,7 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), OIL_BRENT (un des trois meilleurs marchés à la sélection) | 136 | +0,512 % | 0,090 % | +1,169 % | +1,0 | -1,262 % | -1,6 | +12,2 % | -19,3 % | +0,1 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardée jusqu'au signal inverse, marchés de la source | 68 | +1,761 % | 0,079 % | +0,993 % | +0,4 | -0,869 % | -0,5 | +5,4 % | -4,5 % | +0,2 | trop peu de trades |
| gardée jusqu'au signal inverse, tous les marchés | 301 | +1,093 % | 0,100 % | +0,768 % | +0,4 | -2,109 % | -1,0 | +3,6 % | -9,4 % | -1,9 | trop peu de trades |
| gardée jusqu'au signal inverse, matières premières | 37 | +6,418 % | 0,102 % | +5,590 % | +0,9 | +3,292 % | +0,4 | +23,6 % | +12,0 % | +0,0 | trop peu de trades |
| gardée jusqu'au signal inverse, crypto | 32 | +3,898 % | 0,107 % | +2,354 % | +0,4 | +0,659 % | +0,1 | +17,9 % | +4,4 % | +0,5 | trop peu de trades |
| gardée jusqu'au signal inverse, devises | 36 | -0,139 % | 0,054 % | -0,427 % | -0,5 | -1,810 % | -8,0 | -2,0 % | -10,2 % | -2,1 | trop peu de trades |
| gardée jusqu'au signal inverse, indices | 97 | -1,325 % | 0,015 % | -2,817 % | -2,6 | -2,155 % | -1,8 | -14,0 % | -11,6 % | -6,0 | trop peu de trades |
| gardée jusqu'au signal inverse, actions | 99 | +1,014 % | 0,198 % | +2,113 % | +0,5 | -4,261 % | -1,0 | +10,3 % | -21,1 % | -1,0 | trop peu de trades |
| sortie sur une clôture du mauvais côté de Kijun (convention), marchés de la source | 150 | +0,478 % | 0,080 % | -0,152 % | -0,2 | +0,527 % | +0,4 | -1,8 % | +5,4 % | +0,0 | trop peu de trades |
| sortie sur une clôture du mauvais côté de Kijun (convention), tous les marchés | 759 | +0,180 % | 0,093 % | +0,007 % | +0,0 | -0,614 % | -1,2 | +0,1 % | -7,1 % | -2,0 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), matières premières | 131 | +0,428 % | 0,085 % | +0,265 % | +0,3 | -0,180 % | -0,2 | +3,3 % | -2,3 % | -1,5 | trop peu de trades |
| sortie sur une clôture du mauvais côté de Kijun (convention), crypto | 74 | +1,001 % | 0,107 % | -0,164 % | -0,1 | +2,401 % | +0,7 | -2,7 % | +26,2 % | +0,3 | trop peu de trades |
| sortie sur une clôture du mauvais côté de Kijun (convention), devises | 76 | -0,031 % | 0,053 % | -0,139 % | -0,7 | -0,698 % | -2,8 | -1,4 % | -7,3 % | -2,6 | trop peu de trades |
| sortie sur une clôture du mauvais côté de Kijun (convention), indices | 253 | -0,385 % | 0,014 % | -0,642 % | -1,5 | -0,878 % | -3,1 | -7,3 % | -12,1 % | -4,3 | trop peu de trades |
| sortie sur une clôture du mauvais côté de Kijun (convention), actions | 225 | +0,473 % | 0,194 % | +0,653 % | +0,4 | -1,172 % | -0,8 | +7,2 % | -12,8 % | -0,8 | ne tient pas |

### Bandes VWAP à contre-pied : retour au VWAP depuis 2 écarts-types

Source : CrossTrade (« VWAP Reversion ») ; TradeZella pour les conventions (https://crosstrade.io/learn/trading-strategies/vwap-reversion). Aucun test publié. CrossTrade donne des attentes, pas des mesures : 55 à 65 % de gagnants avec ses filtres (45 % sans), facteur de profit 1,2 à 1,6, 2 à 5 trades par jour sur le contrat S&P 500.

Règle codée : classique ajouté. VWAP de la séance et ses bandes à 2 écarts-types (écart-type du cours typique autour du VWAP, pesé par le volume). Ligne principale, CrossTrade : une bougie touche la bande basse, sa mèche basse fait plus de deux fois son corps, elle clôture en hausse : achat à l'ouverture suivante, stop à 1 ATR(14) sous le bas de cette bougie, objectif au VWAP ; miroir à la vente. Pas de signal dans la première demi-heure, ni quand l'ADX(14) dépasse 25 ; à plat à 15 h 55. Ce qui s'écarte : la bougie doit aussi clôturer sous le VWAP (notre garde, pour que l'objectif soit du bon côté) ; l'objectif est le VWAP connu à l'entrée (le moteur ne déplace pas un objectif), plus une sortie à la clôture d'une bougie qui a rejoint le VWAP du moment ; les autres filtres de la page (première heure deux fois plus large que d'habitude, annonces économiques, heures conseillées) ne sont pas codés ; à la minute, bougies de 5 minutes (la page ne nomme que les 5 minutes de l'ADX) ; en bougies de 30 minutes la règle est bien plus grossière (une douzaine de bougies par séance, à plat à la clôture) ; volume du courtier, pas celui de la bourse ; ATR et ADX sont calculés sur les bougies de la séance seule, saut de la nuit compris ; en bougies de 30 minutes le stop est plus loin que l'objectif dans 19 trades sur 20 ; les jours fériés de New York sont retirés. Second réglage, les conventions usuelles (de mémoire ; TradeZella en décrit une proche, https://www.tradezella.com/blog/vwap-trading-strategy) : ordre à cours limité sur la bande à 2 écarts-types connue à l'ouverture de la bougie, stop à 3 écarts-types, objectif au VWAP, pas dans la première demi-heure ; « pas les jours de tendance » n'a pas de définition sourcée et n'est pas codé.

Relecture de la source : pages de CrossTrade et de TradeZella lues en ligne le 15 décembre 2026 ; aucune ne publie de test.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, marchés de la source | 257 | -0,009 % | 0,008 % | -0,010 % | -0,5 | -0,035 % | -0,9 | -0,5 % | -1,4 % | -0,9 | perd même sans frais |
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, tous les marchés | 257 | -0,009 % | 0,008 % | -0,010 % | -0,5 | -0,035 % | -0,9 | -0,5 % | -1,4 % | -0,9 | perd même sans frais |
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, indices | 257 | -0,009 % | 0,008 % | -0,010 % | -0,5 | -0,035 % | -0,9 | -0,5 % | -1,4 % | -0,9 | perd même sans frais |
| conventions usuelles : ordre sur la bande, stop à 3 écarts-types, marchés de la source | 5053 | -0,007 % | 0,008 % | -0,018 % | -3,6 | -0,010 % | -1,4 | -15,3 % | -8,3 % | -3,4 | perd même sans frais |
| conventions usuelles : ordre sur la bande, stop à 3 écarts-types, tous les marchés | 5053 | -0,007 % | 0,008 % | -0,018 % | -3,6 | -0,010 % | -1,4 | -15,3 % | -8,3 % | -3,4 | perd même sans frais |
| conventions usuelles : ordre sur la bande, stop à 3 écarts-types, indices | 5053 | -0,007 % | 0,008 % | -0,018 % | -3,6 | -0,010 % | -1,4 | -15,3 % | -8,3 % | -3,4 | perd même sans frais |
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, US100 (un des trois meilleurs marchés à la sélection) | 107 | -0,027 % | 0,008 % | -0,005 % | -0,2 | -0,132 % | -1,4 | -0,2 % | -4,0 % | -1,1 | perd même sans frais |
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, US500 (un des trois meilleurs marchés à la sélection) | 150 | +0,004 % | 0,008 % | -0,014 % | -0,6 | +0,022 % | +0,9 | -0,7 % | +1,1 % | -0,1 | ne tient pas |
| conventions usuelles : ordre sur la bande, stop à 3 écarts-types, US100 (un des trois meilleurs marchés à la sélection) | 2495 | -0,005 % | 0,008 % | -0,016 % | -2,7 | -0,006 % | -0,6 | -14,2 % | -4,6 % | -2,2 | perd même sans frais |
