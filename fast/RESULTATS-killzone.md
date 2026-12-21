# La méthode de la vidéo Kasper Trading (or, 50 €), mise en règle et mesurée

Vidéo TikTok du 19 octobre 2026 envoyée par Ben le 13 décembre 2026 : sur l'or en bougies de 10 minutes, l'auteur trace chaque matin les derniers creux et sommets, attend que le cours casse un creux pendant une de ses trois fenêtres horaires, achète dans une zone juste dessous, vise le plus haut sommet encore intact et sort par paliers. Ce fichier est écrit par `python -m fast.killzone --minute`. Aucun ordre n'est passé.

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

Marchés : AAPL, AMD, AMZN, AUDUSD, BTCUSD, COIN, COPPER, DE40, ETHUSD, EU50, EURGBP, EURJPY, EURUSD, FR40, GBPJPY, GBPUSD, GOLD, GOOGL, HK50, J225, META, MSFT, MSTR, NATURALGAS, NFLX, NVDA, NZDUSD, OIL_BRENT, OIL_CRUDE, PLATINUM, PLTR, RTY, SILVER, SOLUSD, TSLA, UK100, US100, US30, US500, USDCAD, USDCHF, USDJPY, XRPUSD. Du 12/12/2024 au 12/12/2026, jour et nuit : 294646 trades. Périodes : première et deuxième moitié.

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 7984 | 4476 | -0,044 % | -0,002 % | 0,042 % | 23 % | -0,15 | -3,7 | -0,046 % | -0,042 % | à couper |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 7891 | 4318 | -0,043 % | -0,001 % | 0,042 % | 24 % | -0,14 | -4,0 | -0,045 % | -0,041 % | à couper |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 7778 | 4451 | -0,047 % | -0,005 % | 0,042 % | 23 % | -0,16 | -4,3 | -0,051 % | -0,042 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 5 min | 7344 | 4247 | -0,045 % | -0,002 % | 0,043 % | 24 % | -0,15 | -5,7 | -0,050 % | -0,040 % | à couper |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 13140 | 6406 | -0,053 % | +0,006 % | 0,060 % | 23 % | -0,16 | -5,8 | -0,038 % | -0,069 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 10 min | 7244 | 4088 | -0,045 % | -0,002 % | 0,043 % | 24 % | -0,15 | -6,0 | -0,050 % | -0,039 % | à couper |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 13522 | 6826 | -0,063 % | -0,001 % | 0,062 % | 23 % | -0,17 | -6,2 | -0,041 % | -0,084 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 15 min | 7148 | 4222 | -0,049 % | -0,006 % | 0,043 % | 24 % | -0,16 | -6,5 | -0,056 % | -0,040 % | à couper |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 12580 | 6456 | -0,062 % | -0,004 % | 0,057 % | 22 % | -0,17 | -7,5 | -0,047 % | -0,076 % | à couper |
| reprise, fenêtres, sommet, paliers | 5 min | 11388 | 6161 | -0,055 % | -0,001 % | 0,054 % | 23 % | -0,17 | -8,0 | -0,044 % | -0,065 % | à couper |
| reprise, fenêtres, sommet, paliers | 10 min | 11806 | 6125 | -0,057 % | -0,002 % | 0,055 % | 23 % | -0,17 | -8,4 | -0,047 % | -0,066 % | à couper |
| reprise, fenêtres, sommet, paliers | 15 min | 12042 | 6468 | -0,064 % | -0,007 % | 0,057 % | 23 % | -0,17 | -8,9 | -0,055 % | -0,073 % | à couper |
| reprise, toute heure, sommet, paliers | 10 min | 35950 | 20337 | -0,055 % | -0,000 % | 0,054 % | 23 % | -0,16 | -13,0 | -0,052 % | -0,058 % | à couper |
| reprise, toute heure, sommet, paliers | 5 min | 36907 | 20948 | -0,049 % | +0,004 % | 0,052 % | 23 % | -0,16 | -13,0 | -0,046 % | -0,051 % | à couper |
| reprise, toute heure, sommet, paliers | 15 min | 34922 | 20652 | -0,063 % | -0,007 % | 0,056 % | 23 % | -0,18 | -14,5 | -0,061 % | -0,066 % | à couper |
| sous le creux, toute heure, sommet, paliers | 5 min | 22983 | 13644 | -0,054 % | -0,010 % | 0,044 % | 23 % | -0,18 | -16,1 | -0,057 % | -0,050 % | à couper |
| sous le creux, toute heure, sommet, paliers | 10 min | 22293 | 13102 | -0,054 % | -0,011 % | 0,044 % | 23 % | -0,18 | -16,5 | -0,057 % | -0,052 % | à couper |
| sous le creux, toute heure, sommet, paliers | 15 min | 21724 | 13357 | -0,057 % | -0,014 % | 0,044 % | 23 % | -0,19 | -16,9 | -0,059 % | -0,055 % | à couper |

