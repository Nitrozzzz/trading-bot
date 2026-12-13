# La méthode de la vidéo Kasper Trading (or, 50 €), mise en règle et mesurée

Vidéo TikTok du 19 octobre 2026 envoyée par Ben le 13 décembre 2026 : sur l'or en bougies de 10 minutes, l'auteur trace chaque matin les derniers creux et sommets, attend que le cours casse un creux pendant une de ses trois fenêtres horaires, achète dans une zone juste dessous, vise le dernier sommet et sort par paliers. Ce fichier est écrit par `python -m fast.killzone`. Aucun ordre n'est passé.

## La règle

1. Les niveaux. Un creux est le plus bas des 3 heures de chaque côté, un sommet le plus haut. Un niveau compte 3 jours de cotation.
2. Les fenêtres : 4 h à 6 h, 10 h à 12 h, 16 h à 18 h, heure de Paris.
3. L'entrée, après le passage du cours sous un creux encore intact. La zone d'achat de la vidéo est tracée à l'œil : elle ne se code pas à l'identique. Deux entrées la remplacent. « Reprise » : achat à l'ouverture qui suit la première clôture repassée au-dessus du creux, stop un écart sous le plus bas du passage. « Sous le creux » : ordre d'achat posé d'avance 0,15 % sous le creux, stop 0,30 % sous l'ordre. L'entrée suit le passage de 2 heures au plus.
4. L'objectif : un écart sous le plus haut sommet encore intact, à 2 fois le risque au moins.
5. Les paliers : à +1 fois le risque le stop remonte au prix d'entrée, à +2 fois les deux tiers sont vendus, le dernier tiers court jusqu'à l'objectif.

La vente est le miroir. Six versions : les deux entrées de la vidéo, les mêmes avec un objectif fixe à 4 fois le risque et sans palier (pour voir ce que les paliers apportent), et les mêmes à toute heure (pour voir ce que les fenêtres apportent). Une position à la fois par marché et par version, fermée après 24 heures ou avant une coupure de plus de deux heures. Le risque vaut au moins 3 fois l'écart achat-vente. Réglages fixés avant tout résultat d'après la vidéo, jamais retouchés.

Prix : achat au prix vendeur, vente au prix acheteur, donc l'écart est payé. Dans une même bougie le stop passe avant tout le reste, et le stop remonté à l'entrée ne joue qu'à la bougie suivante. Les frais de nuit et la prime du stop garanti de Capital.com ne sont pas comptés.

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

25 marchés du dépôt (jour et nuit pour l'or, l'argent, le pétrole, le gaz, trois devises, bitcoin et ether ; séance du marché pour les indices et les actions), du 02/01/2024 au 10/12/2026 : 51537 trades. Périodes : 2024-2025 puis 2026. La vidéo travaille en 10 et 15 minutes : ces bougies de 30 minutes sont plus grossières.

| Version | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sous le creux, fenêtres, 4 fois le risque, sans palier | 4234 | 2800 | -0,028 % | +0,011 % | 0,039 % | 27 % | -0,09 | -1,8 | -0,033 % | -0,019 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 3942 | 2655 | -0,030 % | +0,009 % | 0,039 % | 27 % | -0,10 | -2,3 | -0,034 % | -0,025 % | à couper |
| reprise, fenêtres, 4 fois le risque, sans palier | 6691 | 4086 | -0,054 % | +0,010 % | 0,064 % | 28 % | -0,13 | -2,7 | -0,036 % | -0,089 % | à couper |
| reprise, fenêtres, sommet, paliers | 5971 | 3854 | -0,058 % | +0,004 % | 0,062 % | 27 % | -0,13 | -3,8 | -0,052 % | -0,071 % | à couper |
| reprise, toute heure, sommet, paliers | 17867 | 12244 | -0,056 % | +0,004 % | 0,061 % | 27 % | -0,12 | -6,7 | -0,049 % | -0,071 % | à couper |
| sous le creux, toute heure, sommet, paliers | 12832 | 8397 | -0,037 % | +0,004 % | 0,041 % | 25 % | -0,12 | -8,4 | -0,035 % | -0,040 % | à couper |

