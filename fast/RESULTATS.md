# Règles rapides : résultats du backtest

Position de 100 % du capital à chaque trade, sans levier, sans réinvestir autrement que par le capital courant. Le coût est celui d'un aller-retour complet. « Gain moyen par trade » est mesuré avant frais : c'est le chiffre à comparer au coût.

Un backtest décrit le passé avec des règles choisies aujourd'hui. Il ne prédit pas la suite.

## S&P 500 (SPY), bougies d'une heure

Du 09/01/2024 au 04/12/2026. Acheter et garder sur la période : +54,1 %.

| Règle | Trades | Par semaine | Trades gagnants | Gain moyen par trade | Résultat, sans frais | Résultat, spread 0,01 % | Résultat, spread 0,03 % | Pire baisse, spread 0,03 % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit) | 423 | 2,8 | 43 % | -0,003 % | -1,7 % | -5,7 % | -13,4 % | -18,2 % |
| Première bougie reprise sur la dernière | 725 | 4,8 | 49 % | -0,008 % | -6,0 % | -12,6 % | -24,4 % | -24,4 % |
| Cassure de la première bougie | 620 | 4,1 | 48 % | +0,014 % | +8,0 % | +1,5 % | -10,4 % | -16,4 % |

Porteur passif sur la période : -1,9 % pendant les séances, +57,4 % entre la clôture et l'ouverture suivante. Une règle qui sort chaque soir ne touche pas la seconde part.

Année par année, spread 0,01 % :

| Règle | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| Momentum intraday (zone de bruit) | -3,0 % | +1,0 % | -3,7 % |
| Première bougie reprise sur la dernière | -5,4 % | -2,5 % | -5,3 % |
| Cassure de la première bougie | -4,3 % | +5,0 % | +1,1 % |

## Nasdaq 100 (QQQ), bougies d'une heure

Du 09/01/2024 au 04/12/2026. Acheter et garder sur la période : +62,3 %.

| Règle | Trades | Par semaine | Trades gagnants | Gain moyen par trade | Résultat, sans frais | Résultat, spread 0,01 % | Résultat, spread 0,03 % | Pire baisse, spread 0,03 % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit) | 393 | 2,6 | 49 % | +0,057 % | +23,7 % | +19,0 % | +10,0 % | -10,9 % |
| Première bougie reprise sur la dernière | 725 | 4,8 | 48 % | -0,008 % | -5,8 % | -12,4 % | -24,3 % | -24,6 % |
| Cassure de la première bougie | 576 | 3,8 | 51 % | +0,025 % | +13,9 % | +7,6 % | -4,1 % | -20,8 % |

Porteur passif sur la période : -7,6 % pendant les séances, +76,3 % entre la clôture et l'ouverture suivante. Une règle qui sort chaque soir ne touche pas la seconde part.

Année par année, spread 0,01 % :

| Règle | 2024 | 2025 | 2026 |
| --- | --- | --- | --- |
| Momentum intraday (zone de bruit) | +3,6 % | +7,8 % | +6,5 % |
| Première bougie reprise sur la dernière | -6,3 % | -2,0 % | -4,7 % |
| Cassure de la première bougie | +2,2 % | +2,6 % | +2,6 % |

## S&P 500 (SPY), bougies de 30 minutes

Du 11/09/2026 au 04/12/2026. Acheter et garder sur la période : -5,0 %.

| Règle | Trades | Par semaine | Trades gagnants | Gain moyen par trade | Résultat, sans frais | Résultat, spread 0,01 % | Résultat, spread 0,03 % | Pire baisse, spread 0,03 % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit) | 41 | 3,4 | 34 % | +0,114 % | +4,7 % | +4,3 % | +3,4 % | -2,2 % |
| Première bougie reprise sur la dernière | 59 | 4,9 | 27 % | -0,079 % | -4,6 % | -5,1 % | -6,3 % | -6,6 % |
| Cassure de la première bougie | 55 | 4,6 | 47 % | +0,084 % | +4,6 % | +4,0 % | +2,9 % | -4,7 % |

Porteur passif sur la période : -9,2 % pendant les séances, +4,9 % entre la clôture et l'ouverture suivante. Une règle qui sort chaque soir ne touche pas la seconde part.

## Nasdaq 100 (QQQ), bougies de 30 minutes

Du 11/09/2026 au 04/12/2026. Acheter et garder sur la période : -8,7 %.

| Règle | Trades | Par semaine | Trades gagnants | Gain moyen par trade | Résultat, sans frais | Résultat, spread 0,01 % | Résultat, spread 0,03 % | Pire baisse, spread 0,03 % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit) | 44 | 3,7 | 48 % | +0,115 % | +5,0 % | +4,6 % | +3,7 % | -3,5 % |
| Première bougie reprise sur la dernière | 59 | 4,9 | 37 % | -0,026 % | -1,5 % | -2,1 % | -3,3 % | -4,6 % |
| Cassure de la première bougie | 53 | 4,4 | 53 % | +0,147 % | +7,9 % | +7,3 % | +6,2 % | -4,5 % |

Porteur passif sur la période : -9,6 % pendant les séances, +1,2 % entre la clôture et l'ouverture suivante. Une règle qui sort chaque soir ne touche pas la seconde part.

## Bitcoin, bougies d'une heure

Du 08/12/2022 au 07/12/2026. Acheter et garder sur la période : +167,9 %.