Par classe d'actifs, les deux versions de la vidéo :

| Version | Bougie | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sous le creux, fenêtres, sommet, paliers | 10 min | Indices | 2133 | 1517 | -0,005 % | +0,010 % | 0,015 % | 27 % | -0,02 | +1,2 | -0,015 % | +0,003 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 5 min | Indices | 2152 | 1554 | -0,009 % | +0,007 % | 0,015 % | 27 % | -0,03 | +0,6 | -0,018 % | -0,000 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 15 min | Indices | 2120 | 1549 | -0,009 % | +0,006 % | 0,015 % | 27 % | -0,03 | +0,5 | -0,021 % | +0,000 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 5 min | Devises | 946 | 768 | -0,010 % | +0,004 % | 0,014 % | 35 % | -0,03 | -0,8 | -0,010 % | -0,010 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 10 min | Devises | 952 | 754 | -0,016 % | -0,001 % | 0,014 % | 35 % | -0,05 | -0,9 | -0,015 % | -0,017 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 15 min | Devises | 949 | 774 | -0,018 % | -0,004 % | 0,014 % | 35 % | -0,06 | -1,2 | -0,017 % | -0,020 % | rien de net |
| reprise, fenêtres, sommet, paliers | 15 min | Indices | 3316 | 2475 | -0,017 % | -0,002 % | 0,015 % | 24 % | -0,12 | -2,6 | +0,005 % | -0,036 % | à couper |
| reprise, fenêtres, sommet, paliers | 10 min | Indices | 3312 | 2392 | -0,017 % | -0,002 % | 0,015 % | 24 % | -0,13 | -3,1 | -0,003 % | -0,029 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 5 min | Matières premières | 1460 | 1193 | -0,045 % | +0,001 % | 0,047 % | 22 % | -0,15 | -3,3 | -0,065 % | -0,027 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 10 min | Matières premières | 1434 | 1172 | -0,047 % | -0,001 % | 0,047 % | 22 % | -0,16 | -3,4 | -0,066 % | -0,030 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 15 min | Matières premières | 1410 | 1175 | -0,045 % | +0,001 % | 0,046 % | 23 % | -0,15 | -3,5 | -0,061 % | -0,030 % | à couper |
| reprise, fenêtres, sommet, paliers | 5 min | Indices | 3279 | 2406 | -0,017 % | -0,003 % | 0,014 % | 23 % | -0,14 | -3,7 | -0,007 % | -0,025 % | à couper |
| reprise, fenêtres, sommet, paliers | 15 min | Actions | 2834 | 2038 | -0,076 % | +0,033 % | 0,108 % | 26 % | -0,13 | -3,7 | -0,044 % | -0,109 % | à couper |
| reprise, fenêtres, sommet, paliers | 5 min | Matières premières | 1738 | 1478 | -0,072 % | -0,010 % | 0,061 % | 21 % | -0,16 | -3,8 | -0,075 % | -0,069 % | à couper |
| reprise, fenêtres, sommet, paliers | 5 min | Actions | 2472 | 1829 | -0,085 % | +0,027 % | 0,111 % | 26 % | -0,15 | -4,0 | -0,048 % | -0,123 % | à couper |
| reprise, fenêtres, sommet, paliers | 10 min | Actions | 2680 | 1912 | -0,087 % | +0,021 % | 0,108 % | 26 % | -0,14 | -4,2 | -0,062 % | -0,115 % | à couper |
| reprise, fenêtres, sommet, paliers | 10 min | Matières premières | 1776 | 1502 | -0,076 % | -0,012 % | 0,064 % | 21 % | -0,18 | -4,3 | -0,068 % | -0,084 % | à couper |
| reprise, fenêtres, sommet, paliers | 10 min | Crypto | 1203 | 1057 | -0,162 % | -0,024 % | 0,138 % | 22 % | -0,19 | -4,7 | -0,158 % | -0,167 % | à couper |
| reprise, fenêtres, sommet, paliers | 15 min | Matières premières | 1822 | 1540 | -0,093 % | -0,028 % | 0,065 % | 22 % | -0,17 | -4,8 | -0,071 % | -0,112 % | à couper |
| reprise, fenêtres, sommet, paliers | 5 min | Crypto | 1166 | 1031 | -0,158 % | -0,031 % | 0,127 % | 23 % | -0,18 | -5,2 | -0,134 % | -0,183 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 10 min | Crypto | 982 | 854 | -0,085 % | -0,022 % | 0,063 % | 19 % | -0,28 | -5,6 | -0,085 % | -0,085 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 5 min | Crypto | 1004 | 865 | -0,086 % | -0,023 % | 0,063 % | 19 % | -0,29 | -6,2 | -0,081 % | -0,091 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 15 min | Crypto | 959 | 849 | -0,091 % | -0,028 % | 0,063 % | 19 % | -0,30 | -6,4 | -0,098 % | -0,084 % | à couper |
| reprise, fenêtres, sommet, paliers | 15 min | Crypto | 1206 | 1055 | -0,222 % | -0,079 % | 0,144 % | 21 % | -0,23 | -6,8 | -0,290 % | -0,157 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 5 min | Actions | 1782 | 1242 | -0,084 % | -0,005 % | 0,079 % | 18 % | -0,28 | -7,1 | -0,078 % | -0,092 % | à couper |
| reprise, fenêtres, sommet, paliers | 15 min | Devises | 2864 | 2293 | -0,021 % | -0,008 % | 0,013 % | 20 % | -0,24 | -7,3 | -0,024 % | -0,018 % | à couper |
| reprise, fenêtres, sommet, paliers | 10 min | Devises | 2835 | 2202 | -0,019 % | -0,006 % | 0,013 % | 21 % | -0,21 | -7,5 | -0,023 % | -0,015 % | à couper |
| reprise, fenêtres, sommet, paliers | 5 min | Devises | 2733 | 2156 | -0,019 % | -0,007 % | 0,013 % | 20 % | -0,24 | -7,8 | -0,026 % | -0,013 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 10 min | Actions | 1743 | 1211 | -0,084 % | -0,005 % | 0,079 % | 18 % | -0,28 | -8,2 | -0,077 % | -0,093 % | à couper |
| sous le creux, fenêtres, sommet, paliers | 15 min | Actions | 1710 | 1227 | -0,093 % | -0,014 % | 0,079 % | 18 % | -0,31 | -8,5 | -0,092 % | -0,093 % | à couper |

