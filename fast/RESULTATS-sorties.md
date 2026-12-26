# Sorties comparées et limite par groupe, sur les trades du rejeu

Rejeu du 12/12/2024 au 11/12/2026 : 289770 trades, dont 287794 comparables (il faut au moins trente minutes de cours dans les quatre heures d'avant l'entrée). Chaque trade est noté au prix coté, écart payé. Ce sont des comparaisons après coup : rien n'est imposé au bot.

## Sorties comparées sur les mêmes entrées

Le « mouvement habituel » est celui du marché sur la durée de l'idée, mesuré sur les quatre heures d'avant l'entrée. Stop fixe : coupe à un mouvement habituel contre la position. Stop suiveur : coupe à un mouvement habituel sous le meilleur niveau atteint. Objectif : encaisse à un mouvement habituel de gain. Les seuils sont regardés à chaque clôture de minute.

Net moyen par trade :

| Idée | Trades | Heure fixe | Stop fixe | Stop suiveur | Objectif | Moitié à l'objectif | Objectif 2, stop 1 | Durée doublée |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cassure | 12504 | -0,028 % | -0,027 % | -0,031 % | -0,040 % | -0,034 % | -0,035 % | -0,019 % |
| contre-btc | 366 | -0,307 % | -0,294 % | -0,319 % | -0,297 % | -0,302 % | -0,291 % | -0,401 % |
| contre-dax | 842 | -0,010 % | -0,016 % | -0,020 % | -0,016 % | -0,013 % | -0,018 % | -0,012 % |
| contre-euro | 728 | -0,011 % | -0,012 % | -0,019 % | -0,012 % | -0,012 % | -0,015 % | -0,013 % |
| contre-or | 630 | -0,247 % | -0,215 % | -0,245 % | -0,268 % | -0,258 % | -0,211 % | -0,256 % |
| contre-us500 | 8585 | -0,078 % | -0,074 % | -0,071 % | -0,073 % | -0,076 % | -0,070 % | -0,073 % |
| ecart-retour | 7 | -0,239 % | -0,217 % | -0,209 % | +0,028 % | -0,105 % | -0,217 % | -0,335 % |
| ecart-suivi | 7 | -0,008 % | -0,280 % | -0,257 % | -0,004 % | -0,006 % | -0,280 % | +0,148 % |
| elan-15 | 15624 | -0,055 % | -0,055 % | -0,057 % | -0,069 % | -0,062 % | -0,057 % | -0,043 % |
| elan-5 | 28122 | -0,049 % | -0,049 % | -0,053 % | -0,055 % | -0,052 % | -0,052 % | -0,053 % |
| elan-60 | 4607 | -0,028 % | -0,014 % | -0,025 % | -0,050 % | -0,039 % | -0,014 % | +0,011 % |
| europe-9h05-achat | 2060 | -0,017 % | -0,016 % | -0,021 % | -0,026 % | -0,022 % | -0,017 % | -0,019 % |
| europe-9h05-vente | 2060 | -0,013 % | -0,005 % | -0,010 % | -0,014 % | -0,014 % | -0,005 % | -0,012 % |
| fausse-cassure | 12504 | -0,060 % | -0,048 % | -0,049 % | -0,062 % | -0,061 % | -0,052 % | -0,068 % |
| lent-elan-240 | 782 | +0,033 % | -0,002 % | -0,054 % | +0,024 % | +0,029 % | -0,020 % | +0,019 % |
| lent-elan-60 | 550 | +0,076 % | +0,119 % | +0,042 % | +0,060 % | +0,068 % | +0,114 % | +0,022 % |
| lent-retour-240 | 782 | -0,187 % | -0,175 % | -0,166 % | -0,151 % | -0,169 % | -0,170 % | -0,177 % |
| lent-retour-60 | 550 | -0,230 % | -0,218 % | -0,209 % | -0,276 % | -0,253 % | -0,216 % | -0,196 % |
| meneurs | 61145 | -0,114 % | -0,116 % | -0,118 % | -0,115 % | -0,114 % | -0,118 % | -0,107 % |
| rare-elan-15 | 1277 | +0,007 % | +0,042 % | +0,013 % | +0,035 % | +0,021 % | +0,050 % | +0,070 % |
| rare-retour-15 | 1277 | -0,170 % | -0,202 % | -0,185 % | -0,209 % | -0,189 % | -0,206 % | -0,231 % |
| rattrapage | 61145 | -0,127 % | -0,125 % | -0,126 % | -0,124 % | -0,126 % | -0,123 % | -0,135 % |
| retour-15 | 15624 | -0,088 % | -0,077 % | -0,077 % | -0,092 % | -0,090 % | -0,082 % | -0,099 % |
| retour-5 | 28122 | -0,074 % | -0,069 % | -0,070 % | -0,076 % | -0,075 % | -0,071 % | -0,068 % |
| retour-60 | 4607 | -0,132 % | -0,111 % | -0,115 % | -0,149 % | -0,140 % | -0,116 % | -0,170 % |
| sillage-btc | 366 | -0,421 % | -0,432 % | -0,396 % | -0,433 % | -0,427 % | -0,434 % | -0,327 % |
| sillage-dax | 842 | -0,021 % | -0,015 % | -0,013 % | -0,015 % | -0,018 % | -0,013 % | -0,020 % |
| sillage-euro | 728 | -0,020 % | -0,020 % | -0,019 % | -0,020 % | -0,020 % | -0,020 % | -0,019 % |
| sillage-or | 630 | -0,242 % | -0,223 % | -0,226 % | -0,274 % | -0,258 % | -0,254 % | -0,239 % |
| sillage-us500 | 8585 | -0,045 % | -0,051 % | -0,054 % | -0,051 % | -0,048 % | -0,052 % | -0,049 % |
| us-15h35-achat | 6068 | -0,032 % | -0,029 % | -0,032 % | -0,039 % | -0,036 % | -0,028 % | -0,038 % |
| us-15h35-vente | 6068 | -0,067 % | -0,061 % | -0,056 % | -0,071 % | -0,069 % | -0,070 % | -0,059 % |
| toutes les idées | 287794 | -0,087 % | -0,085 % | -0,087 % | -0,090 % | -0,089 % | -0,086 % | -0,087 % |

