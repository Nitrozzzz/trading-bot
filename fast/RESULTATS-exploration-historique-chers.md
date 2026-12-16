# Exploration : les idées rejouées sur l'historique

Du 15/09/2026 au 15/12/2026, cours à la minute de 100 marchés (AIRS, ALGOUSD, AMS1, ANDE, AREC, ARKMUSD, ARKO, ARQT, ARWR, ARYN, ASRUSD, ATEX, ATT.L, BAYN, BCSF, BGSGB, BIGC, BLNE, BODENUSD, BTCUSD, CAKEUSD, CARD, CCOI, CHN, CLN, COCO, CROUSD, DENTUSD, DIDAE, DOW, ENAUSD, ENOG, ENSUSD, ETCUSD, ETHWUSD, EWTX, FDMT, FFAI, FLOWUSD, FSTR, GLMRUSD, GMXUSD, HYMC, IOTAUSD, JBLU, JOUT, JTOUSD, JUPUSD, JUVUSD, KODK, LAZIOUSD, LITUSD, LPTUSD, MEWUSD, MLP, MNTUSD, MORN, MUX, NWPX, NXST, OCEANUSD, OXB, OXIG, PBF, PCT, PFSI, PONDUSD, POPCATUSD, PUFFERUSD, QNTUSD, RDDT, ROAD, SGBUSD, SHOO, SNEX, SPELLUSD, STGUSD, STRKUSD, SYNUSD, TAOUSD, TGA, TIAUSD, TLS, TRACUSD, TRGP, TTMI, U, UMAUSD, UPST, UVSP, VC, VCYT, VIRT, W, WHG, WIL, WIXGB, WOOUSD, ZECUSD, ZROUSD) : 29664 trades.

