# Banc d'essai sur l'historique : les explorateurs, angle par angle

Chaque explorateur regarde le marché sous un angle et essaie toutes ses variantes d'un coup sur l'historique : « Réaction » (les idées de l'explorateur en direct), « Patience » (mouvements plus rares, tenus plus longtemps), « Horloge » (l'heure de la journée), « Liens » (un marché qui en entraîne un autre, deux marchés liés qui s'écartent), « Jours » (bougies journalières, tenues plusieurs jours).

Tout est compté comme en direct : entrée et sortie au prix coté (écart achat-vente payé), financement des nuits, une position par variante et par marché à la fois. « Brut » est le résultat moyen avant ces coûts, sur toute la période.

Avec des milliers de variantes, certaines gagnent par hasard. Une variante est donc retenue sur la première partie de la période (au moins 30 jours de trades, net positif, t d'au moins 3), puis doit gagner encore sur la seconde, que la sélection n'a pas vue (au moins 15 jours, t d'au moins 2). Les trades d'un même jour montent et descendent ensemble : l'incertitude du t est comptée par jour, pas par trade (par semaine ou plus quand ils durent un jour ou plus). Une variante confirmée n'est pas une règle prouvée : c'est une candidate pour l'explorateur en direct, où elle est jugée de nouveau sur des trades qu'aucun de ces calculs n'a vus.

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
| Horloge | mouvement 30 min x3 tenu 8 h soir | suivre | actions | 214 | +0,867 % | 0,177 % | +1,675 % | +3,7 | -1,253 % | -2,1 | pas confirmée |
| Horloge | mouvement 1 h x4 tenu 4 h soir | suivre | toutes classes | 435 | +0,379 % | 0,081 % | +0,555 % | +3,4 | -0,316 % | -1,0 | pas confirmée |
| Horloge | mouvement 1 h x4 tenu 4 h soir | suivre | actions | 82 | +1,347 % | 0,170 % | +1,655 % | +3,4 | -0,340 % | -0,2 | pas confirmée |
| Horloge | mouvement 1 h x4 tenu 8 h apres-midi | suivre | crypto | 202 | +0,701 % | 0,093 % | +0,889 % | +3,4 | +0,084 % | +0,2 | pas confirmée |
| Horloge | mouvement 1 h x4 tenu 8 h soir | suivre | actions | 82 | +1,370 % | 0,176 % | +1,749 % | +3,2 | -0,576 % | -0,3 | pas confirmée |

### Les dix suivantes, sous la barre de sélection

| Explorateur | Variante | Sens | Classe | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Verdict |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Patience | mouvement 1 h x4 tenu 4 h | suivre | toutes classes | 2096 | +0,159 % | 0,073 % | +0,173 % | +3,0 | -0,094 % | -1,1 | non retenue |
| Horloge | mouvement 30 min x3 tenu 4 h soir | suivre | actions | 214 | +0,727 % | 0,172 % | +1,299 % | +2,9 | -0,911 % | -1,6 | non retenue |
| Horloge | mouvement 1 h x4 tenu 4 h apres-midi | suivre | crypto | 202 | +0,534 % | 0,093 % | +0,644 % | +2,9 | +0,114 % | +0,4 | non retenue |
| Horloge | mouvement 1 h x4 tenu 8 h soir | suivre | toutes classes | 435 | +0,373 % | 0,081 % | +0,530 % | +2,9 | -0,306 % | -0,9 | non retenue |
| Liens | meneur GOLD 1 h x3 tenu 4 h | contre | toutes classes | 67 | +0,633 % | 0,087 % | +0,434 % | +2,9 | +0,969 % | +1,6 | non retenue |
| Horloge | mouvement 30 min x3 tenu 8 h soir | suivre | toutes classes | 1253 | +0,225 % | 0,083 % | +0,354 % | +2,8 | -0,334 % | -1,8 | non retenue |
| Patience | mouvement 1 h x4 tenu 8 h | suivre | toutes classes | 2014 | +0,197 % | 0,076 % | +0,234 % | +2,8 | -0,134 % | -0,9 | non retenue |
| Liens | meneur EURUSD 1 h x3 tenu 1 j | contre | toutes classes | 51 | +0,158 % | 0,016 % | +0,173 % | +2,6 | -0,022 % | -0,2 | non retenue |
| Liens | paire DE40/FR40 4 h x2 tenu 10 j | contre | toutes classes | 59 | +0,235 % | 0,010 % | +0,287 % | +2,5 | +0,084 % | +0,4 | non retenue |
| Horloge | mouvement 30 min x3 tenu 4 h soir | suivre | toutes classes | 1253 | +0,170 % | 0,082 % | +0,273 % | +2,5 | -0,308 % | -1,9 | non retenue |

## Bougies journalières

25 marchés (AMD, BTCUSD, COIN, DE40, ETHUSD, EU50, EURUSD, FR40, GBPUSD, GOLD, MSTR, NATURALGAS, NVDA, OIL_CRUDE, PLTR, RTY, SHOP, SILVER, SMCI, TSLA, UK100, US100, US30, US500, USDJPY), bougies de 1 j. Sélection du 11/12/2014 au 01/01/2023, contrôle du 01/01/2023 au 07/12/2026.

688 variantes mesurées, 418 avec assez de jours pour être jugées. Retenues sur la sélection (t d'au moins 3) : 3, quand le hasard seul en donnerait environ 0,6. Confirmées sur le contrôle (t d'au moins 2) : 0, pour 0,1 attendue par hasard.

| Explorateur | Variantes jugées | Retenues | Confirmées | Meilleure sur la sélection | Net sélection | Net contrôle |
|---|---:|---:|---:|---|---:|---:|
| Liens | 44 | 2 | 0 | paire DE40/EU50 20 j x2 tenu 5 j, contre, toutes classes | +0,280 % | +0,052 % |
| Jours | 374 | 1 | 0 | mouvement 5 j x2 tenu 10 j, suivre, crypto | +8,483 % | +2,776 % |

### Variantes retenues sur la sélection, et ce qu'elles ont fait ensuite

| Explorateur | Variante | Sens | Classe | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Verdict |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Liens | paire DE40/EU50 20 j x2 tenu 5 j | contre | toutes classes | 78 | +0,220 % | 0,016 % | +0,280 % | +3,7 | +0,052 % | +0,6 | pas confirmée |
| Liens | paire DE40/EU50 5 j x2 tenu 5 j | contre | toutes classes | 88 | +0,264 % | 0,016 % | +0,291 % | +3,3 | +0,142 % | +1,2 | pas confirmée |
| Jours | mouvement 5 j x2 tenu 10 j | suivre | crypto | 115 | +7,081 % | 0,116 % | +8,483 % | +3,3 | +2,776 % | +1,7 | pas confirmée |

### Les dix suivantes, sous la barre de sélection

| Explorateur | Variante | Sens | Classe | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Verdict |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Liens | paire DE40/FR40 5 j x2 tenu 5 j | contre | toutes classes | 98 | +0,194 % | 0,008 % | +0,236 % | +3,0 | +0,059 % | +0,5 | non retenue |
| Liens | paire DE40/FR40 20 j x2 tenu 5 j | contre | toutes classes | 68 | +0,261 % | 0,008 % | +0,330 % | +2,9 | +0,052 % | +0,4 | non retenue |
| Jours | mouvement 20 j x2 tenu 10 j | suivre | crypto | 76 | +8,546 % | 0,116 % | +9,304 % | +2,3 | +4,546 % | +1,9 | non retenue |
| Jours | mouvement 5 j x2 tenu 5 j | suivre | crypto | 125 | +3,577 % | 0,114 % | +4,024 % | +2,2 | +1,614 % | +1,3 | non retenue |
| Jours | mouvement 1 j x3 tenu 5 j | suivre | matières premières | 141 | +1,317 % | 0,077 % | +1,401 % | +2,0 | +0,547 % | +0,5 | non retenue |
| Jours | mouvement 20 j x2 tenu 10 j | suivre | toutes classes | 875 | +1,370 % | 0,108 % | +1,167 % | +2,0 | +0,757 % | +0,9 | non retenue |
| Liens | paire US500/US100 20 j x2 tenu 5 j | contre | toutes classes | 56 | +0,149 % | 0,006 % | +0,216 % | +2,0 | +0,010 % | +0,1 | non retenue |
| Jours | mouvement 1 j x2 tenu 10 j | suivre | crypto | 194 | +4,413 % | 0,114 % | +4,291 % | +1,7 | +2,753 % | +1,6 | non retenue |
| Jours | mouvement 1 j x3 tenu 10 j | suivre | toutes classes | 797 | +1,491 % | 0,124 % | +1,196 % | +1,7 | +1,158 % | +1,0 | non retenue |
| Jours | mouvement 20 j x2 tenu 5 j | suivre | crypto | 109 | +3,828 % | 0,113 % | +3,728 % | +1,7 | +2,649 % | +2,2 | non retenue |
