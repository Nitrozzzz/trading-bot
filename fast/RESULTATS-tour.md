# Tour des marchés : des règles de day trading classiques, choisies sur 2024-2025 et vérifiées sur 2026

333 combinaisons : 6 règles tenues en séance et 3 règles tenues la nuit, sur 25 marchés de Capital.com (indices, matières premières, devises, crypto, actions américaines), bougies de 30 minutes depuis janvier 2024. Les marchés cotés jour et nuit sont testés sur trois séances : Asie, Londres, New York.

Taille fixe, sans levier : les gains sont en pourcentage de la position, additionnés. Ordres au cours de clôture de la bougie, spread coté à cette bougie déduit à chaque entrée et sortie, financement de Capital.com déduit pour les positions gardées la nuit.

Une règle est retenue si, sur 2024-2025 seulement, son gain net a un t d'au moins 2, garde ce t une fois retirée la part due au sens du marché, et reste positif avec un spread doublé. 2026 n'a pas servi à choisir : c'est le contrôle.

## Ce qui passe la sélection, et ce que ça donne en 2026

| Marché | Séance | Règle | Trades | Gain moyen par trade, avant frais | Spread payé | 2024-2025, par an | t | t hors sens du marché | 2026 | t 2026 | 2026, spread doublé |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Or | New York | Sens de l'ouverture gardé toute la séance | 759 | +0,061 % | 0,013 % | +14,4 % | 2,3 | 2,3 | +8,0 % | 0,6 | +5,2 % |

1 combinaisons retenues sur 333. Le hasard seul en ferait passer environ 8 (2,3 % des combinaisons dépassent t = 2 sans aucun avantage). En 2026, 1 sur 1 restent positives ; une règle sans avantage a un peu moins d'une chance sur deux de l'être, à cause des frais.

Repère : la moyenne des 333 combinaisons en 2026, retenues ou non, est de -14,3 %, et 23 % sont positives.

## Les règles retenues, tenues ensemble

Capital partagé entre les règles retenues, chacune pesée à l'inverse de sa volatilité de 2024-2025. Sans levier.

| Période | Gain | Par an | t | Pire baisse |
| --- | --- | --- | --- | --- |
| 2024-2025 (a servi à choisir : flatteur par construction) | +28,7 % | +14,4 % | 2,3 | -5,3 % |
| 2026 (contrôle) | +8,0 % | +8,6 % | 0,6 | -10,7 % |

Levier où la pire baisse mesurée coûterait la moitié du compte : 4,7. À ce levier, le gain de 2026 serait de +37,5 %, et la pire baisse de 50 %.

## Par règle, tous marchés confondus

| Règle | Combinaisons | Retenues | t médian 2024-2025 | Gain moyen 2024-2025, par an | Gain moyen 2026 | Positives en 2026 |
| --- | --- | --- | --- | --- | --- | --- |
| Momentum (sortie de la zone de bruit) | 43 | 0 | -1,4 | -10,7 % | -8,2 % | 33 % |
| Contre la sortie de la zone de bruit | 43 | 0 | -1,9 | -19,5 % | -17,4 % | 21 % |
| Cassure de la première demi-heure | 43 | 0 | -1,2 | -14,0 % | -11,5 % | 21 % |
| Sens de l'ouverture gardé toute la séance | 43 | 1 | -0,8 | -15,0 % | -9,8 % | 33 % |
| Contre le sens de l'ouverture | 43 | 0 | -1,6 | -26,4 % | -24,1 % | 12 % |
| Première demi-heure reprise sur la dernière | 43 | 0 | -4,0 | -19,2 % | -17,3 % | 5 % |
| Cassure de canal, un jour / un demi-jour | 25 | 0 | -0,9 | -16,0 % | -6,8 % | 36 % |
| Moyennes mobiles, un quart de jour / un jour | 25 | 0 | -1,0 | -14,4 % | -13,2 % | 36 % |
| Retour à la moyenne, bande de 2 écarts-types sur un jour | 25 | 0 | -1,0 | -26,0 % | -19,0 % | 20 % |

## Par famille de marchés

| Famille | Combinaisons | Retenues | Gain moyen 2024-2025, par an | Gain moyen 2026 | Positives en 2026 |
| --- | --- | --- | --- | --- | --- |
| Indices | 72 | 0 | -5,5 % | -4,0 % | 24 % |
| Matières premières | 84 | 1 | -19,1 % | -18,0 % | 26 % |
| Devises | 63 | 0 | -2,1 % | -2,3 % | 21 % |
| Crypto | 42 | 0 | -39,8 % | -22,5 % | 19 % |
| Actions | 72 | 0 | -29,2 % | -26,2 % | 22 % |

## Limites

- Trois ans de cours seulement, dont onze mois de contrôle. Un contrôle positif sur onze mois reste un indice, pas une preuve.
- Les ordres sont supposés exécutés au cours de clôture de la bougie. Sur le premier trade réel de la démo (US Tech 100, 9 déc. 2026), l'écart entre prix décidé et prix obtenu a coûté 0,10 % sur l'aller-retour, plus que le spread coté.
- Le stop garanti exigé sur le compte, et sa prime quand il est touché, ne sont pas simulés.
- Les règles sont celles qu'on trouve décrites partout, avec un seul réglage chacune. D'autres réglages donneraient d'autres chiffres ; les essayer tous puis garder le meilleur fabriquerait un résultat flatteur.
- Le détail des combinaisons est dans fast/data/tour/resultats.csv.
