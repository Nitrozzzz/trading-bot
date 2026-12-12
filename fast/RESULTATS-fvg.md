# La façon d'acheter de la vidéo @luxalgo, mise en règle et mesurée

Vidéo envoyée par Ben le 12 décembre 2026 : sur l'or en bougies d'une minute, l'assistant trace des niveaux puis un achat. Ce fichier est écrit par `python -m fast.fvg`. Aucun ordre n'est passé.

## La règle

1. Les niveaux. Un creux est le plus bas de 7 bougies, un sommet le plus haut de 7 bougies. Les stops des autres traders sont juste derrière : sous les creux, au-dessus des sommets.
2. Le balayage. Le cours passe sous un creux encore intact, puis revient au-dessus (les stops sont pris).
3. L'impulsion. Il repart assez fort pour laisser un trou entre le haut de la première bougie et le bas de la troisième.
4. L'entrée. Un ordre d'achat attend au bord haut du trou : on achète le retour du cours, pas sa hausse.
5. Le stop est sous le plus bas du mouvement, l'objectif juste sous le prochain sommet intact au-dessus.

La vente est le miroir. Trois versions sont comparées : la méthode complète, la même avec un objectif fixe à 2 fois le risque, et le trou seul sans balayage (pour voir ce que le balayage apporte).

Réglages, fixés avant tout résultat d'après la vidéo et jamais retouchés : le balayage date de 15 bougies au plus, l'ordre reste 15 bougies, la position est fermée après 60 bougies ou avant une coupure de plus de deux heures, un niveau compte 240 bougies, le trou vaut au moins 1 fois l'écart achat-vente, le risque au moins 3 fois, le sommet visé est à 1,5 fois le risque au moins. Une position à la fois par marché.

Prix : achat au prix vendeur, vente au prix acheteur, donc l'écart est payé. Stop et objectif dans la même bougie : le stop passe d'abord. La prime du stop garanti de Capital.com n'est pas comptée.

Lecture : le t compte pour un seul essai les trades ouverts dans le même quart d'heure. À 2 ou plus une ligne est « à confirmer », et elle ne « tient » que si ses deux périodes sont positives. Avec autant de lignes, une sur vingt environ passe la barre par hasard. « Gain en risques » : gain moyen divisé par la distance au stop.

## Contrôle : la règle retrouve-t-elle le trade de la vidéo ?

Vidéo : achat vers 3781,6, stop 3774,45, objectif 3795,50, tracé à 5 h 11 heure de Paris le 10 décembre 2026. Ce que la règle voit sur l'or à la minute à ce moment-là :

| Heure de Paris | Entrée | Stop | Sommet visé | Balayage | Issue | Sortie |
|---|---:|---:|---:|---|---|---:|
| 05 h 04 | 3779,50 | 3774,33 | 3787,48 | oui | pas servi | n. d. |
| 05 h 06 | 3783,09 | 3774,58 | 3818,57 | oui | pas servi | n. d. |

L'ordre de la vidéo sur nos cours de Capital.com : après le tracé, le prix vendeur le plus bas a été 3784,12 à 05 h 33, avant que l'objectif soit touché à 05 h 47. Le cours n'est donc pas revenu à 3781,6 : l'ordre d'achat n'aurait pas été servi, la hausse s'est faite sans lui.

## Bougies de 30 minutes, depuis 2024

25 marchés du dépôt (jour et nuit pour l'or, l'argent, le pétrole, le gaz, trois devises, bitcoin et ether ; séance du marché pour les indices et les actions), du 02/01/2024 au 10/12/2026 : 40329 trades. Périodes : 2024-2025 puis 2026.

| Version | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trou seul, objectif 2 fois le risque | 17117 | 11230 | +0,015 % | +0,078 % | 0,062 % | 45 % | -0,01 | +0,9 | +0,020 % | +0,005 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 12583 | 9246 | -0,002 % | +0,058 % | 0,060 % | 43 % | -0,01 | +0,2 | +0,007 % | -0,022 % | rien de net |
| balayage, trou, objectif au sommet | 10629 | 8168 | -0,011 % | +0,047 % | 0,058 % | 40 % | -0,02 | -1,1 | -0,002 % | -0,030 % | rien de net |