Par classe d'actifs, les deux versions de la vidéo :

| Version | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sous le creux, fenêtres, sommet, paliers | Devises | 439 | 395 | +0,009 % | +0,017 % | 0,008 % | 39 % | +0,03 | +1,0 | +0,016 % | -0,014 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | Indices | 1035 | 747 | -0,013 % | +0,001 % | 0,014 % | 34 % | -0,04 | -0,0 | -0,022 % | +0,003 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | Matières premières | 1130 | 1022 | -0,017 % | +0,028 % | 0,044 % | 25 % | -0,06 | -1,1 | -0,023 % | -0,003 % | rien de net |
| reprise, fenêtres, sommet, paliers | Indices | 1274 | 988 | -0,017 % | -0,004 % | 0,014 % | 32 % | -0,09 | -1,5 | -0,017 % | -0,018 % | rien de net |
| reprise, fenêtres, sommet, paliers | Devises | 1198 | 1099 | -0,007 % | +0,001 % | 0,008 % | 24 % | -0,13 | -1,6 | -0,004 % | -0,011 % | rien de net |
| reprise, fenêtres, sommet, paliers | Matières premières | 1355 | 1241 | -0,052 % | +0,010 % | 0,062 % | 23 % | -0,14 | -1,9 | -0,052 % | -0,051 % | rien de net |
| reprise, fenêtres, sommet, paliers | Actions | 1036 | 801 | -0,126 % | +0,021 % | 0,147 % | 36 % | -0,10 | -2,0 | -0,104 % | -0,175 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | Crypto | 919 | 782 | -0,049 % | +0,014 % | 0,063 % | 22 % | -0,16 | -2,6 | -0,063 % | -0,032 % | à couper |
| reprise, fenêtres, sommet, paliers | Crypto | 1108 | 1000 | -0,105 % | -0,010 % | 0,095 % | 23 % | -0,17 | -3,3 | -0,094 % | -0,125 % | à couper |
| sous le creux, fenêtres, sommet, paliers | Actions | 419 | 368 | -0,110 % | -0,041 % | 0,069 % | 16 % | -0,37 | -4,1 | -0,092 % | -0,155 % | à couper |

L'or seul (le marché de la vidéo) :

| Version | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sous le creux, fenêtres, sommet, paliers | 319 | 319 | +0,007 % | +0,018 % | 0,011 % | 28 % | +0,02 | +0,3 | +0,006 % | +0,007 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 329 | 329 | +0,003 % | +0,015 % | 0,011 % | 28 % | +0,01 | +0,1 | +0,023 % | -0,031 % | rien de net |
| reprise, fenêtres, sommet, paliers | 399 | 399 | -0,003 % | +0,009 % | 0,011 % | 26 % | -0,08 | -0,1 | +0,015 % | -0,040 % | rien de net |
| sous le creux, toute heure, sommet, paliers | 1059 | 1059 | -0,008 % | +0,004 % | 0,012 % | 27 % | -0,03 | -0,7 | -0,003 % | -0,017 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 431 | 431 | -0,038 % | -0,026 % | 0,011 % | 24 % | -0,13 | -1,4 | -0,008 % | -0,102 % | rien de net |
| reprise, toute heure, sommet, paliers | 1277 | 1277 | -0,022 % | -0,010 % | 0,012 % | 24 % | -0,10 | -1,8 | -0,014 % | -0,038 % | rien de net |

Comment les trades sur l'or se terminent. Ratio visé : distance à l'objectif divisée par la distance au stop. Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques :

