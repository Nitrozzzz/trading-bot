# Exploration : ce que donnent les idées

Du 10/12/2026 13:03 au 15/12/2026 17:26 (heure de Paris) : 14928 trades sur 1726 marchés, 998 passés en ordres réels sur le compte démo.

398 de ces trades ont été pris sur une cotation figée (achat = vente, écart nul) : ce prix ne se traitait pas, ils sont écartés des tableaux. Les ordres réels passés ainsi restent dans le tableau des ordres réels.

Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant 30 essais. « À couper » : t de -2,0 ou moins. « À confirmer » : t de 2,0 ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.

Deux bilans séparés : les marchés courants (0,5 % d'écart achat-vente au plus au moment du trade) et les marchés chers (au-dessus). Sur un marché cher, l'écart payé à chaque aller-retour dépasse souvent le mouvement attendu : les mélanger ferait couper une idée pour le seul coût de ces marchés.

## Par explorateur

Chaque idée appartient à un explorateur, qui regarde le marché sous un angle : Réaction (mouvements brusques de quelques minutes), Patience (mouvements plus rares, tenus plus longtemps), Horloge (heure de la journée), Liens (un marché qui en entraîne d'autres), Niveaux (creux et sommets des jours passés). Chaque idée ayant son miroir, le résultat moyen d'un explorateur ne dit rien : il vaut l'écart payé. Ce qui compte, c'est le mouvement que ses trades attrapent face à cet écart, et ce que montrent ses cases (idée et classe d'actifs).

| Explorateur | Idées | Trades | Mouvement moyen | Écart moyen | Cases jugées | À confirmer | À couper | Meilleure case |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Réaction | 12 | 8166 | 0,635 % | 0,238 % | 26 | 0 | 16 | cassure, indices : +0,059 %, t +1,6 |
| Horloge | 4 | 64 | 0,568 % | 0,084 % | 0 | 0 | 0 |  |
| Liens | 10 | 182 | 0,540 % | 0,304 % | 0 | 0 | 0 |  |
| Niveaux | 4 | 8 | 0,245 % | 0,014 % | 0 | 0 | 0 |  |
| Patience | 6 | 452 | 1,258 % | 0,305 % | 0 | 0 | 0 |  |
| Patience, marchés chers | 6 | 522 | 3,271 % | 1,301 % | 2 | 1 | 1 | rare-retour-15, crypto : +2,697 %, t +3,1 |
| Réaction, marchés chers | 12 | 5136 | 2,170 % | 1,404 % | 18 | 0 | 13 | retour-60, crypto : +1,086 %, t +1,7 |

## Par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| europe-9h05-achat | 8 | 2 | +0,015 % | +0,028 % | 0,013 % | 62 % | +1,8 | trop tôt |
| contre-euro | 3 | 3 | +0,058 % | +0,068 % | 0,009 % | 67 % | +1,5 | trop tôt |
| creux-reprise | 2 | 2 | +0,115 % | +0,129 % | 0,014 % | 50 % | +0,5 | trop tôt |
| us-15h35-vente | 24 | 2 | +0,218 % | +0,321 % | 0,108 % | 62 % | +0,4 | trop tôt |
| lent-elan-60 | 50 | 8 | -0,059 % | +0,234 % | 0,300 % | 36 % | +0,3 | trop tôt |
| sillage-dax | 3 | 2 | +0,151 % | +0,162 % | 0,013 % | 67 % | +0,2 | trop tôt |
| creux-ordre | 2 | 2 | +0,050 % | +0,064 % | 0,014 % | 50 % | +0,1 | trop tôt |
| creux-reprise-suivi | 2 | 2 | -0,047 % | -0,033 % | 0,014 % | 50 % | -0,2 | trop tôt |
| contre-dax | 3 | 2 | -0,173 % | -0,162 % | 0,013 % | 33 % | -0,2 | trop tôt |
| sillage-us500 | 35 | 10 | +0,098 % | +0,193 % | 0,095 % | 60 % | -0,4 | trop tôt |
| us-15h35-achat | 24 | 2 | -0,423 % | -0,321 % | 0,108 % | 33 % | -0,8 | trop tôt |
| creux-ordre-suivi | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| fausse-cassure | 286 | 97 | -0,072 % | +0,084 % | 0,133 % | 47 % | -1,1 | rien de net |
| rare-retour-15 | 113 | 14 | -0,145 % | +0,154 % | 0,320 % | 46 % | -1,1 | trop tôt |
| lent-retour-60 | 50 | 8 | -0,528 % | -0,234 % | 0,300 % | 42 % | -1,2 | trop tôt |
| ecart-retour | 55 | 17 | -0,346 % | -0,014 % | 0,343 % | 31 % | -1,2 | trop tôt |
| retour-60 | 405 | 60 | -0,134 % | +0,163 % | 0,298 % | 42 % | -1,3 | rien de net |
| contre-us500 | 35 | 10 | -0,287 % | -0,193 % | 0,095 % | 29 % | -1,5 | trop tôt |
| lent-elan-240 | 63 | 17 | -1,070 % | -0,554 % | 0,284 % | 33 % | -1,7 | trop tôt |
| lent-retour-240 | 63 | 17 | +0,037 % | +0,554 % | 0,284 % | 41 % | -1,7 | trop tôt |
| sillage-euro | 3 | 3 | -0,077 % | -0,068 % | 0,009 % | 0 % | -1,9 | trop tôt |
| sillage-btc | 48 | 12 | -0,209 % | +0,278 % | 0,486 % | 35 % | -2,0 | trop tôt |
| ecart-suivi | 55 | 17 | -0,318 % | +0,014 % | 0,343 % | 31 % | -2,1 | trop tôt |
| contre-btc | 48 | 12 | -0,764 % | -0,278 % | 0,486 % | 17 % | -3,0 | trop tôt |
| cassure | 286 | 97 | -0,240 % | -0,084 % | 0,133 % | 37 % | -3,0 | à couper |
| elan-15 | 1109 | 136 | -0,259 % | +0,009 % | 0,264 % | 36 % | -3,7 | à couper |
| elan-60 | 405 | 60 | -0,459 % | -0,163 % | 0,298 % | 29 % | -3,9 | à couper |
| contre-or | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| rare-elan-15 | 113 | 14 | -0,452 % | -0,154 % | 0,320 % | 35 % | -4,3 | trop tôt |
| europe-9h05-vente | 8 | 2 | -0,041 % | -0,028 % | 0,013 % | 38 % | -4,8 | trop tôt |
| retour-15 | 1109 | 136 | -0,277 % | -0,010 % | 0,264 % | 36 % | -4,9 | à couper |
| retour-5 | 1369 | 175 | -0,204 % | +0,020 % | 0,207 % | 43 % | -5,0 | à couper |
| elan-5 | 1369 | 175 | -0,244 % | -0,020 % | 0,207 % | 33 % | -6,7 | à couper |
| rattrapage | 859 | 88 | -0,266 % | -0,003 % | 0,253 % | 32 % | -7,3 | à couper |
| meneurs | 859 | 88 | -0,260 % | +0,003 % | 0,253 % | 33 % | -8,3 | à couper |
| sillage-or | 2 | 2 | -0,679 % | -0,219 % | 0,460 % | 0 % | -11,2 | trop tôt |

## Par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| lent-elan-240, devises | 5 | 3 | +0,104 % | +0,132 % | 0,032 % | 80 % | +2,5 | trop tôt |
| retour-60, crypto | 10 | 3 | +0,535 % | +0,880 % | 0,345 % | 90 % | +1,9 | trop tôt |
| rare-retour-15, matières premières | 4 | 2 | +0,893 % | +1,043 % | 0,150 % | 100 % | +1,8 | trop tôt |
| europe-9h05-achat, indices | 8 | 2 | +0,015 % | +0,028 % | 0,013 % | 62 % | +1,8 | trop tôt |
| retour-60, matières premières | 11 | 8 | +0,602 % | +0,741 % | 0,144 % | 64 % | +1,7 | trop tôt |
| cassure, indices | 58 | 32 | +0,059 % | +0,072 % | 0,012 % | 50 % | +1,6 | rien de net |
| contre-euro, devises | 3 | 3 | +0,058 % | +0,068 % | 0,009 % | 67 % | +1,5 | trop tôt |
| fausse-cassure, matières premières | 34 | 29 | +0,177 % | +0,256 % | 0,080 % | 50 % | +1,3 | trop tôt |
| fausse-cassure, crypto | 13 | 8 | +0,145 % | +0,376 % | 0,231 % | 54 % | +1,2 | trop tôt |
| rattrapage, indices | 71 | 29 | +0,048 % | +0,082 % | 0,033 % | 42 % | +0,8 | trop tôt |
| retour-15, crypto | 32 | 16 | -0,003 % | +0,304 % | 0,306 % | 56 % | +0,8 | trop tôt |
| us-15h35-vente, indices | 8 | 2 | +0,324 % | +0,333 % | 0,009 % | 50 % | +0,7 | trop tôt |
| lent-elan-240, matières premières | 3 | 2 | +0,024 % | +0,213 % | 0,198 % | 67 % | +0,5 | trop tôt |
| sillage-us500, indices | 15 | 6 | +0,136 % | +0,149 % | 0,013 % | 73 % | +0,5 | trop tôt |
| creux-reprise, matières premières | 2 | 2 | +0,115 % | +0,129 % | 0,014 % | 50 % | +0,5 | trop tôt |
| retour-60, devises | 34 | 15 | +0,035 % | +0,056 % | 0,023 % | 56 % | +0,4 | trop tôt |
| lent-elan-60, actions | 43 | 7 | -0,049 % | +0,286 % | 0,342 % | 42 % | +0,4 | trop tôt |
| us-15h35-vente, actions | 16 | 2 | +0,164 % | +0,314 % | 0,157 % | 69 % | +0,3 | trop tôt |
| sillage-dax, indices | 3 | 2 | +0,151 % | +0,162 % | 0,013 % | 67 % | +0,2 | trop tôt |
| elan-15, indices | 31 | 18 | -0,178 % | -0,153 % | 0,026 % | 45 % | +0,2 | trop tôt |
| creux-ordre, matières premières | 2 | 2 | +0,050 % | +0,064 % | 0,014 % | 50 % | +0,1 | trop tôt |
| lent-elan-240, indices | 2 | 2 | +0,034 % | +0,051 % | 0,017 % | 50 % | +0,1 | trop tôt |
| retour-15, matières premières | 36 | 24 | -0,005 % | +0,130 % | 0,136 % | 33 % | +0,1 | trop tôt |
| elan-5, indices | 75 | 32 | +0,038 % | +0,062 % | 0,024 % | 55 % | +0,0 | rien de net |
| fausse-cassure, devises | 70 | 39 | -0,012 % | +0,001 % | 0,013 % | 51 % | -0,1 | rien de net |
| retour-60, indices | 4 | 4 | -0,022 % | +0,008 % | 0,029 % | 25 % | -0,1 | trop tôt |
| elan-60, indices | 4 | 4 | -0,037 % | -0,008 % | 0,029 % | 50 % | -0,2 | trop tôt |
| creux-reprise-suivi, matières premières | 2 | 2 | -0,047 % | -0,033 % | 0,014 % | 50 % | -0,2 | trop tôt |
| contre-dax, indices | 3 | 2 | -0,173 % | -0,162 % | 0,013 % | 33 % | -0,2 | trop tôt |
| retour-15, devises | 176 | 42 | -0,026 % | -0,006 % | 0,021 % | 50 % | -0,2 | rien de net |
| lent-retour-240, indices | 2 | 2 | -0,069 % | -0,051 % | 0,017 % | 50 % | -0,2 | trop tôt |
| retour-5, devises | 350 | 72 | -0,001 % | +0,018 % | 0,019 % | 56 % | -0,3 | rien de net |
| retour-5, matières premières | 83 | 51 | -0,016 % | +0,093 % | 0,110 % | 48 % | -0,4 | rien de net |
| sillage-us500, actions | 20 | 10 | +0,070 % | +0,226 % | 0,157 % | 50 % | -0,5 | trop tôt |
| us-15h35-achat, indices | 8 | 2 | -0,342 % | -0,333 % | 0,009 % | 50 % | -0,7 | trop tôt |
| retour-15, indices | 31 | 18 | +0,127 % | +0,153 % | 0,026 % | 45 % | -0,7 | trop tôt |
| contre-us500, indices | 15 | 6 | -0,162 % | -0,149 % | 0,013 % | 27 % | -0,7 | trop tôt |
| us-15h35-achat, actions | 16 | 2 | -0,464 % | -0,314 % | 0,157 % | 25 % | -0,8 | trop tôt |
| elan-5, crypto | 34 | 21 | +0,003 % | +0,208 % | 0,204 % | 44 % | -0,8 | trop tôt |
| creux-ordre-suivi, matières premières | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| elan-15, devises | 176 | 42 | -0,014 % | +0,006 % | 0,021 % | 41 % | -1,2 | rien de net |
| ecart-retour, actions | 55 | 17 | -0,346 % | -0,014 % | 0,343 % | 31 % | -1,2 | trop tôt |
| lent-retour-60, actions | 43 | 7 | -0,620 % | -0,286 % | 0,342 % | 42 % | -1,3 | trop tôt |
| lent-retour-240, actions | 53 | 10 | +0,084 % | +0,685 % | 0,323 % | 45 % | -1,4 | trop tôt |
| contre-us500, actions | 20 | 10 | -0,381 % | -0,226 % | 0,157 % | 30 % | -1,5 | trop tôt |
| fausse-cassure, actions | 111 | 42 | -0,205 % | +0,130 % | 0,277 % | 44 % | -1,5 | rien de net |
| rare-retour-15, actions | 102 | 12 | -0,208 % | +0,113 % | 0,345 % | 42 % | -1,7 | trop tôt |
| cassure, devises | 70 | 39 | -0,015 % | -0,001 % | 0,013 % | 36 % | -1,7 | rien de net |
| retour-5, indices | 75 | 32 | -0,087 % | -0,062 % | 0,024 % | 39 % | -1,7 | rien de net |
| sillage-euro, devises | 3 | 3 | -0,077 % | -0,068 % | 0,009 % | 0 % | -1,9 | trop tôt |
| lent-elan-240, actions | 53 | 10 | -1,285 % | -0,685 % | 0,323 % | 26 % | -1,9 | trop tôt |
| lent-retour-240, matières premières | 3 | 2 | -0,401 % | -0,213 % | 0,198 % | 33 % | -2,0 | trop tôt |
| retour-5, crypto | 34 | 21 | -0,412 % | -0,208 % | 0,204 % | 32 % | -2,0 | trop tôt |
| sillage-btc, crypto | 48 | 12 | -0,209 % | +0,278 % | 0,486 % | 35 % | -2,0 | trop tôt |
| cassure, actions | 111 | 42 | -0,466 % | -0,130 % | 0,277 % | 35 % | -2,1 | à couper |
| ecart-suivi, actions | 55 | 17 | -0,318 % | +0,014 % | 0,343 % | 31 % | -2,1 | trop tôt |
| fausse-cassure, indices | 58 | 32 | -0,085 % | -0,072 % | 0,012 % | 41 % | -2,2 | à couper |
| elan-15, matières premières | 36 | 24 | -0,265 % | -0,130 % | 0,136 % | 28 % | -2,2 | trop tôt |
| cassure, matières premières | 34 | 29 | -0,335 % | -0,256 % | 0,080 % | 32 % | -2,3 | trop tôt |
| rare-elan-15, matières premières | 4 | 2 | -1,192 % | -1,043 % | 0,150 % | 0 % | -2,5 | trop tôt |
| meneurs, indices | 71 | 29 | -0,116 % | -0,082 % | 0,033 % | 44 % | -2,5 | trop tôt |
| elan-60, matières premières | 11 | 8 | -0,881 % | -0,741 % | 0,144 % | 18 % | -2,5 | trop tôt |
| meneurs, matières premières | 226 | 56 | -0,104 % | +0,029 % | 0,133 % | 40 % | -2,6 | à couper |
| elan-60, devises | 34 | 15 | -0,076 % | -0,056 % | 0,023 % | 9 % | -2,6 | trop tôt |
| elan-15, actions | 834 | 103 | -0,300 % | +0,034 % | 0,329 % | 36 % | -2,7 | à couper |
| elan-5, matières premières | 83 | 51 | -0,203 % | -0,093 % | 0,110 % | 36 % | -2,7 | à couper |
| elan-60, crypto | 10 | 3 | -1,224 % | -0,880 % | 0,345 % | 0 % | -2,9 | trop tôt |
| rattrapage, devises | 62 | 18 | -0,092 % | +0,008 % | 0,096 % | 27 % | -2,9 | trop tôt |
| contre-btc, crypto | 48 | 12 | -0,764 % | -0,278 % | 0,486 % | 17 % | -3,0 | trop tôt |
| rare-elan-15, actions | 102 | 12 | -0,434 % | -0,113 % | 0,345 % | 38 % | -3,0 | trop tôt |
| elan-60, actions | 346 | 44 | -0,466 % | -0,136 % | 0,331 % | 32 % | -3,0 | à couper |
| cassure, crypto | 13 | 8 | -0,607 % | -0,376 % | 0,231 % | 15 % | -3,2 | trop tôt |
| meneurs, actions | 288 | 60 | -0,296 % | +0,084 % | 0,353 % | 31 % | -3,5 | à couper |
| meneurs, devises | 62 | 18 | -0,108 % | -0,008 % | 0,096 % | 24 % | -3,5 | trop tôt |
| rattrapage, matières premières | 226 | 56 | -0,163 % | -0,029 % | 0,133 % | 34 % | -3,6 | à couper |
| lent-retour-240, devises | 5 | 3 | -0,160 % | -0,132 % | 0,032 % | 0 % | -3,6 | trop tôt |
| elan-5, devises | 350 | 72 | -0,037 % | -0,018 % | 0,019 % | 33 % | -3,6 | à couper |
| retour-60, actions | 346 | 44 | -0,194 % | +0,136 % | 0,331 % | 39 % | -3,9 | à couper |
| contre-or, matières premières | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| rattrapage, crypto | 212 | 83 | -0,261 % | +0,104 % | 0,365 % | 33 % | -4,6 | à couper |
| europe-9h05-vente, indices | 8 | 2 | -0,041 % | -0,028 % | 0,013 % | 38 % | -4,8 | trop tôt |
| elan-15, crypto | 32 | 16 | -0,612 % | -0,304 % | 0,306 % | 9 % | -4,8 | trop tôt |
| rattrapage, actions | 288 | 60 | -0,465 % | -0,084 % | 0,353 % | 28 % | -5,2 | à couper |
| retour-15, actions | 834 | 103 | -0,368 % | -0,035 % | 0,329 % | 32 % | -5,6 | à couper |
| retour-5, actions | 827 | 121 | -0,310 % | +0,031 % | 0,313 % | 37 % | -5,8 | à couper |
| elan-5, actions | 827 | 121 | -0,372 % | -0,031 % | 0,313 % | 31 % | -6,9 | à couper |
| meneurs, crypto | 212 | 83 | -0,469 % | -0,104 % | 0,365 % | 26 % | -7,7 | à couper |
| sillage-or, matières premières | 2 | 2 | -0,679 % | -0,219 % | 0,460 % | 0 % | -11,2 | trop tôt |
| lent-elan-60, matières premières | 1 | 1 | -0,212 % | -0,056 % | 0,156 % | 0 % | n. d. | trop tôt |
| lent-elan-60, devises | 6 | 1 | -0,112 % | -0,087 % | 0,026 % | 0 % | n. d. | trop tôt |
| lent-retour-60, matières premières | 1 | 1 | -0,101 % | +0,056 % | 0,156 % | 0 % | n. d. | trop tôt |
| lent-retour-60, devises | 6 | 1 | +0,063 % | +0,087 % | 0,026 % | 50 % | n. d. | trop tôt |
| rare-elan-15, crypto | 2 | 1 | -0,813 % | -0,703 % | 0,110 % | 0 % | n. d. | trop tôt |
| rare-elan-15, devises | 5 | 1 | -0,081 % | -0,054 % | 0,028 % | 0 % | n. d. | trop tôt |
| rare-retour-15, crypto | 2 | 1 | +0,593 % | +0,703 % | 0,110 % | 100 % | n. d. | trop tôt |
| rare-retour-15, devises | 5 | 1 | +0,028 % | +0,054 % | 0,028 % | 60 % | n. d. | trop tôt |

## Marchés chers (écart de plus de 0,5 %) : par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15 | 129 | 45 | +0,646 % | +1,757 % | 1,190 % | 50 % | +2,9 | à confirmer |
| lent-retour-60 | 68 | 31 | +0,769 % | +2,099 % | 1,410 % | 50 % | +1,8 | rien de net |
| retour-60 | 373 | 116 | -0,079 % | +1,093 % | 1,219 % | 42 % | +1,4 | rien de net |
| lent-retour-240 | 64 | 31 | +0,717 % | +2,228 % | 1,410 % | 59 % | +1,4 | rien de net |
| retour-15 | 728 | 178 | -0,255 % | +0,740 % | 1,007 % | 39 % | +0,4 | rien de net |
| ecart-suivi | 45 | 14 | -0,414 % | +0,906 % | 1,585 % | 31 % | -0,7 | trop tôt |
| ecart-retour | 45 | 14 | -2,221 % | -0,906 % | 1,585 % | 22 % | -1,3 | trop tôt |
| fausse-cassure | 102 | 65 | -0,451 % | +0,821 % | 1,291 % | 32 % | -2,2 | à couper |
| retour-5 | 598 | 173 | -0,601 % | +0,416 % | 0,990 % | 38 % | -2,6 | à couper |
| lent-elan-240 | 64 | 31 | -3,716 % | -2,228 % | 1,410 % | 16 % | -4,5 | à couper |
| lent-elan-60 | 68 | 31 | -3,409 % | -2,099 % | 1,410 % | 18 % | -4,8 | à couper |
| rare-elan-15 | 129 | 45 | -2,861 % | -1,757 % | 1,190 % | 18 % | -5,2 | à couper |
| cassure | 102 | 65 | -2,099 % | -0,821 % | 1,291 % | 18 % | -5,5 | à couper |
| elan-15 | 728 | 178 | -1,729 % | -0,738 % | 1,008 % | 23 % | -7,1 | à couper |
| elan-60 | 373 | 116 | -2,253 % | -1,093 % | 1,219 % | 23 % | -7,3 | à couper |
| elan-5 | 598 | 173 | -1,431 % | -0,418 % | 0,990 % | 26 % | -7,6 | à couper |
| rattrapage | 722 | 92 | -1,751 % | +0,489 % | 2,248 % | 23 % | -9,3 | à couper |
| meneurs | 722 | 92 | -2,707 % | -0,489 % | 2,248 % | 16 % | -11,2 | à couper |

## Marchés chers (écart de plus de 0,5 %) : par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15, crypto | 30 | 30 | +2,697 % | +4,685 % | 2,050 % | 77 % | +3,1 | à confirmer |
| lent-retour-60, crypto | 22 | 22 | +2,613 % | +4,798 % | 2,266 % | 77 % | +2,0 | trop tôt |
| retour-60, crypto | 97 | 82 | +1,086 % | +3,042 % | 2,003 % | 57 % | +1,7 | rien de net |
| fausse-cassure, crypto | 27 | 24 | +0,664 % | +2,181 % | 1,502 % | 48 % | +1,4 | trop tôt |
| lent-retour-240, crypto | 26 | 20 | +0,315 % | +2,475 % | 2,223 % | 58 % | +1,2 | trop tôt |
| rare-retour-15, actions | 99 | 21 | +0,025 % | +0,870 % | 0,929 % | 42 % | +0,8 | trop tôt |
| lent-retour-240, actions | 38 | 11 | +0,992 % | +2,059 % | 0,853 % | 61 % | +0,7 | trop tôt |
| retour-15, crypto | 140 | 113 | +0,311 % | +1,911 % | 1,593 % | 52 % | +0,6 | rien de net |
| lent-retour-60, actions | 46 | 11 | -0,113 % | +0,809 % | 1,000 % | 37 % | +0,3 | trop tôt |
| retour-15, indices | 2 | 2 | +0,826 % | +1,506 % | 0,657 % | 50 % | +0,1 | trop tôt |
| rattrapage, indices | 26 | 26 | +0,027 % | +0,646 % | 0,620 % | 54 % | +0,1 | trop tôt |
| elan-5, indices | 3 | 3 | +0,066 % | +0,708 % | 0,639 % | 67 % | +0,1 | trop tôt |
| elan-15, indices | 2 | 2 | -2,187 % | -1,506 % | 0,657 % | 50 % | -0,3 | trop tôt |
| retour-5, crypto | 119 | 101 | -0,205 % | +1,247 % | 1,440 % | 50 % | -0,3 | rien de net |
| ecart-suivi, actions | 45 | 14 | -0,414 % | +0,906 % | 1,585 % | 31 % | -0,7 | trop tôt |
| retour-15, actions | 586 | 98 | -0,393 % | +0,458 % | 0,867 % | 36 % | -0,7 | rien de net |
| ecart-retour, actions | 45 | 14 | -2,221 % | -0,906 % | 1,585 % | 22 % | -1,3 | trop tôt |
| retour-60, actions | 276 | 53 | -0,488 % | +0,408 % | 0,943 % | 37 % | -1,4 | rien de net |
| retour-5, indices | 3 | 3 | -1,348 % | -0,708 % | 0,639 % | 33 % | -1,5 | trop tôt |
| lent-elan-60, actions | 46 | 11 | -1,728 % | -0,809 % | 1,000 % | 24 % | -1,6 | trop tôt |
| rare-elan-15, actions | 99 | 21 | -1,715 % | -0,870 % | 0,929 % | 22 % | -2,5 | trop tôt |
| lent-elan-240, actions | 38 | 11 | -3,125 % | -2,059 % | 0,853 % | 13 % | -2,8 | trop tôt |
| elan-60, actions | 276 | 53 | -1,305 % | -0,408 % | 0,943 % | 25 % | -3,0 | à couper |
| cassure, actions | 74 | 41 | -1,506 % | -0,305 % | 1,223 % | 23 % | -3,6 | à couper |
| elan-15, actions | 586 | 98 | -1,309 % | -0,455 % | 0,869 % | 25 % | -3,7 | à couper |
| meneurs, indices | 26 | 26 | -1,267 % | -0,646 % | 0,620 % | 23 % | -3,8 | trop tôt |
| lent-elan-240, crypto | 26 | 20 | -4,579 % | -2,475 % | 2,223 % | 19 % | -3,8 | trop tôt |
| fausse-cassure, actions | 74 | 41 | -0,886 % | +0,305 % | 1,223 % | 26 % | -4,4 | à couper |
| rattrapage, actions | 260 | 60 | -1,358 % | +0,228 % | 1,615 % | 19 % | -4,4 | à couper |
| cassure, crypto | 27 | 24 | -3,696 % | -2,181 % | 1,502 % | 4 % | -4,5 | trop tôt |
| elan-5, actions | 476 | 101 | -1,127 % | -0,218 % | 0,880 % | 27 % | -4,7 | à couper |
| meneurs, actions | 260 | 60 | -1,826 % | -0,228 % | 1,615 % | 21 % | -5,0 | à couper |
| lent-elan-60, crypto | 22 | 22 | -6,924 % | -4,798 % | 2,266 % | 5 % | -5,1 | trop tôt |
| rare-elan-15, crypto | 30 | 30 | -6,643 % | -4,685 % | 2,050 % | 3 % | -5,4 | à couper |
| retour-5, actions | 476 | 101 | -0,695 % | +0,216 % | 0,880 % | 35 % | -5,4 | à couper |
| rattrapage, matières premières | 21 | 19 | -0,585 % | +0,007 % | 0,581 % | 10 % | -5,6 | trop tôt |
| elan-5, crypto | 119 | 101 | -2,682 % | -1,247 % | 1,440 % | 18 % | -6,3 | à couper |
| meneurs, matières premières | 21 | 19 | -0,602 % | -0,007 % | 0,581 % | 5 % | -6,6 | trop tôt |
| elan-60, crypto | 97 | 82 | -4,948 % | -3,042 % | 2,003 % | 14 % | -6,9 | à couper |
| elan-15, crypto | 140 | 113 | -3,484 % | -1,911 % | 1,593 % | 14 % | -7,5 | à couper |
| rattrapage, crypto | 415 | 89 | -2,167 % | +0,667 % | 2,831 % | 23 % | -9,2 | à couper |
| meneurs, crypto | 415 | 89 | -3,456 % | -0,667 % | 2,831 % | 13 % | -12,1 | à couper |
| cassure, indices | 1 | 1 | -2,827 % | -2,243 % | 0,593 % | 0 % | n. d. | trop tôt |
| fausse-cassure, indices | 1 | 1 | +1,655 % | +2,243 % | 0,593 % | 100 % | n. d. | trop tôt |

## Avant frais : où une idée voit juste

Le brut est le résultat sans l'écart achat-vente. Une case au brut nettement positif (t de 2,0 ou plus) voit juste : si son net est négatif, le mouvement qu'elle attrape est plus petit que l'écart payé, et la piste est un marché moins cher ou une tenue plus longue. Sur 46 cases jugées, environ 1,2 passent ce seuil par hasard.

| Idée, classe | Trades | Essais | Brut moyen | t du brut | Écart moyen | Net moyen |
|---|---:|---:|---:|---:|---:|---:|
| rare-retour-15, crypto, marchés chers | 30 | 30 | +4,685 % | +4,6 | 2,050 % | +2,697 % |
| retour-60, crypto, marchés chers | 97 | 82 | +3,042 % | +4,6 | 2,003 % | +1,086 % |
| retour-15, crypto, marchés chers | 140 | 113 | +1,911 % | +4,5 | 1,593 % | +0,311 % |
| rattrapage, crypto, marchés chers | 415 | 89 | +0,667 % | +3,2 | 2,831 % | -2,167 % |
| retour-5, crypto, marchés chers | 119 | 101 | +1,247 % | +3,1 | 1,440 % | -0,205 % |

## Par moment de la journée

Net moyen de chaque idée selon l'heure d'entrée, heure de Paris (nuit de 22 h à 8 h, matin de 8 h à 14 h, après-midi de 14 h à 18 h, soir de 18 h à 22 h), marchés courants, avec le t entre parenthèses. Une case vide n'a pas encore 30 essais.

| Idée | Nuit | Matin | Après-midi | Soir |
|---|---:|---:|---:|---:|
| cassure |  |  | -0,198 % (-1,3) |  |
| elan-15 | -0,271 % (-5,1) | -0,187 % (-2,7) | -0,271 % (-0,5) |  |
| elan-5 | -0,101 % (-2,6) | -0,160 % (-4,0) | -0,271 % (-3,2) |  |
| fausse-cassure |  |  | -0,125 % (-0,9) |  |
| retour-15 | -0,134 % (+0,2) | -0,282 % (-3,5) | -0,295 % (-5,2) |  |
| retour-5 | -0,187 % (-2,2) | -0,139 % (-4,1) | -0,220 % (-2,1) |  |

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
| Matières premières | 180 | -0,087 % | -0,086 % | +0,001 % | -30,43 € |
| Crypto | 88 | -0,130 % | -0,467 % | -0,337 % | -84,50 € |
| Devises | 292 | -0,004 % | -0,005 % | -0,001 % | -2,56 € |
| Indices | 123 | -0,007 % | -0,007 % | +0,000 % | -1,65 € |
| Actions | 233 | -0,214 % | -0,247 % | -0,034 % | -113,09 € |

## Promotion vers le compte Règles

Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : 300 trades, 100 essais, 15 jours de bourse, un t d'au moins 3,0, un net positif sur chaque moitié de la période et sans son meilleur jour, 30 ordres réels au résultat servi positif, et pas de verdict « à couper » dans le rejeu sur l'historique.

Aucune case ne les remplit. Les plus proches :

| Case | Net moyen | t | Conditions remplies | Ce qui manque |
|---|---:|---:|---:|---|
| cassure, indices | +0,059 % | +1,6 | 5 sur 9 | 58 trades sur 300 ; 32 essais sur 100 ; 4 jours sur 15 ; t de +1,6 pour 3,0 demandé |
| elan-5, indices | +0,038 % | +0,0 | 5 sur 9 | 75 trades sur 300 ; 32 essais sur 100 ; 5 jours sur 15 ; t de +0,0 pour 3,0 demandé |
| rare-retour-15, crypto, marchés chers | +2,697 % | +3,1 | 4 sur 9 | 30 trades sur 300 ; 30 essais sur 100 ; 3 jours sur 15 ; 0 ordre réel sur 30 |
| retour-60, crypto | +0,535 % | +1,9 | 4 sur 9 | 10 trades sur 300 ; 3 essais sur 100 ; 2 jours sur 15 ; t de +1,9 pour 3,0 demandé ; 1 ordre réel sur 30 |
| retour-5, devises | -0,001 % | -0,3 | 4 sur 9 | 72 essais sur 100 ; 5 jours sur 15 ; t de -0,3 pour 3,0 demandé ; une moitié de la période négative ; négatif sans son meilleur jour |

## Par jour

| Jour | Trades | Net moyen | Gagnants |
|---|---:|---:|---:|
| 2026-12-10 | 1536 | -0,637 % | 35 % |
| 2026-12-11 | 3114 | -0,719 % | 32 % |
| 2026-12-12 | 328 | -2,426 % | 23 % |
| 2026-12-13 | 536 | -1,215 % | 29 % |
| 2026-12-14 | 5074 | -0,634 % | 34 % |
| 2026-12-15 | 3942 | -0,545 % | 34 % |
