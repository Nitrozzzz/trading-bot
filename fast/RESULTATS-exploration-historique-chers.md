# Exploration : les idées rejouées sur l'historique

Du 15/09/2026 au 15/12/2026, cours à la minute de 100 marchés (AIRS, ALGOUSD, AMS1, ANDE, AREC, ARKMUSD, ARKO, ARQT, ARWR, ARYN, ASRUSD, ATEX, ATT.L, BAYN, BCSF, BGSGB, BIGC, BLNE, BODENUSD, BTCUSD, CAKEUSD, CARD, CCOI, CHN, CLN, COCO, CROUSD, DENTUSD, DIDAE, DOW, ENAUSD, ENOG, ENSUSD, ETCUSD, ETHWUSD, EWTX, FDMT, FFAI, FLOWUSD, FSTR, GLMRUSD, GMXUSD, HYMC, IOTAUSD, JBLU, JOUT, JTOUSD, JUPUSD, JUVUSD, KODK, LAZIOUSD, LITUSD, LPTUSD, MEWUSD, MLP, MNTUSD, MORN, MUX, NWPX, NXST, OCEANUSD, OXB, OXIG, PBF, PCT, PFSI, PONDUSD, POPCATUSD, PUFFERUSD, QNTUSD, RDDT, ROAD, SGBUSD, SHOO, SNEX, SPELLUSD, STGUSD, STRKUSD, SYNUSD, TAOUSD, TGA, TIAUSD, TLS, TRACUSD, TRGP, TTMI, U, UMAUSD, UPST, UVSP, VC, VCYT, VIRT, W, WHG, WIL, WIXGB, WOOUSD, ZECUSD, ZROUSD) : 29656 trades.

