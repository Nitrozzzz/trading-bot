# Exploration : les idées rejouées sur l'historique

Du 12/12/2024 au 11/12/2026, cours à la minute de 43 marchés (AAPL, AMD, AMZN, AUDUSD, BTCUSD, COIN, COPPER, DE40, ETHUSD, EU50, EURGBP, EURJPY, EURUSD, FR40, GBPJPY, GBPUSD, GOLD, GOOGL, HK50, J225, META, MSFT, MSTR, NATURALGAS, NFLX, NVDA, NZDUSD, OIL_BRENT, OIL_CRUDE, PLATINUM, PLTR, RTY, SILVER, SOLUSD, TSLA, UK100, US100, US30, US500, USDCAD, USDCHF, USDJPY, XRPUSD) : 289770 trades.

Même code que l'explorateur en direct : mêmes idées, mêmes seuils, achat au prix vendeur et vente au prix acheteur (écart payé), journée de 8 h à 22 h 10 à Paris, tout fermé le soir. Pas de trade quand l'écart achat-vente dépasse 0,5 %. Ce n'est pas un ordre passé : l'écart entre prix noté et prix servi n'y est pas.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. « À confirmer » : t de 2,0 ou plus. Avec 106 cases, une ou deux passent ce seuil par hasard. Une case n'est crédible que si ses deux moitiés de période sont positives.

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | 1re moitié | 2e moitié | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lent-elan-240, actions | 208 | 175 | +0,170 % | +0,313 % | 0,142 % | 51 % | +1,3 | +0,429 % | -0,061 % | rien de net |
| lent-retour-240, matières premières | 98 | 79 | +0,269 % | +0,344 % | 0,074 % | 58 % | +0,9 | +0,652 % | +0,005 % | rien de net |
| lent-retour-60, matières premières | 34 | 27 | +0,439 % | +0,509 % | 0,072 % | 53 % | +0,9 | +1,530 % | -0,531 % | trop tôt |
| rare-retour-15, matières premières | 96 | 64 | +0,070 % | +0,137 % | 0,069 % | 48 % | +0,8 | +0,300 % | -0,095 % | rien de net |
| lent-elan-60, actions | 243 | 197 | +0,182 % | +0,305 % | 0,152 % | 50 % | +0,6 | +0,359 % | +0,035 % | rien de net |
| elan-60, indices | 964 | 559 | +0,054 % | +0,070 % | 0,015 % | 51 % | +0,6 | +0,043 % | +0,065 % | rien de net |
| lent-elan-240, indices | 195 | 124 | +0,093 % | +0,113 % | 0,017 % | 45 % | +0,5 | +0,248 % | -0,130 % | rien de net |
| lent-elan-240, crypto | 59 | 44 | +0,131 % | +0,397 % | 0,264 % | 51 % | +0,3 | +0,447 % | -0,071 % | rien de net |
| lent-elan-60, devises | 163 | 72 | +0,004 % | +0,019 % | 0,017 % | 45 % | +0,2 | +0,001 % | +0,007 % | rien de net |
| rare-retour-15, devises | 278 | 102 | -0,021 % | -0,006 % | 0,017 % | 55 % | +0,1 | -0,050 % | +0,000 % | rien de net |
| rare-retour-15, indices | 186 | 103 | -0,139 % | -0,121 % | 0,017 % | 47 % | +0,1 | -0,244 % | +0,009 % | rien de net |
| retour-15, indices | 3877 | 1873 | -0,023 % | -0,008 % | 0,015 % | 49 % | -0,1 | -0,039 % | -0,008 % | rien de net |
| lent-elan-60, indices | 86 | 52 | +0,243 % | +0,265 % | 0,021 % | 53 % | -0,1 | +0,179 % | +0,356 % | rien de net |
| us-15h35-achat, indices | 2062 | 516 | -0,003 % | +0,007 % | 0,010 % | 51 % | -0,2 | +0,017 % | -0,023 % | rien de net |
| lent-retour-60, indices | 86 | 52 | -0,287 % | -0,265 % | 0,021 % | 45 % | -0,2 | -0,229 % | -0,390 % | rien de net |
| rare-elan-15, actions | 667 | 431 | +0,030 % | +0,144 % | 0,135 % | 50 % | -0,3 | +0,043 % | +0,019 % | rien de net |
| rare-elan-15, crypto | 53 | 37 | -0,202 % | +0,063 % | 0,264 % | 42 % | -0,4 | -0,968 % | +0,432 % | rien de net |
| lent-retour-60, crypto | 24 | 18 | -0,294 % | -0,059 % | 0,235 % | 46 % | -0,4 | -0,280 % | -0,302 % | trop tôt |
| retour-60, matières premières | 501 | 371 | -0,094 % | -0,008 % | 0,087 % | 50 % | -0,4 | +0,085 % | -0,246 % | rien de net |
| ecart-suivi, actions | 138 | 83 | -0,090 % | +0,141 % | 0,247 % | 43 % | -0,4 | -0,168 % | +0,044 % | rien de net |
| lent-retour-240, devises | 222 | 112 | -0,057 % | -0,042 % | 0,016 % | 48 % | -0,4 | -0,059 % | -0,056 % | rien de net |
| rare-elan-15, indices | 186 | 103 | +0,102 % | +0,121 % | 0,017 % | 52 % | -0,5 | +0,203 % | -0,042 % | rien de net |
| lent-elan-60, crypto | 24 | 18 | -0,176 % | +0,059 % | 0,235 % | 50 % | -0,5 | -0,335 % | -0,081 % | trop tôt |
| elan-60, actions | 1973 | 1100 | -0,031 % | +0,072 % | 0,115 % | 47 % | -0,5 | -0,009 % | -0,052 % | rien de net |
| sillage-us500, indices | 2935 | 970 | -0,018 % | -0,002 % | 0,015 % | 44 % | -0,6 | -0,008 % | -0,028 % | rien de net |
| lent-elan-240, devises | 222 | 112 | +0,027 % | +0,042 % | 0,016 % | 48 % | -0,6 | +0,028 % | +0,026 % | rien de net |
| elan-60, devises | 774 | 380 | +0,008 % | +0,023 % | 0,015 % | 45 % | -0,7 | +0,016 % | +0,001 % | rien de net |
| us-15h35-vente, indices | 2062 | 516 | -0,016 % | -0,007 % | 0,010 % | 47 % | -0,8 | -0,038 % | +0,006 % | rien de net |
| lent-retour-60, devises | 163 | 72 | -0,034 % | -0,019 % | 0,017 % | 52 % | -0,9 | -0,032 % | -0,036 % | rien de net |
| retour-15, devises | 2708 | 1262 | -0,018 % | -0,003 % | 0,015 % | 48 % | -0,9 | -0,024 % | -0,013 % | rien de net |
| rare-retour-15, crypto | 53 | 37 | -0,328 % | -0,063 % | 0,264 % | 42 % | -1,0 | +0,265 % | -0,818 % | rien de net |
| lent-retour-240, indices | 195 | 124 | -0,134 % | -0,113 % | 0,017 % | 51 % | -1,0 | -0,294 % | +0,095 % | rien de net |
| europe-9h05-vente, indices | 2060 | 517 | -0,013 % | +0,002 % | 0,015 % | 46 % | -1,1 | -0,014 % | -0,012 % | rien de net |
| lent-elan-60, matières premières | 34 | 27 | -0,579 % | -0,509 % | 0,072 % | 47 % | -1,1 | -1,661 % | +0,383 % | trop tôt |
| rare-elan-15, matières premières | 96 | 64 | -0,204 % | -0,137 % | 0,069 % | 48 % | -1,1 | -0,421 % | -0,049 % | rien de net |
| retour-60, crypto | 395 | 256 | -0,255 % | -0,017 % | 0,237 % | 45 % | -1,2 | -0,169 % | -0,327 % | rien de net |
| rare-elan-15, devises | 278 | 102 | -0,009 % | +0,006 % | 0,017 % | 41 % | -1,2 | +0,019 % | -0,030 % | rien de net |
| europe-9h05-achat, indices | 2060 | 517 | -0,017 % | -0,002 % | 0,015 % | 49 % | -1,4 | -0,020 % | -0,015 % | rien de net |
| lent-elan-240, matières premières | 98 | 79 | -0,418 % | -0,344 % | 0,074 % | 37 % | -1,4 | -0,808 % | -0,150 % | rien de net |
| fausse-cassure, indices | 4288 | 3039 | -0,025 % | -0,014 % | 0,011 % | 50 % | -1,4 | -0,045 % | -0,007 % | rien de net |
| us-15h35-achat, actions | 4006 | 501 | -0,047 % | +0,023 % | 0,076 % | 48 % | -1,5 | -0,023 % | -0,072 % | rien de net |
| fausse-cassure, matières premières | 1902 | 1598 | -0,050 % | +0,004 % | 0,055 % | 48 % | -1,5 | -0,060 % | -0,043 % | rien de net |
| contre-dax, indices | 843 | 556 | -0,009 % | +0,006 % | 0,016 % | 46 % | -1,5 | -0,015 % | -0,004 % | rien de net |
| sillage-dax, indices | 843 | 556 | -0,021 % | -0,006 % | 0,016 % | 45 % | -1,6 | -0,019 % | -0,024 % | rien de net |
| retour-5, indices | 7482 | 2959 | -0,019 % | -0,005 % | 0,014 % | 49 % | -1,7 | -0,021 % | -0,018 % | rien de net |
| elan-60, matières premières | 501 | 371 | -0,078 % | +0,008 % | 0,087 % | 43 % | -1,8 | -0,252 % | +0,070 % | rien de net |
| retour-60, indices | 964 | 559 | -0,087 % | -0,070 % | 0,015 % | 46 % | -1,8 | -0,082 % | -0,093 % | rien de net |
| cassure, indices | 4288 | 3039 | +0,002 % | +0,014 % | 0,011 % | 47 % | -1,8 | +0,021 % | -0,014 % | rien de net |
| cassure, crypto | 788 | 708 | -0,052 % | +0,027 % | 0,079 % | 44 % | -1,9 | -0,060 % | -0,041 % | rien de net |
| contre-euro, devises | 728 | 419 | -0,011 % | +0,004 % | 0,016 % | 45 % | -1,9 | -0,005 % | -0,021 % | rien de net |
| rattrapage, devises | 1295 | 685 | -0,016 % | +0,000 % | 0,016 % | 42 % | -1,9 | -0,014 % | -0,018 % | rien de net |
| retour-60, devises | 774 | 380 | -0,037 % | -0,023 % | 0,015 % | 50 % | -1,9 | -0,047 % | -0,029 % | rien de net |
| lent-retour-240, crypto | 59 | 44 | -0,662 % | -0,397 % | 0,264 % | 36 % | -1,9 | -1,056 % | -0,411 % | rien de net |
| fausse-cassure, crypto | 788 | 708 | -0,106 % | -0,027 % | 0,079 % | 48 % | -2,0 | -0,091 % | -0,125 % | rien de net |
| lent-retour-60, actions | 243 | 197 | -0,429 % | -0,305 % | 0,152 % | 42 % | -2,0 | -0,567 % | -0,316 % | à couper |
| retour-15, matières premières | 1901 | 1315 | -0,085 % | -0,000 % | 0,084 % | 49 % | -2,1 | -0,112 % | -0,061 % | à couper |
| sillage-euro, devises | 728 | 419 | -0,020 % | -0,004 % | 0,016 % | 44 % | -2,2 | -0,028 % | -0,009 % | à couper |
| retour-5, devises | 5455 | 2347 | -0,011 % | +0,003 % | 0,015 % | 48 % | -2,2 | -0,013 % | -0,010 % | à couper |
| rare-retour-15, actions | 667 | 431 | -0,258 % | -0,144 % | 0,135 % | 44 % | -2,4 | -0,241 % | -0,272 % | à couper |
| cassure, devises | 2108 | 1652 | -0,002 % | +0,008 % | 0,011 % | 45 % | -2,5 | +0,002 % | -0,007 % | à couper |
| sillage-us500, actions | 5681 | 1338 | -0,058 % | +0,028 % | 0,090 % | 44 % | -2,5 | -0,052 % | -0,063 % | à couper |
| contre-us500, indices | 2935 | 970 | -0,013 % | +0,002 % | 0,015 % | 47 % | -2,8 | -0,027 % | +0,003 % | à couper |
| us-15h35-vente, actions | 4006 | 501 | -0,093 % | -0,023 % | 0,076 % | 46 % | -2,8 | -0,107 % | -0,078 % | à couper |
| elan-60, crypto | 395 | 256 | -0,221 % | +0,017 % | 0,237 % | 42 % | -2,9 | -0,329 % | -0,129 % | à couper |
| fausse-cassure, devises | 2108 | 1652 | -0,019 % | -0,008 % | 0,011 % | 47 % | -3,0 | -0,023 % | -0,015 % | à couper |
| lent-retour-240, actions | 208 | 175 | -0,456 % | -0,313 % | 0,142 % | 44 % | -3,1 | -0,687 % | -0,250 % | à couper |
| cassure, matières premières | 1902 | 1598 | -0,059 % | -0,004 % | 0,055 % | 45 % | -3,1 | -0,052 % | -0,065 % | à couper |
| cassure, actions | 3418 | 2287 | -0,057 % | +0,033 % | 0,093 % | 44 % | -3,2 | -0,054 % | -0,061 % | à couper |
| elan-15, indices | 3877 | 1873 | -0,007 % | +0,008 % | 0,015 % | 46 % | -3,3 | +0,005 % | -0,019 % | à couper |
| ecart-retour, actions | 138 | 83 | -0,372 % | -0,141 % | 0,247 % | 34 % | -3,4 | -0,239 % | -0,598 % | à couper |
| meneurs, devises | 1295 | 685 | -0,016 % | -0,000 % | 0,016 % | 42 % | -3,4 | -0,017 % | -0,014 % | à couper |
| fausse-cassure, actions | 3418 | 2287 | -0,123 % | -0,033 % | 0,093 % | 47 % | -3,5 | -0,116 % | -0,131 % | à couper |
| elan-15, crypto | 1193 | 744 | -0,123 % | +0,076 % | 0,199 % | 43 % | -3,6 | -0,171 % | -0,074 % | à couper |
| retour-60, actions | 1973 | 1100 | -0,176 % | -0,072 % | 0,115 % | 47 % | -3,7 | -0,167 % | -0,184 % | à couper |
| retour-15, actions | 5973 | 2036 | -0,127 % | -0,021 % | 0,116 % | 47 % | -3,9 | -0,148 % | -0,106 % | à couper |
| elan-5, indices | 7482 | 2959 | -0,010 % | +0,005 % | 0,014 % | 45 % | -3,9 | -0,011 % | -0,009 % | à couper |
| elan-15, matières premières | 1901 | 1315 | -0,085 % | +0,000 % | 0,084 % | 42 % | -4,0 | -0,041 % | -0,124 % | à couper |
| retour-5, crypto | 2001 | 1350 | -0,138 % | -0,011 % | 0,127 % | 48 % | -4,1 | -0,157 % | -0,122 % | à couper |
| retour-5, matières premières | 4202 | 2789 | -0,084 % | -0,012 % | 0,073 % | 47 % | -4,4 | -0,079 % | -0,089 % | à couper |
| elan-15, actions | 5973 | 2036 | -0,085 % | +0,021 % | 0,116 % | 45 % | -4,7 | -0,035 % | -0,132 % | à couper |
| retour-15, crypto | 1193 | 744 | -0,276 % | -0,076 % | 0,199 % | 43 % | -4,8 | -0,251 % | -0,300 % | à couper |
| elan-5, actions | 9068 | 3058 | -0,079 % | +0,030 % | 0,116 % | 43 % | -5,4 | -0,075 % | -0,084 % | à couper |
| contre-btc, crypto | 366 | 259 | -0,307 % | +0,057 % | 0,363 % | 36 % | -5,4 | -0,215 % | -0,462 % | à couper |
| sillage-or, matières premières | 630 | 528 | -0,242 % | +0,003 % | 0,237 % | 33 % | -5,4 | -0,193 % | -0,304 % | à couper |
| contre-us500, actions | 5681 | 1338 | -0,114 % | -0,028 % | 0,090 % | 42 % | -5,5 | -0,100 % | -0,127 % | à couper |
| sillage-btc, crypto | 366 | 259 | -0,421 % | -0,057 % | 0,363 % | 31 % | -5,7 | -0,465 % | -0,345 % | à couper |
| elan-5, crypto | 2001 | 1350 | -0,116 % | +0,011 % | 0,127 % | 40 % | -5,8 | -0,122 % | -0,111 % | à couper |
| rattrapage, indices | 9569 | 4866 | -0,023 % | +0,001 % | 0,023 % | 43 % | -6,1 | -0,023 % | -0,024 % | à couper |
| elan-15, devises | 2708 | 1262 | -0,011 % | +0,003 % | 0,015 % | 42 % | -6,1 | -0,006 % | -0,016 % | à couper |
| meneurs, indices | 9569 | 4866 | -0,025 % | -0,001 % | 0,023 % | 43 % | -6,3 | -0,035 % | -0,017 % | à couper |
| contre-or, matières premières | 630 | 528 | -0,247 % | -0,003 % | 0,237 % | 35 % | -6,4 | -0,267 % | -0,221 % | à couper |
| elan-5, matières premières | 4202 | 2789 | -0,061 % | +0,012 % | 0,073 % | 41 % | -6,8 | -0,057 % | -0,065 % | à couper |
| retour-5, actions | 9068 | 3058 | -0,139 % | -0,030 % | 0,116 % | 45 % | -8,4 | -0,118 % | -0,161 % | à couper |
| elan-5, devises | 5455 | 2347 | -0,017 % | -0,003 % | 0,015 % | 40 % | -10,5 | -0,017 % | -0,018 % | à couper |
| meneurs, actions | 20642 | 6104 | -0,123 % | +0,014 % | 0,137 % | 39 % | -14,1 | -0,118 % | -0,128 % | à couper |
| rattrapage, actions | 20642 | 6104 | -0,152 % | -0,014 % | 0,137 % | 40 % | -16,2 | -0,121 % | -0,181 % | à couper |
| rattrapage, matières premières | 19106 | 6518 | -0,114 % | -0,004 % | 0,109 % | 39 % | -16,8 | -0,096 % | -0,126 % | à couper |
| meneurs, matières premières | 19106 | 6518 | -0,106 % | +0,004 % | 0,109 % | 39 % | -17,1 | -0,099 % | -0,111 % | à couper |
| meneurs, crypto | 11238 | 5337 | -0,194 % | +0,013 % | 0,207 % | 36 % | -17,4 | -0,204 % | -0,182 % | à couper |
| rattrapage, crypto | 11238 | 5337 | -0,219 % | -0,013 % | 0,207 % | 37 % | -19,9 | -0,214 % | -0,226 % | à couper |
| ecart-retour, matières premières | 1 | 1 | -1,667 % | -1,150 % | 0,313 % | 0 % | n. d. | n. d. % | -1,667 % | trop tôt |
| ecart-retour, crypto | 1 | 1 | +0,161 % | +0,215 % | 0,054 % | 100 % | n. d. | +0,161 % | n. d. % | trop tôt |
| ecart-retour, indices | 1 | 1 | +0,114 % | +0,120 % | 0,007 % | 100 % | n. d. | n. d. % | +0,114 % | trop tôt |
| ecart-suivi, matières premières | 1 | 1 | +0,634 % | +1,150 % | 0,313 % | 100 % | n. d. | n. d. % | +0,634 % | trop tôt |
| ecart-suivi, crypto | 1 | 1 | -0,269 % | -0,215 % | 0,054 % | 0 % | n. d. | -0,269 % | n. d. % | trop tôt |
| ecart-suivi, indices | 1 | 1 | -0,127 % | -0,120 % | 0,007 % | 0 % | n. d. | n. d. % | -0,127 % | trop tôt |

