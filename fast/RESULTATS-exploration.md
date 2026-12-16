# Exploration : ce que donnent les idées

Du 10/12/2026 13:03 au 16/12/2026 02:11 (heure de Paris) : 16744 trades sur 1866 marchés, 1043 passés en ordres réels sur le compte démo.

398 de ces trades ont été pris sur une cotation figée (achat = vente, écart nul) : ce prix ne se traitait pas, ils sont écartés des tableaux. Les ordres réels passés ainsi restent dans le tableau des ordres réels.

Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant 30 essais. « À couper » : t de -2,0 ou moins. « À confirmer » : t de 2,0 ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.

Deux bilans séparés : les marchés courants (0,5 % d'écart achat-vente au plus au moment du trade) et les marchés chers (au-dessus). Sur un marché cher, l'écart payé à chaque aller-retour dépasse souvent le mouvement attendu : les mélanger ferait couper une idée pour le seul coût de ces marchés.

## Par explorateur

Chaque idée appartient à un explorateur, qui regarde le marché sous un angle : Réaction (mouvements brusques de quelques minutes), Patience (mouvements plus rares, tenus plus longtemps), Horloge (heure de la journée), Liens (un marché qui en entraîne d'autres), Niveaux (creux et sommets des jours passés). Chaque idée ayant son miroir, le résultat moyen d'un explorateur ne dit rien : il vaut l'écart payé. Ce qui compte, c'est le mouvement que ses trades attrapent face à cet écart, et ce que montrent ses cases (idée et classe d'actifs).

| Explorateur | Idées | Trades | Mouvement moyen | Écart moyen | Cases jugées | À confirmer | À couper | Meilleure case |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Réaction | 12 | 9030 | 0,639 % | 0,243 % | 30 | 0 | 17 | cassure, indices : +0,052 %, t +1,3 |
| Horloge | 4 | 64 | 0,568 % | 0,084 % | 0 | 0 | 0 |  |
| Liens | 10 | 204 | 0,554 % | 0,305 % | 0 | 0 | 0 |  |
| Niveaux | 4 | 8 | 0,245 % | 0,014 % | 0 | 0 | 0 |  |
| Patience | 6 | 646 | 1,305 % | 0,315 % | 0 | 0 | 0 |  |
| Patience, marchés chers | 6 | 702 | 3,369 % | 1,333 % | 2 | 1 | 1 | rare-retour-15, crypto : +2,501 %, t +2,9 |
| Réaction, marchés chers | 12 | 5692 | 2,247 % | 1,440 % | 20 | 0 | 14 | retour-60, crypto : +1,071 %, t +2,0 |

## Par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| europe-9h05-achat | 8 | 2 | +0,015 % | +0,028 % | 0,013 % | 62 % | +1,8 | trop tôt |
| contre-euro | 3 | 3 | +0,058 % | +0,068 % | 0,009 % | 67 % | +1,5 | trop tôt |
| creux-reprise | 2 | 2 | +0,115 % | +0,129 % | 0,014 % | 50 % | +0,5 | trop tôt |
| us-15h35-vente | 24 | 2 | +0,218 % | +0,321 % | 0,108 % | 62 % | +0,4 | trop tôt |
| sillage-dax | 3 | 2 | +0,151 % | +0,162 % | 0,013 % | 67 % | +0,2 | trop tôt |
| creux-ordre | 2 | 2 | +0,050 % | +0,064 % | 0,014 % | 50 % | +0,1 | trop tôt |
| lent-elan-60 | 80 | 11 | -0,350 % | -0,051 % | 0,316 % | 38 % | -0,0 | trop tôt |
| creux-reprise-suivi | 2 | 2 | -0,047 % | -0,033 % | 0,014 % | 50 % | -0,2 | trop tôt |
| contre-dax | 3 | 2 | -0,173 % | -0,162 % | 0,013 % | 33 % | -0,2 | trop tôt |
| us-15h35-achat | 24 | 2 | -0,423 % | -0,321 % | 0,108 % | 33 % | -0,8 | trop tôt |
| contre-us500 | 40 | 12 | -0,229 % | -0,128 % | 0,098 % | 32 % | -0,8 | trop tôt |
| sillage-us500 | 40 | 12 | +0,027 % | +0,128 % | 0,098 % | 55 % | -1,0 | trop tôt |
| creux-ordre-suivi | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| lent-retour-60 | 80 | 11 | -0,248 % | +0,051 % | 0,316 % | 45 % | -1,2 | trop tôt |
| cassure | 313 | 110 | -0,204 % | -0,038 % | 0,140 % | 38 % | -1,2 | rien de net |
| rare-retour-15 | 114 | 15 | -0,145 % | +0,154 % | 0,321 % | 46 % | -1,2 | trop tôt |
| lent-elan-240 | 129 | 25 | -0,752 % | -0,274 % | 0,308 % | 41 % | -1,5 | trop tôt |
| ecart-retour | 56 | 18 | -0,359 % | -0,028 % | 0,341 % | 30 % | -1,5 | trop tôt |
| ecart-suivi | 56 | 18 | -0,302 % | +0,028 % | 0,341 % | 32 % | -1,8 | trop tôt |
| fausse-cassure | 313 | 110 | -0,129 % | +0,038 % | 0,140 % | 45 % | -1,9 | rien de net |
| sillage-euro | 3 | 3 | -0,077 % | -0,068 % | 0,009 % | 0 % | -1,9 | trop tôt |
| retour-60 | 478 | 69 | -0,226 % | +0,076 % | 0,306 % | 38 % | -2,1 | à couper |
| contre-btc | 54 | 15 | -0,662 % | -0,175 % | 0,486 % | 20 % | -2,7 | trop tôt |
| sillage-btc | 54 | 15 | -0,313 % | +0,175 % | 0,486 % | 31 % | -2,8 | trop tôt |
| lent-retour-240 | 129 | 25 | -0,204 % | +0,274 % | 0,308 % | 36 % | -3,0 | trop tôt |
| elan-15 | 1194 | 157 | -0,280 % | -0,006 % | 0,267 % | 35 % | -3,2 | à couper |
| elan-60 | 478 | 69 | -0,377 % | -0,076 % | 0,306 % | 34 % | -4,0 | à couper |
| contre-or | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| retour-5 | 1504 | 200 | -0,185 % | +0,046 % | 0,213 % | 43 % | -4,5 | à couper |
| europe-9h05-vente | 8 | 2 | -0,041 % | -0,028 % | 0,013 % | 38 % | -4,8 | trop tôt |
| rare-elan-15 | 114 | 15 | -0,454 % | -0,154 % | 0,321 % | 34 % | -4,8 | trop tôt |
| retour-15 | 1194 | 157 | -0,269 % | +0,005 % | 0,267 % | 37 % | -5,4 | à couper |
| rattrapage | 970 | 97 | -0,245 % | +0,019 % | 0,254 % | 32 % | -7,5 | à couper |
| elan-5 | 1504 | 200 | -0,277 % | -0,046 % | 0,213 % | 32 % | -7,5 | à couper |
| meneurs | 970 | 97 | -0,284 % | -0,019 % | 0,254 % | 32 % | -9,3 | à couper |
| sillage-or | 2 | 2 | -0,679 % | -0,219 % | 0,460 % | 0 % | -11,2 | trop tôt |

## Par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| lent-elan-240, devises | 5 | 3 | +0,104 % | +0,132 % | 0,032 % | 80 % | +2,5 | trop tôt |
| rare-retour-15, matières premières | 4 | 2 | +0,893 % | +1,043 % | 0,150 % | 100 % | +1,8 | trop tôt |
| europe-9h05-achat, indices | 8 | 2 | +0,015 % | +0,028 % | 0,013 % | 62 % | +1,8 | trop tôt |
| retour-60, crypto | 12 | 4 | +0,460 % | +0,799 % | 0,339 % | 83 % | +1,8 | trop tôt |
| retour-60, matières premières | 14 | 9 | +0,434 % | +0,570 % | 0,140 % | 64 % | +1,6 | trop tôt |
| contre-euro, devises | 3 | 3 | +0,058 % | +0,068 % | 0,009 % | 67 % | +1,5 | trop tôt |
| lent-retour-60, matières premières | 4 | 3 | +0,621 % | +0,771 % | 0,150 % | 75 % | +1,4 | trop tôt |
| cassure, indices | 64 | 35 | +0,052 % | +0,066 % | 0,013 % | 53 % | +1,3 | rien de net |
| fausse-cassure, matières premières | 38 | 33 | +0,151 % | +0,229 % | 0,078 % | 50 % | +1,2 | rien de net |
| fausse-cassure, crypto | 13 | 8 | +0,145 % | +0,376 % | 0,231 % | 54 % | +1,2 | trop tôt |
| retour-15, crypto | 39 | 17 | +0,087 % | +0,408 % | 0,321 % | 64 % | +1,0 | trop tôt |
| us-15h35-vente, indices | 8 | 2 | +0,324 % | +0,333 % | 0,009 % | 50 % | +0,7 | trop tôt |
| lent-elan-240, matières premières | 3 | 2 | +0,024 % | +0,213 % | 0,198 % | 67 % | +0,5 | trop tôt |
| sillage-us500, indices | 15 | 6 | +0,136 % | +0,149 % | 0,013 % | 73 % | +0,5 | trop tôt |
| creux-reprise, matières premières | 2 | 2 | +0,115 % | +0,129 % | 0,014 % | 50 % | +0,5 | trop tôt |
| retour-60, devises | 35 | 16 | +0,033 % | +0,053 % | 0,023 % | 54 % | +0,3 | trop tôt |
| rattrapage, indices | 90 | 36 | +0,013 % | +0,045 % | 0,032 % | 37 % | +0,3 | rien de net |
| us-15h35-vente, actions | 16 | 2 | +0,164 % | +0,314 % | 0,157 % | 69 % | +0,3 | trop tôt |
| sillage-dax, indices | 3 | 2 | +0,151 % | +0,162 % | 0,013 % | 67 % | +0,2 | trop tôt |
| elan-15, indices | 31 | 18 | -0,178 % | -0,153 % | 0,026 % | 45 % | +0,2 | trop tôt |
| creux-ordre, matières premières | 2 | 2 | +0,050 % | +0,064 % | 0,014 % | 50 % | +0,1 | trop tôt |
| lent-elan-240, indices | 2 | 2 | +0,034 % | +0,051 % | 0,017 % | 50 % | +0,1 | trop tôt |
| lent-elan-60, actions | 70 | 10 | -0,338 % | -0,007 % | 0,351 % | 43 % | +0,1 | trop tôt |
| retour-15, matières premières | 36 | 24 | -0,005 % | +0,130 % | 0,136 % | 33 % | +0,1 | trop tôt |
| elan-5, indices | 75 | 32 | +0,038 % | +0,062 % | 0,024 % | 55 % | +0,0 | rien de net |
| fausse-cassure, devises | 72 | 41 | -0,011 % | +0,003 % | 0,013 % | 53 % | +0,0 | rien de net |
| retour-60, indices | 4 | 4 | -0,022 % | +0,008 % | 0,029 % | 25 % | -0,1 | trop tôt |
| elan-60, indices | 4 | 4 | -0,037 % | -0,008 % | 0,029 % | 50 % | -0,2 | trop tôt |
| retour-15, devises | 177 | 43 | -0,026 % | -0,006 % | 0,021 % | 50 % | -0,2 | rien de net |
| creux-reprise-suivi, matières premières | 2 | 2 | -0,047 % | -0,033 % | 0,014 % | 50 % | -0,2 | trop tôt |
| contre-dax, indices | 3 | 2 | -0,173 % | -0,162 % | 0,013 % | 33 % | -0,2 | trop tôt |
| lent-retour-240, indices | 2 | 2 | -0,069 % | -0,051 % | 0,017 % | 50 % | -0,2 | trop tôt |
| retour-5, devises | 357 | 76 | -0,001 % | +0,018 % | 0,019 % | 56 % | -0,4 | rien de net |
| retour-5, matières premières | 87 | 53 | -0,018 % | +0,091 % | 0,110 % | 47 % | -0,4 | rien de net |
| us-15h35-achat, indices | 8 | 2 | -0,342 % | -0,333 % | 0,009 % | 50 % | -0,7 | trop tôt |
| retour-15, indices | 31 | 18 | +0,127 % | +0,153 % | 0,026 % | 45 % | -0,7 | trop tôt |
| contre-us500, indices | 15 | 6 | -0,162 % | -0,149 % | 0,013 % | 27 % | -0,7 | trop tôt |
| us-15h35-achat, actions | 16 | 2 | -0,464 % | -0,314 % | 0,157 % | 25 % | -0,8 | trop tôt |
| cassure, actions | 126 | 51 | -0,370 % | -0,018 % | 0,285 % | 35 % | -1,0 | rien de net |
| contre-us500, actions | 25 | 12 | -0,270 % | -0,116 % | 0,149 % | 36 % | -1,0 | trop tôt |
| sillage-us500, actions | 25 | 12 | -0,038 % | +0,116 % | 0,149 % | 44 % | -1,0 | trop tôt |
| creux-ordre-suivi, matières premières | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| elan-5, crypto | 42 | 23 | -0,205 % | +0,028 % | 0,233 % | 38 % | -1,1 | trop tôt |
| elan-15, devises | 177 | 43 | -0,014 % | +0,006 % | 0,021 % | 41 % | -1,3 | rien de net |
| lent-retour-60, actions | 70 | 10 | -0,324 % | +0,007 % | 0,351 % | 43 % | -1,4 | trop tôt |
| ecart-retour, actions | 56 | 18 | -0,359 % | -0,028 % | 0,341 % | 30 % | -1,5 | trop tôt |
| lent-elan-240, actions | 119 | 18 | -0,821 % | -0,309 % | 0,328 % | 39 % | -1,6 | trop tôt |
| retour-5, indices | 75 | 32 | -0,087 % | -0,062 % | 0,024 % | 39 % | -1,7 | rien de net |
| ecart-suivi, actions | 56 | 18 | -0,302 % | +0,028 % | 0,341 % | 32 % | -1,8 | trop tôt |
| rare-retour-15, actions | 103 | 13 | -0,208 % | +0,114 % | 0,346 % | 42 % | -1,9 | trop tôt |
| retour-5, crypto | 42 | 23 | -0,261 % | -0,028 % | 0,233 % | 43 % | -1,9 | trop tôt |
| fausse-cassure, indices | 64 | 35 | -0,080 % | -0,066 % | 0,013 % | 39 % | -1,9 | rien de net |
| sillage-euro, devises | 3 | 3 | -0,077 % | -0,068 % | 0,009 % | 0 % | -1,9 | trop tôt |
| lent-retour-240, matières premières | 3 | 2 | -0,401 % | -0,213 % | 0,198 % | 33 % | -2,0 | trop tôt |
| cassure, devises | 72 | 41 | -0,016 % | -0,003 % | 0,013 % | 35 % | -2,0 | rien de net |
| meneurs, indices | 90 | 36 | -0,078 % | -0,045 % | 0,032 % | 47 % | -2,0 | à couper |
| elan-15, matières premières | 36 | 24 | -0,265 % | -0,130 % | 0,136 % | 28 % | -2,2 | trop tôt |
| fausse-cassure, actions | 126 | 51 | -0,334 % | +0,018 % | 0,285 % | 42 % | -2,3 | à couper |
| cassure, matières premières | 38 | 33 | -0,306 % | -0,229 % | 0,078 % | 34 % | -2,3 | à couper |
| elan-15, actions | 911 | 123 | -0,316 % | +0,019 % | 0,326 % | 35 % | -2,4 | à couper |
| lent-elan-60, matières premières | 4 | 3 | -0,921 % | -0,771 % | 0,150 % | 0 % | -2,4 | trop tôt |
| elan-60, matières premières | 14 | 9 | -0,707 % | -0,570 % | 0,140 % | 21 % | -2,5 | trop tôt |
| rare-elan-15, matières premières | 4 | 2 | -1,192 % | -1,043 % | 0,150 % | 0 % | -2,5 | trop tôt |
| elan-60, devises | 35 | 16 | -0,074 % | -0,053 % | 0,023 % | 9 % | -2,6 | trop tôt |
| contre-btc, crypto | 54 | 15 | -0,662 % | -0,175 % | 0,486 % | 20 % | -2,7 | trop tôt |
| sillage-btc, crypto | 54 | 15 | -0,313 % | +0,175 % | 0,486 % | 31 % | -2,8 | trop tôt |
| lent-retour-240, actions | 119 | 18 | -0,203 % | +0,309 % | 0,328 % | 38 % | -2,8 | trop tôt |
| elan-5, matières premières | 87 | 53 | -0,201 % | -0,091 % | 0,110 % | 36 % | -2,9 | à couper |
| rattrapage, devises | 62 | 18 | -0,092 % | +0,008 % | 0,096 % | 27 % | -2,9 | trop tôt |
| elan-60, actions | 413 | 51 | -0,373 % | -0,040 % | 0,337 % | 37 % | -3,0 | à couper |
| elan-60, crypto | 12 | 4 | -1,138 % | -0,799 % | 0,339 % | 0 % | -3,0 | trop tôt |
| meneurs, matières premières | 256 | 62 | -0,124 % | +0,013 % | 0,137 % | 38 % | -3,2 | à couper |
| cassure, crypto | 13 | 8 | -0,607 % | -0,376 % | 0,231 % | 15 % | -3,2 | trop tôt |
| rare-elan-15, actions | 103 | 13 | -0,436 % | -0,114 % | 0,346 % | 38 % | -3,4 | trop tôt |
| meneurs, devises | 62 | 18 | -0,108 % | -0,008 % | 0,096 % | 24 % | -3,5 | trop tôt |
| lent-retour-240, devises | 5 | 3 | -0,160 % | -0,132 % | 0,032 % | 0 % | -3,6 | trop tôt |
| rattrapage, matières premières | 256 | 62 | -0,151 % | -0,013 % | 0,137 % | 35 % | -3,7 | à couper |
| elan-5, devises | 357 | 76 | -0,037 % | -0,018 % | 0,019 % | 33 % | -3,7 | à couper |
| contre-or, matières premières | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| meneurs, actions | 327 | 69 | -0,348 % | +0,037 % | 0,356 % | 30 % | -4,4 | à couper |
| rattrapage, crypto | 235 | 90 | -0,241 % | +0,126 % | 0,366 % | 33 % | -4,5 | à couper |
| europe-9h05-vente, indices | 8 | 2 | -0,041 % | -0,028 % | 0,013 % | 38 % | -4,8 | trop tôt |
| retour-60, actions | 413 | 51 | -0,292 % | +0,040 % | 0,337 % | 35 % | -4,9 | à couper |
| retour-5, actions | 943 | 145 | -0,274 % | +0,065 % | 0,311 % | 39 % | -5,0 | à couper |
| elan-15, crypto | 39 | 17 | -0,730 % | -0,408 % | 0,321 % | 8 % | -5,2 | trop tôt |
| rattrapage, actions | 327 | 69 | -0,422 % | -0,037 % | 0,356 % | 28 % | -5,3 | à couper |
| retour-15, actions | 911 | 123 | -0,355 % | -0,021 % | 0,326 % | 33 % | -6,1 | à couper |
| elan-5, actions | 943 | 145 | -0,404 % | -0,065 % | 0,311 % | 29 % | -7,8 | à couper |
| meneurs, crypto | 235 | 90 | -0,493 % | -0,126 % | 0,366 % | 25 % | -8,5 | à couper |
| sillage-or, matières premières | 2 | 2 | -0,679 % | -0,219 % | 0,460 % | 0 % | -11,2 | trop tôt |
| lent-elan-60, devises | 6 | 1 | -0,112 % | -0,087 % | 0,026 % | 0 % | n. d. | trop tôt |
| lent-retour-60, devises | 6 | 1 | +0,063 % | +0,087 % | 0,026 % | 50 % | n. d. | trop tôt |
| rare-elan-15, crypto | 2 | 1 | -0,813 % | -0,703 % | 0,110 % | 0 % | n. d. | trop tôt |
| rare-elan-15, devises | 5 | 1 | -0,081 % | -0,054 % | 0,028 % | 0 % | n. d. | trop tôt |
| rare-retour-15, crypto | 2 | 1 | +0,593 % | +0,703 % | 0,110 % | 100 % | n. d. | trop tôt |
| rare-retour-15, devises | 5 | 1 | +0,028 % | +0,054 % | 0,028 % | 60 % | n. d. | trop tôt |

## Marchés chers (écart de plus de 0,5 %) : par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15 | 140 | 55 | +0,699 % | +1,912 % | 1,278 % | 51 % | +3,0 | à confirmer |
| lent-retour-60 | 103 | 42 | +0,172 % | +1,573 % | 1,479 % | 45 % | +1,8 | rien de net |
| retour-60 | 458 | 134 | -0,184 % | +1,003 % | 1,223 % | 40 % | +1,6 | rien de net |
| lent-retour-240 | 108 | 44 | +0,178 % | +1,572 % | 1,264 % | 52 % | +1,2 | rien de net |
| retour-15 | 780 | 197 | -0,233 % | +0,783 % | 1,023 % | 40 % | +0,4 | rien de net |
| ecart-suivi | 45 | 14 | -0,414 % | +0,906 % | 1,585 % | 31 % | -0,7 | trop tôt |
| ecart-retour | 45 | 14 | -2,221 % | -0,906 % | 1,585 % | 22 % | -1,3 | trop tôt |
| retour-5 | 646 | 195 | -0,695 % | +0,341 % | 1,004 % | 38 % | -2,8 | à couper |
| fausse-cassure | 126 | 83 | -0,772 % | +0,644 % | 1,439 % | 31 % | -3,4 | à couper |
| lent-elan-240 | 108 | 44 | -2,949 % | -1,572 % | 1,264 % | 19 % | -5,1 | à couper |
| cassure | 126 | 83 | -2,060 % | -0,644 % | 1,439 % | 18 % | -5,6 | à couper |
| lent-elan-60 | 103 | 42 | -2,953 % | -1,573 % | 1,479 % | 25 % | -5,8 | à couper |
| rare-elan-15 | 140 | 55 | -3,113 % | -1,912 % | 1,278 % | 17 % | -5,9 | à couper |
| elan-5 | 646 | 195 | -1,374 % | -0,342 % | 1,004 % | 26 % | -7,4 | à couper |
| elan-15 | 780 | 197 | -1,793 % | -0,781 % | 1,025 % | 22 % | -7,6 | à couper |
| elan-60 | 458 | 134 | -2,178 % | -1,003 % | 1,223 % | 24 % | -8,0 | à couper |
| rattrapage | 791 | 100 | -1,789 % | +0,528 % | 2,324 % | 23 % | -9,4 | à couper |
| meneurs | 791 | 100 | -2,828 % | -0,528 % | 2,324 % | 16 % | -12,2 | à couper |

## Marchés chers (écart de plus de 0,5 %) : par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15, crypto | 36 | 36 | +2,501 % | +4,623 % | 2,202 % | 72 % | +2,9 | à confirmer |
| lent-retour-60, crypto | 29 | 29 | +2,236 % | +4,646 % | 2,504 % | 72 % | +2,0 | trop tôt |
| retour-60, crypto | 113 | 91 | +1,071 % | +3,034 % | 2,018 % | 58 % | +2,0 | rien de net |
| rare-retour-15, actions | 104 | 25 | +0,076 % | +0,974 % | 0,959 % | 43 % | +1,2 | trop tôt |
| lent-retour-240, crypto | 33 | 26 | +0,530 % | +2,681 % | 2,195 % | 55 % | +1,2 | trop tôt |
| retour-15, crypto | 160 | 123 | +0,290 % | +1,870 % | 1,582 % | 53 % | +0,6 | rien de net |
| lent-retour-240, actions | 75 | 19 | +0,023 % | +1,084 % | 0,854 % | 51 % | +0,3 | trop tôt |
| lent-retour-60, actions | 74 | 15 | -0,637 % | +0,369 % | 1,077 % | 34 % | +0,2 | trop tôt |
| retour-15, indices | 2 | 2 | +0,826 % | +1,506 % | 0,657 % | 50 % | +0,1 | trop tôt |
| elan-5, indices | 3 | 3 | +0,066 % | +0,708 % | 0,639 % | 67 % | +0,1 | trop tôt |
| rattrapage, indices | 28 | 28 | -0,002 % | +0,615 % | 0,618 % | 54 % | -0,0 | trop tôt |
| fausse-cassure, crypto | 33 | 30 | -0,035 % | +1,743 % | 1,771 % | 45 % | -0,0 | rien de net |
| elan-15, indices | 2 | 2 | -2,187 % | -1,506 % | 0,657 % | 50 % | -0,3 | trop tôt |
| retour-15, actions | 618 | 112 | -0,372 % | +0,500 % | 0,880 % | 37 % | -0,6 | rien de net |
| ecart-suivi, actions | 45 | 14 | -0,414 % | +0,906 % | 1,585 % | 31 % | -0,7 | trop tôt |
| retour-5, crypto | 141 | 114 | -0,674 % | +0,818 % | 1,474 % | 50 % | -0,8 | rien de net |
| ecart-retour, actions | 45 | 14 | -2,221 % | -0,906 % | 1,585 % | 22 % | -1,3 | trop tôt |
| retour-5, indices | 3 | 3 | -1,348 % | -0,708 % | 0,639 % | 33 % | -1,5 | trop tôt |
| retour-60, actions | 344 | 65 | -0,597 % | +0,337 % | 0,964 % | 34 % | -1,5 | rien de net |
| lent-elan-60, actions | 74 | 15 | -1,368 % | -0,369 % | 1,077 % | 32 % | -2,0 | trop tôt |
| lent-elan-240, actions | 75 | 19 | -2,140 % | -1,084 % | 0,854 % | 19 % | -3,2 | trop tôt |
| rare-elan-15, actions | 104 | 25 | -1,872 % | -0,974 % | 0,959 % | 21 % | -3,2 | trop tôt |
| meneurs, indices | 28 | 28 | -1,234 % | -0,615 % | 0,618 % | 25 % | -3,8 | trop tôt |
| elan-60, actions | 344 | 65 | -1,270 % | -0,337 % | 0,964 % | 27 % | -3,9 | à couper |
| cassure, actions | 92 | 55 | -1,530 % | -0,232 % | 1,330 % | 22 % | -4,2 | à couper |
| lent-elan-240, crypto | 33 | 26 | -4,788 % | -2,681 % | 2,195 % | 18 % | -4,2 | trop tôt |
| elan-15, actions | 618 | 112 | -1,370 % | -0,497 % | 0,882 % | 24 % | -4,3 | à couper |
| cassure, crypto | 33 | 30 | -3,513 % | -1,743 % | 1,771 % | 9 % | -4,4 | à couper |
| elan-5, actions | 502 | 114 | -1,124 % | -0,215 % | 0,874 % | 27 % | -4,8 | à couper |
| rattrapage, actions | 292 | 68 | -1,408 % | +0,247 % | 1,675 % | 20 % | -5,0 | à couper |
| fausse-cassure, actions | 92 | 55 | -1,063 % | +0,232 % | 1,330 % | 25 % | -5,3 | à couper |
| retour-5, actions | 502 | 114 | -0,697 % | +0,213 % | 0,874 % | 34 % | -5,4 | à couper |
| rare-elan-15, crypto | 36 | 36 | -6,700 % | -4,623 % | 2,202 % | 6 % | -5,6 | à couper |
| meneurs, actions | 292 | 68 | -1,915 % | -0,247 % | 1,675 % | 21 % | -5,8 | à couper |
| rattrapage, matières premières | 22 | 20 | -0,584 % | +0,012 % | 0,582 % | 9 % | -5,9 | trop tôt |
| lent-elan-60, crypto | 29 | 29 | -6,997 % | -4,646 % | 2,504 % | 7 % | -6,0 | trop tôt |
| elan-5, crypto | 141 | 114 | -2,292 % | -0,818 % | 1,474 % | 20 % | -6,0 | à couper |
| meneurs, matières premières | 22 | 20 | -0,609 % | -0,012 % | 0,582 % | 5 % | -7,0 | trop tôt |
| elan-60, crypto | 113 | 91 | -4,948 % | -3,034 % | 2,018 % | 14 % | -7,5 | à couper |
| elan-15, crypto | 160 | 123 | -3,423 % | -1,870 % | 1,582 % | 14 % | -7,8 | à couper |
| rattrapage, crypto | 449 | 96 | -2,208 % | +0,732 % | 2,938 % | 24 % | -8,6 | à couper |
| meneurs, crypto | 449 | 96 | -3,630 % | -0,732 % | 2,938 % | 14 % | -12,4 | à couper |
| cassure, indices | 1 | 1 | -2,827 % | -2,243 % | 0,593 % | 0 % | n. d. | trop tôt |
| elan-60, indices | 1 | 1 | -1,224 % | -0,635 % | 0,593 % | 0 % | n. d. | trop tôt |
| fausse-cassure, indices | 1 | 1 | +1,655 % | +2,243 % | 0,593 % | 100 % | n. d. | trop tôt |
| retour-60, indices | 1 | 1 | +0,042 % | +0,635 % | 0,593 % | 100 % | n. d. | trop tôt |

## Avant frais : où une idée voit juste

Le brut est le résultat sans l'écart achat-vente. Une case au brut nettement positif (t de 2,0 ou plus) voit juste : si son net est négatif, le mouvement qu'elle attrape est plus petit que l'écart payé, et la piste est un marché moins cher ou une tenue plus longue. Sur 52 cases jugées, environ 1,3 passent ce seuil par hasard.

| Idée, classe | Trades | Essais | Brut moyen | t du brut | Écart moyen | Net moyen |
|---|---:|---:|---:|---:|---:|---:|
| retour-60, crypto, marchés chers | 113 | 91 | +3,034 % | +5,0 | 2,018 % | +1,071 % |
| retour-15, crypto, marchés chers | 160 | 123 | +1,870 % | +4,7 | 1,582 % | +0,290 % |
| rare-retour-15, crypto, marchés chers | 36 | 36 | +4,623 % | +4,6 | 2,202 % | +2,501 % |
| rattrapage, crypto, marchés chers | 449 | 96 | +0,732 % | +3,2 | 2,938 % | -2,208 % |
| fausse-cassure, crypto, marchés chers | 33 | 30 | +1,743 % | +2,8 | 1,771 % | -0,035 % |
| retour-5, crypto, marchés chers | 141 | 114 | +0,818 % | +2,6 | 1,474 % | -0,674 % |
| rattrapage, crypto | 235 | 90 | +0,126 % | +2,1 | 0,366 % | -0,241 % |
| retour-15, actions, marchés chers | 618 | 112 | +0,500 % | +2,1 | 0,880 % | -0,372 % |

## Par moment de la journée

Net moyen de chaque idée selon l'heure d'entrée, heure de Paris (nuit de 22 h à 8 h, matin de 8 h à 14 h, après-midi de 14 h à 18 h, soir de 18 h à 22 h), marchés courants, avec le t entre parenthèses. Une case vide n'a pas encore 30 essais.

| Idée | Nuit | Matin | Après-midi | Soir |
|---|---:|---:|---:|---:|
| cassure |  |  | -0,198 % (-1,3) | -0,191 % (+0,1) |
| elan-15 | -0,370 % (-4,6) | -0,187 % (-2,7) | -0,267 % (-0,4) |  |
| elan-5 | -0,243 % (-3,5) | -0,160 % (-4,0) | -0,272 % (-3,3) | -0,554 % (-4,5) |
| fausse-cassure |  |  | -0,125 % (-0,9) | -0,297 % (-1,7) |
| retour-15 | -0,064 % (-0,5) | -0,282 % (-3,5) | -0,302 % (-5,7) |  |
| retour-5 | -0,090 % (-2,3) | -0,139 % (-4,1) | -0,218 % (-2,0) | -0,232 % (-2,0) |

## Niveaux : comment les trades finissent

La méthode de la vidéo Kasper Trading (fast/killzone.py) : achat sous un creux des trois derniers jours percé dans une fenêtre horaire, objectif au dernier sommet, sortie par paliers (à +1 fois le risque le stop passe au prix d'entrée, à +2 fois les deux tiers sont vendus). Les idées « suivi » font le contraire au même instant. Ratio visé : distance à l'objectif divisée par la distance au stop. Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques.

| Idée | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée ou fermeture |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| creux-ordre | 2 | 16,3 | +0,17 | 50 % | 0 % | 50 % | 0 % | 0 % |
| creux-ordre-suivi | 2 | 16,3 | -0,50 | 50 % | 50 % | 0 % | 0 % | 0 % |
| creux-reprise | 2 | 25,9 | +0,17 | 50 % | 0 % | 50 % | 0 % | 0 % |
| creux-reprise-suivi | 2 | 25,9 | +0,17 | 50 % | 0 % | 50 % | 0 % | 0 % |

## Ordres réels sur le compte démo

Le même trade, noté au prix coté puis servi sur le compte. L'écart d'exécution est la différence entre les deux.

| Classe | Ordres | Résultat noté | Résultat servi | Écart d'exécution | Total |
|---|---:|---:|---:|---:|---:|
| Matières premières, marchés chers | 1 | -0,110 % | -0,110 % | +0,000 % | -0,21 € |
| Crypto, marchés chers | 28 | -2,840 % | -3,051 % | -0,211 % | -172,41 € |
| Indices, marchés chers | 2 | +0,154 % | +0,046 % | -0,108 % | +0,18 € |
| Actions, marchés chers | 51 | -0,793 % | -0,734 % | +0,058 % | -70,82 € |
| Matières premières | 188 | -0,086 % | -0,086 % | +0,000 % | -31,54 € |
| Crypto | 93 | -0,114 % | -0,431 % | -0,317 % | -82,53 € |
| Devises | 300 | -0,004 % | -0,005 % | -0,001 % | -2,84 € |
| Indices | 141 | -0,019 % | -0,020 % | -0,000 % | -5,00 € |
| Actions | 239 | -0,224 % | -0,257 % | -0,032 % | -120,40 € |

## Promotion vers le compte Règles

Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : 300 trades, 100 essais, 15 jours de bourse, un t d'au moins 3,0, un net positif sur chaque moitié de la période et sans son meilleur jour, 30 ordres réels au résultat servi positif, et pas de verdict « à couper » dans le rejeu sur l'historique.

Aucune case ne les remplit. Les plus proches :

| Case | Net moyen | t | Conditions remplies | Ce qui manque |
|---|---:|---:|---:|---|
| cassure, indices | +0,052 % | +1,3 | 5 sur 9 | 64 trades sur 300 ; 35 essais sur 100 ; 4 jours sur 15 ; t de +1,3 pour 3,0 demandé |
| elan-5, indices | +0,038 % | +0,0 | 5 sur 9 | 75 trades sur 300 ; 32 essais sur 100 ; 5 jours sur 15 ; t de +0,0 pour 3,0 demandé |
| retour-60, crypto | +0,460 % | +1,8 | 4 sur 9 | 12 trades sur 300 ; 4 essais sur 100 ; 2 jours sur 15 ; t de +1,8 pour 3,0 demandé ; 1 ordre réel sur 30 |
| retour-5, devises | -0,001 % | -0,4 | 4 sur 9 | 76 essais sur 100 ; 6 jours sur 15 ; t de -0,4 pour 3,0 demandé ; une moitié de la période négative ; négatif sans son meilleur jour |
| elan-15, actions, marchés chers | -1,370 % | -4,3 | 4 sur 9 | 5 jours sur 15 ; t de -4,3 pour 3,0 demandé ; une moitié de la période négative ; négatif sans son meilleur jour ; 11 ordres réels sur 30 |

## Par jour

| Jour | Trades | Net moyen | Gagnants |
|---|---:|---:|---:|
| 2026-12-10 | 1536 | -0,637 % | 35 % |
| 2026-12-11 | 3114 | -0,719 % | 32 % |
| 2026-12-12 | 328 | -2,426 % | 23 % |
| 2026-12-13 | 536 | -1,215 % | 29 % |
| 2026-12-14 | 5074 | -0,634 % | 34 % |
| 2026-12-15 | 5534 | -0,667 % | 34 % |
| 2026-12-16 | 224 | -0,334 % | 38 % |