Même code que l'explorateur en direct : mêmes idées, mêmes seuils, achat au prix vendeur et vente au prix acheteur (écart payé), journée de 8 h à 22 h 10 à Paris, tout fermé le soir. Ce n'est pas un ordre passé : l'écart entre prix noté et prix servi n'y est pas.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. « À confirmer » : t de 2,0 ou plus. Avec 36 cases, une ou deux passent ce seuil par hasard. Une case n'est crédible que si ses deux moitiés de période sont positives.

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | 1re moitié | 2e moitié | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lent-elan-240, crypto | 6 | 6 | +0,544 % | +0,623 % | 0,079 % | 67 % | +1,5 | -4,180 % | -1,333 % | trop tôt |
| elan-60, crypto | 18 | 18 | +0,481 % | +0,550 % | 0,069 % | 61 % | +1,2 | -1,928 % | -1,779 % | trop tôt |
| elan-15, crypto | 57 | 57 | +0,096 % | +0,168 % | 0,072 % | 42 % | +0,6 | -1,664 % | -1,801 % | rien de net |
| rare-retour-15, actions | 14 | 14 | +0,170 % | +0,570 % | 0,413 % | 50 % | +0,4 | -0,528 % | +0,658 % | trop tôt |
| lent-retour-60, crypto | 4 | 4 | +0,244 % | +0,315 % | 0,071 % | 50 % | +0,3 | +1,199 % | -3,595 % | trop tôt |
| rare-elan-15, crypto | 3 | 3 | +0,090 % | +0,165 % | 0,075 % | 33 % | +0,2 | -2,775 % | -2,011 % | trop tôt |
| cassure, crypto | 38 | 38 | -0,001 % | +0,069 % | 0,070 % | 34 % | -0,0 | -1,880 % | -1,847 % | rien de net |
| fausse-cassure, actions | 13 | 13 | -0,063 % | +0,324 % | 0,380 % | 46 % | -0,1 | -0,432 % | -1,305 % | trop tôt |
| lent-retour-240, actions | 65 | 48 | -0,134 % | +0,444 % | 0,392 % | 49 % | -0,4 | -0,408 % | +0,041 % | rien de net |
| lent-retour-60, actions | 40 | 30 | -0,267 % | +0,122 % | 0,401 % | 42 % | -0,4 | -0,796 % | -0,760 % | rien de net |
| lent-elan-60, crypto | 4 | 4 | -0,386 % | -0,315 % | 0,071 % | 50 % | -0,5 | -4,516 % | -0,182 % | trop tôt |
| rare-retour-15, crypto | 3 | 3 | -0,241 % | -0,165 % | 0,075 % | 67 % | -0,6 | +0,069 % | -1,066 % | trop tôt |
| elan-5, crypto | 126 | 126 | -0,061 % | +0,016 % | 0,073 % | 33 % | -0,8 | -1,359 % | -1,375 % | rien de net |
| fausse-cassure, crypto | 38 | 38 | -0,138 % | -0,069 % | 0,070 % | 61 % | -1,0 | +0,368 % | +0,030 % | rien de net |
| retour-5, crypto | 126 | 126 | -0,093 % | -0,016 % | 0,073 % | 53 % | -1,3 | -0,342 % | -0,417 % | rien de net |
| retour-5, actions | 262 | 189 | -0,366 % | +0,080 % | 0,386 % | 34 % | -1,4 | -0,593 % | -0,828 % | rien de net |
| retour-60, crypto | 18 | 18 | -0,619 % | -0,550 % | 0,069 % | 33 % | -1,5 | -0,475 % | -0,693 % | trop tôt |
| cassure, actions | 13 | 13 | -0,710 % | -0,324 % | 0,380 % | 31 % | -1,6 | -0,647 % | +0,119 % | trop tôt |
| retour-15, crypto | 57 | 57 | -0,240 % | -0,168 % | 0,072 % | 53 % | -1,6 | -0,338 % | -0,335 % | rien de net |
| lent-retour-240, crypto | 6 | 6 | -0,701 % | -0,623 % | 0,079 % | 33 % | -1,9 | +0,749 % | -1,834 % | trop tôt |
| rare-elan-15, actions | 14 | 14 | -0,969 % | -0,570 % | 0,413 % | 36 % | -2,1 | -0,904 % | -2,613 % | trop tôt |
| ecart-suivi, actions | 93 | 91 | -0,414 % | +0,124 % | 0,417 % | 20 % | -2,2 | -1,003 % | -0,894 % | à couper |
| lent-elan-60, actions | 40 | 30 | -0,511 % | -0,122 % | 0,401 % | 30 % | -2,2 | -0,379 % | -0,800 % | à couper |
| retour-60, actions | 143 | 99 | -0,454 % | -0,049 % | 0,396 % | 37 % | -2,2 | -0,490 % | -0,558 % | à couper |
| rattrapage, crypto | 442 | 440 | -0,080 % | -0,002 % | 0,077 % | 42 % | -2,2 | -1,004 % | -1,029 % | à couper |
| meneurs, crypto | 442 | 440 | -0,077 % | +0,002 % | 0,077 % | 43 % | -2,2 | -1,305 % | -1,203 % | à couper |
| elan-60, actions | 143 | 99 | -0,356 % | +0,049 % | 0,396 % | 36 % | -2,5 | -0,699 % | -0,859 % | à couper |
| retour-15, actions | 243 | 173 | -0,364 % | +0,046 % | 0,390 % | 35 % | -3,1 | -0,653 % | -0,699 % | à couper |
| elan-5, actions | 262 | 189 | -0,527 % | -0,080 % | 0,386 % | 32 % | -3,1 | -0,602 % | -0,782 % | à couper |
| ecart-retour, actions | 93 | 91 | -0,662 % | -0,124 % | 0,417 % | 22 % | -3,2 | -0,942 % | -1,414 % | à couper |
| elan-15, actions | 243 | 173 | -0,456 % | -0,046 % | 0,390 % | 34 % | -4,4 | -0,536 % | -0,806 % | à couper |
| lent-elan-240, actions | 65 | 48 | -1,022 % | -0,444 % | 0,392 % | 22 % | -5,5 | -0,779 % | -1,498 % | à couper |
| meneurs, actions | 2892 | 808 | -0,399 % | +0,027 % | 0,388 % | 24 % | -21,7 | -0,584 % | -0,725 % | à couper |
| rattrapage, actions | 2892 | 808 | -0,454 % | -0,027 % | 0,388 % | 21 % | -27,1 | -0,623 % | -0,750 % | à couper |
| contre-btc, crypto | 1 | 1 | -1,386 % | -0,692 % | 0,231 % | 0 % | n. d. | -1,386 % | n. d. % | trop tôt |
| sillage-btc, crypto | 1 | 1 | +0,000 % | +0,692 % | 0,231 % | 0 % | n. d. | +0,000 % | n. d. % | trop tôt |