Par classe d'actifs :

| Version | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| balayage, trou, objectif 2 fois le risque | Indices | 3124 | 2379 | +0,033 % | +0,046 % | 0,013 % | 50 % | +0,02 | +3,3 | +0,031 % | +0,037 % | tient sur les deux périodes |
| trou seul, objectif 2 fois le risque | Indices | 5040 | 3476 | +0,032 % | +0,046 % | 0,013 % | 51 % | +0,02 | +3,0 | +0,030 % | +0,038 % | tient sur les deux périodes |
| balayage, trou, objectif au sommet | Indices | 2436 | 1910 | +0,021 % | +0,034 % | 0,013 % | 48 % | +0,00 | +1,9 | +0,029 % | +0,004 % | rien de net |
| trou seul, objectif 2 fois le risque | Actions | 3684 | 2641 | +0,008 % | +0,145 % | 0,137 % | 48 % | -0,02 | +0,7 | +0,055 % | -0,094 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Devises | 2460 | 2260 | +0,003 % | +0,012 % | 0,009 % | 39 % | -0,01 | +0,5 | +0,009 % | -0,012 % | rien de net |
| trou seul, objectif 2 fois le risque | Devises | 2737 | 2480 | +0,002 % | +0,011 % | 0,009 % | 40 % | -0,03 | +0,4 | +0,005 % | -0,004 % | rien de net |
| trou seul, objectif 2 fois le risque | Crypto | 2254 | 2090 | +0,036 % | +0,134 % | 0,097 % | 40 % | -0,00 | +0,3 | -0,012 % | +0,132 % | rien de net |
| balayage, trou, objectif au sommet | Devises | 2226 | 2054 | +0,000 % | +0,009 % | 0,009 % | 35 % | -0,03 | +0,1 | +0,004 % | -0,009 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Matières premières | 2950 | 2745 | +0,002 % | +0,075 % | 0,073 % | 39 % | -0,02 | -0,2 | -0,001 % | +0,006 % | rien de net |
| trou seul, objectif 2 fois le risque | Matières premières | 3402 | 3163 | -0,005 % | +0,069 % | 0,074 % | 40 % | -0,03 | -0,3 | +0,001 % | -0,019 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Crypto | 1958 | 1826 | -0,032 % | +0,062 % | 0,094 % | 38 % | -0,03 | -0,4 | -0,026 % | -0,042 % | rien de net |
| balayage, trou, objectif au sommet | Crypto | 1767 | 1635 | -0,037 % | +0,053 % | 0,091 % | 36 % | -0,04 | -0,6 | -0,064 % | +0,016 % | rien de net |
| balayage, trou, objectif au sommet | Actions | 1655 | 1362 | -0,020 % | +0,119 % | 0,139 % | 46 % | -0,03 | -0,7 | +0,020 % | -0,105 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Actions | 2091 | 1671 | -0,037 % | +0,103 % | 0,139 % | 46 % | -0,03 | -1,0 | +0,013 % | -0,145 % | rien de net |
| balayage, trou, objectif au sommet | Matières premières | 2545 | 2429 | -0,027 % | +0,043 % | 0,071 % | 36 % | -0,03 | -1,2 | -0,009 % | -0,063 % | rien de net |

## Bougies de 1, 5 et 15 minutes, cours à la minute du rejeu

