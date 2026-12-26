# La façon d'acheter de la vidéo @luxalgo, mise en règle et mesurée

Vidéo envoyée par Ben le 12 décembre 2026 : sur l'or en bougies d'une minute, l'assistant trace des niveaux puis un achat. Ce fichier est écrit par `python -m fast.fvg --minute`. Aucun ordre n'est passé.

## La règle

1. Les niveaux. Un creux est le plus bas de 7 bougies, un sommet le plus haut de 7 bougies. Les stops des autres traders sont juste derrière : sous les creux, au-dessus des sommets.
2. Le balayage. Le cours passe sous un creux encore intact, puis revient au-dessus (les stops sont pris).
3. L'impulsion. Il repart assez fort pour laisser un trou entre le haut de la première bougie et le bas de la troisième.
4. L'entrée. Un ordre d'achat attend au bord haut du trou : on achète le retour du cours, pas sa hausse.
5. Le stop est sous le plus bas du mouvement, l'objectif juste sous le prochain sommet intact au-dessus.

La vente est le miroir. Trois versions sont comparées : la méthode complète, la même avec un objectif fixe à 2 fois le risque, et le trou seul sans balayage (pour voir ce que le balayage apporte).

Réglages, fixés avant tout résultat d'après la vidéo et jamais retouchés : le balayage date de 15 bougies au plus, l'ordre reste 15 bougies, la position est fermée après 60 bougies ou avant une coupure de plus de deux heures, un niveau compte 240 bougies, le trou vaut au moins 1 fois l'écart achat-vente, le risque au moins 3 fois, le sommet visé est à 1,5 fois le risque au moins. Une position à la fois par marché.

Prix : achat au prix vendeur, vente au prix acheteur, donc l'écart est payé. Stop et objectif dans la même bougie : le stop passe d'abord. Les frais de nuit et la prime du stop garanti de Capital.com ne sont pas comptés.

Lecture : le t compte pour un seul essai les trades ouverts dans le même quart d'heure. À 2 ou plus une ligne est « à confirmer », et elle ne « tient » que si ses deux périodes sont positives. Avec autant de lignes, une sur vingt environ passe la barre par hasard. « Gain en risques » : gain moyen divisé par la distance au stop.

## Contrôle : la règle retrouve-t-elle le trade de la vidéo ?

Vidéo : achat vers 3781,6, stop 3774,45, objectif 3795,50, tracé à 5 h 11 heure de Paris le 10 décembre 2026. Ce que la règle voit sur l'or à la minute à ce moment-là :

| Heure de Paris | Entrée | Stop | Sommet visé | Balayage | Issue | Sortie |
|---|---:|---:|---:|---|---|---:|
| 05 h 04 | 3779,50 | 3774,33 | 3787,48 | oui | pas servi | n. d. |
| 05 h 06 | 3783,09 | 3774,58 | 3818,57 | oui | pas servi | n. d. |

L'ordre de la vidéo sur nos cours de Capital.com : après le tracé, le prix vendeur le plus bas a été 3784,12 à 05 h 33, avant que l'objectif soit touché à 05 h 47. Le cours n'est donc pas revenu à 3781,6 : l'ordre d'achat n'aurait pas été servi, la hausse s'est faite sans lui.

## Bougies de 30 minutes, depuis 2024

25 marchés du dépôt (jour et nuit pour l'or, l'argent, le pétrole, le gaz, trois devises, bitcoin et ether ; séance du marché pour les indices et les actions), du 02/01/2024 au 10/12/2026 : 39614 trades. Périodes : 2024-2025 puis 2026.

| Version | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trou seul, objectif 2 fois le risque | 16953 | 10947 | -0,046 % | +0,015 % | 0,062 % | 43 % | -0,04 | -2,9 | -0,038 % | -0,065 % | à couper |
| balayage, trou, objectif 2 fois le risque | 12301 | 8982 | -0,052 % | +0,007 % | 0,059 % | 41 % | -0,04 | -3,1 | -0,042 % | -0,073 % | à couper |
| balayage, trou, objectif au sommet | 10360 | 7894 | -0,057 % | +0,001 % | 0,057 % | 39 % | -0,06 | -3,8 | -0,042 % | -0,087 % | à couper |

