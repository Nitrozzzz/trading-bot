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
| US100 | zone de bruit | taille fixe | 1,00 | +9,4 % | +1,5 | +6,0 % | +0,7 | -6,9 % |
| US100 | zone de bruit | taille selon la volatilité | 1,01 | +8,8 % | +1,5 | +5,8 % | +0,7 | -9,3 % |
| DE40 | zone de bruit | taille fixe | 1,00 | +7,8 % | +1,8 | +4,6 % | +0,6 | -7,7 % |
| DE40 | zone de bruit | taille selon la volatilité | 0,91 | +7,2 % | +1,9 | +5,5 % | +0,9 | -6,6 % |
| GOLD | sens de l'ouverture | taille fixe | 1,00 | +14,4 % | +2,3 | +8,6 % | +0,6 | -10,7 % |
| GOLD | sens de l'ouverture | taille selon la volatilité | 0,83 | +12,4 % | +2,2 | +3,6 % | +0,4 | -7,1 % |
| USDJPY | cassure de la première demi-heure | taille fixe | 1,00 | +6,4 % | +1,6 | +3,9 % | +0,9 | -5,5 % |
| USDJPY | cassure de la première demi-heure | taille selon la volatilité | 1,18 | +7,6 % | +1,8 | +6,5 % | +1,0 | -5,7 % |

## 7. Zone de bruit : une sortie plus large (demande de Ben du 10 décembre)

La règle en place coupe la position dès que le cours rentre dans la zone de bruit. Le 10 décembre, sur l'Allemagne 40, elle a ainsi fait cinq trades pour -132 points au total ; la vente de 9 h 30 gardée jusqu'à 17 h 30 aurait fini à +247 points. Un jour ne prouve rien : voici les mêmes entrées avec des sorties plus larges sur trois ans. « Écart avec la règle en place » est le t de la différence de gain, jour par jour, entre la variante et la règle en place : en dessous de 2, la différence peut venir du hasard.

| Marché | Sortie | Trades | Gagnants | Par an, 2024-2025 | t | Par an, 2026 | t | Écart avec la règle en place (t) | Pire jour | Jours à plus de 1 % de perte |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DE40 | règle en place : coupe dès que le cours rentre dans la zone | 762 | 36 % | +7,8 % | +1,8 | +4,6 % | +0,6 | n. d. | -1,6 % | 5 |
| DE40 | coupe après 2 bougies de suite dans la zone | 645 | 42 % | +8,6 % | +1,9 | +7,0 % | +0,9 | +0,9 | -1,6 % | 7 |
| DE40 | coupe après 3 bougies de suite dans la zone | 600 | 42 % | +8,8 % | +1,9 | +4,0 % | +0,5 | +0,2 | -2,1 % | 9 |
| DE40 | coupe si le cours est rentré de 10 % de la largeur de la zone | 640 | 37 % | +8,6 % | +2,0 | +6,3 % | +0,9 | +0,9 | -1,6 % | 4 |
| DE40 | coupe si le cours est rentré de 25 % de la largeur de la zone | 557 | 43 % | +8,1 % | +1,7 | +8,6 % | +1,1 | +0,8 | -2,1 % | 5 |
| DE40 | garde jusqu'à la fin de la séance | 514 | 52 % | +10,8 % | +2,0 | +8,3 % | +0,9 | +1,1 | -3,2 % | 19 |
| US100 | règle en place : coupe dès que le cours rentre dans la zone | 585 | 40 % | +9,4 % | +1,5 | +6,0 % | +0,7 | n. d. | -1,6 % | 10 |
| US100 | coupe après 2 bougies de suite dans la zone | 499 | 46 % | +9,1 % | +1,3 | +10,8 % | +1,2 | +0,7 | -1,8 % | 10 |
| US100 | coupe après 3 bougies de suite dans la zone | 471 | 49 % | +8,4 % | +1,1 | +10,8 % | +1,2 | +0,3 | -2,2 % | 16 |
| US100 | coupe si le cours est rentré de 10 % de la largeur de la zone | 499 | 42 % | +8,0 % | +1,2 | +6,5 % | +0,7 | -0,6 | -1,8 % | 11 |
| US100 | coupe si le cours est rentré de 25 % de la largeur de la zone | 452 | 49 % | +9,1 % | +1,3 | +8,5 % | +0,9 | +0,2 | -2,0 % | 13 |
| US100 | garde jusqu'à la fin de la séance | 429 | 55 % | +10,9 % | +1,3 | +10,9 % | +1,0 | +0,7 | -5,3 % | 22 |