Même code que l'explorateur en direct : mêmes idées, mêmes seuils, achat au prix vendeur et vente au prix acheteur (écart payé), journée de 8 h à 22 h 10 à Paris, tout fermé le soir. Ce n'est pas un ordre passé : l'écart entre prix noté et prix servi n'y est pas.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. « À confirmer » : t de 2,0 ou plus. Avec 72 cases, une ou deux passent ce seuil par hasard. Une case n'est crédible que si ses deux moitiés de période sont positives.

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | 1re moitié | 2e moitié | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| fausse-cassure, crypto, marchés chers | 70 | 67 | +0,998 % | +2,062 % | 1,109 % | 57 % | +1,6 | +0,553 % | +1,418 % | rien de net |
| lent-elan-240, crypto | 6 | 6 | +0,544 % | +0,623 % | 0,079 % | 67 % | +1,5 | +0,549 % | +0,541 % | trop tôt |
| elan-60, crypto | 18 | 18 | +0,481 % | +0,550 % | 0,069 % | 61 % | +1,2 | -0,196 % | +1,159 % | trop tôt |
| elan-15, crypto | 57 | 57 | +0,096 % | +0,168 % | 0,072 % | 42 % | +0,6 | +0,080 % | +0,110 % | rien de net |
| rare-retour-15, actions | 14 | 14 | +0,170 % | +0,570 % | 0,413 % | 50 % | +0,4 | +0,796 % | -0,456 % | trop tôt |
| lent-retour-60, crypto | 4 | 4 | +0,244 % | +0,315 % | 0,071 % | 50 % | +0,3 | -0,226 % | +0,714 % | trop tôt |
| rare-elan-15, crypto | 3 | 3 | +0,090 % | +0,165 % | 0,075 % | 33 % | +0,2 | +0,902 % | -0,316 % | trop tôt |
| retour-15, crypto, marchés chers | 546 | 346 | -0,347 % | +0,786 % | 1,134 % | 42 % | +0,2 | -0,350 % | -0,343 % | rien de net |
| cassure, actions, marchés chers | 17 | 16 | +0,234 % | +0,936 % | 0,786 % | 47 % | +0,1 | -0,546 % | +0,928 % | trop tôt |
| retour-60, crypto, marchés chers | 392 | 200 | -0,584 % | +0,696 % | 1,287 % | 41 % | -0,0 | -0,500 % | -0,665 % | rien de net |
| rare-retour-15, actions, marchés chers | 75 | 60 | +0,164 % | +1,120 % | 1,108 % | 35 % | -0,0 | -0,837 % | +0,832 % | rien de net |
| cassure, crypto | 37 | 37 | -0,028 % | +0,040 % | 0,068 % | 30 % | -0,2 | -0,118 % | +0,077 % | rien de net |
| lent-retour-240, crypto, marchés chers | 114 | 84 | -0,353 % | +1,410 % | 1,771 % | 53 % | -0,3 | +0,792 % | -1,927 % | rien de net |
| lent-retour-240, actions | 65 | 48 | -0,134 % | +0,444 % | 0,392 % | 49 % | -0,4 | -0,213 % | +0,000 % | rien de net |
| rare-retour-15, crypto, marchés chers | 108 | 90 | -0,479 % | +1,017 % | 1,481 % | 51 % | -0,4 | +0,088 % | -1,113 % | rien de net |
| lent-retour-60, actions | 40 | 30 | -0,267 % | +0,122 % | 0,401 % | 42 % | -0,4 | -0,391 % | -0,060 % | rien de net |
| lent-elan-60, crypto | 4 | 4 | -0,386 % | -0,315 % | 0,071 % | 50 % | -0,5 | +0,101 % | -0,874 % | trop tôt |
| rare-retour-15, crypto | 3 | 3 | -0,241 % | -0,165 % | 0,075 % | 67 % | -0,6 | -1,028 % | +0,153 % | trop tôt |
| lent-retour-60, crypto, marchés chers | 80 | 71 | -1,090 % | +0,785 % | 1,846 % | 55 % | -0,7 | +1,265 % | -3,828 % | rien de net |
| retour-5, crypto, marchés chers | 395 | 317 | -0,465 % | +0,664 % | 1,128 % | 46 % | -0,7 | -0,433 % | -0,510 % | rien de net |
| lent-retour-240, actions, marchés chers | 51 | 33 | -0,229 % | +0,543 % | 0,851 % | 43 % | -0,8 | -0,942 % | +0,068 % | rien de net |
| elan-5, crypto | 126 | 126 | -0,061 % | +0,016 % | 0,073 % | 33 % | -0,8 | -0,117 % | -0,002 % | rien de net |
| fausse-cassure, crypto | 37 | 37 | -0,107 % | -0,040 % | 0,068 % | 65 % | -0,8 | -0,006 % | -0,227 % | rien de net |
| fausse-cassure, actions | 13 | 13 | -0,303 % | +0,076 % | 0,374 % | 46 % | -0,9 | +0,117 % | -0,974 % | trop tôt |
| lent-elan-60, actions, marchés chers | 77 | 51 | -0,676 % | +0,184 % | 0,987 % | 45 % | -1,2 | -0,371 % | -0,823 % | rien de net |
| retour-5, crypto | 126 | 126 | -0,093 % | -0,016 % | 0,073 % | 53 % | -1,3 | -0,020 % | -0,168 % | rien de net |
| cassure, actions | 13 | 13 | -0,453 % | -0,076 % | 0,374 % | 31 % | -1,4 | -0,835 % | +0,156 % | trop tôt |
| retour-5, actions | 262 | 189 | -0,366 % | +0,080 % | 0,386 % | 34 % | -1,4 | -0,414 % | -0,294 % | rien de net |
| retour-60, crypto | 18 | 18 | -0,619 % | -0,550 % | 0,069 % | 33 % | -1,5 | +0,072 % | -1,311 % | trop tôt |
| retour-15, crypto | 57 | 57 | -0,240 % | -0,168 % | 0,072 % | 53 % | -1,6 | -0,204 % | -0,274 % | rien de net |
| lent-retour-240, crypto | 6 | 6 | -0,701 % | -0,623 % | 0,079 % | 33 % | -1,9 | -0,673 % | -0,716 % | trop tôt |
| rare-elan-15, actions, marchés chers | 75 | 60 | -2,077 % | -1,120 % | 1,108 % | 32 % | -2,0 | -0,752 % | -2,960 % | à couper |
| lent-elan-60, crypto, marchés chers | 80 | 71 | -2,610 % | -0,785 % | 1,846 % | 18 % | -2,1 | -4,731 % | -0,144 % | à couper |
| rare-elan-15, actions | 14 | 14 | -0,969 % | -0,570 % | 0,413 % | 36 % | -2,1 | -1,556 % | -0,383 % | trop tôt |
| ecart-suivi, actions | 93 | 91 | -0,414 % | +0,124 % | 0,417 % | 20 % | -2,2 | -0,546 % | -0,286 % | à couper |
| lent-elan-60, actions | 40 | 30 | -0,511 % | -0,122 % | 0,401 % | 30 % | -2,2 | -0,387 % | -0,717 % | à couper |
| retour-60, actions | 143 | 99 | -0,454 % | -0,049 % | 0,396 % | 37 % | -2,2 | -0,435 % | -0,490 % | à couper |
| lent-retour-60, actions, marchés chers | 77 | 51 | -1,040 % | -0,184 % | 0,987 % | 30 % | -2,2 | -1,201 % | -0,962 % | à couper |
| rattrapage, crypto | 442 | 440 | -0,080 % | -0,002 % | 0,077 % | 42 % | -2,2 | -0,044 % | -0,103 % | à couper |
| meneurs, crypto | 442 | 440 | -0,077 % | +0,002 % | 0,077 % | 43 % | -2,2 | -0,091 % | -0,068 % | à couper |
| lent-elan-240, actions, marchés chers | 51 | 33 | -1,314 % | -0,543 % | 0,851 % | 22 % | -2,3 | -0,521 % | -1,645 % | à couper |
| fausse-cassure, actions, marchés chers | 17 | 16 | -1,641 % | -0,936 % | 0,786 % | 24 % | -2,4 | -0,830 % | -2,362 % | trop tôt |
| rare-elan-15, crypto, marchés chers | 108 | 90 | -2,480 % | -1,017 % | 1,481 % | 21 % | -2,4 | -2,840 % | -2,078 % | à couper |
| retour-60, actions, marchés chers | 269 | 140 | -0,559 % | +0,219 % | 0,855 % | 34 % | -2,4 | -0,533 % | -0,580 % | à couper |
| elan-60, actions | 143 | 99 | -0,356 % | +0,049 % | 0,396 % | 36 % | -2,5 | -0,382 % | -0,307 % | à couper |
| lent-elan-240, crypto, marchés chers | 114 | 84 | -3,130 % | -1,410 % | 1,771 % | 20 % | -2,8 | -4,324 % | -1,490 % | à couper |
| retour-15, actions | 243 | 173 | -0,364 % | +0,046 % | 0,390 % | 35 % | -3,1 | -0,255 % | -0,510 % | à couper |
| elan-5, actions | 262 | 189 | -0,527 % | -0,080 % | 0,386 % | 32 % | -3,1 | -0,446 % | -0,649 % | à couper |
| ecart-retour, actions | 93 | 91 | -0,662 % | -0,124 % | 0,417 % | 22 % | -3,2 | -0,475 % | -0,845 % | à couper |
| retour-5, actions, marchés chers | 352 | 230 | -0,968 % | -0,076 % | 0,919 % | 33 % | -3,7 | -0,786 % | -1,099 % | à couper |
| elan-15, actions | 243 | 173 | -0,456 % | -0,046 % | 0,390 % | 34 % | -4,4 | -0,548 % | -0,332 % | à couper |
| elan-60, actions, marchés chers | 269 | 140 | -1,000 % | -0,219 % | 0,855 % | 28 % | -4,4 | -0,946 % | -1,043 % | à couper |
| cassure, crypto, marchés chers | 70 | 67 | -3,118 % | -2,062 % | 1,109 % | 21 % | -4,4 | -2,873 % | -3,350 % | à couper |
| elan-5, actions, marchés chers | 352 | 230 | -0,816 % | +0,076 % | 0,919 % | 32 % | -4,5 | -0,770 % | -0,849 % | à couper |
| elan-60, crypto, marchés chers | 392 | 200 | -1,960 % | -0,696 % | 1,287 % | 23 % | -5,5 | -2,009 % | -1,912 % | à couper |
| lent-elan-240, actions | 65 | 48 | -1,022 % | -0,444 % | 0,392 % | 22 % | -5,5 | -0,873 % | -1,278 % | à couper |
| elan-15, actions, marchés chers | 527 | 282 | -0,782 % | +0,019 % | 0,862 % | 31 % | -5,6 | -0,528 % | -0,968 % | à couper |
| retour-15, actions, marchés chers | 527 | 282 | -0,822 % | -0,019 % | 0,862 % | 34 % | -5,8 | -0,903 % | -0,764 % | à couper |
| elan-5, crypto, marchés chers | 395 | 317 | -1,782 % | -0,664 % | 1,128 % | 25 % | -7,9 | -1,706 % | -1,888 % | à couper |
| elan-15, crypto, marchés chers | 546 | 346 | -1,911 % | -0,786 % | 1,134 % | 21 % | -9,2 | -1,816 % | -2,048 % | à couper |
| ecart-suivi, actions, marchés chers | 729 | 604 | -1,015 % | +0,117 % | 1,156 % | 21 % | -11,5 | -1,061 % | -0,971 % | à couper |
| ecart-suivi, crypto, marchés chers | 386 | 356 | -1,109 % | -0,006 % | 1,099 % | 9 % | -11,9 | -1,080 % | -1,157 % | à couper |
| ecart-retour, actions, marchés chers | 729 | 604 | -1,248 % | -0,117 % | 1,156 % | 19 % | -12,8 | -1,002 % | -1,487 % | à couper |
| ecart-retour, crypto, marchés chers | 386 | 356 | -1,093 % | +0,006 % | 1,099 % | 9 % | -12,9 | -0,989 % | -1,269 % | à couper |
| rattrapage, actions, marchés chers | 2697 | 805 | -0,936 % | -0,005 % | 0,936 % | 20 % | -20,5 | -0,818 % | -1,041 % | à couper |
| meneurs, actions, marchés chers | 2697 | 805 | -0,927 % | +0,005 % | 0,936 % | 21 % | -20,7 | -0,836 % | -1,009 % | à couper |
| meneurs, actions | 2892 | 808 | -0,399 % | +0,027 % | 0,388 % | 24 % | -21,7 | -0,378 % | -0,424 % | à couper |
| rattrapage, crypto, marchés chers | 3484 | 903 | -1,135 % | +0,137 % | 1,270 % | 22 % | -23,9 | -1,094 % | -1,181 % | à couper |
| rattrapage, actions | 2892 | 808 | -0,454 % | -0,027 % | 0,388 % | 21 % | -27,1 | -0,463 % | -0,443 % | à couper |
| meneurs, crypto, marchés chers | 3484 | 903 | -1,405 % | -0,137 % | 1,270 % | 18 % | -27,2 | -1,419 % | -1,388 % | à couper |
| contre-btc, crypto | 1 | 1 | -1,386 % | -0,692 % | 0,231 % | 0 % | n. d. | -1,386 % | n. d. % | trop tôt |
| sillage-btc, crypto | 1 | 1 | +0,000 % | +0,692 % | 0,231 % | 0 % | n. d. | +0,000 % | n. d. % | trop tôt |