| Version | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reprise, fenêtres, sommet, paliers | 399 | 11,8 | -0,08 | 55 % | 18 % | 11 % | 5 % | 11 % |
| sous le creux, fenêtres, sommet, paliers | 319 | 8,5 | +0,02 | 49 % | 22 % | 9 % | 4 % | 16 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 431 | 4,0 | -0,13 | 73 % | 0 % | 0 % | 12 % | 15 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 329 | 4,0 | +0,01 | 69 % | 0 % | 0 % | 12 % | 19 % |
| reprise, toute heure, sommet, paliers | 1277 | 12,8 | -0,10 | 58 % | 17 % | 11 % | 4 % | 9 % |
| sous le creux, toute heure, sommet, paliers | 1059 | 8,9 | -0,03 | 52 % | 20 % | 13 % | 4 % | 11 % |

Tous les marchés :

| Version | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reprise, fenêtres, sommet, paliers | 5971 | 10,6 | -0,13 | 50 % | 15 % | 7 % | 3 % | 24 % |
| sous le creux, fenêtres, sommet, paliers | 3942 | 14,3 | -0,10 | 55 % | 13 % | 9 % | 2 % | 21 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 6691 | 4,0 | -0,13 | 62 % | 0 % | 0 % | 8 % | 29 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 4234 | 4,0 | -0,09 | 67 % | 0 % | 0 % | 10 % | 23 % |
| reprise, toute heure, sommet, paliers | 17867 | 11,5 | -0,12 | 52 % | 16 % | 8 % | 3 % | 21 % |
| sous le creux, toute heure, sommet, paliers | 12832 | 15,8 | -0,12 | 60 % | 11 % | 9 % | 2 % | 18 % |

## Bougies de 5, 10 et 15 minutes, cours à la minute du rejeu

Marchés : GOLD. Du 13/12/2024 au 10/12/2026, jour et nuit : 9325 trades. Périodes : première et deuxième moitié.

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sous le creux, fenêtres, sommet, paliers | 15 min | 247 | 247 | +0,018 % | +0,028 % | 0,010 % | 30 % | +0,06 | +0,7 | +0,029 % | +0,009 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 10 min | 249 | 249 | +0,017 % | +0,028 % | 0,010 % | 30 % | +0,06 | +0,7 | +0,028 % | +0,008 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 5 min | 251 | 250 | +0,012 % | +0,022 % | 0,010 % | 29 % | +0,04 | +0,5 | +0,026 % | -0,001 % | rien de net |
| reprise, fenêtres, sommet, paliers | 5 min | 341 | 340 | +0,006 % | +0,016 % | 0,010 % | 26 % | +0,02 | +0,3 | +0,003 % | +0,008 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 255 | 254 | +0,002 % | +0,012 % | 0,010 % | 27 % | +0,01 | +0,1 | +0,040 % | -0,030 % | rien de net |
| reprise, fenêtres, sommet, paliers | 10 min | 325 | 325 | +0,000 % | +0,010 % | 0,010 % | 24 % | -0,09 | +0,0 | +0,006 % | -0,005 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 254 | 254 | -0,001 % | +0,009 % | 0,010 % | 26 % | -0,00 | -0,0 | +0,044 % | -0,039 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 249 | 249 | -0,004 % | +0,006 % | 0,010 % | 26 % | -0,01 | -0,1 | +0,031 % | -0,034 % | rien de net |
| reprise, toute heure, sommet, paliers | 10 min | 1086 | 1081 | -0,011 % | -0,001 % | 0,010 % | 24 % | -0,08 | -0,9 | -0,020 % | -0,003 % | rien de net |
| sous le creux, toute heure, sommet, paliers | 15 min | 814 | 814 | -0,014 % | -0,003 % | 0,011 % | 26 % | -0,05 | -1,0 | -0,006 % | -0,020 % | rien de net |
| reprise, fenêtres, sommet, paliers | 15 min | 311 | 311 | -0,023 % | -0,013 % | 0,010 % | 24 % | -0,10 | -1,1 | -0,011 % | -0,036 % | rien de net |
| sous le creux, toute heure, sommet, paliers | 10 min | 838 | 836 | -0,021 % | -0,010 % | 0,011 % | 25 % | -0,07 | -1,5 | -0,027 % | -0,015 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 339 | 338 | -0,039 % | -0,029 % | 0,010 % | 22 % | -0,14 | -1,6 | +0,013 % | -0,093 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 358 | 356 | -0,038 % | -0,028 % | 0,010 % | 21 % | -0,09 | -1,7 | -0,009 % | -0,069 % | rien de net |
| sous le creux, toute heure, sommet, paliers | 5 min | 865 | 860 | -0,026 % | -0,015 % | 0,011 % | 25 % | -0,09 | -2,0 | -0,030 % | -0,023 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 327 | 327 | -0,067 % | -0,057 % | 0,010 % | 22 % | -0,13 | -2,4 | +0,005 % | -0,148 % | à couper |
| reprise, toute heure, sommet, paliers | 5 min | 1186 | 1176 | -0,023 % | -0,013 % | 0,010 % | 22 % | -0,11 | -2,6 | -0,028 % | -0,018 % | à couper |
| reprise, toute heure, sommet, paliers | 15 min | 1030 | 1030 | -0,039 % | -0,029 % | 0,010 % | 22 % | -0,15 | -3,3 | -0,029 % | -0,049 % | à couper |

