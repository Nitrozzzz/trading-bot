# Exploration : ce que donnent les idées

Du 10/12/2026 13:03 au 16/12/2026 07:12 (heure de Paris) : 17556 trades sur 1915 marchés, 1084 passés en ordres réels sur le compte démo.

398 de ces trades ont été pris sur une cotation figée (achat = vente, écart nul) : ce prix ne se traitait pas, ils sont écartés des tableaux. Les ordres réels passés ainsi restent dans le tableau des ordres réels.

Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant 30 essais. « À couper » : t de -2,0 ou moins. « À confirmer » : t de 2,0 ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.

Deux bilans séparés : les marchés courants (0,5 % d'écart achat-vente au plus au moment du trade) et les marchés chers (au-dessus). Sur un marché cher, l'écart payé à chaque aller-retour dépasse souvent le mouvement attendu : les mélanger ferait couper une idée pour le seul coût de ces marchés.

## Par explorateur

Chaque idée appartient à un explorateur, qui regarde le marché sous un angle : Réaction (mouvements brusques de quelques minutes), Patience (mouvements plus rares, tenus plus longtemps), Horloge (heure de la journée), Liens (un marché qui en entraîne d'autres), Niveaux (creux et sommets des jours passés). Chaque idée ayant son miroir, le résultat moyen d'un explorateur ne dit rien : il vaut l'écart payé. Ce qui compte, c'est le mouvement que ses trades attrapent face à cet écart, et ce que montrent ses cases (idée et classe d'actifs).

| Explorateur | Idées | Trades | Mouvement moyen | Écart moyen | Cases jugées | À confirmer | À couper | Meilleure case |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Réaction | 12 | 9448 | 0,633 % | 0,241 % | 30 | 0 | 20 | cassure, indices : +0,056 %, t +1,5 |
| Horloge | 4 | 64 | 0,568 % | 0,084 % | 0 | 0 | 0 |  |
| Liens | 10 | 206 | 0,549 % | 0,303 % | 0 | 0 | 0 |  |
| Niveaux | 4 | 8 | 0,245 % | 0,014 % | 0 | 0 | 0 |  |
| Patience | 6 | 786 | 1,248 % | 0,314 % | 0 | 0 | 0 |  |
| Patience, marchés chers | 6 | 786 | 3,371 % | 1,336 % | 6 | 2 | 3 | rare-retour-15, crypto : +2,800 %, t +3,1 |
| Réaction, marchés chers | 12 | 5860 | 2,221 % | 1,429 % | 20 | 0 | 14 | retour-60, crypto : +1,092 %, t +2,0 |

## Par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| contre-euro | 4 | 4 | +0,054 % | +0,063 % | 0,009 % | 75 % | +1,9 | trop tôt |
| europe-9h05-achat | 8 | 2 | +0,015 % | +0,028 % | 0,013 % | 62 % | +1,8 | trop tôt |
| creux-reprise | 2 | 2 | +0,115 % | +0,129 % | 0,014 % | 50 % | +0,5 | trop tôt |
| us-15h35-vente | 24 | 2 | +0,218 % | +0,321 % | 0,108 % | 62 % | +0,4 | trop tôt |
| lent-elan-60 | 88 | 15 | -0,292 % | +0,009 % | 0,315 % | 39 % | +0,2 | trop tôt |
| sillage-dax | 3 | 2 | +0,151 % | +0,162 % | 0,013 % | 67 % | +0,2 | trop tôt |
| creux-ordre | 2 | 2 | +0,050 % | +0,064 % | 0,014 % | 50 % | +0,1 | trop tôt |
| creux-reprise-suivi | 2 | 2 | -0,047 % | -0,033 % | 0,014 % | 50 % | -0,2 | trop tôt |
| contre-dax | 3 | 2 | -0,173 % | -0,162 % | 0,013 % | 33 % | -0,2 | trop tôt |
| us-15h35-achat | 24 | 2 | -0,423 % | -0,321 % | 0,108 % | 33 % | -0,8 | trop tôt |
| contre-us500 | 40 | 12 | -0,229 % | -0,128 % | 0,098 % | 32 % | -0,8 | trop tôt |
| sillage-us500 | 40 | 12 | +0,027 % | +0,128 % | 0,098 % | 55 % | -1,0 | trop tôt |
| creux-ordre-suivi | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| rare-retour-15 | 132 | 19 | -0,033 % | +0,257 % | 0,310 % | 50 % | -1,1 | trop tôt |
| cassure | 326 | 117 | -0,197 % | -0,033 % | 0,137 % | 38 % | -1,2 | rien de net |
| lent-elan-240 | 173 | 28 | -0,552 % | -0,110 % | 0,317 % | 45 % | -1,6 | trop tôt |
| ecart-suivi | 67 | 21 | -0,257 % | +0,066 % | 0,333 % | 33 % | -1,7 | trop tôt |
| lent-retour-60 | 88 | 15 | -0,310 % | -0,009 % | 0,315 % | 43 % | -1,8 | trop tôt |
| fausse-cassure | 326 | 117 | -0,131 % | +0,033 % | 0,137 % | 44 % | -2,0 | à couper |
| ecart-retour | 67 | 21 | -0,390 % | -0,066 % | 0,333 % | 28 % | -2,1 | trop tôt |
| sillage-euro | 4 | 4 | -0,073 % | -0,063 % | 0,009 % | 0 % | -2,5 | trop tôt |
| retour-60 | 512 | 77 | -0,232 % | +0,065 % | 0,300 % | 38 % | -2,5 | à couper |
| contre-btc | 54 | 15 | -0,662 % | -0,175 % | 0,486 % | 20 % | -2,7 | trop tôt |
| sillage-btc | 54 | 15 | -0,313 % | +0,175 % | 0,486 % | 31 % | -2,8 | trop tôt |
| lent-retour-240 | 173 | 28 | -0,333 % | +0,110 % | 0,317 % | 31 % | -3,2 | trop tôt |
| elan-15 | 1243 | 165 | -0,275 % | -0,003 % | 0,265 % | 35 % | -3,2 | à couper |
| rare-elan-15 | 132 | 19 | -0,548 % | -0,257 % | 0,310 % | 31 % | -3,5 | trop tôt |
| elan-60 | 512 | 77 | -0,362 % | -0,065 % | 0,300 % | 34 % | -4,0 | à couper |
| contre-or | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| retour-5 | 1567 | 210 | -0,185 % | +0,045 % | 0,212 % | 43 % | -4,6 | à couper |
| europe-9h05-vente | 8 | 2 | -0,041 % | -0,028 % | 0,013 % | 38 % | -4,8 | trop tôt |
| retour-15 | 1243 | 165 | -0,269 % | +0,002 % | 0,265 % | 37 % | -5,6 | à couper |
| rattrapage | 1009 | 102 | -0,245 % | +0,019 % | 0,254 % | 33 % | -7,5 | à couper |
| elan-5 | 1567 | 210 | -0,275 % | -0,045 % | 0,212 % | 32 % | -7,7 | à couper |
| meneurs | 1009 | 102 | -0,284 % | -0,019 % | 0,254 % | 32 % | -9,5 | à couper |
| sillage-or | 2 | 2 | -0,679 % | -0,219 % | 0,460 % | 0 % | -11,2 | trop tôt |

## Par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| lent-elan-240, devises | 5 | 3 | +0,104 % | +0,132 % | 0,032 % | 80 % | +2,5 | trop tôt |
| rare-retour-15, devises | 6 | 2 | +0,035 % | +0,060 % | 0,026 % | 67 % | +2,4 | trop tôt |
| contre-euro, devises | 4 | 4 | +0,054 % | +0,063 % | 0,009 % | 75 % | +1,9 | trop tôt |
| rare-retour-15, matières premières | 4 | 2 | +0,893 % | +1,043 % | 0,150 % | 100 % | +1,8 | trop tôt |
| europe-9h05-achat, indices | 8 | 2 | +0,015 % | +0,028 % | 0,013 % | 62 % | +1,8 | trop tôt |
| retour-60, crypto | 12 | 4 | +0,460 % | +0,799 % | 0,339 % | 83 % | +1,8 | trop tôt |
| retour-60, matières premières | 14 | 9 | +0,434 % | +0,570 % | 0,140 % | 64 % | +1,6 | trop tôt |
| cassure, indices | 65 | 36 | +0,056 % | +0,070 % | 0,013 % | 54 % | +1,5 | rien de net |
| lent-retour-60, matières premières | 4 | 3 | +0,621 % | +0,771 % | 0,150 % | 75 % | +1,4 | trop tôt |
| fausse-cassure, crypto | 13 | 8 | +0,145 % | +0,376 % | 0,231 % | 54 % | +1,2 | trop tôt |
| retour-15, crypto | 40 | 18 | +0,089 % | +0,415 % | 0,325 % | 65 % | +1,1 | trop tôt |
| fausse-cassure, matières premières | 41 | 35 | +0,119 % | +0,196 % | 0,077 % | 46 % | +1,1 | rien de net |
| us-15h35-vente, indices | 8 | 2 | +0,324 % | +0,333 % | 0,009 % | 50 % | +0,7 | trop tôt |
| fausse-cassure, devises | 78 | 45 | -0,006 % | +0,007 % | 0,013 % | 53 % | +0,5 | rien de net |
| sillage-us500, indices | 15 | 6 | +0,136 % | +0,149 % | 0,013 % | 73 % | +0,5 | trop tôt |
| creux-reprise, matières premières | 2 | 2 | +0,115 % | +0,129 % | 0,014 % | 50 % | +0,5 | trop tôt |
| elan-60, indices | 5 | 5 | +0,105 % | +0,144 % | 0,039 % | 60 % | +0,5 | trop tôt |
| rattrapage, indices | 93 | 38 | +0,017 % | +0,050 % | 0,033 % | 38 % | +0,4 | rien de net |
| retour-60, devises | 42 | 19 | +0,036 % | +0,057 % | 0,023 % | 60 % | +0,4 | trop tôt |
| lent-elan-60, actions | 78 | 14 | -0,273 % | +0,057 % | 0,346 % | 44 % | +0,3 | trop tôt |
| elan-5, indices | 77 | 34 | +0,042 % | +0,067 % | 0,025 % | 56 % | +0,3 | rien de net |
| us-15h35-vente, actions | 16 | 2 | +0,164 % | +0,314 % | 0,157 % | 69 % | +0,3 | trop tôt |
| sillage-dax, indices | 3 | 2 | +0,151 % | +0,162 % | 0,013 % | 67 % | +0,2 | trop tôt |
| creux-ordre, matières premières | 2 | 2 | +0,050 % | +0,064 % | 0,014 % | 50 % | +0,1 | trop tôt |
| lent-elan-240, indices | 2 | 2 | +0,034 % | +0,051 % | 0,017 % | 50 % | +0,1 | trop tôt |
| retour-15, indices | 33 | 20 | +0,159 % | +0,186 % | 0,027 % | 48 % | -0,0 | trop tôt |
| retour-15, matières premières | 37 | 25 | -0,017 % | +0,115 % | 0,133 % | 32 % | -0,1 | trop tôt |
| lent-retour-240, matières premières | 5 | 4 | -0,089 % | +0,067 % | 0,162 % | 40 % | -0,1 | trop tôt |
| retour-15, devises | 196 | 45 | -0,020 % | +0,000 % | 0,021 % | 53 % | -0,1 | rien de net |
| creux-reprise-suivi, matières premières | 2 | 2 | -0,047 % | -0,033 % | 0,014 % | 50 % | -0,2 | trop tôt |
| contre-dax, indices | 3 | 2 | -0,173 % | -0,162 % | 0,013 % | 33 % | -0,2 | trop tôt |
| lent-retour-240, indices | 2 | 2 | -0,069 % | -0,051 % | 0,017 % | 50 % | -0,2 | trop tôt |
| retour-5, devises | 383 | 80 | +0,001 % | +0,020 % | 0,019 % | 57 % | -0,3 | rien de net |
| retour-5, matières premières | 88 | 54 | -0,023 % | +0,085 % | 0,109 % | 47 % | -0,5 | rien de net |
| elan-15, indices | 33 | 20 | -0,213 % | -0,186 % | 0,027 % | 42 % | -0,5 | trop tôt |
| us-15h35-achat, indices | 8 | 2 | -0,342 % | -0,333 % | 0,009 % | 50 % | -0,7 | trop tôt |
| retour-60, indices | 5 | 5 | -0,183 % | -0,144 % | 0,039 % | 20 % | -0,7 | trop tôt |
| contre-us500, indices | 15 | 6 | -0,162 % | -0,149 % | 0,013 % | 27 % | -0,7 | trop tôt |
| us-15h35-achat, actions | 16 | 2 | -0,464 % | -0,314 % | 0,157 % | 25 % | -0,8 | trop tôt |
| lent-elan-240, matières premières | 5 | 4 | -0,223 % | -0,067 % | 0,162 % | 40 % | -0,8 | trop tôt |
| contre-us500, actions | 25 | 12 | -0,270 % | -0,116 % | 0,149 % | 36 % | -1,0 | trop tôt |
| sillage-us500, actions | 25 | 12 | -0,038 % | +0,116 % | 0,149 % | 44 % | -1,0 | trop tôt |
| creux-ordre-suivi, matières premières | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| cassure, actions | 129 | 54 | -0,366 % | -0,014 % | 0,284 % | 35 % | -1,0 | rien de net |
| elan-15, devises | 196 | 45 | -0,020 % | -0,000 % | 0,021 % | 38 % | -1,4 | rien de net |
| elan-5, crypto | 43 | 24 | -0,237 % | +0,002 % | 0,239 % | 37 % | -1,5 | trop tôt |
| retour-5, crypto | 43 | 24 | -0,241 % | -0,002 % | 0,239 % | 44 % | -1,6 | trop tôt |
| rare-retour-15, actions | 120 | 16 | -0,078 % | +0,234 % | 0,333 % | 47 % | -1,6 | trop tôt |
| ecart-suivi, actions | 67 | 21 | -0,257 % | +0,066 % | 0,333 % | 33 % | -1,7 | trop tôt |
| lent-elan-240, actions | 161 | 21 | -0,590 % | -0,121 % | 0,334 % | 44 % | -1,8 | trop tôt |
| elan-15, matières premières | 37 | 25 | -0,248 % | -0,115 % | 0,133 % | 30 % | -2,0 | trop tôt |
| lent-retour-60, actions | 78 | 14 | -0,386 % | -0,057 % | 0,346 % | 41 % | -2,1 | trop tôt |
| ecart-retour, actions | 67 | 21 | -0,390 % | -0,066 % | 0,333 % | 28 % | -2,1 | trop tôt |
| retour-5, indices | 77 | 34 | -0,092 % | -0,067 % | 0,025 % | 38 % | -2,1 | à couper |
| fausse-cassure, indices | 65 | 36 | -0,085 % | -0,070 % | 0,013 % | 38 % | -2,1 | à couper |
| cassure, matières premières | 41 | 35 | -0,272 % | -0,196 % | 0,077 % | 37 % | -2,2 | à couper |
| meneurs, indices | 93 | 38 | -0,084 % | -0,050 % | 0,033 % | 45 % | -2,3 | à couper |
| fausse-cassure, actions | 129 | 54 | -0,337 % | +0,014 % | 0,284 % | 41 % | -2,4 | à couper |
| lent-elan-60, matières premières | 4 | 3 | -0,921 % | -0,771 % | 0,150 % | 0 % | -2,4 | trop tôt |
| elan-15, actions | 937 | 129 | -0,311 % | +0,025 % | 0,327 % | 35 % | -2,4 | à couper |
| cassure, devises | 78 | 45 | -0,021 % | -0,007 % | 0,013 % | 35 % | -2,4 | à couper |
| elan-60, matières premières | 14 | 9 | -0,707 % | -0,570 % | 0,140 % | 21 % | -2,5 | trop tôt |
| rare-elan-15, matières premières | 4 | 2 | -1,192 % | -1,043 % | 0,150 % | 0 % | -2,5 | trop tôt |
| sillage-euro, devises | 4 | 4 | -0,073 % | -0,063 % | 0,009 % | 0 % | -2,5 | trop tôt |
| contre-btc, crypto | 54 | 15 | -0,662 % | -0,175 % | 0,486 % | 20 % | -2,7 | trop tôt |
| elan-5, matières premières | 88 | 54 | -0,194 % | -0,085 % | 0,109 % | 36 % | -2,7 | à couper |
| rare-elan-15, actions | 120 | 16 | -0,545 % | -0,234 % | 0,333 % | 34 % | -2,7 | trop tôt |
| sillage-btc, crypto | 54 | 15 | -0,313 % | +0,175 % | 0,486 % | 31 % | -2,8 | trop tôt |
| rattrapage, devises | 62 | 18 | -0,092 % | +0,008 % | 0,096 % | 27 % | -2,9 | trop tôt |
| elan-60, devises | 42 | 19 | -0,078 % | -0,057 % | 0,023 % | 10 % | -3,0 | trop tôt |
| elan-60, actions | 439 | 56 | -0,363 % | -0,032 % | 0,333 % | 38 % | -3,0 | à couper |
| elan-60, crypto | 12 | 4 | -1,138 % | -0,799 % | 0,339 % | 0 % | -3,0 | trop tôt |
| lent-retour-240, actions | 161 | 21 | -0,349 % | +0,121 % | 0,334 % | 32 % | -3,0 | trop tôt |
| rattrapage, matières premières | 258 | 64 | -0,146 % | -0,008 % | 0,137 % | 36 % | -3,0 | à couper |
| cassure, crypto | 13 | 8 | -0,607 % | -0,376 % | 0,231 % | 15 % | -3,2 | trop tôt |
| meneurs, matières premières | 258 | 64 | -0,129 % | +0,008 % | 0,137 % | 38 % | -3,4 | à couper |
| meneurs, devises | 62 | 18 | -0,108 % | -0,008 % | 0,096 % | 24 % | -3,5 | trop tôt |
| lent-retour-240, devises | 5 | 3 | -0,160 % | -0,132 % | 0,032 % | 0 % | -3,6 | trop tôt |
| elan-5, devises | 383 | 80 | -0,039 % | -0,020 % | 0,019 % | 31 % | -3,9 | à couper |
| contre-or, matières premières | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| meneurs, actions | 352 | 74 | -0,351 % | +0,024 % | 0,348 % | 30 % | -4,7 | à couper |
| europe-9h05-vente, indices | 8 | 2 | -0,041 % | -0,028 % | 0,013 % | 38 % | -4,8 | trop tôt |
| rattrapage, crypto | 244 | 94 | -0,267 % | +0,102 % | 0,368 % | 34 % | -4,8 | à couper |
| retour-5, actions | 976 | 153 | -0,278 % | +0,062 % | 0,311 % | 38 % | -5,1 | à couper |
| rattrapage, actions | 352 | 74 | -0,400 % | -0,024 % | 0,348 % | 30 % | -5,3 | à couper |
| retour-60, actions | 439 | 56 | -0,298 % | +0,032 % | 0,333 % | 34 % | -5,5 | à couper |
| elan-15, crypto | 40 | 18 | -0,741 % | -0,415 % | 0,325 % | 8 % | -5,6 | trop tôt |
| retour-15, actions | 937 | 129 | -0,362 % | -0,027 % | 0,327 % | 33 % | -6,3 | à couper |
| meneurs, crypto | 244 | 94 | -0,471 % | -0,102 % | 0,368 % | 26 % | -7,7 | à couper |
| rare-elan-15, devises | 6 | 2 | -0,085 % | -0,060 % | 0,026 % | 0 % | -8,0 | trop tôt |
| elan-5, actions | 976 | 153 | -0,402 % | -0,062 % | 0,311 % | 29 % | -8,1 | à couper |
| sillage-or, matières premières | 2 | 2 | -0,679 % | -0,219 % | 0,460 % | 0 % | -11,2 | trop tôt |
| lent-elan-60, devises | 6 | 1 | -0,112 % | -0,087 % | 0,026 % | 0 % | n. d. | trop tôt |
| lent-retour-60, devises | 6 | 1 | +0,063 % | +0,087 % | 0,026 % | 50 % | n. d. | trop tôt |
| rare-elan-15, crypto | 2 | 1 | -0,813 % | -0,703 % | 0,110 % | 0 % | n. d. | trop tôt |
| rare-retour-15, crypto | 2 | 1 | +0,593 % | +0,703 % | 0,110 % | 100 % | n. d. | trop tôt |

## Marchés chers (écart de plus de 0,5 %) : par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15 | 144 | 58 | +0,777 % | +1,977 % | 1,265 % | 51 % | +3,1 | à confirmer |
| lent-retour-60 | 106 | 45 | +0,290 % | +1,677 % | 1,461 % | 45 % | +2,1 | à confirmer |
| retour-60 | 468 | 142 | -0,175 % | +1,008 % | 1,218 % | 40 % | +1,5 | rien de net |
| lent-retour-240 | 143 | 52 | +0,079 % | +1,483 % | 1,314 % | 47 % | +1,4 | rien de net |
| retour-15 | 791 | 206 | -0,235 % | +0,779 % | 1,021 % | 40 % | +0,4 | rien de net |
| ecart-suivi | 50 | 16 | -0,371 % | +0,879 % | 1,491 % | 32 % | -0,6 | trop tôt |
| ecart-retour | 50 | 16 | -2,124 % | -0,879 % | 1,491 % | 22 % | -1,6 | trop tôt |
| retour-5 | 653 | 201 | -0,699 % | +0,337 % | 1,003 % | 38 % | -2,9 | à couper |
| fausse-cassure | 131 | 87 | -0,858 % | +0,588 % | 1,467 % | 30 % | -3,8 | à couper |
| cassure | 131 | 87 | -2,036 % | -0,588 % | 1,467 % | 18 % | -5,7 | à couper |
| lent-elan-240 | 143 | 52 | -2,869 % | -1,483 % | 1,314 % | 22 % | -6,0 | à couper |
| lent-elan-60 | 106 | 45 | -3,042 % | -1,677 % | 1,461 % | 25 % | -6,0 | à couper |
| rare-elan-15 | 144 | 58 | -3,165 % | -1,977 % | 1,265 % | 17 % | -6,0 | à couper |
| elan-5 | 653 | 201 | -1,368 % | -0,338 % | 1,003 % | 26 % | -7,5 | à couper |
| elan-15 | 791 | 206 | -1,786 % | -0,777 % | 1,022 % | 22 % | -7,8 | à couper |
| elan-60 | 468 | 142 | -2,178 % | -1,008 % | 1,218 % | 24 % | -8,0 | à couper |
| rattrapage | 837 | 105 | -1,737 % | +0,510 % | 2,253 % | 23 % | -9,6 | à couper |
| meneurs | 837 | 105 | -2,739 % | -0,510 % | 2,253 % | 17 % | -12,3 | à couper |

## Marchés chers (écart de plus de 0,5 %) : par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15, crypto | 38 | 37 | +2,800 % | +4,860 % | 2,139 % | 74 % | +3,1 | à confirmer |
| lent-retour-60, crypto | 31 | 31 | +2,547 % | +4,861 % | 2,407 % | 74 % | +2,3 | à confirmer |
| retour-60, crypto | 118 | 94 | +1,092 % | +3,013 % | 1,976 % | 57 % | +2,0 | rien de net |
| lent-retour-240, crypto | 39 | 32 | +1,066 % | +3,311 % | 2,311 % | 56 % | +1,8 | rien de net |
| rare-retour-15, actions | 106 | 27 | +0,051 % | +0,943 % | 0,952 % | 42 % | +1,0 | trop tôt |
| retour-15, crypto | 167 | 130 | +0,274 % | +1,828 % | 1,555 % | 53 % | +0,6 | rien de net |
| lent-retour-60, actions | 75 | 16 | -0,642 % | +0,361 % | 1,070 % | 33 % | +0,2 | trop tôt |
| retour-15, indices | 2 | 2 | +0,826 % | +1,506 % | 0,657 % | 50 % | +0,1 | trop tôt |
| lent-retour-240, actions | 104 | 22 | -0,291 % | +0,797 % | 0,940 % | 43 % | +0,1 | trop tôt |
| elan-5, indices | 3 | 3 | +0,066 % | +0,708 % | 0,639 % | 67 % | +0,1 | trop tôt |
| rattrapage, indices | 28 | 28 | -0,002 % | +0,615 % | 0,618 % | 54 % | -0,0 | trop tôt |
| elan-15, indices | 2 | 2 | -2,187 % | -1,506 % | 0,657 % | 50 % | -0,3 | trop tôt |
| fausse-cassure, crypto | 35 | 32 | -0,226 % | +1,643 % | 1,865 % | 43 % | -0,4 | rien de net |
| ecart-suivi, actions | 50 | 16 | -0,371 % | +0,879 % | 1,491 % | 32 % | -0,6 | trop tôt |
| retour-15, actions | 622 | 115 | -0,375 % | +0,495 % | 0,879 % | 37 % | -0,7 | rien de net |
| retour-5, crypto | 148 | 120 | -0,690 % | +0,776 % | 1,448 % | 49 % | -0,9 | rien de net |
| retour-5, indices | 3 | 3 | -1,348 % | -0,708 % | 0,639 % | 33 % | -1,5 | trop tôt |
| ecart-retour, actions | 50 | 16 | -2,124 % | -0,879 % | 1,491 % | 22 % | -1,6 | trop tôt |
| retour-60, actions | 349 | 70 | -0,604 % | +0,331 % | 0,964 % | 34 % | -1,7 | rien de net |
| lent-elan-60, actions | 75 | 16 | -1,356 % | -0,361 % | 1,070 % | 32 % | -2,0 | trop tôt |
| rare-elan-15, actions | 106 | 27 | -1,835 % | -0,943 % | 0,952 % | 22 % | -3,2 | trop tôt |
| lent-elan-240, actions | 104 | 22 | -1,881 % | -0,797 % | 0,940 % | 25 % | -3,6 | trop tôt |
| meneurs, indices | 28 | 28 | -1,234 % | -0,615 % | 0,618 % | 25 % | -3,8 | trop tôt |
| elan-60, actions | 349 | 70 | -1,265 % | -0,331 % | 0,964 % | 26 % | -4,0 | à couper |
| cassure, actions | 95 | 57 | -1,484 % | -0,182 % | 1,329 % | 22 % | -4,1 | à couper |
| elan-15, actions | 622 | 115 | -1,364 % | -0,493 % | 0,880 % | 25 % | -4,3 | à couper |
| cassure, crypto | 35 | 32 | -3,511 % | -1,643 % | 1,865 % | 9 % | -4,7 | à couper |
| elan-5, actions | 502 | 114 | -1,124 % | -0,215 % | 0,874 % | 27 % | -4,8 | à couper |
| lent-elan-240, crypto | 39 | 32 | -5,501 % | -3,311 % | 2,311 % | 15 % | -5,1 | à couper |
| rattrapage, actions | 313 | 73 | -1,350 % | +0,240 % | 1,609 % | 19 % | -5,1 | à couper |
| retour-5, actions | 502 | 114 | -0,697 % | +0,213 % | 0,874 % | 34 % | -5,4 | à couper |
| fausse-cassure, actions | 95 | 57 | -1,117 % | +0,182 % | 1,329 % | 24 % | -5,5 | à couper |
| rare-elan-15, crypto | 38 | 37 | -6,876 % | -4,860 % | 2,139 % | 5 % | -5,8 | à couper |
| rattrapage, matières premières | 22 | 20 | -0,584 % | +0,012 % | 0,582 % | 9 % | -5,9 | trop tôt |
| meneurs, actions | 313 | 73 | -1,842 % | -0,240 % | 1,609 % | 20 % | -5,9 | à couper |
| elan-5, crypto | 148 | 120 | -2,223 % | -0,776 % | 1,448 % | 20 % | -6,1 | à couper |
| lent-elan-60, crypto | 31 | 31 | -7,120 % | -4,861 % | 2,407 % | 6 % | -6,3 | à couper |
| meneurs, matières premières | 22 | 20 | -0,609 % | -0,012 % | 0,582 % | 5 % | -7,0 | trop tôt |
| elan-60, crypto | 118 | 94 | -4,887 % | -3,013 % | 1,976 % | 15 % | -7,5 | à couper |
| elan-15, crypto | 167 | 130 | -3,354 % | -1,828 % | 1,555 % | 13 % | -8,0 | à couper |
| rattrapage, crypto | 474 | 101 | -2,148 % | +0,706 % | 2,853 % | 24 % | -8,7 | à couper |
| meneurs, crypto | 474 | 101 | -3,518 % | -0,706 % | 2,853 % | 15 % | -12,4 | à couper |
| cassure, indices | 1 | 1 | -2,827 % | -2,243 % | 0,593 % | 0 % | n. d. | trop tôt |
| elan-60, indices | 1 | 1 | -1,224 % | -0,635 % | 0,593 % | 0 % | n. d. | trop tôt |
| fausse-cassure, indices | 1 | 1 | +1,655 % | +2,243 % | 0,593 % | 100 % | n. d. | trop tôt |
| retour-60, indices | 1 | 1 | +0,042 % | +0,635 % | 0,593 % | 100 % | n. d. | trop tôt |

## Avant frais : où une idée voit juste

Le brut est le résultat sans l'écart achat-vente. Une case au brut nettement positif (t de 2,0 ou plus) voit juste : si son net est négatif, le mouvement qu'elle attrape est plus petit que l'écart payé, et la piste est un marché moins cher ou une tenue plus longue. Sur 56 cases jugées, environ 1,4 passent ce seuil par hasard.

| Idée, classe | Trades | Essais | Brut moyen | t du brut | Écart moyen | Net moyen |
|---|---:|---:|---:|---:|---:|---:|
| retour-60, crypto, marchés chers | 118 | 94 | +3,013 % | +5,0 | 1,976 % | +1,092 % |
| rare-retour-15, crypto, marchés chers | 38 | 37 | +4,860 % | +4,8 | 2,139 % | +2,800 % |
| retour-15, crypto, marchés chers | 167 | 130 | +1,828 % | +4,8 | 1,555 % | +0,274 % |
| lent-retour-60, crypto, marchés chers | 31 | 31 | +4,861 % | +4,6 | 2,407 % | +2,547 % |
| lent-retour-240, crypto, marchés chers | 39 | 32 | +3,311 % | +3,8 | 2,311 % | +1,066 % |
| rattrapage, crypto, marchés chers | 474 | 101 | +0,706 % | +3,3 | 2,853 % | -2,148 % |
| fausse-cassure, crypto, marchés chers | 35 | 32 | +1,643 % | +2,8 | 1,865 % | -0,226 % |
| retour-5, crypto, marchés chers | 148 | 120 | +0,776 % | +2,6 | 1,448 % | -0,690 % |
| retour-15, actions, marchés chers | 622 | 115 | +0,495 % | +2,1 | 0,879 % | -0,375 % |

## Par moment de la journée

Net moyen de chaque idée selon l'heure d'entrée, heure de Paris (nuit de 22 h à 8 h, matin de 8 h à 14 h, après-midi de 14 h à 18 h, soir de 18 h à 22 h), marchés courants, avec le t entre parenthèses. Une case vide n'a pas encore 30 essais.

| Idée | Nuit | Matin | Après-midi | Soir |
|---|---:|---:|---:|---:|
| cassure |  |  | -0,198 % (-1,3) | -0,191 % (+0,1) |
| elan-15 | -0,317 % (-4,2) | -0,187 % (-2,7) | -0,267 % (-0,4) |  |
| elan-5 | -0,240 % (-4,0) | -0,160 % (-4,0) | -0,272 % (-3,3) | -0,554 % (-4,5) |
| fausse-cassure |  |  | -0,125 % (-0,9) | -0,297 % (-1,7) |
| meneurs | -0,290 % (-4,8) |  |  |  |
| rattrapage | -0,237 % (-4,0) |  |  |  |
| retour-15 | -0,114 % (-1,2) | -0,282 % (-3,5) | -0,302 % (-5,7) |  |
| retour-5 | -0,112 % (-2,5) | -0,139 % (-4,1) | -0,218 % (-2,0) | -0,232 % (-2,0) |

## Erreurs : ce que les trades perdants ont en commun

Un trade perd de deux façons : le cours part dans le mauvais sens, ou dans le bon mais de moins que l'écart payé à l'entrée. Chaque idée a son miroir, qui fait l'inverse au même instant : quand l'une part dans le mauvais sens, l'autre part dans le bon, et paie le même écart. Faire le contraire d'un trade perdant est donc déjà noté dans ces tableaux.

| Écart du marché | Trades | Perdants | Partis dans le mauvais sens | Bon sens, gain mangé par l'écart | Mouvement médian attrapé | Écart médian payé |
|---|---:|---:|---:|---:|---:|---:|
| 0,05 % au plus | 2134 | 1185 (56 %) | 1069 | 116 (10 % des perdants) | 0,087 % | 0,017 % |
| 0,05 à 0,5 % | 8378 | 5510 (66 %) | 4263 | 1247 (23 % des perdants) | 0,533 % | 0,313 % |
| 0,5 à 1 % | 4104 | 2844 (69 %) | 2123 | 721 (25 % des perdants) | 0,974 % | 0,673 % |
| plus de 1 % | 2542 | 1904 (75 %) | 1341 | 563 (30 % des perdants) | 1,980 % | 1,427 % |

### Contextes où une idée gagne

Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : écart achat-vente, moment de la journée, mouvement face à l'écart, mouvement face à l'habituel, sens du jour. Sur 190 cases jugées, 123 sont « à couper » et 7 gagnent nettement (net positif, t de 2,0 ou plus), ce qui arrive par hasard à environ 4,8 cases. Une case qui gagne ici est une piste de filtre, pas une règle : la colonne « Sur l'historique » dit ce que la même case donne dans le rejeu sur plusieurs mois (fast/replay.py), et c'est lui qui tranche.

| Idée | Contexte | Trades | Essais | Net moyen | Brut moyen | Écart moyen | t | Sur l'historique |
|---|---|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15, marchés chers | sens du jour : contre le jour | 132 | 54 | +0,748 % | +1,947 % | 1,259 % | +2,9 | ne tient pas : -0,428 % sur 169 trades (t -0,7), -0,498 % puis -0,362 % |
| lent-retour-60, marchés chers | mouvement face à l'habituel : 6 à 12 fois l'habituel | 85 | 34 | +0,462 % | +1,547 % | 1,174 % | +2,6 | ne tient pas : -0,941 % sur 144 trades (t -1,4), -0,121 % puis -1,562 % |
| rare-retour-15, marchés chers | mouvement face à l'écart : moins de 5 écarts | 90 | 41 | +0,397 % | +1,621 % | 1,310 % | +2,4 | ne tient pas : -0,879 % sur 110 trades (t -0,9), +0,432 % puis -1,857 % |
| retour-15, marchés chers | sens du jour : contre le jour | 416 | 118 | +0,126 % | +1,098 % | 1,002 % | +2,3 | ne tient pas : -0,576 % sur 896 trades (t -1,6), -0,613 % puis -0,540 % |
| rare-retour-15, marchés chers | écart achat-vente : 0,5 à 1 % | 90 | 35 | +0,355 % | +1,035 % | 0,724 % | +2,3 | ne tient pas : +0,437 % sur 99 trades (t +1,1), -0,530 % puis +1,310 % |
| lent-retour-60, marchés chers | sens du jour : contre le jour | 99 | 42 | +0,246 % | +1,544 % | 1,390 % | +2,3 | ne tient pas : -1,010 % sur 147 trades (t -1,2), +0,359 % puis -2,188 % |
| rare-retour-15, marchés chers | écart achat-vente : plus de 1 % | 54 | 31 | +1,480 % | +3,547 % | 2,167 % | +2,1 | ne tient pas : -0,984 % sur 84 trades (t -0,7), +0,121 % puis -1,988 % |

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
| Matières premières | 191 | -0,089 % | -0,089 % | +0,000 % | -33,34 € |
| Crypto | 94 | -0,111 % | -0,425 % | -0,314 % | -82,20 € |
| Devises | 325 | -0,003 % | -0,004 % | -0,001 % | -2,63 € |
| Indices | 147 | -0,021 % | -0,021 % | -0,000 % | -5,85 € |
| Actions | 245 | -0,232 % | -0,264 % | -0,032 % | -127,13 € |

## Promotion vers le compte Règles

Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : 300 trades, 100 essais, 15 jours de bourse, un t d'au moins 3,0, un net positif sur chaque moitié de la période et sans son meilleur jour, 30 ordres réels au résultat servi positif, et pas de verdict « à couper » dans le rejeu sur l'historique.

Aucune case ne les remplit. Les plus proches :

| Case | Net moyen | t | Conditions remplies | Ce qui manque |
|---|---:|---:|---:|---|
| rare-retour-15, crypto, marchés chers | +2,800 % | +3,1 | 4 sur 9 | 38 trades sur 300 ; 37 essais sur 100 ; 4 jours sur 15 ; 0 ordre réel sur 30 |
| retour-60, crypto | +0,460 % | +1,8 | 4 sur 9 | 12 trades sur 300 ; 4 essais sur 100 ; 2 jours sur 15 ; t de +1,8 pour 3,0 demandé ; 1 ordre réel sur 30 |
| cassure, indices | +0,056 % | +1,5 | 4 sur 9 | 65 trades sur 300 ; 36 essais sur 100 ; 5 jours sur 15 ; t de +1,5 pour 3,0 demandé ; à couper dans le rejeu sur l'historique |
| retour-60, devises | +0,036 % | +0,4 | 4 sur 9 | 42 trades sur 300 ; 19 essais sur 100 ; 4 jours sur 15 ; t de +0,4 pour 3,0 demandé ; 21 ordres réels sur 30 |
| elan-5, indices | +0,042 % | +0,3 | 4 sur 9 | 77 trades sur 300 ; 34 essais sur 100 ; 6 jours sur 15 ; t de +0,3 pour 3,0 demandé ; à couper dans le rejeu sur l'historique |

## Par jour

| Jour | Trades | Net moyen | Gagnants |
|---|---:|---:|---:|
| 2026-12-10 | 1536 | -0,637 % | 35 % |
| 2026-12-11 | 3114 | -0,719 % | 32 % |
| 2026-12-12 | 328 | -2,426 % | 23 % |
| 2026-12-13 | 536 | -1,215 % | 29 % |
| 2026-12-14 | 5074 | -0,634 % | 34 % |
| 2026-12-15 | 5692 | -0,671 % | 34 % |
| 2026-12-16 | 878 | -0,416 % | 36 % |