## Par idée, toutes classes confondues

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t |
|---|---:|---:|---:|---:|---:|---:|---:|
| lent-elan-240 | 782 | 463 | +0,033 % | +0,110 % | 0,076 % | 47 % | +0,1 |
| ecart-suivi | 141 | 85 | -0,086 % | +0,144 % | 0,244 % | 43 % | -0,4 |
| lent-elan-60 | 550 | 329 | +0,076 % | +0,153 % | 0,090 % | 49 % | -0,7 |
| lent-retour-60 | 550 | 329 | -0,230 % | -0,153 % | 0,090 % | 46 % | -0,8 |
| europe-9h05-vente | 2060 | 517 | -0,013 % | +0,002 % | 0,015 % | 46 % | -1,1 |
| rare-retour-15 | 1280 | 638 | -0,168 % | -0,086 % | 0,092 % | 47 % | -1,1 |
| us-15h35-achat | 6068 | 516 | -0,032 % | +0,017 % | 0,053 % | 49 % | -1,2 |
| europe-9h05-achat | 2060 | 517 | -0,017 % | -0,002 % | 0,015 % | 49 % | -1,4 |
| rare-elan-15 | 1280 | 638 | +0,005 % | +0,086 % | 0,092 % | 48 % | -1,5 |
| contre-dax | 843 | 556 | -0,009 % | +0,006 % | 0,016 % | 46 % | -1,5 |
| sillage-dax | 843 | 556 | -0,021 % | -0,006 % | 0,016 % | 45 % | -1,6 |
| contre-euro | 728 | 419 | -0,011 % | +0,004 % | 0,016 % | 45 % | -1,9 |
| sillage-us500 | 8616 | 1435 | -0,044 % | +0,018 % | 0,064 % | 44 % | -2,1 |
| sillage-euro | 728 | 419 | -0,020 % | -0,004 % | 0,016 % | 44 % | -2,2 |
| lent-retour-240 | 782 | 463 | -0,187 % | -0,110 % | 0,076 % | 48 % | -2,2 |
| us-15h35-vente | 6068 | 516 | -0,067 % | -0,017 % | 0,053 % | 46 % | -2,4 |
| elan-60 | 4607 | 2125 | -0,028 % | +0,052 % | 0,085 % | 46 % | -2,5 |
| fausse-cassure | 12504 | 7131 | -0,060 % | -0,016 % | 0,044 % | 48 % | -2,8 |
| retour-60 | 4607 | 2125 | -0,132 % | -0,052 % | 0,085 % | 48 % | -3,4 |
| ecart-retour | 141 | 85 | -0,374 % | -0,144 % | 0,244 % | 35 % | -3,5 |
| retour-15 | 15652 | 5068 | -0,089 % | -0,016 % | 0,076 % | 48 % | -4,8 |
| contre-us500 | 8616 | 1435 | -0,080 % | -0,018 % | 0,064 % | 44 % | -5,4 |
| contre-btc | 366 | 259 | -0,307 % | +0,057 % | 0,363 % | 36 % | -5,4 |
| sillage-or | 630 | 528 | -0,242 % | +0,003 % | 0,237 % | 33 % | -5,4 |
| sillage-btc | 366 | 259 | -0,421 % | -0,057 % | 0,363 % | 31 % | -5,7 |
| contre-or | 630 | 528 | -0,247 % | -0,003 % | 0,237 % | 35 % | -6,4 |
| cassure | 12504 | 7131 | -0,028 % | +0,016 % | 0,044 % | 45 % | -6,6 |
| elan-15 | 15652 | 5068 | -0,056 % | +0,016 % | 0,076 % | 44 % | -7,5 |
| retour-5 | 28208 | 8268 | -0,074 % | -0,013 % | 0,064 % | 47 % | -8,5 |
| elan-5 | 28208 | 8268 | -0,049 % | +0,013 % | 0,064 % | 42 % | -11,5 |
| meneurs | 61850 | 7157 | -0,113 % | +0,008 % | 0,121 % | 39 % | -23,8 |
| rattrapage | 61850 | 7157 | -0,130 % | -0,008 % | 0,121 % | 40 % | -26,4 |