Par classe d'actifs, les deux versions de la vidéo :

| Version | Bougie | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sous le creux, fenêtres, sommet, paliers | 15 min | Matières premières | 247 | 247 | +0,018 % | +0,028 % | 0,010 % | 30 % | +0,06 | +0,7 | +0,029 % | +0,009 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 10 min | Matières premières | 249 | 249 | +0,017 % | +0,028 % | 0,010 % | 30 % | +0,06 | +0,7 | +0,028 % | +0,008 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 5 min | Matières premières | 251 | 250 | +0,012 % | +0,022 % | 0,010 % | 29 % | +0,04 | +0,5 | +0,026 % | -0,001 % | rien de net |
| reprise, fenêtres, sommet, paliers | 5 min | Matières premières | 341 | 340 | +0,006 % | +0,016 % | 0,010 % | 26 % | +0,02 | +0,3 | +0,003 % | +0,008 % | rien de net |
| reprise, fenêtres, sommet, paliers | 10 min | Matières premières | 325 | 325 | +0,000 % | +0,010 % | 0,010 % | 24 % | -0,09 | +0,0 | +0,006 % | -0,005 % | rien de net |
| reprise, fenêtres, sommet, paliers | 15 min | Matières premières | 311 | 311 | -0,023 % | -0,013 % | 0,010 % | 24 % | -0,10 | -1,1 | -0,011 % | -0,036 % | rien de net |

