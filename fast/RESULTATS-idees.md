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

## Restent à tester

- 4. Annonces macro américaines (inflation, emploi, Fed) : suivre la première réaction, ou éviter ces jours-là.
- 5. Limite d'exposition par groupe de marchés liés : comparée sur les trades du rejeu, jamais imposée.
- 6. Sorties comparées sur les mêmes entrées : heure fixe, stop fixe, stop suiveur, moitié au premier objectif.
