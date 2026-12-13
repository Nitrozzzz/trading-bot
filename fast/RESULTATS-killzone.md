# La méthode de la vidéo Kasper Trading (or, 50 €), mise en règle et mesurée

Vidéo TikTok du 19 octobre 2026 envoyée par Ben le 13 décembre 2026 : sur l'or en bougies de 10 minutes, l'auteur trace chaque matin les derniers creux et sommets, attend que le cours casse un creux pendant une de ses trois fenêtres horaires, achète dans une zone juste dessous, vise le plus haut sommet encore intact et sort par paliers. Ce fichier est écrit par `python -m fast.killzone`. Aucun ordre n'est passé.

## La règle

1. Les niveaux. Un creux est le plus bas des 3 heures de chaque côté, un sommet le plus haut. Un niveau compte 3 jours de cotation.
2. Les fenêtres : 4 h à 6 h, 10 h à 12 h, 16 h à 18 h, heure de Paris. C'est l'heure de l'achat qui compte.
3. L'entrée, après le passage du cours sous un creux encore intact. La zone d'achat de la vidéo est tracée à l'œil : elle ne se code pas à l'identique. Deux entrées la remplacent. « Reprise » : achat à l'ouverture qui suit la première clôture repassée au-dessus du creux, stop un écart sous le plus bas du passage. « Sous le creux » : ordre d'achat posé d'avance 0,15 % sous le creux, stop 0,30 % sous l'ordre. L'entrée suit de 2 heures au plus la bougie du passage. Quand plusieurs ordres sont servis dans la même bougie, le plus haut, touché le premier, est celui qui est pris.
4. L'objectif : un écart sous le plus haut sommet encore intact, à 2 fois le risque au moins.
5. Les paliers : à +1 fois le risque le stop remonte au prix d'entrée, à +2 fois les deux tiers sont vendus, le dernier tiers court jusqu'à l'objectif.

La vente est le miroir. Six versions : les deux entrées de la vidéo, les mêmes avec un objectif fixe à 4 fois le risque et sans palier (pour voir ce que les paliers apportent), et les mêmes à toute heure (pour voir ce que les fenêtres apportent). Une position à la fois par marché et par version, fermée à la clôture de la bougie ouverte 24 heures après l'entrée, ou avant une coupure de plus de deux heures (les ordres « sous le creux » restent posés pendant la coupure). Le risque vaut au moins 3 fois l'écart achat-vente. Réglages fixés avant tout résultat d'après la vidéo, jamais retouchés. Une relecture du 13 décembre 2026 a corrigé quatre points de calcul sans toucher aux réglages : l'ordre des exécutions dans une bougie, l'heure testée sur l'achat, la clôture de la bougie d'entrée, l'écart connu avant l'achat.

Prix : achat au prix vendeur, vente au prix acheteur, donc l'écart est payé. Dans une même bougie le stop de départ passe avant tout le reste (choix prudent), mais le stop remonté à l'entrée ne joue qu'à la bougie suivante (choix qui ne l'est pas). Dans la bougie où un ordre « sous le creux » est servi, seule la clôture compte pour les paliers. Une bougie de 30 minutes de l'or est du même ordre que le risque : l'ordre des cours à l'intérieur, que ces données ne donnent pas, y décide d'une bonne part des trades. Pour l'or, les bougies de 5 minutes font foi. Les frais de nuit et la prime du stop garanti de Capital.com ne sont pas comptés.

Limites. Les réglages de l'entrée « sous le creux » (0,15 % et 0,30 %) viennent des deux ordres montrés dans la vidéo, qui sont dans la période mesurée : ces deux gains ne sont pas une preuve indépendante. L'entrée « reprise » prend souvent un stop plus serré que ceux de la vidéo (10 à 16 $). La zone tracée à l'œil et la vente « quand le gain me satisfait » ne se mesurent pas : le test juge la partie mécanique de la méthode.

Lecture : le t compte pour un seul essai les trades ouverts dans le même quart d'heure. À 2 ou plus une ligne est « à confirmer », et elle ne « tient » que si ses deux périodes sont positives. Avec autant de lignes, une sur vingt environ passe la barre par hasard. « Gain en risques » : gain moyen divisé par la distance au stop.

## Contrôle : la règle retrouve-t-elle les trades de la vidéo ?

Vidéo, lundi 21 septembre 2026 vers 16 h 10 à Paris, achat rejoué après coup : entrée 4337,14, stop 4321,16, objectif 4399,37, deux tiers vendus puis sortie à l'entrée, soit +1,54 fois le risque. Son ordre réel du même jour : entrée 4326,07, stop 4317,80. Deuxième exemple, mardi 22 vers 10 h : achat vers 4 299, stop 4 285,60. Ce que la règle voit sur l'or en bougies de 10 minutes à ces deux moments, sans condition d'heure :