Par classe d'actifs :

| Version | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| balayage, trou, objectif 2 fois le risque | Indices | 3024 | 2248 | +0,002 % | +0,016 % | 0,013 % | 48 % | -0,02 | +0,8 | +0,002 % | +0,003 % | rien de net |
| balayage, trou, objectif au sommet | Indices | 2323 | 1788 | -0,002 % | +0,012 % | 0,013 % | 46 % | -0,03 | -0,1 | +0,008 % | -0,021 % | rien de net |
| trou seul, objectif 2 fois le risque | Indices | 4974 | 3302 | -0,004 % | +0,009 % | 0,013 % | 47 % | -0,02 | -0,6 | -0,006 % | +0,001 % | rien de net |
| trou seul, objectif 2 fois le risque | Crypto | 2272 | 2079 | -0,058 % | +0,039 % | 0,097 % | 39 % | -0,02 | -1,4 | -0,112 % | +0,047 % | rien de net |
| balayage, trou, objectif au sommet | Crypto | 1764 | 1624 | -0,085 % | +0,006 % | 0,091 % | 35 % | -0,06 | -1,5 | -0,107 % | -0,041 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Devises | 2431 | 2197 | -0,013 % | -0,004 % | 0,009 % | 37 % | -0,05 | -1,6 | -0,008 % | -0,024 % | rien de net |
| balayage, trou, objectif au sommet | Devises | 2220 | 2014 | -0,012 % | -0,003 % | 0,009 % | 34 % | -0,07 | -1,8 | -0,009 % | -0,021 % | rien de net |
| trou seul, objectif 2 fois le risque | Actions | 3568 | 2484 | -0,089 % | +0,046 % | 0,135 % | 45 % | -0,04 | -1,9 | -0,032 % | -0,213 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Crypto | 1952 | 1812 | -0,106 % | -0,012 % | 0,094 % | 36 % | -0,05 | -1,9 | -0,114 % | -0,088 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Matières premières | 2920 | 2714 | -0,073 % | +0,000 % | 0,073 % | 38 % | -0,05 | -2,3 | -0,071 % | -0,077 % | à couper |
| trou seul, objectif 2 fois le risque | Matières premières | 3404 | 3155 | -0,079 % | -0,005 % | 0,074 % | 39 % | -0,05 | -2,4 | -0,057 % | -0,124 % | à couper |
| balayage, trou, objectif 2 fois le risque | Actions | 1974 | 1565 | -0,100 % | +0,036 % | 0,136 % | 44 % | -0,05 | -2,5 | -0,043 % | -0,228 % | à couper |
| trou seul, objectif 2 fois le risque | Devises | 2735 | 2444 | -0,017 % | -0,009 % | 0,009 % | 37 % | -0,08 | -2,6 | -0,018 % | -0,015 % | à couper |
| balayage, trou, objectif au sommet | Actions | 1532 | 1249 | -0,120 % | +0,015 % | 0,135 % | 44 % | -0,06 | -2,8 | -0,078 % | -0,210 % | à couper |
| balayage, trou, objectif au sommet | Matières premières | 2521 | 2387 | -0,088 % | -0,017 % | 0,071 % | 35 % | -0,06 | -2,9 | -0,053 % | -0,158 % | à couper |

## Bougies de 1, 5 et 15 minutes, cours à la minute du rejeu

