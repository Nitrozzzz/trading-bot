# La méthode de la vidéo « Day Trader Skill », mise en règle et mesurée

Vidéo @paul.automatise envoyée par Ben le 12 décembre 2026 : un pack gratuit de 11 skills pour Claude (github.com/Jakeschincariol/day-trader-skill) qui repère une cassure de la plage d'ouverture sur une action, pose le stop et l'objectif, et calcule la taille. Ce fichier est écrit par `python -m fast.orb`. Aucun ordre n'est passé.

## La règle

1. La plage d'ouverture : le plus haut et le plus bas des 15 premières minutes de la séance.
2. L'entrée : la première bougie de 5 minutes qui clôture au-dessus de la plage. Achat à cette clôture.
3. Le stop au milieu de la plage. L'objectif à une fois le risque au-dessus de l'entrée : on vise autant qu'on risque.
4. Tout est fermé 5 minutes avant la fin de la séance. Un seul trade par séance et par sens.

Le pack n'achète que la hausse. La vente (première clôture sous la plage) est le miroir, mesurée à part. Une deuxième version garde la position jusqu'à la fin de séance, sans objectif, pour voir ce que l'objectif apporte.

Séances : New York de 9 h 30 à 16 h pour les actions et les indices américains ; 9 h à 17 h 30 pour l'Allemagne 40, la France 40 et l'Europe 50 ; 8 h à 16 h 30 pour le UK 100 ; Tokyo et Hong Kong pour leurs indices. Les marchés cotés jour et nuit (devises, matières premières, crypto) sont joués sur trois séances, comme dans le tour des marchés : Asie, Londres, New York.

Réglages, fixés avant tout résultat d'après la vidéo et jamais retouchés. Un seul ajout, repris de l'explorateur : un signal est écarté si le stop est à moins de 3 fois l'écart achat-vente (3038 signaux écartés sur les cours à la minute, 5479 sur les bougies de 30 minutes).

Prix : achat au prix vendeur, vente au prix acheteur, donc l'écart est payé. Stop et objectif dans la même bougie : le stop passe d'abord. Le stop est supposé servi à son prix, sauf si la bougie ouvre au-delà. La prime du stop garanti de Capital.com n'est pas comptée.

Lecture : le t porte sur le résultat de chaque jour (somme des trades du jour, à mise égale), parce que les marchés cassent leur plage ensemble. À 2 ou plus une ligne est « à confirmer », et elle ne « tient » que si ses deux périodes sont positives. Avec autant de lignes, une sur vingt environ passe la barre par hasard. « Gain en risques » : gain moyen divisé par la distance au stop.

## Contrôle : la règle retrouve-t-elle le trade de la vidéo ?

Tesla, lundi 19 octobre 2026, heure de New York. La vidéo ne dit pas comment le trade a fini.

| | Vidéo | Nos cours de Capital.com |
|---|---:|---:|
| Bas de la plage | 354,47 | 354,52 |
| Haut de la plage | 362,18 | 362,15 |
| Clôture qui déclenche | 364,18 à 10 h 15 | 364,21 à 10 h 15 |
| Stop | 358,32 | 358,33 |
| Objectif | 370,04 | 370,08 |
| Issue | non dite | fin de séance à 15 h 55, sortie à 367,05 |
| Résultat net | non dit | +0,72 % (+0,45 fois le risque) |

## La règle exacte, cours à la minute du rejeu

43 marchés, du 13/09/2026 au 12/12/2026 : 10812 trades. Périodes : première et deuxième moitié.

Les actions, ce que vise le pack :