| Heure de Paris | Entrée | Prix | Stop | Sommet visé | Issue | Gain en risques |
|---|---|---:|---:|---:|---|---:|
| 21/09 16 h 00 | sous | 4327,85 | 4314,87 | 4398,94 | partiel puis entrée | +1,33 |
| 21/09 16 h 00 | sous | 4333,64 | 4320,64 | 4398,94 | partiel puis entrée | +1,33 |
| 21/09 16 h 10 | reprise | 4337,51 | 4322,23 | 4399,19 | entrée | +0,00 |
| 21/09 16 h 30 | reprise | 4341,67 | 4322,23 | 4399,19 | entrée | +0,00 |
| 22/09 10 h 10 | reprise | 4311,43 | 4298,76 | 4399,19 | stop | -1,00 |
| 22/09 10 h 20 | sous | 4298,65 | 4285,76 | 4399,19 | durée | +1,80 |

## Version approchée en bougies de 30 minutes, depuis 2024

25 marchés du dépôt (jour et nuit pour l'or, l'argent, le pétrole, le gaz, trois devises, bitcoin et ether ; séance du marché pour les indices et les actions), du 02/01/2024 au 10/12/2026 : 55618 trades. Périodes : 2024-2025 puis 2026. La vidéo travaille en 10 et 15 minutes : ces bougies de 30 minutes sont plus grossières.

| Version | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| reprise, fenêtres, 4 fois le risque, sans palier | 8565 | 4583 | -0,063 % | +0,006 % | 0,069 % | 30 % | -0,11 | -3,1 | -0,038 % | -0,113 % | à couper |
| reprise, fenêtres, sommet, paliers | 7675 | 4364 | -0,068 % | -0,001 % | 0,067 % | 28 % | -0,12 | -4,3 | -0,050 % | -0,103 % | à couper |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 4238 | 2805 | -0,052 % | -0,012 % | 0,040 % | 25 % | -0,17 | -4,7 | -0,058 % | -0,041 % | à couper |
| reprise, toute heure, sommet, paliers | 17873 | 12251 | -0,057 % | +0,004 % | 0,061 % | 27 % | -0,12 | -6,8 | -0,050 % | -0,071 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 3953 | 2670 | -0,057 % | -0,017 % | 0,040 % | 25 % | -0,19 | -6,8 | -0,059 % | -0,055 % | à couper |
| sous le creux, toute heure, sommet, paliers | 13314 | 8495 | -0,068 % | -0,023 % | 0,045 % | 22 % | -0,23 | -16,3 | -0,065 % | -0,074 % | à couper |

Par classe d'actifs, les deux versions de la vidéo :

| Version | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sous le creux, fenêtres, sommet, paliers | Devises | 441 | 397 | -0,004 % | +0,004 % | 0,008 % | 37 % | -0,01 | +0,2 | +0,004 % | -0,028 % | rien de net |
| reprise, fenêtres, sommet, paliers | Devises | 1338 | 1216 | -0,004 % | +0,004 % | 0,008 % | 25 % | -0,11 | -0,4 | +0,000 % | -0,012 % | rien de net |
| reprise, fenêtres, sommet, paliers | Indices | 1822 | 1331 | -0,010 % | +0,003 % | 0,013 % | 33 % | -0,07 | -0,5 | +0,002 % | -0,033 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | Indices | 1038 | 748 | -0,023 % | -0,008 % | 0,014 % | 33 % | -0,08 | -0,6 | -0,030 % | -0,009 % | rien de net |
| reprise, fenêtres, sommet, paliers | Matières premières | 1586 | 1425 | -0,067 % | -0,005 % | 0,062 % | 23 % | -0,16 | -2,5 | -0,063 % | -0,074 % | à couper |
| reprise, fenêtres, sommet, paliers | Actions | 1702 | 1136 | -0,154 % | +0,000 % | 0,155 % | 35 % | -0,11 | -2,9 | -0,104 % | -0,257 % | à couper |
| sous le creux, fenêtres, sommet, paliers | Matières premières | 1131 | 1033 | -0,045 % | +0,001 % | 0,045 % | 23 % | -0,15 | -3,6 | -0,045 % | -0,045 % | à couper |
| reprise, fenêtres, sommet, paliers | Crypto | 1227 | 1097 | -0,106 % | -0,012 % | 0,094 % | 23 % | -0,16 | -3,7 | -0,092 % | -0,127 % | à couper |
| sous le creux, fenêtres, sommet, paliers | Crypto | 929 | 791 | -0,097 % | -0,034 % | 0,063 % | 18 % | -0,32 | -6,1 | -0,113 % | -0,077 % | à couper |
| sous le creux, fenêtres, sommet, paliers | Actions | 414 | 364 | -0,149 % | -0,073 % | 0,075 % | 13 % | -0,50 | -7,5 | -0,142 % | -0,164 % | à couper |

