# Banc d'essai sur l'historique : les explorateurs, angle par angle

Chaque explorateur regarde le marché sous un angle et essaie toutes ses variantes d'un coup sur l'historique : « Réaction » (les idées de l'explorateur en direct), « Patience » (mouvements plus rares, tenus plus longtemps), « Horloge » (l'heure de la journée), « Liens » (un marché qui en entraîne un autre, deux marchés liés qui s'écartent), « Jours » (bougies journalières, tenues plusieurs jours).

Tout est compté comme en direct : entrée et sortie au prix coté (écart achat-vente payé), financement des nuits, une position par variante et par marché à la fois. « Brut » est le résultat moyen avant ces coûts, sur toute la période.

Avec des milliers de variantes, certaines gagnent par hasard. Une variante est donc retenue sur la première partie de la période (au moins 30 jours de trades, net positif, t d'au moins 3), puis doit gagner encore sur la seconde, que la sélection n'a pas vue (au moins 15 jours, t d'au moins 2). Les trades d'un même jour montent et descendent ensemble : l'incertitude du t est comptée par jour, pas par trade (par semaine ou plus quand ils durent un jour ou plus). Une variante confirmée n'est pas une règle prouvée : c'est une candidate pour l'explorateur en direct, où elle est jugée de nouveau sur des trades qu'aucun de ces calculs n'a vus.

## Cours à la minute

43 marchés (AAPL, AMD, AMZN, AUDUSD, BTCUSD, COIN, COPPER, DE40, ETHUSD, EU50, EURGBP, EURJPY, EURUSD, FR40, GBPJPY, GBPUSD, GOLD, GOOGL, HK50, J225, META, MSFT, MSTR, NATURALGAS, NFLX, NVDA, NZDUSD, OIL_BRENT, OIL_CRUDE, PLATINUM, PLTR, RTY, SILVER, SOLUSD, TSLA, UK100, US100, US30, US500, USDCAD, USDCHF, USDJPY, XRPUSD), bougies de 1 min. Sélection du 12/12/2024 au 13/04/2026, contrôle du 13/04/2026 au 13/12/2026.

6478 variantes mesurées, 4722 avec assez de jours pour être jugées. Retenues sur la sélection (t d'au moins 3) : 0, quand le hasard seul en donnerait environ 6,4. Confirmées sur le contrôle (t d'au moins 2) : 0, pour 0,0 attendue par hasard.

| Explorateur | Variantes jugées | Retenues | Confirmées | Meilleure sur la sélection | Net sélection | Net contrôle |
|---|---:|---:|---:|---|---:|---:|
| Réaction | 108 | 0 | 0 | mouvement 1 h x4 tenu 2 h, contre, devises | +0,002 % | -0,044 % |
| Patience | 608 | 0 | 0 | mouvement 1 h x6 tenu 30 min, suivre, indices | +0,145 % | -0,102 % |
| Horloge | 3136 | 0 | 0 | mouvement 4 h x4 tenu 30 min matin, suivre, indices | +0,301 % | -0,113 % |
| Liens | 870 | 0 | 0 | meneur DE40 15 min x5 tenu 1 h, contre, toutes classes | +0,062 % | -0,044 % |

Aucune variante ne passe la sélection.

### Les dix suivantes, sous la barre de sélection

| Explorateur | Variante | Sens | Classe | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Verdict |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Horloge | mouvement 4 h x4 tenu 30 min matin | suivre | indices | 92 | +0,243 % | 0,018 % | +0,301 % | +1,9 | -0,113 % | -2,1 | non retenue |
| Liens | meneur DE40 15 min x5 tenu 1 h | contre | toutes classes | 170 | +0,039 % | 0,017 % | +0,062 % | +1,9 | -0,044 % | -1,5 | non retenue |
| Horloge | mouvement 1 h x4 tenu 8 h matin | suivre | actions | 181 | +0,272 % | 0,145 % | +0,527 % | +1,9 | -0,536 % | -2,0 | non retenue |
| Horloge | mouvement 1 h x4 tenu 8 h nuit | contre | devises | 313 | +0,060 % | 0,018 % | +0,066 % | +1,8 | -0,005 % | -0,1 | non retenue |
| Horloge | mouvement 15 min x6 tenu 8 h nuit | contre | indices | 430 | +0,122 % | 0,022 % | +0,108 % | +1,7 | +0,080 % | +1,2 | non retenue |
| Liens | meneur DE40 5 min x5 tenu 4 h | contre | toutes classes | 453 | +0,065 % | 0,019 % | +0,063 % | +1,7 | +0,006 % | +0,1 | non retenue |
| Horloge | mouvement 15 min x8 tenu 4 h matin | suivre | devises | 84 | +0,213 % | 0,018 % | +0,115 % | +1,7 | +0,347 % | +1,3 | non retenue |
| Liens | meneur DE40 15 min x5 tenu 15 min | contre | toutes classes | 175 | +0,028 % | 0,019 % | +0,025 % | +1,7 | -0,016 % | -0,7 | non retenue |
| Horloge | mouvement 4 h x4 tenu 8 h apres-midi | suivre | crypto | 95 | +1,066 % | 0,252 % | +1,416 % | +1,7 | -0,273 % | -0,4 | non retenue |
| Horloge | mouvement 15 min x8 tenu 30 min matin | suivre | actions | 69 | +0,400 % | 0,209 % | +0,527 % | +1,6 | -0,440 % | -2,7 | non retenue |

## Bougies de 30 minutes

25 marchés (AMD, BTCUSD, COIN, DE40, ETHUSD, EU50, EURUSD, FR40, GBPUSD, GOLD, MSTR, NATURALGAS, NVDA, OIL_CRUDE, PLTR, RTY, SHOP, SILVER, SMCI, TSLA, UK100, US100, US30, US500, USDJPY), bougies de 30 min. Sélection du 01/01/2024 au 01/01/2026, contrôle du 01/01/2026 au 10/12/2026.

7298 variantes mesurées, 4290 avec assez de jours pour être jugées. Retenues sur la sélection (t d'au moins 3) : 5, quand le hasard seul en donnerait environ 5,8. Confirmées sur le contrôle (t d'au moins 2) : 0, pour 0,1 attendue par hasard.

| Explorateur | Variantes jugées | Retenues | Confirmées | Meilleure sur la sélection | Net sélection | Net contrôle |
|---|---:|---:|---:|---|---:|---:|
| Réaction | 48 | 0 | 0 | mouvement 1 h x4 tenu 2 h, suivre, actions | +0,371 % | -0,315 % |
| Patience | 836 | 0 | 0 | mouvement 1 h x4 tenu 4 h, suivre, toutes classes | +0,173 % | -0,094 % |
| Horloge | 3168 | 5 | 0 | mouvement 30 min x3 tenu 8 h soir, suivre, actions | +1,675 % | -1,253 % |
| Liens | 238 | 0 | 0 | meneur GOLD 1 h x3 tenu 4 h, contre, toutes classes | +0,434 % | +0,969 % |

### Variantes retenues sur la sélection, et ce qu'elles ont fait ensuite

| Explorateur | Variante | Sens | Classe | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Verdict |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Horloge | mouvement 30 min x3 tenu 8 h soir | suivre | actions | 214 | +0,867 % | 0,177 % | +1,675 % | +3,5 | -1,253 % | -2,0 | pas confirmée |
| Horloge | mouvement 1 h x4 tenu 4 h soir | suivre | toutes classes | 435 | +0,379 % | 0,081 % | +0,555 % | +3,4 | -0,316 % | -1,0 | pas confirmée |
| Horloge | mouvement 1 h x4 tenu 8 h apres-midi | suivre | crypto | 202 | +0,701 % | 0,093 % | +0,889 % | +3,3 | +0,084 % | +0,2 | pas confirmée |
| Horloge | mouvement 1 h x4 tenu 4 h soir | suivre | actions | 82 | +1,347 % | 0,170 % | +1,655 % | +3,1 | -0,340 % | -0,2 | pas confirmée |
| Horloge | mouvement 1 h x4 tenu 8 h soir | suivre | actions | 82 | +1,370 % | 0,176 % | +1,749 % | +3,0 | -0,576 % | -0,3 | pas confirmée |

### Les dix suivantes, sous la barre de sélection

| Explorateur | Variante | Sens | Classe | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Verdict |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Patience | mouvement 1 h x4 tenu 4 h | suivre | toutes classes | 2096 | +0,159 % | 0,073 % | +0,173 % | +3,0 | -0,094 % | -1,1 | non retenue |
| Horloge | mouvement 30 min x3 tenu 4 h soir | suivre | actions | 214 | +0,727 % | 0,172 % | +1,299 % | +2,9 | -0,911 % | -1,5 | non retenue |
| Horloge | mouvement 1 h x4 tenu 8 h soir | suivre | toutes classes | 435 | +0,373 % | 0,081 % | +0,529 % | +2,8 | -0,306 % | -0,9 | non retenue |
| Horloge | mouvement 1 h x4 tenu 4 h apres-midi | suivre | crypto | 202 | +0,534 % | 0,093 % | +0,644 % | +2,8 | +0,114 % | +0,4 | non retenue |
| Horloge | mouvement 30 min x3 tenu 8 h soir | suivre | toutes classes | 1253 | +0,225 % | 0,083 % | +0,354 % | +2,8 | -0,335 % | -1,8 | non retenue |
| Patience | mouvement 1 h x4 tenu 8 h | suivre | toutes classes | 2013 | +0,197 % | 0,076 % | +0,233 % | +2,8 | -0,135 % | -0,9 | non retenue |
| Liens | meneur GOLD 1 h x3 tenu 4 h | contre | toutes classes | 67 | +0,633 % | 0,087 % | +0,434 % | +2,7 | +0,969 % | +1,5 | non retenue |
| Horloge | mouvement 30 min x3 tenu 4 h soir | suivre | toutes classes | 1253 | +0,170 % | 0,082 % | +0,272 % | +2,5 | -0,308 % | -1,9 | non retenue |
| Patience | mouvement 1 h x4 tenu 4 h | suivre | crypto | 537 | +0,294 % | 0,104 % | +0,324 % | +2,4 | -0,070 % | -0,4 | non retenue |
| Liens | meneur EURUSD 1 h x3 tenu 1 j | contre | toutes classes | 51 | +0,158 % | 0,016 % | +0,173 % | +2,4 | -0,022 % | -0,2 | non retenue |

## Bougies journalières

25 marchés (AMD, BTCUSD, COIN, DE40, ETHUSD, EU50, EURUSD, FR40, GBPUSD, GOLD, MSTR, NATURALGAS, NVDA, OIL_CRUDE, PLTR, RTY, SHOP, SILVER, SMCI, TSLA, UK100, US100, US30, US500, USDJPY), bougies de 1 j. Sélection du 11/12/2014 au 01/01/2023, contrôle du 01/01/2023 au 04/12/2026.

680 variantes mesurées, 382 avec assez de jours pour être jugées. Retenues sur la sélection (t d'au moins 3) : 0, quand le hasard seul en donnerait environ 0,5. Confirmées sur le contrôle (t d'au moins 2) : 0, pour 0,0 attendue par hasard.

| Explorateur | Variantes jugées | Retenues | Confirmées | Meilleure sur la sélection | Net sélection | Net contrôle |
|---|---:|---:|---:|---|---:|---:|
| Liens | 40 | 0 | 0 | paire DE40/EU50 20 j x2 tenu 5 j, contre, toutes classes | +0,164 % | -0,064 % |
| Jours | 342 | 0 | 0 | mouvement 5 j x2 tenu 10 j, suivre, crypto | +6,429 % | +2,813 % |

Aucune variante ne passe la sélection.

### Les dix suivantes, sous la barre de sélection

| Explorateur | Variante | Sens | Classe | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Verdict |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Jours | mouvement 5 j x2 tenu 10 j | suivre | crypto | 85 | +5,250 % | 0,077 % | +6,429 % | +2,4 | +2,813 % | +1,7 | non retenue |
| Liens | paire DE40/EU50 20 j x2 tenu 5 j | contre | toutes classes | 78 | +0,220 % | 0,041 % | +0,164 % | +2,1 | -0,064 % | -0,7 | non retenue |
| Jours | mouvement 1 j x3 tenu 5 j | suivre | matières premières | 141 | +1,317 % | 0,073 % | +1,405 % | +2,0 | +0,552 % | +0,5 | non retenue |
| Jours | mouvement 1 j x2 tenu 5 j | suivre | crypto | 184 | +2,433 % | 0,075 % | +3,009 % | +2,0 | +0,877 % | +0,7 | non retenue |
| Liens | paire DE40/EU50 5 j x2 tenu 5 j | contre | toutes classes | 88 | +0,264 % | 0,040 % | +0,174 % | +2,0 | +0,026 % | +0,2 | non retenue |
| Liens | paire DE40/FR40 20 j x2 tenu 5 j | contre | toutes classes | 68 | +0,261 % | 0,024 % | +0,224 % | +1,9 | -0,055 % | -0,4 | non retenue |
| Jours | mouvement 1 j x3 tenu 5 j | suivre | toutes classes | 772 | +0,923 % | 0,110 % | +0,901 % | +1,6 | +0,401 % | +0,5 | non retenue |
| Jours | mouvement 2 j x3 tenu 2 j | suivre | actions | 182 | +1,152 % | 0,270 % | +1,521 % | +1,6 | +0,040 % | +0,0 | non retenue |
| Jours | mouvement 1 j x3 tenu 10 j | suivre | toutes classes | 703 | +1,308 % | 0,111 % | +1,146 % | +1,6 | +0,820 % | +0,7 | non retenue |
| Jours | mouvement 1 j x3 tenu 2 j | suivre | devises | 102 | +0,207 % | 0,008 % | +0,178 % | +1,6 | +0,136 % | +0,8 | non retenue |
