# Exploration : ce que donnent les idées

Du 10/12/2026 13:03 au 15/12/2026 21:39 (heure de Paris) : 16036 trades sur 1810 marchés, 1028 passés en ordres réels sur le compte démo.

398 de ces trades ont été pris sur une cotation figée (achat = vente, écart nul) : ce prix ne se traitait pas, ils sont écartés des tableaux. Les ordres réels passés ainsi restent dans le tableau des ordres réels.

Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant 30 essais. « À couper » : t de -2,0 ou moins. « À confirmer » : t de 2,0 ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.

Deux bilans séparés : les marchés courants (0,5 % d'écart achat-vente au plus au moment du trade) et les marchés chers (au-dessus). Sur un marché cher, l'écart payé à chaque aller-retour dépasse souvent le mouvement attendu : les mélanger ferait couper une idée pour le seul coût de ces marchés.

## Par explorateur

Chaque idée appartient à un explorateur, qui regarde le marché sous un angle : Réaction (mouvements brusques de quelques minutes), Patience (mouvements plus rares, tenus plus longtemps), Horloge (heure de la journée), Liens (un marché qui en entraîne d'autres), Niveaux (creux et sommets des jours passés). Chaque idée ayant son miroir, le résultat moyen d'un explorateur ne dit rien : il vaut l'écart payé. Ce qui compte, c'est le mouvement que ses trades attrapent face à cet écart, et ce que montrent ses cases (idée et classe d'actifs).

| Explorateur | Idées | Trades | Mouvement moyen | Écart moyen | Cases jugées | À confirmer | À couper | Meilleure case |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Réaction | 12 | 8646 | 0,640 % | 0,242 % | 30 | 0 | 16 | cassure, indices : +0,050 %, t +1,3 |
| Horloge | 4 | 64 | 0,568 % | 0,084 % | 0 | 0 | 0 |  |
| Liens | 10 | 188 | 0,553 % | 0,302 % | 0 | 0 | 0 |  |
| Niveaux | 4 | 8 | 0,245 % | 0,014 % | 0 | 0 | 0 |  |
| Patience | 6 | 568 | 1,257 % | 0,311 % | 0 | 0 | 0 |  |
| Patience, marchés chers | 6 | 630 | 3,288 % | 1,278 % | 2 | 1 | 1 | rare-retour-15, crypto : +2,465 %, t +2,7 |
| Réaction, marchés chers | 12 | 5534 | 2,226 % | 1,437 % | 18 | 0 | 13 | retour-60, crypto : +1,070 %, t +1,9 |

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
| contre-us500 | 37 | 11 | -0,223 % | -0,128 % | 0,096 % | 32 % | -0,6 | trop tôt |
| us-15h35-achat | 24 | 2 | -0,423 % | -0,321 % | 0,108 % | 33 % | -0,8 | trop tôt |
| sillage-us500 | 37 | 11 | +0,033 % | +0,128 % | 0,096 % | 57 % | -1,0 | trop tôt |
| creux-ordre-suivi | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| lent-retour-60 | 80 | 11 | -0,248 % | +0,051 % | 0,316 % | 45 % | -1,2 | trop tôt |
| rare-retour-15 | 114 | 15 | -0,145 % | +0,154 % | 0,321 % | 46 % | -1,2 | trop tôt |
| ecart-retour | 55 | 17 | -0,346 % | -0,014 % | 0,343 % | 31 % | -1,2 | trop tôt |
| fausse-cassure | 301 | 106 | -0,084 % | +0,074 % | 0,136 % | 47 % | -1,5 | rien de net |
| lent-elan-240 | 90 | 18 | -0,776 % | -0,315 % | 0,295 % | 37 % | -1,7 | trop tôt |
| lent-retour-240 | 90 | 18 | -0,146 % | +0,315 % | 0,295 % | 38 % | -1,9 | trop tôt |
| sillage-euro | 3 | 3 | -0,077 % | -0,068 % | 0,009 % | 0 % | -1,9 | trop tôt |
| retour-60 | 476 | 67 | -0,226 % | +0,076 % | 0,306 % | 38 % | -2,0 | à couper |
| ecart-suivi | 55 | 17 | -0,318 % | +0,014 % | 0,343 % | 31 % | -2,1 | trop tôt |
| cassure | 301 | 106 | -0,232 % | -0,074 % | 0,136 % | 37 % | -2,2 | à couper |
| sillage-btc | 49 | 13 | -0,232 % | +0,255 % | 0,486 % | 35 % | -2,4 | trop tôt |
| contre-btc | 49 | 13 | -0,741 % | -0,255 % | 0,486 % | 18 % | -2,6 | trop tôt |
| elan-15 | 1142 | 148 | -0,267 % | +0,005 % | 0,268 % | 35 % | -3,1 | à couper |
| elan-60 | 476 | 67 | -0,378 % | -0,076 % | 0,306 % | 34 % | -3,9 | à couper |
| contre-or | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| retour-5 | 1415 | 190 | -0,195 % | +0,034 % | 0,212 % | 43 % | -4,4 | à couper |
| europe-9h05-vente | 8 | 2 | -0,041 % | -0,028 % | 0,013 % | 38 % | -4,8 | trop tôt |
| rare-elan-15 | 114 | 15 | -0,454 % | -0,154 % | 0,321 % | 34 % | -4,8 | trop tôt |
| retour-15 | 1142 | 148 | -0,277 % | -0,006 % | 0,268 % | 37 % | -5,0 | à couper |
| elan-5 | 1415 | 190 | -0,263 % | -0,034 % | 0,212 % | 33 % | -7,2 | à couper |
| rattrapage | 934 | 93 | -0,248 % | +0,015 % | 0,253 % | 32 % | -7,2 | à couper |
| meneurs | 934 | 93 | -0,278 % | -0,015 % | 0,253 % | 32 % | -8,9 | à couper |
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
| cassure, indices | 61 | 34 | +0,050 % | +0,063 % | 0,012 % | 51 % | +1,3 | rien de net |
| fausse-cassure, matières premières | 38 | 33 | +0,151 % | +0,229 % | 0,078 % | 50 % | +1,2 | rien de net |
| fausse-cassure, crypto | 13 | 8 | +0,145 % | +0,376 % | 0,231 % | 54 % | +1,2 | trop tôt |
| retour-15, crypto | 39 | 17 | +0,087 % | +0,408 % | 0,321 % | 64 % | +1,0 | trop tôt |
| us-15h35-vente, indices | 8 | 2 | +0,324 % | +0,333 % | 0,009 % | 50 % | +0,7 | trop tôt |
| lent-elan-240, matières premières | 3 | 2 | +0,024 % | +0,213 % | 0,198 % | 67 % | +0,5 | trop tôt |
| sillage-us500, indices | 15 | 6 | +0,136 % | +0,149 % | 0,013 % | 73 % | +0,5 | trop tôt |
| creux-reprise, matières premières | 2 | 2 | +0,115 % | +0,129 % | 0,014 % | 50 % | +0,5 | trop tôt |
| retour-60, devises | 34 | 15 | +0,035 % | +0,056 % | 0,023 % | 56 % | +0,4 | trop tôt |
| rattrapage, indices | 86 | 34 | +0,017 % | +0,050 % | 0,032 % | 38 % | +0,4 | rien de net |
| us-15h35-vente, actions | 16 | 2 | +0,164 % | +0,314 % | 0,157 % | 69 % | +0,3 | trop tôt |
| sillage-dax, indices | 3 | 2 | +0,151 % | +0,162 % | 0,013 % | 67 % | +0,2 | trop tôt |
| elan-15, indices | 31 | 18 | -0,178 % | -0,153 % | 0,026 % | 45 % | +0,2 | trop tôt |
| creux-ordre, matières premières | 2 | 2 | +0,050 % | +0,064 % | 0,014 % | 50 % | +0,1 | trop tôt |
| lent-elan-240, indices | 2 | 2 | +0,034 % | +0,051 % | 0,017 % | 50 % | +0,1 | trop tôt |
| lent-elan-60, actions | 70 | 10 | -0,338 % | -0,007 % | 0,351 % | 43 % | +0,1 | trop tôt |
| retour-15, matières premières | 36 | 24 | -0,005 % | +0,130 % | 0,136 % | 33 % | +0,1 | trop tôt |
| elan-5, indices | 75 | 32 | +0,038 % | +0,062 % | 0,024 % | 55 % | +0,0 | rien de net |
| fausse-cassure, devises | 71 | 40 | -0,011 % | +0,002 % | 0,013 % | 52 % | -0,0 | rien de net |
| retour-60, indices | 4 | 4 | -0,022 % | +0,008 % | 0,029 % | 25 % | -0,1 | trop tôt |
| elan-60, indices | 4 | 4 | -0,037 % | -0,008 % | 0,029 % | 50 % | -0,2 | trop tôt |
| creux-reprise-suivi, matières premières | 2 | 2 | -0,047 % | -0,033 % | 0,014 % | 50 % | -0,2 | trop tôt |
| contre-dax, indices | 3 | 2 | -0,173 % | -0,162 % | 0,013 % | 33 % | -0,2 | trop tôt |
| retour-15, devises | 176 | 42 | -0,026 % | -0,006 % | 0,021 % | 50 % | -0,2 | rien de net |
| lent-retour-240, indices | 2 | 2 | -0,069 % | -0,051 % | 0,017 % | 50 % | -0,2 | trop tôt |
| retour-5, devises | 350 | 72 | -0,001 % | +0,018 % | 0,019 % | 56 % | -0,3 | rien de net |
| retour-5, matières premières | 84 | 52 | -0,011 % | +0,098 % | 0,109 % | 49 % | -0,3 | rien de net |
| us-15h35-achat, indices | 8 | 2 | -0,342 % | -0,333 % | 0,009 % | 50 % | -0,7 | trop tôt |
| retour-15, indices | 31 | 18 | +0,127 % | +0,153 % | 0,026 % | 45 % | -0,7 | trop tôt |
| contre-us500, indices | 15 | 6 | -0,162 % | -0,149 % | 0,013 % | 27 % | -0,7 | trop tôt |
| us-15h35-achat, actions | 16 | 2 | -0,464 % | -0,314 % | 0,157 % | 25 % | -0,8 | trop tôt |
| contre-us500, actions | 22 | 11 | -0,265 % | -0,114 % | 0,153 % | 36 % | -0,8 | trop tôt |
| sillage-us500, actions | 22 | 11 | -0,037 % | +0,114 % | 0,153 % | 45 % | -1,0 | trop tôt |
| creux-ordre-suivi, matières premières | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| elan-5, crypto | 41 | 22 | -0,213 % | +0,022 % | 0,236 % | 37 % | -1,2 | trop tôt |
| elan-15, devises | 176 | 42 | -0,014 % | +0,006 % | 0,021 % | 41 % | -1,2 | rien de net |
| ecart-retour, actions | 55 | 17 | -0,346 % | -0,014 % | 0,343 % | 31 % | -1,2 | trop tôt |
| lent-retour-60, actions | 70 | 10 | -0,324 % | +0,007 % | 0,351 % | 43 % | -1,4 | trop tôt |
| lent-retour-240, actions | 80 | 11 | -0,138 % | +0,372 % | 0,322 % | 40 % | -1,5 | trop tôt |
| cassure, actions | 118 | 47 | -0,442 % | -0,105 % | 0,282 % | 35 % | -1,7 | rien de net |
| retour-5, indices | 75 | 32 | -0,087 % | -0,062 % | 0,024 % | 39 % | -1,7 | rien de net |
| retour-5, crypto | 41 | 22 | -0,258 % | -0,022 % | 0,236 % | 44 % | -1,7 | trop tôt |
| fausse-cassure, indices | 61 | 34 | -0,076 % | -0,063 % | 0,012 % | 41 % | -1,8 | rien de net |
| cassure, devises | 71 | 40 | -0,015 % | -0,002 % | 0,013 % | 35 % | -1,8 | rien de net |
| rare-retour-15, actions | 103 | 13 | -0,208 % | +0,114 % | 0,346 % | 42 % | -1,9 | trop tôt |
| fausse-cassure, actions | 118 | 47 | -0,233 % | +0,105 % | 0,282 % | 45 % | -1,9 | rien de net |
| sillage-euro, devises | 3 | 3 | -0,077 % | -0,068 % | 0,009 % | 0 % | -1,9 | trop tôt |
| lent-elan-240, actions | 80 | 11 | -0,881 % | -0,372 % | 0,322 % | 32 % | -1,9 | trop tôt |
| lent-retour-240, matières premières | 3 | 2 | -0,401 % | -0,213 % | 0,198 % | 33 % | -2,0 | trop tôt |
| meneurs, indices | 86 | 34 | -0,082 % | -0,050 % | 0,032 % | 48 % | -2,1 | à couper |
| ecart-suivi, actions | 55 | 17 | -0,318 % | +0,014 % | 0,343 % | 31 % | -2,1 | trop tôt |
| elan-15, matières premières | 36 | 24 | -0,265 % | -0,130 % | 0,136 % | 28 % | -2,2 | trop tôt |
| elan-15, actions | 860 | 115 | -0,301 % | +0,035 % | 0,330 % | 35 % | -2,3 | à couper |
| cassure, matières premières | 38 | 33 | -0,306 % | -0,229 % | 0,078 % | 34 % | -2,3 | à couper |
| lent-elan-60, matières premières | 4 | 3 | -0,921 % | -0,771 % | 0,150 % | 0 % | -2,4 | trop tôt |
| sillage-btc, crypto | 49 | 13 | -0,232 % | +0,255 % | 0,486 % | 35 % | -2,4 | trop tôt |
| elan-60, matières premières | 14 | 9 | -0,707 % | -0,570 % | 0,140 % | 21 % | -2,5 | trop tôt |
| rare-elan-15, matières premières | 4 | 2 | -1,192 % | -1,043 % | 0,150 % | 0 % | -2,5 | trop tôt |
| elan-60, devises | 34 | 15 | -0,076 % | -0,056 % | 0,023 % | 9 % | -2,6 | trop tôt |
| contre-btc, crypto | 49 | 13 | -0,741 % | -0,255 % | 0,486 % | 18 % | -2,6 | trop tôt |
| elan-5, matières premières | 84 | 52 | -0,206 % | -0,098 % | 0,109 % | 36 % | -2,9 | à couper |
| elan-60, actions | 412 | 50 | -0,373 % | -0,041 % | 0,337 % | 37 % | -2,9 | à couper |
| rattrapage, devises | 62 | 18 | -0,092 % | +0,008 % | 0,096 % | 27 % | -2,9 | trop tôt |
| meneurs, matières premières | 251 | 61 | -0,117 % | +0,020 % | 0,137 % | 39 % | -3,0 | à couper |
| elan-60, crypto | 12 | 4 | -1,138 % | -0,799 % | 0,339 % | 0 % | -3,0 | trop tôt |
| cassure, crypto | 13 | 8 | -0,607 % | -0,376 % | 0,231 % | 15 % | -3,2 | trop tôt |
| rare-elan-15, actions | 103 | 13 | -0,436 % | -0,114 % | 0,346 % | 38 % | -3,4 | trop tôt |
| meneurs, devises | 62 | 18 | -0,108 % | -0,008 % | 0,096 % | 24 % | -3,5 | trop tôt |
| lent-retour-240, devises | 5 | 3 | -0,160 % | -0,132 % | 0,032 % | 0 % | -3,6 | trop tôt |
| elan-5, devises | 350 | 72 | -0,037 % | -0,018 % | 0,019 % | 33 % | -3,6 | à couper |
| rattrapage, matières premières | 251 | 61 | -0,157 % | -0,020 % | 0,137 % | 34 % | -3,8 | à couper |
| meneurs, actions | 308 | 64 | -0,342 % | +0,045 % | 0,357 % | 30 % | -4,1 | à couper |
| contre-or, matières premières | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| rattrapage, crypto | 227 | 88 | -0,242 % | +0,125 % | 0,366 % | 33 % | -4,5 | à couper |
| europe-9h05-vente, indices | 8 | 2 | -0,041 % | -0,028 % | 0,013 % | 38 % | -4,8 | trop tôt |
| retour-60, actions | 412 | 50 | -0,292 % | +0,041 % | 0,337 % | 35 % | -4,8 | à couper |
| retour-5, actions | 865 | 136 | -0,298 % | +0,045 % | 0,316 % | 38 % | -5,1 | à couper |
| rattrapage, actions | 308 | 64 | -0,432 % | -0,045 % | 0,357 % | 29 % | -5,1 | à couper |
| elan-15, crypto | 39 | 17 | -0,730 % | -0,408 % | 0,321 % | 8 % | -5,2 | trop tôt |
| retour-15, actions | 860 | 115 | -0,371 % | -0,036 % | 0,330 % | 32 % | -5,6 | à couper |
| elan-5, actions | 865 | 136 | -0,389 % | -0,045 % | 0,316 % | 30 % | -7,4 | à couper |
| meneurs, crypto | 227 | 88 | -0,492 % | -0,125 % | 0,366 % | 25 % | -8,3 | à couper |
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
| rare-retour-15 | 133 | 49 | +0,662 % | +1,845 % | 1,248 % | 50 % | +2,7 | à confirmer |
| lent-retour-60 | 94 | 34 | +0,127 % | +1,380 % | 1,328 % | 45 % | +1,8 | rien de net |
| retour-60 | 448 | 128 | -0,189 % | +0,989 % | 1,213 % | 40 % | +1,6 | rien de net |
| lent-retour-240 | 88 | 37 | +0,342 % | +1,678 % | 1,272 % | 50 % | +1,1 | rien de net |
| retour-15 | 761 | 190 | -0,240 % | +0,767 % | 1,015 % | 40 % | +0,4 | rien de net |
| ecart-suivi | 45 | 14 | -0,414 % | +0,906 % | 1,585 % | 31 % | -0,7 | trop tôt |
| ecart-retour | 45 | 14 | -2,221 % | -0,906 % | 1,585 % | 22 % | -1,3 | trop tôt |
| retour-5 | 626 | 187 | -0,680 % | +0,355 % | 1,001 % | 38 % | -2,8 | à couper |
| fausse-cassure | 118 | 77 | -0,750 % | +0,663 % | 1,435 % | 31 % | -3,2 | à couper |
| lent-elan-240 | 88 | 37 | -2,996 % | -1,678 % | 1,272 % | 19 % | -4,4 | à couper |
| lent-elan-60 | 94 | 34 | -2,614 % | -1,380 % | 1,328 % | 27 % | -4,9 | à couper |
| rare-elan-15 | 133 | 49 | -3,018 % | -1,845 % | 1,248 % | 18 % | -5,4 | à couper |
| cassure | 118 | 77 | -2,077 % | -0,663 % | 1,435 % | 17 % | -5,4 | à couper |
| elan-5 | 626 | 187 | -1,385 % | -0,356 % | 1,001 % | 26 % | -7,2 | à couper |
| elan-15 | 761 | 190 | -1,768 % | -0,765 % | 1,017 % | 22 % | -7,5 | à couper |
| elan-60 | 448 | 128 | -2,155 % | -0,989 % | 1,213 % | 24 % | -7,8 | à couper |
| rattrapage | 769 | 97 | -1,861 % | +0,464 % | 2,331 % | 23 % | -9,5 | à couper |
| meneurs | 769 | 97 | -2,770 % | -0,464 % | 2,331 % | 16 % | -11,9 | à couper |

## Marchés chers (écart de plus de 0,5 %) : par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15, crypto | 33 | 33 | +2,465 % | +4,589 % | 2,198 % | 73 % | +2,7 | à confirmer |
| lent-retour-60, crypto | 23 | 23 | +2,595 % | +4,726 % | 2,211 % | 78 % | +2,1 | trop tôt |
| retour-60, crypto | 110 | 88 | +1,070 % | +3,028 % | 2,012 % | 57 % | +1,9 | rien de net |
| lent-retour-240, crypto | 31 | 24 | +0,522 % | +2,617 % | 2,143 % | 55 % | +1,1 | trop tôt |
| rare-retour-15, actions | 100 | 22 | +0,067 % | +0,940 % | 0,934 % | 43 % | +1,0 | trop tôt |
| retour-15, crypto | 154 | 119 | +0,264 % | +1,844 % | 1,580 % | 53 % | +0,7 | rien de net |
| lent-retour-240, actions | 57 | 14 | +0,243 % | +1,168 % | 0,798 % | 47 % | +0,3 | trop tôt |
| rattrapage, indices | 27 | 27 | +0,059 % | +0,677 % | 0,619 % | 56 % | +0,2 | trop tôt |
| retour-15, indices | 2 | 2 | +0,826 % | +1,506 % | 0,657 % | 50 % | +0,1 | trop tôt |
| lent-retour-60, actions | 71 | 13 | -0,672 % | +0,296 % | 1,042 % | 34 % | +0,1 | trop tôt |
| elan-5, indices | 3 | 3 | +0,066 % | +0,708 % | 0,639 % | 67 % | +0,1 | trop tôt |
| fausse-cassure, crypto | 31 | 28 | +0,006 % | +1,714 % | 1,700 % | 45 % | +0,0 | trop tôt |
| elan-15, indices | 2 | 2 | -2,187 % | -1,506 % | 0,657 % | 50 % | -0,3 | trop tôt |
| retour-5, crypto | 131 | 108 | -0,595 % | +0,912 % | 1,481 % | 51 % | -0,6 | rien de net |
| retour-15, actions | 605 | 108 | -0,371 % | +0,491 % | 0,873 % | 37 % | -0,6 | rien de net |
| ecart-suivi, actions | 45 | 14 | -0,414 % | +0,906 % | 1,585 % | 31 % | -0,7 | trop tôt |
| ecart-retour, actions | 45 | 14 | -2,221 % | -0,906 % | 1,585 % | 22 % | -1,3 | trop tôt |
| retour-60, actions | 337 | 61 | -0,600 % | +0,325 % | 0,954 % | 34 % | -1,5 | rien de net |
| retour-5, indices | 3 | 3 | -1,348 % | -0,708 % | 0,639 % | 33 % | -1,5 | trop tôt |
| lent-elan-60, actions | 71 | 13 | -1,258 % | -0,296 % | 1,042 % | 34 % | -1,6 | trop tôt |
| lent-elan-240, actions | 57 | 14 | -2,092 % | -1,168 % | 0,798 % | 19 % | -2,4 | trop tôt |
| rare-elan-15, actions | 100 | 22 | -1,813 % | -0,940 % | 0,934 % | 22 % | -2,8 | trop tôt |
| elan-60, actions | 337 | 61 | -1,250 % | -0,325 % | 0,954 % | 27 % | -3,6 | à couper |
| lent-elan-240, crypto | 31 | 24 | -4,657 % | -2,617 % | 2,143 % | 19 % | -3,8 | trop tôt |
| meneurs, indices | 27 | 27 | -1,296 % | -0,677 % | 0,619 % | 22 % | -4,0 | trop tôt |
| cassure, actions | 86 | 51 | -1,584 % | -0,265 % | 1,350 % | 21 % | -4,0 | à couper |
| elan-15, actions | 605 | 108 | -1,352 % | -0,488 % | 0,874 % | 25 % | -4,2 | à couper |
| cassure, crypto | 31 | 28 | -3,420 % | -1,714 % | 1,700 % | 6 % | -4,3 | trop tôt |
| elan-5, actions | 492 | 110 | -1,124 % | -0,215 % | 0,876 % | 27 % | -4,6 | à couper |
| rattrapage, actions | 280 | 64 | -1,433 % | +0,229 % | 1,688 % | 20 % | -4,9 | à couper |
| lent-elan-60, crypto | 23 | 23 | -6,802 % | -4,726 % | 2,211 % | 4 % | -5,2 | trop tôt |
| fausse-cassure, actions | 86 | 51 | -1,050 % | +0,265 % | 1,350 % | 26 % | -5,2 | à couper |
| rare-elan-15, crypto | 33 | 33 | -6,670 % | -4,589 % | 2,198 % | 6 % | -5,3 | à couper |
| meneurs, actions | 280 | 64 | -1,906 % | -0,229 % | 1,688 % | 21 % | -5,5 | à couper |
| retour-5, actions | 492 | 110 | -0,699 % | +0,213 % | 0,876 % | 35 % | -5,5 | à couper |
| rattrapage, matières premières | 22 | 20 | -0,584 % | +0,012 % | 0,582 % | 9 % | -5,9 | trop tôt |
| elan-5, crypto | 131 | 108 | -2,396 % | -0,912 % | 1,481 % | 19 % | -6,1 | à couper |
| meneurs, matières premières | 22 | 20 | -0,609 % | -0,012 % | 0,582 % | 5 % | -7,0 | trop tôt |
| elan-60, crypto | 110 | 88 | -4,938 % | -3,028 % | 2,012 % | 14 % | -7,4 | à couper |
| elan-15, crypto | 154 | 119 | -3,396 % | -1,844 % | 1,580 % | 13 % | -7,9 | à couper |
| rattrapage, crypto | 440 | 94 | -2,315 % | +0,622 % | 2,932 % | 23 % | -9,3 | à couper |
| meneurs, crypto | 440 | 94 | -3,518 % | -0,622 % | 2,932 % | 13 % | -12,5 | à couper |
| cassure, indices | 1 | 1 | -2,827 % | -2,243 % | 0,593 % | 0 % | n. d. | trop tôt |
| elan-60, indices | 1 | 1 | -1,224 % | -0,635 % | 0,593 % | 0 % | n. d. | trop tôt |
| fausse-cassure, indices | 1 | 1 | +1,655 % | +2,243 % | 0,593 % | 100 % | n. d. | trop tôt |
| retour-60, indices | 1 | 1 | +0,042 % | +0,635 % | 0,593 % | 100 % | n. d. | trop tôt |

## Avant frais : où une idée voit juste

Le brut est le résultat sans l'écart achat-vente. Une case au brut nettement positif (t de 2,0 ou plus) voit juste : si son net est négatif, le mouvement qu'elle attrape est plus petit que l'écart payé, et la piste est un marché moins cher ou une tenue plus longue. Sur 50 cases jugées, environ 1,2 passent ce seuil par hasard.

| Idée, classe | Trades | Essais | Brut moyen | t du brut | Écart moyen | Net moyen |
|---|---:|---:|---:|---:|---:|---:|
| retour-60, crypto, marchés chers | 110 | 88 | +3,028 % | +4,9 | 2,012 % | +1,070 % |
| retour-15, crypto, marchés chers | 154 | 119 | +1,844 % | +4,7 | 1,580 % | +0,264 % |
| rare-retour-15, crypto, marchés chers | 33 | 33 | +4,589 % | +4,3 | 2,198 % | +2,465 % |
| rattrapage, crypto, marchés chers | 440 | 94 | +0,622 % | +2,9 | 2,932 % | -2,315 % |
| retour-5, crypto, marchés chers | 131 | 108 | +0,912 % | +2,8 | 1,481 % | -0,595 % |
| rattrapage, crypto | 227 | 88 | +0,125 % | +2,1 | 0,366 % | -0,242 % |

## Par moment de la journée

Net moyen de chaque idée selon l'heure d'entrée, heure de Paris (nuit de 22 h à 8 h, matin de 8 h à 14 h, après-midi de 14 h à 18 h, soir de 18 h à 22 h), marchés courants, avec le t entre parenthèses. Une case vide n'a pas encore 30 essais.

| Idée | Nuit | Matin | Après-midi | Soir |
|---|---:|---:|---:|---:|
| cassure |  |  | -0,198 % (-1,3) |  |
| elan-15 | -0,271 % (-5,1) | -0,187 % (-2,7) | -0,267 % (-0,4) |  |
| elan-5 | -0,101 % (-2,6) | -0,160 % (-4,0) | -0,272 % (-3,3) | -0,612 % (-4,7) |
| fausse-cassure |  |  | -0,125 % (-0,9) |  |
| retour-15 | -0,134 % (+0,2) | -0,282 % (-3,5) | -0,302 % (-5,7) |  |
| retour-5 | -0,187 % (-2,2) | -0,139 % (-4,1) | -0,218 % (-2,0) | -0,194 % (-1,9) |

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
| Matières premières | 185 | -0,084 % | -0,084 % | +0,001 % | -30,32 € |
| Crypto | 92 | -0,117 % | -0,438 % | -0,321 % | -82,88 € |
| Devises | 292 | -0,004 % | -0,005 % | -0,001 % | -2,56 € |
| Indices | 140 | -0,019 % | -0,019 % | -0,000 % | -4,94 € |
| Actions | 237 | -0,220 % | -0,253 % | -0,033 % | -117,86 € |

## Promotion vers le compte Règles

Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : 300 trades, 100 essais, 15 jours de bourse, un t d'au moins 3,0, un net positif sur chaque moitié de la période et sans son meilleur jour, 30 ordres réels au résultat servi positif, et pas de verdict « à couper » dans le rejeu sur l'historique.

Aucune case ne les remplit. Les plus proches :

| Case | Net moyen | t | Conditions remplies | Ce qui manque |
|---|---:|---:|---:|---|
| cassure, indices | +0,050 % | +1,3 | 5 sur 9 | 61 trades sur 300 ; 34 essais sur 100 ; 4 jours sur 15 ; t de +1,3 pour 3,0 demandé |
| elan-5, indices | +0,038 % | +0,0 | 5 sur 9 | 75 trades sur 300 ; 32 essais sur 100 ; 5 jours sur 15 ; t de +0,0 pour 3,0 demandé |
| retour-60, crypto | +0,460 % | +1,8 | 4 sur 9 | 12 trades sur 300 ; 4 essais sur 100 ; 2 jours sur 15 ; t de +1,8 pour 3,0 demandé ; 1 ordre réel sur 30 |
| retour-5, devises | -0,001 % | -0,3 | 4 sur 9 | 72 essais sur 100 ; 5 jours sur 15 ; t de -0,3 pour 3,0 demandé ; une moitié de la période négative ; négatif sans son meilleur jour |
| elan-15, actions, marchés chers | -1,352 % | -4,2 | 4 sur 9 | 4 jours sur 15 ; t de -4,2 pour 3,0 demandé ; une moitié de la période négative ; négatif sans son meilleur jour ; 11 ordres réels sur 30 |

## Par jour

| Jour | Trades | Net moyen | Gagnants |
|---|---:|---:|---:|
| 2026-12-10 | 1536 | -0,637 % | 35 % |
| 2026-12-11 | 3114 | -0,719 % | 32 % |
| 2026-12-12 | 328 | -2,426 % | 23 % |
| 2026-12-13 | 536 | -1,215 % | 29 % |
| 2026-12-14 | 5074 | -0,634 % | 34 % |
| 2026-12-15 | 5050 | -0,638 % | 34 % |