L'or seul (le marché de la vidéo) :

| Version | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| reprise, fenêtres, sommet, paliers | 452 | 452 | -0,012 % | -0,001 % | 0,011 % | 27 % | -0,09 | -0,6 | +0,001 % | -0,039 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 322 | 322 | -0,015 % | -0,003 % | 0,012 % | 26 % | -0,05 | -0,7 | -0,015 % | -0,014 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 331 | 331 | -0,023 % | -0,011 % | 0,012 % | 25 % | -0,08 | -0,8 | -0,011 % | -0,043 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 491 | 491 | -0,029 % | -0,017 % | 0,012 % | 25 % | -0,09 | -1,0 | -0,013 % | -0,061 % | rien de net |
| reprise, toute heure, sommet, paliers | 1280 | 1280 | -0,022 % | -0,010 % | 0,012 % | 24 % | -0,10 | -1,8 | -0,014 % | -0,038 % | rien de net |
| sous le creux, toute heure, sommet, paliers | 1067 | 1067 | -0,026 % | -0,014 % | 0,012 % | 25 % | -0,09 | -2,3 | -0,019 % | -0,039 % | à couper |

Comment les trades sur l'or se terminent. Ratio visé : distance à l'objectif divisée par la distance au stop. Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques :

| Version | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reprise, fenêtres, sommet, paliers | 452 | 11,0 | -0,09 | 56 % | 17 % | 13 % | 5 % | 10 % |
| sous le creux, fenêtres, sommet, paliers | 322 | 8,4 | -0,05 | 51 % | 21 % | 9 % | 4 % | 15 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 491 | 4,0 | -0,09 | 73 % | 0 % | 0 % | 12 % | 15 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 331 | 4,0 | -0,08 | 72 % | 0 % | 0 % | 11 % | 17 % |
| reprise, toute heure, sommet, paliers | 1280 | 12,7 | -0,10 | 58 % | 17 % | 11 % | 4 % | 9 % |
| sous le creux, toute heure, sommet, paliers | 1067 | 8,7 | -0,09 | 54 % | 19 % | 12 % | 4 % | 10 % |

Tous les marchés :

| Version | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reprise, fenêtres, sommet, paliers | 7675 | 10,4 | -0,12 | 50 % | 15 % | 7 % | 3 % | 25 % |
| sous le creux, fenêtres, sommet, paliers | 3953 | 14,1 | -0,19 | 58 % | 13 % | 7 % | 2 % | 20 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 8565 | 4,0 | -0,11 | 61 % | 0 % | 0 % | 8 % | 31 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 4238 | 4,0 | -0,17 | 69 % | 0 % | 0 % | 9 % | 22 % |
| reprise, toute heure, sommet, paliers | 17873 | 11,5 | -0,12 | 53 % | 16 % | 8 % | 3 % | 21 % |
| sous le creux, toute heure, sommet, paliers | 13314 | 16,2 | -0,23 | 64 % | 11 % | 7 % | 2 % | 16 % |

## Bougies de 5, 10 et 15 minutes, cours à la minute du rejeu