## Par idée, toutes classes confondues

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t |
|---|---:|---:|---:|---:|---:|---:|---:|
| rare-retour-15 | 17 | 16 | +0,097 % | +0,440 % | 0,354 % | 53 % | +0,5 |
| lent-retour-60 | 44 | 33 | -0,221 % | +0,139 % | 0,371 % | 43 % | -0,2 |
| lent-retour-240 | 71 | 54 | -0,182 % | +0,354 % | 0,365 % | 48 % | -0,7 |
| fausse-cassure | 50 | 48 | -0,158 % | -0,010 % | 0,147 % | 60 % | -1,0 |
| cassure | 50 | 48 | -0,139 % | +0,010 % | 0,147 % | 30 % | -1,3 |
| elan-60 | 161 | 114 | -0,262 % | +0,105 % | 0,359 % | 39 % | -2,0 |
| ecart-suivi | 93 | 91 | -0,414 % | +0,124 % | 0,417 % | 20 % | -2,2 |
| rare-elan-15 | 17 | 16 | -0,782 % | -0,440 % | 0,354 % | 35 % | -2,2 |
| retour-60 | 161 | 114 | -0,473 % | -0,105 % | 0,359 % | 37 % | -2,5 |
| lent-elan-60 | 44 | 33 | -0,499 % | -0,139 % | 0,371 % | 32 % | -2,5 |
| retour-5 | 388 | 278 | -0,278 % | +0,049 % | 0,284 % | 40 % | -3,0 |
| retour-15 | 300 | 210 | -0,340 % | +0,005 % | 0,329 % | 38 % | -3,2 |
| ecart-retour | 93 | 91 | -0,662 % | -0,124 % | 0,417 % | 22 % | -3,2 |
| elan-15 | 300 | 210 | -0,351 % | -0,005 % | 0,329 % | 35 % | -4,1 |
| elan-5 | 388 | 278 | -0,375 % | -0,049 % | 0,284 % | 32 % | -4,4 |
| lent-elan-240 | 71 | 54 | -0,890 % | -0,354 % | 0,365 % | 25 % | -4,8 |
| meneurs | 3334 | 843 | -0,356 % | +0,024 % | 0,347 % | 26 % | -20,3 |
| rattrapage | 3334 | 843 | -0,404 % | -0,024 % | 0,347 % | 24 % | -24,1 |
| contre-btc | 1 | 1 | -1,386 % | -0,692 % | 0,231 % | 0 % | n. d. |
| sillage-btc | 1 | 1 | +0,000 % | +0,692 % | 0,231 % | 0 % | n. d. |