43 marchés, du 12/12/2024 au 12/12/2026, jour, nuit et week-end : 1113478 trades. Périodes : première et deuxième moitié.

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| balayage, trou, objectif au sommet | 15 min | 29872 | 18728 | -0,036 % | +0,013 % | 0,049 % | 35 % | -0,09 | -5,0 | -0,030 % | -0,042 % | à couper |
| balayage, trou, objectif 2 fois le risque | 15 min | 35299 | 20869 | -0,044 % | +0,011 % | 0,055 % | 37 % | -0,08 | -6,6 | -0,043 % | -0,044 % | à couper |
| trou seul, objectif 2 fois le risque | 15 min | 42167 | 23238 | -0,049 % | +0,012 % | 0,061 % | 39 % | -0,07 | -7,0 | -0,049 % | -0,048 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | 80365 | 35256 | -0,043 % | -0,000 % | 0,043 % | 36 % | -0,12 | -13,6 | -0,046 % | -0,041 % | à couper |
| balayage, trou, objectif au sommet | 5 min | 67963 | 32878 | -0,041 % | -0,003 % | 0,038 % | 34 % | -0,13 | -14,0 | -0,038 % | -0,045 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | 95073 | 38012 | -0,044 % | +0,004 % | 0,048 % | 38 % | -0,10 | -14,5 | -0,041 % | -0,048 % | à couper |
| balayage, trou, objectif au sommet | 1 min | 197780 | 47150 | -0,029 % | -0,002 % | 0,028 % | 33 % | -0,17 | -30,4 | -0,028 % | -0,031 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | 252426 | 49384 | -0,033 % | -0,001 % | 0,032 % | 35 % | -0,16 | -32,2 | -0,031 % | -0,036 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | 312533 | 51669 | -0,038 % | -0,002 % | 0,035 % | 36 % | -0,16 | -33,7 | -0,037 % | -0,038 % | à couper |

Par classe d'actifs :

