# La méthode de la vidéo « Day Trader Skill », mise en règle et mesurée

Vidéo @paul.automatise envoyée par Ben le 12 décembre 2026 : un pack gratuit de 11 skills pour Claude (github.com/Jakeschincariol/day-trader-skill) qui repère une cassure de la plage d'ouverture sur une action, pose le stop et l'objectif, et calcule la taille. Ce fichier est écrit par `python -m fast.orb --minute`. Aucun ordre n'est passé.

## La règle

1. La plage d'ouverture : le plus haut et le plus bas des 15 premières minutes de la séance.
2. L'entrée : la première bougie de 5 minutes qui clôture au-dessus de la plage. Achat à cette clôture.
3. Le stop au milieu de la plage. L'objectif à une fois le risque au-dessus de l'entrée : on vise autant qu'on risque.
4. Tout est fermé 5 minutes avant la fin de la séance. Un seul trade par séance et par sens.

Le pack n'achète que la hausse. La vente (première clôture sous la plage) est le miroir, mesurée à part. Une deuxième version garde la position jusqu'à la fin de séance, sans objectif, pour voir ce que l'objectif apporte.

Séances : New York de 9 h 30 à 16 h pour les actions et les indices américains ; 9 h à 17 h 30 pour l'Allemagne 40, la France 40 et l'Europe 50 ; 8 h à 16 h 30 pour le UK 100 ; Tokyo et Hong Kong pour leurs indices. Les marchés cotés jour et nuit (devises, matières premières, crypto) sont joués sur trois séances, comme dans le tour des marchés : Asie, Londres, New York.

Réglages, fixés avant tout résultat d'après la vidéo et jamais retouchés. Un seul ajout, repris de l'explorateur : un signal est écarté si le stop est à moins de 3 fois l'écart achat-vente (24277 signaux écartés sur les cours à la minute, 5479 sur les bougies de 30 minutes).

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

43 marchés, du 12/12/2024 au 12/12/2026 : 85940 trades. Périodes : première et deuxième moitié.

Les actions, ce que vise le pack :

| Version | Sens | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardé jusqu'à la fin de séance | vente | 3452 | 489 | -0,057 % | +0,033 % | 0,089 % | 36 % | -0,06 | -1,1 | -0,072 % | -0,040 % | rien de net |
| gardé jusqu'à la fin de séance | achat | 3449 | 497 | -0,071 % | +0,014 % | 0,085 % | 37 % | -0,11 | -1,8 | -0,046 % | -0,098 % | rien de net |
| objectif à une fois le risque | vente | 3452 | 489 | -0,080 % | +0,009 % | 0,089 % | 47 % | -0,09 | -2,9 | -0,079 % | -0,082 % | à couper |
| objectif à une fois le risque | achat | 3449 | 497 | -0,081 % | +0,004 % | 0,085 % | 47 % | -0,10 | -3,2 | -0,062 % | -0,103 % | à couper |

Action par action, la règle de la vidéo (achat, objectif à une fois le risque) :

| Marché | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| TSLA | 286 | 286 | +0,039 % | +0,094 % | 0,055 % | 53 % | +0,01 | +0,6 | +0,082 % | -0,004 % | rien de net |
| PLTR | 285 | 285 | -0,022 % | +0,095 % | 0,116 % | 49 % | -0,07 | -0,3 | +0,048 % | -0,096 % | rien de net |
| AMD | 298 | 298 | -0,037 % | +0,050 % | 0,088 % | 48 % | -0,07 | -0,5 | -0,021 % | -0,053 % | rien de net |
| AAPL | 286 | 286 | -0,023 % | +0,034 % | 0,057 % | 51 % | -0,04 | -0,6 | -0,027 % | -0,018 % | rien de net |
| MSTR | 308 | 308 | -0,079 % | +0,060 % | 0,138 % | 46 % | -0,11 | -0,9 | +0,034 % | -0,197 % | rien de net |
| NVDA | 290 | 290 | -0,073 % | +0,006 % | 0,079 % | 48 % | -0,07 | -1,4 | -0,038 % | -0,112 % | rien de net |
| MSFT | 291 | 291 | -0,048 % | -0,003 % | 0,045 % | 47 % | -0,07 | -1,4 | -0,042 % | -0,055 % | rien de net |
| NFLX | 251 | 251 | -0,099 % | +0,009 % | 0,108 % | 48 % | -0,08 | -1,9 | -0,070 % | -0,138 % | rien de net |
| META | 281 | 281 | -0,094 % | -0,040 % | 0,054 % | 44 % | -0,18 | -1,9 | -0,078 % | -0,111 % | rien de net |
| AMZN | 287 | 287 | -0,083 % | -0,016 % | 0,067 % | 46 % | -0,12 | -2,0 | -0,082 % | -0,084 % | rien de net |
| GOOGL | 293 | 293 | -0,124 % | -0,066 % | 0,058 % | 45 % | -0,14 | -3,0 | -0,184 % | -0,062 % | à couper |
| COIN | 293 | 293 | -0,331 % | -0,177 % | 0,154 % | 39 % | -0,25 | -3,7 | -0,346 % | -0,312 % | à couper |