## Par idée, toutes classes confondues, marchés chers (écart de plus de 0,5 %)

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t |
|---|---:|---:|---:|---:|---:|---:|---:|
| fausse-cassure | 87 | 81 | +0,482 % | +1,476 % | 1,046 % | 51 % | +1,2 |
| rare-retour-15 | 183 | 147 | -0,216 % | +1,060 % | 1,328 % | 44 % | -0,4 |
| lent-retour-240 | 165 | 117 | -0,315 % | +1,142 % | 1,486 % | 50 % | -0,4 |
| retour-60 | 661 | 326 | -0,574 % | +0,502 % | 1,111 % | 38 % | -0,6 |
| lent-retour-60 | 157 | 120 | -1,065 % | +0,310 % | 1,425 % | 43 % | -1,3 |
| retour-15 | 1073 | 590 | -0,580 % | +0,391 % | 1,000 % | 38 % | -2,1 |
| lent-elan-60 | 157 | 120 | -1,661 % | -0,310 % | 1,425 % | 31 % | -2,3 |
| retour-5 | 747 | 525 | -0,702 % | +0,315 % | 1,030 % | 40 % | -2,5 |
| rare-elan-15 | 183 | 147 | -2,315 % | -1,060 % | 1,328 % | 26 % | -3,1 |
| lent-elan-240 | 165 | 117 | -2,569 % | -1,142 % | 1,486 % | 21 % | -3,1 |
| cassure | 87 | 81 | -2,463 % | -1,476 % | 1,046 % | 26 % | -4,2 |
| elan-60 | 661 | 326 | -1,569 % | -0,502 % | 1,111 % | 25 % | -6,3 |
| elan-5 | 747 | 525 | -1,327 % | -0,315 % | 1,030 % | 29 % | -8,8 |
| elan-15 | 1073 | 590 | -1,357 % | -0,391 % | 1,000 % | 26 % | -10,2 |
| ecart-suivi | 1115 | 876 | -1,048 % | +0,074 % | 1,136 % | 17 % | -15,4 |
| ecart-retour | 1115 | 876 | -1,194 % | -0,074 % | 1,136 % | 15 % | -16,4 |
| rattrapage | 6181 | 907 | -1,048 % | +0,075 % | 1,124 % | 21 % | -27,6 |
| meneurs | 6181 | 907 | -1,196 % | -0,075 % | 1,124 % | 19 % | -29,2 |