| Version | Sens | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardé jusqu'à la fin de séance | vente | 410 | 64 | +0,084 % | +0,245 % | 0,160 % | 41 % | +0,06 | +0,5 | -0,042 % | +0,198 % | rien de net |
| objectif à une fois le risque | vente | 410 | 64 | -0,056 % | +0,105 % | 0,160 % | 47 % | -0,06 | -0,5 | -0,159 % | +0,037 % | rien de net |
| gardé jusqu'à la fin de séance | achat | 382 | 62 | -0,251 % | -0,094 % | 0,157 % | 36 % | -0,25 | -2,4 | -0,092 % | -0,422 % | à couper |
| objectif à une fois le risque | achat | 382 | 62 | -0,235 % | -0,078 % | 0,157 % | 43 % | -0,21 | -3,0 | -0,157 % | -0,318 % | à couper |

Action par action, la règle de la vidéo (achat, objectif à une fois le risque) :

| Marché | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NFLX | 16 | 16 | +0,042 % | +0,318 % | 0,275 % | 56 % | +0,14 | +0,2 | -0,385 % | +0,299 % | trop tôt |
| TSLA | 38 | 38 | -0,105 % | -0,001 % | 0,104 % | 45 % | -0,14 | -0,6 | -0,203 % | +0,004 % | rien de net |
| AMD | 40 | 40 | -0,162 % | -0,053 % | 0,109 % | 48 % | -0,08 | -0,7 | +0,073 % | -0,449 % | rien de net |
| MSTR | 34 | 34 | -0,214 % | +0,048 % | 0,262 % | 47 % | -0,15 | -0,7 | -0,201 % | -0,226 % | rien de net |
| PLTR | 34 | 34 | -0,181 % | +0,027 % | 0,208 % | 50 % | -0,15 | -0,8 | +0,244 % | -0,559 % | rien de net |
| META | 30 | 30 | -0,222 % | -0,120 % | 0,101 % | 47 % | -0,16 | -1,1 | -0,193 % | -0,251 % | rien de net |
| MSFT | 33 | 33 | -0,119 % | -0,040 % | 0,079 % | 48 % | -0,10 | -1,2 | +0,018 % | -0,264 % | rien de net |
| COIN | 33 | 33 | -0,471 % | -0,159 % | 0,312 % | 33 % | -0,34 | -1,6 | -0,401 % | -0,537 % | rien de net |
| NVDA | 31 | 31 | -0,289 % | -0,135 % | 0,154 % | 39 % | -0,28 | -1,8 | -0,231 % | -0,395 % | rien de net |
| AAPL | 27 | 27 | -0,216 % | -0,117 % | 0,099 % | 48 % | -0,22 | -2,0 | -0,019 % | -0,463 % | trop tôt |
| GOOGL | 32 | 32 | -0,293 % | -0,188 % | 0,105 % | 28 % | -0,42 | -2,4 | -0,403 % | -0,151 % | à couper |
| AMZN | 34 | 34 | -0,476 % | -0,344 % | 0,133 % | 29 % | -0,50 | -3,5 | -0,358 % | -0,582 % | à couper |

Par classe d'actifs :

