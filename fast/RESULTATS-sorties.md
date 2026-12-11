# Sorties comparées et limite par groupe, sur les trades du rejeu

Rejeu du 10/09/2026 au 09/12/2026 : 32418 trades, dont 32268 comparables (il faut quatre heures de cours avant l'entrée). Chaque trade est noté au prix coté, écart payé. Ce sont des comparaisons après coup : rien n'est imposé au bot.

## Sorties comparées sur les mêmes entrées

Le « mouvement habituel » est celui du marché sur la durée de l'idée, mesuré sur les quatre heures d'avant l'entrée. Stop fixe : coupe à un mouvement habituel contre la position. Stop suiveur : coupe à un mouvement habituel sous le meilleur niveau atteint. Objectif : encaisse à un mouvement habituel de gain. Les seuils sont regardés à chaque clôture de minute.

Net moyen par trade :

| Idée | Trades | Heure fixe | Stop fixe | Stop suiveur | Objectif | Moitié à l'objectif | Objectif 2, stop 1 | Durée doublée |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cassure | 1429 | -0,012 % | -0,016 % | -0,006 % | -0,012 % | -0,012 % | -0,021 % | -0,014 % |
| elan-15 | 2095 | -0,105 % | -0,104 % | -0,064 % | -0,095 % | -0,100 % | -0,101 % | -0,130 % |
| elan-5 | 3573 | -0,079 % | -0,065 % | -0,063 % | -0,087 % | -0,083 % | -0,072 % | -0,103 % |
| elan-60 | 656 | -0,109 % | -0,128 % | -0,117 % | -0,125 % | -0,117 % | -0,110 % | -0,121 % |
| fausse-cassure | 1429 | -0,079 % | -0,080 % | -0,068 % | -0,076 % | -0,078 % | -0,077 % | -0,077 % |
| meneurs | 8381 | -0,137 % | -0,143 % | -0,145 % | -0,139 % | -0,138 % | -0,149 % | -0,118 % |
| rattrapage | 8381 | -0,157 % | -0,155 % | -0,156 % | -0,152 % | -0,155 % | -0,153 % | -0,177 % |
| retour-15 | 2095 | -0,099 % | -0,110 % | -0,098 % | -0,103 % | -0,101 % | -0,113 % | -0,071 % |
| retour-5 | 3573 | -0,089 % | -0,084 % | -0,084 % | -0,106 % | -0,098 % | -0,092 % | -0,063 % |
| retour-60 | 656 | -0,141 % | -0,128 % | -0,124 % | -0,127 % | -0,134 % | -0,101 % | -0,127 % |
| toutes les idées | 32268 | -0,117 % | -0,117 % | -0,113 % | -0,119 % | -0,118 % | -0,119 % | -0,117 % |

Écart avec la sortie à heure fixe, en t (les trades du même quart d'heure comptent pour un essai). Au-delà de 2 ou en dessous de -2, l'écart ne s'explique plus bien par le hasard ; avec autant de cases, quelques-unes le passent quand même par chance :

| Idée | Stop fixe | Stop suiveur | Objectif | Moitié à l'objectif | Objectif 2, stop 1 | Durée doublée |
|---|---:|---:|---:|---:|---:|---:|
| cassure | +0,3 | +1,1 | +1,2 | +1,2 | +0,6 | +0,8 |
| elan-15 | +1,7 | +2,8 | +1,9 | +1,9 | +2,1 | -0,8 |
| elan-5 | +0,6 | +0,8 | +0,8 | +0,8 | +1,1 | -0,1 |
| elan-60 | -1,1 | -1,5 | -1,1 | -1,1 | -0,9 | -1,3 |
| fausse-cassure | -1,3 | -1,1 | -0,4 | -0,4 | -1,2 | -0,8 |
| meneurs | -0,7 | -0,6 | -0,2 | -0,2 | -1,5 | +1,5 |
| rattrapage | +0,4 | -0,2 | +0,8 | +0,8 | +0,5 | -1,4 |
| retour-15 | -1,9 | -1,9 | -2,0 | -2,0 | -1,9 | +0,9 |
| retour-5 | -1,0 | -1,3 | -0,9 | -0,9 | -1,4 | +0,2 |
| retour-60 | +1,0 | +1,2 | +0,9 | +0,9 | +1,9 | +1,3 |
| toutes les idées | +0,6 | +0,4 | -0,9 | -0,9 | +0,9 | +0,8 |

Toutes idées confondues, la meilleure sortie est « stop suiveur » (-0,113 % par trade, contre -0,117 % à heure fixe). Aucune sortie ne rend le net positif : l'écart payé reste plus gros que ce que la sortie fait gagner.

## Limite par groupe de marchés liés

Un trade est refusé quand son groupe (indices américains, indices européens, dollar, métaux, pétrole, crypto, actions américaines, etc.) a déjà ce nombre de positions nettes dans le même sens. Chaque signal ouvre une idée de suivi et son contraire : les deux carnets sont donc mesurés à part. Les gains par jour additionnent les trades à taille égale.

| Carnet | Limite par groupe | Trades | Net moyen par trade | Gain moyen par jour | Écart type par jour | Pire jour | t |
|---|---|---:|---:|---:|---:|---:|---:|
| idées de suivi | aucune | 16209 | -0,108 % | -27,03 % | 37,90 % | -89,52 % | -5,7 |
| idées de suivi | 3 | 13053 | -0,113 % | -22,78 % | 17,95 % | -52,15 % | -10,2 |
| idées de suivi | 2 | 11365 | -0,114 % | -19,87 % | 14,82 % | -48,06 % | -10,8 |
| idées de suivi | 1 | 8111 | -0,103 % | -12,84 % | 11,48 % | -32,96 % | -9,0 |
| idées de retour | aucune | 16209 | -0,128 % | -31,94 % | 43,04 % | -213,79 % | -6,0 |
| idées de retour | 3 | 13053 | -0,122 % | -24,50 % | 21,10 % | -79,73 % | -9,4 |
| idées de retour | 2 | 11365 | -0,118 % | -20,71 % | 17,33 % | -63,02 % | -9,6 |
| idées de retour | 1 | 8111 | -0,124 % | -15,45 % | 12,72 % | -47,19 % | -9,8 |

Idées de suivi : avec une position nette par groupe, 8111 trades au lieu de 16209, net moyen -0,103 % contre -0,108 %, pire jour -32,96 % contre -89,52 %.

Idées de retour : avec une position nette par groupe, 8111 trades au lieu de 16209, net moyen -0,124 % contre -0,128 %, pire jour -47,19 % contre -213,79 %.