## Erreurs : ce que les trades perdants ont en commun

Un trade perd de deux façons : le cours part dans le mauvais sens, ou dans le bon mais de moins que l'écart payé à l'entrée. Chaque idée a son miroir, qui fait l'inverse au même instant : quand l'une part dans le mauvais sens, l'autre part dans le bon, et paie le même écart. Faire le contraire d'un trade perdant est donc déjà noté dans ces tableaux.

| Écart du marché | Trades | Perdants | Partis dans le mauvais sens | Bon sens, gain mangé par l'écart | Mouvement médian attrapé | Écart médian payé |
|---|---:|---:|---:|---:|---:|---:|
| 0,05 % au plus | 136634 | 73744 (54 %) | 68673 | 5071 (7 % des perdants) | 0,164 % | 0,017 % |
| 0,05 à 0,5 % | 153136 | 91614 (60 %) | 76929 | 14685 (16 % des perdants) | 0,438 % | 0,101 % |

### Contextes où une idée gagne

Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : écart achat-vente, moment de la journée, mouvement face à l'écart, mouvement face à l'habituel, sens du jour. Les cases sont choisies sur la première moitié de la période (net positif, t de 2,0 ou plus), puis vérifiées sur la seconde, que le choix n'a pas vue. Sur 290 cases jugées, 2 sont choisies, pour environ 7,2 attendues par hasard. 0 gagnent encore nettement sur la seconde moitié, pour environ 0,1 attendues par hasard.