43 marchés, du 12/09/2026 au 12/12/2026, jour, nuit et week-end : 132891 trades. Périodes : première et deuxième moitié.

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| balayage, trou, objectif au sommet | 15 min | 3690 | 2309 | -0,033 % | +0,023 % | 0,056 % | 35 % | -0,07 | -0,8 | -0,040 % | -0,027 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | 5204 | 2927 | -0,022 % | +0,053 % | 0,075 % | 40 % | -0,05 | -1,2 | -0,052 % | +0,007 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | 4388 | 2605 | -0,025 % | +0,040 % | 0,065 % | 38 % | -0,06 | -1,3 | -0,047 % | -0,004 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 5 min | 9938 | 4364 | -0,018 % | +0,031 % | 0,050 % | 37 % | -0,08 | -3,0 | -0,014 % | -0,022 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | 11762 | 4734 | -0,036 % | +0,019 % | 0,055 % | 38 % | -0,08 | -4,1 | -0,037 % | -0,036 % | à couper |
| balayage, trou, objectif au sommet | 5 min | 8262 | 4033 | -0,036 % | +0,004 % | 0,040 % | 33 % | -0,11 | -4,3 | -0,033 % | -0,039 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | 36694 | 6281 | -0,026 % | +0,010 % | 0,036 % | 38 % | -0,12 | -7,2 | -0,024 % | -0,028 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | 29741 | 6009 | -0,025 % | +0,007 % | 0,032 % | 36 % | -0,12 | -7,3 | -0,021 % | -0,029 % | à couper |
| balayage, trou, objectif au sommet | 1 min | 23212 | 5747 | -0,024 % | +0,002 % | 0,026 % | 33 % | -0,15 | -8,5 | -0,019 % | -0,027 % | à couper |

Par classe d'actifs :