L'or seul (le marché de la vidéo) :

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sous le creux, fenêtres, sommet, paliers | 15 min | 247 | 247 | +0,018 % | +0,028 % | 0,010 % | 30 % | +0,06 | +0,7 | +0,029 % | +0,009 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 10 min | 249 | 249 | +0,017 % | +0,028 % | 0,010 % | 30 % | +0,06 | +0,7 | +0,028 % | +0,008 % | rien de net |
| sous le creux, fenêtres, sommet, paliers | 5 min | 251 | 250 | +0,012 % | +0,022 % | 0,010 % | 29 % | +0,04 | +0,5 | +0,026 % | -0,001 % | rien de net |
| reprise, fenêtres, sommet, paliers | 5 min | 341 | 340 | +0,006 % | +0,016 % | 0,010 % | 26 % | +0,02 | +0,3 | +0,003 % | +0,008 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 255 | 254 | +0,002 % | +0,012 % | 0,010 % | 27 % | +0,01 | +0,1 | +0,040 % | -0,030 % | rien de net |
| reprise, fenêtres, sommet, paliers | 10 min | 325 | 325 | +0,000 % | +0,010 % | 0,010 % | 24 % | -0,09 | +0,0 | +0,006 % | -0,005 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 254 | 254 | -0,001 % | +0,009 % | 0,010 % | 26 % | -0,00 | -0,0 | +0,044 % | -0,039 % | rien de net |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 249 | 249 | -0,004 % | +0,006 % | 0,010 % | 26 % | -0,01 | -0,1 | +0,031 % | -0,034 % | rien de net |
| reprise, toute heure, sommet, paliers | 10 min | 1086 | 1081 | -0,011 % | -0,001 % | 0,010 % | 24 % | -0,08 | -0,9 | -0,020 % | -0,003 % | rien de net |
| sous le creux, toute heure, sommet, paliers | 15 min | 814 | 814 | -0,014 % | -0,003 % | 0,011 % | 26 % | -0,05 | -1,0 | -0,006 % | -0,020 % | rien de net |
| reprise, fenêtres, sommet, paliers | 15 min | 311 | 311 | -0,023 % | -0,013 % | 0,010 % | 24 % | -0,10 | -1,1 | -0,011 % | -0,036 % | rien de net |
| sous le creux, toute heure, sommet, paliers | 10 min | 838 | 836 | -0,021 % | -0,010 % | 0,011 % | 25 % | -0,07 | -1,5 | -0,027 % | -0,015 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 339 | 338 | -0,039 % | -0,029 % | 0,010 % | 22 % | -0,14 | -1,6 | +0,013 % | -0,093 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 358 | 356 | -0,038 % | -0,028 % | 0,010 % | 21 % | -0,09 | -1,7 | -0,009 % | -0,069 % | rien de net |
| sous le creux, toute heure, sommet, paliers | 5 min | 865 | 860 | -0,026 % | -0,015 % | 0,011 % | 25 % | -0,09 | -2,0 | -0,030 % | -0,023 % | rien de net |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 327 | 327 | -0,067 % | -0,057 % | 0,010 % | 22 % | -0,13 | -2,4 | +0,005 % | -0,148 % | à couper |
| reprise, toute heure, sommet, paliers | 5 min | 1186 | 1176 | -0,023 % | -0,013 % | 0,010 % | 22 % | -0,11 | -2,6 | -0,028 % | -0,018 % | à couper |
| reprise, toute heure, sommet, paliers | 15 min | 1030 | 1030 | -0,039 % | -0,029 % | 0,010 % | 22 % | -0,15 | -3,3 | -0,029 % | -0,049 % | à couper |

Comment les trades sur l'or se terminent. Ratio visé : distance à l'objectif divisée par la distance au stop. Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques :

| Version | Bougie | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reprise, fenêtres, sommet, paliers | 5 min | 341 | 19,6 | +0,02 | 54 % | 20 % | 15 % | 4 % | 7 % |
| sous le creux, fenêtres, sommet, paliers | 5 min | 251 | 9,6 | +0,04 | 47 % | 23 % | 12 % | 3 % | 15 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 358 | 4,0 | -0,09 | 78 % | 0 % | 0 % | 15 % | 7 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 255 | 4,0 | +0,01 | 71 % | 0 % | 0 % | 13 % | 16 % |
| reprise, toute heure, sommet, paliers | 5 min | 1186 | 21,0 | -0,11 | 56 % | 22 % | 14 % | 3 % | 5 % |
| sous le creux, toute heure, sommet, paliers | 5 min | 865 | 9,7 | -0,09 | 53 % | 22 % | 13 % | 4 % | 8 % |
| reprise, fenêtres, sommet, paliers | 10 min | 325 | 16,7 | -0,09 | 55 % | 20 % | 13 % | 4 % | 8 % |
| sous le creux, fenêtres, sommet, paliers | 10 min | 249 | 9,5 | +0,06 | 47 % | 22 % | 12 % | 3 % | 15 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 339 | 4,0 | -0,14 | 77 % | 0 % | 0 % | 13 % | 10 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 254 | 4,0 | -0,00 | 72 % | 0 % | 0 % | 13 % | 16 % |
| reprise, toute heure, sommet, paliers | 10 min | 1086 | 18,5 | -0,08 | 57 % | 18 % | 15 % | 4 % | 6 % |
| sous le creux, toute heure, sommet, paliers | 10 min | 838 | 9,7 | -0,07 | 53 % | 21 % | 14 % | 4 % | 8 % |
| reprise, fenêtres, sommet, paliers | 15 min | 311 | 14,3 | -0,10 | 55 % | 19 % | 12 % | 5 % | 9 % |
| sous le creux, fenêtres, sommet, paliers | 15 min | 247 | 9,4 | +0,06 | 47 % | 23 % | 12 % | 3 % | 15 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 327 | 4,0 | -0,13 | 76 % | 0 % | 0 % | 13 % | 11 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 249 | 4,0 | -0,01 | 72 % | 0 % | 0 % | 12 % | 16 % |
| reprise, toute heure, sommet, paliers | 15 min | 1030 | 15,4 | -0,15 | 57 % | 20 % | 13 % | 4 % | 7 % |
| sous le creux, toute heure, sommet, paliers | 15 min | 814 | 9,7 | -0,05 | 51 % | 22 % | 14 % | 4 % | 9 % |