Marchés : GOLD. Du 16/12/2024 au 10/12/2026, jour et nuit : 9401 trades. Périodes : première et deuxième moitié.

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| reprise, fenêtres, sommet, paliers | 5 min | 349 | 346 | +0,005 % | +0,016 % | 0,010 % | 25 % | +0,00 | +0,4 | +0,004 % | +0,007 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 5 min | 251 | 249 | +0,005 % | +0,015 % | 0,010 % | 28 % | +0,02 | +0,3 | +0,013 % | -0,003 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 10 min | 250 | 249 | +0,002 % | +0,012 % | 0,010 % | 28 % | +0,01 | +0,1 | +0,013 % | -0,008 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 15 min | 248 | 248 | +0,000 % | +0,011 % | 0,010 % | 28 % | +0,00 | +0,0 | +0,015 % | -0,013 % | rien de net |
| reprise, fenêtres, sommet, paliers | 10 min | 329 | 327 | -0,002 % | +0,008 % | 0,010 % | 24 % | -0,10 | -0,0 | -0,004 % | +0,001 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 256 | 254 | -0,015 % | -0,005 % | 0,010 % | 25 % | -0,05 | -0,4 | +0,021 % | -0,045 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 255 | 254 | -0,020 % | -0,009 % | 0,010 % | 25 % | -0,07 | -0,6 | +0,021 % | -0,054 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 250 | 250 | -0,024 % | -0,013 % | 0,010 % | 24 % | -0,08 | -0,7 | +0,010 % | -0,052 % | rien de net |
| reprise, toute heure, sommet, paliers | 10 min | 1087 | 1082 | -0,011 % | -0,001 % | 0,010 % | 24 % | -0,08 | -0,9 | -0,020 % | -0,003 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 345 | 342 | -0,025 % | -0,015 % | 0,010 % | 23 % | -0,12 | -0,9 | +0,003 % | -0,056 % | rien de net |
| reprise, fenêtres, sommet, paliers | 15 min | 329 | 329 | -0,032 % | -0,022 % | 0,010 % | 24 % | -0,10 | -1,5 | -0,013 % | -0,052 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 369 | 365 | -0,036 % | -0,025 % | 0,010 % | 21 % | -0,09 | -1,5 | -0,007 % | -0,067 % | rien de net |
| sous le creux, toute heure, sommet, paliers | 15 min | 817 | 817 | -0,027 % | -0,016 % | 0,011 % | 25 % | -0,09 | -2,1 | -0,015 % | -0,037 % | à couper |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 343 | 343 | -0,063 % | -0,053 % | 0,010 % | 22 % | -0,14 | -2,1 | +0,009 % | -0,143 % | à couper |
| sous le creux, toute heure, sommet, paliers | 10 min | 839 | 836 | -0,028 % | -0,018 % | 0,011 % | 25 % | -0,09 | -2,1 | -0,029 % | -0,028 % | à couper |
| sous le creux, toute heure, sommet, paliers | 5 min | 865 | 858 | -0,032 % | -0,021 % | 0,011 % | 24 % | -0,11 | -2,4 | -0,035 % | -0,030 % | à couper |
| reprise, toute heure, sommet, paliers | 5 min | 1187 | 1177 | -0,023 % | -0,013 % | 0,010 % | 22 % | -0,11 | -2,6 | -0,028 % | -0,018 % | à couper |
| reprise, toute heure, sommet, paliers | 15 min | 1032 | 1032 | -0,039 % | -0,029 % | 0,010 % | 22 % | -0,15 | -3,3 | -0,029 % | -0,049 % | à couper |

Comment les trades sur l'or se terminent. Ratio visé : distance à l'objectif divisée par la distance au stop. Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques :

| Version | Bougie | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reprise, fenêtres, sommet, paliers | 5 min | 349 | 18,8 | +0,00 | 54 % | 21 % | 14 % | 4 % | 7 % |
| sous le creux, fenêtres, sommet, paliers | 5 min | 251 | 9,5 | +0,02 | 49 % | 23 % | 12 % | 3 % | 14 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 369 | 4,0 | -0,09 | 78 % | 0 % | 0 % | 15 % | 7 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 256 | 4,0 | -0,05 | 73 % | 0 % | 0 % | 13 % | 14 % |
| reprise, toute heure, sommet, paliers | 5 min | 1187 | 20,9 | -0,11 | 56 % | 22 % | 14 % | 3 % | 5 % |
| sous le creux, toute heure, sommet, paliers | 5 min | 865 | 9,7 | -0,11 | 55 % | 21 % | 13 % | 4 % | 8 % |
| reprise, fenêtres, sommet, paliers | 10 min | 329 | 16,2 | -0,10 | 55 % | 20 % | 12 % | 4 % | 8 % |
| sous le creux, fenêtres, sommet, paliers | 10 min | 250 | 9,4 | +0,01 | 49 % | 22 % | 12 % | 3 % | 14 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 345 | 4,0 | -0,12 | 76 % | 0 % | 0 % | 13 % | 10 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 255 | 4,0 | -0,07 | 73 % | 0 % | 0 % | 13 % | 14 % |
| reprise, toute heure, sommet, paliers | 10 min | 1087 | 18,5 | -0,08 | 57 % | 18 % | 15 % | 4 % | 6 % |
| sous le creux, toute heure, sommet, paliers | 10 min | 839 | 9,6 | -0,09 | 54 % | 21 % | 13 % | 4 % | 8 % |
| reprise, fenêtres, sommet, paliers | 15 min | 329 | 13,6 | -0,10 | 55 % | 20 % | 12 % | 5 % | 8 % |
| sous le creux, fenêtres, sommet, paliers | 15 min | 248 | 9,3 | +0,00 | 49 % | 23 % | 11 % | 3 % | 14 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 343 | 4,0 | -0,14 | 76 % | 0 % | 0 % | 13 % | 11 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 250 | 4,0 | -0,08 | 74 % | 0 % | 0 % | 12 % | 14 % |
| reprise, toute heure, sommet, paliers | 15 min | 1032 | 15,4 | -0,15 | 57 % | 20 % | 13 % | 4 % | 7 % |
| sous le creux, toute heure, sommet, paliers | 15 min | 817 | 9,7 | -0,09 | 54 % | 21 % | 13 % | 4 % | 8 % |
