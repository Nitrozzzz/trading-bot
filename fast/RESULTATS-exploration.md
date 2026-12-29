# Exploration : ce que donnent les idées

Du 26/12/2026 20:00 au 29/12/2026 02:16 (heure de Paris) : 974 trades sur 99 marchés, 2 passés en ordres réels sur le compte démo.

Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant 30 essais. « À couper » : t de -2,0 ou moins. « À confirmer » : t de 2,0 ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.

Deux bilans séparés : les marchés courants (0,5 % d'écart achat-vente au plus au moment du trade) et les marchés chers (au-dessus). Sur un marché cher, l'écart payé à chaque aller-retour dépasse souvent le mouvement attendu : les mélanger ferait couper une idée pour le seul coût de ces marchés.

## Par explorateur

Chaque idée appartient à un explorateur, qui regarde le marché sous un angle : Réaction (mouvements brusques de quelques minutes), Patience (mouvements plus rares, tenus plus longtemps), Horloge (heure de la journée), Liens (un marché qui en entraîne d'autres), Niveaux (creux et sommets des jours passés). Chaque idée ayant son miroir, le résultat moyen d'un explorateur ne dit rien : il vaut l'écart payé. Ce qui compte, c'est le mouvement que ses trades attrapent face à cet écart, et ce que montrent ses cases (idée et classe d'actifs).

| Explorateur | Idées | Trades | Mouvement moyen | Écart moyen | Cases jugées | À confirmer | À couper | Meilleure case |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Foule | 4 | 138 | 0,265 % | 0,095 % | 0 | 0 | 0 |  |
| Horloge | 4 | 16 | 0,097 % | 0,016 % | 0 | 0 | 0 |  |
| Liens | 6 | 36 | 0,109 % | 0,049 % | 0 | 0 | 0 |  |
| Patience | 6 | 32 | 0,271 % | 0,042 % | 0 | 0 | 0 |  |
| Réaction | 10 | 714 | 0,215 % | 0,081 % | 0 | 0 | 0 |  |
| Foule, marchés chers | 4 | 18 | 0,361 % | 0,662 % | 0 | 0 | 0 |  |
| Réaction, marchés chers | 2 | 20 | 0,217 % | 0,787 % | 0 | 0 | 0 |  |

## Par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| lent-retour-60 | 2 | 2 | +0,159 % | +0,180 % | 0,018 % | 100 % | +4,6 | trop tôt |
| rare-retour-15 | 5 | 3 | +0,152 % | +0,192 % | 0,043 % | 80 % | +2,8 | trop tôt |
| retour-60 | 21 | 12 | +0,124 % | +0,169 % | 0,045 % | 62 % | +1,6 | trop tôt |
| lent-retour-240 | 9 | 6 | +0,141 % | +0,192 % | 0,047 % | 67 % | +1,5 | trop tôt |
| fausse-cassure | 23 | 16 | +0,075 % | +0,103 % | 0,028 % | 52 % | +1,5 | trop tôt |
| contre-euro | 8 | 4 | +0,027 % | +0,080 % | 0,082 % | 62 % | +1,0 | trop tôt |
| foule-9h05-avec | 33 | 2 | -0,002 % | +0,092 % | 0,099 % | 36 % | +0,9 | trop tôt |
| contre-us500 | 9 | 3 | +0,093 % | +0,112 % | 0,020 % | 78 % | +0,7 | trop tôt |
| retour-5 | 119 | 32 | -0,006 % | +0,038 % | 0,044 % | 47 % | -0,2 | rien de net |
| retour-15 | 68 | 22 | +0,027 % | +0,074 % | 0,049 % | 60 % | -0,4 | trop tôt |
| foule-15h35-avec | 36 | 2 | -0,107 % | -0,015 % | 0,092 % | 50 % | -0,4 | trop tôt |
| elan-15 | 68 | 22 | -0,122 % | -0,074 % | 0,049 % | 15 % | -0,5 | trop tôt |
| elan-5 | 119 | 32 | -0,082 % | -0,038 % | 0,044 % | 30 % | -1,2 | rien de net |
| sillage-us500 | 9 | 3 | -0,131 % | -0,112 % | 0,020 % | 22 % | -1,3 | trop tôt |
| foule-15h35-contre | 36 | 2 | -0,078 % | +0,015 % | 0,092 % | 28 % | -1,3 | trop tôt |
| foule-9h05-contre | 33 | 2 | -0,187 % | -0,092 % | 0,099 % | 24 % | -1,7 | trop tôt |
| lent-elan-240 | 9 | 6 | -0,244 % | -0,192 % | 0,047 % | 33 % | -2,0 | trop tôt |
| cassure | 23 | 16 | -0,131 % | -0,103 % | 0,028 % | 30 % | -2,3 | trop tôt |
| elan-60 | 21 | 12 | -0,213 % | -0,169 % | 0,045 % | 10 % | -2,4 | trop tôt |
| rare-elan-15 | 5 | 3 | -0,232 % | -0,192 % | 0,043 % | 20 % | -2,8 | trop tôt |
| sillage-euro | 8 | 4 | -0,133 % | -0,080 % | 0,082 % | 0 % | -3,3 | trop tôt |
| meneurs | 126 | 37 | -0,103 % | +0,045 % | 0,148 % | 33 % | -3,6 | à couper |
| rattrapage | 126 | 37 | -0,194 % | -0,045 % | 0,148 % | 28 % | -3,9 | à couper |
| lent-elan-60 | 2 | 2 | -0,202 % | -0,180 % | 0,018 % | 0 % | -11,8 | trop tôt |
| contre-dax | 1 | 1 | -0,029 % | +0,017 % | 0,046 % | 0 % | n. d. | trop tôt |
| europe-9h05-achat | 4 | 1 | +0,055 % | +0,078 % | 0,023 % | 100 % | n. d. | trop tôt |
| europe-9h05-vente | 4 | 1 | -0,101 % | -0,078 % | 0,023 % | 0 % | n. d. | trop tôt |
| sillage-dax | 1 | 1 | -0,062 % | -0,017 % | 0,046 % | 0 % | n. d. | trop tôt |
| us-15h35-achat | 4 | 1 | +0,106 % | +0,115 % | 0,009 % | 100 % | n. d. | trop tôt |
| us-15h35-vente | 4 | 1 | -0,124 % | -0,115 % | 0,009 % | 0 % | n. d. | trop tôt |

## Par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| lent-retour-60, indices | 2 | 2 | +0,159 % | +0,180 % | 0,018 % | 100 % | +4,6 | trop tôt |
| foule-9h05-avec, crypto | 2 | 2 | +0,359 % | +0,668 % | 0,308 % | 100 % | +3,5 | trop tôt |
| retour-5, indices | 38 | 15 | +0,037 % | +0,072 % | 0,035 % | 42 % | +1,9 | trop tôt |
| retour-60, indices | 9 | 6 | +0,147 % | +0,167 % | 0,019 % | 89 % | +1,7 | trop tôt |
| lent-retour-240, indices | 5 | 4 | +0,076 % | +0,119 % | 0,025 % | 60 % | +1,2 | trop tôt |
| fausse-cassure, matières premières | 6 | 6 | +0,226 % | +0,292 % | 0,066 % | 50 % | +1,2 | trop tôt |
| contre-euro, devises | 8 | 4 | +0,027 % | +0,080 % | 0,082 % | 62 % | +1,0 | trop tôt |
| retour-60, devises | 12 | 8 | +0,106 % | +0,170 % | 0,065 % | 42 % | +1,0 | trop tôt |
| fausse-cassure, indices | 7 | 5 | +0,031 % | +0,044 % | 0,011 % | 43 % | +0,8 | trop tôt |
| fausse-cassure, devises | 10 | 8 | +0,015 % | +0,032 % | 0,017 % | 60 % | +0,8 | trop tôt |
| contre-us500, indices | 9 | 3 | +0,093 % | +0,112 % | 0,020 % | 78 % | +0,7 | trop tôt |
| lent-retour-240, devises | 4 | 2 | +0,222 % | +0,284 % | 0,074 % | 75 % | +0,6 | trop tôt |
| elan-5, matières premières | 19 | 10 | -0,011 % | +0,076 % | 0,087 % | 47 % | +0,5 | trop tôt |
| retour-15, crypto | 2 | 2 | +0,249 % | +0,558 % | 0,308 % | 50 % | +0,4 | trop tôt |
| retour-15, indices | 24 | 11 | +0,010 % | +0,036 % | 0,027 % | 54 % | +0,4 | trop tôt |
| elan-15, matières premières | 9 | 5 | -0,136 % | -0,038 % | 0,103 % | 11 % | +0,3 | trop tôt |
| retour-15, devises | 33 | 12 | +0,049 % | +0,083 % | 0,034 % | 64 % | +0,1 | trop tôt |
| foule-15h35-avec, crypto | 2 | 2 | -0,000 % | +0,305 % | 0,305 % | 50 % | -0,0 | trop tôt |
| rare-retour-15, indices | 3 | 3 | -0,004 % | +0,015 % | 0,024 % | 67 % | -0,0 | trop tôt |
| retour-5, crypto | 2 | 2 | -0,060 % | +0,249 % | 0,308 % | 50 % | -0,1 | trop tôt |
| retour-5, devises | 60 | 17 | +0,018 % | +0,045 % | 0,028 % | 57 % | -0,3 | trop tôt |
| rare-elan-15, indices | 3 | 3 | -0,033 % | -0,015 % | 0,024 % | 33 % | -0,3 | trop tôt |
| retour-15, matières premières | 9 | 5 | -0,061 % | +0,038 % | 0,103 % | 67 % | -0,6 | trop tôt |
| lent-elan-240, devises | 4 | 2 | -0,346 % | -0,284 % | 0,074 % | 25 % | -0,8 | trop tôt |
| cassure, indices | 7 | 5 | -0,057 % | -0,044 % | 0,011 % | 43 % | -1,1 | trop tôt |
| meneurs, matières premières | 61 | 21 | -0,027 % | +0,074 % | 0,099 % | 44 % | -1,1 | trop tôt |
| elan-5, crypto | 2 | 2 | -0,558 % | -0,249 % | 0,308 % | 0 % | -1,2 | trop tôt |
| retour-5, matières premières | 19 | 10 | -0,163 % | -0,076 % | 0,087 % | 26 % | -1,3 | trop tôt |
| sillage-us500, indices | 9 | 3 | -0,131 % | -0,112 % | 0,020 % | 22 % | -1,3 | trop tôt |
| rattrapage, devises | 3 | 3 | -0,146 % | +0,084 % | 0,230 % | 33 % | -1,4 | trop tôt |
| elan-15, indices | 24 | 11 | -0,062 % | -0,036 % | 0,027 % | 21 % | -1,4 | trop tôt |
| elan-15, crypto | 2 | 2 | -0,868 % | -0,558 % | 0,308 % | 0 % | -1,5 | trop tôt |
| meneurs, indices | 33 | 23 | -0,043 % | +0,048 % | 0,093 % | 30 % | -1,5 | trop tôt |
| rattrapage, matières premières | 61 | 21 | -0,175 % | -0,074 % | 0,099 % | 33 % | -1,6 | trop tôt |
| lent-elan-240, indices | 5 | 4 | -0,162 % | -0,119 % | 0,025 % | 40 % | -1,6 | trop tôt |
| elan-60, devises | 12 | 8 | -0,233 % | -0,170 % | 0,065 % | 8 % | -1,9 | trop tôt |
| cassure, matières premières | 6 | 6 | -0,358 % | -0,292 % | 0,066 % | 33 % | -1,9 | trop tôt |
| foule-15h35-contre, crypto | 2 | 2 | -0,611 % | -0,305 % | 0,305 % | 0 % | -1,9 | trop tôt |
| cassure, devises | 10 | 8 | -0,048 % | -0,032 % | 0,017 % | 20 % | -1,9 | trop tôt |
| elan-60, indices | 9 | 6 | -0,187 % | -0,167 % | 0,019 % | 11 % | -2,1 | trop tôt |
| rattrapage, indices | 33 | 23 | -0,139 % | -0,048 % | 0,093 % | 27 % | -2,5 | trop tôt |
| elan-15, devises | 33 | 12 | -0,116 % | -0,083 % | 0,034 % | 12 % | -2,5 | trop tôt |
| elan-5, indices | 38 | 15 | -0,107 % | -0,072 % | 0,035 % | 39 % | -3,1 | trop tôt |
| sillage-euro, devises | 8 | 4 | -0,133 % | -0,080 % | 0,082 % | 0 % | -3,3 | trop tôt |
| elan-5, devises | 60 | 17 | -0,073 % | -0,045 % | 0,028 % | 20 % | -3,7 | trop tôt |
| rattrapage, crypto | 29 | 29 | -0,300 % | +0,006 % | 0,306 % | 17 % | -4,2 | trop tôt |
| meneurs, crypto | 29 | 29 | -0,311 % | -0,006 % | 0,306 % | 17 % | -4,4 | trop tôt |
| meneurs, devises | 3 | 3 | -0,313 % | -0,084 % | 0,230 % | 0 % | -6,6 | trop tôt |
| foule-9h05-contre, crypto | 2 | 2 | -0,977 % | -0,668 % | 0,308 % | 0 % | -10,6 | trop tôt |
| lent-elan-60, indices | 2 | 2 | -0,202 % | -0,180 % | 0,018 % | 0 % | -11,8 | trop tôt |
| contre-dax, indices | 1 | 1 | -0,029 % | +0,017 % | 0,046 % | 0 % | n. d. | trop tôt |
| europe-9h05-achat, indices | 4 | 1 | +0,055 % | +0,078 % | 0,023 % | 100 % | n. d. | trop tôt |
| europe-9h05-vente, indices | 4 | 1 | -0,101 % | -0,078 % | 0,023 % | 0 % | n. d. | trop tôt |
| foule-15h35-avec, matières premières | 15 | 1 | -0,367 % | -0,277 % | 0,090 % | 33 % | n. d. | trop tôt |
| foule-15h35-avec, devises | 5 | 1 | -0,121 % | -0,006 % | 0,116 % | 40 % | n. d. | trop tôt |
| foule-15h35-avec, indices | 12 | 1 | +0,202 % | +0,254 % | 0,051 % | 83 % | n. d. | trop tôt |
| foule-15h35-avec, marchés du week-end | 2 | 1 | -0,085 % | +0,000 % | 0,085 % | 0 % | n. d. | trop tôt |
| foule-15h35-contre, matières premières | 15 | 1 | +0,188 % | +0,277 % | 0,090 % | 60 % | n. d. | trop tôt |
| foule-15h35-contre, devises | 5 | 1 | -0,110 % | +0,006 % | 0,116 % | 0 % | n. d. | trop tôt |
| foule-15h35-contre, indices | 12 | 1 | -0,307 % | -0,254 % | 0,051 % | 8 % | n. d. | trop tôt |
| foule-15h35-contre, marchés du week-end | 2 | 1 | -0,085 % | +0,000 % | 0,085 % | 0 % | n. d. | trop tôt |
| foule-9h05-avec, matières premières | 13 | 1 | +0,127 % | +0,221 % | 0,095 % | 62 % | n. d. | trop tôt |
| foule-9h05-avec, devises | 5 | 1 | -0,214 % | -0,124 % | 0,114 % | 0 % | n. d. | trop tôt |
| foule-9h05-avec, indices | 12 | 1 | -0,106 % | -0,046 % | 0,060 % | 17 % | n. d. | trop tôt |
| foule-9h05-avec, marchés du week-end | 1 | 1 | -0,109 % | +0,000 % | 0,109 % | 0 % | n. d. | trop tôt |
| foule-9h05-contre, matières premières | 13 | 1 | -0,314 % | -0,221 % | 0,095 % | 15 % | n. d. | trop tôt |
| foule-9h05-contre, devises | 5 | 1 | +0,033 % | +0,124 % | 0,114 % | 40 % | n. d. | trop tôt |
| foule-9h05-contre, indices | 12 | 1 | -0,014 % | +0,046 % | 0,060 % | 33 % | n. d. | trop tôt |
| foule-9h05-contre, marchés du week-end | 1 | 1 | -0,110 % | +0,000 % | 0,109 % | 0 % | n. d. | trop tôt |
| rare-elan-15, devises | 2 | 1 | -0,529 % | -0,458 % | 0,072 % | 0 % | n. d. | trop tôt |
| rare-retour-15, devises | 2 | 1 | +0,386 % | +0,458 % | 0,072 % | 100 % | n. d. | trop tôt |
| sillage-dax, indices | 1 | 1 | -0,062 % | -0,017 % | 0,046 % | 0 % | n. d. | trop tôt |
| us-15h35-achat, indices | 4 | 1 | +0,106 % | +0,115 % | 0,009 % | 100 % | n. d. | trop tôt |
| us-15h35-vente, indices | 4 | 1 | -0,124 % | -0,115 % | 0,009 % | 0 % | n. d. | trop tôt |

## Marchés chers (écart de plus de 0,5 %) : par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| foule-15h35-avec | 5 | 2 | -0,321 % | +0,346 % | 0,668 % | 20 % | -0,6 | trop tôt |
| foule-15h35-contre | 5 | 2 | -1,017 % | -0,346 % | 0,668 % | 0 % | -2,9 | trop tôt |
| foule-9h05-contre | 4 | 2 | -0,660 % | -0,003 % | 0,654 % | 0 % | -8,5 | trop tôt |
| rattrapage | 10 | 10 | -0,711 % | +0,073 % | 0,787 % | 0 % | -9,5 | trop tôt |
| foule-9h05-avec | 4 | 2 | -0,649 % | +0,003 % | 0,654 % | 0 % | -10,5 | trop tôt |
| meneurs | 10 | 10 | -0,862 % | -0,073 % | 0,787 % | 0 % | -11,4 | trop tôt |

## Marchés chers (écart de plus de 0,5 %) : par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| foule-15h35-avec, crypto | 4 | 2 | -0,164 % | +0,489 % | 0,654 % | 25 % | -0,5 | trop tôt |
| foule-15h35-contre, crypto | 4 | 2 | -1,146 % | -0,489 % | 0,654 % | 0 % | -3,6 | trop tôt |
| foule-9h05-contre, crypto | 4 | 2 | -0,660 % | -0,003 % | 0,654 % | 0 % | -8,5 | trop tôt |
| rattrapage, crypto | 10 | 10 | -0,711 % | +0,073 % | 0,787 % | 0 % | -9,5 | trop tôt |
| foule-9h05-avec, crypto | 4 | 2 | -0,649 % | +0,003 % | 0,654 % | 0 % | -10,5 | trop tôt |
| meneurs, crypto | 10 | 10 | -0,862 % | -0,073 % | 0,787 % | 0 % | -11,4 | trop tôt |
| foule-15h35-avec, matières premières | 1 | 1 | -0,946 % | -0,225 % | 0,724 % | 0 % | n. d. | trop tôt |
| foule-15h35-contre, matières premières | 1 | 1 | -0,501 % | +0,225 % | 0,724 % | 0 % | n. d. | trop tôt |

## Erreurs : ce que les trades perdants ont en commun

Un trade perd de deux façons : le cours part dans le mauvais sens, ou dans le bon mais de moins que l'écart payé à l'entrée. Chaque idée a son miroir, qui fait l'inverse au même instant : quand l'une part dans le mauvais sens, l'autre part dans le bon, et paie le même écart. Faire le contraire d'un trade perdant est donc déjà noté dans ces tableaux.

| Écart du marché | Trades | Perdants | Partis dans le mauvais sens | Bon sens, gain mangé par l'écart | Mouvement médian attrapé | Écart médian payé |
|---|---:|---:|---:|---:|---:|---:|
| 0,05 % au plus | 496 | 289 (58 %) | 248 | 41 (14 % des perdants) | 0,092 % | 0,021 % |
| 0,05 à 0,5 % | 440 | 307 (70 %) | 224 | 83 (27 % des perdants) | 0,183 % | 0,113 % |
| 0,5 à 1 % | 38 | 37 (97 %) | 20 | 17 (46 % des perdants) | 0,225 % | 0,784 % |

### Contextes où une idée gagne

Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : écart achat-vente, moment de la journée, mouvement face à l'écart, mouvement face à l'habituel, sens du jour, côté des autres clients d'IG. Sur 4 cases jugées, 4 sont « à couper » et 0 gagnent nettement (net positif, t de 2,0 ou plus), ce qui arrive par hasard à environ 0,1 cases. Une case qui gagne ici est une piste de filtre, pas une règle : la colonne « Sur l'historique » dit ce que la même case donne dans le rejeu sur plusieurs mois (fast/replay.py), et c'est lui qui tranche.

Aucune case pour l'instant.

## Ordres réels sur le compte démo

Le même trade, noté au prix coté puis servi sur le compte. L'écart d'exécution est la différence entre les deux.

| Classe | Ordres | Résultat noté | Résultat servi | Écart d'exécution | Total |
|---|---:|---:|---:|---:|---:|
| Crypto | 2 | -0,896 % | -0,892 % | +0,004 % | -3,53 € |

## Promotion vers le compte Règles

Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : 300 trades, 100 essais, 15 jours de bourse, un t d'au moins 3,0, un net positif sur chaque moitié de la période et sans son meilleur jour, 30 ordres réels au résultat servi positif, et pas de verdict « à couper » dans le rejeu sur l'historique.

Aucune case ne les remplit. Les plus proches :

| Case | Net moyen | t | Conditions remplies | Ce qui manque |
|---|---:|---:|---:|---|
| foule-9h05-avec, crypto | +0,359 % | +3,5 | 4 sur 9 | 2 trades sur 300 ; 2 essais sur 100 ; 2 jours sur 15 ; 0 ordre réel sur 30 |
| lent-retour-60, indices | +0,159 % | +4,6 | 3 sur 9 | 2 trades sur 300 ; 2 essais sur 100 ; 1 jour sur 15 ; un seul jour de trades ; 0 ordre réel sur 30 |
| retour-5, indices | +0,037 % | +1,9 | 2 sur 9 | 38 trades sur 300 ; 15 essais sur 100 ; 2 jours sur 15 ; t de +1,9 pour 3,0 demandé ; négatif sans son meilleur jour ; 0 ordre réel sur 30 |
| retour-60, indices | +0,147 % | +1,7 | 2 sur 9 | 9 trades sur 300 ; 6 essais sur 100 ; 1 jour sur 15 ; t de +1,7 pour 3,0 demandé ; un seul jour de trades ; 0 ordre réel sur 30 |
| fausse-cassure, matières premières | +0,226 % | +1,2 | 2 sur 9 | 6 trades sur 300 ; 6 essais sur 100 ; 1 jour sur 15 ; t de +1,2 pour 3,0 demandé ; un seul jour de trades ; 0 ordre réel sur 30 |

## Par jour

| Jour | Trades | Net moyen | Gagnants |
|---|---:|---:|---:|
| 2026-12-26 | 6 | -0,303 % | 17 % |
| 2026-12-27 | 48 | -0,308 % | 23 % |
| 2026-12-28 | 876 | -0,094 % | 36 % |
| 2026-12-29 | 44 | -0,053 % | 34 % |

## Parcours : ce que les trades ont valu en route

« Jamais gagnant » : le trade n'a à aucun moment couvert son écart, l'entrée était mauvaise. « Gain rendu » : il a été gagnant puis a fini perdant, la sortie est en cause. Même au hasard une partie des trades rend son gain, et le miroir d'une idée a le rapport inverse. Le rapport entre le meilleur et le pire moment dit de quel côté penchent les entrées : 1 si elles ne disent rien. Il se lit avant frais et ne suffit pas : seul le net tranche.

| Idée | Trades | Perdants | dont jamais gagnants | dont gain rendu | Gardé par les gagnants | Meilleur moment | Pire moment | Rapport |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cassure | 23 | 70 % | 39 % | 30 % | 48 % | +0,088 % | -0,212 % | 0,42 |
| contre-dax | 1 | 100 % | 0 % | 100 % | n. d. % | +0,090 % | -0,014 % | 6,54 |
| contre-euro | 8 | 38 % | 25 % | 12 % | 66 % | +0,145 % | -0,022 % | 6,68 |
| contre-us500 | 9 | 22 % | 11 % | 11 % | 87 % | +0,152 % | -0,121 % | 1,26 |
| elan-15 | 68 | 85 % | 40 % | 46 % | 87 % | +0,149 % | -0,210 % | 0,71 |
| elan-5 | 119 | 70 % | 39 % | 31 % | 77 % | +0,108 % | -0,166 % | 0,65 |
| elan-60 | 21 | 90 % | 43 % | 48 % | 94 % | +0,078 % | -0,277 % | 0,28 |
| europe-9h05-achat | 4 | 0 % | 0 % | 0 % | 59 % | +0,132 % | -0,080 % | 1,66 |
| europe-9h05-vente | 4 | 100 % | 25 % | 75 % | n. d. % | +0,080 % | -0,132 % | 0,60 |
| fausse-cassure | 23 | 48 % | 9 % | 39 % | 74 % | +0,212 % | -0,088 % | 2,41 |
| foule-15h35-avec | 41 | 54 % | 27 % | 27 % | 80 % | +0,325 % | -0,337 % | 0,97 |
| foule-15h35-contre | 41 | 76 % | 37 % | 39 % | 65 % | +0,337 % | -0,325 % | 1,04 |
| foule-9h05-avec | 37 | 68 % | 24 % | 43 % | 52 % | +0,416 % | -0,149 % | 2,79 |
| foule-9h05-contre | 37 | 78 % | 59 % | 19 % | 79 % | +0,149 % | -0,416 % | 0,36 |
| lent-elan-240 | 9 | 67 % | 33 % | 33 % | 72 % | +0,119 % | -0,393 % | 0,30 |
| lent-elan-60 | 2 | 100 % | 0 % | 100 % | n. d. % | +0,167 % | -0,371 % | 0,45 |
| lent-retour-240 | 9 | 33 % | 0 % | 33 % | 65 % | +0,393 % | -0,119 % | 3,31 |
| lent-retour-60 | 2 | 0 % | 0 % | 0 % | 49 % | +0,371 % | -0,167 % | 2,22 |
| meneurs | 136 | 69 % | 49 % | 21 % | 74 % | +0,291 % | -0,239 % | 1,22 |
| rare-elan-15 | 5 | 80 % | 20 % | 60 % | 25 % | +0,273 % | -0,346 % | 0,79 |
| rare-retour-15 | 5 | 20 % | 20 % | 0 % | 69 % | +0,346 % | -0,273 % | 1,27 |
| rattrapage | 136 | 74 % | 51 % | 24 % | 76 % | +0,239 % | -0,291 % | 0,82 |
| retour-15 | 68 | 40 % | 13 % | 26 % | 77 % | +0,210 % | -0,149 % | 1,40 |
| retour-5 | 119 | 53 % | 22 % | 31 % | 78 % | +0,166 % | -0,108 % | 1,54 |
| retour-60 | 21 | 38 % | 0 % | 38 % | 75 % | +0,277 % | -0,078 % | 3,57 |
| sillage-dax | 1 | 100 % | 100 % | 0 % | n. d. % | +0,014 % | -0,090 % | 0,15 |
| sillage-euro | 8 | 100 % | 75 % | 25 % | n. d. % | +0,022 % | -0,145 % | 0,15 |
| sillage-us500 | 9 | 78 % | 33 % | 44 % | 19 % | +0,121 % | -0,152 % | 0,79 |
| us-15h35-achat | 4 | 0 % | 0 % | 0 % | 69 % | +0,167 % | -0,242 % | 0,69 |
| us-15h35-vente | 4 | 100 % | 0 % | 100 % | n. d. % | +0,242 % | -0,167 % | 1,45 |
| toutes les idées | 974 | 65 % | 35 % | 30 % | 73 % | +0,212 % | -0,212 % | 1,00 |

## Adaptation : ce qu'apprendre des trades passés aurait donné

Chaque jour est joué avec ce qu'on savait le matin même, d'après les seuls trades déjà clos. « Leçons » prévoit le gain de chaque trade d'après son idée, sa classe et son contexte, et ne garde que ceux dont le gain prévu dépasse l'écart. Chaque idée ayant son miroir, choisir au hasard donne un brut nul : un brut nettement positif veut dire que les leçons devinent le sens, un net qui remonte avec un brut nul qu'elles évitent seulement les marchés chers. Le t compte un essai par jour.

| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tout prendre | 968 | -0,103 % | -1,9 | -0,000 % | +0,2 | 0,103 % | 35 % | -0,308 % | -0,092 % |
| Sauter les cases « à couper » | 968 | -0,103 % | -1,9 | -0,000 % | +0,2 | 0,103 % | 35 % | -0,308 % | -0,092 % |
| Seulement les cases « à confirmer » | 0 | | | | | | | | |
| Leçons : gain prévu au-dessus de l'écart | 10 | +0,002 % | -0,3 | +0,012 % | +0,4 | 0,010 % | 50 % | n. d. % | +0,002 % |

Les mêmes trades rangés du pire au meilleur gain net prévu, en cinq parts égales. Si la prévision sait classer, le net réel monte de haut en bas.

| Net prévu | Net réel | Brut prévu | Brut réel | Écart moyen | Trades |
|---:|---:|---:|---:|---:|---:|
| -0,328 % | -0,322 % | -0,004 % | -0,004 % | 0,324 % | 194 |
| -0,103 % | -0,106 % | +0,001 % | -0,002 % | 0,104 % | 193 |
| -0,050 % | -0,052 % | +0,000 % | -0,001 % | 0,051 % | 194 |
| -0,025 % | -0,042 % | +0,000 % | -0,017 % | 0,025 % | 193 |
| -0,010 % | +0,010 % | +0,003 % | +0,023 % | 0,013 % | 194 |