| Version | Sens | Classe | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardé jusqu'à la fin de séance | vente | Indices | 440 | 65 | +0,075 % | +0,087 % | 0,012 % | 32 % | +0,11 | +1,2 | -0,050 % | +0,200 % | rien de net |
| gardé jusqu'à la fin de séance | vente | Actions | 410 | 64 | +0,084 % | +0,245 % | 0,160 % | 41 % | +0,06 | +0,5 | -0,042 % | +0,198 % | rien de net |
| objectif à une fois le risque | vente | Indices | 440 | 65 | +0,004 % | +0,016 % | 0,012 % | 49 % | -0,03 | +0,2 | -0,019 % | +0,026 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Indices | 440 | 65 | -0,013 % | -0,001 % | 0,012 % | 32 % | -0,03 | -0,4 | -0,011 % | -0,014 % | rien de net |
| objectif à une fois le risque | achat | Indices | 440 | 65 | -0,008 % | +0,004 % | 0,012 % | 51 % | -0,01 | -0,4 | +0,007 % | -0,023 % | rien de net |
| objectif à une fois le risque | vente | Actions | 410 | 64 | -0,056 % | +0,105 % | 0,160 % | 47 % | -0,06 | -0,5 | -0,159 % | +0,037 % | rien de net |
| gardé jusqu'à la fin de séance | vente | Matières premières | 708 | 65 | -0,027 % | +0,019 % | 0,047 % | 25 % | -0,08 | -0,8 | -0,067 % | +0,012 % | rien de net |
| gardé jusqu'à la fin de séance | vente | Devises | 930 | 65 | -0,006 % | +0,005 % | 0,011 % | 26 % | -0,11 | -0,9 | -0,012 % | +0,000 % | rien de net |
| gardé jusqu'à la fin de séance | vente | Crypto | 241 | 76 | -0,110 % | -0,015 % | 0,094 % | 24 % | -0,16 | -1,1 | -0,072 % | -0,136 % | rien de net |
| objectif à une fois le risque | vente | Matières premières | 708 | 65 | -0,022 % | +0,025 % | 0,047 % | 51 % | -0,06 | -1,3 | -0,045 % | +0,001 % | rien de net |
| objectif à une fois le risque | achat | Crypto | 231 | 75 | -0,077 % | +0,014 % | 0,091 % | 45 % | -0,18 | -1,3 | -0,014 % | -0,130 % | rien de net |
| objectif à une fois le risque | vente | Devises | 930 | 65 | -0,005 % | +0,006 % | 0,011 % | 49 % | -0,10 | -1,5 | -0,006 % | -0,004 % | rien de net |
| objectif à une fois le risque | vente | Crypto | 241 | 76 | -0,080 % | +0,015 % | 0,094 % | 46 % | -0,17 | -1,5 | -0,043 % | -0,106 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Crypto | 231 | 75 | -0,166 % | -0,075 % | 0,091 % | 23 % | -0,27 | -1,9 | +0,060 % | -0,357 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Actions | 382 | 62 | -0,251 % | -0,094 % | 0,157 % | 36 % | -0,25 | -2,4 | -0,092 % | -0,422 % | à couper |
| gardé jusqu'à la fin de séance | achat | Matières premières | 668 | 65 | -0,076 % | -0,029 % | 0,047 % | 21 % | -0,29 | -2,5 | -0,061 % | -0,093 % | à couper |
| objectif à une fois le risque | achat | Actions | 382 | 62 | -0,235 % | -0,078 % | 0,157 % | 43 % | -0,21 | -3,0 | -0,157 % | -0,318 % | à couper |
| gardé jusqu'à la fin de séance | achat | Devises | 956 | 65 | -0,013 % | -0,002 % | 0,011 % | 27 % | -0,24 | -3,0 | -0,008 % | -0,018 % | à couper |
| objectif à une fois le risque | achat | Matières premières | 668 | 65 | -0,050 % | -0,003 % | 0,047 % | 47 % | -0,14 | -3,0 | -0,022 % | -0,081 % | à couper |
| objectif à une fois le risque | achat | Devises | 956 | 65 | -0,010 % | +0,001 % | 0,011 % | 46 % | -0,17 | -3,4 | -0,007 % | -0,012 % | à couper |

Comment les trades se terminent :

| Version | Sens | Trades | Au stop | À l'objectif | À la fin de séance |
|---|---|---:|---:|---:|---:|
| objectif à une fois le risque | achat | 2677 | 49 % | 43 % | 8 % |
| gardé jusqu'à la fin de séance | achat | 2677 | 66 % | 0 % | 34 % |
| objectif à une fois le risque | vente | 2729 | 47 % | 47 % | 7 % |
| gardé jusqu'à la fin de séance | vente | 2729 | 64 % | 0 % | 36 % |

## Version approchée en bougies de 30 minutes, depuis 2024

Les cours à la minute ne remontent qu'à trois mois. Sur les bougies de 30 minutes du dépôt, la même idée en plus gros : plage de la première bougie de 30 minutes, entrée à la première clôture de 30 minutes au-dessus, même stop au milieu de la plage, même objectif, fermeture à la fin de la dernière bougie de la séance. Ce n'est pas la règle de la vidéo, c'est sa cousine sur trois ans.

