# Exploration : ce que donnent les idées

Du 10/12/2026 13:03 au 13/12/2026 17:12 (heure de Paris) : 5392 trades sur 1005 marchés, 410 passés en ordres réels sur le compte démo.

Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant 30 essais. « À couper » : t de -2,0 ou moins. « À confirmer » : t de 2,0 ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.

Deux bilans séparés : les marchés courants (0,5 % d'écart achat-vente au plus au moment du trade) et les marchés chers (au-dessus). Sur un marché cher, l'écart payé à chaque aller-retour dépasse souvent le mouvement attendu : les mélanger ferait couper une idée pour le seul coût de ces marchés.

## Par explorateur

Chaque idée appartient à un explorateur, qui regarde le marché sous un angle : Réaction (mouvements brusques de quelques minutes), Patience (mouvements plus rares, tenus plus longtemps), Horloge (heure de la journée), Liens (un marché qui en entraîne d'autres). Chaque idée ayant son miroir, le résultat moyen d'un explorateur ne dit rien : il vaut l'écart payé. Ce qui compte, c'est le mouvement que ses trades attrapent face à cet écart, et ce que montrent ses cases (idée et classe d'actifs).

| Explorateur | Idées | Trades | Mouvement moyen | Écart moyen | Cases jugées | À confirmer | À couper | Meilleure case |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Réaction | 12 | 3104 | 0,670 % | 0,246 % | 6 | 0 | 5 | elan-15, actions : -0,388 %, t +0,1 |
| Liens | 2 | 30 | 0,479 % | 0,394 % | 0 | 0 | 0 |  |
| Patience | 2 | 4 | 0,703 % | 0,110 % | 0 | 0 | 0 |  |
| Réaction, marchés chers | 12 | 2240 | 2,254 % | 1,599 % | 12 | 0 | 9 | retour-60, crypto : +1,042 %, t +0,9 |
| Patience, marchés chers | 4 | 14 | 4,863 % | 2,176 % | 0 | 0 | 0 |  |

## Par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| ecart-retour | 19 | 6 | -0,767 % | -0,397 % | 0,381 % | 21 % | -0,7 | trop tôt |
| elan-15 | 391 | 42 | -0,372 % | -0,077 % | 0,286 % | 35 % | -0,7 | rien de net |
| ecart-suivi | 19 | 6 | +0,027 % | +0,397 % | 0,381 % | 42 % | -0,8 | trop tôt |
| elan-60 | 105 | 18 | -0,426 % | -0,080 % | 0,324 % | 25 % | -1,1 | trop tôt |
| fausse-cassure | 87 | 33 | -0,187 % | +0,039 % | 0,150 % | 38 % | -1,7 | rien de net |
| cassure | 87 | 33 | -0,265 % | -0,039 % | 0,150 % | 44 % | -2,0 | rien de net |
| retour-60 | 105 | 18 | -0,267 % | +0,080 % | 0,324 % | 34 % | -2,7 | trop tôt |
| sillage-btc | 15 | 2 | -0,383 % | +0,156 % | 0,394 % | 13 % | -3,0 | trop tôt |
| elan-5 | 515 | 63 | -0,264 % | -0,022 % | 0,221 % | 35 % | -3,1 | à couper |
| retour-5 | 515 | 63 | -0,219 % | +0,022 % | 0,221 % | 41 % | -3,9 | à couper |
| rattrapage | 435 | 43 | -0,236 % | +0,022 % | 0,233 % | 29 % | -4,5 | à couper |
| retour-15 | 391 | 42 | -0,219 % | +0,077 % | 0,286 % | 38 % | -5,4 | à couper |
| meneurs | 435 | 43 | -0,280 % | -0,022 % | 0,233 % | 33 % | -5,9 | à couper |
| contre-btc | 15 | 2 | -0,695 % | -0,156 % | 0,394 % | 0 % | -6,1 | trop tôt |
| rare-elan-15 | 2 | 1 | -0,813 % | -0,703 % | 0,110 % | 0 % | n. d. | trop tôt |
| rare-retour-15 | 2 | 1 | +0,593 % | +0,703 % | 0,110 % | 100 % | n. d. | trop tôt |

## Par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| retour-15, crypto | 16 | 9 | +0,263 % | +0,466 % | 0,203 % | 75 % | +2,5 | trop tôt |
| cassure, indices | 18 | 13 | +0,163 % | +0,175 % | 0,012 % | 78 % | +2,2 | trop tôt |
| fausse-cassure, crypto | 8 | 4 | +0,144 % | +0,642 % | 0,228 % | 50 % | +1,3 | trop tôt |
| rattrapage, indices | 55 | 19 | +0,067 % | +0,096 % | 0,028 % | 42 % | +1,2 | trop tôt |
| fausse-cassure, matières premières | 9 | 8 | +0,371 % | +0,444 % | 0,073 % | 33 % | +1,0 | trop tôt |
| elan-5, indices | 25 | 8 | +0,082 % | +0,101 % | 0,020 % | 60 % | +0,8 | trop tôt |
| retour-5, devises | 107 | 22 | -0,000 % | +0,020 % | 0,021 % | 50 % | +0,6 | trop tôt |
| meneurs, matières premières | 92 | 20 | +0,039 % | +0,153 % | 0,114 % | 47 % | +0,5 | trop tôt |
| elan-60, crypto | 6 | 2 | -0,383 % | -0,099 % | 0,287 % | 17 % | +0,5 | trop tôt |
| retour-15, indices | 10 | 5 | +0,608 % | +0,643 % | 0,035 % | 70 % | +0,4 | trop tôt |
| elan-15, devises | 34 | 7 | -0,016 % | +0,005 % | 0,021 % | 56 % | +0,1 | trop tôt |
| elan-15, actions | 324 | 38 | -0,388 % | -0,047 % | 0,330 % | 35 % | +0,1 | rien de net |
| fausse-cassure, devises | 13 | 11 | +0,007 % | +0,020 % | 0,013 % | 46 % | +0,0 | trop tôt |
| elan-5, crypto | 19 | 14 | -0,048 % | +0,165 % | 0,168 % | 37 % | -0,1 | trop tôt |
| retour-15, matières premières | 7 | 6 | +0,017 % | +0,133 % | 0,116 % | 57 % | -0,2 | trop tôt |
| retour-15, devises | 34 | 7 | -0,027 % | -0,005 % | 0,021 % | 41 % | -0,4 | trop tôt |
| elan-15, indices | 10 | 5 | -0,677 % | -0,643 % | 0,035 % | 30 % | -0,7 | trop tôt |
| ecart-retour, actions | 19 | 6 | -0,767 % | -0,397 % | 0,381 % | 21 % | -0,7 | trop tôt |
| elan-5, matières premières | 28 | 19 | -0,158 % | -0,051 % | 0,109 % | 46 % | -0,8 | trop tôt |
| ecart-suivi, actions | 19 | 6 | +0,027 % | +0,397 % | 0,381 % | 42 % | -0,8 | trop tôt |
| retour-60, crypto | 6 | 2 | -0,187 % | +0,099 % | 0,287 % | 67 % | -0,8 | trop tôt |
| cassure, devises | 13 | 11 | -0,033 % | -0,020 % | 0,013 % | 31 % | -0,9 | trop tôt |
| retour-5, matières premières | 28 | 19 | -0,057 % | +0,051 % | 0,109 % | 43 % | -1,0 | trop tôt |
| cassure, actions | 39 | 16 | -0,303 % | +0,072 % | 0,261 % | 44 % | -1,0 | trop tôt |
| retour-5, indices | 25 | 8 | -0,121 % | -0,101 % | 0,020 % | 40 % | -1,2 | trop tôt |
| cassure, matières premières | 9 | 8 | -0,517 % | -0,444 % | 0,073 % | 33 % | -1,3 | trop tôt |
| elan-60, actions | 91 | 16 | -0,467 % | -0,090 % | 0,350 % | 23 % | -1,6 | trop tôt |
| elan-15, matières premières | 7 | 6 | -0,250 % | -0,133 % | 0,116 % | 29 % | -1,6 | trop tôt |
| fausse-cassure, actions | 39 | 16 | -0,448 % | -0,072 % | 0,261 % | 44 % | -1,9 | trop tôt |
| meneurs, actions | 100 | 20 | -0,387 % | +0,034 % | 0,396 % | 31 % | -2,1 | trop tôt |
| meneurs, indices | 55 | 19 | -0,126 % | -0,096 % | 0,028 % | 47 % | -2,1 | trop tôt |
| rattrapage, actions | 100 | 20 | -0,455 % | -0,034 % | 0,396 % | 28 % | -2,3 | trop tôt |
| retour-5, crypto | 19 | 14 | -0,379 % | -0,165 % | 0,168 % | 21 % | -2,6 | trop tôt |
| fausse-cassure, indices | 18 | 13 | -0,188 % | -0,175 % | 0,012 % | 17 % | -2,7 | trop tôt |
| rattrapage, matières premières | 92 | 20 | -0,266 % | -0,153 % | 0,114 % | 30 % | -3,0 | trop tôt |
| elan-5, devises | 107 | 22 | -0,041 % | -0,020 % | 0,021 % | 40 % | -3,0 | trop tôt |
| sillage-btc, crypto | 15 | 2 | -0,383 % | +0,156 % | 0,394 % | 13 % | -3,0 | trop tôt |
| rattrapage, devises | 46 | 12 | -0,122 % | +0,001 % | 0,123 % | 20 % | -3,1 | trop tôt |
| retour-60, actions | 91 | 16 | -0,287 % | +0,090 % | 0,350 % | 33 % | -3,1 | trop tôt |
| elan-5, actions | 336 | 47 | -0,381 % | -0,040 % | 0,311 % | 31 % | -3,2 | à couper |
| meneurs, devises | 46 | 12 | -0,125 % | -0,001 % | 0,123 % | 26 % | -3,2 | trop tôt |
| cassure, crypto | 8 | 4 | -1,140 % | -0,642 % | 0,228 % | 0 % | -3,4 | trop tôt |
| rattrapage, crypto | 142 | 43 | -0,217 % | +0,153 % | 0,309 % | 25 % | -3,5 | à couper |
| retour-5, actions | 336 | 47 | -0,301 % | +0,040 % | 0,311 % | 39 % | -4,2 | à couper |
| elan-15, crypto | 16 | 9 | -0,669 % | -0,466 % | 0,203 % | 0 % | -4,4 | trop tôt |
| retour-15, actions | 324 | 38 | -0,293 % | +0,047 % | 0,330 % | 34 % | -5,5 | à couper |
| contre-btc, crypto | 15 | 2 | -0,695 % | -0,156 % | 0,394 % | 0 % | -6,1 | trop tôt |
| meneurs, crypto | 142 | 43 | -0,523 % | -0,153 % | 0,309 % | 21 % | -7,1 | à couper |
| elan-60, matières premières | 1 | 1 | +0,059 % | +0,300 % | 0,268 % | 100 % | n. d. | trop tôt |
| elan-60, devises | 6 | 1 | -0,038 % | -0,021 % | 0,017 % | 33 % | n. d. | trop tôt |
| elan-60, indices | 1 | 1 | +0,243 % | +0,265 % | 0,022 % | 100 % | n. d. | trop tôt |
| rare-elan-15, crypto | 2 | 1 | -0,813 % | -0,703 % | 0,110 % | 0 % | n. d. | trop tôt |
| rare-retour-15, crypto | 2 | 1 | +0,593 % | +0,703 % | 0,110 % | 100 % | n. d. | trop tôt |
| retour-60, matières premières | 1 | 1 | -0,543 % | -0,300 % | 0,268 % | 0 % | n. d. | trop tôt |
| retour-60, devises | 6 | 1 | +0,005 % | +0,021 % | 0,017 % | 33 % | n. d. | trop tôt |
| retour-60, indices | 1 | 1 | -0,288 % | -0,265 % | 0,022 % | 0 % | n. d. | trop tôt |

## Marchés chers (écart de plus de 0,5 %) : par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15 | 4 | 4 | +2,840 % | +4,922 % | 2,031 % | 100 % | +6,6 | trop tôt |
| lent-retour-60 | 3 | 3 | +2,404 % | +4,783 % | 2,370 % | 67 % | +1,2 | trop tôt |
| retour-60 | 164 | 56 | -0,561 % | +0,788 % | 1,357 % | 37 % | +0,9 | rien de net |
| ecart-suivi | 17 | 5 | +1,456 % | +3,317 % | 2,339 % | 47 % | +0,0 | trop tôt |
| ecart-retour | 17 | 5 | -5,152 % | -3,317 % | 2,339 % | 12 % | -0,9 | trop tôt |
| retour-15 | 319 | 88 | -0,460 % | +0,606 % | 1,052 % | 38 % | -1,1 | rien de net |
| fausse-cassure | 45 | 32 | -0,456 % | +1,043 % | 1,530 % | 29 % | -1,3 | rien de net |
| retour-5 | 250 | 87 | -0,902 % | +0,162 % | 1,028 % | 37 % | -2,4 | à couper |
| rare-elan-15 | 4 | 4 | -7,066 % | -4,922 % | 2,031 % | 0 % | -2,8 | trop tôt |
| cassure | 45 | 32 | -2,549 % | -1,043 % | 1,530 % | 11 % | -3,5 | à couper |
| lent-elan-60 | 3 | 3 | -7,242 % | -4,783 % | 2,370 % | 0 % | -4,5 | trop tôt |
| elan-60 | 164 | 56 | -2,119 % | -0,788 % | 1,357 % | 23 % | -5,1 | à couper |
| elan-15 | 319 | 88 | -1,664 % | -0,601 % | 1,055 % | 23 % | -5,7 | à couper |
| elan-5 | 250 | 87 | -1,221 % | -0,166 % | 1,028 % | 27 % | -5,8 | à couper |
| rattrapage | 325 | 45 | -2,143 % | +0,536 % | 2,666 % | 23 % | -6,7 | à couper |
| meneurs | 325 | 45 | -3,146 % | -0,536 % | 2,666 % | 18 % | -7,8 | à couper |

## Marchés chers (écart de plus de 0,5 %) : par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-retour-15, crypto | 4 | 4 | +2,840 % | +4,922 % | 2,031 % | 100 % | +6,6 | trop tôt |
| fausse-cassure, crypto | 16 | 15 | +1,025 % | +2,695 % | 1,659 % | 44 % | +1,7 | trop tôt |
| lent-retour-60, crypto | 3 | 3 | +2,404 % | +4,783 % | 2,370 % | 67 % | +1,2 | trop tôt |
| retour-60, crypto | 50 | 43 | +1,042 % | +3,179 % | 2,171 % | 58 % | +0,9 | rien de net |
| ecart-suivi, actions | 17 | 5 | +1,456 % | +3,317 % | 2,339 % | 47 % | +0,0 | trop tôt |
| retour-15, crypto | 71 | 59 | -0,085 % | +1,698 % | 1,756 % | 49 % | -0,3 | rien de net |
| retour-5, indices | 2 | 2 | -0,562 % | +0,076 % | 0,640 % | 50 % | -0,7 | trop tôt |
| elan-5, indices | 2 | 2 | -0,718 % | -0,076 % | 0,640 % | 50 % | -0,9 | trop tôt |
| ecart-retour, actions | 17 | 5 | -5,152 % | -3,317 % | 2,339 % | 12 % | -0,9 | trop tôt |
| retour-5, crypto | 62 | 51 | -0,650 % | +0,916 % | 1,550 % | 47 % | -1,0 | rien de net |
| rattrapage, indices | 13 | 13 | -0,488 % | +0,121 % | 0,609 % | 38 % | -1,0 | trop tôt |
| elan-60, actions | 114 | 23 | -0,740 % | +0,261 % | 0,999 % | 27 % | -1,4 | trop tôt |
| cassure, actions | 29 | 17 | -1,558 % | -0,131 % | 1,458 % | 17 % | -1,4 | trop tôt |
| meneurs, indices | 13 | 13 | -0,730 % | -0,121 % | 0,609 % | 38 % | -1,4 | trop tôt |
| elan-5, actions | 186 | 45 | -0,815 % | +0,083 % | 0,858 % | 28 % | -2,3 | à couper |
| retour-60, actions | 114 | 23 | -1,264 % | -0,261 % | 0,999 % | 27 % | -2,4 | trop tôt |
| rattrapage, matières premières | 6 | 6 | -0,575 % | +0,005 % | 0,596 % | 17 % | -2,4 | trop tôt |
| elan-15, actions | 247 | 43 | -1,117 % | -0,253 % | 0,855 % | 26 % | -2,5 | à couper |
| rare-elan-15, crypto | 4 | 4 | -7,066 % | -4,922 % | 2,031 % | 0 % | -2,8 | trop tôt |
| meneurs, matières premières | 6 | 6 | -0,589 % | -0,005 % | 0,596 % | 0 % | -2,9 | trop tôt |
| fausse-cassure, actions | 29 | 17 | -1,274 % | +0,131 % | 1,458 % | 21 % | -3,2 | trop tôt |
| cassure, crypto | 16 | 15 | -4,347 % | -2,695 % | 1,659 % | 0 % | -3,5 | trop tôt |
| retour-15, actions | 247 | 43 | -0,602 % | +0,259 % | 0,851 % | 34 % | -3,5 | à couper |
| retour-5, actions | 186 | 45 | -0,990 % | -0,088 % | 0,858 % | 33 % | -3,8 | à couper |
| elan-5, crypto | 62 | 51 | -2,456 % | -0,916 % | 1,550 % | 21 % | -3,9 | à couper |
| lent-elan-60, crypto | 3 | 3 | -7,242 % | -4,783 % | 2,370 % | 0 % | -4,5 | trop tôt |
| elan-60, crypto | 50 | 43 | -5,262 % | -3,179 % | 2,171 % | 14 % | -4,9 | à couper |
| meneurs, actions | 95 | 19 | -1,756 % | +0,157 % | 1,882 % | 29 % | -5,6 | trop tôt |
| elan-15, crypto | 71 | 59 | -3,455 % | -1,698 % | 1,756 % | 13 % | -5,6 | à couper |
| rattrapage, crypto | 211 | 45 | -2,336 % | +0,889 % | 3,205 % | 25 % | -6,3 | à couper |
| rattrapage, actions | 95 | 19 | -2,039 % | -0,157 % | 1,882 % | 17 % | -7,5 | trop tôt |
| meneurs, crypto | 211 | 45 | -3,993 % | -0,889 % | 3,205 % | 12 % | -8,4 | à couper |
| elan-15, indices | 1 | 1 | -9,408 % | -8,700 % | 0,677 % | 0 % | n. d. | trop tôt |
| retour-15, indices | 1 | 1 | +7,996 % | +8,700 % | 0,677 % | 100 % | n. d. | trop tôt |

## Avant frais : où une idée voit juste

Le brut est le résultat sans l'écart achat-vente. Une case au brut nettement positif (t de 2,0 ou plus) voit juste : si son net est négatif, le mouvement qu'elle attrape est plus petit que l'écart payé, et la piste est un marché moins cher ou une tenue plus longue. Sur 18 cases jugées, environ 0,5 passent ce seuil par hasard.

| Idée, classe | Trades | Essais | Brut moyen | t du brut | Écart moyen | Net moyen |
|---|---:|---:|---:|---:|---:|---:|
| retour-60, crypto, marchés chers | 50 | 43 | +3,179 % | +3,0 | 2,171 % | +1,042 % |
| rattrapage, crypto, marchés chers | 211 | 45 | +0,889 % | +2,8 | 3,205 % | -2,336 % |
| retour-15, crypto, marchés chers | 71 | 59 | +1,698 % | +2,8 | 1,756 % | -0,085 % |
| rattrapage, crypto | 142 | 43 | +0,153 % | +2,6 | 0,309 % | -0,217 % |

## Ordres réels sur le compte démo

Le même trade, noté au prix coté puis servi sur le compte. L'écart d'exécution est la différence entre les deux.

| Classe | Ordres | Résultat noté | Résultat servi | Écart d'exécution | Total |
|---|---:|---:|---:|---:|---:|
| Matières premières, marchés chers | 1 | -0,110 % | -0,110 % | +0,000 % | -0,21 € |
| Crypto, marchés chers | 28 | -2,840 % | -3,051 % | -0,211 % | -172,41 € |
| Indices, marchés chers | 2 | +0,154 % | +0,046 % | -0,108 % | +0,18 € |
| Actions, marchés chers | 51 | -0,793 % | -0,734 % | +0,058 % | -70,82 € |
| Matières premières | 53 | -0,034 % | -0,029 % | +0,004 % | -2,52 € |
| Crypto | 49 | -0,166 % | -0,163 % | +0,003 % | -15,92 € |
| Devises | 76 | -0,009 % | -0,009 % | -0,000 % | -1,86 € |
| Indices | 47 | -0,038 % | -0,037 % | +0,001 % | -3,34 € |
| Actions | 103 | -0,090 % | -0,097 % | -0,006 % | -19,67 € |

## Promotion vers le compte Règles

Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : 300 trades, 100 essais, 15 jours de bourse, un t d'au moins 3,0, un net positif sur chaque moitié de la période et sans son meilleur jour, 30 ordres réels au résultat servi positif, et pas de verdict « à couper » dans le rejeu sur l'historique.

Aucune case ne les remplit. Les plus proches :

| Case | Net moyen | t | Conditions remplies | Ce qui manque |
|---|---:|---:|---:|---|
| retour-15, crypto | +0,263 % | +2,5 | 4 sur 9 | 16 trades sur 300 ; 9 essais sur 100 ; 3 jours sur 15 ; t de +2,5 pour 3,0 demandé ; 8 ordres réels sur 30 |
| cassure, indices | +0,163 % | +2,2 | 4 sur 9 | 18 trades sur 300 ; 13 essais sur 100 ; 2 jours sur 15 ; t de +2,2 pour 3,0 demandé ; 13 ordres réels sur 30 |
| rare-retour-15, crypto, marchés chers | +2,840 % | +6,6 | 3 sur 9 | 4 trades sur 300 ; 4 essais sur 100 ; 1 jour sur 15 ; un seul jour de trades ; 0 ordre réel sur 30 |
| fausse-cassure, crypto, marchés chers | +1,025 % | +1,7 | 3 sur 9 | 16 trades sur 300 ; 15 essais sur 100 ; 4 jours sur 15 ; t de +1,7 pour 3,0 demandé ; 0 ordre réel sur 30 |
| fausse-cassure, crypto | +0,144 % | +1,3 | 3 sur 9 | 8 trades sur 300 ; 4 essais sur 100 ; 3 jours sur 15 ; t de +1,3 pour 3,0 demandé ; 0 ordre réel sur 30 |

## Par jour

| Jour | Trades | Net moyen | Gagnants |
|---|---:|---:|---:|
| 2026-12-10 | 1554 | -0,632 % | 35 % |
| 2026-12-11 | 3136 | -0,716 % | 32 % |
| 2026-12-12 | 336 | -2,387 % | 22 % |
| 2026-12-13 | 366 | -1,130 % | 28 % |