Gain de chaque année (somme des rendements, sans levier) :

| Marché | Sortie | 2024 | 2025 | 2026 |
|---|---|---:|---:|---:|
| DE40 | règle en place : coupe dès que le cours rentre dans la zone | +6,4 % | +9,3 % | +4,3 % |
| DE40 | coupe après 2 bougies de suite dans la zone | +6,2 % | +11,0 % | +6,5 % |
| DE40 | coupe après 3 bougies de suite dans la zone | +5,2 % | +12,3 % | +3,7 % |
| DE40 | coupe si le cours est rentré de 10 % de la largeur de la zone | +5,7 % | +11,5 % | +5,9 % |
| DE40 | coupe si le cours est rentré de 25 % de la largeur de la zone | +6,3 % | +9,8 % | +8,0 % |
| DE40 | garde jusqu'à la fin de la séance | +9,8 % | +11,7 % | +7,7 % |
| US100 | règle en place : coupe dès que le cours rentre dans la zone | +8,4 % | +10,5 % | +5,6 % |
| US100 | coupe après 2 bougies de suite dans la zone | +8,0 % | +10,3 % | +10,1 % |
| US100 | coupe après 3 bougies de suite dans la zone | +9,6 % | +7,1 % | +10,0 % |
| US100 | coupe si le cours est rentré de 10 % de la largeur de la zone | +8,2 % | +7,8 % | +6,1 % |
| US100 | coupe si le cours est rentré de 25 % de la largeur de la zone | +11,1 % | +6,9 % | +7,9 % |
| US100 | garde jusqu'à la fin de la séance | +10,7 % | +11,1 % | +10,1 % |

Lecture : sur l'Allemagne 40, garder la position jusqu'à la fin de la séance fait mieux que la règle en place chacune des trois années, et couper après deux bougies aussi sur deux années sur trois. Mais aucun écart n'atteint un t de 2 : l'avantage n'est pas établi, il est seulement du bon côté. En échange, les mauvais jours sont plus gros (pire jour doublé). Sur l'US Tech 100, rien de net en 2024-2025, mieux en 2026. Le stop garanti du bot (2,5 %) et l'écart d'exécution ne sont pas dans ce calcul.

## 4. Annonces macro américaines (inflation, emploi, Fed)

Dates réelles de publication de janvier 2024 à décembre 2026, reports dus aux fermetures de l'administration compris : 35 publications pour l'inflation, 35 publications pour l'emploi, 24 publications pour la Fed. Inflation et emploi sortent à 8 h 30 à New York (14 h 30 à Paris), la décision de la Fed à 14 h (20 h à Paris).

### Suivre la première réaction

La bougie de 30 minutes de l'annonce donne le sens ; la position est prise à sa clôture et gardée jusqu'à 16 h à New York. Sur les indices, fermés à 8 h 30 dans nos données, la réaction se lit sur la première bougie de la séance depuis la clôture de la veille. Cinq marchés fixés d'avance, spread payé. Gain net moyen par annonce :

