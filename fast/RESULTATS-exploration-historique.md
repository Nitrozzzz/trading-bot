# Exploration : les idées rejouées sur l'historique

Du 10/09/2026 au 09/12/2026, cours à la minute de 43 marchés (AAPL, AMD, AMZN, AUDUSD, BTCUSD, COIN, COPPER, DE40, ETHUSD, EU50, EURGBP, EURJPY, EURUSD, FR40, GBPJPY, GBPUSD, GOLD, GOOGL, HK50, J225, META, MSFT, MSTR, NATURALGAS, NFLX, NVDA, NZDUSD, OIL_BRENT, OIL_CRUDE, PLATINUM, PLTR, RTY, SILVER, SOLUSD, TSLA, UK100, US100, US30, US500, USDCAD, USDCHF, USDJPY, XRPUSD) : 32418 trades.

Même code que l'explorateur en direct : mêmes idées, mêmes seuils, achat au prix vendeur et vente au prix acheteur (écart payé), journée de 8 h à 22 h 10 à Paris, tout fermé le soir. Pas de trade quand l'écart achat-vente dépasse 0,5 %. Ce n'est pas un ordre passé : l'écart entre prix noté et prix servi n'y est pas.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. « À confirmer » : t de 2,0 ou plus. Avec 52 cases, une ou deux passent ce seuil par hasard. Une case n'est crédible que si ses deux moitiés de période sont positives.

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | 1re moitié | 2e moitié | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| rattrapage, devises | 53 | 44 | +0,027 % | +0,042 % | 0,015 % | 62 % | +1,7 | +0,040 % | +0,012 % | rien de net |
| retour-15, matières premières | 240 | 148 | -0,009 % | +0,080 % | 0,090 % | 55 % | +0,4 | -0,035 % | +0,019 % | rien de net |
| cassure, crypto | 78 | 67 | +0,127 % | +0,207 % | 0,079 % | 45 % | +0,3 | -0,048 % | +0,293 % | rien de net |
| elan-60, indices | 108 | 61 | +0,087 % | +0,100 % | 0,012 % | 44 % | +0,3 | -0,001 % | +0,163 % | rien de net |
| meneurs, indices | 1404 | 673 | +0,000 % | +0,019 % | 0,017 % | 47 % | +0,2 | -0,024 % | +0,019 % | rien de net |
| fausse-cassure, devises | 230 | 180 | +0,005 % | +0,016 % | 0,011 % | 52 % | +0,1 | -0,000 % | +0,010 % | rien de net |
| elan-60, crypto | 73 | 43 | +0,116 % | +0,372 % | 0,257 % | 45 % | +0,1 | +0,063 % | +0,161 % | rien de net |
| cassure, matières premières | 283 | 237 | +0,008 % | +0,054 % | 0,046 % | 46 % | +0,1 | +0,065 % | -0,052 % | rien de net |
| retour-15, indices | 533 | 229 | -0,009 % | +0,005 % | 0,013 % | 53 % | +0,1 | -0,020 % | +0,000 % | rien de net |
| cassure, indices | 597 | 422 | +0,012 % | +0,023 % | 0,011 % | 50 % | -0,0 | -0,027 % | +0,048 % | rien de net |
| retour-5, indices | 950 | 332 | -0,023 % | -0,010 % | 0,012 % | 50 % | -0,1 | -0,019 % | -0,026 % | rien de net |
| retour-15, devises | 337 | 144 | +0,005 % | +0,019 % | 0,014 % | 51 % | -0,1 | -0,002 % | +0,013 % | rien de net |
| ecart-suivi, actions | 9 | 8 | -0,224 % | +0,093 % | 0,346 % | 44 % | -0,2 | -0,299 % | -0,075 % | trop tôt |
| retour-60, matières premières | 74 | 49 | -0,024 % | +0,078 % | 0,104 % | 49 % | -0,2 | -0,189 % | +0,151 % | rien de net |
| retour-5, crypto | 288 | 173 | -0,145 % | -0,005 % | 0,140 % | 56 % | -0,4 | +0,016 % | -0,282 % | rien de net |
| retour-60, devises | 98 | 52 | -0,006 % | +0,006 % | 0,013 % | 51 % | -0,4 | -0,051 % | +0,082 % | rien de net |
| elan-60, devises | 98 | 52 | -0,019 % | -0,006 % | 0,013 % | 40 % | -0,5 | +0,026 % | -0,107 % | rien de net |
| retour-60, indices | 108 | 61 | -0,113 % | -0,100 % | 0,012 % | 53 % | -0,6 | -0,022 % | -0,192 % | rien de net |
| retour-60, actions | 303 | 155 | -0,106 % | +0,069 % | 0,186 % | 53 % | -0,7 | -0,018 % | -0,204 % | rien de net |
| retour-5, devises | 661 | 298 | -0,006 % | +0,007 % | 0,013 % | 50 % | -0,9 | -0,008 % | -0,003 % | rien de net |
| retour-15, crypto | 176 | 102 | -0,319 % | -0,112 % | 0,207 % | 44 % | -1,0 | -0,262 % | -0,374 % | rien de net |
| elan-60, matières premières | 74 | 49 | -0,180 % | -0,078 % | 0,104 % | 45 % | -1,0 | -0,003 % | -0,366 % | rien de net |
| cassure, actions | 241 | 167 | -0,124 % | +0,027 % | 0,161 % | 41 % | -1,2 | -0,130 % | -0,117 % | rien de net |
| elan-15, indices | 533 | 229 | -0,018 % | -0,005 % | 0,013 % | 44 % | -1,2 | -0,006 % | -0,029 % | rien de net |
| retour-5, matières premières | 497 | 321 | -0,079 % | -0,009 % | 0,071 % | 48 % | -1,4 | -0,064 % | -0,095 % | rien de net |
| fausse-cassure, indices | 597 | 422 | -0,034 % | -0,023 % | 0,011 % | 47 % | -1,4 | +0,006 % | -0,071 % | rien de net |
| ecart-retour, actions | 9 | 8 | -0,410 % | -0,093 % | 0,346 % | 44 % | -1,5 | -0,287 % | -0,654 % | trop tôt |
| fausse-cassure, crypto | 78 | 67 | -0,286 % | -0,207 % | 0,079 % | 45 % | -1,7 | -0,083 % | -0,480 % | rien de net |
| fausse-cassure, actions | 241 | 167 | -0,178 % | -0,027 % | 0,161 % | 46 % | -1,7 | -0,135 % | -0,224 % | rien de net |
| retour-60, crypto | 73 | 43 | -0,628 % | -0,372 % | 0,257 % | 36 % | -2,0 | -0,640 % | -0,619 % | rien de net |
| elan-5, indices | 950 | 332 | -0,003 % | +0,010 % | 0,012 % | 45 % | -2,0 | -0,005 % | -0,001 % | rien de net |
| retour-15, actions | 809 | 293 | -0,180 % | -0,002 % | 0,188 % | 46 % | -2,0 | -0,049 % | -0,325 % | rien de net |
| fausse-cassure, matières premières | 283 | 237 | -0,100 % | -0,054 % | 0,046 % | 45 % | -2,2 | -0,157 % | -0,041 % | à couper |
| elan-15, crypto | 176 | 102 | -0,095 % | +0,112 % | 0,207 % | 40 % | -2,4 | -0,170 % | -0,021 % | à couper |
| elan-60, actions | 303 | 155 | -0,244 % | -0,069 % | 0,186 % | 39 % | -2,5 | -0,280 % | -0,204 % | à couper |
| cassure, devises | 230 | 180 | -0,027 % | -0,016 % | 0,011 % | 37 % | -2,7 | -0,021 % | -0,032 % | à couper |
| elan-15, matières premières | 240 | 148 | -0,168 % | -0,080 % | 0,090 % | 37 % | -2,7 | -0,152 % | -0,185 % | à couper |
| elan-15, devises | 337 | 144 | -0,033 % | -0,019 % | 0,014 % | 41 % | -2,8 | -0,025 % | -0,040 % | à couper |
| elan-5, crypto | 288 | 173 | -0,135 % | +0,005 % | 0,140 % | 30 % | -3,3 | -0,297 % | +0,003 % | à couper |
| rattrapage, indices | 1404 | 673 | -0,037 % | -0,019 % | 0,017 % | 41 % | -3,4 | -0,017 % | -0,052 % | à couper |
| elan-5, matières premières | 497 | 321 | -0,060 % | +0,009 % | 0,071 % | 41 % | -3,5 | -0,069 % | -0,050 % | à couper |
| elan-5, actions | 1179 | 421 | -0,169 % | +0,006 % | 0,180 % | 39 % | -3,5 | -0,230 % | -0,110 % | à couper |
| meneurs, devises | 53 | 44 | -0,057 % | -0,042 % | 0,015 % | 30 % | -3,9 | -0,060 % | -0,054 % | à couper |
| retour-5, actions | 1179 | 421 | -0,181 % | -0,006 % | 0,180 % | 45 % | -3,9 | -0,068 % | -0,289 % | à couper |
| elan-15, actions | 809 | 293 | -0,175 % | +0,002 % | 0,188 % | 42 % | -3,9 | -0,254 % | -0,088 % | à couper |
| elan-5, devises | 661 | 298 | -0,020 % | -0,007 % | 0,013 % | 38 % | -4,3 | -0,018 % | -0,022 % | à couper |
| meneurs, crypto | 1264 | 576 | -0,217 % | -0,001 % | 0,216 % | 35 % | -5,7 | -0,197 % | -0,234 % | à couper |
| rattrapage, crypto | 1264 | 576 | -0,215 % | +0,001 % | 0,216 % | 34 % | -6,7 | -0,243 % | -0,191 % | à couper |
| meneurs, matières premières | 2815 | 866 | -0,110 % | +0,008 % | 0,118 % | 40 % | -7,8 | -0,103 % | -0,117 % | à couper |
| meneurs, actions | 2909 | 821 | -0,198 % | +0,015 % | 0,211 % | 34 % | -8,2 | -0,190 % | -0,205 % | à couper |
| rattrapage, matières premières | 2815 | 866 | -0,126 % | -0,008 % | 0,118 % | 38 % | -8,4 | -0,100 % | -0,150 % | à couper |
| rattrapage, actions | 2909 | 821 | -0,229 % | -0,015 % | 0,211 % | 36 % | -9,5 | -0,188 % | -0,264 % | à couper |