Par classe d'actifs :

| Version | Sens | Classe | Trades | Jours | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 1re moitié | 2e moitié | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardé jusqu'à la fin de séance | vente | Indices | 3452 | 515 | +0,017 % | +0,031 % | 0,014 % | 31 % | +0,05 | +1,1 | +0,004 % | +0,030 % | rien de net |
| objectif à une fois le risque | achat | Indices | 3569 | 516 | +0,004 % | +0,018 % | 0,014 % | 51 % | -0,01 | +0,7 | +0,010 % | -0,001 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Indices | 3569 | 516 | +0,006 % | +0,020 % | 0,014 % | 33 % | +0,01 | +0,5 | +0,013 % | -0,001 % | rien de net |
| objectif à une fois le risque | vente | Indices | 3452 | 515 | -0,004 % | +0,010 % | 0,014 % | 50 % | -0,03 | -0,6 | -0,014 % | +0,006 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Crypto | 2184 | 635 | -0,025 % | +0,055 % | 0,080 % | 25 % | -0,12 | -0,6 | +0,005 % | -0,068 % | rien de net |
| gardé jusqu'à la fin de séance | vente | Crypto | 2216 | 640 | -0,030 % | +0,048 % | 0,078 % | 25 % | -0,10 | -0,8 | +0,003 % | -0,078 % | rien de net |
| gardé jusqu'à la fin de séance | vente | Actions | 3452 | 489 | -0,057 % | +0,033 % | 0,089 % | 36 % | -0,06 | -1,1 | -0,072 % | -0,040 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Actions | 3449 | 497 | -0,071 % | +0,014 % | 0,085 % | 37 % | -0,11 | -1,8 | -0,046 % | -0,098 % | rien de net |
| gardé jusqu'à la fin de séance | achat | Matières premières | 4857 | 516 | -0,038 % | +0,013 % | 0,051 % | 25 % | -0,11 | -2,8 | -0,026 % | -0,048 % | à couper |
| objectif à une fois le risque | achat | Crypto | 2184 | 635 | -0,055 % | +0,025 % | 0,080 % | 45 % | -0,17 | -2,8 | -0,071 % | -0,033 % | à couper |
| objectif à une fois le risque | vente | Actions | 3452 | 489 | -0,080 % | +0,009 % | 0,089 % | 47 % | -0,09 | -2,9 | -0,079 % | -0,082 % | à couper |
| objectif à une fois le risque | achat | Actions | 3449 | 497 | -0,081 % | +0,004 % | 0,085 % | 47 % | -0,10 | -3,2 | -0,062 % | -0,103 % | à couper |
| objectif à une fois le risque | vente | Crypto | 2216 | 640 | -0,063 % | +0,015 % | 0,078 % | 46 % | -0,16 | -3,2 | -0,047 % | -0,086 % | à couper |
| gardé jusqu'à la fin de séance | achat | Devises | 7605 | 518 | -0,008 % | +0,004 % | 0,012 % | 26 % | -0,15 | -3,4 | -0,004 % | -0,012 % | à couper |
| gardé jusqu'à la fin de séance | vente | Matières premières | 4746 | 516 | -0,057 % | -0,005 % | 0,053 % | 23 % | -0,17 | -3,8 | -0,065 % | -0,052 % | à couper |
| gardé jusqu'à la fin de séance | vente | Devises | 7440 | 518 | -0,010 % | +0,001 % | 0,012 % | 25 % | -0,18 | -4,0 | -0,008 % | -0,013 % | à couper |
| objectif à une fois le risque | achat | Matières premières | 4857 | 516 | -0,042 % | +0,009 % | 0,051 % | 47 % | -0,14 | -5,7 | -0,034 % | -0,048 % | à couper |
| objectif à une fois le risque | vente | Matières premières | 4746 | 516 | -0,051 % | +0,002 % | 0,053 % | 47 % | -0,14 | -7,1 | -0,054 % | -0,049 % | à couper |
| objectif à une fois le risque | vente | Devises | 7440 | 518 | -0,010 % | +0,002 % | 0,012 % | 45 % | -0,18 | -7,1 | -0,010 % | -0,009 % | à couper |
| objectif à une fois le risque | achat | Devises | 7605 | 518 | -0,010 % | +0,002 % | 0,012 % | 46 % | -0,15 | -8,4 | -0,009 % | -0,011 % | à couper |

Comment les trades se terminent :

| Version | Sens | Trades | Au stop | À l'objectif | À la fin de séance |
|---|---|---:|---:|---:|---:|
| objectif à une fois le risque | achat | 21664 | 49 % | 44 % | 7 % |
| gardé jusqu'à la fin de séance | achat | 21664 | 66 % | 0 % | 34 % |
| objectif à une fois le risque | vente | 21306 | 50 % | 44 % | 6 % |
| gardé jusqu'à la fin de séance | vente | 21306 | 67 % | 0 % | 33 % |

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
