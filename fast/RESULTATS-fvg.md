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

Tableaux à refaire avec `python -m fast.fvg --minute` : ils datent d'avant la correction du choix entre plusieurs ordres en attente (le premier servi ouvre la position), qui a retiré 0,04 à 0,06 % par trade avant frais aux bougies de 30 minutes.

43 marchés, du 12/12/2024 au 12/12/2026, jour, nuit et week-end : 1116379 trades. Périodes : première et deuxième moitié.

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| balayage, trou, objectif au sommet | 15 min | 30042 | 19106 | -0,003 % | +0,046 % | 0,049 % | 36 % | -0,05 | -0,0 | +0,002 % | -0,008 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | 35536 | 21346 | +0,000 % | +0,055 % | 0,055 % | 39 % | -0,04 | -1,0 | +0,002 % | -0,002 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | 42213 | 23748 | +0,003 % | +0,064 % | 0,061 % | 40 % | -0,03 | -1,0 | +0,005 % | +0,002 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 5 min | 80874 | 35635 | -0,018 % | +0,025 % | 0,043 % | 37 % | -0,08 | -6,7 | -0,022 % | -0,014 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | 95126 | 38322 | -0,015 % | +0,032 % | 0,048 % | 39 % | -0,07 | -7,3 | -0,013 % | -0,018 % | à couper |
| balayage, trou, objectif au sommet | 5 min | 68339 | 33160 | -0,024 % | +0,014 % | 0,038 % | 34 % | -0,10 | -8,7 | -0,022 % | -0,026 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | 253550 | 49424 | -0,022 % | +0,010 % | 0,032 % | 36 % | -0,13 | -23,0 | -0,019 % | -0,024 % | à couper |
| balayage, trou, objectif au sommet | 1 min | 198669 | 47184 | -0,021 % | +0,006 % | 0,028 % | 33 % | -0,14 | -23,8 | -0,020 % | -0,023 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | 312030 | 51667 | -0,024 % | +0,011 % | 0,035 % | 38 % | -0,13 | -24,8 | -0,024 % | -0,025 % | à couper |

Par classe d'actifs :