Tous les marchés :

| Version | Bougie | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reprise, fenêtres, sommet, paliers | 5 min | 341 | 19,6 | +0,02 | 54 % | 20 % | 15 % | 4 % | 7 % |
| sous le creux, fenêtres, sommet, paliers | 5 min | 251 | 9,6 | +0,04 | 47 % | 23 % | 12 % | 3 % | 15 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 5 min | 358 | 4,0 | -0,09 | 78 % | 0 % | 0 % | 15 % | 7 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 5 min | 255 | 4,0 | +0,01 | 71 % | 0 % | 0 % | 13 % | 16 % |
| reprise, toute heure, sommet, paliers | 5 min | 1186 | 21,0 | -0,11 | 56 % | 22 % | 14 % | 3 % | 5 % |
| sous le creux, toute heure, sommet, paliers | 5 min | 865 | 9,7 | -0,09 | 53 % | 22 % | 13 % | 4 % | 8 % |
| reprise, fenêtres, sommet, paliers | 10 min | 325 | 16,7 | -0,09 | 55 % | 20 % | 13 % | 4 % | 8 % |
| sous le creux, fenêtres, sommet, paliers | 10 min | 249 | 9,5 | +0,06 | 47 % | 22 % | 12 % | 3 % | 15 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 10 min | 339 | 4,0 | -0,14 | 77 % | 0 % | 0 % | 13 % | 10 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 10 min | 254 | 4,0 | -0,00 | 72 % | 0 % | 0 % | 13 % | 16 % |
| reprise, toute heure, sommet, paliers | 10 min | 1086 | 18,5 | -0,08 | 57 % | 18 % | 15 % | 4 % | 6 % |
| sous le creux, toute heure, sommet, paliers | 10 min | 838 | 9,7 | -0,07 | 53 % | 21 % | 14 % | 4 % | 8 % |
| reprise, fenêtres, sommet, paliers | 15 min | 311 | 14,3 | -0,10 | 55 % | 19 % | 12 % | 5 % | 9 % |
| sous le creux, fenêtres, sommet, paliers | 15 min | 247 | 9,4 | +0,06 | 47 % | 23 % | 12 % | 3 % | 15 % |
| reprise, fenêtres, 4 fois le risque, sans palier | 15 min | 327 | 4,0 | -0,13 | 76 % | 0 % | 0 % | 13 % | 11 % |
| sous le creux, fenêtres, 4 fois le risque, sans palier | 15 min | 249 | 4,0 | -0,01 | 72 % | 0 % | 0 % | 12 % | 16 % |
| reprise, toute heure, sommet, paliers | 15 min | 1030 | 15,4 | -0,15 | 57 % | 20 % | 13 % | 4 % | 7 % |
| sous le creux, toute heure, sommet, paliers | 15 min | 814 | 9,7 | -0,05 | 51 % | 22 % | 14 % | 4 % | 9 % |