L'or seul (le marché de la vidéo) :

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| reprise, fenêtres, sommet, paliers | 5 min | 349 | 346 | +0,005 % | +0,016 % | 0,010 % | 25 % | +0,00 | +0,4 | +0,004 % | +0,007 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 5 min | 252 | 250 | +0,003 % | +0,014 % | 0,010 % | 28 % | +0,01 | +0,2 | +0,010 % | -0,003 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 10 min | 251 | 250 | +0,003 % | +0,013 % | 0,010 % | 28 % | +0,01 | +0,2 | +0,015 % | -0,008 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 15 min | 249 | 249 | +0,001 % | +0,012 % | 0,010 % | 28 % | +0,00 | +0,1 | +0,018 % | -0,013 % | rien de net |
| reprise, fenêtres, sommet, paliers | 10 min | 329 | 327 | -0,002 % | +0,008 % | 0,010 % | 24 % | -0,10 | -0,0 | -0,004 % | +0,001 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 257 | 255 | -0,016 % | -0,006 % | 0,010 % | 25 % | -0,05 | -0,4 | +0,010 % | -0,038 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 256 | 255 | -0,019 % | -0,009 % | 0,010 % | 25 % | -0,06 | -0,5 | +0,014 % | -0,047 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 251 | 251 | -0,023 % | -0,013 % | 0,010 % | 24 % | -0,08 | -0,7 | +0,003 % | -0,045 % | rien de net |
| reprise, toute heure, sommet, paliers | 10 min | 1087 | 1082 | -0,011 % | -0,001 % | 0,010 % | 24 % | -0,08 | -0,9 | -0,020 % | -0,003 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 345 | 342 | -0,025 % | -0,015 % | 0,010 % | 23 % | -0,12 | -0,9 | +0,004 % | -0,056 % | rien de net |
| reprise, fenêtres, sommet, paliers | 15 min | 329 | 329 | -0,032 % | -0,022 % | 0,010 % | 24 % | -0,10 | -1,5 | -0,013 % | -0,052 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 369 | 365 | -0,036 % | -0,025 % | 0,010 % | 21 % | -0,09 | -1,5 | -0,006 % | -0,067 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 343 | 343 | -0,063 % | -0,053 % | 0,010 % | 22 % | -0,14 | -2,1 | +0,006 % | -0,138 % | à couper |
| sous le creux, toute heure, sommet, paliers | 15 min | 819 | 819 | -0,027 % | -0,017 % | 0,011 % | 25 % | -0,09 | -2,1 | -0,016 % | -0,037 % | à couper |
| sous le creux, toute heure, sommet, paliers | 10 min | 841 | 838 | -0,029 % | -0,018 % | 0,011 % | 24 % | -0,10 | -2,2 | -0,030 % | -0,028 % | à couper |
| sous le creux, toute heure, sommet, paliers | 5 min | 867 | 860 | -0,033 % | -0,022 % | 0,011 % | 24 % | -0,11 | -2,5 | -0,036 % | -0,030 % | à couper |
| reprise, toute heure, sommet, paliers | 5 min | 1188 | 1178 | -0,023 % | -0,013 % | 0,010 % | 22 % | -0,11 | -2,6 | -0,028 % | -0,018 % | à couper |
| reprise, toute heure, sommet, paliers | 15 min | 1031 | 1031 | -0,039 % | -0,029 % | 0,010 % | 22 % | -0,15 | -3,3 | -0,029 % | -0,049 % | à couper |