Écart avec la sortie à heure fixe, en t (les trades du même quart d'heure comptent pour un essai). Au-delà de 2 ou en dessous de -2, l'écart ne s'explique plus bien par le hasard ; avec autant de cases, quelques-unes le passent quand même par chance :

| Idée | Stop fixe | Stop suiveur | Objectif | Moitié à l'objectif | Objectif 2, stop 1 | Durée doublée |
|---|---:|---:|---:|---:|---:|---:|
| cassure | +1,4 | +1,0 | -1,4 | -1,4 | +0,2 | +1,0 |
| contre-btc | +1,0 | +0,2 | +0,6 | +0,6 | +1,0 | -0,6 |
| contre-dax | -0,5 | -0,7 | -1,7 | -1,7 | -1,0 | -0,7 |
| contre-euro | +0,3 | -0,5 | +0,2 | +0,2 | -0,3 | -0,1 |
| contre-or | +1,3 | +0,4 | -0,4 | -0,4 | +1,7 | +0,2 |
| contre-us500 | +1,1 | +1,3 | +0,6 | +0,6 | +1,6 | +0,4 |
| ecart-retour | +1,0 | +1,1 | +1,0 | +1,0 | +1,0 | +0,3 |
| ecart-suivi | -1,0 | -1,6 | +1,0 | +1,0 | -1,0 | +0,0 |
| elan-15 | -0,1 | +0,6 | -0,4 | -0,4 | +0,4 | -0,0 |
| elan-5 | -0,3 | -0,1 | +0,4 | +0,4 | +0,0 | -0,9 |
| elan-60 | +0,3 | -0,3 | -2,4 | -2,4 | +0,1 | +1,2 |
| europe-9h05-achat | +0,2 | -0,4 | -1,8 | -1,8 | -0,0 | -0,2 |
| europe-9h05-vente | +1,8 | +0,4 | -0,2 | -0,2 | +1,4 | +0,2 |
| fausse-cassure | +1,2 | +0,3 | -1,6 | -1,6 | +0,0 | -1,0 |
| lent-elan-240 | -1,5 | -3,0 | +0,0 | +0,0 | -2,4 | -0,5 |
| lent-elan-60 | +0,7 | -0,3 | -0,4 | -0,4 | +0,7 | -0,4 |
| lent-retour-240 | +0,1 | +0,2 | +1,6 | +1,6 | +0,1 | +0,3 |
| lent-retour-60 | +0,3 | +0,2 | -0,8 | -0,8 | +0,4 | -0,1 |
| meneurs | -0,3 | -1,1 | -0,8 | -0,8 | -0,7 | +1,3 |
| rare-elan-15 | +1,4 | +1,1 | +0,8 | +0,8 | +1,1 | +1,6 |
| rare-retour-15 | -0,9 | -0,4 | -1,5 | -1,5 | -0,8 | -1,5 |
| rattrapage | +1,1 | +0,6 | +0,4 | +0,4 | +1,4 | -1,3 |
| retour-15 | +0,2 | -0,1 | -0,3 | -0,3 | -0,7 | +0,2 |
| retour-5 | -0,7 | -1,2 | -0,3 | -0,3 | -0,9 | +1,1 |
| retour-60 | +2,3 | +1,9 | -0,5 | -0,5 | +2,2 | -1,1 |
| sillage-btc | -0,7 | +0,2 | -1,0 | -1,0 | -0,2 | +0,6 |
| sillage-dax | +1,6 | +1,1 | +0,5 | +0,5 | +1,4 | +0,6 |
| sillage-euro | -0,2 | -0,3 | -0,5 | -0,5 | -0,5 | +0,1 |
| sillage-or | +0,3 | -0,0 | -1,4 | -1,4 | -1,2 | -0,4 |
| sillage-us500 | -0,7 | -0,9 | -1,2 | -1,2 | -0,4 | -0,4 |
| us-15h35-achat | +0,3 | +0,1 | -0,5 | -0,5 | +0,3 | -0,3 |
| us-15h35-vente | +0,4 | +0,5 | -0,4 | -0,4 | -0,2 | +0,4 |
| toutes les idées | -0,4 | -1,3 | -0,1 | -0,1 | -0,6 | +0,6 |

Toutes idées confondues, la meilleure sortie est « stop fixe » (-0,085 % par trade, contre -0,087 % à heure fixe). Aucune sortie ne rend le net positif : l'écart payé reste plus gros que ce que la sortie fait gagner.

## Limite par groupe de marchés liés

Un trade est refusé quand son groupe (indices américains, indices européens, dollar, métaux, pétrole, crypto, actions américaines, etc.) a déjà ce nombre de positions nettes dans le même sens. Chaque signal ouvre une idée de suivi et son contraire : les deux carnets sont donc mesurés à part. Les gains par jour additionnent les trades à taille égale.

| Carnet | Limite par groupe | Trades | Net moyen par trade | Gain moyen par jour | Écart type par jour | Pire jour | t |
|---|---|---:|---:|---:|---:|---:|---:|
| idées de suivi | aucune | 144885 | -0,073 % | -20,35 % | 48,03 % | -231,12 % | -9,7 |
| idées de suivi | 3 | 106818 | -0,084 % | -17,09 % | 19,42 % | -88,63 % | -20,1 |
| idées de suivi | 2 | 91793 | -0,085 % | -14,88 % | 16,10 % | -81,64 % | -21,1 |
| idées de suivi | 1 | 64903 | -0,082 % | -10,23 % | 11,18 % | -62,25 % | -20,9 |
| idées de retour | aucune | 144885 | -0,102 % | -28,36 % | 51,07 % | -725,92 % | -12,7 |
| idées de retour | 3 | 106818 | -0,095 % | -19,47 % | 20,62 % | -177,95 % | -21,6 |
| idées de retour | 2 | 91793 | -0,094 % | -16,52 % | 16,97 % | -128,04 % | -22,2 |
| idées de retour | 1 | 64903 | -0,096 % | -11,88 % | 11,62 % | -58,68 % | -23,4 |

Idées de suivi : avec une position nette par groupe, 64903 trades au lieu de 144885, net moyen -0,082 % contre -0,073 %, pire jour -62,25 % contre -231,12 %.

Idées de retour : avec une position nette par groupe, 64903 trades au lieu de 144885, net moyen -0,096 % contre -0,102 %, pire jour -58,68 % contre -725,92 %.