| Version | Bougie | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| balayage, trou, objectif au sommet | 15 min | Indices | 9023 | 6457 | -0,003 % | +0,013 % | 0,016 % | 35 % | -0,05 | +0,2 | -0,002 % | -0,003 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Crypto | 2842 | 2521 | -0,056 % | +0,063 % | 0,119 % | 36 % | -0,09 | -1,9 | -0,038 % | -0,080 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | Matières premières | 5779 | 4930 | -0,034 % | +0,037 % | 0,071 % | 39 % | -0,04 | -2,2 | -0,027 % | -0,041 % | à couper |
| trou seul, objectif 2 fois le risque | 15 min | Matières premières | 6733 | 5650 | -0,040 % | +0,034 % | 0,075 % | 41 % | -0,03 | -2,4 | -0,028 % | -0,052 % | à couper |
| balayage, trou, objectif 2 fois le risque | 15 min | Indices | 10121 | 7202 | -0,017 % | -0,001 % | 0,016 % | 37 % | -0,07 | -2,7 | -0,019 % | -0,015 % | à couper |
| balayage, trou, objectif au sommet | 15 min | Matières premières | 4921 | 4212 | -0,051 % | +0,013 % | 0,064 % | 35 % | -0,08 | -3,0 | -0,067 % | -0,037 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Indices | 29462 | 17919 | -0,013 % | +0,003 % | 0,016 % | 39 % | -0,06 | -3,1 | -0,014 % | -0,012 % | à couper |
| trou seul, objectif 2 fois le risque | 15 min | Indices | 11432 | 7935 | -0,026 % | -0,010 % | 0,016 % | 38 % | -0,07 | -3,5 | -0,026 % | -0,027 % | à couper |
| trou seul, objectif 2 fois le risque | 15 min | Actions | 9461 | 6823 | -0,071 % | +0,036 % | 0,107 % | 40 % | -0,07 | -3,9 | -0,071 % | -0,071 % | à couper |
| trou seul, objectif 2 fois le risque | 15 min | Crypto | 4151 | 3598 | -0,145 % | +0,027 % | 0,172 % | 38 % | -0,08 | -3,9 | -0,159 % | -0,129 % | à couper |
| balayage, trou, objectif 2 fois le risque | 15 min | Crypto | 3388 | 2975 | -0,135 % | +0,015 % | 0,149 % | 37 % | -0,09 | -4,0 | -0,142 % | -0,125 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Indices | 26338 | 16488 | -0,015 % | -0,000 % | 0,015 % | 37 % | -0,08 | -4,2 | -0,014 % | -0,016 % | à couper |
| balayage, trou, objectif 2 fois le risque | 15 min | Actions | 7166 | 5472 | -0,073 % | +0,030 % | 0,103 % | 40 % | -0,08 | -4,4 | -0,061 % | -0,086 % | à couper |
| balayage, trou, objectif au sommet | 15 min | Actions | 5532 | 4496 | -0,093 % | +0,010 % | 0,102 % | 37 % | -0,11 | -4,6 | -0,057 % | -0,130 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Indices | 23484 | 14911 | -0,015 % | -0,001 % | 0,014 % | 34 % | -0,09 | -5,0 | -0,015 % | -0,015 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Crypto | 6286 | 5621 | -0,071 % | +0,008 % | 0,079 % | 34 % | -0,13 | -5,4 | -0,064 % | -0,083 % | à couper |
| balayage, trou, objectif au sommet | 15 min | Devises | 7554 | 6083 | -0,017 % | -0,003 % | 0,014 % | 33 % | -0,12 | -5,6 | -0,018 % | -0,016 % | à couper |
| trou seul, objectif 2 fois le risque | 15 min | Devises | 10390 | 7802 | -0,020 % | -0,006 % | 0,014 % | 37 % | -0,10 | -6,3 | -0,020 % | -0,020 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Crypto | 9152 | 7870 | -0,102 % | +0,012 % | 0,114 % | 37 % | -0,12 | -6,8 | -0,081 % | -0,128 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Crypto | 7548 | 6598 | -0,114 % | -0,017 % | 0,097 % | 35 % | -0,14 | -6,9 | -0,104 % | -0,127 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Matières premières | 13439 | 10729 | -0,053 % | +0,006 % | 0,060 % | 36 % | -0,11 | -6,9 | -0,069 % | -0,040 % | à couper |
| balayage, trou, objectif 2 fois le risque | 15 min | Devises | 8845 | 6929 | -0,022 % | -0,008 % | 0,014 % | 35 % | -0,12 | -7,3 | -0,024 % | -0,020 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Matières premières | 15889 | 12273 | -0,059 % | +0,004 % | 0,063 % | 38 % | -0,10 | -7,5 | -0,066 % | -0,054 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Matières premières | 11420 | 9302 | -0,053 % | +0,001 % | 0,054 % | 34 % | -0,13 | -7,5 | -0,060 % | -0,048 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Actions | 12488 | 8641 | -0,094 % | +0,007 % | 0,102 % | 37 % | -0,13 | -7,7 | -0,099 % | -0,090 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Actions | 9774 | 7400 | -0,117 % | -0,023 % | 0,094 % | 34 % | -0,17 | -8,5 | -0,090 % | -0,147 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Actions | 16072 | 10497 | -0,095 % | +0,011 % | 0,106 % | 37 % | -0,12 | -8,8 | -0,078 % | -0,114 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Devises | 16999 | 12444 | -0,015 % | -0,003 % | 0,012 % | 32 % | -0,17 | -11,8 | -0,014 % | -0,016 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Devises | 20552 | 14396 | -0,016 % | -0,003 % | 0,013 % | 34 % | -0,16 | -12,8 | -0,015 % | -0,016 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Devises | 24498 | 16266 | -0,017 % | -0,003 % | 0,013 % | 36 % | -0,14 | -13,2 | -0,017 % | -0,016 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Crypto | 13177 | 11152 | -0,068 % | -0,004 % | 0,064 % | 33 % | -0,20 | -14,6 | -0,054 % | -0,093 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Indices | 101003 | 37574 | -0,014 % | -0,001 % | 0,013 % | 35 % | -0,13 | -15,4 | -0,014 % | -0,014 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Crypto | 18314 | 14948 | -0,075 % | -0,007 % | 0,069 % | 34 % | -0,19 | -15,8 | -0,056 % | -0,105 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Indices | 115753 | 39666 | -0,014 % | -0,001 % | 0,014 % | 37 % | -0,12 | -16,6 | -0,015 % | -0,014 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Matières premières | 31877 | 21873 | -0,043 % | -0,003 % | 0,040 % | 33 % | -0,17 | -17,3 | -0,044 % | -0,042 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Actions | 24409 | 12522 | -0,078 % | +0,001 % | 0,079 % | 33 % | -0,19 | -17,4 | -0,069 % | -0,088 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Indices | 86574 | 35548 | -0,014 % | -0,002 % | 0,012 % | 33 % | -0,15 | -17,4 | -0,015 % | -0,013 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Crypto | 25197 | 19608 | -0,089 % | -0,016 % | 0,073 % | 35 % | -0,19 | -19,5 | -0,086 % | -0,094 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Matières premières | 41698 | 25994 | -0,048 % | -0,002 % | 0,046 % | 35 % | -0,16 | -19,6 | -0,048 % | -0,048 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Actions | 34766 | 15150 | -0,085 % | +0,002 % | 0,087 % | 34 % | -0,19 | -20,5 | -0,074 % | -0,099 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Matières premières | 52137 | 29898 | -0,051 % | -0,002 % | 0,050 % | 37 % | -0,15 | -21,4 | -0,053 % | -0,050 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Actions | 46873 | 18551 | -0,091 % | -0,000 % | 0,091 % | 36 % | -0,18 | -23,9 | -0,081 % | -0,102 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Devises | 41743 | 24685 | -0,011 % | -0,001 % | 0,010 % | 32 % | -0,20 | -25,2 | -0,012 % | -0,010 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Devises | 56645 | 29305 | -0,012 % | -0,001 % | 0,011 % | 34 % | -0,19 | -27,4 | -0,012 % | -0,011 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Devises | 72573 | 33472 | -0,013 % | -0,002 % | 0,011 % | 36 % | -0,19 | -32,1 | -0,014 % | -0,012 % | à couper |