Comment les trades sur l'or se terminent. Ratio visé : distance à l'objectif divisée par la distance au stop. Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques :

| Version | Bougie | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reprise, fenêtres, sommet, paliers | 5 min | 349 | 18,9 | +0,00 | 54 % | 21 % | 14 % | 4 % | 7 % |
| sous le creux, fenêtres, sommet, paliers | 5 min | 252 | 9,5 | +0,01 | 49 % | 23 % | 12 % | 3 % | 13 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 369 | 4,0 | -0,09 | 78 % | 0 % | 0 % | 15 % | 7 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 257 | 4,0 | -0,05 | 73 % | 0 % | 0 % | 13 % | 14 % |
| reprise, toute heure, sommet, paliers | 5 min | 1188 | 21,0 | -0,11 | 56 % | 22 % | 14 % | 3 % | 5 % |
| sous le creux, toute heure, sommet, paliers | 5 min | 867 | 9,7 | -0,11 | 55 % | 21 % | 13 % | 4 % | 8 % |
| reprise, fenêtres, sommet, paliers | 10 min | 329 | 16,2 | -0,10 | 55 % | 20 % | 12 % | 4 % | 8 % |
| sous le creux, fenêtres, sommet, paliers | 10 min | 251 | 9,4 | +0,01 | 49 % | 22 % | 12 % | 3 % | 14 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 345 | 4,0 | -0,12 | 76 % | 0 % | 0 % | 13 % | 10 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 256 | 4,0 | -0,06 | 73 % | 0 % | 0 % | 12 % | 14 % |
| reprise, toute heure, sommet, paliers | 10 min | 1087 | 18,5 | -0,08 | 57 % | 18 % | 15 % | 4 % | 6 % |
| sous le creux, toute heure, sommet, paliers | 10 min | 841 | 9,6 | -0,10 | 54 % | 21 % | 13 % | 4 % | 8 % |
| reprise, fenêtres, sommet, paliers | 15 min | 329 | 13,7 | -0,10 | 55 % | 20 % | 12 % | 5 % | 8 % |
| sous le creux, fenêtres, sommet, paliers | 15 min | 249 | 9,4 | +0,00 | 49 % | 22 % | 11 % | 3 % | 14 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 343 | 4,0 | -0,14 | 76 % | 0 % | 0 % | 13 % | 11 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 251 | 4,0 | -0,08 | 74 % | 0 % | 0 % | 12 % | 14 % |
| reprise, toute heure, sommet, paliers | 15 min | 1031 | 15,4 | -0,15 | 57 % | 19 % | 13 % | 4 % | 7 % |
| sous le creux, toute heure, sommet, paliers | 15 min | 819 | 9,7 | -0,09 | 54 % | 21 % | 13 % | 4 % | 8 % |