## Par idée, toutes classes confondues

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t |
|---|---:|---:|---:|---:|---:|---:|---:|
| rare-retour-15 | 17 | 16 | +0,097 % | +0,440 % | 0,354 % | 53 % | +0,5 |
| lent-retour-60 | 44 | 33 | -0,221 % | +0,139 % | 0,371 % | 43 % | -0,2 |
| fausse-cassure | 51 | 50 | -0,119 % | +0,031 % | 0,149 % | 57 % | -0,6 |
| lent-retour-240 | 71 | 54 | -0,182 % | +0,354 % | 0,365 % | 48 % | -0,7 |
| cassure | 51 | 50 | -0,182 % | -0,031 % | 0,149 % | 33 % | -1,3 |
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
| fausse-cassure | 90 | 81 | -0,016 % | +1,116 % | 1,165 % | 47 % | +0,4 |
| rare-retour-15 | 183 | 147 | -0,216 % | +1,060 % | 1,328 % | 44 % | -0,4 |
| lent-retour-240 | 165 | 117 | -0,315 % | +1,142 % | 1,486 % | 50 % | -0,4 |
| retour-60 | 661 | 326 | -0,574 % | +0,502 % | 1,111 % | 38 % | -0,6 |
| lent-retour-60 | 157 | 120 | -1,065 % | +0,310 % | 1,425 % | 43 % | -1,3 |
| retour-15 | 1073 | 590 | -0,580 % | +0,391 % | 1,000 % | 38 % | -2,1 |
| lent-elan-60 | 157 | 120 | -1,661 % | -0,310 % | 1,425 % | 31 % | -2,3 |
| retour-5 | 747 | 525 | -0,702 % | +0,315 % | 1,030 % | 40 % | -2,5 |
| rare-elan-15 | 183 | 147 | -2,315 % | -1,060 % | 1,328 % | 26 % | -3,1 |
| lent-elan-240 | 165 | 117 | -2,569 % | -1,142 % | 1,486 % | 21 % | -3,1 |
| cassure | 90 | 81 | -2,239 % | -1,116 % | 1,165 % | 27 % | -4,4 |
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
| 0,05 à 0,5 % | 8920 | 6429 (72 %) | 4855 | 1574 (24 % des perdants) | 0,404 % | 0,377 % |
| 0,5 à 1 % | 12822 | 9753 (76 %) | 6757 | 2996 (31 % des perdants) | 0,760 % | 0,887 % |
| plus de 1 % | 7922 | 6106 (77 %) | 4177 | 1929 (32 % des perdants) | 1,147 % | 1,025 % |

### Contextes où une idée gagne

Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : écart achat-vente, moment de la journée, mouvement face à l'écart, mouvement face à l'habituel, sens du jour. Les cases sont choisies sur la première moitié de la période (net positif, t de 2,0 ou plus), puis vérifiées sur la seconde, que le choix n'a pas vue. Sur 208 cases jugées, 0 sont choisies, pour environ 5,2 attendues par hasard. 0 gagnent encore nettement sur la seconde moitié, pour environ 0,0 attendues par hasard.

Aucune case choisie.