| Version | Bougie | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| balayage, trou, objectif 2 fois le risque | 5 min | Indices | 3514 | 2178 | +0,010 % | +0,024 % | 0,014 % | 38 % | -0,02 | +1,5 | +0,009 % | +0,011 % | rien de net |
| trou seul, objectif 2 fois le risque | 5 min | Indices | 3814 | 2369 | +0,014 % | +0,028 % | 0,014 % | 41 % | +0,00 | +1,5 | -0,001 % | +0,028 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Indices | 1200 | 847 | +0,010 % | +0,025 % | 0,015 % | 34 % | -0,06 | +0,9 | -0,019 % | +0,039 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | Indices | 1461 | 1035 | +0,019 % | +0,034 % | 0,015 % | 42 % | -0,02 | +0,4 | -0,008 % | +0,046 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | Indices | 1339 | 946 | +0,013 % | +0,027 % | 0,015 % | 38 % | -0,05 | +0,4 | -0,021 % | +0,047 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | Matières premières | 866 | 754 | +0,032 % | +0,105 % | 0,073 % | 43 % | +0,04 | +0,3 | -0,027 % | +0,090 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Matières premières | 637 | 539 | +0,024 % | +0,081 % | 0,057 % | 38 % | +0,01 | +0,3 | +0,068 % | -0,015 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | Matières premières | 748 | 653 | +0,031 % | +0,099 % | 0,068 % | 40 % | +0,01 | +0,2 | +0,030 % | +0,032 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | Actions | 1080 | 816 | -0,073 % | +0,110 % | 0,183 % | 39 % | -0,10 | -0,6 | -0,139 % | -0,014 % | rien de net |
| balayage, trou, objectif au sommet | 5 min | Indices | 3183 | 2005 | -0,006 % | +0,008 % | 0,013 % | 34 % | -0,06 | -0,6 | -0,004 % | -0,007 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 5 min | Matières premières | 1789 | 1432 | -0,002 % | +0,054 % | 0,056 % | 38 % | -0,03 | -0,7 | +0,017 % | -0,019 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Crypto | 314 | 266 | -0,071 % | +0,052 % | 0,123 % | 37 % | -0,08 | -0,8 | -0,201 % | +0,057 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | Crypto | 493 | 409 | -0,115 % | +0,069 % | 0,184 % | 40 % | -0,08 | -0,8 | -0,132 % | -0,101 % | rien de net |
| trou seul, objectif 2 fois le risque | 1 min | Indices | 15337 | 5067 | -0,004 % | +0,008 % | 0,013 % | 40 % | -0,07 | -0,9 | -0,007 % | -0,002 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | Crypto | 382 | 329 | -0,107 % | +0,046 % | 0,153 % | 37 % | -0,08 | -0,9 | -0,188 % | -0,032 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Devises | 961 | 790 | -0,010 % | +0,003 % | 0,012 % | 33 % | -0,09 | -1,1 | -0,013 % | -0,007 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 1 min | Indices | 13792 | 4840 | -0,007 % | +0,006 % | 0,012 % | 36 % | -0,08 | -1,2 | -0,005 % | -0,008 % | rien de net |
| trou seul, objectif 2 fois le risque | 5 min | Matières premières | 2112 | 1643 | -0,034 % | +0,025 % | 0,059 % | 40 % | -0,07 | -1,4 | -0,039 % | -0,028 % | rien de net |
| balayage, trou, objectif au sommet | 5 min | Matières premières | 1571 | 1267 | -0,025 % | +0,024 % | 0,049 % | 35 % | -0,07 | -1,5 | +0,004 % | -0,051 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | Actions | 815 | 651 | -0,115 % | +0,060 % | 0,175 % | 36 % | -0,12 | -1,7 | -0,122 % | -0,109 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Actions | 578 | 501 | -0,204 % | -0,030 % | 0,175 % | 35 % | -0,14 | -2,0 | -0,165 % | -0,235 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Crypto | 825 | 709 | -0,091 % | +0,019 % | 0,111 % | 34 % | -0,16 | -2,2 | -0,048 % | -0,131 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Crypto | 1028 | 872 | -0,097 % | +0,027 % | 0,123 % | 36 % | -0,13 | -2,6 | -0,085 % | -0,108 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Actions | 1307 | 962 | -0,086 % | +0,085 % | 0,172 % | 36 % | -0,13 | -2,8 | -0,118 % | -0,062 % | à couper |
| balayage, trou, objectif 2 fois le risque | 15 min | Devises | 1104 | 887 | -0,015 % | -0,003 % | 0,013 % | 36 % | -0,07 | -2,8 | -0,032 % | +0,000 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Crypto | 650 | 571 | -0,102 % | -0,010 % | 0,092 % | 32 % | -0,20 | -3,0 | -0,130 % | -0,077 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Indices | 12072 | 4680 | -0,009 % | +0,003 % | 0,011 % | 32 % | -0,12 | -3,1 | -0,007 % | -0,010 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Devises | 3043 | 2057 | -0,009 % | +0,003 % | 0,012 % | 37 % | -0,12 | -3,2 | -0,013 % | -0,006 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Devises | 2503 | 1776 | -0,010 % | +0,002 % | 0,012 % | 35 % | -0,14 | -3,2 | -0,009 % | -0,011 % | à couper |
| trou seul, objectif 2 fois le risque | 15 min | Devises | 1304 | 1026 | -0,025 % | -0,011 % | 0,013 % | 37 % | -0,11 | -3,3 | -0,021 % | -0,028 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Devises | 2066 | 1559 | -0,010 % | +0,001 % | 0,011 % | 33 % | -0,16 | -3,8 | -0,009 % | -0,012 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Matières premières | 7326 | 4042 | -0,023 % | +0,022 % | 0,045 % | 40 % | -0,07 | -4,0 | -0,022 % | -0,025 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Actions | 792 | 647 | -0,191 % | -0,029 % | 0,163 % | 31 % | -0,22 | -4,0 | -0,236 % | -0,162 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Actions | 1765 | 1256 | -0,159 % | +0,016 % | 0,175 % | 35 % | -0,17 | -4,2 | -0,131 % | -0,181 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Matières premières | 5943 | 3564 | -0,023 % | +0,019 % | 0,042 % | 37 % | -0,09 | -4,7 | -0,025 % | -0,021 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Actions | 1141 | 800 | -0,137 % | -0,006 % | 0,131 % | 33 % | -0,25 | -4,9 | -0,118 % | -0,150 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Crypto | 1096 | 907 | -0,104 % | -0,020 % | 0,084 % | 32 % | -0,26 | -5,1 | -0,070 % | -0,128 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Crypto | 1755 | 1416 | -0,089 % | -0,002 % | 0,087 % | 34 % | -0,22 | -5,4 | -0,065 % | -0,106 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Crypto | 2598 | 1967 | -0,076 % | +0,012 % | 0,088 % | 35 % | -0,19 | -5,6 | -0,077 % | -0,074 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Matières premières | 4700 | 3105 | -0,028 % | +0,009 % | 0,037 % | 34 % | -0,14 | -6,0 | -0,029 % | -0,027 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Actions | 2141 | 1210 | -0,144 % | +0,008 % | 0,152 % | 34 % | -0,20 | -6,2 | -0,126 % | -0,158 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Devises | 4203 | 2659 | -0,009 % | +0,001 % | 0,009 % | 33 % | -0,19 | -7,5 | -0,008 % | -0,010 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Devises | 6110 | 3322 | -0,009 % | +0,001 % | 0,010 % | 34 % | -0,18 | -8,4 | -0,007 % | -0,011 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Actions | 3148 | 1681 | -0,140 % | +0,014 % | 0,154 % | 36 % | -0,19 | -8,5 | -0,115 % | -0,159 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Devises | 8285 | 4006 | -0,010 % | -0,000 % | 0,010 % | 36 % | -0,19 | -10,0 | -0,008 % | -0,012 % | à couper |