Tous les marchés :

| Version | Bougie | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reprise, fenêtres, sommet, paliers | 5 min | 11388 | 13,7 | -0,17 | 58 % | 19 % | 12 % | 3 % | 9 % |
| sous le creux, fenêtres, sommet, paliers | 5 min | 7344 | 12,0 | -0,15 | 58 % | 17 % | 9 % | 3 % | 13 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 12580 | 4,0 | -0,17 | 76 % | 0 % | 0 % | 12 % | 12 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 7984 | 4,0 | -0,15 | 73 % | 0 % | 0 % | 11 % | 16 % |
| reprise, toute heure, sommet, paliers | 5 min | 36907 | 14,4 | -0,16 | 57 % | 19 % | 12 % | 3 % | 9 % |
| sous le creux, toute heure, sommet, paliers | 5 min | 22983 | 12,6 | -0,18 | 59 % | 17 % | 10 % | 3 % | 11 % |
| reprise, fenêtres, sommet, paliers | 10 min | 11806 | 11,8 | -0,17 | 57 % | 18 % | 11 % | 4 % | 10 % |
| sous le creux, fenêtres, sommet, paliers | 10 min | 7244 | 11,9 | -0,15 | 58 % | 16 % | 9 % | 3 % | 13 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 13140 | 4,0 | -0,16 | 74 % | 0 % | 0 % | 11 % | 15 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 7891 | 4,0 | -0,14 | 73 % | 0 % | 0 % | 11 % | 16 % |
| reprise, toute heure, sommet, paliers | 10 min | 35950 | 12,7 | -0,16 | 57 % | 18 % | 11 % | 4 % | 10 % |
| sous le creux, toute heure, sommet, paliers | 10 min | 22293 | 12,5 | -0,18 | 60 % | 16 % | 10 % | 3 % | 11 % |
| reprise, fenêtres, sommet, paliers | 15 min | 12042 | 10,7 | -0,17 | 57 % | 18 % | 10 % | 4 % | 11 % |
| sous le creux, fenêtres, sommet, paliers | 15 min | 7148 | 11,9 | -0,16 | 59 % | 16 % | 9 % | 3 % | 13 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 13522 | 4,0 | -0,17 | 72 % | 0 % | 0 % | 11 % | 17 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 7778 | 4,0 | -0,16 | 73 % | 0 % | 0 % | 10 % | 16 % |
| reprise, toute heure, sommet, paliers | 15 min | 34922 | 11,7 | -0,18 | 57 % | 17 % | 10 % | 4 % | 11 % |
| sous le creux, toute heure, sommet, paliers | 15 min | 21724 | 12,5 | -0,19 | 61 % | 15 % | 9 % | 3 % | 12 % |
