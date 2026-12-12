# La façon d'acheter de la vidéo @luxalgo, mise en règle et mesurée

Vidéo envoyée par Ben le 12 décembre 2026 : sur l'or en bougies d'une minute, l'assistant trace des niveaux puis un achat. Ce fichier est écrit par `python -m fast.fvg`. Aucun ordre n'est passé.

## La règle

1. Les niveaux. Un creux est le plus bas de 7 bougies, un sommet le plus haut de 7 bougies. Les stops des autres traders sont juste derrière : sous les creux, au-dessus des sommets.
2. Le balayage. Le cours passe sous un creux encore intact, puis revient au-dessus (les stops sont pris).
3. L'impulsion. Il repart assez fort pour laisser un trou entre le haut de la première bougie et le bas de la troisième.
4. L'entrée. Un ordre d'achat attend au bord haut du trou : on achète le retour du cours, pas sa hausse.
5. Le stop est sous le plus bas du mouvement, l'objectif juste sous le prochain sommet intact au-dessus.

La vente est le miroir. Trois versions sont comparées : la méthode complète, la même avec un objectif fixe à 2 fois le risque, et le trou seul sans balayage (pour voir ce que le balayage apporte).

Réglages, fixés avant tout résultat d'après la vidéo et jamais retouchés : le balayage date de 15 bougies au plus, l'ordre reste 15 bougies, la position est fermée après 60 bougies ou avant une coupure de plus de deux heures, un niveau compte 240 bougies, le trou vaut au moins 1 fois l'écart achat-vente, le risque au moins 3 fois, le sommet visé est à 1,5 fois le risque au moins. Une position à la fois par marché.

Prix : achat au prix vendeur, vente au prix acheteur, donc l'écart est payé. Stop et objectif dans la même bougie : le stop passe d'abord. La prime du stop garanti de Capital.com n'est pas comptée.

Lecture : le t compte pour un seul essai les trades ouverts dans le même quart d'heure. À 2 ou plus une ligne est « à confirmer », et elle ne « tient » que si ses deux périodes sont positives. Avec autant de lignes, une sur vingt environ passe la barre par hasard. « Gain en risques » : gain moyen divisé par la distance au stop.

## Bougies de 30 minutes, depuis 2024

25 marchés du dépôt (jour et nuit pour l'or, l'argent, le pétrole, le gaz, trois devises, bitcoin et ether ; séance du marché pour les indices et les actions), du 02/01/2024 au 10/12/2026 : 40329 trades. Périodes : 2024-2025 puis 2026.

| Idee | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trou seul, objectif 2 fois le risque | 17117 | 11230 | +0,015 % | +0,078 % | 0,062 % | 45 % | -0,01 | +0,9 | +0,020 % | +0,005 % | rien de net |
| balayage, trou, objectif 2 fois le risque | 12583 | 9246 | -0,002 % | +0,058 % | 0,060 % | 43 % | -0,01 | +0,2 | +0,007 % | -0,022 % | rien de net |
| balayage, trou, objectif au sommet | 10629 | 8168 | -0,011 % | +0,047 % | 0,058 % | 40 % | -0,02 | -1,1 | -0,002 % | -0,030 % | rien de net |

Par classe d'actifs :

| Idee | Classe | Trades | Essais | Net moyen | Avant frais | Écart payé | Gagnants | Gain en risques | t | 2024-2025 | 2026 | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| balayage, trou, objectif 2 fois le risque | Indices | 3124 | 2379 | +0,033 % | +0,046 % | 0,013 % | 50 % | +0,02 | +3,3 | +0,031 % | +0,037 % | tient sur les deux périodes |
| trou seul, objectif 2 fois le risque | Indices | 5040 | 3476 | +0,032 % | +0,046 % | 0,013 % | 51 % | +0,02 | +3,0 | +0,030 % | +0,038 % | tient sur les deux périodes |
| balayage, trou, objectif au sommet | Indices | 2436 | 1910 | +0,021 % | +0,034 % | 0,013 % | 48 % | +0,00 | +1,9 | +0,029 % | +0,004 % | rien de net |
| trou seul, objectif 2 fois le risque | Actions | 3684 | 2641 | +0,008 % | +0,145 % | 0,137 % | 48 % | -0,02 | +0,7 | +0,055 % | -0,094 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Devises | 2460 | 2260 | +0,003 % | +0,012 % | 0,009 % | 39 % | -0,01 | +0,5 | +0,009 % | -0,012 % | rien de net |
| trou seul, objectif 2 fois le risque | Devises | 2737 | 2480 | +0,002 % | +0,011 % | 0,009 % | 40 % | -0,03 | +0,4 | +0,005 % | -0,004 % | rien de net |
| trou seul, objectif 2 fois le risque | Crypto | 2254 | 2090 | +0,036 % | +0,134 % | 0,097 % | 40 % | -0,00 | +0,3 | -0,012 % | +0,132 % | rien de net |
| balayage, trou, objectif au sommet | Devises | 2226 | 2054 | +0,000 % | +0,009 % | 0,009 % | 35 % | -0,03 | +0,1 | +0,004 % | -0,009 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Matières premières | 2950 | 2745 | +0,002 % | +0,075 % | 0,073 % | 39 % | -0,02 | -0,2 | -0,001 % | +0,006 % | rien de net |
| trou seul, objectif 2 fois le risque | Matières premières | 3402 | 3163 | -0,005 % | +0,069 % | 0,074 % | 40 % | -0,03 | -0,3 | +0,001 % | -0,019 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Crypto | 1958 | 1826 | -0,032 % | +0,062 % | 0,094 % | 38 % | -0,03 | -0,4 | -0,026 % | -0,042 % | rien de net |
| balayage, trou, objectif au sommet | Crypto | 1767 | 1635 | -0,037 % | +0,053 % | 0,091 % | 36 % | -0,04 | -0,6 | -0,064 % | +0,016 % | rien de net |
| balayage, trou, objectif au sommet | Actions | 1655 | 1362 | -0,020 % | +0,119 % | 0,139 % | 46 % | -0,03 | -0,7 | +0,020 % | -0,105 % | rien de net |
| balayage, trou, objectif 2 fois le risque | Actions | 2091 | 1671 | -0,037 % | +0,103 % | 0,139 % | 46 % | -0,03 | -1,0 | +0,013 % | -0,145 % | rien de net |
| balayage, trou, objectif au sommet | Matières premières | 2545 | 2429 | -0,027 % | +0,043 % | 0,071 % | 36 % | -0,03 | -1,2 | -0,009 % | -0,063 % | rien de net |