25 marchés, du 02/01/2024 au 10/12/2026 : 69422 trades. Périodes : 2024-2025 puis 2026. Stop et objectif dans la même bougie (compté comme un stop) : 1,0 % des trades avec objectif.

Les actions, ce que vise le pack :

| Version | Sens | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardé jusqu'à la fin de séance | vente | 2570 | 642 | -0,075 % | +0,080 % | 0,155 % | 43 % | -0,04 | -1,1 | -0,033 % | -0,164 % | rien de net |
| gardé jusqu'à la fin de séance | achat | 2562 | 651 | -0,078 % | +0,070 % | 0,148 % | 43 % | -0,08 | -1,3 | -0,058 % | -0,122 % | rien de net |
| objectif à une fois le risque | achat | 2562 | 651 | -0,080 % | +0,069 % | 0,148 % | 47 % | -0,07 | -1,8 | -0,074 % | -0,092 % | rien de net |
| objectif à une fois le risque | vente | 2570 | 642 | -0,097 % | +0,058 % | 0,155 % | 48 % | -0,04 | -1,9 | -0,072 % | -0,149 % | rien de net |

Action par action, la règle de la vidéo (achat, objectif à une fois le risque) :

| Marché | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| TSLA | 315 | 315 | +0,068 % | +0,123 % | 0,056 % | 52 % | +0,02 | +0,9 | +0,155 % | -0,107 % | rien de net |
| SHOP | 308 | 308 | +0,022 % | +0,193 % | 0,171 % | 46 % | -0,04 | +0,3 | -0,031 % | +0,145 % | rien de net |
| COIN | 330 | 330 | -0,031 % | +0,111 % | 0,142 % | 48 % | -0,06 | -0,3 | -0,048 % | +0,011 % | rien de net |
| PLTR | 296 | 296 | -0,044 % | +0,131 % | 0,176 % | 49 % | -0,06 | -0,5 | +0,029 % | -0,183 % | rien de net |
| AMD | 321 | 321 | -0,073 % | +0,009 % | 0,082 % | 47 % | -0,07 | -1,1 | -0,175 % | +0,145 % | rien de net |
| MSTR | 350 | 350 | -0,157 % | +0,038 % | 0,195 % | 48 % | -0,10 | -1,3 | -0,181 % | -0,105 % | rien de net |
| SMCI | 293 | 293 | -0,279 % | +0,031 % | 0,309 % | 42 % | -0,13 | -2,1 | -0,166 % | -0,530 % | à couper |
| NVDA | 349 | 349 | -0,139 % | -0,066 % | 0,072 % | 46 % | -0,11 | -2,4 | -0,142 % | -0,131 % | à couper |

Par classe d'actifs :