| Idée | Contexte | Trades | Écart moyen | 1re moitié | t | 2e moitié | t | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cassure | mouvement face à l'écart : plus de 20 écarts | 270 | 0,016 % | +0,256 % | +2,0 | +0,006 % | -0,9 | ne tient pas |
| lent-elan-240 | moment de la journée : après-midi | 342 | 0,082 % | +0,339 % | +2,0 | -0,068 % | -0,4 | ne tient pas |

## Parcours : ce que les trades ont valu en route

« Jamais gagnant » : le trade n'a à aucun moment couvert son écart, l'entrée était mauvaise. « Gain rendu » : il a été gagnant puis a fini perdant, la sortie est en cause. Même au hasard une partie des trades rend son gain, et le miroir d'une idée a le rapport inverse. Le rapport entre le meilleur et le pire moment dit de quel côté penchent les entrées : 1 si elles ne disent rien. Il se lit avant frais et ne suffit pas : seul le net tranche.

| Idée | Trades | Perdants | dont jamais gagnants | dont gain rendu | Gardé par les gagnants | Meilleur moment | Pire moment | Rapport |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cassure | 12504 | 55 % | 17 % | 38 % | 71 % | +0,454 % | -0,416 % | 1,09 |
| contre-btc | 366 | 64 % | 36 % | 28 % | 74 % | +0,759 % | -0,696 % | 1,09 |
| contre-dax | 843 | 54 % | 15 % | 39 % | 71 % | +0,158 % | -0,151 % | 1,04 |
| contre-euro | 728 | 55 % | 16 % | 39 % | 75 % | +0,102 % | -0,098 % | 1,05 |
| contre-or | 630 | 65 % | 33 % | 32 % | 77 % | +0,515 % | -0,539 % | 0,96 |
| contre-us500 | 8616 | 56 % | 19 % | 37 % | 72 % | +0,415 % | -0,437 % | 0,95 |
| ecart-retour | 141 | 65 % | 33 % | 33 % | 63 % | +0,794 % | -0,902 % | 0,88 |
| ecart-suivi | 141 | 57 % | 23 % | 35 % | 71 % | +0,902 % | -0,794 % | 1,14 |
| elan-15 | 15652 | 56 % | 20 % | 36 % | 71 % | +0,598 % | -0,551 % | 1,09 |
| elan-5 | 28208 | 58 % | 24 % | 33 % | 74 % | +0,410 % | -0,376 % | 1,09 |
| elan-60 | 4607 | 54 % | 16 % | 37 % | 70 % | +0,849 % | -0,735 % | 1,15 |
| europe-9h05-achat | 2060 | 51 % | 15 % | 36 % | 74 % | +0,195 % | -0,209 % | 0,93 |
| europe-9h05-vente | 2060 | 54 % | 14 % | 40 % | 72 % | +0,209 % | -0,195 % | 1,07 |
| fausse-cassure | 12504 | 52 % | 14 % | 37 % | 73 % | +0,416 % | -0,454 % | 0,92 |
| lent-elan-240 | 782 | 53 % | 12 % | 41 % | 69 % | +1,019 % | -0,912 % | 1,12 |
| lent-elan-60 | 550 | 51 % | 16 % | 35 % | 73 % | +1,136 % | -0,938 % | 1,21 |
| lent-retour-240 | 782 | 52 % | 14 % | 38 % | 63 % | +0,912 % | -1,019 % | 0,90 |
| lent-retour-60 | 550 | 54 % | 16 % | 38 % | 72 % | +0,938 % | -1,136 % | 0,83 |
| meneurs | 61850 | 61 % | 27 % | 34 % | 73 % | +0,452 % | -0,435 % | 1,04 |
| rare-elan-15 | 1280 | 52 % | 18 % | 35 % | 70 % | +0,989 % | -0,814 % | 1,21 |
| rare-retour-15 | 1280 | 53 % | 16 % | 37 % | 74 % | +0,814 % | -0,989 % | 0,82 |
| rattrapage | 61850 | 60 % | 27 % | 33 % | 73 % | +0,435 % | -0,452 % | 0,96 |
| retour-15 | 15652 | 52 % | 16 % | 36 % | 73 % | +0,551 % | -0,598 % | 0,92 |
| retour-5 | 28208 | 53 % | 19 % | 33 % | 76 % | +0,376 % | -0,410 % | 0,92 |
| retour-60 | 4607 | 52 % | 15 % | 38 % | 72 % | +0,735 % | -0,849 % | 0,87 |
| sillage-btc | 366 | 69 % | 42 % | 27 % | 74 % | +0,696 % | -0,759 % | 0,92 |
| sillage-dax | 843 | 55 % | 17 % | 38 % | 70 % | +0,151 % | -0,158 % | 0,96 |
| sillage-euro | 728 | 56 % | 20 % | 37 % | 74 % | +0,098 % | -0,102 % | 0,95 |
| sillage-or | 630 | 67 % | 36 % | 31 % | 77 % | +0,539 % | -0,515 % | 1,05 |
| sillage-us500 | 8616 | 56 % | 19 % | 37 % | 73 % | +0,437 % | -0,415 % | 1,05 |
| us-15h35-achat | 6068 | 51 % | 13 % | 38 % | 71 % | +0,620 % | -0,600 % | 1,03 |
| us-15h35-vente | 6068 | 54 % | 14 % | 40 % | 72 % | +0,600 % | -0,620 % | 0,97 |
| toutes les idées | 289770 | 57 % | 22 % | 35 % | 73 % | +0,468 % | -0,468 % | 1,00 |

