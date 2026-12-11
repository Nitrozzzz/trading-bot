# Idées testées à la demande de Ben (10 décembre 2026)

Cours à 30 minutes de Capital.com, spread coté payé à chaque trade, sans levier. Sélection : 2024-2025. Contrôle : 2026. Une idée ne compte que si elle est positive sur les deux périodes, avec un t d'au moins 2 sur la première. Ce sont des backtests : l'écart d'exécution n'y est pas.

## 1 et 2. La dernière demi-heure reprend le sens de la première

Gao, Han, Li et Zhou (2018) l'ont mesuré sur l'ETF du S&P 500 de 1993 à 2013, et plus fort les jours agités. « Jours agités » : première demi-heure plus forte que les deux tiers des 60 jours précédents.

| Marché | Variante | Trades | Gagnants | Par an, 2024-2025 | t | Par an, 2026 | t | Pire baisse |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| US500 | tous les jours | 755 | 49 % | -2,6 % | -1,0 | -4,3 % | -1,6 | -9,5 % |
| US500 | jours agités | 254 | 46 % | -3,0 % | -1,7 | -3,1 % | -1,6 | -9,2 % |
| US100 | tous les jours | 756 | 49 % | -4,5 % | -1,4 | -0,3 % | -0,1 | -13,1 % |
| US100 | jours agités | 258 | 48 % | -1,3 % | -0,6 | -4,0 % | -1,6 | -6,6 % |
| US30 | tous les jours | 755 | 46 % | -5,1 % | -2,3 | -3,6 % | -1,6 | -13,7 % |
| US30 | jours agités | 259 | 48 % | -0,9 % | -0,6 | -2,1 % | -1,3 | -4,5 % |
| RTY | tous les jours | 756 | 50 % | -7,6 % | -2,6 | -6,1 % | -1,8 | -22,8 % |
| RTY | jours agités | 237 | 54 % | -2,8 % | -1,8 | -1,5 % | -0,8 | -7,2 % |
| DE40 | tous les jours | 758 | 51 % | +0,3 % | +0,2 | -2,7 % | -0,9 | -5,0 % |
| DE40 | jours agités | 252 | 54 % | +0,5 % | +0,3 | +1,5 % | +0,8 | -2,4 % |
| FR40 | tous les jours | 747 | 52 % | -1,6 % | -0,9 | -3,1 % | -1,1 | -7,1 % |
| FR40 | jours agités | 254 | 54 % | -0,3 % | -0,2 | -0,4 % | -0,2 | -3,1 % |
| EU50 | tous les jours | 758 | 52 % | -8,0 % | -4,0 | -4,9 % | -1,6 | -20,7 % |
| EU50 | jours agités | 261 | 53 % | -2,1 % | -1,4 | -1,3 % | -0,6 | -5,8 % |
| UK100 | tous les jours | 757 | 52 % | -2,5 % | -1,5 | -8,1 % | -3,4 | -12,9 % |
| UK100 | jours agités | 244 | 50 % | -1,4 % | -1,0 | -1,2 % | -0,8 | -4,5 % |

## 3. Taille réglée sur la volatilité

Les quatre règles du compte Règles, à taille fixe puis avec une taille qui baisse quand le marché s'agite (volatilité habituelle divisée par celle des 20 derniers jours, entre 0,25 et 4, connue la veille).

| Marché | Règle | Variante | Poids moyen | Par an, 2024-2025 | t | Par an, 2026 | t | Pire baisse |
|---|---|---|---:|---:|---:|---:|---:|---:|
| US100 | zone de bruit | taille fixe | 1,00 | +9,8 % | +1,5 | +7,5 % | +0,9 | -6,2 % |
| US100 | zone de bruit | taille selon la volatilité | 1,01 | +9,0 % | +1,5 | +7,7 % | +1,0 | -9,3 % |
| DE40 | zone de bruit | taille fixe | 1,00 | +7,8 % | +1,8 | +4,7 % | +0,7 | -7,7 % |
| DE40 | zone de bruit | taille selon la volatilité | 0,91 | +7,2 % | +1,9 | +5,6 % | +0,9 | -6,6 % |
| GOLD | sens de l'ouverture | taille fixe | 1,00 | +14,4 % | +2,3 | +8,6 % | +0,6 | -10,7 % |
| GOLD | sens de l'ouverture | taille selon la volatilité | 0,83 | +12,4 % | +2,2 | +3,6 % | +0,4 | -7,1 % |
| USDJPY | cassure de la première demi-heure | taille fixe | 1,00 | +6,4 % | +1,6 | +3,9 % | +0,9 | -5,5 % |
| USDJPY | cassure de la première demi-heure | taille selon la volatilité | 1,18 | +7,6 % | +1,8 | +6,5 % | +1,0 | -5,7 % |

## 7. Zone de bruit : une sortie plus large (demande de Ben du 10 décembre)

La règle en place coupe la position dès que le cours rentre dans la zone de bruit. Le 10 décembre, sur l'Allemagne 40, elle a ainsi fait cinq trades pour -132 points au total ; la vente de 9 h 30 gardée jusqu'à 17 h 30 aurait fini à +247 points. Un jour ne prouve rien : voici les mêmes entrées avec des sorties plus larges sur trois ans. « Écart avec la règle en place » est le t de la différence de gain, jour par jour, entre la variante et la règle en place : en dessous de 2, la différence peut venir du hasard.