## Par idée, toutes classes confondues

| Idée | Trades | Essais | Net moyen | Brut moyen | Gagnants | t |
|---|---:|---:|---:|---:|---:|---:|
| ecart-suivi | 9 | 8 | -0,224 % | +0,093 % | 44 % | -0,2 |
| retour-15 | 2095 | 611 | -0,099 % | +0,003 % | 49 % | -0,6 |
| retour-60 | 656 | 284 | -0,141 % | -0,016 % | 50 % | -1,2 |
| ecart-retour | 9 | 8 | -0,410 % | -0,093 % | 44 % | -1,5 |
| fausse-cassure | 1429 | 821 | -0,079 % | -0,034 % | 47 % | -1,9 |
| cassure | 1429 | 821 | -0,012 % | +0,034 % | 45 % | -2,3 |
| elan-60 | 656 | 284 | -0,109 % | +0,016 % | 41 % | -2,8 |
| retour-5 | 3575 | 1005 | -0,089 % | -0,005 % | 49 % | -3,2 |
| elan-15 | 2095 | 611 | -0,105 % | -0,003 % | 41 % | -5,9 |
| elan-5 | 3575 | 1005 | -0,079 % | +0,005 % | 40 % | -6,2 |
| meneurs | 8445 | 888 | -0,138 % | +0,011 % | 38 % | -10,3 |
| rattrapage | 8445 | 888 | -0,159 % | -0,011 % | 38 % | -11,5 |