| Version | Sens | Classe | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardé jusqu'à la fin de séance | vente | Indices | 3340 | 720 | -0,000 % | +0,013 % | 0,013 % | 36 % | -0,03 | -0,0 | +0,002 % | -0,005 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Indices | 3645 | 728 | -0,001 % | +0,013 % | 0,013 % | 40 % | -0,00 | -0,0 | +0,004 % | -0,010 % | rien de net |
| objectif à une fois le risque | achat | Indices | 3645 | 728 | -0,001 % | +0,012 % | 0,013 % | 50 % | -0,03 | -0,1 | +0,010 % | -0,026 % | rien de net |
| gardé jusqu'à la fin de séance | vente | Crypto | 2748 | 890 | -0,016 % | +0,067 % | 0,083 % | 35 % | -0,08 | -0,6 | -0,006 % | -0,035 % | rien de net |
| objectif à une fois le risque | vente | Indices | 3340 | 720 | -0,010 % | +0,003 % | 0,013 % | 47 % | -0,05 | -1,0 | -0,010 % | -0,010 % | rien de net |
| gardé jusqu'à la fin de séance | vente | Actions | 2570 | 642 | -0,075 % | +0,080 % | 0,155 % | 43 % | -0,04 | -1,1 | -0,033 % | -0,164 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Crypto | 2736 | 896 | -0,030 % | +0,054 % | 0,083 % | 34 % | -0,08 | -1,2 | -0,010 % | -0,069 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Actions | 2562 | 651 | -0,078 % | +0,070 % | 0,148 % | 43 % | -0,08 | -1,3 | -0,058 % | -0,122 % | rien de net |
| objectif à une fois le risque | achat | Actions | 2562 | 651 | -0,080 % | +0,069 % | 0,148 % | 47 % | -0,07 | -1,8 | -0,074 % | -0,092 % | rien de net |
| objectif à une fois le risque | vente | Actions | 2570 | 642 | -0,097 % | +0,058 % | 0,155 % | 48 % | -0,04 | -1,9 | -0,072 % | -0,149 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Devises | 4329 | 763 | -0,007 % | +0,001 % | 0,008 % | 33 % | -0,08 | -2,5 | -0,005 % | -0,009 % | à couper |
| objectif à une fois le risque | vente | Crypto | 2748 | 890 | -0,046 % | +0,037 % | 0,083 % | 46 % | -0,13 | -2,5 | -0,054 % | -0,030 % | à couper |
| gardé jusqu'à la fin de séance | vente | Devises | 4101 | 764 | -0,008 % | -0,001 % | 0,008 % | 32 % | -0,11 | -2,9 | -0,010 % | -0,004 % | à couper |
| gardé jusqu'à la fin de séance | achat | Matières premières | 4466 | 760 | -0,050 % | +0,011 % | 0,061 % | 34 % | -0,11 | -3,8 | -0,043 % | -0,063 % | à couper |
| objectif à une fois le risque | achat | Crypto | 2736 | 896 | -0,064 % | +0,020 % | 0,083 % | 45 % | -0,14 | -3,9 | -0,067 % | -0,057 % | à couper |
| objectif à une fois le risque | achat | Devises | 4329 | 763 | -0,007 % | +0,001 % | 0,008 % | 46 % | -0,11 | -4,0 | -0,006 % | -0,010 % | à couper |
| gardé jusqu'à la fin de séance | vente | Matières premières | 4214 | 756 | -0,065 % | -0,002 % | 0,063 % | 33 % | -0,16 | -4,1 | -0,078 % | -0,042 % | à couper |
| objectif à une fois le risque | vente | Devises | 4101 | 764 | -0,008 % | -0,001 % | 0,008 % | 46 % | -0,11 | -4,2 | -0,008 % | -0,009 % | à couper |
| objectif à une fois le risque | achat | Matières premières | 4466 | 760 | -0,056 % | +0,005 % | 0,061 % | 45 % | -0,14 | -6,1 | -0,043 % | -0,082 % | à couper |
| objectif à une fois le risque | vente | Matières premières | 4214 | 756 | -0,070 % | -0,007 % | 0,063 % | 43 % | -0,16 | -6,3 | -0,080 % | -0,051 % | à couper |

Comment les trades se terminent :

| Version | Sens | Trades | Au stop | À l'objectif | À la fin de séance |
|---|---|---:|---:|---:|---:|
| objectif à une fois le risque | vente | 16973 | 42 % | 38 % | 20 % |
| gardé jusqu'à la fin de séance | vente | 16973 | 50 % | 0 % | 50 % |
| objectif à une fois le risque | achat | 17738 | 41 % | 37 % | 22 % |
| gardé jusqu'à la fin de séance | achat | 17738 | 49 % | 0 % | 51 % |

## Limites

- Les cours à la minute couvrent trois mois : c'est court pour une règle qui trade une fois par jour et par marché.
- Le pack scanne des milliers d'actions et ajoute d'autres figures (drapeaux, rebonds) et les actualités : seule la cassure de la plage d'ouverture est mesurée ici, sur les marchés que nous suivons.
- Seul l'écart achat-vente est compté. Un stop servi plus loin que son prix dans un marché rapide coûterait davantage.