## Erreurs : ce que les trades perdants ont en commun

Un trade perd de deux façons : le cours part dans le mauvais sens, ou dans le bon mais de moins que l'écart payé à l'entrée. Chaque idée a son miroir, qui fait l'inverse au même instant : quand l'une part dans le mauvais sens, l'autre part dans le bon, et paie le même écart. Faire le contraire d'un trade perdant est donc déjà noté dans ces tableaux.

| Écart du marché | Trades | Perdants | Partis dans le mauvais sens | Bon sens, gain mangé par l'écart | Mouvement médian attrapé | Écart médian payé |
|---|---:|---:|---:|---:|---:|---:|
| 0,05 à 0,5 % | 8918 | 6428 (72 %) | 4854 | 1574 (24 % des perdants) | 0,404 % | 0,377 % |
| 0,5 à 1 % | 12816 | 9750 (76 %) | 6754 | 2996 (31 % des perdants) | 0,759 % | 0,887 % |
| plus de 1 % | 7922 | 6102 (77 %) | 4177 | 1925 (32 % des perdants) | 1,155 % | 1,025 % |

### Contextes où une idée gagne

Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : écart achat-vente, moment de la journée, mouvement face à l'écart, mouvement face à l'habituel, sens du jour. Les cases sont choisies sur la première moitié de la période (net positif, t de 2,0 ou plus), puis vérifiées sur la seconde, que le choix n'a pas vue. Sur 208 cases jugées, 0 sont choisies, pour environ 5,2 attendues par hasard. 0 gagnent encore nettement sur la seconde moitié, pour environ 0,0 attendues par hasard.