Comment les trades se terminent :

| Version | Bougie | Trades | Au stop | À l'objectif | À la durée |
|---|---|---:|---:|---:|---:|
| balayage, trou, objectif au sommet | 1 min | 197780 | 60 % | 17 % | 24 % |
| balayage, trou, objectif 2 fois le risque | 1 min | 252426 | 53 % | 14 % | 33 % |
| trou seul, objectif 2 fois le risque | 1 min | 312533 | 46 % | 11 % | 43 % |
| balayage, trou, objectif au sommet | 5 min | 67963 | 59 % | 17 % | 24 % |
| balayage, trou, objectif 2 fois le risque | 5 min | 80365 | 52 % | 16 % | 33 % |
| trou seul, objectif 2 fois le risque | 5 min | 95073 | 45 % | 13 % | 41 % |
| balayage, trou, objectif au sommet | 15 min | 29872 | 54 % | 17 % | 29 % |
| balayage, trou, objectif 2 fois le risque | 15 min | 35299 | 47 % | 16 % | 37 % |
| trou seul, objectif 2 fois le risque | 15 min | 42167 | 43 % | 14 % | 43 % |

L'or seul (le marché de la vidéo) :

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trou seul, objectif 2 fois le risque | 15 min | 1165 | 1165 | +0,033 % | +0,043 % | 0,010 % | 41 % | +0,02 | +1,4 | +0,018 % | +0,048 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | 1062 | 1062 | +0,024 % | +0,034 % | 0,010 % | 41 % | +0,05 | +1,1 | -0,004 % | +0,052 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | 974 | 974 | +0,010 % | +0,021 % | 0,010 % | 38 % | +0,03 | +0,5 | -0,007 % | +0,028 % | rien de net |
| balayage, trou, objectif au sommet | 5 min | 2876 | 2874 | -0,004 % | +0,007 % | 0,010 % | 35 % | -0,08 | -0,5 | -0,013 % | +0,006 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 5 min | 3080 | 3074 | -0,005 % | +0,005 % | 0,010 % | 36 % | -0,07 | -0,6 | -0,007 % | -0,002 % | rien de net |
| trou seul, objectif 2 fois le risque | 5 min | 3324 | 3313 | -0,010 % | +0,000 % | 0,010 % | 39 % | -0,06 | -1,1 | -0,018 % | -0,002 % | rien de net |
| trou seul, objectif 2 fois le risque | 1 min | 14911 | 14154 | -0,012 % | -0,001 % | 0,010 % | 38 % | -0,09 | -4,9 | -0,009 % | -0,014 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | 13475 | 12885 | -0,012 % | -0,002 % | 0,010 % | 36 % | -0,11 | -6,1 | -0,009 % | -0,015 % | à couper |
| balayage, trou, objectif au sommet | 1 min | 12407 | 12043 | -0,013 % | -0,003 % | 0,010 % | 33 % | -0,12 | -6,8 | -0,009 % | -0,016 % | à couper |