| Règle | Trades | Par semaine | Trades gagnants | Gain moyen par trade | Résultat, sans frais | Résultat, frais 0,20 % | Résultat, frais 0,50 % | Pire baisse, frais 0,50 % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit), achat seul | 1406 | 6,7 | 32 % | +0,062 % | +115,6 % | -87,1 % | -99,8 % | -99,8 % |
| Cassure de canal 24/12 bougies | 413 | 2,0 | 34 % | +0,159 % | +59,8 % | -30,0 % | -79,7 % | -85,4 % |
| Moyennes mobiles 12/48 bougies | 431 | 2,1 | 26 % | +0,266 % | +130,7 % | -2,5 % | -73,3 % | -81,7 % |

Année par année, frais 0,20 % :

| Règle | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit), achat seul | -0,5 % | -16,4 % | -48,7 % | -58,9 % | -26,3 % |
| Cassure de canal 24/12 bougies | -4,6 % | +33,1 % | +12,0 % | -39,5 % | -18,7 % |
| Moyennes mobiles 12/48 bougies | -4,9 % | +41,0 % | +67,8 % | -56,3 % | -0,7 % |

## Ether, bougies d'une heure

Du 08/12/2022 au 07/12/2026. Acheter et garder sur la période : +13,4 %.

| Règle | Trades | Par semaine | Trades gagnants | Gain moyen par trade | Résultat, sans frais | Résultat, frais 0,20 % | Résultat, frais 0,50 % | Pire baisse, frais 0,50 % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit), achat seul | 1389 | 6,7 | 31 % | +0,060 % | +92,3 % | -88,1 % | -99,8 % | -99,8 % |
| Cassure de canal 24/12 bougies | 422 | 2,0 | 35 % | +0,124 % | +24,6 % | -46,4 % | -84,9 % | -87,8 % |
| Moyennes mobiles 12/48 bougies | 464 | 2,2 | 27 % | +0,159 % | +38,8 % | -45,1 % | -86,4 % | -89,0 % |

Année par année, frais 0,20 % :

| Règle | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit), achat seul | +0,0 % | -39,8 % | -58,4 % | -31,6 % | -30,4 % |
| Cassure de canal 24/12 bougies | -3,7 % | -10,0 % | +1,1 % | -22,7 % | -20,8 % |
| Moyennes mobiles 12/48 bougies | -6,3 % | +11,7 % | +24,5 % | -40,6 % | -29,0 % |

## Bitcoin, bougies de 15 minutes

Du 07/12/2025 au 07/12/2026. Acheter et garder sur la période : -43,8 %.

| Règle | Trades | Par semaine | Trades gagnants | Gain moyen par trade | Résultat, sans frais | Résultat, frais 0,20 % | Résultat, frais 0,50 % | Pire baisse, frais 0,50 % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit), achat seul | 616 | 11,8 | 27 % | +0,022 % | +11,9 % | -67,4 % | -94,9 % | -95,0 % |
| Cassure de canal 24/12 bougies | 461 | 8,8 | 30 % | -0,143 % | -49,8 % | -80,1 % | -95,0 % | -95,1 % |
| Moyennes mobiles 12/48 bougies | 448 | 8,6 | 25 % | -0,045 % | -21,9 % | -68,1 % | -91,7 % | -92,3 % |

Année par année, frais 0,20 % :

| Règle | 2025 | 2026 |
| --- | --- | --- |
| Momentum intraday (zone de bruit), achat seul | -5,9 % | -65,3 % |
| Cassure de canal 24/12 bougies | -11,1 % | -77,6 % |
| Moyennes mobiles 12/48 bougies | -9,8 % | -64,7 % |

## Ether, bougies de 15 minutes

Du 07/12/2025 au 07/12/2026. Acheter et garder sur la période : -48,5 %.

| Règle | Trades | Par semaine | Trades gagnants | Gain moyen par trade | Résultat, sans frais | Résultat, frais 0,20 % | Résultat, frais 0,50 % | Pire baisse, frais 0,50 % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Momentum intraday (zone de bruit), achat seul | 663 | 12,7 | 23 % | +0,007 % | +0,2 % | -73,4 % | -96,4 % | -96,5 % |
| Cassure de canal 24/12 bougies | 445 | 8,5 | 32 % | -0,109 % | -41,8 % | -76,1 % | -93,7 % | -94,4 % |
| Moyennes mobiles 12/48 bougies | 466 | 8,9 | 24 % | -0,088 % | -39,2 % | -76,1 % | -94,1 % | -94,7 % |

Année par année, frais 0,20 % :

| Règle | 2025 | 2026 |
| --- | --- | --- |
| Momentum intraday (zone de bruit), achat seul | -7,4 % | -71,3 % |
| Cassure de canal 24/12 bougies | -11,7 % | -73,0 % |
| Moyennes mobiles 12/48 bougies | -11,4 % | -73,0 % |

## Limites

- Cours gratuits de Yahoo Finance et de Bitvavo : près de trois ans en bougies d'une heure pour les ETF américains, soixante séances seulement en bougies de 30 minutes. C'est trop court pour conclure sur une règle.
- Le momentum intraday est une version simplifiée de la règle publiée : décision à chaque clôture de bougie, sortie au retour dans la zone de bruit, taille fixe. L'article utilise des cours à la minute, un stop suiveur et un levier ajusté à la volatilité.
- Les ETF servent de substitut aux CFD sur indice. Le spread réel d'un CFD varie dans la journée, et une position gardée la nuit paie un financement.
- Les ordres sont supposés exécutés au cours de clôture de la bougie. En réel, le prix obtenu s'en écarte.
- Six règles testées sur les mêmes données : la meilleure du lot a de bonnes chances de l'être par hasard.