Aucune case choisie.

## Parcours : ce que les trades ont valu en route

« Jamais gagnant » : le trade n'a à aucun moment couvert son écart, l'entrée était mauvaise. « Gain rendu » : il a été gagnant puis a fini perdant, la sortie est en cause. Même au hasard une partie des trades rend son gain, et le miroir d'une idée a le rapport inverse. Le rapport entre le meilleur et le pire moment dit de quel côté penchent les entrées : 1 si elles ne disent rien. Il se lit avant frais et ne suffit pas : seul le net tranche.

| Idée | Trades | Perdants | dont jamais gagnants | dont gain rendu | Gardé par les gagnants | Meilleur moment | Pire moment | Rapport |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cassure | 137 | 72 % | 41 % | 31 % | 73 % | +1,669 % | -2,566 % | 0,65 |
| contre-btc | 1 | 100 % | 0 % | 100 % | nan % | +0,577 % | -0,692 % | 0,83 |
| ecart-retour | 1208 | 84 % | 71 % | 13 % | 80 % | +0,975 % | -1,020 % | 0,96 |
| ecart-suivi | 1208 | 83 % | 74 % | 9 % | 84 % | +1,020 % | -0,975 % | 1,05 |
| elan-15 | 1373 | 72 % | 42 % | 30 % | 67 % | +1,856 % | -1,819 % | 1,02 |
| elan-5 | 1135 | 70 % | 43 % | 27 % | 76 % | +1,679 % | -1,745 % | 0,96 |
| elan-60 | 822 | 72 % | 41 % | 32 % | 70 % | +2,138 % | -2,131 % | 1,00 |
| fausse-cassure | 137 | 46 % | 26 % | 20 % | 76 % | +2,566 % | -1,669 % | 1,54 |
| lent-elan-240 | 236 | 78 % | 35 % | 43 % | 66 % | +3,149 % | -3,785 % | 0,83 |
| lent-elan-60 | 201 | 69 % | 36 % | 33 % | 69 % | +3,892 % | -3,499 % | 1,11 |
| lent-retour-240 | 236 | 51 % | 20 % | 31 % | 73 % | +3,785 % | -3,149 % | 1,20 |
| lent-retour-60 | 201 | 57 % | 26 % | 31 % | 76 % | +3,499 % | -3,892 % | 0,90 |
| meneurs | 9515 | 78 % | 60 % | 18 % | 78 % | +0,950 % | -0,954 % | 1,00 |
| rare-elan-15 | 200 | 74 % | 39 % | 34 % | 66 % | +3,996 % | -3,895 % | 1,03 |
| rare-retour-15 | 200 | 55 % | 30 % | 25 % | 82 % | +3,895 % | -3,996 % | 0,97 |
| rattrapage | 9515 | 78 % | 58 % | 19 % | 80 % | +0,954 % | -0,950 % | 1,00 |
| retour-15 | 1373 | 62 % | 36 % | 25 % | 81 % | +1,819 % | -1,856 % | 0,98 |
| retour-5 | 1135 | 60 % | 34 % | 26 % | 82 % | +1,745 % | -1,679 % | 1,04 |
| retour-60 | 822 | 62 % | 35 % | 27 % | 79 % | +2,131 % | -2,138 % | 1,00 |
| sillage-btc | 1 | 100 % | 0 % | 100 % | nan % | +0,692 % | -0,577 % | 1,20 |
| toutes les idées | 29656 | 75 % | 54 % | 21 % | 77 % | +1,290 % | -1,290 % | 1,00 |