| Annonce | Marché | Annonces, 2024-2025 | Gain moyen | t | Annonces, 2026 | Gain moyen | t | Gagnants, tout |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| inflation | US500 | 23 | -0,066 % | -0,5 | 11 | +0,058 % | +0,4 | 41 % |
| inflation | US100 | 23 | +0,117 % | +0,7 | 11 | +0,043 % | +0,2 | 41 % |
| inflation | GOLD | 23 | +0,102 % | +0,8 | 11 | -0,288 % | -1,4 | 56 % |
| inflation | EURUSD | 23 | -0,140 % | -1,8 | 11 | -0,022 % | -0,4 | 35 % |
| inflation | USDJPY | 23 | -0,100 % | -1,5 | 11 | -0,056 % | -0,9 | 50 % |
| inflation | les cinq ensemble | 23 | -0,017 % | -0,2 | 11 | -0,053 % | -1,0 | 47 % |
| emploi | US500 | 23 | +0,038 % | +0,2 | 11 | +0,079 % | +0,4 | 53 % |
| emploi | US100 | 23 | +0,003 % | +0,0 | 11 | +0,097 % | +0,3 | 53 % |
| emploi | GOLD | 23 | +0,016 % | +0,1 | 11 | +0,185 % | +0,5 | 50 % |
| emploi | EURUSD | 23 | -0,035 % | -0,6 | 12 | -0,014 % | -0,2 | 37 % |
| emploi | USDJPY | 23 | +0,021 % | +0,3 | 12 | -0,155 % | -3,2 | 31 % |
| emploi | les cinq ensemble | 23 | +0,009 % | +0,1 | 12 | +0,036 % | +0,2 | 54 % |
| Fed | US500 | 16 | +0,087 % | +0,5 | 7 | +0,041 % | +0,2 | 43 % |
| Fed | US100 | 16 | +0,068 % | +0,3 | 7 | -0,040 % | -0,1 | 48 % |
| Fed | GOLD | 16 | +0,043 % | +0,2 | 8 | +0,007 % | +0,0 | 54 % |
| Fed | EURUSD | 16 | -0,059 % | -0,7 | 8 | +0,007 % | +0,1 | 46 % |
| Fed | USDJPY | 16 | -0,082 % | -0,7 | 8 | -0,063 % | -0,7 | 46 % |
| Fed | les cinq ensemble | 16 | +0,011 % | +0,1 | 8 | -0,077 % | -0,3 | 46 % |

Aucune ligne n'est positive sur les deux périodes avec un t d'au moins 2 sur la première : suivre la première réaction ne rapporte rien de mesurable. Avec une trentaine d'annonces par ligne, seul un effet très fort se verrait.

### Éviter ces jours-là

Les quatre règles du compte Règles, les jours d'annonce (les trois types réunis) et les autres jours. « Écart » est le t de la différence entre les deux moyennes.

| Marché | Règle | Jours d'annonce | Gain moyen ces jours-là | t | Gain moyen les autres jours | Écart (t) | Par an, tous les jours, 2024-2025 | 2026 | Par an sans les jours d'annonce, 2024-2025 | 2026 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US100 | zone de bruit | 90 | +0,165 % | +2,7 | +0,014 % | +2,3 | +9,4 % | +6,0 % | +3,7 % | +2,3 % |
| DE40 | zone de bruit | 91 | +0,061 % | +1,2 | +0,022 % | +0,7 | +7,8 % | +4,6 % | +4,0 % | +7,0 % |
| GOLD | sens de l'ouverture | 91 | -0,039 % | -0,4 | +0,060 % | -1,1 | +14,4 % | +8,6 % | +13,2 % | +14,9 % |
| USDJPY | cassure de la première demi-heure | 93 | +0,054 % | +1,1 | +0,017 % | +0,7 | +6,4 % | +3,9 % | +4,2 % | +3,3 % |

Règles nettement meilleures les jours d'annonce (écart d'au moins 2) : US100. Les en priver leur retirerait une grande part de leur gain. Aucune règle n'est nettement moins bonne ces jours-là : rien ne justifie de les éviter.

Sources : https://www.bls.gov/bls/news-release/cpi.htm, https://www.bls.gov/bls/news-release/empsit.htm, https://www.bls.gov/bls/2025-lapse-revised-release-dates.htm, https://www.bls.gov/schedule/news_release/cpi.htm, https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm.

## 5 et 6. Limite par groupe de marchés, sorties comparées

Ces deux comparaisons demandent les cours à la minute : elles sont faites par le rejeu de l'explorateur, dans fast/RESULTATS-sorties.md.