| Version | Bougie | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| balayage, trou, objectif au sommet | 15 min | Indices | 9097 | 6691 | +0,021 % | +0,037 % | 0,016 % | 36 % | -0,01 | +2,9 | +0,019 % | +0,023 % | tient sur les deux périodes |
| trou seul, objectif 2 fois le risque | 5 min | Indices | 29560 | 18328 | +0,006 % | +0,021 % | 0,015 % | 41 % | -0,02 | +2,1 | +0,004 % | +0,008 % | tient sur les deux périodes |
| balayage, trou, objectif 2 fois le risque | 5 min | Indices | 26564 | 16869 | +0,003 % | +0,018 % | 0,015 % | 38 % | -0,03 | +1,7 | +0,002 % | +0,004 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | Indices | 10197 | 7459 | +0,015 % | +0,030 % | 0,016 % | 39 % | -0,02 | +0,9 | +0,009 % | +0,020 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | Matières premières | 6740 | 5754 | +0,021 % | +0,096 % | 0,075 % | 42 % | +0,01 | +0,6 | +0,020 % | +0,022 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | Indices | 11453 | 8251 | +0,011 % | +0,027 % | 0,016 % | 40 % | -0,02 | +0,4 | +0,011 % | +0,011 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | Matières premières | 5836 | 5035 | +0,021 % | +0,091 % | 0,070 % | 40 % | +0,00 | +0,4 | +0,018 % | +0,023 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | Actions | 9479 | 6940 | +0,022 % | +0,129 % | 0,107 % | 42 % | -0,04 | +0,2 | +0,031 % | +0,012 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Crypto | 2860 | 2547 | +0,005 % | +0,123 % | 0,119 % | 37 % | -0,05 | +0,1 | +0,032 % | -0,032 % | rien de net |
| balayage, trou, objectif au sommet | 5 min | Indices | 23672 | 15258 | -0,002 % | +0,013 % | 0,014 % | 35 % | -0,05 | -0,7 | -0,003 % | -0,000 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Matières premières | 4965 | 4255 | -0,011 % | +0,053 % | 0,064 % | 36 % | -0,04 | -0,8 | -0,035 % | +0,011 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | Actions | 7181 | 5578 | +0,008 % | +0,111 % | 0,103 % | 42 % | -0,05 | -0,9 | +0,025 % | -0,010 % | rien de net |
| trou seul, objectif 2 fois le risque | 15 min | Crypto | 4139 | 3617 | -0,062 % | +0,111 % | 0,173 % | 40 % | -0,04 | -1,5 | -0,060 % | -0,064 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 15 min | Crypto | 3410 | 3016 | -0,062 % | +0,087 % | 0,149 % | 38 % | -0,05 | -1,8 | -0,047 % | -0,080 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Actions | 5541 | 4558 | -0,034 % | +0,069 % | 0,102 % | 39 % | -0,09 | -1,9 | +0,004 % | -0,072 % | rien de net |
| balayage, trou, objectif au sommet | 15 min | Devises | 7579 | 6186 | -0,008 % | +0,006 % | 0,014 % | 34 % | -0,08 | -2,6 | -0,009 % | -0,007 % | à couper |
| trou seul, objectif 2 fois le risque | 15 min | Devises | 10402 | 8011 | -0,008 % | +0,007 % | 0,014 % | 38 % | -0,07 | -2,8 | -0,006 % | -0,009 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Crypto | 6301 | 5665 | -0,037 % | +0,042 % | 0,079 % | 35 % | -0,10 | -2,9 | -0,025 % | -0,056 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Matières premières | 15891 | 12362 | -0,022 % | +0,041 % | 0,063 % | 39 % | -0,06 | -3,0 | -0,030 % | -0,016 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Matières premières | 13529 | 10821 | -0,022 % | +0,037 % | 0,059 % | 37 % | -0,08 | -3,6 | -0,045 % | -0,003 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Crypto | 9139 | 7918 | -0,050 % | +0,064 % | 0,114 % | 38 % | -0,09 | -3,6 | -0,028 % | -0,079 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Actions | 12518 | 8714 | -0,039 % | +0,062 % | 0,102 % | 38 % | -0,10 | -4,0 | -0,046 % | -0,032 % | à couper |
| balayage, trou, objectif 2 fois le risque | 15 min | Devises | 8912 | 7124 | -0,011 % | +0,002 % | 0,014 % | 37 % | -0,08 | -4,2 | -0,012 % | -0,011 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Actions | 16026 | 10559 | -0,038 % | +0,069 % | 0,106 % | 39 % | -0,09 | -4,3 | -0,022 % | -0,054 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Crypto | 7580 | 6694 | -0,069 % | +0,028 % | 0,097 % | 36 % | -0,11 | -4,3 | -0,054 % | -0,089 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Matières premières | 11494 | 9383 | -0,032 % | +0,022 % | 0,054 % | 35 % | -0,10 | -4,7 | -0,044 % | -0,022 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Actions | 9803 | 7470 | -0,082 % | +0,012 % | 0,094 % | 35 % | -0,14 | -6,2 | -0,057 % | -0,110 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Indices | 101733 | 37753 | -0,006 % | +0,007 % | 0,013 % | 36 % | -0,10 | -6,3 | -0,005 % | -0,006 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Indices | 115746 | 39836 | -0,005 % | +0,009 % | 0,014 % | 39 % | -0,08 | -6,7 | -0,006 % | -0,004 % | à couper |
| balayage, trou, objectif 2 fois le risque | 5 min | Devises | 20683 | 14619 | -0,010 % | +0,003 % | 0,013 % | 35 % | -0,13 | -8,6 | -0,009 % | -0,011 % | à couper |
| trou seul, objectif 2 fois le risque | 5 min | Devises | 24510 | 16521 | -0,009 % | +0,004 % | 0,013 % | 38 % | -0,11 | -8,7 | -0,009 % | -0,009 % | à couper |
| balayage, trou, objectif au sommet | 5 min | Devises | 17069 | 12616 | -0,011 % | +0,001 % | 0,012 % | 33 % | -0,14 | -8,9 | -0,010 % | -0,012 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Indices | 87135 | 35758 | -0,008 % | +0,005 % | 0,012 % | 33 % | -0,12 | -10,6 | -0,008 % | -0,007 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Crypto | 18347 | 14968 | -0,053 % | +0,016 % | 0,069 % | 35 % | -0,17 | -11,5 | -0,030 % | -0,089 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Crypto | 13223 | 11209 | -0,053 % | +0,011 % | 0,064 % | 34 % | -0,18 | -11,8 | -0,036 % | -0,083 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Matières premières | 32005 | 21973 | -0,033 % | +0,007 % | 0,040 % | 33 % | -0,14 | -13,9 | -0,036 % | -0,032 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Actions | 24433 | 12532 | -0,060 % | +0,019 % | 0,079 % | 34 % | -0,17 | -14,4 | -0,049 % | -0,073 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Crypto | 25106 | 19593 | -0,065 % | +0,008 % | 0,073 % | 36 % | -0,17 | -14,8 | -0,056 % | -0,079 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Matières premières | 41858 | 26102 | -0,035 % | +0,011 % | 0,046 % | 36 % | -0,14 | -15,2 | -0,039 % | -0,032 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Matières premières | 52040 | 29927 | -0,035 % | +0,015 % | 0,050 % | 38 % | -0,12 | -15,3 | -0,041 % | -0,031 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Actions | 34807 | 15173 | -0,057 % | +0,030 % | 0,087 % | 35 % | -0,16 | -15,8 | -0,046 % | -0,071 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Actions | 46738 | 18546 | -0,061 % | +0,029 % | 0,091 % | 37 % | -0,15 | -19,2 | -0,052 % | -0,073 % | à couper |
| balayage, trou, objectif au sommet | 1 min | Devises | 41873 | 24757 | -0,009 % | +0,001 % | 0,010 % | 33 % | -0,18 | -21,1 | -0,009 % | -0,008 % | à couper |
| balayage, trou, objectif 2 fois le risque | 1 min | Devises | 56805 | 29376 | -0,009 % | +0,002 % | 0,010 % | 35 % | -0,17 | -21,7 | -0,009 % | -0,008 % | à couper |
| trou seul, objectif 2 fois le risque | 1 min | Devises | 72400 | 33541 | -0,010 % | +0,001 % | 0,011 % | 37 % | -0,16 | -25,4 | -0,010 % | -0,009 % | à couper |