## Adaptation : ce qu'apprendre des trades passés aurait donné

Chaque jour est joué avec ce qu'on savait le matin même, d'après les seuls trades déjà clos. « Leçons » prévoit le gain de chaque trade d'après son idée, sa classe et son contexte, et ne garde que ceux dont le gain prévu dépasse l'écart. Chaque idée ayant son miroir, choisir au hasard donne un brut nul : un brut nettement positif veut dire que les leçons devinent le sens, un net qui remonte avec un brut nul qu'elles évitent seulement les marchés chers. Le t compte un essai par jour.

| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tout prendre | 29496 | -0,886 % | -51,6 | +0,000 % | -0,9 | 0,885 % | 25 % | -0,850 % | -0,924 % |
| Sauter les cases « à couper » | 5672 | -0,637 % | -2,8 | +0,163 % | +2,3 | 0,808 % | 35 % | -0,666 % | -0,568 % |
| Seulement les cases « à confirmer » | 0 | | | | | | | | |
| Leçons : gain prévu au-dessus de l'écart | 345 | +0,196 % | +0,2 | +0,610 % | +1,2 | 0,413 % | 57 % | -0,140 % | +0,419 % |

Les mêmes trades rangés du pire au meilleur gain net prévu, en cinq parts égales. Si la prévision sait classer, le net réel monte de haut en bas.

| Net prévu | Net réel | Brut prévu | Brut réel | Écart moyen | Trades |
|---:|---:|---:|---:|---:|---:|
| -1,983 % | -1,865 % | -0,210 % | -0,147 % | 1,774 % | 5900 |
| -0,983 % | -1,015 % | -0,001 % | -0,030 % | 0,982 % | 5899 |
| -0,727 % | -0,798 % | +0,088 % | +0,020 % | 0,815 % | 5899 |
| -0,488 % | -0,474 % | +0,029 % | +0,068 % | 0,517 % | 5899 |
| -0,243 % | -0,279 % | +0,094 % | +0,090 % | 0,337 % | 5899 |