Comment les trades se terminent :

| Version | Bougie | Trades | Au stop | À l'objectif | À la durée |
|---|---|---:|---:|---:|---:|
| balayage, trou, objectif au sommet | 1 min | 23212 | 60 % | 18 % | 22 % |
| balayage, trou, objectif 2 fois le risque | 1 min | 29741 | 53 % | 16 % | 32 % |
| trou seul, objectif 2 fois le risque | 1 min | 36694 | 45 % | 12 % | 43 % |
| balayage, trou, objectif au sommet | 5 min | 8262 | 60 % | 19 % | 21 % |
| balayage, trou, objectif 2 fois le risque | 5 min | 9938 | 51 % | 17 % | 31 % |
| trou seul, objectif 2 fois le risque | 5 min | 11762 | 46 % | 14 % | 40 % |
| balayage, trou, objectif au sommet | 15 min | 3690 | 58 % | 19 % | 24 % |
| balayage, trou, objectif 2 fois le risque | 15 min | 4388 | 50 % | 18 % | 33 % |
| trou seul, objectif 2 fois le risque | 15 min | 5204 | 44 % | 15 % | 41 % |

L'or seul (le marché de la vidéo) :

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trou seul, objectif 2 fois le risque | 1 min | 1834 | 1761 | +0,003 % | +0,016 % | 0,014 % | 41 % | -0,03 | +1,0 | -0,002 % | +0,007 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | 120 | 120 | +0,037 % | +0,051 % | 0,014 % | 38 % | +0,23 | +0,5 | +0,051 % | +0,024 % | rien de net |
| trou seul, objectif 2 fois le risque | 5 min | 425 | 423 | +0,003 % | +0,017 % | 0,014 % | 39 % | -0,04 | +0,1 | -0,041 % | +0,050 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | 143 | 143 | -0,000 % | +0,013 % | 0,013 % | 46 % | +0,05 | -0,0 | -0,065 % | +0,067 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | 135 | 135 | -0,010 % | +0,003 % | 0,014 % | 39 % | +0,01 | -0,2 | -0,073 % | +0,056 % | rien de net |
| balayage, trou, objectif au sommet | 5 min | 372 | 371 | -0,002 % | +0,011 % | 0,013 % | 34 % | -0,06 | -0,2 | -0,006 % | +0,001 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 1 min | 1596 | 1541 | -0,003 % | +0,010 % | 0,014 % | 37 % | -0,07 | -0,5 | -0,009 % | +0,002 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 5 min | 395 | 394 | -0,012 % | +0,001 % | 0,014 % | 35 % | -0,09 | -0,7 | -0,039 % | +0,014 % | rien de net |
| balayage, trou, objectif au sommet | 1 min | 1441 | 1405 | -0,015 % | -0,001 % | 0,014 % | 33 % | -0,14 | -2,7 | -0,019 % | -0,011 % | à couper |