| Marché | Sortie | Trades | Gagnants | Par an, 2024-2025 | t | Par an, 2026 | t | Écart avec la règle en place (t) | Pire jour | Jours à plus de 1 % de perte |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DE40 | règle en place : coupe dès que le cours rentre dans la zone | 760 | 36 % | +7,8 % | +1,8 | +4,7 % | +0,7 | n. d. | -1,6 % | 5 |
| DE40 | coupe après 2 bougies de suite dans la zone | 643 | 42 % | +8,6 % | +1,9 | +7,3 % | +1,0 | +0,9 | -1,6 % | 7 |
| DE40 | coupe après 3 bougies de suite dans la zone | 598 | 42 % | +8,8 % | +1,9 | +4,4 % | +0,5 | +0,3 | -2,1 % | 9 |
| DE40 | coupe si le cours est rentré de 10 % de la largeur de la zone | 638 | 37 % | +8,6 % | +2,0 | +6,7 % | +0,9 | +0,9 | -1,6 % | 4 |
| DE40 | coupe si le cours est rentré de 25 % de la largeur de la zone | 556 | 43 % | +8,1 % | +1,7 | +8,9 % | +1,1 | +0,8 | -2,1 % | 5 |
| DE40 | garde jusqu'à la fin de la séance | 513 | 52 % | +10,8 % | +2,0 | +8,6 % | +0,9 | +1,1 | -3,2 % | 19 |
| US100 | règle en place : coupe dès que le cours rentre dans la zone | 577 | 41 % | +9,8 % | +1,5 | +7,5 % | +0,9 | n. d. | -1,6 % | 10 |
| US100 | coupe après 2 bougies de suite dans la zone | 492 | 47 % | +9,3 % | +1,3 | +12,3 % | +1,4 | +0,6 | -1,8 % | 10 |
| US100 | coupe après 3 bougies de suite dans la zone | 465 | 50 % | +8,6 % | +1,1 | +12,5 % | +1,4 | +0,3 | -2,2 % | 16 |
| US100 | coupe si le cours est rentré de 10 % de la largeur de la zone | 493 | 43 % | +8,3 % | +1,3 | +8,0 % | +0,9 | -0,6 | -1,8 % | 11 |
| US100 | coupe si le cours est rentré de 25 % de la largeur de la zone | 449 | 49 % | +8,9 % | +1,2 | +10,2 % | +1,1 | +0,1 | -2,0 % | 13 |
| US100 | garde jusqu'à la fin de la séance | 427 | 56 % | +9,8 % | +1,2 | +12,8 % | +1,2 | +0,4 | -5,3 % | 23 |

Gain de chaque année (somme des rendements, sans levier) :

| Marché | Sortie | 2024 | 2025 | 2026 |
|---|---|---:|---:|---:|
| DE40 | règle en place : coupe dès que le cours rentre dans la zone | +6,4 % | +9,3 % | +4,4 % |
| DE40 | coupe après 2 bougies de suite dans la zone | +6,2 % | +11,0 % | +6,8 % |
| DE40 | coupe après 3 bougies de suite dans la zone | +5,2 % | +12,3 % | +4,0 % |
| DE40 | coupe si le cours est rentré de 10 % de la largeur de la zone | +5,7 % | +11,5 % | +6,2 % |
| DE40 | coupe si le cours est rentré de 25 % de la largeur de la zone | +6,3 % | +9,8 % | +8,2 % |
| DE40 | garde jusqu'à la fin de la séance | +9,8 % | +11,7 % | +8,0 % |
| US100 | règle en place : coupe dès que le cours rentre dans la zone | +9,0 % | +10,4 % | +7,0 % |
| US100 | coupe après 2 bougies de suite dans la zone | +8,6 % | +10,0 % | +11,4 % |
| US100 | coupe après 3 bougies de suite dans la zone | +9,8 % | +7,3 % | +11,6 % |
| US100 | coupe si le cours est rentré de 10 % de la largeur de la zone | +8,7 % | +7,8 % | +7,4 % |
| US100 | coupe si le cours est rentré de 25 % de la largeur de la zone | +11,3 % | +6,5 % | +9,5 % |
| US100 | garde jusqu'à la fin de la séance | +10,3 % | +9,4 % | +11,9 % |

Lecture : sur l'Allemagne 40, garder la position jusqu'à la fin de la séance fait mieux que la règle en place chacune des trois années, et couper après deux bougies aussi sur deux années sur trois. Mais aucun écart n'atteint un t de 2 : l'avantage n'est pas établi, il est seulement du bon côté. En échange, les mauvais jours sont plus gros (pire jour doublé). Sur l'US Tech 100, rien de net en 2024-2025, mieux en 2026. Le stop garanti du bot (2,5 %) et l'écart d'exécution ne sont pas dans ce calcul.

## Restent à tester

- 4. Annonces macro américaines (inflation, emploi, Fed) : suivre la première réaction, ou éviter ces jours-là.
- 5. Limite d'exposition par groupe de marchés liés : comparée sur les trades du rejeu, jamais imposée.
- 6. Sorties comparées sur les mêmes entrées : heure fixe, stop fixe, stop suiveur, moitié au premier objectif.