## Adaptation : ce qu'apprendre des trades passés aurait donné

Chaque jour est joué avec ce qu'on savait le matin même, d'après les seuls trades déjà clos. « Leçons » prévoit le gain de chaque trade d'après son idée, sa classe et son contexte, et ne garde que ceux dont le gain prévu dépasse l'écart. Chaque idée ayant son miroir, choisir au hasard donne un brut nul : un brut nettement positif veut dire que les leçons devinent le sens, un net qui remonte avec un brut nul qu'elles évitent seulement les marchés chers. Le t compte un essai par jour.

| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tout prendre | 289286 | -0,088 % | -89,6 | +0,000 % | +1,6 | 0,089 % | 43 % | -0,083 % | -0,093 % |
| Sauter les cases « à couper » | 92655 | -0,046 % | -13,7 | +0,001 % | +0,4 | 0,049 % | 46 % | -0,053 % | -0,036 % |
| Seulement les cases « à confirmer » | 115 | -0,040 % | -0,6 | +0,002 % | -0,3 | 0,043 % | 54 % | -0,040 % | n. d. % |
| Leçons : gain prévu au-dessus de l'écart | 25616 | -0,031 % | -4,0 | -0,011 % | -0,7 | 0,019 % | 48 % | -0,032 % | -0,030 % |

Les mêmes trades rangés du pire au meilleur gain net prévu, en cinq parts égales. Si la prévision sait classer, le net réel monte de haut en bas.

| Net prévu | Net réel | Brut prévu | Brut réel | Écart moyen | Trades |
|---:|---:|---:|---:|---:|---:|
| -0,271 % | -0,243 % | -0,013 % | +0,007 % | 0,258 % | 57858 |
| -0,100 % | -0,090 % | -0,011 % | -0,002 % | 0,089 % | 57857 |
| -0,053 % | -0,051 % | +0,001 % | +0,004 % | 0,054 % | 57857 |
| -0,022 % | -0,026 % | +0,003 % | -0,000 % | 0,025 % | 57857 |
| +0,003 % | -0,029 % | +0,020 % | -0,010 % | 0,018 % | 57857 |
