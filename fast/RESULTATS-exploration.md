# Exploration : ce que donnent les idées

Du 26/12/2026 20:00 au 31/12/2026 11:00 (heure de Paris) : 3600 trades sur 128 marchés, 153 passés en ordres réels sur le compte démo.

Chaque trade est noté au prix coté à la minute où l'idée se déclenche : achat au prix vendeur, vente au prix acheteur. L'écart est donc payé. Ce ne sont pas des ordres passés : un ordre réel peut être servi à un autre prix.

Le t compte comme un seul essai les trades d'une idée ouverts dans le même quart d'heure. Pas de verdict avant 30 essais. « À couper » : t de -2,0 ou moins. « À confirmer » : t de 2,0 ou plus, ce qui arrive par hasard à une case sur vingt : seuls les jours suivants tranchent.

Deux bilans séparés : les marchés courants (0,5 % d'écart achat-vente au plus au moment du trade) et les marchés chers (au-dessus). Sur un marché cher, l'écart payé à chaque aller-retour dépasse souvent le mouvement attendu : les mélanger ferait couper une idée pour le seul coût de ces marchés.

## Par explorateur

Chaque idée appartient à un explorateur, qui regarde le marché sous un angle : Réaction (mouvements brusques de quelques minutes), Patience (mouvements plus rares, tenus plus longtemps), Horloge (heure de la journée), Liens (un marché qui en entraîne d'autres), Niveaux (creux et sommets des jours passés). Chaque idée ayant son miroir, le résultat moyen d'un explorateur ne dit rien : il vaut l'écart payé. Ce qui compte, c'est le mouvement que ses trades attrapent face à cet écart, et ce que montrent ses cases (idée et classe d'actifs).

| Explorateur | Idées | Trades | Mouvement moyen | Écart moyen | Cases jugées | À confirmer | À couper | Meilleure case |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Réaction | 12 | 2750 | 0,250 % | 0,063 % | 22 | 1 | 8 | retour-60, devises : +0,063 %, t +2,2 |
| Foule | 4 | 404 | 0,414 % | 0,097 % | 0 | 0 | 0 |  |
| Horloge | 4 | 56 | 0,154 % | 0,015 % | 0 | 0 | 0 |  |
| Liens | 8 | 128 | 0,113 % | 0,028 % | 0 | 0 | 0 |  |
| Niveaux | 2 | 2 | 0,350 % | 0,031 % | 0 | 0 | 0 |  |
| Patience | 6 | 160 | 0,581 % | 0,045 % | 0 | 0 | 0 |  |
| Foule, marchés chers | 4 | 38 | 0,586 % | 0,667 % | 0 | 0 | 0 |  |
| Réaction, marchés chers | 6 | 62 | 0,299 % | 0,715 % | 0 | 0 | 0 |  |

## Par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| rare-elan-15 | 33 | 18 | +0,397 % | +0,445 % | 0,044 % | 36 % | +1,0 | trop tôt |
| sillage-us500 | 36 | 10 | +0,021 % | +0,038 % | 0,017 % | 44 % | +0,9 | trop tôt |
| elan-15 | 300 | 97 | +0,006 % | +0,050 % | 0,044 % | 39 % | +0,9 | rien de net |
| lent-elan-60 | 15 | 10 | +0,677 % | +0,715 % | 0,039 % | 27 % | +0,9 | trop tôt |
| us-15h35-vente | 12 | 3 | +0,124 % | +0,133 % | 0,009 % | 58 % | +0,8 | trop tôt |
| contre-dax | 9 | 7 | +0,018 % | +0,041 % | 0,025 % | 44 % | +0,7 | trop tôt |
| europe-9h05-vente | 16 | 4 | +0,038 % | +0,057 % | 0,019 % | 62 % | +0,6 | trop tôt |
| contre-euro | 18 | 9 | +0,002 % | +0,037 % | 0,048 % | 50 % | +0,6 | trop tôt |
| lent-retour-240 | 32 | 23 | +0,061 % | +0,113 % | 0,050 % | 53 % | +0,6 | trop tôt |
| elan-60 | 137 | 62 | +0,006 % | +0,057 % | 0,048 % | 26 % | +0,6 | rien de net |
| cassure | 105 | 79 | +0,031 % | +0,061 % | 0,030 % | 39 % | +0,5 | rien de net |
| foule-15h35-contre | 108 | 4 | +0,158 % | +0,257 % | 0,096 % | 55 % | +0,2 | trop tôt |
| elan-5 | 467 | 123 | -0,030 % | +0,010 % | 0,040 % | 34 % | -0,5 | rien de net |
| foule-9h05-avec | 94 | 4 | -0,155 % | -0,057 % | 0,099 % | 30 % | -0,8 | trop tôt |
| us-15h35-achat | 12 | 3 | -0,142 % | -0,133 % | 0,009 % | 42 % | -0,9 | trop tôt |
| lent-retour-60 | 15 | 10 | -0,753 % | -0,715 % | 0,039 % | 73 % | -0,9 | trop tôt |
| retour-60 | 137 | 62 | -0,108 % | -0,057 % | 0,048 % | 55 % | -1,1 | rien de net |
| foule-9h05-contre | 94 | 4 | -0,041 % | +0,057 % | 0,099 % | 44 % | -1,1 | trop tôt |
| rare-retour-15 | 33 | 18 | -0,492 % | -0,445 % | 0,044 % | 52 % | -1,2 | trop tôt |
| europe-9h05-achat | 16 | 4 | -0,077 % | -0,057 % | 0,019 % | 38 % | -1,4 | trop tôt |
| contre-us500 | 36 | 10 | -0,054 % | -0,038 % | 0,017 % | 33 % | -1,5 | trop tôt |
| lent-elan-240 | 32 | 23 | -0,166 % | -0,113 % | 0,050 % | 41 % | -1,6 | trop tôt |
| retour-15 | 300 | 97 | -0,093 % | -0,050 % | 0,044 % | 43 % | -1,6 | rien de net |
| retour-5 | 467 | 123 | -0,050 % | -0,010 % | 0,040 % | 47 % | -1,6 | rien de net |
| fausse-cassure | 105 | 79 | -0,092 % | -0,061 % | 0,030 % | 45 % | -1,8 | rien de net |
| foule-15h35-avec | 108 | 4 | -0,356 % | -0,257 % | 0,096 % | 30 % | -1,9 | trop tôt |
| sillage-dax | 9 | 7 | -0,064 % | -0,041 % | 0,025 % | 22 % | -2,0 | trop tôt |
| sillage-euro | 18 | 9 | -0,073 % | -0,037 % | 0,048 % | 28 % | -2,1 | trop tôt |
| meneurs | 365 | 92 | -0,097 % | +0,029 % | 0,124 % | 35 % | -2,2 | à couper |
| rattrapage | 365 | 92 | -0,155 % | -0,029 % | 0,124 % | 33 % | -3,7 | à couper |
| contre-or | 1 | 1 | -0,284 % | -0,190 % | 0,094 % | 0 % | n. d. | trop tôt |
| creux-ordre | 1 | 1 | -0,300 % | -0,269 % | 0,031 % | 0 % | n. d. | trop tôt |
| creux-ordre-suivi | 1 | 1 | +0,400 % | +0,431 % | 0,031 % | 100 % | n. d. | trop tôt |
| ecart-retour | 1 | 1 | -5,574 % | -5,540 % | 0,033 % | 0 % | n. d. | trop tôt |
| ecart-suivi | 1 | 1 | +5,506 % | +5,540 % | 0,033 % | 100 % | n. d. | trop tôt |
| sillage-or | 1 | 1 | +0,096 % | +0,190 % | 0,094 % | 100 % | n. d. | trop tôt |

## Par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| retour-60, devises | 84 | 39 | +0,063 % | +0,107 % | 0,043 % | 62 % | +2,2 | à confirmer |
| foule-15h35-contre, matières premières | 54 | 3 | +0,270 % | +0,387 % | 0,114 % | 63 % | +2,1 | trop tôt |
| lent-retour-60, devises | 5 | 2 | +0,086 % | +0,111 % | 0,027 % | 100 % | +1,3 | trop tôt |
| foule-9h05-contre, indices | 33 | 3 | +0,059 % | +0,107 % | 0,047 % | 55 % | +1,0 | trop tôt |
| fausse-cassure, devises | 42 | 35 | +0,015 % | +0,032 % | 0,018 % | 55 % | +1,0 | rien de net |
| rare-elan-15, matières premières | 3 | 2 | +4,570 % | +4,677 % | 0,106 % | 67 % | +1,0 | trop tôt |
| sillage-us500, indices | 36 | 10 | +0,021 % | +0,038 % | 0,017 % | 44 % | +0,9 | trop tôt |
| lent-elan-60, matières premières | 2 | 2 | +5,519 % | +5,596 % | 0,076 % | 50 % | +0,9 | trop tôt |
| elan-60, matières premières | 14 | 11 | +0,972 % | +1,069 % | 0,097 % | 36 % | +0,9 | trop tôt |
| elan-15, matières premières | 42 | 27 | +0,239 % | +0,328 % | 0,091 % | 38 % | +0,9 | trop tôt |
| cassure, matières premières | 28 | 25 | +0,182 % | +0,242 % | 0,060 % | 50 % | +0,9 | trop tôt |
| us-15h35-vente, indices | 12 | 3 | +0,124 % | +0,133 % | 0,009 % | 58 % | +0,8 | trop tôt |
| contre-dax, indices | 9 | 7 | +0,018 % | +0,041 % | 0,025 % | 44 % | +0,7 | trop tôt |
| europe-9h05-vente, indices | 16 | 4 | +0,038 % | +0,057 % | 0,019 % | 62 % | +0,6 | trop tôt |
| contre-euro, devises | 18 | 9 | +0,002 % | +0,037 % | 0,048 % | 50 % | +0,6 | trop tôt |
| elan-15, indices | 80 | 45 | +0,037 % | +0,063 % | 0,027 % | 42 % | +0,6 | rien de net |
| foule-15h35-contre, indices | 34 | 3 | +0,095 % | +0,139 % | 0,042 % | 53 % | +0,5 | trop tôt |
| lent-retour-240, indices | 12 | 9 | +0,045 % | +0,086 % | 0,033 % | 58 % | +0,5 | trop tôt |
| rare-elan-15, indices | 18 | 13 | +0,087 % | +0,131 % | 0,038 % | 39 % | +0,5 | trop tôt |
| elan-5, matières premières | 90 | 51 | +0,069 % | +0,160 % | 0,091 % | 39 % | +0,4 | rien de net |
| rare-retour-15, devises | 12 | 5 | +0,105 % | +0,142 % | 0,038 % | 75 % | +0,3 | trop tôt |
| cassure, indices | 34 | 31 | +0,019 % | +0,033 % | 0,013 % | 41 % | +0,3 | rien de net |
| lent-retour-60, indices | 8 | 6 | -0,048 % | -0,011 % | 0,037 % | 62 % | +0,3 | trop tôt |
| lent-retour-240, matières premières | 5 | 5 | +0,110 % | +0,207 % | 0,097 % | 40 % | +0,2 | trop tôt |
| foule-15h35-contre, crypto | 4 | 4 | +0,073 % | +0,380 % | 0,307 % | 50 % | +0,2 | trop tôt |
| elan-60, indices | 37 | 24 | +0,002 % | +0,037 % | 0,028 % | 38 % | +0,1 | trop tôt |
| lent-retour-240, devises | 15 | 10 | +0,057 % | +0,103 % | 0,048 % | 53 % | -0,1 | trop tôt |
| elan-60, crypto | 2 | 2 | -0,094 % | +0,211 % | 0,305 % | 50 % | -0,2 | trop tôt |
| foule-9h05-avec, crypto | 4 | 4 | -0,054 % | +0,255 % | 0,309 % | 50 % | -0,2 | trop tôt |
| retour-5, indices | 140 | 58 | -0,006 % | +0,021 % | 0,027 % | 42 % | -0,3 | rien de net |
| elan-15, crypto | 6 | 6 | -0,198 % | +0,108 % | 0,305 % | 33 % | -0,5 | trop tôt |
| foule-9h05-contre, matières premières | 43 | 3 | -0,056 % | +0,062 % | 0,119 % | 40 % | -0,6 | trop tôt |
| meneurs, matières premières | 223 | 72 | -0,053 % | +0,051 % | 0,102 % | 39 % | -0,6 | rien de net |
| lent-elan-240, matières premières | 5 | 5 | -0,304 % | -0,207 % | 0,097 % | 40 % | -0,7 | trop tôt |
| foule-9h05-contre, devises | 13 | 3 | -0,075 % | +0,014 % | 0,104 % | 38 % | -0,7 | trop tôt |
| lent-elan-60, indices | 8 | 6 | -0,026 % | +0,011 % | 0,037 % | 38 % | -0,7 | trop tôt |
| foule-9h05-avec, devises | 13 | 3 | -0,103 % | -0,014 % | 0,104 % | 23 % | -0,9 | trop tôt |
| retour-5, crypto | 4 | 4 | -0,219 % | +0,088 % | 0,307 % | 25 % | -0,9 | trop tôt |
| retour-60, crypto | 2 | 2 | -0,516 % | -0,211 % | 0,305 % | 50 % | -0,9 | trop tôt |
| us-15h35-achat, indices | 12 | 3 | -0,142 % | -0,133 % | 0,009 % | 42 % | -0,9 | trop tôt |
| foule-15h35-avec, indices | 34 | 3 | -0,183 % | -0,139 % | 0,042 % | 38 % | -0,9 | trop tôt |
| lent-retour-60, matières premières | 2 | 2 | -5,673 % | -5,596 % | 0,076 % | 50 % | -1,0 | trop tôt |
| fausse-cassure, indices | 34 | 31 | -0,046 % | -0,033 % | 0,013 % | 44 % | -1,0 | rien de net |
| foule-15h35-contre, devises | 14 | 3 | -0,067 % | +0,039 % | 0,094 % | 36 % | -1,0 | trop tôt |
| rare-elan-15, devises | 12 | 5 | -0,180 % | -0,142 % | 0,038 % | 25 % | -1,0 | trop tôt |
| rare-retour-15, matières premières | 3 | 2 | -4,784 % | -4,677 % | 0,106 % | 0 % | -1,0 | trop tôt |
| lent-elan-240, devises | 15 | 10 | -0,150 % | -0,103 % | 0,048 % | 40 % | -1,0 | trop tôt |
| retour-5, devises | 233 | 65 | +0,004 % | +0,028 % | 0,023 % | 53 % | -1,1 | rien de net |
| retour-15, crypto | 6 | 6 | -0,414 % | -0,108 % | 0,305 % | 33 % | -1,1 | trop tôt |
| retour-60, matières premières | 14 | 11 | -1,167 % | -1,069 % | 0,097 % | 50 % | -1,1 | trop tôt |
| lent-elan-240, indices | 12 | 9 | -0,128 % | -0,086 % | 0,033 % | 42 % | -1,1 | trop tôt |
| foule-9h05-avec, matières premières | 43 | 3 | -0,181 % | -0,062 % | 0,119 % | 42 % | -1,1 | trop tôt |
| retour-15, matières premières | 42 | 27 | -0,417 % | -0,328 % | 0,091 % | 50 % | -1,2 | trop tôt |
| rare-retour-15, indices | 18 | 13 | -0,175 % | -0,131 % | 0,038 % | 44 % | -1,3 | trop tôt |
| retour-60, indices | 37 | 24 | -0,073 % | -0,037 % | 0,028 % | 43 % | -1,3 | trop tôt |
| europe-9h05-achat, indices | 16 | 4 | -0,077 % | -0,057 % | 0,019 % | 38 % | -1,4 | trop tôt |
| rattrapage, devises | 6 | 6 | -0,102 % | +0,039 % | 0,140 % | 33 % | -1,5 | trop tôt |
| fausse-cassure, matières premières | 28 | 25 | -0,302 % | -0,242 % | 0,060 % | 32 % | -1,5 | trop tôt |
| contre-us500, indices | 36 | 10 | -0,054 % | -0,038 % | 0,017 % | 33 % | -1,5 | trop tôt |
| elan-5, indices | 140 | 58 | -0,049 % | -0,021 % | 0,027 % | 40 % | -1,5 | rien de net |
| elan-5, crypto | 4 | 4 | -0,395 % | -0,088 % | 0,307 % | 25 % | -1,6 | trop tôt |
| foule-15h35-avec, crypto | 4 | 4 | -0,686 % | -0,380 % | 0,307 % | 25 % | -1,6 | trop tôt |
| lent-elan-60, devises | 5 | 2 | -0,136 % | -0,111 % | 0,027 % | 0 % | -1,7 | trop tôt |
| retour-15, indices | 80 | 45 | -0,088 % | -0,063 % | 0,027 % | 41 % | -1,9 | rien de net |
| retour-15, devises | 172 | 59 | -0,005 % | +0,026 % | 0,031 % | 42 % | -1,9 | rien de net |
| rattrapage, indices | 83 | 53 | -0,055 % | +0,014 % | 0,069 % | 36 % | -1,9 | rien de net |
| retour-5, matières premières | 90 | 51 | -0,251 % | -0,160 % | 0,091 % | 38 % | -1,9 | rien de net |
| foule-9h05-contre, crypto | 4 | 4 | -0,564 % | -0,255 % | 0,309 % | 25 % | -2,0 | trop tôt |
| sillage-dax, indices | 9 | 7 | -0,064 % | -0,041 % | 0,025 % | 22 % | -2,0 | trop tôt |
| sillage-euro, devises | 18 | 9 | -0,073 % | -0,037 % | 0,048 % | 28 % | -2,1 | trop tôt |
| meneurs, devises | 6 | 6 | -0,179 % | -0,039 % | 0,140 % | 33 % | -2,3 | trop tôt |
| elan-15, devises | 172 | 59 | -0,058 % | -0,026 % | 0,031 % | 37 % | -2,7 | à couper |
| rattrapage, matières premières | 223 | 72 | -0,155 % | -0,051 % | 0,102 % | 33 % | -2,8 | à couper |
| foule-15h35-avec, devises | 14 | 3 | -0,145 % | -0,039 % | 0,094 % | 21 % | -2,8 | trop tôt |
| cassure, devises | 42 | 35 | -0,050 % | -0,032 % | 0,018 % | 31 % | -2,8 | à couper |
| meneurs, indices | 83 | 53 | -0,083 % | -0,014 % | 0,069 % | 33 % | -2,8 | à couper |
| foule-9h05-avec, indices | 33 | 3 | -0,155 % | -0,107 % | 0,047 % | 15 % | -3,3 | trop tôt |
| meneurs, crypto | 53 | 53 | -0,292 % | +0,013 % | 0,305 % | 21 % | -3,6 | à couper |
| foule-15h35-avec, matières premières | 54 | 3 | -0,504 % | -0,387 % | 0,114 % | 28 % | -3,7 | trop tôt |
| rattrapage, crypto | 53 | 53 | -0,318 % | -0,013 % | 0,305 % | 26 % | -3,9 | à couper |
| elan-5, devises | 233 | 65 | -0,052 % | -0,028 % | 0,023 % | 28 % | -4,4 | à couper |
| elan-60, devises | 84 | 39 | -0,150 % | -0,107 % | 0,043 % | 19 % | -5,5 | à couper |
| cassure, crypto | 1 | 1 | -0,383 % | -0,076 % | 0,308 % | 0 % | n. d. | trop tôt |
| contre-or, matières premières | 1 | 1 | -0,284 % | -0,190 % | 0,094 % | 0 % | n. d. | trop tôt |
| creux-ordre, matières premières | 1 | 1 | -0,300 % | -0,269 % | 0,031 % | 0 % | n. d. | trop tôt |
| creux-ordre-suivi, matières premières | 1 | 1 | +0,400 % | +0,431 % | 0,031 % | 100 % | n. d. | trop tôt |
| ecart-retour, matières premières | 1 | 1 | -5,574 % | -5,540 % | 0,033 % | 0 % | n. d. | trop tôt |
| ecart-suivi, matières premières | 1 | 1 | +5,506 % | +5,540 % | 0,033 % | 100 % | n. d. | trop tôt |
| fausse-cassure, crypto | 1 | 1 | -0,232 % | +0,076 % | 0,308 % | 0 % | n. d. | trop tôt |
| foule-15h35-avec, marchés du week-end | 2 | 1 | -0,085 % | +0,000 % | 0,085 % | 0 % | n. d. | trop tôt |
| foule-15h35-contre, marchés du week-end | 2 | 1 | -0,085 % | +0,000 % | 0,085 % | 0 % | n. d. | trop tôt |
| foule-9h05-avec, marchés du week-end | 1 | 1 | -0,109 % | +0,000 % | 0,109 % | 0 % | n. d. | trop tôt |
| foule-9h05-contre, marchés du week-end | 1 | 1 | -0,110 % | +0,000 % | 0,109 % | 0 % | n. d. | trop tôt |
| sillage-or, matières premières | 1 | 1 | +0,096 % | +0,190 % | 0,094 % | 100 % | n. d. | trop tôt |

## Marchés chers (écart de plus de 0,5 %) : par idée

| Idée | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| foule-15h35-contre | 11 | 4 | -0,395 % | +0,282 % | 0,676 % | 27 % | -1,3 | trop tôt |
| foule-9h05-avec | 8 | 4 | -0,620 % | +0,033 % | 0,655 % | 12 % | -2,0 | trop tôt |
| foule-15h35-avec | 11 | 4 | -0,954 % | -0,282 % | 0,676 % | 9 % | -2,2 | trop tôt |
| foule-9h05-contre | 8 | 4 | -0,690 % | -0,033 % | 0,655 % | 12 % | -2,2 | trop tôt |
| rattrapage | 29 | 28 | -0,622 % | +0,098 % | 0,719 % | 7 % | -7,6 | trop tôt |
| meneurs | 29 | 28 | -0,816 % | -0,098 % | 0,719 % | 0 % | -10,3 | trop tôt |
| elan-15 | 1 | 1 | -1,064 % | -0,533 % | 0,533 % | 0 % | n. d. | trop tôt |
| elan-60 | 1 | 1 | -0,624 % | +0,138 % | 0,764 % | 0 % | n. d. | trop tôt |
| retour-15 | 1 | 1 | +0,000 % | +0,533 % | 0,533 % | 0 % | n. d. | trop tôt |
| retour-60 | 1 | 1 | -0,905 % | -0,138 % | 0,764 % | 0 % | n. d. | trop tôt |

## Marchés chers (écart de plus de 0,5 %) : par idée et classe d'actifs

| Idée, classe | Trades | Essais | Net moyen | Brut moyen | Écart moyen | Gagnants | t | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| foule-15h35-contre, crypto | 8 | 4 | -0,315 % | +0,339 % | 0,653 % | 38 % | -0,6 | trop tôt |
| foule-15h35-avec, crypto | 8 | 4 | -0,989 % | -0,339 % | 0,653 % | 12 % | -2,0 | trop tôt |
| foule-9h05-avec, crypto | 8 | 4 | -0,620 % | +0,033 % | 0,655 % | 12 % | -2,0 | trop tôt |
| foule-9h05-contre, crypto | 8 | 4 | -0,690 % | -0,033 % | 0,655 % | 12 % | -2,2 | trop tôt |
| rattrapage, crypto | 26 | 26 | -0,591 % | +0,103 % | 0,694 % | 8 % | -6,6 | trop tôt |
| foule-15h35-contre, matières premières | 3 | 3 | -0,609 % | +0,130 % | 0,736 % | 0 % | -8,3 | trop tôt |
| meneurs, matières premières | 3 | 3 | -0,984 % | -0,053 % | 0,936 % | 0 % | -8,7 | trop tôt |
| meneurs, crypto | 26 | 26 | -0,797 % | -0,103 % | 0,694 % | 0 % | -9,4 | trop tôt |
| rattrapage, matières premières | 3 | 3 | -0,887 % | +0,053 % | 0,936 % | 0 % | -10,2 | trop tôt |
| foule-15h35-avec, matières premières | 3 | 3 | -0,863 % | -0,130 % | 0,736 % | 0 % | -14,1 | trop tôt |
| elan-15, crypto | 1 | 1 | -1,064 % | -0,533 % | 0,533 % | 0 % | n. d. | trop tôt |
| elan-60, crypto | 1 | 1 | -0,624 % | +0,138 % | 0,764 % | 0 % | n. d. | trop tôt |
| retour-15, crypto | 1 | 1 | +0,000 % | +0,533 % | 0,533 % | 0 % | n. d. | trop tôt |
| retour-60, crypto | 1 | 1 | -0,905 % | -0,138 % | 0,764 % | 0 % | n. d. | trop tôt |

## Avant frais : où une idée voit juste

Le brut est le résultat sans l'écart achat-vente. Une case au brut nettement positif (t de 2,0 ou plus) voit juste : si son net est négatif, le mouvement qu'elle attrape est plus petit que l'écart payé, et la piste est un marché moins cher ou une tenue plus longue. Sur 22 cases jugées, environ 0,6 passent ce seuil par hasard.

| Idée, classe | Trades | Essais | Brut moyen | t du brut | Écart moyen | Net moyen |
|---|---:|---:|---:|---:|---:|---:|
| retour-60, devises | 84 | 39 | +0,107 % | +4,1 | 0,043 % | +0,063 % |

## Par moment de la journée

Net moyen de chaque idée selon l'heure d'entrée, heure de Paris (nuit de 22 h à 8 h, matin de 8 h à 14 h, après-midi de 14 h à 18 h, soir de 18 h à 22 h), marchés courants, avec le t entre parenthèses. Une case vide n'a pas encore 30 essais.

| Idée | Nuit | Matin | Après-midi | Soir |
|---|---:|---:|---:|---:|
| elan-15 | +0,128 % (+1,0) | -0,079 % (-2,0) |  |  |
| elan-5 | +0,045 % (+0,3) | -0,084 % (-2,4) |  |  |
| meneurs | -0,062 % (-0,0) |  |  |  |
| rattrapage | -0,169 % (-2,2) |  |  |  |
| retour-15 | -0,222 % (-1,4) | +0,005 % (-0,9) |  |  |
| retour-5 | -0,132 % (-1,3) | +0,012 % (-0,1) |  |  |

## Erreurs : ce que les trades perdants ont en commun

Un trade perd de deux façons : le cours part dans le mauvais sens, ou dans le bon mais de moins que l'écart payé à l'entrée. Chaque idée a son miroir, qui fait l'inverse au même instant : quand l'une part dans le mauvais sens, l'autre part dans le bon, et paie le même écart. Faire le contraire d'un trade perdant est donc déjà noté dans ces tableaux.

| Écart du marché | Trades | Perdants | Partis dans le mauvais sens | Bon sens, gain mangé par l'écart | Mouvement médian attrapé | Écart médian payé |
|---|---:|---:|---:|---:|---:|---:|
| 0,05 % au plus | 2106 | 1208 (57 %) | 1057 | 151 (12 % des perdants) | 0,093 % | 0,019 % |
| 0,05 à 0,5 % | 1394 | 913 (65 %) | 704 | 209 (23 % des perdants) | 0,218 % | 0,104 % |
| 0,5 à 1 % | 100 | 92 (92 %) | 55 | 37 (40 % des perdants) | 0,264 % | 0,748 % |

### Contextes où une idée gagne

Chaque idée est recoupée selon ce qui était noté à l'entrée du trade : écart achat-vente, moment de la journée, mouvement face à l'écart, mouvement face à l'habituel, sens du jour, côté des autres clients d'IG. Sur 84 cases jugées, 20 sont « à couper » et 0 gagnent nettement (net positif, t de 2,0 ou plus), ce qui arrive par hasard à environ 2,1 cases. Une case qui gagne ici est une piste de filtre, pas une règle : la colonne « Sur l'historique » dit ce que la même case donne dans le rejeu sur plusieurs mois (fast/replay.py), et c'est lui qui tranche.

Aucune case pour l'instant.

## Niveaux : comment les trades finissent

La méthode de la vidéo Kasper Trading (fast/killzone.py) : achat sous un creux des trois derniers jours percé dans une fenêtre horaire, objectif au dernier sommet, sortie par paliers (à +1 fois le risque le stop passe au prix d'entrée, à +2 fois les deux tiers sont vendus). Les idées « suivi » font le contraire au même instant. Ratio visé : distance à l'objectif divisée par la distance au stop. Ratio encaissé : gain moyen par trade, écart payé, en nombre de risques.

| Idée | Trades | Ratio visé | Ratio encaissé | Stop plein | Sorti à l'entrée | Deux tiers vendus puis entrée | Objectif | Durée ou fermeture |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| creux-ordre | 1 | 9,3 | -1,00 | 100 % | 0 % | 0 % | 0 % | 0 % |
| creux-ordre-suivi | 1 | 9,3 | +1,33 | 0 % | 0 % | 100 % | 0 % | 0 % |

## Ordres réels sur le compte démo

Le même trade, noté au prix coté puis servi sur le compte. L'écart d'exécution est la différence entre les deux.

| Classe | Ordres | Résultat noté | Résultat servi | Écart d'exécution | Total |
|---|---:|---:|---:|---:|---:|
| Matières premières | 1 | -0,653 % | -0,611 % | +0,043 % | -0,95 € |
| Crypto | 6 | -0,747 % | -0,761 % | -0,014 % | -8,33 € |
| Devises | 137 | -0,022 % | -0,021 % | +0,001 % | -25,31 € |
| Indices | 9 | -0,134 % | -0,142 % | -0,009 % | -9,45 € |

## Promotion vers le compte Règles

Une case (idée, classe d'actifs, marchés courants ou chers) passe sur le compte Règles quand elle remplit toutes les conditions fixées le 10 décembre 2026 dans fast/promotion.yaml : 300 trades, 100 essais, 15 jours de bourse, un t d'au moins 3,0, un net positif sur chaque moitié de la période et sans son meilleur jour, 30 ordres réels au résultat servi positif, et pas de verdict « à couper » dans le rejeu sur l'historique.

Aucune case ne les remplit. Les plus proches :

| Case | Net moyen | t | Conditions remplies | Ce qui manque |
|---|---:|---:|---:|---|
| retour-60, devises | +0,063 % | +2,2 | 4 sur 9 | 84 trades sur 300 ; 39 essais sur 100 ; 4 jours sur 15 ; t de +2,2 pour 3,0 demandé ; 26 ordres réels sur 30 |
| foule-15h35-contre, matières premières | +0,270 % | +2,1 | 3 sur 9 | 54 trades sur 300 ; 3 essais sur 100 ; 3 jours sur 15 ; t de +2,1 pour 3,0 demandé ; 0 ordre réel sur 30 |
| lent-retour-60, devises | +0,086 % | +1,3 | 3 sur 9 | 5 trades sur 300 ; 2 essais sur 100 ; 2 jours sur 15 ; t de +1,3 pour 3,0 demandé ; 0 ordre réel sur 30 |
| foule-9h05-contre, indices | +0,059 % | +1,0 | 3 sur 9 | 33 trades sur 300 ; 3 essais sur 100 ; 3 jours sur 15 ; t de +1,0 pour 3,0 demandé ; 0 ordre réel sur 30 |
| lent-retour-240, indices | +0,045 % | +0,5 | 3 sur 9 | 12 trades sur 300 ; 9 essais sur 100 ; 3 jours sur 15 ; t de +0,5 pour 3,0 demandé ; 0 ordre réel sur 30 |

## Par jour

| Jour | Trades | Net moyen | Gagnants |
|---|---:|---:|---:|
| 2026-12-26 | 6 | -0,303 % | 17 % |
| 2026-12-27 | 48 | -0,308 % | 23 % |
| 2026-12-28 | 876 | -0,094 % | 36 % |
| 2026-12-29 | 1016 | -0,073 % | 38 % |
| 2026-12-30 | 1050 | -0,075 % | 40 % |
| 2026-12-31 | 604 | -0,076 % | 42 % |

## Parcours : ce que les trades ont valu en route

« Jamais gagnant » : le trade n'a à aucun moment couvert son écart, l'entrée était mauvaise. « Gain rendu » : il a été gagnant puis a fini perdant, la sortie est en cause. Même au hasard une partie des trades rend son gain, et le miroir d'une idée a le rapport inverse. Le rapport entre le meilleur et le pire moment dit de quel côté penchent les entrées : 1 si elles ne disent rien. Il se lit avant frais et ne suffit pas : seul le net tranche.

| Idée | Trades | Perdants | dont jamais gagnants | dont gain rendu | Gardé par les gagnants | Meilleur moment | Pire moment | Rapport |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cassure | 105 | 61 % | 24 % | 37 % | 79 % | +0,215 % | -0,150 % | 1,44 |
| contre-dax | 9 | 56 % | 11 % | 44 % | 82 % | +0,123 % | -0,049 % | 2,52 |
| contre-euro | 18 | 50 % | 28 % | 22 % | 73 % | +0,108 % | -0,048 % | 2,26 |
| contre-or | 1 | 100 % | 100 % | 0 % | n. d. % | +0,000 % | -0,529 % | 0,00 |
| contre-us500 | 36 | 67 % | 25 % | 42 % | 68 % | +0,101 % | -0,138 % | 0,73 |
| creux-ordre | 1 | 100 % | 0 % | 100 % | n. d. % | +0,106 % | -0,375 % | 0,28 |
| creux-ordre-suivi | 1 | 0 % | 0 % | 0 % | 54 % | +0,796 % | -0,106 % | 7,52 |
| ecart-retour | 1 | 100 % | 100 % | 0 % | n. d. % | +0,000 % | -6,803 % | 0,00 |
| ecart-suivi | 1 | 0 % | 0 % | 0 % | 81 % | +6,803 % | -0,000 % | n. d. |
| elan-15 | 301 | 61 % | 27 % | 34 % | 80 % | +0,228 % | -0,167 % | 1,36 |
| elan-5 | 467 | 66 % | 33 % | 33 % | 72 % | +0,161 % | -0,139 % | 1,16 |
| elan-60 | 138 | 74 % | 33 % | 41 % | 81 % | +0,291 % | -0,219 % | 1,33 |
| europe-9h05-achat | 16 | 62 % | 38 % | 25 % | 62 % | +0,052 % | -0,148 % | 0,35 |
| europe-9h05-vente | 16 | 38 % | 6 % | 31 % | 73 % | +0,148 % | -0,052 % | 2,86 |
| fausse-cassure | 105 | 55 % | 14 % | 41 % | 74 % | +0,150 % | -0,215 % | 0,70 |
| foule-15h35-avec | 119 | 72 % | 32 % | 40 % | 78 % | +0,288 % | -0,557 % | 0,52 |
| foule-15h35-contre | 119 | 48 % | 24 % | 24 % | 79 % | +0,557 % | -0,288 % | 1,93 |
| foule-9h05-avec | 102 | 72 % | 25 % | 46 % | 66 % | +0,382 % | -0,313 % | 1,22 |
| foule-9h05-contre | 102 | 59 % | 39 % | 20 % | 76 % | +0,313 % | -0,382 % | 0,82 |
| lent-elan-240 | 32 | 59 % | 12 % | 47 % | 65 % | +0,260 % | -0,418 % | 0,62 |
| lent-elan-60 | 15 | 73 % | 0 % | 73 % | 77 % | +1,259 % | -0,217 % | 5,79 |
| lent-retour-240 | 32 | 47 % | 9 % | 38 % | 64 % | +0,418 % | -0,260 % | 1,61 |
| lent-retour-60 | 15 | 27 % | 20 % | 7 % | 67 % | +0,217 % | -1,259 % | 0,17 |
| meneurs | 394 | 68 % | 39 % | 29 % | 74 % | +0,315 % | -0,298 % | 1,06 |
| rare-elan-15 | 33 | 64 % | 12 % | 52 % | 82 % | +0,731 % | -0,214 % | 3,42 |
| rare-retour-15 | 33 | 48 % | 12 % | 36 % | 64 % | +0,214 % | -0,731 % | 0,29 |
| rattrapage | 394 | 69 % | 41 % | 28 % | 70 % | +0,298 % | -0,315 % | 0,95 |
| retour-15 | 301 | 57 % | 23 % | 34 % | 79 % | +0,167 % | -0,228 % | 0,73 |
| retour-5 | 467 | 53 % | 22 % | 31 % | 80 % | +0,139 % | -0,161 % | 0,86 |
| retour-60 | 138 | 45 % | 13 % | 32 % | 73 % | +0,219 % | -0,291 % | 0,75 |
| sillage-dax | 9 | 78 % | 22 % | 56 % | 93 % | +0,049 % | -0,123 % | 0,40 |
| sillage-euro | 18 | 72 % | 56 % | 17 % | 82 % | +0,048 % | -0,108 % | 0,44 |
| sillage-or | 1 | 0 % | 0 % | 0 % | 36 % | +0,529 % | -0,000 % | n. d. |
| sillage-us500 | 36 | 56 % | 17 % | 39 % | 75 % | +0,138 % | -0,101 % | 1,37 |
| us-15h35-achat | 12 | 58 % | 8 % | 50 % | 58 % | +0,137 % | -0,296 % | 0,46 |
| us-15h35-vente | 12 | 42 % | 0 % | 42 % | 85 % | +0,296 % | -0,137 % | 2,17 |
| toutes les idées | 3600 | 61 % | 28 % | 33 % | 76 % | +0,246 % | -0,246 % | 1,00 |

## Adaptation : ce qu'apprendre des trades passés aurait donné

Chaque jour est joué avec ce qu'on savait le matin même, d'après les seuls trades déjà clos. « Leçons » prévoit le gain de chaque trade d'après son idée, sa classe et son contexte, et ne garde que ceux dont le gain prévu dépasse l'écart. Chaque idée ayant son miroir, choisir au hasard donne un brut nul : un brut nettement positif veut dire que les leçons devinent le sens, un net qui remonte avec un brut nul qu'elles évitent seulement les marchés chers. Le t compte un essai par jour.

| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tout prendre | 3594 | -0,082 % | -2,7 | +0,000 % | +0,8 | 0,081 % | 39 % | -0,105 % | -0,074 % |
| Sauter les cases « à couper » | 3113 | -0,081 % | -2,6 | +0,003 % | +1,0 | 0,083 % | 39 % | -0,105 % | -0,070 % |
| Seulement les cases « à confirmer » | 27 | +0,108 % | n. d. | +0,138 % | n. d. | 0,031 % | 67 % | n. d. % | +0,108 % |
| Leçons : gain prévu au-dessus de l'écart | 139 | +0,008 % | +0,7 | +0,021 % | +1,1 | 0,012 % | 55 % | +0,012 % | +0,008 % |

Les mêmes trades rangés du pire au meilleur gain net prévu, en cinq parts égales. Si la prévision sait classer, le net réel monte de haut en bas.

| Net prévu | Net réel | Brut prévu | Brut réel | Écart moyen | Trades |
|---:|---:|---:|---:|---:|---:|
| -0,261 % | -0,210 % | -0,006 % | +0,043 % | 0,255 % | 719 |
| -0,082 % | -0,075 % | -0,001 % | +0,008 % | 0,081 % | 719 |
| -0,039 % | -0,031 % | -0,002 % | +0,007 % | 0,037 % | 718 |
| -0,020 % | -0,044 % | -0,000 % | -0,024 % | 0,020 % | 719 |
| -0,005 % | -0,049 % | +0,009 % | -0,034 % | 0,014 % | 719 |