Comment les trades se terminent :

| Version | Bougie | Trades | Au stop | À l'objectif | À la durée |
|---|---|---:|---:|---:|---:|
| balayage, trou, objectif au sommet | 1 min | 198669 | 60 % | 18 % | 23 % |
| balayage, trou, objectif 2 fois le risque | 1 min | 253550 | 53 % | 15 % | 32 % |
| trou seul, objectif 2 fois le risque | 1 min | 312030 | 46 % | 12 % | 42 % |
| balayage, trou, objectif au sommet | 5 min | 68339 | 58 % | 18 % | 23 % |
| balayage, trou, objectif 2 fois le risque | 5 min | 80874 | 51 % | 17 % | 31 % |
| trou seul, objectif 2 fois le risque | 5 min | 95126 | 45 % | 14 % | 40 % |
| balayage, trou, objectif au sommet | 15 min | 30042 | 54 % | 18 % | 28 % |
| balayage, trou, objectif 2 fois le risque | 15 min | 35536 | 47 % | 17 % | 36 % |
| trou seul, objectif 2 fois le risque | 15 min | 42213 | 42 % | 15 % | 42 % |

L'or seul (le marché de la vidéo) :

| Version | Bougie | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trou seul, objectif 2 fois le risque | 15 min | 1162 | 1162 | +0,079 % | +0,090 % | 0,010 % | 44 % | +0,08 | +3,4 | +0,054 % | +0,106 % | tient sur les deux périodes |
| balayage, trou, objectif 2 fois le risque | 15 min | 1085 | 1085 | +0,056 % | +0,066 % | 0,010 % | 42 % | +0,10 | +2,6 | +0,032 % | +0,081 % | tient sur les deux périodes |
| balayage, trou, objectif 2 fois le risque | 5 min | 3125 | 3119 | +0,020 % | +0,030 % | 0,010 % | 38 % | -0,01 | +2,6 | +0,011 % | +0,028 % | tient sur les deux périodes |
| trou seul, objectif 2 fois le risque | 5 min | 3328 | 3317 | +0,018 % | +0,028 % | 0,010 % | 41 % | -0,00 | +2,2 | +0,011 % | +0,026 % | tient sur les deux périodes |
| balayage, trou, objectif au sommet | 15 min | 988 | 988 | +0,039 % | +0,049 % | 0,010 % | 38 % | +0,08 | +1,8 | +0,017 % | +0,061 % | rien de net |
| balayage, trou, objectif au sommet | 5 min | 2909 | 2907 | +0,013 % | +0,023 % | 0,010 % | 36 % | -0,03 | +1,7 | +0,000 % | +0,025 % | rien de net |
| trou seul, objectif 2 fois le risque | 1 min | 14891 | 14154 | -0,000 % | +0,010 % | 0,010 % | 40 % | -0,05 | +0,7 | -0,001 % | +0,000 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 1 min | 13583 | 12996 | -0,003 % | +0,007 % | 0,010 % | 37 % | -0,07 | -0,9 | -0,002 % | -0,004 % | rien de net |
| balayage, trou, objectif au sommet | 1 min | 12510 | 12134 | -0,005 % | +0,005 % | 0,010 % | 34 % | -0,08 | -2,4 | -0,003 % | -0,007 % | à couper |
