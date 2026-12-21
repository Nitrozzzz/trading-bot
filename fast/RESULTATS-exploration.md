# Exploration : ce que donnent les idées

Du 10/12/2026 13:03 au 16/12/2026 10:32 (heure de Paris) : 18348 trades sur 1947 marchés, 1141 passés en ordres réels sur le compte démo.

398 de ces trades ont été pris sur une cotation figée (achat = vente, écart nul) : ce prix ne se traitait pas, ils sont écartés des tableaux. Les ordres réels passés ainsi restent dans le tableau des ordres réels.

Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant 30 essais. « À couper » : t de -2,0 ou moins. « À confirmer » : t de 2,0 ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.

Deux bilans séparés : les marchés courants (0,5 % d'écart achat-vente au plus au moment du trade) et les marchés chers (au-dessus). Sur un marché cher, l'écart payé à chaque aller-retour dépasse souvent le mouvement attendu : les mélanger ferait couper une idée pour le seul coût de ces marchés.

## Par explorateur

Chaque idée appartient à un explorateur, qui regarde le marché sous un angle : Réaction (mouvements brusques de quelques minutes), Patience (mouvements plus rares, tenus plus longtemps), Horloge (heure de la journée), Liens (un marché qui en entraîne d'autres), Niveaux (creux et sommets des jours passés). Chaque idée ayant son miroir, le résultat moyen d'un explorateur ne dit rien : il vaut l'écart payé. Ce qui compte, c'est le mouvement que ses trades attrapent face à cet écart, et ce que montrent ses cases (idée et classe d'actifs).

| Explorateur | Idées | Trades | Mouvement moyen | Écart moyen | Cases jugées | À confirmer | À couper | Meilleure case |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Réaction | 12 | 10035 | 0,614 % | 0,236 % | 30 | 0 | 20 | cassure, indices : +0,056 %, t +1,5 |
| Horloge | 4 | 72 | 0,515 % | 0,076 % | 0 | 0 | 0 |  |
| Liens | 10 | 210 | 0,540 % | 0,297 % | 0 | 0 | 0 |  |
| Niveaux | 4 | 9 | 0,240 % | 0,014 % | 0 | 0 | 0 |  |
| Patience | 6 | 810 | 1,227 % | 0,311 % | 0 | 0 | 0 |  |
| Patience, marchés chers | 6 | 804 | 3,347 % | 1,328 % | 6 | 2 | 3 | rare-retour-15, crypto : +2,933 %, t +3,3 |
| Réaction, marchés chers | 12 | 6010 | 2,199 % | 1,424 % | 20 | 0 | 14 | retour-60, crypto : +1,088 %, t +2,0 |

## Par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| europe-9h05-achat | 12 | 3 | +0,031 % | +0,043 % | 0,013 % | 58 % | +1,9 | trop tôt |
| contre-euro | 5 | 5 | +0,025 % | +0,034 % | 0,009 % | 60 % | +0,7 | trop tôt |
| creux-reprise | 2 | 2 | +0,115 % | +0,129 % | 0,014 % | 50 % | +0,5 | trop tôt |
| us-15h35-vente | 24 | 2 | +0,218 % | +0,321 % | 0,108 % | 62 % | +0,4 | trop tôt |
| sillage-dax | 4 | 3 | +0,133 % | +0,143 % | 0,012 % | 75 % | +0,3 | trop tôt |
| lent-elan-60 | 88 | 15 | -0,292 % | +0,009 % | 0,315 % | 39 % | +0,2 | trop tôt |
| creux-ordre | 2 | 2 | +0,050 % | +0,064 % | 0,014 % | 50 % | +0,1 | trop tôt |
| contre-dax | 4 | 3 | -0,154 % | -0,143 % | 0,012 % | 25 % | -0,5 | trop tôt |
| creux-reprise-suivi | 3 | 3 | -0,102 % | -0,088 % | 0,014 % | 33 % | -0,7 | trop tôt |
| us-15h35-achat | 24 | 2 | -0,423 % | -0,321 % | 0,108 % | 33 % | -0,8 | trop tôt |
| contre-us500 | 40 | 12 | -0,229 % | -0,128 % | 0,098 % | 32 % | -0,8 | trop tôt |
| rare-retour-15 | 143 | 22 | -0,018 % | +0,270 % | 0,304 % | 50 % | -1,0 | trop tôt |
| sillage-us500 | 40 | 12 | +0,027 % | +0,128 % | 0,098 % | 55 % | -1,0 | trop tôt |
| creux-ordre-suivi | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| sillage-euro | 5 | 5 | -0,044 % | -0,034 % | 0,009 % | 20 % | -1,2 | trop tôt |
| cassure | 347 | 123 | -0,190 % | -0,033 % | 0,132 % | 39 % | -1,3 | rien de net |
| lent-elan-240 | 174 | 29 | -0,549 % | -0,109 % | 0,315 % | 45 % | -1,6 | trop tôt |
| ecart-suivi | 72 | 23 | -0,237 % | +0,090 % | 0,338 % | 33 % | -1,7 | trop tôt |
| lent-retour-60 | 88 | 15 | -0,310 % | -0,009 % | 0,315 % | 43 % | -1,8 | trop tôt |
| fausse-cassure | 348 | 123 | -0,127 % | +0,038 % | 0,133 % | 43 % | -2,1 | à couper |
| ecart-retour | 72 | 23 | -0,417 % | -0,090 % | 0,338 % | 28 % | -2,4 | trop tôt |
| retour-60 | 526 | 79 | -0,225 % | +0,066 % | 0,294 % | 39 % | -2,5 | à couper |
| contre-btc | 54 | 15 | -0,662 % | -0,175 % | 0,486 % | 20 % | -2,7 | trop tôt |
| sillage-btc | 54 | 15 | -0,313 % | +0,175 % | 0,486 % | 31 % | -2,8 | trop tôt |
| lent-retour-240 | 174 | 29 | -0,331 % | +0,109 % | 0,315 % | 31 % | -3,2 | trop tôt |
| elan-15 | 1330 | 174 | -0,263 % | +0,002 % | 0,258 % | 36 % | -3,3 | à couper |
| europe-9h05-vente | 12 | 3 | -0,056 % | -0,043 % | 0,013 % | 33 % | -3,4 | trop tôt |
| elan-60 | 526 | 79 | -0,357 % | -0,066 % | 0,294 % | 34 % | -4,0 | à couper |
| rare-elan-15 | 143 | 22 | -0,558 % | -0,270 % | 0,304 % | 31 % | -4,0 | trop tôt |
| contre-or | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| retour-5 | 1691 | 221 | -0,177 % | +0,044 % | 0,204 % | 43 % | -4,7 | à couper |
| retour-15 | 1330 | 174 | -0,267 % | -0,003 % | 0,258 % | 36 % | -5,8 | à couper |
| elan-5 | 1691 | 221 | -0,265 % | -0,044 % | 0,204 % | 32 % | -7,8 | à couper |
| rattrapage | 1051 | 106 | -0,258 % | +0,008 % | 0,256 % | 32 % | -8,0 | à couper |
| meneurs | 1051 | 106 | -0,274 % | -0,008 % | 0,256 % | 32 % | -9,4 | à couper |
| sillage-or | 2 | 2 | -0,679 % | -0,219 % | 0,460 % | 0 % | -11,2 | trop tôt |

## Par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| europe-9h05-achat, indices | 12 | 3 | +0,031 % | +0,043 % | 0,013 % | 58 % | +1,9 | trop tôt |
| rare-retour-15, matières premières | 4 | 2 | +0,893 % | +1,043 % | 0,150 % | 100 % | +1,8 | trop tôt |
| retour-60, crypto | 12 | 4 | +0,460 % | +0,799 % | 0,339 % | 83 % | +1,8 | trop tôt |
| lent-elan-240, devises | 6 | 4 | +0,082 % | +0,110 % | 0,031 % | 67 % | +1,7 | trop tôt |
| retour-60, matières premières | 14 | 9 | +0,434 % | +0,570 % | 0,140 % | 64 % | +1,6 | trop tôt |
| cassure, indices | 65 | 36 | +0,056 % | +0,070 % | 0,013 % | 54 % | +1,5 | rien de net |
| lent-retour-60, matières premières | 4 | 3 | +0,621 % | +0,771 % | 0,150 % | 75 % | +1,4 | trop tôt |
| fausse-cassure, crypto | 13 | 8 | +0,145 % | +0,376 % | 0,231 % | 54 % | +1,2 | trop tôt |
| retour-15, crypto | 40 | 18 | +0,089 % | +0,415 % | 0,325 % | 65 % | +1,1 | trop tôt |
| fausse-cassure, matières premières | 42 | 36 | +0,108 % | +0,185 % | 0,077 % | 45 % | +1,0 | rien de net |
| contre-euro, devises | 5 | 5 | +0,025 % | +0,034 % | 0,009 % | 60 % | +0,7 | trop tôt |
| us-15h35-vente, indices | 8 | 2 | +0,324 % | +0,333 % | 0,009 % | 50 % | +0,7 | trop tôt |
| rare-retour-15, devises | 10 | 3 | +0,005 % | +0,025 % | 0,021 % | 50 % | +0,6 | trop tôt |
| sillage-us500, indices | 15 | 6 | +0,136 % | +0,149 % | 0,013 % | 73 % | +0,5 | trop tôt |
| creux-reprise, matières premières | 2 | 2 | +0,115 % | +0,129 % | 0,014 % | 50 % | +0,5 | trop tôt |
| elan-60, indices | 5 | 5 | +0,105 % | +0,144 % | 0,039 % | 60 % | +0,5 | trop tôt |
| rattrapage, indices | 97 | 41 | +0,015 % | +0,050 % | 0,034 % | 38 % | +0,4 | rien de net |
| sillage-dax, indices | 4 | 3 | +0,133 % | +0,143 % | 0,012 % | 75 % | +0,3 | trop tôt |
| retour-60, devises | 54 | 21 | +0,034 % | +0,054 % | 0,022 % | 59 % | +0,3 | trop tôt |
| lent-elan-60, actions | 78 | 14 | -0,273 % | +0,057 % | 0,346 % | 44 % | +0,3 | trop tôt |
| us-15h35-vente, actions | 16 | 2 | +0,164 % | +0,314 % | 0,157 % | 69 % | +0,3 | trop tôt |
| fausse-cassure, devises | 96 | 50 | -0,015 % | -0,001 % | 0,013 % | 47 % | +0,3 | rien de net |
| elan-5, indices | 88 | 37 | +0,028 % | +0,052 % | 0,024 % | 56 % | +0,3 | rien de net |
| creux-ordre, matières premières | 2 | 2 | +0,050 % | +0,064 % | 0,014 % | 50 % | +0,1 | trop tôt |
| lent-elan-240, indices | 2 | 2 | +0,034 % | +0,051 % | 0,017 % | 50 % | +0,1 | trop tôt |
| retour-5, devises | 456 | 90 | +0,001 % | +0,020 % | 0,020 % | 55 % | -0,0 | rien de net |
| retour-15, indices | 35 | 22 | +0,148 % | +0,174 % | 0,026 % | 49 % | -0,1 | trop tôt |
| lent-retour-240, matières premières | 5 | 4 | -0,089 % | +0,067 % | 0,162 % | 40 % | -0,1 | trop tôt |
| lent-retour-240, indices | 2 | 2 | -0,069 % | -0,051 % | 0,017 % | 50 % | -0,2 | trop tôt |
| contre-dax, indices | 4 | 3 | -0,154 % | -0,143 % | 0,012 % | 25 % | -0,5 | trop tôt |
| retour-15, devises | 239 | 51 | -0,033 % | -0,013 % | 0,021 % | 47 % | -0,5 | rien de net |
| retour-15, matières premières | 39 | 27 | -0,049 % | +0,080 % | 0,130 % | 31 % | -0,5 | trop tôt |
| elan-15, indices | 35 | 22 | -0,200 % | -0,174 % | 0,026 % | 43 % | -0,5 | trop tôt |
| us-15h35-achat, indices | 8 | 2 | -0,342 % | -0,333 % | 0,009 % | 50 % | -0,7 | trop tôt |
| creux-reprise-suivi, matières premières | 3 | 3 | -0,102 % | -0,088 % | 0,014 % | 33 % | -0,7 | trop tôt |
| retour-60, indices | 5 | 5 | -0,183 % | -0,144 % | 0,039 % | 20 % | -0,7 | trop tôt |
| contre-us500, indices | 15 | 6 | -0,162 % | -0,149 % | 0,013 % | 27 % | -0,7 | trop tôt |
| us-15h35-achat, actions | 16 | 2 | -0,464 % | -0,314 % | 0,157 % | 25 % | -0,8 | trop tôt |
| lent-elan-240, matières premières | 5 | 4 | -0,223 % | -0,067 % | 0,162 % | 40 % | -0,8 | trop tôt |
| retour-5, matières premières | 97 | 59 | -0,046 % | +0,061 % | 0,108 % | 44 % | -0,9 | rien de net |
| contre-us500, actions | 25 | 12 | -0,270 % | -0,116 % | 0,149 % | 36 % | -1,0 | trop tôt |
| sillage-us500, actions | 25 | 12 | -0,038 % | +0,116 % | 0,149 % | 44 % | -1,0 | trop tôt |
| creux-ordre-suivi, matières premières | 2 | 2 | -0,150 % | -0,136 % | 0,014 % | 0 % | -1,0 | trop tôt |
| cassure, actions | 131 | 56 | -0,379 % | -0,026 % | 0,287 % | 34 % | -1,2 | rien de net |
| sillage-euro, devises | 5 | 5 | -0,044 % | -0,034 % | 0,009 % | 20 % | -1,2 | trop tôt |
| elan-15, devises | 239 | 51 | -0,008 % | +0,013 % | 0,021 % | 43 % | -1,2 | rien de net |
| retour-5, crypto | 45 | 25 | -0,200 % | +0,034 % | 0,234 % | 47 % | -1,3 | trop tôt |
| rare-retour-15, actions | 127 | 18 | -0,058 % | +0,258 % | 0,334 % | 48 % | -1,4 | trop tôt |
| rare-elan-15, devises | 10 | 3 | -0,045 % | -0,025 % | 0,021 % | 30 % | -1,6 | trop tôt |
| elan-15, matières premières | 39 | 27 | -0,210 % | -0,080 % | 0,130 % | 33 % | -1,6 | trop tôt |
| ecart-suivi, actions | 72 | 23 | -0,237 % | +0,090 % | 0,338 % | 33 % | -1,7 | trop tôt |
| elan-5, crypto | 45 | 25 | -0,267 % | -0,034 % | 0,234 % | 36 % | -1,7 | trop tôt |
| lent-elan-240, actions | 161 | 21 | -0,590 % | -0,121 % | 0,334 % | 44 % | -1,8 | trop tôt |
| lent-retour-60, actions | 78 | 14 | -0,386 % | -0,057 % | 0,346 % | 41 % | -2,1 | trop tôt |
| retour-5, indices | 88 | 37 | -0,076 % | -0,052 % | 0,024 % | 39 % | -2,1 | à couper |
| fausse-cassure, indices | 65 | 36 | -0,085 % | -0,070 % | 0,013 % | 38 % | -2,1 | à couper |
| cassure, matières premières | 42 | 36 | -0,262 % | -0,185 % | 0,077 % | 38 % | -2,1 | à couper |
| cassure, devises | 96 | 50 | -0,012 % | +0,001 % | 0,013 % | 41 % | -2,3 | à couper |
| fausse-cassure, actions | 132 | 56 | -0,330 % | +0,041 % | 0,288 % | 41 % | -2,3 | à couper |
| lent-elan-60, matières premières | 4 | 3 | -0,921 % | -0,771 % | 0,150 % | 0 % | -2,4 | trop tôt |
| ecart-retour, actions | 72 | 23 | -0,417 % | -0,090 % | 0,338 % | 28 % | -2,4 | trop tôt |
| elan-60, matières premières | 14 | 9 | -0,707 % | -0,570 % | 0,140 % | 21 % | -2,5 | trop tôt |
| rare-elan-15, matières premières | 4 | 2 | -1,192 % | -1,043 % | 0,150 % | 0 % | -2,5 | trop tôt |
| meneurs, indices | 97 | 41 | -0,084 % | -0,050 % | 0,034 % | 43 % | -2,5 | à couper |
| elan-5, matières premières | 97 | 59 | -0,168 % | -0,061 % | 0,108 % | 39 % | -2,5 | à couper |
| elan-15, actions | 977 | 135 | -0,310 % | +0,026 % | 0,327 % | 35 % | -2,6 | à couper |
| contre-btc, crypto | 54 | 15 | -0,662 % | -0,175 % | 0,486 % | 20 % | -2,7 | trop tôt |
| lent-retour-240, devises | 6 | 4 | -0,138 % | -0,110 % | 0,031 % | 0 % | -2,8 | trop tôt |
| sillage-btc, crypto | 54 | 15 | -0,313 % | +0,175 % | 0,486 % | 31 % | -2,8 | trop tôt |
| meneurs, matières premières | 264 | 67 | -0,119 % | +0,019 % | 0,138 % | 39 % | -2,9 | à couper |
| rattrapage, devises | 62 | 18 | -0,092 % | +0,008 % | 0,096 % | 27 % | -2,9 | trop tôt |
| elan-60, crypto | 12 | 4 | -1,138 % | -0,799 % | 0,339 % | 0 % | -3,0 | trop tôt |
| elan-60, devises | 54 | 21 | -0,075 % | -0,054 % | 0,022 % | 15 % | -3,0 | trop tôt |
| lent-retour-240, actions | 161 | 21 | -0,349 % | +0,121 % | 0,334 % | 32 % | -3,0 | trop tôt |
| elan-60, actions | 441 | 57 | -0,365 % | -0,034 % | 0,334 % | 38 % | -3,1 | à couper |
| cassure, crypto | 13 | 8 | -0,607 % | -0,376 % | 0,231 % | 15 % | -3,2 | trop tôt |
| rare-elan-15, actions | 127 | 18 | -0,574 % | -0,258 % | 0,334 % | 33 % | -3,4 | trop tôt |
| europe-9h05-vente, indices | 12 | 3 | -0,056 % | -0,043 % | 0,013 % | 33 % | -3,4 | trop tôt |
| meneurs, devises | 62 | 18 | -0,108 % | -0,008 % | 0,096 % | 24 % | -3,5 | trop tôt |
| rattrapage, matières premières | 264 | 67 | -0,157 % | -0,019 % | 0,138 % | 35 % | -3,6 | à couper |
| contre-or, matières premières | 2 | 2 | -0,240 % | +0,219 % | 0,460 % | 0 % | -4,1 | trop tôt |
| elan-5, devises | 456 | 90 | -0,040 % | -0,020 % | 0,020 % | 32 % | -4,4 | à couper |
| meneurs, actions | 372 | 78 | -0,332 % | +0,042 % | 0,349 % | 30 % | -4,7 | à couper |
| rattrapage, crypto | 256 | 98 | -0,274 % | +0,094 % | 0,368 % | 34 % | -4,8 | à couper |
| retour-5, actions | 1005 | 159 | -0,278 % | +0,062 % | 0,311 % | 38 % | -5,3 | à couper |
| retour-60, actions | 441 | 57 | -0,297 % | +0,034 % | 0,334 % | 34 % | -5,5 | à couper |
| elan-15, crypto | 40 | 18 | -0,741 % | -0,415 % | 0,325 % | 8 % | -5,6 | trop tôt |
| rattrapage, actions | 372 | 78 | -0,416 % | -0,042 % | 0,349 % | 29 % | -5,7 | à couper |
| retour-15, actions | 977 | 135 | -0,363 % | -0,027 % | 0,327 % | 32 % | -6,5 | à couper |
| meneurs, crypto | 256 | 98 | -0,463 % | -0,094 % | 0,368 % | 26 % | -7,7 | à couper |
| elan-5, actions | 1005 | 159 | -0,402 % | -0,062 % | 0,311 % | 29 % | -8,1 | à couper |
| sillage-or, matières premières | 2 | 2 | -0,679 % | -0,219 % | 0,460 % | 0 % | -11,2 | trop tôt |
| lent-elan-60, devises | 6 | 1 | -0,112 % | -0,087 % | 0,026 % | 0 % | n. d. | trop tôt |
| lent-retour-60, devises | 6 | 1 | +0,063 % | +0,087 % | 0,026 % | 50 % | n. d. | trop tôt |
| rare-elan-15, crypto | 2 | 1 | -0,813 % | -0,703 % | 0,110 % | 0 % | n. d. | trop tôt |
| rare-retour-15, crypto | 2 | 1 | +0,593 % | +0,703 % | 0,110 % | 100 % | n. d. | trop tôt |

## Marchés chers (écart de plus de 0,5 %) : par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15 | 150 | 60 | +0,769 % | +1,957 % | 1,257 % | 51 % | +3,2 | à confirmer |
| lent-retour-60 | 106 | 45 | +0,290 % | +1,677 % | 1,461 % | 45 % | +2,1 | à confirmer |
| retour-60 | 469 | 143 | -0,173 % | +1,009 % | 1,218 % | 40 % | +1,5 | rien de net |
| lent-retour-240 | 146 | 54 | +0,071 % | +1,463 % | 1,304 % | 47 % | +1,4 | rien de net |
| retour-15 | 810 | 213 | -0,230 % | +0,786 % | 1,020 % | 40 % | +0,4 | rien de net |
| ecart-suivi | 56 | 18 | -0,444 % | +0,753 % | 1,424 % | 30 % | -0,7 | trop tôt |
| ecart-retour | 56 | 18 | -1,947 % | -0,753 % | 1,424 % | 23 % | -1,7 | trop tôt |
| retour-5 | 664 | 208 | -0,694 % | +0,343 % | 1,007 % | 38 % | -2,9 | à couper |
| fausse-cassure | 132 | 88 | -0,852 % | +0,604 % | 1,475 % | 30 % | -3,8 | à couper |
| cassure | 132 | 88 | -2,060 % | -0,604 % | 1,475 % | 18 % | -5,9 | à couper |
| lent-elan-240 | 146 | 54 | -2,837 % | -1,463 % | 1,304 % | 23 % | -6,0 | à couper |
| lent-elan-60 | 106 | 45 | -3,042 % | -1,677 % | 1,461 % | 25 % | -6,0 | à couper |
| rare-elan-15 | 150 | 60 | -3,134 % | -1,957 % | 1,257 % | 18 % | -6,2 | à couper |
| elan-5 | 664 | 208 | -1,377 % | -0,345 % | 1,007 % | 25 % | -7,7 | à couper |
| elan-15 | 810 | 213 | -1,795 % | -0,784 % | 1,021 % | 22 % | -8,0 | à couper |
| elan-60 | 469 | 143 | -2,179 % | -1,009 % | 1,218 % | 23 % | -8,1 | à couper |
| rattrapage | 874 | 109 | -1,713 % | +0,498 % | 2,219 % | 23 % | -9,9 | à couper |
| meneurs | 874 | 109 | -2,691 % | -0,498 % | 2,219 % | 17 % | -12,5 | à couper |

## Marchés chers (écart de plus de 0,5 %) : par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15, crypto | 39 | 38 | +2,933 % | +4,963 % | 2,113 % | 74 % | +3,3 | à confirmer |
| lent-retour-60, crypto | 31 | 31 | +2,547 % | +4,861 % | 2,407 % | 74 % | +2,3 | à confirmer |
| retour-60, crypto | 119 | 95 | +1,088 % | +3,001 % | 1,967 % | 57 % | +2,0 | rien de net |
| lent-retour-240, crypto | 41 | 33 | +1,016 % | +3,199 % | 2,246 % | 56 % | +1,8 | rien de net |
| rare-retour-15, actions | 111 | 28 | +0,008 % | +0,901 % | 0,956 % | 42 % | +0,9 | trop tôt |
| retour-15, crypto | 170 | 133 | +0,289 % | +1,858 % | 1,566 % | 53 % | +0,7 | rien de net |
| lent-retour-60, actions | 75 | 16 | -0,642 % | +0,361 % | 1,070 % | 33 % | +0,2 | trop tôt |
| retour-15, indices | 2 | 2 | +0,826 % | +1,506 % | 0,657 % | 50 % | +0,1 | trop tôt |
| elan-5, indices | 3 | 3 | +0,066 % | +0,708 % | 0,639 % | 67 % | +0,1 | trop tôt |
| lent-retour-240, actions | 105 | 23 | -0,298 % | +0,785 % | 0,935 % | 43 % | +0,0 | trop tôt |
| rattrapage, indices | 28 | 28 | -0,002 % | +0,615 % | 0,618 % | 54 % | -0,0 | trop tôt |
| elan-15, indices | 2 | 2 | -2,187 % | -1,506 % | 0,657 % | 50 % | -0,3 | trop tôt |
| fausse-cassure, crypto | 36 | 33 | -0,219 % | +1,670 % | 1,885 % | 42 % | -0,4 | rien de net |
| retour-15, actions | 638 | 119 | -0,372 % | +0,498 % | 0,876 % | 37 % | -0,7 | rien de net |
| ecart-suivi, actions | 56 | 18 | -0,444 % | +0,753 % | 1,424 % | 30 % | -0,7 | trop tôt |
| retour-5, crypto | 152 | 123 | -0,668 % | +0,807 % | 1,456 % | 49 % | -0,8 | rien de net |
| retour-5, indices | 3 | 3 | -1,348 % | -0,708 % | 0,639 % | 33 % | -1,5 | trop tôt |
| ecart-retour, actions | 56 | 18 | -1,947 % | -0,753 % | 1,424 % | 23 % | -1,7 | trop tôt |
| retour-60, actions | 349 | 70 | -0,604 % | +0,331 % | 0,964 % | 34 % | -1,7 | rien de net |
| lent-elan-60, actions | 75 | 16 | -1,356 % | -0,361 % | 1,070 % | 32 % | -2,0 | trop tôt |
| rare-elan-15, actions | 111 | 28 | -1,793 % | -0,901 % | 0,956 % | 23 % | -3,2 | trop tôt |
| lent-elan-240, actions | 105 | 23 | -1,863 % | -0,785 % | 0,935 % | 26 % | -3,6 | trop tôt |
| meneurs, indices | 28 | 28 | -1,234 % | -0,615 % | 0,618 % | 25 % | -3,8 | trop tôt |
| elan-60, actions | 349 | 70 | -1,265 % | -0,331 % | 0,964 % | 26 % | -4,0 | à couper |
| cassure, actions | 95 | 57 | -1,484 % | -0,182 % | 1,329 % | 22 % | -4,1 | à couper |
| elan-15, actions | 638 | 119 | -1,365 % | -0,495 % | 0,877 % | 24 % | -4,5 | à couper |
| cassure, crypto | 36 | 33 | -3,556 % | -1,670 % | 1,885 % | 8 % | -4,9 | à couper |
| elan-5, actions | 509 | 118 | -1,120 % | -0,213 % | 0,875 % | 27 % | -5,0 | à couper |
| lent-elan-240, crypto | 41 | 33 | -5,331 % | -3,199 % | 2,246 % | 15 % | -5,1 | à couper |
| rattrapage, actions | 333 | 77 | -1,316 % | +0,223 % | 1,562 % | 19 % | -5,3 | à couper |
| retour-5, actions | 509 | 118 | -0,698 % | +0,211 % | 0,875 % | 34 % | -5,5 | à couper |
| fausse-cassure, actions | 95 | 57 | -1,117 % | +0,182 % | 1,329 % | 24 % | -5,5 | à couper |
| rattrapage, matières premières | 22 | 20 | -0,584 % | +0,012 % | 0,582 % | 9 % | -5,9 | trop tôt |
| meneurs, actions | 333 | 77 | -1,773 % | -0,223 % | 1,562 % | 20 % | -6,0 | à couper |
| rare-elan-15, crypto | 39 | 38 | -6,950 % | -4,963 % | 2,113 % | 5 % | -6,0 | à couper |
| lent-elan-60, crypto | 31 | 31 | -7,120 % | -4,861 % | 2,407 % | 6 % | -6,3 | à couper |
| elan-5, crypto | 152 | 123 | -2,267 % | -0,807 % | 1,456 % | 20 % | -6,3 | à couper |
| meneurs, matières premières | 22 | 20 | -0,609 % | -0,012 % | 0,582 % | 5 % | -7,0 | trop tôt |
| elan-60, crypto | 119 | 95 | -4,868 % | -3,001 % | 1,967 % | 15 % | -7,6 | à couper |
| elan-15, crypto | 170 | 133 | -3,402 % | -1,858 % | 1,566 % | 13 % | -8,2 | à couper |
| rattrapage, crypto | 491 | 105 | -2,131 % | +0,700 % | 2,829 % | 24 % | -9,0 | à couper |
| meneurs, crypto | 491 | 105 | -3,489 % | -0,700 % | 2,829 % | 15 % | -12,6 | à couper |
| cassure, indices | 1 | 1 | -2,827 % | -2,243 % | 0,593 % | 0 % | n. d. | trop tôt |
| elan-60, indices | 1 | 1 | -1,224 % | -0,635 % | 0,593 % | 0 % | n. d. | trop tôt |
| fausse-cassure, indices | 1 | 1 | +1,655 % | +2,243 % | 0,593 % | 100 % | n. d. | trop tôt |
| retour-60, indices | 1 | 1 | +0,042 % | +0,635 % | 0,593 % | 100 % | n. d. | trop tôt |

## Avant frais : où une idée voit juste

Le brut est le résultat sans l'écart achat-vente. Une case au brut nettement positif (t de 2,0 ou plus) voit juste : si son net est négatif, le mouvement qu'elle attrape est plus petit que l'écart payé, et la piste est un marché moins cher ou une tenue plus longue. Sur 56 cases jugées, environ 1,4 passent ce seuil par hasard.

| Idée, classe | Trades | Essais | Brut moyen | t du brut | Écart moyen | Net moyen |
|---|---:|---:|---:|---:|---:|---:|
| rare-retour-15, crypto, marchés chers | 39 | 38 | +4,963 % | +5,1 | 2,113 % | +2,933 % |
| retour-60, crypto, marchés chers | 119 | 95 | +3,001 % | +5,1 | 1,967 % | +1,088 % |
| retour-15, crypto, marchés chers | 170 | 133 | +1,858 % | +5,0 | 1,566 % | +0,289 % |
| lent-retour-60, crypto, marchés chers | 31 | 31 | +4,861 % | +4,6 | 2,407 % | +2,547 % |
| lent-retour-240, crypto, marchés chers | 41 | 33 | +3,199 % | +3,8 | 2,246 % | +1,016 % |
| rattrapage, crypto, marchés chers | 491 | 105 | +0,700 % | +3,2 | 2,829 % | -2,131 % |
| fausse-cassure, crypto, marchés chers | 36 | 33 | +1,670 % | +2,9 | 1,885 % | -0,219 % |
| retour-5, crypto, marchés chers | 152 | 123 | +0,807 % | +2,8 | 1,456 % | -0,668 % |
| retour-5, devises | 456 | 90 | +0,020 % | +2,2 | 0,020 % | +0,001 % |
| retour-15, actions, marchés chers | 638 | 119 | +0,498 % | +2,1 | 0,876 % | -0,372 % |

## Par moment de la journée

Net moyen de chaque idée selon l'heure d'entrée, heure de Paris (nuit de 22 h à 8 h, matin de 8 h à 14 h, après-midi de 14 h à 18 h, soir de 18 h à 22 h), marchés courants, avec le t entre parenthèses. Une case vide n'a pas encore 30 essais.

| Idée | Nuit | Matin | Après-midi | Soir |
|---|---:|---:|---:|---:|
| cassure |  | -0,190 % (-1,9) | -0,198 % (-1,3) | -0,191 % (+0,1) |
| elan-15 | -0,317 % (-4,2) | -0,162 % (-2,8) | -0,267 % (-0,4) |  |
| elan-5 | -0,240 % (-4,0) | -0,153 % (-4,3) | -0,272 % (-3,3) | -0,554 % (-4,5) |
| fausse-cassure |  | -0,010 % (-0,5) | -0,125 % (-0,9) | -0,297 % (-1,7) |
| meneurs | -0,288 % (-4,9) |  |  |  |
| rattrapage | -0,243 % (-4,2) |  |  |  |
| retour-15 | -0,114 % (-1,2) | -0,271 % (-4,2) | -0,302 % (-5,7) |  |
| retour-5 | -0,112 % (-2,5) | -0,119 % (-4,3) | -0,218 % (-2,0) | -0,232 % (-2,0) |

## Erreurs : ce que les trades perdants ont en commun

Un trade perd de deux façons : le cours part dans le mauvais sens, ou dans le bon mais de moins que l'écart payé à l'entrée. Chaque idée a son miroir, qui fait l'inverse au même instant : quand l'une part dans le mauvais sens, l'autre part dans le bon, et paie le même écart. Faire le contraire d'un trade perdant est donc déjà noté dans ces tableaux.

| Écart du marché | Trades | Perdants | Partis dans le mauvais sens | Bon sens, gain mangé par l'écart | Mouvement médian attrapé | Écart médian payé |
|---|---:|---:|---:|---:|---:|---:|
| 0,05 % au plus | 2467 | 1372 (56 %) | 1236 | 136 (10 % des perdants) | 0,087 % | 0,017 % |
| 0,05 à 0,5 % | 8669 | 5716 (66 %) | 4411 | 1305 (23 % des perdants) | 0,528 % | 0,313 % |
| 0,5 à 1 % | 4210 | 2929 (70 %) | 2181 | 748 (26 % des perdants) | 0,956 % | 0,672 % |
| plus de 1 % | 2604 | 1950 (75 %) | 1373 | 577 (30 % des perdants) | 1,980 % | 1,412 % |

### Contextes où une idée gagne

Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : écart achat-vente, moment de la journée, mouvement face à l'écart, mouvement face à l'habituel, sens du jour. Sur 196 cases jugées, 124 sont « à couper » et 7 gagnent nettement (net positif, t de 2,0 ou plus), ce qui arrive par hasard à environ 4,9 cases. Une case qui gagne ici est une piste de filtre, pas une règle : la colonne « Sur l'historique » dit ce que la même case donne dans le rejeu sur plusieurs mois (fast/replay.py), et c'est lui qui tranche.

| Idée | Contexte | Trades | Essais | Net moyen | Brut moyen | Écart moyen | t | Sur l'historique |
|---|---|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15, marchés chers | sens du jour : contre le jour | 137 | 56 | +0,746 % | +1,936 % | 1,256 % | +3,1 | ne tient pas : -0,428 % sur 169 trades (t -0,7), -0,498 % puis -0,362 % |
| lent-retour-60, marchés chers | mouvement face à l'habituel : 6 à 12 fois l'habituel | 85 | 34 | +0,462 % | +1,547 % | 1,174 % | +2,6 | ne tient pas : -0,941 % sur 144 trades (t -1,4), -0,121 % puis -1,562 % |
| retour-15, marchés chers | sens du jour : contre le jour | 431 | 125 | +0,122 % | +1,102 % | 1,005 % | +2,4 | ne tient pas : -0,576 % sur 896 trades (t -1,6), -0,613 % puis -0,540 % |
| rare-retour-15, marchés chers | mouvement face à l'écart : moins de 5 écarts | 93 | 42 | +0,377 % | +1,594 % | 1,305 % | +2,3 | ne tient pas : -0,879 % sur 110 trades (t -0,9), +0,432 % puis -1,857 % |
| lent-retour-60, marchés chers | sens du jour : contre le jour | 99 | 42 | +0,246 % | +1,544 % | 1,390 % | +2,3 | ne tient pas : -1,010 % sur 147 trades (t -1,2), +0,359 % puis -2,188 % |
| rare-retour-15, marchés chers | écart achat-vente : plus de 1 % | 56 | 33 | +1,587 % | +3,633 % | 2,153 % | +2,3 | ne tient pas : -0,984 % sur 84 trades (t -0,7), +0,121 % puis -1,988 % |
| rare-retour-15, marchés chers | écart achat-vente : 0,5 à 1 % | 94 | 36 | +0,281 % | +0,959 % | 0,724 % | +2,1 | ne tient pas : +0,437 % sur 99 trades (t +1,1), -0,530 % puis +1,310 % |

## Niveaux : comment les trades finissent

La méthode de la vidéo Kasper Trading (fast/killzone.py) : achat sous un creux des trois derniers jours percé dans une fenêtre horaire, objectif au dernier sommet, sortie par paliers (à +1 fois le risque le stop passe au prix d'entrée, à +2 fois les deux tiers sont vendus). Les idées « suivi » font le contraire au même instant. Ratio visé : distance à l'objectif divisée par la distance au stop. Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques.

| Idée | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée ou fermeture |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| creux-ordre | 2 | 16,3 | +0,17 | 50 % | 0 % | 50 % | 0 % | 0 % |
| creux-ordre-suivi | 2 | 16,3 | -0,50 | 50 % | 50 % | 0 % | 0 % | 0 % |
| creux-reprise | 2 | 25,9 | +0,17 | 50 % | 0 % | 50 % | 0 % | 0 % |
| creux-reprise-suivi | 3 | 21,1 | -0,22 | 67 % | 0 % | 33 % | 0 % | 0 % |

## Ordres réels sur le compte démo

Le même trade, noté au prix coté puis servi sur le compte. L'écart d'exécution est la différence entre les deux.

| Classe | Ordres | Résultat noté | Résultat servi | Écart d'exécution | Total |
|---|---:|---:|---:|---:|---:|
| Matières premières, marchés chers | 1 | -0,110 % | -0,110 % | +0,000 % | -0,21 € |
| Crypto, marchés chers | 28 | -2,840 % | -3,051 % | -0,211 % | -172,41 € |
| Indices, marchés chers | 2 | +0,154 % | +0,046 % | -0,108 % | +0,18 € |
| Actions, marchés chers | 51 | -0,793 % | -0,734 % | +0,058 % | -70,82 € |
| Matières premières | 199 | -0,100 % | -0,099 % | +0,001 % | -38,79 € |
| Crypto | 94 | -0,111 % | -0,425 % | -0,314 % | -82,20 € |
| Devises | 358 | -0,007 % | -0,008 % | -0,001 % | -4,52 € |
| Indices | 160 | -0,025 % | -0,024 % | +0,000 % | -7,31 € |
| Actions | 248 | -0,235 % | -0,266 % | -0,031 % | -129,71 € |

## Promotion vers le compte Règles

Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : 300 trades, 100 essais, 15 jours de bourse, un t d'au moins 3,0, un net positif sur chaque moitié de la période et sans son meilleur jour, 30 ordres réels au résultat servi positif, et pas de verdict « à couper » dans le rejeu sur l'historique.

Aucune case ne les remplit. Les plus proches :

| Case | Net moyen | t | Conditions remplies | Ce qui manque |
|---|---:|---:|---:|---|
| rare-retour-15, crypto, marchés chers | +2,933 % | +3,3 | 4 sur 9 | 39 trades sur 300 ; 38 essais sur 100 ; 4 jours sur 15 ; 0 ordre réel sur 30 |
| retour-60, crypto | +0,460 % | +1,8 | 4 sur 9 | 12 trades sur 300 ; 4 essais sur 100 ; 2 jours sur 15 ; t de +1,8 pour 3,0 demandé ; 1 ordre réel sur 30 |
| cassure, indices | +0,056 % | +1,5 | 4 sur 9 | 65 trades sur 300 ; 36 essais sur 100 ; 5 jours sur 15 ; t de +1,5 pour 3,0 demandé ; à couper dans le rejeu sur l'historique |
| retour-60, devises | +0,034 % | +0,3 | 4 sur 9 | 54 trades sur 300 ; 21 essais sur 100 ; 4 jours sur 15 ; t de +0,3 pour 3,0 demandé ; 24 ordres réels sur 30 |
| elan-15, actions, marchés chers | -1,365 % | -4,5 | 4 sur 9 | 5 jours sur 15 ; t de -4,5 pour 3,0 demandé ; une moitié de la période négative ; négatif sans son meilleur jour ; 11 ordres réels sur 30 |

## Par jour

| Jour | Trades | Net moyen | Gagnants |
|---|---:|---:|---:|
| 2026-12-10 | 1536 | -0,637 % | 35 % |
| 2026-12-11 | 3114 | -0,719 % | 32 % |
| 2026-12-12 | 328 | -2,426 % | 23 % |
| 2026-12-13 | 536 | -1,215 % | 29 % |
| 2026-12-14 | 5074 | -0,634 % | 34 % |
| 2026-12-15 | 5692 | -0,671 % | 34 % |
| 2026-12-16 | 1670 | -0,398 % | 35 % |

## Adaptation : ce qu'apprendre des trades passés aurait donné

Chaque jour est joué avec ce qu'on savait le matin même, d'après les seuls trades déjà clos. « Leçons » prévoit le gain de chaque trade d'après son idée, sa classe et son contexte, et ne garde que ceux dont le gain prévu dépasse l'écart. Chaque idée ayant son miroir, choisir au hasard donne un brut nul : un brut nettement positif veut dire que les leçons devinent le sens, un net qui remonte avec un brut nul qu'elles évitent seulement les marchés chers. Le t compte un essai par jour.

| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tout prendre | 16414 | -0,694 % | -3,3 | +0,000 % | +1,0 | 0,692 % | 33 % | -0,930 % | -0,620 % |
| Sauter les cases « à couper » | 10185 | -0,567 % | -1,9 | +0,082 % | +1,4 | 0,648 % | 36 % | -0,840 % | -0,416 % |
| Seulement les cases « à confirmer » | 9 | +3,644 % | n. d. | +4,605 % | n. d. | 1,023 % | 67 % | n. d. % | +3,644 % |
| Leçons : gain prévu au-dessus de l'écart | 1549 | -0,008 % | +0,8 | +0,113 % | +1,8 | 0,115 % | 48 % | +0,025 % | -0,009 % |

Les mêmes trades rangés du pire au meilleur gain net prévu, en cinq parts égales. Si la prévision sait classer, le net réel monte de haut en bas.

| Net prévu | Net réel | Brut prévu | Brut réel | Écart moyen | Trades |
|---:|---:|---:|---:|---:|---:|
| -2,204 % | -2,255 % | -0,159 % | -0,241 % | 2,046 % | 3283 |
| -0,664 % | -0,575 % | -0,068 % | +0,024 % | 0,596 % | 3283 |
| -0,407 % | -0,358 % | +0,005 % | +0,075 % | 0,412 % | 3282 |
| -0,208 % | -0,220 % | +0,060 % | +0,062 % | 0,268 % | 3283 |
| +0,022 % | -0,061 % | +0,160 % | +0,081 % | 0,138 % | 3283 |
