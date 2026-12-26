# Techniques de traders trouvées en ligne, mises en règles et mesurées

Des techniques décrites par des traders, des auteurs et des comptes suivis sur les réseaux, cherchées sur Internet le 15 décembre 2026, chacune codée avec les réglages de sa source puis jouée sur nos cours Capital.com. Ce fichier est écrit par `python -m fast.traders`. Aucun ordre n'est passé.

## Comment lire

Tout est compté comme en direct : écart achat-vente payé à l'entrée et à la sortie, nuits financées, une position à la fois par marché. Quand une bougie touche à la fois le stop et l'objectif, le stop passe, sauf si elle ouvre déjà au-delà de l'objectif. Un ordre servi en cours de bougie ne prend pas son objectif dans cette bougie ; si elle l'a déjà touché, il n'est ensuite jamais payé mieux que cet objectif. Quand un achat et une vente à égale distance de l'ouverture sont touchés dans la même bougie, l'ordre réel est inconnu : une bougie sur deux pour chaque sens. Une position encore ouverte à la fin des cours est comptée au dernier cours. « Brut » : résultat moyen d'un trade sans aucuns frais. « Net » : après frais. « Par an » : somme des nets rapportée à la durée des cours, par marché, sans levier. Sur les bougies journalières, l'écart compté est celui que le courtier cote aujourd'hui à minuit UTC, appliqué à toute la période : les premières années en sont flattées, surtout en crypto, où l'écart coté valait quatre à treize fois celui d'aujourd'hui entre 2018 et 2023.

Ce qui n'est pas un vrai cours est écarté des bougies journalières : la bougie isolée qui s'écarte de plus de 60 % de ses voisines (Nvidia cotée dix fois moins cher le 10 juin 2024), la crypto d'avant 2018 (bougies qui ne se suivent pas), ce qui précède un trou de plus de trente jours, et, pour les trois actions divisées depuis (Nvidia, Shopify, Super Micro), les années où le cours ramené à celui d'aujourd'hui est si bas qu'un centime y pèse plus de 0,3 %. Restent des bougies de 2017 dont le prix vendeur est faux (écart coté négatif) : leur cours milieu peut être décalé de moitié de cet écart.

Les bougies journalières du courtier ne sont pas les mêmes sur toute la période : jusqu'à fin 2018 pour la plupart des marchés (fin 2023 pour l'Allemagne 40) ce sont des bougies de séance, ensuite elles vont de minuit à minuit UTC et leur clôture tombe en soirée à New York. Une règle « à la clôture » ne mesure donc pas tout à fait la même chose avant et après ; les bougies du jour refaites sur la séance (trois ans) servent de recoupement.

Une ligne est retenue si elle gagne sur la période de sélection avec un t d'au moins 3 (30 jours de trades au moins), puis confirmée si elle gagne encore sur la période de contrôle, que la sélection n'a pas vue, avec un t d'au moins 2 (15 jours au moins). La barre est demandée deux fois : pour le gain net, et pour ce qui dépasse l'acheteur sans règle, c'est-à-dire quelqu'un qui aurait tenu le même marché pendant les mêmes bougies, dans la même situation (au-dessus ou sous sa moyenne 200 jours, calme ou agité), sans autre raison. Cet acheteur paierait les mêmes frais : le surplus se compte donc avant frais des deux côtés, le gain net étant déjà jugé par la première barre. « t hors marché » : le t de ce surplus sur toute la période. Une position ouverte avant la fin de la sélection et fermée après est comptée à la dernière clôture de la sélection, pour que la sélection ne lise aucun cours du contrôle. Sans cette seconde barre, acheter n'importe quand un marché qui monte passe pour une technique : rejoué sur des marchés fabriqués qui montent autant que les vrais mais sans aucune régularité, le catalogue entier donnait autant de lignes « confirmées » que les vrais cours. « Gagne avec le marché, pas mieux que lui » : la ligne passe la première barre, pas la seconde. « Gagne aussi au contrôle, trop court pour compter » : le contrôle va dans le même sens mais sur trop peu de semaines pour valoir confirmation.

Le hasard est mesuré, pas supposé. Le catalogue des 54 premières techniques a été rejoué le 16 décembre 2026 sur des marchés fabriqués : les vraies bougies, dont l'ordre des jours est tiré au sort, le même tirage pour tous les marchés. La hausse de chaque marché et ses liens avec les autres restent ; il n'y a plus rien à trouver d'un jour au suivant. Cette double barre y laisse encore passer 3 à 7 lignes par source et par passe, et au moins une ligne « confirmée » dans une passe sur quatre à dix. Quatre de ces fausses lignes sur dix viennent des règles qui prennent vite leurs gains et gardent ou rechargent leurs pertes (sortie à la première ouverture gagnante, achats en plusieurs fois) : beaucoup de petits gains, de rares grosses pertes, et un t qui s'emballe tant que la grosse perte n'est pas tombée. Chaque ligne qui passe la double barre est donc rejouée sur 400 marchés fabriqués. Elle n'est retenue que si 0,5 % au plus de ces marchés font au moins aussi bien qu'elle à la sélection, et confirmée que si 5 % au plus font aussi bien au contrôle. « À la portée du hasard » : la ligne passe la double barre, pas cette épreuve. Sur les bougies de séance et de moins d'un jour les marchés fabriqués ne sont pas faits : la double barre y juge seule. Plusieurs lignes retenues qui disent la même chose sur les mêmes marchés ne valent pas plusieurs preuves ; les lignes identiques sous deux noms ne sont comptées qu'une fois.

Cette épreuve juge chaque ligne à part : elle ne corrige pas le nombre de lignes essayées, plusieurs milliers par source. Le banc entier, épreuve comprise, a été rejoué le 16 décembre 2026 sur 20 jeux de marchés fabriqués (54 techniques, 100 marchés fabriqués par ligne) : il y retient encore 3 à 5 lignes par source et par passe en moyenne, souvent en grappes sur un même marché ou une même famille (jusqu'à 18 dans une passe), et confirme au moins une ligne dans 4 passes sur 20. Une fois quinze lignes retenues, le hasard en confirme au moins une une fois sur trois. Une ligne retenue ou confirmée est donc une piste à recouper (autres marchés, autre période), pas une preuve. Avec 400 marchés fabriqués, le seuil de 0,5 % se joue à un ou deux marchés près : une ligne proche du seuil peut basculer d'un tirage à l'autre.

Ce que le banc peut voir. Un avantage planté exprès dans des marchés fabriqués (mesure du 16 décembre 2026, double barre seule) est confirmé une fois sur deux à partir de +0,3 % par trade pour un trade d'un jour, sur 25 marchés et douze ans comme sur quatre marchés calmes, et neuf fois sur dix à +0,45 %. Mesuré avant le durcissement de la barre et pas refait depuis : +1,5 % sur deux cryptos, +0,8 % pour une règle tenue quelques jours. Une règle qui achète en plusieurs fois est confirmée une fois sur deux dès +0,15 à +0,18 % par part. « Aucune ligne ne passe » veut donc dire « pas de gros avantage », pas « aucun avantage ».

Pourquoi une ligne perd : « perd même sans frais » (l'idée ne donne rien), « perd, mangée par les frais » (elle gagne avant l'écart achat-vente et les nuits, plus après), « ne tient pas » (elle gagne sur une période et perd sur l'autre). « Perd, stop compté dans la bougie d'entrée » : au moins un trade sur dix est entré puis stoppé dans la même bougie, où le banc suppose le pire ; sur un marché sans rien à gagner cette prudence fabrique déjà une perte, la règle n'est donc pas jugée à cette unité de temps.

La « ligne principale » d'une technique réunit les marchés pour lesquels sa source la donne, avec les réglages de la source. Les autres lignes (autres marchés, autres réglages cités par la source) sont des essais de plus : sur plusieurs milliers de lignes, quelques-unes passent la barre par hasard ; le nombre de lignes jugées est donné en tête de chaque source.

Les adaptations : chaque règle est aussi mesurée dans un seul contexte à la fois, connu avant le trade (marché au-dessus ou au-dessous de sa moyenne 200 jours la veille, marché calme ou agité par rapport à son habitude, achats seuls, ventes seules). Le contexte est choisi sur la période de sélection et jugé sur le contrôle, comme le reste.

## Bougies journalières du courtier (douze ans)

25 marchés. Sélection du 11/12/2014 au 01/01/2023, contrôle du 01/01/2023 au 06/12/2026. 57 techniques, 2909 lignes mesurées, 2026 avec assez de jours pour être jugées. Double barre passée : 8. Retenues une fois le hasard mesuré : 5. Confirmées : 2.

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(2) sur les cryptos, filtré par le bitcoin, les trois plus fortes sur 7 jours | 52 | +0,884 % | 0,025 % | +1,226 % | +3,0 | +0,331 % | +1,5 | +3,3 % | +1,1 % | +2,4 | trop peu de trades |
| Neuf canaux de clôtures sur les cryptos, stop suiveur au milieu du canal | 1196 | +0,296 % | 0,003 % | +0,398 % | +2,5 | +0,076 % | +1,5 | +24,2 % | +5,7 % | +1,7 | positive, sous la barre |
| Bitcoin et ether achetés sur un RSI(8) fort, seuils selon le régime du bitcoin | 109 | +4,345 % | 0,076 % | +4,797 % | +2,3 | +2,129 % | +1,1 | +28,3 % | +13,5 % | +2,4 | positive, sous la barre |
| Bitcoin acheté le 25, vendu à l'ouverture du 3 | 107 | +1,740 % | 0,068 % | +2,541 % | +2,0 | -0,624 % | -0,8 | +30,5 % | -7,5 % | +1,1 | ne tient pas |
| Repli d'Alvarez : ordre limité sous la clôture, vente après la première clôture en hausse | 204 | +1,449 % | 0,269 % | +0,972 % | +1,9 | +1,205 % | +2,1 | +2,3 % | +4,4 % | +2,5 | positive, sous la barre |
| Bougies japonaises avec filtre de tendance | 176 | +1,731 % | 0,286 % | +2,616 % | +1,8 | -0,142 % | -0,1 | +2,9 % | -0,4 % | -0,5 | ne tient pas |
| NR7 de Bulkowski : sortie de la figure de 7 jours | 332 | +1,919 % | 0,258 % | +3,173 % | +1,8 | -1,466 % | -0,7 | +10,8 % | -7,0 % | +0,6 | ne tient pas |
| Veille de jour férié | 476 | +0,179 % | 0,009 % | +0,163 % | +1,7 | +0,097 % | +1,1 | +1,6 % | +0,9 % | +1,9 | positive, sous la barre |
| Bitcoin au plus haut de 10 jours | 309 | +0,725 % | 0,068 % | +0,722 % | +1,7 | +0,329 % | +1,0 | +23,5 % | +12,2 % | +1,8 | positive, sous la barre |
| Fin de mois réservée aux replis : à partir du 25, deux clôtures en baisse | 166 | +0,464 % | 0,007 % | +0,431 % | +1,6 | +0,151 % | +0,4 | +3,1 % | +1,0 % | +1,2 | positive, sous la barre |
| Mardi de rebond | 1300 | +0,107 % | 0,014 % | +0,116 % | +1,6 | -0,037 % | -0,4 | +2,6 % | -0,7 % | +1,1 | ne tient pas |
| Repli filtré par un VIX au-dessus de 20 (RSI(7) qui passe sous 30) | 25 | +1,635 % | 0,008 % | +1,093 % | +1,5 | +1,908 % | +2,7 | +1,8 % | +5,8 % | +2,6 | trop peu de trades |
| Ichimoku : sortie du nuage confirmée par les trois signaux | 260 | +4,912 % | 0,035 % | +5,051 % | +1,4 | +1,424 % | +0,7 | +31,9 % | +7,5 % | +1,4 | positive, sous la barre |
| Dollar vendu le jour de la Fed | 285 | +0,111 % | 0,008 % | +0,098 % | +1,4 | +0,086 % | +0,8 | +0,8 % | +0,7 % | +2,0 | positive, sous la barre |
| Veille de BCE sur les indices européens | 190 | +0,156 % | 0,041 % | +0,217 % | +1,2 | -0,163 % | -0,9 | +1,7 % | -1,3 % | +0,9 | ne tient pas |
| Veille d'annonce de la Fed | 754 | +0,150 % | 0,020 % | +0,158 % | +1,2 | +0,002 % | +0,0 | +1,3 % | +0,0 % | +1,1 | positive, sous la barre |
| ConnorsRSI avec achat à cours limité sous la clôture | 175 | +1,322 % | 0,272 % | +0,834 % | +1,0 | +1,020 % | +1,2 | +2,0 % | +2,9 % | +0,6 | positive, sous la barre |
| Or ou bitcoin : celui qui a le plus monté en 8 semaines | 52 | +13,497 % | 0,043 % | +12,398 % | +1,0 | +9,666 % | +2,0 | +38,8 % | +24,6 % | +1,3 | trop peu de trades |
| Veille de jour férié, version pétrole | 100 | +0,675 % | 0,047 % | +0,566 % | +1,0 | +0,528 % | +0,8 | +4,6 % | +4,6 % | +1,1 | positive, sous la barre |
| Ventes de Connors sous la moyenne 200 jours : quatre hausses de suite, TPS vendeur | 14 | +0,461 % | 0,008 % | +0,551 % | +1,0 | -0,278 % | n. d. | +0,8 % | -0,1 % | +1,8 | trop peu de trades |
| Or du jeudi soir au vendredi soir | 621 | +0,075 % | 0,011 % | +0,043 % | +1,0 | +0,056 % | +0,6 | +2,2 % | +2,9 % | +0,7 | positive, sous la barre |
| Cassure de volatilité de Larry Williams | 12334 | +0,038 % | 0,020 % | +0,022 % | +0,9 | -0,062 % | -1,8 | +2,8 % | -8,0 % | +2,0 | ne tient pas |
| Écart du week-end à contre-pied (devises et or) | 976 | +0,081 % | 0,008 % | +0,045 % | +0,7 | -0,014 % | -0,2 | +1,2 % | -0,4 % | +1,6 | ne tient pas |
| NR7 acheté à la clôture | 370 | +0,154 % | 0,008 % | +0,064 % | +0,7 | -0,005 % | -0,0 | +2,1 % | -0,1 % | -0,1 | ne tient pas |
| Bitcoin acheté en élan : RSI(5) au-dessus de 50, ou cassure de la bande haute de Bollinger | 316 | +0,945 % | 0,068 % | +0,503 % | +0,6 | +0,607 % | +1,0 | +17,9 % | +21,3 % | +0,6 | positive, sous la barre |
| Élan de deux semaines entre cryptos : acheter les plus fortes, vendre les plus faibles | 168 | +0,745 % | 0,051 % | +0,863 % | +0,6 | -0,378 % | -0,7 | +8,3 % | -3,5 % | +0,3 | ne tient pas |
| %b de Bollinger de Connors : trois jours sous 0,2 au-dessus de la moyenne 200 jours | 619 | +0,312 % | 0,019 % | +0,123 % | +0,5 | +0,214 % | +1,5 | +0,7 % | +1,9 % | +1,0 | positive, sous la barre |
| Bitcoin acheté le lundi : de minuit à minuit UTC | 466 | +0,311 % | 0,068 % | +0,136 % | +0,5 | +0,240 % | +1,2 | +7,1 % | +12,5 % | +1,2 | positive, sous la barre |
| TTM Squeeze de John Carter | 1152 | +0,349 % | 0,085 % | +0,139 % | +0,5 | +0,034 % | +0,1 | +0,7 % | +0,2 % | +0,8 | positive, sous la barre |
| Multiple Days Down de Connors : quatre clôtures en baisse sur cinq, sous la moyenne 5 jours | 1023 | +0,134 % | 0,020 % | +0,062 % | +0,5 | -0,018 % | -0,1 | +0,6 % | -0,2 % | +1,3 | ne tient pas |
| Mardi de rebond, version actions | 487 | +0,736 % | 0,266 % | +0,160 % | +0,4 | +0,586 % | +1,3 | +0,6 % | +5,0 % | +0,5 | positive, sous la barre |
| RSI(5) 30/70 d'Arthur Hill : attendre le rebond, régime lu sur l'US500 | 167 | +0,775 % | 0,011 % | +0,222 % | +0,4 | +0,428 % | +0,7 | +0,9 % | +2,4 % | -0,4 | positive, sous la barre |
| Variantes RSI de Connors | 674 | +0,244 % | 0,019 % | +0,067 % | +0,4 | +0,130 % | +0,9 | +0,4 % | +1,2 % | +0,7 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours | 1363 | +0,078 % | 0,016 % | +0,011 % | +0,2 | +0,078 % | +1,5 | +0,3 % | +2,9 % | +1,3 | positive, sous la barre |
| Jour extérieur de Larry Williams | 309 | +0,106 % | 0,020 % | +0,023 % | +0,2 | +0,137 % | +1,1 | +0,1 % | +0,5 % | +0,9 | positive, sous la barre |
| RSI(2) de Connors | 693 | +0,270 % | 0,019 % | +0,040 % | +0,2 | +0,251 % | +1,6 | +0,2 % | +2,5 % | +1,0 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie | 4467 | +0,085 % | 0,020 % | +0,009 % | +0,2 | +0,082 % | +1,7 | +0,4 % | +3,9 % | +1,3 | positive, sous la barre |
| Semaines paires du cycle de la Fed | 590 | +0,304 % | 0,007 % | +0,028 % | +0,2 | +0,397 % | +1,7 | +0,7 % | +9,7 % | +0,2 | positive, sous la barre |
| Jours d'annonce macro américaine (emploi, ISM, PIB, inflation) | 499 | +0,042 % | 0,008 % | -0,001 % | -0,0 | +0,022 % | +0,3 | -0,0 % | +0,9 % | -0,2 | ne tient pas |
| Retournement de fin de mois (« Dash for cash ») | 576 | +0,034 % | 0,009 % | -0,006 % | -0,0 | -0,060 % | -0,4 | -0,1 % | -0,7 % | +0,4 | perd, mangée par les frais |
| Bitcoin : trois baisses de suite et -10 % en trois jours, tenu 90 jours | 22 | +4,788 % | 0,069 % | -3,129 % | -0,2 | +2,884 % | +0,4 | -8,1 % | +6,6 % | -0,6 | trop peu de trades |
| CVR3 de Connors, sur les clôtures du VIX : acheter quand il clôture 10 % au-dessus de sa moyenne 10 jours | 365 | +0,043 % | 0,008 % | -0,039 % | -0,2 | -0,013 % | -0,1 | -1,2 % | -0,4 % | +0,3 | perd, mangée par les frais |
| VIX Fix de Larry Williams : un VIX refait à partir des cours | 588 | +3,200 % | 0,096 % | -0,414 % | -0,3 | +3,631 % | +1,8 | -4,1 % | +9,3 % | -1,0 | ne tient pas |
| Supertrend (ATR 10, multiplicateur 3) : toujours en position, retournée à chaque signal | 79 | +0,623 % | 0,011 % | -0,166 % | -0,3 | +0,014 % | +0,0 | -1,1 % | +0,1 % | +0,4 | ne tient pas |
| Cassure d'une action meneuse après une consolidation serrée (Qullamaggie) | 63 | +0,151 % | 0,199 % | -0,406 % | -0,3 | +0,168 % | +0,2 | +0,2 % | +0,2 % | -0,7 | trop peu de trades |
| Bitcoin : quatre baisses de suite entre ses moyennes 50 et 100 jours, tenu 7 jours | 9 | +1,041 % | 0,068 % | -0,744 % | -0,4 | +1,181 % | +0,2 | -0,4 % | +1,8 % | -0,1 | trop peu de trades |
| Double 7 de Connors | 859 | +0,290 % | 0,020 % | -0,162 % | -0,4 | +0,245 % | +1,3 | -1,2 % | +2,9 % | -0,1 | ne tient pas |
| VIX Stretches de Connors : acheter quand le VIX reste 5 % au-dessus de sa moyenne 10 jours | 109 | +0,222 % | 0,008 % | -0,178 % | -0,4 | +0,594 % | +3,1 | -1,5 % | +6,5 % | +0,3 | ne tient pas |
| Tournant du mois | 1152 | +0,091 % | 0,020 % | -0,147 % | -0,7 | +0,114 % | +0,4 | -1,8 % | +1,4 % | -0,4 | ne tient pas |
| Semaine d'expiration des options | 432 | -0,016 % | 0,006 % | -0,230 % | -0,8 | -0,063 % | -0,2 | -2,8 % | -0,8 % | -1,3 | perd même sans frais |
| Smash Day de Larry Williams | 1281 | +0,077 % | 0,034 % | -0,442 % | -1,4 | -0,686 % | -1,6 | -3,1 % | -5,0 % | +1,7 | perd, mangée par les frais |
| IBS entre indices : acheter le plus faible, vendre le plus fort | 12172 | +0,030 % | 0,020 % | -0,009 % | -1,4 | -0,006 % | -0,7 | -1,2 % | -0,8 % | +5,7 | perd, mangée par les frais |
| Turtle Soup Plus One | 1479 | -0,126 % | 0,087 % | -0,308 % | -1,8 | -0,205 % | -0,7 | -2,2 % | -1,2 % | -0,4 | perd même sans frais |
| NR7 et « stretch » de Crabel | 3686 | -0,053 % | 0,034 % | -0,140 % | -1,9 | -0,242 % | -2,3 | -2,9 % | -4,9 % | -0,9 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Yen vendu le jour de la Banque du Japon | 100 | -0,054 % | 0,008 % | -0,248 % | -2,1 | +0,325 % | +1,6 | -2,1 % | +2,6 % | -0,7 | ne tient pas |
| Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 | 801 | -0,447 % | 0,034 % | -0,529 % | -2,4 | -0,672 % | -2,6 | -2,3 % | -3,2 % | -2,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Cassure d'un jour intérieur | 7627 | -0,059 % | 0,084 % | -0,184 % | -3,2 | -0,168 % | -2,4 | -6,3 % | -5,0 % | -1,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |

### Les lignes qui passent la double barre sur la sélection, et ce qu'elles ont fait ensuite

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| VIX Stretches de Connors : acheter quand le VIX reste 5 % au-dessus de sa moyenne 10 jours, hypothèse maison : IBS « B » filtré par le VIX, US100 | 75 | +1,285 % | 0,006 % | +0,989 % | +3,3 | +1,729 % | +4,4 | +6,6 % | +9,2 % | +4,7 | confirmée |
| VIX Stretches de Connors : acheter quand le VIX reste 5 % au-dessus de sa moyenne 10 jours, hypothèse maison : IBS « B » filtré par le VIX, tous les marchés | 289 | +0,878 % | 0,009 % | +0,580 % | +3,3 | +1,324 % | +4,4 | +3,8 % | +6,7 % | +4,6 | confirmée |
| %b de Bollinger de Connors : trois jours sous 0,2 au-dessus de la moyenne 200 jours, Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), SHOP | 100 | +1,107 % | 0,666 % | +2,258 % | +3,8 | -1,928 % | -1,4 | +19,0 % | -22,6 % | +1,4 | pas confirmée |
| Smash Day de Larry Williams, plus bas de 8 jours, sortie à la première ouverture gagnante, EURUSD | 129 | +0,210 % | 0,006 % | +0,245 % | +3,7 | -0,026 % | -0,2 | +2,5 % | -0,3 % | +3,6 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, US100 | 368 | +0,572 % | 0,006 % | +0,506 % | +3,5 | +0,413 % | +2,8 | +15,7 % | +12,4 % | +3,5 | pas confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, SHOP | 191 | +0,309 % | 0,132 % | +0,525 % | +4,4 | -0,398 % | -1,3 | +9,2 % | -8,0 % | +1,1 | à la portée du hasard : 1,0 % des marchés fabriqués font aussi bien |
| Variantes RSI de Connors, TPS, perte arrêtée à 15 % de la mise (garde-fou maison), SHOP | 196 | +0,231 % | 0,131 % | +0,525 % | +4,4 | -0,540 % | -1,3 | +9,2 % | -11,5 % | +0,6 | à la portée du hasard : 1,0 % des marchés fabriqués font aussi bien |
| Variantes RSI de Connors, TPS, quinze jours au plus (garde-fou maison), SHOP | 194 | +0,314 % | 0,132 % | +0,488 % | +3,5 | -0,310 % | -1,0 | +8,5 % | -6,5 % | +1,2 | à la portée du hasard : 2,5 % des marchés fabriqués font aussi bien |

### Gagnent sur les deux périodes, mais pas mieux qu'un acheteur sans règle (les quinze premières)

7 lignes passent la barre sur leur gain net mais pas sur ce qui dépasse la hausse du marché : elles gagnent parce que le marché a monté, et gagneraient moins que lui s'il s'arrêtait.

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, TPS, achat en quatre fois, AMD | 228 | +0,752 % | 0,018 % | +0,790 % | +3,8 | +0,560 % | +2,9 | +14,2 % | +11,8 % | +3,2 | gagne avec le marché, pas mieux que lui |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés | 4174 | +0,199 % | 0,018 % | +0,147 % | +3,5 | +0,156 % | +3,2 | +1,9 % | +3,2 % | +2,7 | gagne avec le marché, pas mieux que lui |
| Variantes RSI de Connors, TPS, perte arrêtée à 15 % de la mise (garde-fou maison), AMD | 228 | +0,736 % | 0,018 % | +0,767 % | +3,4 | +0,560 % | +2,9 | +13,8 % | +11,8 % | +3,1 | gagne avec le marché, pas mieux que lui |
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto | 339 | +0,538 % | 0,014 % | +0,539 % | +3,4 | +0,425 % | +4,8 | +7,6 % | +10,7 % | +4,2 | gagne avec le marché, pas mieux que lui |
| Variantes RSI de Connors, TPS, quinze jours au plus (garde-fou maison), crypto | 341 | +0,539 % | 0,014 % | +0,539 % | +3,4 | +0,430 % | +5,0 | +7,6 % | +10,9 % | +4,4 | gagne avec le marché, pas mieux que lui |
| Variantes RSI de Connors, TPS, perte arrêtée à 15 % de la mise (garde-fou maison), tous les marchés | 4195 | +0,180 % | 0,018 % | +0,141 % | +3,3 | +0,126 % | +2,3 | +1,7 % | +2,6 % | +2,3 | gagne avec le marché, pas mieux que lui |
| Variantes RSI de Connors, TPS, quinze jours au plus (garde-fou maison), tous les marchés | 4192 | +0,191 % | 0,018 % | +0,142 % | +3,2 | +0,146 % | +2,8 | +1,8 % | +3,0 % | +2,5 | gagne avec le marché, pas mieux que lui |

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, TPS, achat en quatre fois, actions | 1023 | +0,422 % | 0,052 % | +0,463 % | +3,6 | +0,241 % | +1,6 | +3,3 % | +4,5 % | +1,5 | positive, sous la barre |
| Variantes RSI de Connors, R3, actions | 195 | +2,334 % | 0,273 % | +2,912 % | +3,5 | +1,176 % | +1,5 | +5,0 % | +4,3 % | +1,8 | positive, sous la barre |
| Variantes RSI de Connors, TPS, quinze jours au plus (garde-fou maison), actions | 1031 | +0,400 % | 0,052 % | +0,431 % | +3,2 | +0,230 % | +1,5 | +2,9 % | +4,3 % | +1,4 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, NVDA | 252 | +1,312 % | 0,091 % | +1,510 % | +3,0 | +0,684 % | +1,5 | +49,2 % | +21,3 % | +1,4 | positive, sous la barre |
| Variantes RSI de Connors, TPS, perte arrêtée à 15 % de la mise (garde-fou maison), actions | 1045 | +0,348 % | 0,052 % | +0,417 % | +3,0 | +0,153 % | +1,0 | +2,9 % | +2,9 % | +1,1 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, US100 | 561 | +0,262 % | 0,006 % | +0,229 % | +2,9 | +0,211 % | +2,3 | +10,6 % | +10,1 % | +3,2 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, A exécutée à l'ouverture suivante, US100 | 561 | +0,271 % | 0,006 % | +0,239 % | +2,9 | +0,220 % | +2,3 | +11,0 % | +10,6 % | +3,2 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, ETHUSD | 162 | +0,659 % | 0,016 % | +0,683 % | +2,8 | +0,515 % | +5,2 | +10,1 % | +11,5 % | +3,5 | positive, sous la barre |
| Variantes RSI de Connors, R3, AMD | 47 | +3,654 % | 0,093 % | +3,390 % | +2,7 | +3,473 % | +2,3 | +12,6 % | +15,0 % | +2,5 | positive, sous la barre |
| IBS entre indices : acheter le plus faible, vendre le plus fort, le plus bas contre le plus haut, DE40 | 1865 | +0,143 % | 0,032 % | +0,094 % | +2,7 | +0,089 % | +2,1 | +15,4 % | +12,3 % | +5,0 | positive, sous la barre |
| Variantes RSI de Connors, R3, tous les marchés | 725 | +0,967 % | 0,100 % | +0,764 % | +2,7 | +0,667 % | +2,1 | +2,0 % | +2,4 % | +1,9 | positive, sous la barre |
| Mardi de rebond, lundi en baisse et IBS sous 0,2 (hypothèse), RTY | 83 | +0,335 % | 0,018 % | +0,376 % | +2,6 | +0,117 % | +0,4 | +2,7 % | +0,8 % | +2,3 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

2544 lignes de plus (lots réunis seulement, pas marché par marché), 2035 avec assez de jours pour être jugées. Double barre passée : 11. Retenues une fois le hasard mesuré : 6. Confirmées : 0.

| Technique, réglage, lot, contexte | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, crypto, marché agité | 103 | +2,686 % | 0,076 % | +4,694 % | +4,3 | -0,203 % | -0,2 | +24,9 % | -1,3 % | +2,3 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, crypto, marché agité | 87 | +3,563 % | 0,076 % | +5,264 % | +4,1 | +1,159 % | +1,4 | +23,2 % | +6,3 % | +3,5 | pas confirmée |
| RSI(5) 30/70 d'Arthur Hill : attendre le rebond, régime lu sur l'US500, test 4 : achat au retour au-dessus de 30, vente au retour sous 70, indices, marché calme | 127 | +1,539 % | 0,009 % | +1,360 % | +3,9 | +0,438 % | +0,7 | +3,0 % | +1,6 % | +1,7 | pas confirmée |
| Multiple Days Down de Connors : quatre clôtures en baisse sur cinq, sous la moyenne 5 jours, ventes seules (Multiple Days Up), actions, marché calme | 84 | -0,359 % | 0,216 % | +2,218 % | +3,7 | -3,957 % | -1,5 | +2,8 % | -4,8 % | +0,1 | pas confirmée |
| RSI(5) 30/70 d'Arthur Hill : attendre le rebond, régime lu sur l'US500, test 4 : achat au retour au-dessus de 30, vente au retour sous 70, marchés de la source, marché calme | 94 | +1,639 % | 0,011 % | +1,554 % | +3,5 | +0,334 % | +0,4 | +3,4 % | +1,2 % | +1,2 | pas confirmée |
| Fin de mois réservée aux replis : à partir du 25, deux clôtures en baisse, contrôle : du 1er au 24, marchés de la source, marché calme | 250 | +0,390 % | 0,007 % | +0,341 % | +3,0 | +0,189 % | +0,8 | +3,2 % | +2,4 % | +1,9 | pas confirmée |
| RSI(5) 30/70 d'Arthur Hill : attendre le rebond, régime lu sur l'US500, test 2 : achat au passage sous 30, vente au retour sous 70, indices, marché calme | 147 | +2,027 % | 0,009 % | +1,945 % | +4,3 | +0,623 % | +0,9 | +5,1 % | +2,5 % | +2,2 | à la portée du hasard : 0,8 % des marchés fabriqués font aussi bien |
| Smash Day de Larry Williams, plus bas de 8 jours, sortie à la première ouverture gagnante, crypto, tendance baissière | 62 | -0,912 % | 0,076 % | +2,027 % | +3,4 | -8,020 % | -1,0 | +8,5 % | -20,4 % | -0,5 | à la portée du hasard : 1,5 % des marchés fabriqués font aussi bien |
| RSI(5) 30/70 d'Arthur Hill : attendre le rebond, régime lu sur l'US500, test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, indices, marché calme | 128 | +1,211 % | 0,009 % | +1,117 % | +3,4 | +0,299 % | +0,5 | +2,5 % | +1,1 % | +1,4 | à la portée du hasard : 2,0 % des marchés fabriqués font aussi bien |
| RSI(5) 30/70 d'Arthur Hill : attendre le rebond, régime lu sur l'US500, test 1 : achat au passage sous 30, vente au-dessus de 70, indices, marché calme | 147 | +1,404 % | 0,009 % | +1,249 % | +3,2 | +0,431 % | +0,6 | +3,3 % | +1,7 % | +1,4 | à la portée du hasard : 2,8 % des marchés fabriqués font aussi bien |
| Smash Day de Larry Williams, plus bas de 8 jours, sortie à la première ouverture gagnante, devises, marché agité | 145 | +0,317 % | 0,008 % | +0,327 % | +3,0 | +0,055 % | +0,3 | +1,4 % | +0,2 % | +3,8 | à la portée du hasard : 1,0 % des marchés fabriqués font aussi bien |

## Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point

41 marchés. Sélection du 22/12/2014 au 01/01/2023, contrôle du 01/01/2023 au 15/12/2026. 39 techniques, 3816 lignes mesurées, 2438 avec assez de jours pour être jugées. Double barre passée : 19. Retenues une fois le hasard mesuré : 19. Confirmées : 1.

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ConnorsRSI avec achat à cours limité sous la clôture | 386 | +1,390 % | 0,208 % | +1,371 % | +2,8 | +0,666 % | +1,2 | +5,2 % | +2,2 % | +2,6 | positive, sous la barre |
| Mardi de rebond, version actions | 762 | +0,801 % | 0,282 % | +0,512 % | +2,3 | +0,379 % | +1,1 | +2,5 % | +2,7 % | +2,7 | positive, sous la barre |
| Dollar vendu le jour de la Fed | 380 | +0,109 % | 0,017 % | +0,123 % | +1,5 | -0,001 % | -0,0 | +1,0 % | -0,0 % | +1,7 | ne tient pas |
| NR7 de Bulkowski : sortie de la figure de 7 jours | 726 | +1,516 % | 0,215 % | +0,941 % | +1,0 | +0,053 % | +0,0 | +5,4 % | +0,2 % | +0,4 | positive, sous la barre |
| Écart du week-end à contre-pied (devises et or) | 1652 | +0,102 % | 0,015 % | +0,051 % | +0,9 | +0,015 % | +0,2 | +1,0 % | +0,3 % | +2,4 | positive, sous la barre |
| TTM Squeeze de John Carter | 2050 | +0,440 % | 0,242 % | +0,334 % | +0,7 | -0,367 % | -0,8 | +6,1 % | -2,0 % | +0,9 | ne tient pas |
| Ichimoku : sortie du nuage confirmée par les trois signaux | 885 | +3,100 % | 0,257 % | +1,120 % | +0,6 | +2,771 % | +1,0 | +20,2 % | +16,4 % | +1,7 | positive, sous la barre |
| Élan de deux semaines entre cryptos : acheter les plus fortes, vendre les plus faibles | 734 | +0,626 % | 0,288 % | +0,416 % | +0,6 | -0,045 % | -0,1 | +2,5 % | -0,5 % | +0,7 | ne tient pas |
| Neuf canaux de clôtures sur les cryptos, stop suiveur au milieu du canal | 4478 | +0,131 % | 0,018 % | +0,020 % | +0,6 | +0,122 % | +1,3 | +0,7 % | +8,6 % | +1,6 | positive, sous la barre |
| Bougies japonaises avec filtre de tendance | 325 | +0,907 % | 0,231 % | +0,215 % | +0,4 | +0,518 % | +0,6 | -0,9 % | +1,5 % | -0,5 | positive, sous la barre |
| RSI(2) de Connors | 574 | +0,239 % | 0,043 % | +0,045 % | +0,2 | +0,134 % | +0,9 | +0,3 % | +1,2 % | +0,9 | positive, sous la barre |
| RSI(2) sur les cryptos, filtré par le bitcoin, les trois plus fortes sur 7 jours | 163 | +0,213 % | 0,167 % | +0,045 % | +0,1 | -0,081 % | -0,3 | +0,3 % | -0,2 % | +0,5 | ne tient pas |
| Repli d'Alvarez : ordre limité sous la clôture, vente après la première clôture en hausse | 413 | +0,797 % | 0,244 % | +0,011 % | +0,0 | +1,089 % | +2,0 | -0,6 % | +3,7 % | +1,8 | positive, sous la barre |
| Variantes RSI de Connors | 552 | +0,195 % | 0,044 % | -0,165 % | -0,5 | +0,247 % | +1,7 | -0,9 % | +2,2 % | +0,3 | ne tient pas |
| Jour extérieur de Larry Williams | 225 | +0,042 % | 0,047 % | -0,049 % | -0,6 | +0,027 % | +0,2 | -0,1 % | +0,1 % | +0,3 | ne tient pas |
| Multiple Days Down de Connors : quatre clôtures en baisse sur cinq, sous la moyenne 5 jours | 942 | +0,022 % | 0,046 % | -0,094 % | -0,6 | -0,099 % | -0,8 | -1,0 % | -1,2 % | +0,2 | perd, mangée par les frais |
| %b de Bollinger de Connors : trois jours sous 0,2 au-dessus de la moyenne 200 jours | 503 | +0,147 % | 0,044 % | -0,245 % | -0,7 | +0,228 % | +1,4 | -1,2 % | +1,9 % | +0,1 | ne tient pas |
| Double 7 de Connors | 690 | +0,118 % | 0,043 % | -0,427 % | -1,1 | +0,090 % | +0,5 | -2,9 % | +1,0 % | -0,7 | ne tient pas |
| VIX Fix de Larry Williams : un VIX refait à partir des cours | 1002 | +1,276 % | 0,225 % | -1,408 % | -1,1 | -0,042 % | -0,0 | -8,9 % | -0,1 % | -1,7 | perd, mangée par les frais |
| IBS : acheter une clôture dans le bas de la bougie | 4147 | +0,042 % | 0,046 % | -0,052 % | -1,2 | +0,001 % | +0,0 | -2,6 % | +0,0 % | +0,5 | ne tient pas |
| Smash Day de Larry Williams | 1486 | +0,117 % | 0,076 % | -0,510 % | -1,6 | -0,626 % | -1,3 | -3,7 % | -4,2 % | +1,2 | perd, mangée par les frais |
| Cassure de volatilité de Larry Williams | 10898 | +0,032 % | 0,046 % | -0,047 % | -2,3 | -0,017 % | -0,6 | -6,2 % | -2,2 % | +2,0 | perd, mangée par les frais |
| NR7 et « stretch » de Crabel | 4305 | -0,074 % | 0,077 % | -0,183 % | -2,6 | -0,326 % | -4,5 | -3,7 % | -6,9 % | -1,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Turtle Soup Plus One | 2172 | -0,103 % | 0,143 % | -0,379 % | -2,8 | -0,161 % | -0,9 | -2,5 % | -1,0 % | -0,4 | perd même sans frais |
| Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 | 871 | -0,297 % | 0,085 % | -0,487 % | -3,2 | -0,465 % | -1,8 | -2,1 % | -1,9 % | -2,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Cassure d'un jour intérieur | 12272 | -0,108 % | 0,234 % | -0,322 % | -4,5 | -0,454 % | -7,3 | -14,1 % | -14,5 % | -0,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |

### Les lignes qui passent la double barre sur la sélection, et ce qu'elles ont fait ensuite

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto | 1048 | +0,607 % | 0,104 % | +0,585 % | +3,7 | +0,385 % | +2,0 | +4,6 % | +7,5 % | +3,7 | confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, MSFT | 204 | +0,207 % | 0,020 % | +0,320 % | +6,2 | -0,177 % | -1,0 | +5,5 % | -2,9 % | +2,0 | pas confirmée |
| Variantes RSI de Connors, TPS, quinze jours au plus (garde-fou maison), MSFT | 205 | +0,207 % | 0,020 % | +0,320 % | +6,2 | -0,169 % | -1,0 | +5,5 % | -2,9 % | +2,1 | pas confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, MU | 194 | +0,587 % | 0,014 % | +0,477 % | +5,2 | +0,635 % | +3,8 | +6,4 % | +14,0 % | +4,0 | pas confirmée |
| Variantes RSI de Connors, TPS, quinze jours au plus (garde-fou maison), MU | 194 | +0,564 % | 0,014 % | +0,477 % | +5,2 | +0,584 % | +3,1 | +6,4 % | +12,8 % | +3,6 | pas confirmée |
| Variantes RSI de Connors, TPS, perte arrêtée à 15 % de la mise (garde-fou maison), MU | 195 | +0,516 % | 0,014 % | +0,477 % | +5,2 | +0,477 % | +1,8 | +6,4 % | +10,6 % | +2,5 | pas confirmée |
| VIX Fix de Larry Williams : un VIX refait à partir des cours, hypothèse maison : sortie au RSI(2) au-dessus de 65, MSFT | 49 | +2,315 % | 0,104 % | +2,887 % | +4,9 | +0,590 % | +0,5 | +11,5 % | +2,5 % | +3,8 | pas confirmée |
| %b de Bollinger de Connors : trois jours sous 0,2 au-dessus de la moyenne 200 jours, Connors : achat à la clôture, sans stop, MSFT | 93 | +0,825 % | 0,103 % | +0,907 % | +4,4 | -0,223 % | -0,3 | +7,7 % | -1,4 % | +2,3 | pas confirmée |
| Mardi de rebond, version actions, réglages de l'article, AAPL | 61 | +1,244 % | 0,092 % | +1,374 % | +4,2 | +0,698 % | +1,4 | +6,0 % | +4,6 % | +3,6 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, MSFT | 128 | +0,954 % | 0,103 % | +1,087 % | +4,0 | -0,028 % | -0,0 | +11,6 % | -0,3 % | +2,6 | pas confirmée |
| Variantes RSI de Connors, TPS, quinze jours au plus (garde-fou maison), crypto | 1051 | +0,570 % | 0,104 % | +0,597 % | +4,0 | +0,334 % | +1,6 | +4,8 % | +6,5 % | +3,2 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, B : tenu jusqu'à un IBS de 0,8, MSFT | 347 | +0,799 % | 0,103 % | +0,777 % | +3,9 | +0,091 % | +0,2 | +24,1 % | +2,3 % | +2,9 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, MSFT | 128 | +1,129 % | 0,103 % | +1,314 % | +3,9 | +0,046 % | +0,1 | +14,1 % | +0,5 % | +2,9 | pas confirmée |
| Variantes RSI de Connors, RSI-25, achat en deux fois, MU | 91 | +1,685 % | 0,036 % | +1,273 % | +3,7 | +2,018 % | +2,9 | +8,9 % | +17,9 % | +3,5 | pas confirmée |
| Variantes RSI de Connors, RSI cumulé sous 35, MSFT | 91 | +0,972 % | 0,103 % | +0,941 % | +3,7 | +0,252 % | +0,4 | +7,7 % | +1,6 % | +2,7 | pas confirmée |
| %b de Bollinger de Connors : trois jours sous 0,2 au-dessus de la moyenne 200 jours, Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), MSFT | 118 | +0,827 % | 0,103 % | +0,866 % | +3,5 | +0,133 % | +0,2 | +8,7 % | +1,2 % | +2,6 | pas confirmée |
| Mardi de rebond, version actions, réglages de l'article, MSFT | 51 | +1,192 % | 0,103 % | +0,961 % | +3,1 | +1,167 % | +1,4 | +4,3 % | +4,4 % | +3,2 | pas confirmée |
| IBS : acheter une clôture dans le bas de la bougie, A : IBS sous 0,2, un jour, MSFT | 557 | +0,304 % | 0,103 % | +0,337 % | +3,1 | -0,164 % | -1,3 | +15,5 % | -7,8 % | +2,7 | pas confirmée |
| Multiple Days Down de Connors : quatre clôtures en baisse sur cinq, sous la moyenne 5 jours, achats et ventes, MU | 142 | +1,740 % | 0,070 % | +1,264 % | +3,1 | +2,291 % | +2,4 | +15,0 % | +27,2 % | +3,7 | pas confirmée |

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Double 7 de Connors, 10 jours, MSFT | 83 | +1,702 % | 0,103 % | +1,618 % | +4,2 | +0,542 % | +0,5 | +11,7 % | +3,4 % | +2,0 | positive, sous la barre |
| Double 7 de Connors, 7 jours, MSFT | 121 | +1,289 % | 0,103 % | +1,211 % | +3,6 | +0,356 % | +0,4 | +12,8 % | +3,2 % | +1,9 | positive, sous la barre |
| RSI(2) de Connors, RSI(2) sous 10, à la clôture, MSFT | 89 | +0,981 % | 0,103 % | +0,863 % | +3,3 | +0,545 % | +1,0 | +6,8 % | +3,6 % | +2,9 | positive, sous la barre |
| RSI(2) de Connors, sous 10, à l'ouverture suivante, MSFT | 89 | +0,849 % | 0,103 % | +0,735 % | +3,2 | +0,434 % | +0,8 | +5,8 % | +2,9 % | +2,8 | positive, sous la barre |
| Variantes RSI de Connors, RSI cumulé sous 50, MSFT | 126 | +0,762 % | 0,103 % | +0,649 % | +3,1 | +0,283 % | +0,6 | +7,0 % | +2,8 % | +2,2 | positive, sous la barre |
| %b de Bollinger de Connors : trois jours sous 0,2 au-dessus de la moyenne 200 jours, Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), MU | 126 | +2,007 % | 0,070 % | +1,614 % | +3,0 | +2,339 % | +2,3 | +16,5 % | +26,0 % | +3,8 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, D : RSI(3) sous 10 et IBS sous 0,5, META | 58 | +2,166 % | 0,114 % | +1,665 % | +2,9 | +2,617 % | +2,2 | +8,5 % | +11,2 % | +3,6 | positive, sous la barre |
| RSI(2) de Connors, RSI(2) sous 10, à la clôture, MU | 74 | +1,851 % | 0,071 % | +1,526 % | +2,8 | +1,897 % | +1,8 | +8,7 % | +13,4 % | +2,1 | positive, sous la barre |
| ConnorsRSI avec achat à cours limité sous la clôture, Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, marchés de la source | 386 | +1,390 % | 0,208 % | +1,371 % | +2,8 | +0,666 % | +1,2 | +5,2 % | +2,2 % | +2,6 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, AMZN | 227 | +0,230 % | 0,022 % | +0,250 % | +2,7 | +0,059 % | +0,3 | +4,4 % | +1,3 % | +1,5 | positive, sous la barre |
| Variantes RSI de Connors, TPS, perte arrêtée à 15 % de la mise (garde-fou maison), AMZN | 227 | +0,207 % | 0,022 % | +0,250 % | +2,7 | +0,002 % | +0,0 | +4,4 % | +0,0 % | +1,5 | positive, sous la barre |
| Multiple Days Down de Connors : quatre clôtures en baisse sur cinq, sous la moyenne 5 jours, achats seuls (Multiple Days Down), MU | 90 | +1,915 % | 0,071 % | +1,288 % | +2,7 | +2,388 % | +2,5 | +8,5 % | +22,3 % | +2,6 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

1961 lignes de plus (lots réunis seulement, pas marché par marché), 1715 avec assez de jours pour être jugées. Double barre passée : 5. Retenues une fois le hasard mesuré : 3. Confirmées : 0.

| Technique, réglage, lot, contexte | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Variantes RSI de Connors, R3, actions, marché agité | 191 | +2,192 % | 0,275 % | +2,380 % | +3,9 | +0,913 % | +0,7 | +3,8 % | +1,4 % | +2,4 | pas confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, crypto, marché agité | 597 | +0,726 % | 0,102 % | +0,657 % | +3,7 | +0,532 % | +1,9 | +2,3 % | +6,1 % | +3,0 | pas confirmée |
| Variantes RSI de Connors, TPS, quinze jours au plus (garde-fou maison), crypto, marché agité | 600 | +0,688 % | 0,102 % | +0,642 % | +3,5 | +0,491 % | +1,7 | +2,2 % | +5,6 % | +2,8 | pas confirmée |
| Variantes RSI de Connors, TPS, achat en quatre fois, actions, marché agité | 1062 | +0,261 % | 0,052 % | +0,226 % | +3,1 | +0,109 % | +0,7 | +1,6 % | +1,0 % | +2,1 | à la portée du hasard : 1,0 % des marchés fabriqués font aussi bien |
| ConnorsRSI avec achat à cours limité sous la clôture, Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, tous les marchés, marché agité | 366 | +2,300 % | 0,342 % | +2,291 % | +3,0 | +1,353 % | +2,0 | +5,0 % | +2,9 % | +3,5 | à la portée du hasard : 0,8 % des marchés fabriqués font aussi bien |

## Bougies du jour refaites sur la séance

25 marchés. Sélection du 01/01/2024 au 01/01/2026, contrôle du 01/01/2026 au 09/12/2026. 46 techniques, 2772 lignes mesurées, 836 avec assez de jours pour être jugées. Double barre passée : 0. Retenues une fois le hasard mesuré : 0. Confirmées : 0.

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| VIX Fix de Larry Williams : un VIX refait à partir des cours | 191 | +4,716 % | 0,091 % | +6,439 % | +2,5 | -2,486 % | -0,4 | +16,0 % | -7,1 % | +0,5 | trop peu de trades |
| Repli d'Alvarez : ordre limité sous la clôture, vente après la première clôture en hausse | 76 | +1,658 % | 0,152 % | +1,888 % | +2,5 | +0,308 % | +0,1 | +6,4 % | +0,9 % | +1,7 | positive, sous la barre |
| Yen vendu le jour de la Banque du Japon | 23 | +0,183 % | 0,043 % | +0,441 % | +1,7 | -0,577 % | -1,5 | +3,5 % | -4,3 % | +0,8 | trop peu de trades |
| ConnorsRSI avec achat à cours limité sous la clôture | 45 | +1,835 % | 0,147 % | +2,311 % | +1,5 | -1,123 % | -0,3 | +5,8 % | -1,7 % | +0,4 | trop peu de trades |
| Veille de BCE sur les indices européens | 46 | +0,170 % | 0,021 % | +0,370 % | +1,5 | -0,428 % | -1,4 | +3,0 % | -3,2 % | +0,6 | trop peu de trades |
| Repli filtré par un VIX au-dessus de 20 (RSI(7) qui passe sous 30) | 12 | +1,568 % | 0,006 % | +1,062 % | +1,3 | +1,985 % | +2,7 | +3,7 % | +10,6 % | +2,2 | trop peu de trades |
| Bitcoin au plus haut de 10 jours | 94 | +0,558 % | 0,103 % | +0,454 % | +1,1 | -0,048 % | -0,1 | +15,9 % | -1,2 % | +1,1 | ne tient pas |
| Cassure d'une action meneuse après une consolidation serrée (Qullamaggie) | 15 | +1,949 % | 0,077 % | +2,676 % | +1,0 | -1,712 % | n. d. | +2,7 % | -0,9 % | +0,8 | trop peu de trades |
| Double 7 de Connors | 210 | +0,529 % | 0,014 % | +0,365 % | +0,9 | +0,126 % | +0,3 | +2,5 % | +1,7 % | +0,2 | trop peu de trades |
| NR7 acheté à la clôture | 95 | +0,160 % | 0,009 % | +0,112 % | +0,9 | -0,097 % | -0,4 | +4,0 % | -2,5 % | -0,3 | ne tient pas |
| Veille de jour férié, version pétrole | 25 | -0,058 % | 0,059 % | +0,596 % | +0,9 | -2,225 % | -1,2 | +5,4 % | -16,6 % | -0,3 | trop peu de trades |
| RSI(5) 30/70 d'Arthur Hill : attendre le rebond, régime lu sur l'US500 | 37 | +0,548 % | 0,012 % | +0,834 % | +0,8 | -1,251 % | -1,0 | +3,1 % | -6,7 % | -0,7 | trop peu de trades |
| VIX Stretches de Connors : acheter quand le VIX reste 5 % au-dessus de sa moyenne 10 jours | 26 | +0,580 % | 0,007 % | +0,354 % | +0,8 | +0,724 % | +2,2 | +2,8 % | +7,8 % | +1,2 | trop peu de trades |
| Mardi de rebond, version actions | 134 | +0,987 % | 0,169 % | +0,542 % | +0,7 | +1,215 % | +1,4 | +3,0 % | +7,5 % | +1,5 | positive, sous la barre |
| Veille de jour férié | 112 | +0,079 % | 0,011 % | +0,059 % | +0,4 | -0,005 % | -0,0 | +0,6 % | -0,0 % | +0,1 | trop peu de trades |
| Semaine d'expiration des options | 105 | -0,094 % | 0,007 % | +0,160 % | +0,4 | -1,154 % | -1,1 | +1,9 % | -13,6 % | -0,9 | trop peu de trades |
| Écart d'ouverture comblé sur les indices | 1511 | +0,003 % | 0,008 % | +0,009 % | +0,3 | -0,036 % | -0,8 | +2,3 % | -9,2 % | +0,1 | ne tient pas |
| Ichimoku : sortie du nuage confirmée par les trois signaux | 73 | +2,793 % | 0,076 % | +1,088 % | +0,3 | +2,337 % | +0,6 | +5,1 % | +12,9 % | +0,6 | trop peu de trades |
| Fin de mois réservée aux replis : à partir du 25, deux clôtures en baisse | 41 | +0,341 % | 0,008 % | +0,101 % | +0,2 | +0,443 % | +0,9 | +0,7 % | +3,3 % | +0,0 | trop peu de trades |
| Retournement de fin de mois (« Dash for cash ») | 140 | +0,103 % | 0,011 % | +0,037 % | +0,1 | +0,061 % | +0,3 | +0,4 % | +0,7 % | +0,5 | trop peu de trades |
| NR7 et « stretch » de Crabel | 903 | +0,013 % | 0,043 % | +0,015 % | +0,1 | -0,390 % | -1,9 | +0,3 % | -8,0 % | +0,0 | ne tient pas |
| Veille d'annonce de la Fed | 181 | -0,094 % | 0,015 % | +0,021 % | +0,1 | -0,470 % | -2,0 | +0,2 % | -3,5 % | -0,9 | trop peu de trades |
| Baisses de suite au-dessus de la moyenne 200 jours | 276 | +0,072 % | 0,024 % | +0,008 % | +0,1 | +0,048 % | +0,3 | +0,1 % | +1,7 % | +0,4 | positive, sous la barre |
| Semaines paires du cycle de la Fed | 142 | +0,288 % | 0,008 % | +0,038 % | +0,1 | +0,348 % | +0,7 | +0,9 % | +8,2 % | -0,1 | positive, sous la barre |
| Mardi de rebond | 290 | +0,029 % | 0,010 % | +0,009 % | +0,1 | -0,027 % | -0,1 | +0,2 % | -0,5 % | -0,3 | ne tient pas |
| IBS : acheter une clôture dans le bas de la bougie | 1152 | +0,068 % | 0,016 % | -0,003 % | -0,0 | +0,066 % | +0,7 | -0,1 % | +3,5 % | +0,3 | ne tient pas |
| RSI(2) de Connors | 171 | +0,217 % | 0,013 % | -0,036 % | -0,1 | +0,214 % | +0,7 | -0,2 % | +2,4 % | +0,1 | ne tient pas |
| Dollar vendu le jour de la Fed | 72 | -0,071 % | 0,047 % | -0,018 % | -0,1 | -0,345 % | -1,7 | -0,1 % | -2,9 % | -0,6 | trop peu de trades |
| Bougies japonaises avec filtre de tendance | 41 | -1,663 % | 0,143 % | -0,569 % | -0,2 | -4,331 % | -1,3 | -0,9 % | -9,9 % | -1,3 | trop peu de trades |
| %b de Bollinger de Connors : trois jours sous 0,2 au-dessus de la moyenne 200 jours | 147 | +0,193 % | 0,013 % | -0,111 % | -0,3 | +0,212 % | +0,9 | -0,5 % | +2,0 % | -0,2 | ne tient pas |
| Multiple Days Down de Connors : quatre clôtures en baisse sur cinq, sous la moyenne 5 jours | 203 | -0,006 % | 0,015 % | -0,114 % | -0,4 | -0,115 % | -0,4 | -0,8 % | -1,4 % | -0,2 | perd même sans frais |
| Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 | 163 | -0,505 % | 0,051 % | -0,156 % | -0,4 | -1,443 % | -2,2 | -0,5 % | -6,4 % | -1,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Variantes RSI de Connors | 166 | +0,249 % | 0,014 % | -0,202 % | -0,4 | +0,457 % | +2,2 | -1,1 % | +4,7 % | +0,2 | trop peu de trades |
| Cassure de volatilité de Larry Williams | 3115 | +0,022 % | 0,015 % | -0,018 % | -0,4 | -0,004 % | -0,1 | -2,4 % | -0,6 % | +0,7 | perd, mangée par les frais |
| Supertrend (ATR 10, multiplicateur 3) : toujours en position, retournée à chaque signal | 15 | +1,195 % | 0,017 % | -1,066 % | -0,5 | +6,443 % | n. d. | -6,4 % | +20,6 % | -0,5 | trop peu de trades |
| CVR3 de Connors, sur les clôtures du VIX : acheter quand il clôture 10 % au-dessus de sa moyenne 10 jours | 93 | +0,096 % | 0,008 % | -0,151 % | -0,7 | +0,370 % | +1,0 | -4,7 % | +12,3 % | +0,6 | ne tient pas |
| Jours d'annonce macro américaine (emploi, ISM, PIB, inflation) | 123 | -0,049 % | 0,008 % | -0,120 % | -0,8 | -0,016 % | -0,1 | -4,9 % | -0,7 % | -1,1 | perd même sans frais |
| Tournant du mois | 280 | +0,153 % | 0,015 % | -0,343 % | -0,9 | +0,770 % | +1,3 | -4,1 % | +9,1 % | -0,1 | trop peu de trades |
| Cassure d'un jour intérieur | 2069 | -0,034 % | 0,093 % | -0,097 % | -1,0 | -0,294 % | -1,5 | -2,8 % | -8,2 % | -0,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Turtle Soup Plus One | 405 | -0,130 % | 0,087 % | -0,565 % | -1,2 | +0,225 % | +0,5 | -3,1 % | +1,6 % | -0,2 | ne tient pas |
| TTM Squeeze de John Carter | 288 | -0,182 % | 0,079 % | -0,632 % | -1,3 | -0,074 % | -0,1 | -2,2 % | -0,4 % | -0,5 | perd même sans frais |
| NR7 de Bulkowski : sortie de la figure de 7 jours | 141 | -3,140 % | 0,204 % | -3,211 % | -1,4 | -4,801 % | -1,5 | -18,5 % | -31,5 % | -1,9 | trop peu de trades |
| Jour extérieur de Larry Williams | 61 | -0,130 % | 0,017 % | -0,189 % | -1,6 | -0,094 % | -0,3 | -0,5 % | -0,2 % | -1,2 | trop peu de trades |
| Smash Day de Larry Williams | 413 | -0,074 % | 0,035 % | -0,664 % | -1,6 | -0,284 % | -0,3 | -6,5 % | -2,4 % | +0,5 | trop peu de trades |
| IBS entre indices : acheter le plus faible, vendre le plus fort | 3008 | +0,001 % | 0,015 % | -0,027 % | -2,2 | -0,045 % | -2,6 | -3,5 % | -5,7 % | +0,3 | perd, mangée par les frais |
| Ventes de Connors sous la moyenne 200 jours : quatre hausses de suite, TPS vendeur | 2 | -4,163 % | 0,007 % | -1,534 % | n. d. | -6,909 % | n. d. | -0,8 % | -7,4 % | n. d. | trop peu de trades |

Aucune ligne ne passe la barre de sélection.

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Mardi de rebond, contrôle : mercredi en baisse, GOLD | 67 | +0,362 % | 0,016 % | +0,466 % | +3,0 | +0,012 % | +0,0 | +11,0 % | +0,3 % | +1,8 | positive, sous la barre |
| Fin de mois réservée aux replis : à partir du 25, deux clôtures en baisse, contrôle : du 1er au 24, tous les marchés | 492 | +0,414 % | 0,015 % | +0,376 % | +2,8 | +0,104 % | +0,4 | +7,7 % | +2,3 % | +1,5 | positive, sous la barre |
| Mardi de rebond, contrôle : mardi en baisse, SILVER | 70 | +0,634 % | 0,119 % | +0,584 % | +2,5 | +0,325 % | +0,4 | +13,7 % | +8,0 % | +1,8 | positive, sous la barre |
| Repli d'Alvarez : ordre limité sous la clôture, vente après la première clôture en hausse, trois plus bas de suite, vente après une clôture en hausse, marchés de la source | 76 | +1,658 % | 0,152 % | +1,888 % | +2,5 | +0,308 % | +0,1 | +6,4 % | +0,9 % | +1,7 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, C exécutée à l'ouverture suivante, tous les marchés | 968 | +0,829 % | 0,104 % | +0,831 % | +2,4 | +0,214 % | +0,5 | +10,0 % | +3,4 % | +1,8 | positive, sous la barre |
| IBS : acheter une clôture dans le bas de la bougie, C : Quantitativo, tous les marchés | 967 | +0,875 % | 0,104 % | +0,789 % | +2,4 | +0,398 % | +1,0 | +9,5 % | +6,3 % | +2,1 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses de suite, matières premières | 104 | +0,746 % | 0,089 % | +0,941 % | +2,4 | +0,082 % | +0,1 | +7,9 % | +0,8 % | +2,0 | positive, sous la barre |
| Baisses de suite au-dessus de la moyenne 200 jours, trois baisses, sans filtre, vente à l'ouverture suivante, US500 | 62 | +0,414 % | 0,008 % | +0,293 % | +2,3 | +0,494 % | +2,4 | +5,3 % | +13,8 % | +3,1 | positive, sous la barre |
| VIX Fix de Larry Williams : un VIX refait à partir des cours, hypothèse maison : sortie au RSI(2) au-dessus de 65, marchés de la source | 338 | +1,196 % | 0,086 % | +1,343 % | +2,3 | +0,379 % | +0,5 | +5,4 % | +2,3 % | +2,1 | positive, sous la barre |
| Repli d'Alvarez : ordre limité sous la clôture, vente après la première clôture en hausse, trois plus bas de suite, vente après une clôture en hausse, tous les marchés | 227 | +0,814 % | 0,077 % | +0,827 % | +2,2 | +0,268 % | +0,4 | +2,6 % | +0,8 % | +2,1 | positive, sous la barre |
| Variantes RSI de Connors, TPS, achat en quatre fois, tous les marchés | 1026 | +0,266 % | 0,015 % | +0,209 % | +2,2 | +0,246 % | +3,2 | +2,7 % | +4,1 % | +1,5 | positive, sous la barre |
| Fin de mois réservée aux replis : à partir du 25, deux clôtures en baisse, contrôle : du 1er au 24, US500 | 61 | +0,597 % | 0,008 % | +0,662 % | +2,2 | +0,188 % | +0,7 | +12,6 % | +4,6 % | +1,7 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

2278 lignes de plus (lots réunis seulement, pas marché par marché), 813 avec assez de jours pour être jugées. Double barre passée : 0. Retenues une fois le hasard mesuré : 0. Confirmées : 0.

## Bougies de 30 minutes

25 marchés. Sélection du 01/01/2024 au 01/01/2026, contrôle du 01/01/2026 au 10/12/2026. 32 techniques, 844 lignes mesurées, 577 avec assez de jours pour être jugées. Double barre passée : 0. Retenues une fois le hasard mesuré : 0. Confirmées : 0.

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Or acheté la nuit | 608 | +0,063 % | 0,012 % | +0,055 % | +2,3 | +0,042 % | +0,5 | +11,3 % | +8,7 % | +0,9 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture | 585 | +0,062 % | 0,008 % | +0,054 % | +1,7 | +0,036 % | +0,8 | +10,6 % | +7,4 % | +1,8 | positive, sous la barre |
| Cassure de volatilité, version WH SelfInvest dans la séance | 3642 | +0,015 % | 0,008 % | +0,020 % | +1,6 | -0,020 % | -1,1 | +5,0 % | -5,0 % | +1,2 | ne tient pas |
| Supertrend (ATR 10, multiplicateur 3) sur l'or en bougies de 4 heures | 114 | +0,732 % | 0,012 % | +0,330 % | +1,4 | +1,312 % | +1,4 | +13,7 % | +43,3 % | +2,0 | positive, sous la barre |
| Veille d'annonce de la Fed, de 14 h à 14 h | 92 | +0,134 % | 0,010 % | +0,227 % | +1,4 | -0,186 % | -0,8 | +1,8 % | -1,4 % | +0,7 | trop peu de trades |
| RSI(2) de Connors en bougies de 30 minutes | 394 | +0,026 % | 0,007 % | +0,031 % | +1,4 | -0,015 % | -0,6 | +4,1 % | -2,0 % | +1,4 | ne tient pas |
| Plage de l'or avant Londres | 904 | +0,069 % | 0,012 % | +0,030 % | +1,4 | +0,148 % | +2,1 | +10,6 % | +32,5 % | +2,7 | positive, sous la barre |
| Indice européen acheté en fin de séance, vendu à l'ouverture | 757 | +0,055 % | 0,007 % | +0,035 % | +1,0 | -0,023 % | -0,5 | +8,9 % | -6,1 % | +0,0 | ne tient pas |
| Bitcoin acheté le lundi (bougies de 30 minutes) | 153 | +0,459 % | 0,095 % | +0,244 % | +0,8 | +0,426 % | +1,3 | +12,7 % | +22,2 % | +1,8 | positive, sous la barre |
| Bitcoin au plus haut de 10 jours, tenu quand la bourse de New York est fermée | 151 | +0,217 % | 0,098 % | +0,153 % | +0,7 | -0,309 % | -0,8 | +8,5 % | -13,2 % | +0,6 | ne tient pas |
| Cassure d'une action meneuse après une consolidation serrée (Qullamaggie) | 7 | +0,690 % | 0,075 % | +1,275 % | +0,6 | -3,862 % | n. d. | +1,0 % | -1,0 % | +0,2 | trop peu de trades |
| Or du jeudi soir au vendredi soir | 146 | -0,008 % | 0,011 % | +0,046 % | +0,4 | -0,209 % | -0,6 | +2,3 % | -10,4 % | -0,7 | ne tient pas |
| NR7 et « stretch » de Crabel | 905 | +0,025 % | 0,032 % | +0,034 % | +0,3 | -0,362 % | -1,7 | +0,7 % | -7,4 % | +0,1 | ne tient pas |
| Oops de Larry Williams : l'écart d'ouverture qui échoue | 185 | +0,008 % | 0,007 % | +0,009 % | +0,2 | -0,051 % | -0,6 | +0,6 % | -2,8 % | +0,3 | ne tient pas |
| Nuit avant l'emploi, l'ISM et le PIB | 99 | +0,030 % | 0,008 % | +0,001 % | +0,0 | -0,022 % | -0,2 | +0,0 % | -0,8 % | -0,3 | ne tient pas |
| Cassure de volatilité de Larry Williams | 3360 | +0,022 % | 0,014 % | -0,014 % | -0,3 | -0,009 % | -0,2 | -2,0 % | -1,3 % | +0,7 | perd, mangée par les frais |
| Bandes VWAP à contre-pied : retour au VWAP depuis 2 écarts-types | 257 | -0,009 % | 0,008 % | -0,010 % | -0,5 | -0,035 % | -0,9 | -0,5 % | -1,3 % | -0,5 | perd même sans frais |
| Faux franchissement du plus haut ou du plus bas de la veille (pétrole) | 593 | +0,009 % | 0,050 % | -0,046 % | -0,6 | -0,042 % | -0,3 | -9,0 % | -9,0 % | +0,0 | perd, mangée par les frais |
| Rebond des perdants de la nuit entre indices | 5984 | +0,006 % | 0,007 % | -0,003 % | -0,7 | +0,003 % | +0,5 | -0,8 % | +0,8 % | +1,4 | ne tient pas |
| TTM Squeeze en bougies de 30 minutes | 4135 | +0,012 % | 0,011 % | -0,007 % | -0,7 | +0,009 % | +0,6 | -0,9 % | +1,1 % | +1,1 | ne tient pas |
| Écart du week-end à contre-pied (devises et or) | 217 | +0,008 % | 0,052 % | -0,089 % | -0,8 | -0,095 % | -0,7 | -2,0 % | -2,9 % | -0,4 | perd, mangée par les frais |
| Tendance VWAP de Zarattini et Aziz : acheteur au-dessus du VWAP de la séance, vendeur dessous | 1972 | +0,000 % | 0,008 % | -0,014 % | -0,9 | +0,004 % | +0,2 | -9,4 % | +2,9 % | -0,1 | ne tient pas |
| Turtle Soup Plus One | 403 | -0,120 % | 0,071 % | -0,533 % | -1,1 | +0,238 % | +0,6 | -2,9 % | +1,7 % | -0,2 | ne tient pas |
| Faux franchissement du plus haut ou du plus bas de la veille (or, Allemagne 40) | 735 | -0,012 % | 0,011 % | -0,044 % | -1,4 | +0,016 % | +0,2 | -5,5 % | +2,0 % | -0,2 | ne tient pas |
| Gotobi : USD/JPY autour du fixing de Tokyo les jours multiples de 5 | 182 | -0,014 % | 0,007 % | -0,032 % | -1,4 | -0,022 % | -0,9 | -2,0 % | -1,4 % | -0,6 | perd même sans frais |
| Turtle Soup : la fausse cassure du plus bas de 20 jours | 742 | -0,102 % | 0,060 % | -0,228 % | -1,6 | -0,080 % | -0,5 | -2,3 % | -1,0 % | -0,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Plage asiatique des devises à contre-pied | 1437 | +0,001 % | 0,006 % | -0,005 % | -1,7 | -0,004 % | -0,9 | -2,6 % | -2,1 % | +0,5 | perd, mangée par les frais |
| Ether acheté à 11 h UTC, vendu en fin de journée | 1070 | -0,023 % | 0,113 % | -0,211 % | -1,9 | -0,170 % | -1,2 | -76,8 % | -61,7 % | -0,3 | perd même sans frais |
| Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 (bougies de 30 minutes) | 4288 | -0,037 % | 0,011 % | -0,049 % | -2,9 | -0,061 % | -3,7 | -5,9 % | -7,7 % | -3,0 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Points pivots | 4914 | -0,018 % | 0,013 % | -0,031 % | -3,1 | -0,030 % | -2,2 | -4,8 % | -4,6 % | -2,0 | perd même sans frais |
| 80-20 de Linda Raschke | 794 | -0,051 % | 0,017 % | -0,079 % | -3,3 | -0,047 % | -0,9 | -2,1 % | -1,3 % | -2,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Dernière demi-heure du bitcoin avant 17 h, heure de New York | 1072 | -0,008 % | 0,095 % | -0,127 % | -9,6 | -0,081 % | -5,0 | -46,3 % | -29,3 % | -0,8 | perd même sans frais |

Aucune ligne ne passe la barre de sélection.

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Or acheté la nuit, 18 h à 3 h, dimanche soir compris, marchés de la source | 761 | +0,057 % | 0,012 % | +0,058 % | +2,5 | +0,015 % | +0,2 | +15,1 % | +3,8 % | +0,7 | positive, sous la barre |
| Or acheté la nuit, 18 h à 3 h (New York), du lundi au jeudi, marchés de la source | 608 | +0,063 % | 0,012 % | +0,055 % | +2,3 | +0,042 % | +0,5 | +11,3 % | +8,7 % | +0,9 | positive, sous la barre |
| Plage de l'or avant Londres, A, première cassure seulement (non confirmé), marchés de la source | 625 | +0,121 % | 0,012 % | +0,075 % | +2,2 | +0,219 % | +2,4 | +17,9 % | +34,8 % | +3,3 | positive, sous la barre |
| Cassure de volatilité de Larry Williams, k = 0,5, seulement après un NR7 ou un jour intérieur, GOLD | 148 | +0,226 % | 0,013 % | +0,236 % | +2,1 | +0,102 % | +0,4 | +12,1 % | +5,0 % | +2,0 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, achats gardés la nuit, position tenue jusqu'à la fin de séance, tous les marchés | 1405 | +0,080 % | 0,007 % | +0,074 % | +2,1 | +0,023 % | +0,5 | +11,4 % | +3,9 % | +1,8 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, DE40 | 514 | +0,064 % | 0,007 % | +0,063 % | +2,0 | +0,044 % | +0,9 | +10,8 % | +8,3 % | +2,4 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, achats gardés la nuit, tous les marchés | 1988 | +0,040 % | 0,007 % | +0,033 % | +1,9 | +0,014 % | +0,6 | +7,2 % | +3,4 % | +2,0 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, tous les marchés | 1405 | +0,058 % | 0,008 % | +0,060 % | +1,9 | +0,032 % | +0,8 | +9,3 % | +5,5 % | +2,3 | positive, sous la barre |
| Plage de l'or avant Londres, B, marge d'un écart achat-vente, marchés de la source | 623 | +0,085 % | 0,012 % | +0,056 % | +1,8 | +0,110 % | +2,0 | +11,7 % | +24,0 % | +2,8 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, contrôle : tout fermé à la clôture, DE40 | 762 | +0,033 % | 0,007 % | +0,031 % | +1,8 | +0,017 % | +0,6 | +7,8 % | +4,6 % | +2,3 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, achats gardés la nuit, position tenue jusqu'à la fin de séance, marchés de la source | 429 | +0,115 % | 0,008 % | +0,108 % | +1,8 | +0,056 % | +0,7 | +15,7 % | +8,4 % | +1,6 | positive, sous la barre |
| Zone de bruit : garder la nuit les achats encore ouverts à la clôture, achats gardés la nuit, marchés de la source | 585 | +0,062 % | 0,008 % | +0,054 % | +1,7 | +0,036 % | +0,8 | +10,6 % | +7,4 % | +1,8 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

1465 lignes de plus (lots réunis seulement, pas marché par marché), 1091 avec assez de jours pour être jugées. Double barre passée : 0. Retenues une fois le hasard mesuré : 0. Confirmées : 0.

## Cours à la minute

43 marchés. Sélection du 12/12/2024 au 13/04/2026, contrôle du 13/04/2026 au 12/12/2026. 14 techniques, 348 lignes mesurées, 199 avec assez de jours pour être jugées. Double barre passée : 0. Retenues une fois le hasard mesuré : 0. Confirmées : 0.

### La ligne principale de chaque technique (réglages et marchés de la source)

| Technique | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Plage de l'or avant Londres | 563 | +0,085 % | 0,010 % | +0,052 % | +1,4 | +0,137 % | +2,0 | +15,9 % | +31,9 % | +2,3 | positive, sous la barre |
| Veille d'annonce de la Fed, de 14 h à 14 h | 68 | +0,052 % | 0,009 % | +0,059 % | +0,6 | -0,049 % | -0,2 | +0,5 % | -0,4 % | +0,1 | trop peu de trades |
| RSI(2) de Connors en bougies de 30 minutes | 780 | +0,010 % | 0,008 % | +0,003 % | +0,4 | -0,002 % | -0,2 | +1,2 % | -0,9 % | +1,3 | ne tient pas |
| Indice américain de 1 h 30 à 3 h 30, heure de New York | 515 | +0,016 % | 0,008 % | +0,005 % | +0,4 | +0,013 % | +1,1 | +1,3 % | +3,5 % | +1,2 | positive, sous la barre |
| Gotobi : USD/JPY autour du fixing de Tokyo les jours multiples de 5 | 124 | +0,016 % | 0,007 % | +0,009 % | +0,4 | -0,015 % | -0,6 | +0,5 % | -1,0 % | +1,1 | ne tient pas |
| Indice européen acheté en fin de séance, vendu à l'ouverture | 516 | +0,041 % | 0,007 % | +0,017 % | +0,3 | -0,022 % | -0,5 | +4,3 % | -5,9 % | +0,3 | ne tient pas |
| Turtle Soup : la fausse cassure du plus bas de 20 jours | 902 | -0,013 % | 0,044 % | -0,015 % | -0,2 | -0,168 % | -1,6 | -0,2 % | -2,1 % | +0,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Trou de 9 h 30 : entrée au milieu du trou, objectif à 4 fois le risque (bougies d'une minute) | 415 | -0,012 % | 0,007 % | -0,005 % | -0,3 | -0,046 % | -3,4 | -1,0 % | -10,1 % | -1,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Trou de 9 h 30 : entrée au milieu du trou, objectif à 4 fois le risque (bougies de 5 minutes) | 218 | -0,028 % | 0,007 % | -0,016 % | -0,6 | -0,066 % | -1,8 | -1,6 % | -8,2 % | -1,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| Nuit avant l'emploi, l'ISM et le PIB | 66 | +0,005 % | 0,007 % | -0,081 % | -0,7 | +0,054 % | +0,4 | -2,6 % | +1,9 % | -0,3 | ne tient pas |
| Ether acheté à 11 h UTC, vendu en fin de journée | 730 | -0,046 % | 0,072 % | -0,173 % | -1,2 | -0,191 % | -1,2 | -63,2 % | -69,7 % | -0,1 | perd même sans frais |
| Tendance VWAP de Zarattini et Aziz : acheteur au-dessus du VWAP de la séance, vendeur dessous | 8477 | +0,003 % | 0,008 % | -0,004 % | -1,2 | -0,006 % | -1,2 | -17,0 % | -26,1 % | +0,9 | perd, mangée par les frais |
| Bandes VWAP à contre-pied : retour au VWAP depuis 2 écarts-types | 399 | -0,017 % | 0,007 % | -0,026 % | -1,6 | -0,017 % | -0,7 | -2,9 % | -1,4 % | -1,3 | perd même sans frais |
| Faux franchissement du plus haut ou du plus bas de la veille (or, Allemagne 40) | 586 | -0,011 % | 0,009 % | -0,081 % | -1,9 | +0,092 % | +1,2 | -11,8 % | +13,6 % | -0,1 | ne tient pas |

Aucune ligne ne passe la barre de sélection.

### Positives sur les deux périodes mais sous la barre (les douze premières)

| Technique, réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Gotobi : USD/JPY autour du fixing de Tokyo les jours multiples de 5, script : vente de 9 h 55 à 10 h 20, stop à 0,15 %, marchés de la source | 139 | +0,037 % | 0,007 % | +0,031 % | +2,9 | +0,027 % | +2,2 | +2,1 % | +1,9 % | +4,6 | positive, sous la barre |
| Plage de l'or avant Londres, A, première cassure seulement (non confirmé), marchés de la source | 395 | +0,136 % | 0,010 % | +0,097 % | +1,8 | +0,200 % | +2,2 | +20,5 % | +34,0 % | +2,6 | positive, sous la barre |
| Gotobi : USD/JPY autour du fixing de Tokyo les jours multiples de 5, vente de 9 h 55 à midi si l'achat gagnait à 9 h, marchés de la source | 62 | +0,029 % | 0,007 % | +0,033 % | +1,5 | +0,000 % | +0,0 | +1,0 % | +0,0 % | +1,8 | positive, sous la barre |
| Plage de l'or avant Londres, A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, marchés de la source | 563 | +0,085 % | 0,010 % | +0,052 % | +1,4 | +0,137 % | +2,0 | +15,9 % | +31,9 % | +2,3 | positive, sous la barre |
| RSI(2) de Connors en bougies de 30 minutes, version 2 : trois RSI(2) sous 10, stop 0,15 %, marchés de la source | 329 | +0,026 % | 0,008 % | +0,023 % | +1,2 | +0,007 % | +0,5 | +3,7 % | +1,2 % | +1,7 | positive, sous la barre |
| Indice américain de 1 h 30 à 3 h 30, heure de New York, 1 h 30 à 3 h 30, toutes les nuits, US100 | 516 | +0,025 % | 0,007 % | +0,015 % | +0,9 | +0,024 % | +1,1 | +3,8 % | +6,2 % | +1,6 | positive, sous la barre |
| Plage de l'or avant Londres, B, marge d'un écart achat-vente, marchés de la source | 437 | +0,101 % | 0,010 % | +0,038 % | +0,9 | +0,187 % | +2,9 | +8,1 % | +43,3 % | +2,5 | positive, sous la barre |
| Plage de l'or avant Londres, A, plage entre 0,15 et 0,85 % (non confirmé), marchés de la source | 491 | +0,059 % | 0,010 % | +0,031 % | +0,9 | +0,098 % | +1,4 | +8,5 % | +19,0 % | +1,6 | positive, sous la barre |
| Plage de l'or avant Londres, A, plage entre 0,15 et 0,85 % (non confirmé), matières premières | 727 | +0,070 % | 0,030 % | +0,029 % | +0,9 | +0,086 % | +1,2 | +6,3 % | +9,0 % | +2,0 | positive, sous la barre |
| Indice américain de 1 h 30 à 3 h 30, heure de New York, 1 h 30 à 3 h 30 après une séance en baisse (hypothèse), US100 | 241 | +0,035 % | 0,007 % | +0,023 % | +0,8 | +0,037 % | +1,2 | +2,6 % | +4,8 % | +1,4 | positive, sous la barre |
| Plage de l'or avant Londres, B (Pinjori) : plage de 3 h à 8 h, heure du serveur, marchés de la source | 438 | +0,096 % | 0,010 % | +0,030 % | +0,8 | +0,188 % | +3,0 | +6,5 % | +43,6 % | +2,4 | positive, sous la barre |
| Plage de l'or avant Londres, A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, matières premières | 851 | +0,071 % | 0,031 % | +0,024 % | +0,7 | +0,100 % | +1,5 | +6,0 % | +13,3 % | +2,1 | positive, sous la barre |

### Adaptations : la même règle gardée dans un seul contexte

619 lignes de plus (lots réunis seulement, pas marché par marché), 448 avec assez de jours pour être jugées. Double barre passée : 0. Retenues une fois le hasard mesuré : 0. Confirmées : 0.

## Contre-épreuve : les lignes confirmées, rejouées sur des marchés jamais regardés

Une règle qui ne gagne que sur les marchés où on l'a trouvée a de bonnes chances d'être un hasard. Chaque ligne confirmée sur les bougies journalières est rejouée ici, sans rien changer, sur les marchés hors univers de la même classe (d'autres cryptos, d'autres indices, d'autres devises, d'autres actions). Même lecture : sélection avant 2023, contrôle ensuite.

| Ligne confirmée dans l'univers, puis où elle est rejouée | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| VIX Stretches de Connors : acheter quand le VIX reste 5 % au-dessus de sa moyenne 10 jours, hypothèse maison : IBS « B » filtré par le VIX, US100 : aucun marché hors univers pour la rejouer | | | | | | | | | | | |
| VIX Stretches de Connors : acheter quand le VIX reste 5 % au-dessus de sa moyenne 10 jours, hypothèse maison : IBS « B » filtré par le VIX, tous les marchés : aucun marché hors univers pour la rejouer | | | | | | | | | | | |

## Les techniques, une par une

### RSI(2) de Connors

Source : Larry Connors et Cesar Alvarez, repris par StockCharts, Krueger, Bergs, Backtrex (https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/rsi-2). Krueger : +0,35 % net par trade sur 2000-2018, +0,48 % sur 2019-2026 dont 0,15 % de simple hausse de l'indice ; rien à la vente. Backtrex : positif par trade, très loin derrière l'indice gardé sans rien faire.

Règle codée : clôture au-dessus de la moyenne 200 jours et RSI(2) sous 10 : achat à la clôture, sortie à la première clôture au-dessus de la moyenne 5 jours, sans stop. Variantes des sources : seuil 5, exécution à l'ouverture suivante, limite de 10 jours, stop à 3 ATR(10), et le miroir à la vente sous la moyenne 200 jours.

Relecture de la source : règle et chiffres confirmés par quatre relectures ; le livre de Connors n'a pas été ouvert.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(2) sous 10, à la clôture, marchés de la source | 693 | +0,270 % | 0,019 % | +0,040 % | +0,2 | +0,251 % | +1,6 | +0,2 % | +2,5 % | +1,0 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, tous les marchés | 1654 | +0,441 % | 0,089 % | +0,172 % | +0,9 | +0,300 % | +1,4 | +1,0 % | +2,4 % | +0,2 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, matières premières | 239 | -0,076 % | 0,075 % | +0,031 % | +0,1 | -0,680 % | -1,5 | +0,1 % | -4,1 % | -1,2 | ne tient pas |
| RSI(2) sous 10, à la clôture, crypto | 137 | +1,221 % | 0,075 % | +1,027 % | +0,9 | +0,831 % | +1,9 | +6,1 % | +8,2 % | +0,8 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, devises | 180 | -0,036 % | 0,008 % | -0,144 % | -1,2 | -0,033 % | -0,3 | -0,6 % | -0,2 % | -0,5 | perd même sans frais |
| RSI(2) sous 10, à la clôture, actions | 405 | +0,985 % | 0,257 % | +0,463 % | +0,8 | +0,705 % | +1,2 | +1,6 % | +5,1 % | +0,0 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, marchés de la source | 372 | +0,366 % | 0,018 % | +0,143 % | +0,5 | +0,337 % | +1,9 | +0,4 % | +1,9 % | +1,2 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, tous les marchés | 857 | +0,628 % | 0,088 % | +0,427 % | +1,8 | +0,426 % | +1,5 | +1,2 % | +1,8 % | +1,3 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, matières premières | 134 | +0,405 % | 0,075 % | +0,347 % | +0,9 | +0,072 % | +0,1 | +0,9 % | +0,2 % | +0,3 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, crypto | 62 | +1,845 % | 0,075 % | +1,505 % | +1,5 | +1,580 % | +2,6 | +3,6 % | +7,6 % | +1,9 | trop peu de trades |
| RSI(2) sous 5, à la clôture, devises | 97 | +0,017 % | 0,008 % | +0,030 % | +0,2 | -0,138 % | -0,8 | +0,1 % | -0,5 % | +0,1 | ne tient pas |
| RSI(2) sous 5, à la clôture, actions | 192 | +1,208 % | 0,277 % | +1,164 % | +1,4 | +0,533 % | +0,7 | +2,0 % | +1,9 % | +0,5 | positive, sous la barre |
| sous 10, à l'ouverture suivante, marchés de la source | 693 | +0,244 % | 0,019 % | +0,008 % | +0,0 | +0,252 % | +1,7 | +0,0 % | +2,5 % | +0,8 | positive, sous la barre |
| sous 10, à l'ouverture suivante, tous les marchés | 1654 | +0,404 % | 0,089 % | +0,099 % | +0,5 | +0,316 % | +1,5 | +0,6 % | +2,6 % | +0,2 | positive, sous la barre |
| sous 10, à l'ouverture suivante, matières premières | 239 | -0,028 % | 0,075 % | +0,061 % | +0,2 | -0,591 % | -1,3 | +0,3 % | -3,5 % | -1,0 | ne tient pas |
| sous 10, à l'ouverture suivante, crypto | 137 | +1,220 % | 0,075 % | +1,026 % | +0,9 | +0,829 % | +1,9 | +6,1 % | +8,2 % | +0,8 | positive, sous la barre |
| sous 10, à l'ouverture suivante, devises | 180 | -0,038 % | 0,008 % | -0,151 % | -1,3 | -0,022 % | -0,2 | -0,6 % | -0,1 % | -0,6 | perd même sans frais |
| sous 10, à l'ouverture suivante, actions | 405 | +0,852 % | 0,257 % | +0,157 % | +0,2 | +0,722 % | +1,2 | +0,4 % | +5,2 % | +0,1 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), marchés de la source | 372 | +0,373 % | 0,018 % | +0,148 % | +0,5 | +0,372 % | +2,2 | +0,5 % | +2,1 % | +1,4 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), tous les marchés | 859 | +0,669 % | 0,089 % | +0,420 % | +1,8 | +0,536 % | +1,7 | +1,2 % | +2,3 % | +1,7 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), matières premières | 134 | +0,323 % | 0,075 % | +0,238 % | +0,7 | +0,048 % | +0,1 | +0,6 % | +0,2 % | +0,3 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), crypto | 62 | +1,844 % | 0,075 % | +1,504 % | +1,5 | +1,579 % | +2,6 | +3,6 % | +7,6 % | +1,9 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), devises | 98 | -0,006 % | 0,008 % | +0,016 % | +0,1 | -0,157 % | -0,8 | +0,0 % | -0,5 % | -0,1 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), actions | 193 | +1,443 % | 0,280 % | +1,232 % | +1,5 | +0,912 % | +0,9 | +2,0 % | +3,2 % | +1,0 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), marchés de la source | 731 | +0,168 % | 0,019 % | -0,056 % | -0,3 | +0,188 % | +1,1 | -0,4 % | +1,9 % | +0,5 | ne tient pas |
| sous 10, stop à 3 ATR(10), tous les marchés | 1738 | +0,255 % | 0,088 % | +0,050 % | +0,2 | +0,079 % | +0,3 | +0,4 % | +0,7 % | -0,6 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), matières premières | 251 | -0,251 % | 0,073 % | -0,004 % | -0,0 | -1,053 % | -1,9 | -0,0 % | -6,5 % | -1,5 | perd même sans frais |
| sous 10, stop à 3 ATR(10), crypto | 144 | +0,923 % | 0,075 % | +0,728 % | +0,6 | +0,579 % | +1,1 | +4,6 % | +6,0 % | +0,3 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), devises | 190 | -0,041 % | 0,008 % | -0,132 % | -1,2 | -0,042 % | -0,4 | -0,6 % | -0,3 % | -0,6 | perd même sans frais |
| sous 10, stop à 3 ATR(10), actions | 422 | +0,610 % | 0,258 % | +0,199 % | +0,3 | +0,267 % | +0,4 | +0,8 % | +2,0 % | -0,5 | positive, sous la barre |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, marchés de la source | 283 | -0,071 % | 0,022 % | +0,046 % | +0,1 | -0,927 % | -2,7 | +0,2 % | -1,4 % | +0,9 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, tous les marchés | 1038 | -0,353 % | 0,086 % | -0,092 % | -0,4 | -1,322 % | -2,2 | +0,6 % | -4,4 % | -0,1 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, matières premières | 212 | -0,184 % | 0,088 % | -0,716 % | -2,0 | +0,362 % | +0,7 | -3,1 % | +1,7 % | +0,3 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, crypto | 125 | -1,029 % | 0,075 % | -0,702 % | -0,6 | -1,689 % | -1,2 | -5,2 % | -11,0 % | -0,9 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, devises | 206 | +0,082 % | 0,008 % | +0,014 % | +0,1 | -0,021 % | -0,1 | +0,1 % | -0,1 % | +1,2 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, actions | 212 | -0,922 % | 0,253 % | +0,638 % | +0,8 | -3,285 % | -1,9 | +4,6 % | -10,2 % | -0,2 | ne tient pas |
| vente : RSI(2) au-dessus de 95, marchés de la source | 161 | +0,435 % | 0,023 % | +0,541 % | +1,3 | -0,346 % | -1,3 | +1,1 % | -0,3 % | +2,2 | ne tient pas |
| vente : RSI(2) au-dessus de 95, tous les marchés | 556 | -0,098 % | 0,086 % | +0,279 % | +0,8 | -1,345 % | -1,6 | +1,1 % | -2,3 % | +0,7 | ne tient pas |
| vente : RSI(2) au-dessus de 95, matières premières | 120 | +0,561 % | 0,090 % | +0,281 % | +0,6 | +0,689 % | +0,8 | +0,7 % | +1,5 % | +2,1 | positive, sous la barre |
| vente : RSI(2) au-dessus de 95, crypto | 70 | -2,069 % | 0,076 % | -2,940 % | -1,5 | -1,254 % | -0,8 | -10,9 % | -5,3 % | -1,6 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, devises | 96 | +0,263 % | 0,008 % | +0,177 % | +1,3 | +0,244 % | +1,5 | +0,5 % | +0,4 % | +2,6 | positive, sous la barre |
| vente : RSI(2) au-dessus de 95, actions | 109 | -0,664 % | 0,248 % | +1,916 % | +1,9 | -3,902 % | -1,7 | +4,4 % | -6,6 % | +0,1 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), US30 (un des trois meilleurs marchés à la sélection) | 68 | +0,427 % | 0,004 % | +0,398 % | +1,7 | +0,243 % | +0,9 | +1,9 % | +1,9 % | +1,7 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, US30 (un des trois meilleurs marchés à la sélection) | 68 | +0,466 % | 0,004 % | +0,390 % | +1,7 | +0,315 % | +1,2 | +1,8 % | +2,4 % | +1,8 | positive, sous la barre |
| sous 10, à l'ouverture suivante, NATURALGAS (un des trois meilleurs marchés à la sélection) | 56 | +0,667 % | 0,162 % | +1,200 % | +1,3 | -1,233 % | -0,8 | +5,7 % | -5,7 % | +0,4 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(2) sous 10, à la clôture, marchés de la source | 574 | +0,239 % | 0,043 % | +0,045 % | +0,2 | +0,134 % | +0,9 | +0,3 % | +1,2 % | +0,9 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, tous les marchés | 2536 | +0,400 % | 0,191 % | +0,125 % | +0,8 | +0,029 % | +0,1 | +0,3 % | +0,2 % | +1,2 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, matières premières | 206 | -0,059 % | 0,261 % | -0,112 % | -0,3 | -0,995 % | -1,7 | -0,8 % | -4,5 % | -0,6 | perd même sans frais |
| RSI(2) sous 10, à la clôture, crypto | 387 | +0,568 % | 0,501 % | -0,674 % | -0,5 | -0,015 % | -0,0 | -2,4 % | -0,1 % | +0,5 | perd, mangée par les frais |
| RSI(2) sous 10, à la clôture, devises | 458 | +0,084 % | 0,016 % | -0,031 % | -0,5 | +0,108 % | +0,9 | -0,2 % | +0,6 % | +1,6 | ne tient pas |
| RSI(2) sous 10, à la clôture, actions | 911 | +0,693 % | 0,224 % | +0,479 % | +2,2 | +0,150 % | +0,3 | +3,0 % | +1,1 % | +1,0 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, marchés de la source | 300 | +0,213 % | 0,045 % | -0,023 % | -0,1 | +0,156 % | +0,8 | -0,1 % | +0,7 % | +0,4 | ne tient pas |
| RSI(2) sous 5, à la clôture, tous les marchés | 1284 | +0,409 % | 0,190 % | +0,126 % | +0,5 | +0,050 % | +0,2 | +0,2 % | +0,2 % | +0,9 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, matières premières | 105 | -0,048 % | 0,268 % | -0,530 % | -0,8 | -0,209 % | -0,4 | -1,3 % | -0,5 % | -0,4 | perd même sans frais |
| RSI(2) sous 5, à la clôture, crypto | 186 | +1,208 % | 0,503 % | +0,281 % | +0,2 | +0,518 % | +0,7 | -0,3 % | +1,7 % | +1,4 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, devises | 218 | +0,041 % | 0,016 % | -0,022 % | -0,2 | -0,030 % | -0,2 | -0,1 % | -0,1 % | +0,5 | perd, mangée par les frais |
| RSI(2) sous 5, à la clôture, actions | 475 | +0,491 % | 0,223 % | +0,418 % | +1,4 | -0,251 % | -0,4 | +1,3 % | -1,0 % | +0,1 | ne tient pas |
| sous 10, à l'ouverture suivante, marchés de la source | 574 | +0,210 % | 0,043 % | +0,005 % | +0,0 | +0,139 % | +0,9 | +0,0 % | +1,3 % | +0,8 | positive, sous la barre |
| sous 10, à l'ouverture suivante, tous les marchés | 2536 | +0,341 % | 0,191 % | +0,078 % | +0,5 | -0,029 % | -0,1 | +0,2 % | -0,2 % | +1,0 | ne tient pas |
| sous 10, à l'ouverture suivante, matières premières | 206 | -0,024 % | 0,261 % | -0,072 % | -0,2 | -0,946 % | -1,6 | -0,6 % | -4,2 % | -0,5 | perd même sans frais |
| sous 10, à l'ouverture suivante, crypto | 387 | +0,574 % | 0,500 % | -0,672 % | -0,5 | -0,006 % | -0,0 | -2,4 % | -0,0 % | +0,6 | perd, mangée par les frais |
| sous 10, à l'ouverture suivante, devises | 458 | +0,082 % | 0,016 % | -0,033 % | -0,5 | +0,117 % | +1,0 | -0,2 % | +0,7 % | +1,5 | ne tient pas |
| sous 10, à l'ouverture suivante, actions | 911 | +0,536 % | 0,223 % | +0,371 % | +1,8 | -0,050 % | -0,1 | +2,6 % | -0,4 % | +0,7 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), marchés de la source | 300 | +0,237 % | 0,045 % | -0,023 % | -0,1 | +0,236 % | +1,3 | -0,1 % | +1,1 % | +0,7 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), tous les marchés | 1289 | +0,417 % | 0,193 % | +0,182 % | +0,8 | +0,016 % | +0,1 | +0,5 % | +0,1 % | +1,3 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), matières premières | 105 | -0,021 % | 0,268 % | -0,447 % | -0,7 | -0,248 % | -0,4 | -1,1 % | -0,6 % | -0,4 | perd même sans frais |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), crypto | 186 | +1,195 % | 0,502 % | +0,277 % | +0,2 | +0,507 % | +0,7 | -0,3 % | +1,7 % | +1,4 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), devises | 218 | +0,023 % | 0,016 % | -0,030 % | -0,3 | -0,054 % | -0,3 | -0,1 % | -0,1 % | +0,4 | perd, mangée par les frais |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), actions | 480 | +0,504 % | 0,231 % | +0,546 % | +1,9 | -0,369 % | -0,6 | +2,2 % | -1,5 % | +0,6 | ne tient pas |
| sous 10, stop à 3 ATR(10), marchés de la source | 604 | +0,220 % | 0,043 % | +0,100 % | +0,7 | +0,057 % | +0,3 | +0,6 % | +0,6 % | +1,3 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), tous les marchés | 2643 | +0,287 % | 0,190 % | +0,056 % | +0,3 | -0,107 % | -0,5 | -0,2 % | -0,8 % | +0,6 | ne tient pas |
| sous 10, stop à 3 ATR(10), matières premières | 213 | +0,081 % | 0,258 % | +0,059 % | +0,2 | -0,865 % | -1,8 | +0,1 % | -4,0 % | -0,2 | ne tient pas |
| sous 10, stop à 3 ATR(10), crypto | 399 | +0,135 % | 0,501 % | -1,013 % | -0,7 | -0,453 % | -0,7 | -3,4 % | -3,3 % | -0,2 | perd, mangée par les frais |
| sous 10, stop à 3 ATR(10), devises | 472 | +0,080 % | 0,016 % | -0,045 % | -0,7 | +0,132 % | +1,5 | -0,2 % | +0,8 % | +1,8 | ne tient pas |
| sous 10, stop à 3 ATR(10), actions | 955 | +0,541 % | 0,224 % | +0,289 % | +1,1 | +0,078 % | +0,2 | +1,8 % | +0,6 % | +0,7 | positive, sous la barre |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, marchés de la source | 310 | -0,081 % | 0,052 % | -0,018 % | -0,1 | -0,827 % | -1,9 | -0,1 % | -1,6 % | +0,3 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, tous les marchés | 2021 | -0,272 % | 0,265 % | -0,230 % | -0,8 | -1,038 % | -2,0 | -1,7 % | -5,4 % | -0,1 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, matières premières | 217 | +0,073 % | 0,300 % | -0,630 % | -1,7 | +0,260 % | +0,7 | -3,1 % | +1,4 % | +1,0 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, crypto | 592 | -0,954 % | 0,502 % | -1,098 % | -1,0 | -1,690 % | -1,8 | -5,6 % | -15,3 % | -1,2 | perd même sans frais |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, devises | 422 | +0,014 % | 0,017 % | -0,124 % | -1,2 | +0,004 % | +0,0 | -0,6 % | +0,0 % | +0,6 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, actions | 480 | +0,037 % | 0,314 % | +0,373 % | +0,8 | -1,251 % | -1,3 | +0,2 % | -4,7 % | +1,5 | ne tient pas |
| vente : RSI(2) au-dessus de 95, marchés de la source | 173 | -0,005 % | 0,053 % | +0,007 % | +0,0 | -0,483 % | -0,9 | +0,0 % | -0,6 % | +0,5 | ne tient pas |
| vente : RSI(2) au-dessus de 95, tous les marchés | 1086 | -0,194 % | 0,259 % | -0,018 % | -0,1 | -1,149 % | -1,7 | -0,4 % | -3,1 % | +0,1 | perd même sans frais |
| vente : RSI(2) au-dessus de 95, matières premières | 122 | +0,369 % | 0,268 % | -0,164 % | -0,4 | +0,408 % | +0,9 | -0,7 % | +1,1 % | +1,9 | ne tient pas |
| vente : RSI(2) au-dessus de 95, crypto | 303 | -1,142 % | 0,503 % | -1,113 % | -0,8 | -1,975 % | -1,8 | -2,7 % | -9,3 % | -1,2 | perd même sans frais |
| vente : RSI(2) au-dessus de 95, devises | 239 | +0,168 % | 0,017 % | +0,103 % | +0,7 | +0,042 % | +0,4 | +0,3 % | +0,1 % | +1,9 | positive, sous la barre |
| vente : RSI(2) au-dessus de 95, actions | 249 | +0,207 % | 0,334 % | +0,760 % | +1,3 | -1,449 % | -1,1 | +1,0 % | -2,8 % | +1,4 | ne tient pas |
| RSI(2) sous 10, à la clôture, MSFT (un des trois meilleurs marchés à la sélection) | 89 | +0,981 % | 0,103 % | +0,863 % | +3,3 | +0,545 % | +1,0 | +6,8 % | +3,6 % | +2,9 | positive, sous la barre |
| sous 10, à l'ouverture suivante, MSFT (un des trois meilleurs marchés à la sélection) | 89 | +0,849 % | 0,103 % | +0,735 % | +3,2 | +0,434 % | +0,8 | +5,8 % | +2,9 % | +2,8 | positive, sous la barre |
| RSI(2) sous 10, à la clôture, MU (un des trois meilleurs marchés à la sélection) | 74 | +1,851 % | 0,071 % | +1,526 % | +2,8 | +1,897 % | +1,8 | +8,7 % | +13,4 % | +2,1 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(2) sous 10, à la clôture, marchés de la source | 171 | +0,217 % | 0,013 % | -0,036 % | -0,1 | +0,214 % | +0,7 | -0,2 % | +2,4 % | +0,1 | ne tient pas |
| RSI(2) sous 10, à la clôture, tous les marchés | 425 | +0,599 % | 0,069 % | +0,713 % | +1,5 | -0,067 % | -0,2 | +3,7 % | -0,5 % | +0,8 | ne tient pas |
| RSI(2) sous 10, à la clôture, matières premières | 49 | -0,267 % | 0,081 % | +0,388 % | +0,6 | -2,009 % | -1,1 | +1,6 % | -9,1 % | -1,2 | trop peu de trades |
| RSI(2) sous 10, à la clôture, crypto | 39 | +1,582 % | 0,066 % | +1,348 % | +1,5 | +1,198 % | +1,2 | +10,5 % | +5,1 % | +1,9 | trop peu de trades |
| RSI(2) sous 10, à la clôture, devises | 39 | +0,035 % | 0,055 % | -0,073 % | -0,5 | -0,065 % | -0,7 | -0,3 % | -0,3 % | +0,3 | trop peu de trades |
| RSI(2) sous 10, à la clôture, actions | 127 | +1,318 % | 0,145 % | +1,639 % | +1,3 | -0,073 % | -0,1 | +8,5 % | -0,4 % | +1,0 | ne tient pas |
| RSI(2) sous 5, à la clôture, marchés de la source | 96 | +0,262 % | 0,013 % | -0,194 % | -0,3 | +0,507 % | +1,9 | -0,6 % | +3,1 % | +0,2 | trop peu de trades |
| RSI(2) sous 5, à la clôture, tous les marchés | 228 | +1,010 % | 0,067 % | +0,942 % | +1,5 | +0,656 % | +1,9 | +2,6 % | +2,5 % | +1,7 | positive, sous la barre |
| RSI(2) sous 5, à la clôture, matières premières | 27 | +1,781 % | 0,073 % | +2,886 % | +3,5 | -0,474 % | -0,3 | +6,1 % | -1,3 % | +0,9 | trop peu de trades |
| RSI(2) sous 5, à la clôture, crypto | 21 | +1,590 % | 0,063 % | +1,233 % | +1,1 | +1,827 % | n. d. | +5,6 % | +2,9 % | +1,5 | trop peu de trades |
| RSI(2) sous 5, à la clôture, devises | 20 | -0,071 % | 0,058 % | -0,115 % | -0,5 | -0,317 % | -1,7 | -0,2 % | -0,8 % | -0,5 | trop peu de trades |
| RSI(2) sous 5, à la clôture, actions | 64 | +1,955 % | 0,151 % | +1,798 % | +1,0 | +1,509 % | +1,4 | +4,4 % | +5,1 % | +1,5 | trop peu de trades |
| sous 10, à l'ouverture suivante, marchés de la source | 174 | +0,113 % | 0,013 % | -0,132 % | -0,3 | +0,167 % | +0,6 | -0,7 % | +1,9 % | -0,2 | ne tient pas |
| sous 10, à l'ouverture suivante, tous les marchés | 428 | +0,554 % | 0,068 % | +0,752 % | +1,7 | -0,164 % | -0,4 | +3,9 % | -1,2 % | +1,0 | ne tient pas |
| sous 10, à l'ouverture suivante, matières premières | 49 | -0,160 % | 0,084 % | +0,417 % | +0,6 | -1,712 % | -1,0 | +1,7 % | -7,7 % | -1,1 | trop peu de trades |
| sous 10, à l'ouverture suivante, crypto | 39 | +1,581 % | 0,066 % | +1,347 % | +1,4 | +1,197 % | +1,2 | +10,4 % | +5,1 % | +1,9 | trop peu de trades |
| sous 10, à l'ouverture suivante, devises | 39 | +0,050 % | 0,057 % | -0,073 % | -0,5 | -0,022 % | -0,2 | -0,3 % | -0,1 % | +0,4 | trop peu de trades |
| sous 10, à l'ouverture suivante, actions | 127 | +1,274 % | 0,143 % | +1,855 % | +1,5 | -0,499 % | -0,4 | +9,6 % | -2,9 % | +1,1 | ne tient pas |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), marchés de la source | 98 | +0,057 % | 0,013 % | -0,360 % | -0,5 | +0,317 % | +1,2 | -1,1 % | +2,0 % | -0,2 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), tous les marchés | 231 | +0,781 % | 0,067 % | +0,576 % | +0,9 | +0,705 % | +2,1 | +1,6 % | +2,8 % | +1,4 | positive, sous la barre |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), matières premières | 27 | +1,658 % | 0,073 % | +2,905 % | +3,5 | -0,783 % | -0,4 | +6,2 % | -2,1 % | +1,0 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), crypto | 21 | +1,588 % | 0,063 % | +1,231 % | +1,1 | +1,825 % | n. d. | +5,5 % | +2,9 % | +1,5 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), devises | 20 | -0,038 % | 0,063 % | -0,124 % | -0,5 | -0,205 % | -1,3 | -0,3 % | -0,5 % | -0,3 | trop peu de trades |
| sous 5, ouverture suivante, 10 jours au plus (Bergs), actions | 65 | +1,499 % | 0,150 % | +0,715 % | +0,4 | +2,095 % | +2,1 | +1,7 % | +7,3 % | +1,3 | trop peu de trades |
| sous 10, stop à 3 ATR(10), marchés de la source | 180 | +0,186 % | 0,013 % | +0,065 % | +0,2 | +0,068 % | +0,2 | +0,4 % | +0,8 % | +0,3 | positive, sous la barre |
| sous 10, stop à 3 ATR(10), tous les marchés | 448 | +0,431 % | 0,070 % | +0,642 % | +1,5 | -0,337 % | -0,7 | +3,5 % | -2,5 % | +0,6 | ne tient pas |
| sous 10, stop à 3 ATR(10), matières premières | 52 | -0,950 % | 0,077 % | +0,193 % | +0,2 | -3,384 % | -1,5 | +0,8 % | -17,1 % | -1,6 | trop peu de trades |
| sous 10, stop à 3 ATR(10), crypto | 40 | +1,179 % | 0,066 % | +0,869 % | +0,8 | +1,198 % | +1,2 | +7,0 % | +5,1 % | +1,2 | trop peu de trades |
| sous 10, stop à 3 ATR(10), devises | 40 | -0,055 % | 0,055 % | -0,156 % | -0,8 | -0,159 % | -0,9 | -0,7 % | -0,8 % | -0,2 | trop peu de trades |
| sous 10, stop à 3 ATR(10), actions | 136 | +1,208 % | 0,148 % | +1,600 % | +1,4 | -0,166 % | -0,1 | +8,6 % | -1,1 % | +1,1 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, marchés de la source | 23 | -1,321 % | 0,016 % | -0,677 % | -1,4 | -2,456 % | -1,1 | -0,6 % | -3,0 % | -0,8 | trop peu de trades |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, tous les marchés | 208 | +0,236 % | 0,115 % | -0,034 % | -0,0 | +0,221 % | +0,3 | -0,1 % | +1,0 % | +0,7 | ne tient pas |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, matières premières | 37 | +0,723 % | 0,100 % | +0,445 % | +0,6 | +0,667 % | +1,0 | +0,9 % | +3,5 % | +1,4 | trop peu de trades |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, crypto | 44 | -0,134 % | 0,101 % | -0,149 % | -0,1 | -0,321 % | -0,3 | -0,8 % | -3,8 % | -0,1 | trop peu de trades |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, devises | 28 | -0,047 % | 0,050 % | -0,058 % | -0,2 | -0,370 % | -1,0 | -0,2 % | -1,3 % | +0,4 | trop peu de trades |
| vente : RSI(2) au-dessus de 90 sous la moyenne 200 jours, actions | 76 | +0,789 % | 0,184 % | +0,093 % | +0,0 | +0,939 % | +0,6 | +0,2 % | +5,8 % | +0,8 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, marchés de la source | 13 | +0,012 % | 0,016 % | -0,415 % | -0,9 | +0,832 % | +1,1 | -0,3 % | +0,6 % | +1,0 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, tous les marchés | 97 | +0,695 % | 0,125 % | +0,361 % | +0,2 | +0,711 % | +0,6 | +0,4 % | +1,8 % | +0,9 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, matières premières | 17 | +1,809 % | 0,116 % | +0,668 % | +0,5 | +2,171 % | +1,9 | +0,5 % | +6,3 % | +2,6 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, crypto | 24 | +1,183 % | 0,101 % | -0,664 % | -0,2 | +1,955 % | +2,1 | -1,3 % | +16,6 % | +0,9 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, devises | 10 | +0,477 % | 0,057 % | +0,555 % | +2,3 | -0,085 % | -0,2 | +0,6 % | -0,1 % | +2,3 | trop peu de trades |
| vente : RSI(2) au-dessus de 95, actions | 33 | +0,102 % | 0,209 % | +1,217 % | +0,3 | -1,082 % | -0,7 | +1,2 % | -3,1 % | +0,3 | trop peu de trades |

### IBS : acheter une clôture dans le bas de la bougie

Source : Alexander Pagonidis (cité par Jonathan Kinlay), Quantitativo, script TradingView de Botnet101 (https://jonathankinlay.com/?p=2199). Pagonidis : +0,35 % le lendemain d'un IBS sous 0,2, -0,13 % après un IBS au-dessus de 0,8. Quantitativo sur le Nasdaq : +0,79 % par trade, 69 % de gagnants. Pandey et Joshi : le résultat s'inverse quand on exécute à l'ouverture suivante.

Règle codée : IBS = (clôture - bas) / (haut - bas). A : IBS sous 0,2, achat à la clôture, vente à la clôture suivante (et le miroir à la vente au-dessus de 0,8). B : tenu jusqu'à un IBS d'au moins 0,8. C (Quantitativo) : clôture sous le plus haut de 10 jours moins 2,5 fois l'amplitude moyenne de 25 jours et IBS sous 0,3, sortie quand la clôture dépasse le haut de la veille. D : RSI(3) sous 10 et IBS d'au plus 0,5, sortie au RSI(3) au-dessus de 40. A et C sont rejouées avec une exécution à l'ouverture suivante. Sans stop.

Relecture de la source : chiffres confirmés ; l'article de Pagonidis n'a été lu que de seconde main, l'étude de Pandey et Joshi est un travail d'étudiants sans frais.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A : IBS sous 0,2, un jour, marchés de la source | 4467 | +0,085 % | 0,020 % | +0,009 % | +0,2 | +0,082 % | +1,7 | +0,4 % | +3,9 % | +1,3 | positive, sous la barre |
| A : IBS sous 0,2, un jour, tous les marchés | 13045 | +0,143 % | 0,097 % | -0,001 % | -0,0 | +0,047 % | +0,6 | -2,5 % | +2,4 % | +1,4 | ne tient pas |
| A : IBS sous 0,2, un jour, matières premières | 2296 | +0,073 % | 0,082 % | -0,027 % | -0,4 | -0,036 % | -0,4 | -1,3 % | -1,9 % | +0,6 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, crypto | 937 | +0,344 % | 0,075 % | +0,271 % | +1,0 | +0,119 % | +0,5 | +14,6 % | +6,0 % | +1,4 | positive, sous la barre |
| A : IBS sous 0,2, un jour, devises | 1806 | -0,004 % | 0,008 % | -0,037 % | -2,0 | +0,004 % | +0,2 | -1,8 % | +0,2 % | -0,3 | ne tient pas |
| A : IBS sous 0,2, un jour, actions | 3539 | +0,284 % | 0,254 % | -0,053 % | -0,3 | +0,054 % | +0,3 | -10,4 % | +2,9 % | +0,9 | ne tient pas |
| A à la vente : IBS au-dessus de 0,8, marchés de la source | 6988 | +0,000 % | 0,020 % | -0,014 % | -0,4 | -0,047 % | -1,4 | -1,0 % | -3,4 % | +1,6 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, tous les marchés | 17285 | -0,012 % | 0,085 % | -0,089 % | -2,0 | -0,131 % | -2,4 | -7,1 % | -8,6 % | +2,1 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, matières premières | 2855 | +0,014 % | 0,078 % | -0,108 % | -1,8 | -0,032 % | -0,4 | -6,1 % | -2,1 % | +1,5 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, crypto | 1419 | +0,045 % | 0,075 % | +0,001 % | +0,0 | -0,082 % | -0,5 | +0,1 % | -5,5 % | +1,4 | ne tient pas |
| A à la vente : IBS au-dessus de 0,8, devises | 2126 | +0,002 % | 0,008 % | -0,013 % | -0,8 | -0,038 % | -2,0 | -0,8 % | -2,5 % | +0,4 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, actions | 3897 | -0,084 % | 0,254 % | -0,327 % | -2,7 | -0,350 % | -2,3 | -17,7 % | -20,1 % | +1,4 | perd même sans frais |
| A exécutée à l'ouverture suivante, marchés de la source | 4470 | +0,095 % | 0,020 % | +0,021 % | +0,4 | +0,090 % | +1,8 | +1,0 % | +4,2 % | +1,4 | positive, sous la barre |
| A exécutée à l'ouverture suivante, tous les marchés | 13049 | +0,120 % | 0,097 % | -0,032 % | -0,5 | +0,037 % | +0,5 | -4,6 % | +1,9 % | +0,9 | ne tient pas |
| A exécutée à l'ouverture suivante, matières premières | 2296 | +0,016 % | 0,082 % | -0,095 % | -1,3 | -0,075 % | -0,9 | -4,4 % | -3,9 % | -0,4 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, crypto | 937 | +0,344 % | 0,075 % | +0,277 % | +1,0 | +0,112 % | +0,5 | +15,0 % | +5,7 % | +1,4 | positive, sous la barre |
| A exécutée à l'ouverture suivante, devises | 1807 | -0,010 % | 0,008 % | -0,044 % | -2,4 | +0,002 % | +0,1 | -2,2 % | +0,1 % | -0,6 | ne tient pas |
| A exécutée à l'ouverture suivante, actions | 3539 | +0,228 % | 0,254 % | -0,148 % | -0,9 | +0,038 % | +0,3 | -16,1 % | +2,0 % | +0,4 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, marchés de la source | 2733 | +0,264 % | 0,020 % | +0,131 % | +1,3 | +0,153 % | +1,7 | +3,7 % | +4,4 % | +1,8 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, tous les marchés | 7446 | +0,412 % | 0,093 % | +0,134 % | +1,1 | +0,319 % | +2,1 | +1,9 % | +9,1 % | +1,1 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, matières premières | 1236 | +0,240 % | 0,082 % | +0,048 % | +0,3 | +0,097 % | +0,4 | +1,2 % | +2,7 % | +0,4 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, crypto | 584 | +0,482 % | 0,075 % | +0,128 % | +0,2 | +0,139 % | +0,3 | +4,4 % | +4,2 % | +0,3 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, devises | 972 | +0,018 % | 0,008 % | -0,084 % | -1,6 | +0,045 % | +0,8 | -2,2 % | +1,3 % | +0,6 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, actions | 1921 | +0,910 % | 0,251 % | +0,340 % | +1,1 | +0,748 % | +2,0 | +1,3 % | +21,2 % | +0,5 | positive, sous la barre |
| C : Quantitativo, marchés de la source | 985 | +0,386 % | 0,021 % | +0,098 % | +0,4 | +0,557 % | +3,1 | +1,1 % | +5,1 % | +1,0 | positive, sous la barre |
| C : Quantitativo, tous les marchés | 2968 | +0,525 % | 0,100 % | +0,150 % | +0,6 | +0,528 % | +2,1 | +1,5 % | +5,8 % | +1,0 | positive, sous la barre |
| C : Quantitativo, matières premières | 553 | +0,296 % | 0,081 % | -0,150 % | -0,5 | +0,565 % | +1,6 | -1,6 % | +7,2 % | +0,4 | ne tient pas |
| C : Quantitativo, crypto | 239 | +1,107 % | 0,075 % | +1,229 % | +1,4 | +0,057 % | +0,1 | +16,6 % | +0,8 % | +1,2 | positive, sous la barre |
| C : Quantitativo, devises | 369 | -0,061 % | 0,008 % | -0,156 % | -1,7 | -0,077 % | -0,8 | -1,6 % | -0,8 % | -0,9 | perd même sans frais |
| C : Quantitativo, actions | 822 | +0,939 % | 0,255 % | +0,312 % | +0,6 | +0,810 % | +1,4 | +1,0 % | +9,4 % | +0,4 | positive, sous la barre |
| C exécutée à l'ouverture suivante, marchés de la source | 985 | +0,359 % | 0,021 % | +0,083 % | +0,3 | +0,506 % | +2,9 | +0,9 % | +4,6 % | +0,9 | positive, sous la barre |
| C exécutée à l'ouverture suivante, tous les marchés | 2968 | +0,525 % | 0,100 % | +0,172 % | +0,7 | +0,491 % | +2,2 | +2,4 % | +5,4 % | +1,0 | positive, sous la barre |
| C exécutée à l'ouverture suivante, matières premières | 553 | +0,316 % | 0,081 % | -0,101 % | -0,3 | +0,532 % | +1,5 | -1,1 % | +6,7 % | +0,5 | ne tient pas |
| C exécutée à l'ouverture suivante, crypto | 239 | +1,094 % | 0,075 % | +1,208 % | +1,4 | +0,056 % | +0,1 | +16,3 % | +0,7 % | +1,2 | positive, sous la barre |
| C exécutée à l'ouverture suivante, devises | 369 | -0,063 % | 0,008 % | -0,162 % | -1,8 | -0,065 % | -0,7 | -1,7 % | -0,6 % | -0,9 | perd même sans frais |
| C exécutée à l'ouverture suivante, actions | 822 | +0,962 % | 0,255 % | +0,400 % | +0,8 | +0,757 % | +1,3 | +3,8 % | +8,8 % | +0,4 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, marchés de la source | 474 | +0,515 % | 0,021 % | +0,208 % | +0,6 | +0,807 % | +3,2 | +1,1 % | +3,8 % | +1,5 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, tous les marchés | 1362 | +0,486 % | 0,089 % | +0,093 % | +0,4 | +0,635 % | +1,6 | +0,3 % | +3,1 % | +1,2 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, matières premières | 246 | +0,122 % | 0,079 % | -0,308 % | -1,0 | +0,480 % | +1,0 | -1,6 % | +2,4 % | -0,3 | ne tient pas |
| D : RSI(3) sous 10 et IBS sous 0,5, crypto | 125 | -0,089 % | 0,075 % | -0,208 % | -0,1 | -0,756 % | -0,7 | -1,5 % | -4,9 % | -0,4 | perd même sans frais |
| D : RSI(3) sous 10 et IBS sous 0,5, devises | 215 | +0,148 % | 0,008 % | +0,105 % | +1,0 | +0,074 % | +0,6 | +0,7 % | +0,4 % | +2,1 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, actions | 302 | +1,216 % | 0,269 % | +0,405 % | +0,6 | +1,278 % | +1,3 | +0,9 % | +5,8 % | +1,2 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, US100 (un des trois meilleurs marchés à la sélection) | 368 | +0,572 % | 0,006 % | +0,506 % | +3,5 | +0,413 % | +2,8 | +15,7 % | +12,4 % | +3,5 | pas confirmée |
| B : tenu jusqu'à un IBS de 0,8, NVDA (un des trois meilleurs marchés à la sélection) | 252 | +1,312 % | 0,091 % | +1,510 % | +3,0 | +0,684 % | +1,5 | +49,2 % | +21,3 % | +1,4 | positive, sous la barre |
| A : IBS sous 0,2, un jour, US100 (un des trois meilleurs marchés à la sélection) | 561 | +0,262 % | 0,006 % | +0,229 % | +2,9 | +0,211 % | +2,3 | +10,6 % | +10,1 % | +3,2 | positive, sous la barre |
| C : Quantitativo, crypto, marché agité (adaptation retenue) | 87 | +3,563 % | 0,076 % | +5,264 % | +4,1 | +1,159 % | +1,4 | +23,2 % | +6,3 % | +3,5 | pas confirmée |
| C exécutée à l'ouverture suivante, crypto, marché agité (adaptation retenue) | 103 | +2,686 % | 0,076 % | +4,694 % | +4,3 | -0,203 % | -0,2 | +24,9 % | -1,3 % | +2,3 | pas confirmée |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A : IBS sous 0,2, un jour, marchés de la source | 4147 | +0,042 % | 0,046 % | -0,052 % | -1,2 | +0,001 % | +0,0 | -2,6 % | +0,0 % | +0,5 | ne tient pas |
| A : IBS sous 0,2, un jour, tous les marchés | 21737 | +0,126 % | 0,226 % | -0,108 % | -1,9 | -0,174 % | -2,3 | -12,8 % | -9,1 % | +1,5 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, matières premières | 2067 | +0,133 % | 0,275 % | -0,209 % | -2,4 | -0,092 % | -1,0 | -9,7 % | -4,6 % | +1,6 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, crypto | 4270 | +0,144 % | 0,500 % | -0,344 % | -1,4 | -0,476 % | -2,6 | -29,9 % | -28,9 % | +0,5 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, devises | 4254 | -0,003 % | 0,017 % | -0,029 % | -2,2 | -0,036 % | -2,0 | -1,5 % | -1,8 % | -0,3 | perd même sans frais |
| A : IBS sous 0,2, un jour, actions | 6999 | +0,240 % | 0,277 % | -0,065 % | -0,8 | -0,081 % | -0,7 | -12,1 % | -4,1 % | +1,9 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, marchés de la source | 5919 | +0,007 % | 0,044 % | -0,035 % | -1,1 | -0,060 % | -1,7 | -2,4 % | -4,3 % | +1,6 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, tous les marchés | 26389 | -0,024 % | 0,210 % | -0,172 % | -3,6 | -0,346 % | -5,7 | -18,0 % | -22,1 % | +1,1 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, matières premières | 2503 | +0,027 % | 0,272 % | -0,318 % | -5,3 | -0,157 % | -1,7 | -18,4 % | -8,7 % | +1,3 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, crypto | 5071 | -0,092 % | 0,500 % | -0,446 % | -2,0 | -0,700 % | -4,4 | -40,7 % | -51,7 % | -0,0 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, devises | 4565 | +0,011 % | 0,016 % | -0,026 % | -1,9 | -0,015 % | -1,0 | -1,4 % | -0,9 % | +1,3 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, actions | 8331 | -0,040 % | 0,240 % | -0,197 % | -3,0 | -0,429 % | -4,6 | -17,6 % | -24,6 % | +1,4 | perd même sans frais |
| A exécutée à l'ouverture suivante, marchés de la source | 4152 | +0,048 % | 0,046 % | -0,043 % | -0,8 | -0,003 % | -0,1 | -2,1 % | -0,1 % | +0,6 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, tous les marchés | 21743 | +0,113 % | 0,226 % | -0,120 % | -1,9 | -0,185 % | -2,6 | -13,4 % | -9,7 % | +1,2 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, matières premières | 2067 | +0,077 % | 0,275 % | -0,279 % | -3,3 | -0,122 % | -1,3 | -12,6 % | -6,1 % | +0,7 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, crypto | 4270 | +0,134 % | 0,500 % | -0,366 % | -1,5 | -0,476 % | -2,6 | -31,8 % | -28,9 % | +0,4 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, devises | 4255 | -0,011 % | 0,017 % | -0,037 % | -2,7 | -0,043 % | -2,4 | -1,9 % | -2,1 % | -1,0 | perd même sans frais |
| A exécutée à l'ouverture suivante, actions | 6999 | +0,224 % | 0,277 % | -0,074 % | -0,8 | -0,104 % | -1,0 | -11,6 % | -5,3 % | +1,7 | perd, mangée par les frais |
| B : tenu jusqu'à un IBS de 0,8, marchés de la source | 2403 | +0,082 % | 0,045 % | -0,148 % | -1,4 | +0,068 % | +0,7 | -4,2 % | +2,0 % | -0,2 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, tous les marchés | 12073 | +0,247 % | 0,221 % | -0,087 % | -0,7 | -0,165 % | -1,0 | -8,0 % | -4,8 % | -0,0 | perd, mangée par les frais |
| B : tenu jusqu'à un IBS de 0,8, matières premières | 1115 | +0,233 % | 0,266 % | -0,154 % | -0,7 | -0,104 % | -0,4 | -4,3 % | -2,8 % | +0,6 | perd, mangée par les frais |
| B : tenu jusqu'à un IBS de 0,8, crypto | 2480 | +0,001 % | 0,500 % | -0,651 % | -1,2 | -0,892 % | -2,2 | -22,5 % | -31,5 % | -1,2 | perd, mangée par les frais |
| B : tenu jusqu'à un IBS de 0,8, devises | 2176 | +0,036 % | 0,017 % | -0,052 % | -1,4 | -0,002 % | -0,0 | -1,3 % | -0,0 % | +1,2 | perd, mangée par les frais |
| B : tenu jusqu'à un IBS de 0,8, actions | 3899 | +0,627 % | 0,255 % | +0,190 % | +1,1 | +0,338 % | +1,4 | -3,7 % | +8,9 % | +1,5 | positive, sous la barre |
| C : Quantitativo, marchés de la source | 1000 | +0,319 % | 0,048 % | +0,028 % | +0,1 | +0,418 % | +2,5 | +0,4 % | +4,4 % | +1,3 | positive, sous la barre |
| C : Quantitativo, tous les marchés | 5000 | +0,591 % | 0,231 % | +0,188 % | +0,9 | +0,209 % | +0,8 | +2,4 % | +2,5 % | +2,3 | positive, sous la barre |
| C : Quantitativo, matières premières | 470 | +0,176 % | 0,276 % | -0,497 % | -1,3 | +0,197 % | +0,6 | -4,4 % | +2,4 % | +0,2 | ne tient pas |
| C : Quantitativo, crypto | 1009 | +1,159 % | 0,503 % | +0,778 % | +0,8 | -0,009 % | -0,0 | +7,1 % | -0,1 % | +1,6 | ne tient pas |
| C : Quantitativo, devises | 876 | +0,023 % | 0,017 % | -0,072 % | -1,1 | -0,018 % | -0,2 | -0,8 % | -0,2 % | +0,4 | perd, mangée par les frais |
| C : Quantitativo, actions | 1645 | +0,829 % | 0,277 % | +0,382 % | +1,4 | +0,440 % | +1,0 | +3,6 % | +5,0 % | +1,7 | positive, sous la barre |
| C exécutée à l'ouverture suivante, marchés de la source | 1000 | +0,301 % | 0,047 % | +0,016 % | +0,1 | +0,394 % | +2,4 | +0,2 % | +4,1 % | +1,1 | positive, sous la barre |
| C exécutée à l'ouverture suivante, tous les marchés | 5000 | +0,591 % | 0,231 % | +0,210 % | +1,0 | +0,178 % | +0,7 | +3,0 % | +2,1 % | +2,3 | positive, sous la barre |
| C exécutée à l'ouverture suivante, matières premières | 470 | +0,062 % | 0,276 % | -0,633 % | -1,6 | +0,119 % | +0,3 | -5,6 % | +1,4 % | -0,2 | ne tient pas |
| C exécutée à l'ouverture suivante, crypto | 1009 | +1,145 % | 0,503 % | +0,738 % | +0,8 | -0,006 % | -0,0 | +6,7 % | -0,1 % | +1,6 | ne tient pas |
| C exécutée à l'ouverture suivante, devises | 876 | +0,015 % | 0,017 % | -0,085 % | -1,3 | -0,017 % | -0,2 | -0,9 % | -0,2 % | +0,2 | perd, mangée par les frais |
| C exécutée à l'ouverture suivante, actions | 1645 | +0,887 % | 0,277 % | +0,512 % | +1,7 | +0,372 % | +0,9 | +6,5 % | +4,2 % | +1,9 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, marchés de la source | 411 | +0,336 % | 0,046 % | +0,020 % | +0,1 | +0,539 % | +2,8 | +0,1 % | +2,5 % | +0,9 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, tous les marchés | 2311 | +0,377 % | 0,234 % | -0,083 % | -0,4 | +0,151 % | +0,5 | -0,4 % | +0,8 % | +1,1 | ne tient pas |
| D : RSI(3) sous 10 et IBS sous 0,5, matières premières | 227 | -0,113 % | 0,304 % | -0,781 % | -1,5 | -0,087 % | -0,2 | -3,5 % | -0,5 % | -0,6 | perd même sans frais |
| D : RSI(3) sous 10 et IBS sous 0,5, crypto | 541 | +0,733 % | 0,502 % | -0,051 % | -0,0 | -0,006 % | -0,0 | +4,2 % | -0,0 % | +0,8 | perd, mangée par les frais |
| D : RSI(3) sous 10 et IBS sous 0,5, devises | 472 | +0,016 % | 0,017 % | -0,028 % | -0,4 | -0,102 % | -1,0 | -0,2 % | -0,5 % | +0,3 | perd, mangée par les frais |
| D : RSI(3) sous 10 et IBS sous 0,5, actions | 660 | +0,535 % | 0,262 % | +0,021 % | +0,1 | +0,359 % | +0,6 | -3,5 % | +1,7 % | +0,9 | positive, sous la barre |
| C exécutée à l'ouverture suivante, MSFT (un des trois meilleurs marchés à la sélection) | 128 | +0,954 % | 0,103 % | +1,087 % | +4,0 | -0,028 % | -0,0 | +11,6 % | -0,3 % | +2,6 | pas confirmée |
| B : tenu jusqu'à un IBS de 0,8, MSFT (un des trois meilleurs marchés à la sélection) | 347 | +0,799 % | 0,103 % | +0,777 % | +3,9 | +0,091 % | +0,2 | +24,1 % | +2,3 % | +2,9 | pas confirmée |
| C : Quantitativo, MSFT (un des trois meilleurs marchés à la sélection) | 128 | +1,129 % | 0,103 % | +1,314 % | +3,9 | +0,046 % | +0,1 | +14,1 % | +0,5 % | +2,9 | pas confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A : IBS sous 0,2, un jour, marchés de la source | 1152 | +0,068 % | 0,016 % | -0,003 % | -0,0 | +0,066 % | +0,7 | -0,1 % | +3,5 % | +0,3 | ne tient pas |
| A : IBS sous 0,2, un jour, tous les marchés | 3722 | +0,145 % | 0,105 % | +0,001 % | +0,0 | +0,027 % | +0,2 | +0,0 % | +1,5 % | +0,8 | positive, sous la barre |
| A : IBS sous 0,2, un jour, matières premières | 576 | +0,170 % | 0,104 % | +0,118 % | +1,0 | -0,103 % | -0,5 | +5,7 % | -5,2 % | +1,0 | ne tient pas |
| A : IBS sous 0,2, un jour, crypto | 292 | +0,057 % | 0,101 % | -0,083 % | -0,3 | -0,145 % | -0,3 | -3,8 % | -8,2 % | +0,2 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, devises | 422 | +0,010 % | 0,053 % | -0,048 % | -1,4 | -0,065 % | -2,1 | -2,2 % | -3,4 % | +0,3 | perd, mangée par les frais |
| A : IBS sous 0,2, un jour, actions | 1280 | +0,267 % | 0,204 % | -0,015 % | -0,1 | +0,119 % | +0,4 | -0,8 % | +7,0 % | +0,6 | ne tient pas |
| A à la vente : IBS au-dessus de 0,8, marchés de la source | 1590 | -0,077 % | 0,015 % | -0,100 % | -2,2 | -0,094 % | -1,3 | -7,2 % | -5,5 % | -0,7 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, tous les marchés | 4751 | -0,058 % | 0,087 % | -0,175 % | -2,4 | -0,096 % | -0,7 | -11,9 % | -5,6 % | +0,8 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, matières premières | 790 | +0,032 % | 0,089 % | -0,100 % | -1,0 | -0,002 % | -0,0 | -7,1 % | -0,1 % | +1,5 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, crypto | 449 | -0,011 % | 0,106 % | -0,116 % | -0,6 | -0,120 % | -0,4 | -9,2 % | -8,5 % | +0,2 | perd même sans frais |
| A à la vente : IBS au-dessus de 0,8, devises | 591 | +0,012 % | 0,050 % | -0,064 % | -2,2 | -0,031 % | -1,0 | -4,5 % | -1,9 % | +1,0 | perd, mangée par les frais |
| A à la vente : IBS au-dessus de 0,8, actions | 1331 | -0,137 % | 0,183 % | -0,380 % | -2,0 | -0,174 % | -0,5 | -22,4 % | -9,1 % | +0,6 | perd même sans frais |
| A exécutée à l'ouverture suivante, marchés de la source | 1156 | +0,076 % | 0,016 % | +0,023 % | +0,3 | +0,039 % | +0,4 | +1,1 % | +2,1 % | +0,4 | positive, sous la barre |
| A exécutée à l'ouverture suivante, tous les marchés | 3735 | +0,128 % | 0,104 % | +0,001 % | +0,0 | -0,022 % | -0,2 | +0,1 % | -1,2 % | +0,6 | ne tient pas |
| A exécutée à l'ouverture suivante, matières premières | 578 | +0,120 % | 0,103 % | +0,069 % | +0,6 | -0,153 % | -0,6 | +3,3 % | -7,8 % | +0,5 | ne tient pas |
| A exécutée à l'ouverture suivante, crypto | 292 | +0,058 % | 0,101 % | -0,082 % | -0,3 | -0,145 % | -0,3 | -3,8 % | -8,2 % | +0,2 | perd, mangée par les frais |
| A exécutée à l'ouverture suivante, devises | 422 | -0,001 % | 0,052 % | -0,057 % | -1,7 | -0,076 % | -2,3 | -2,6 % | -4,0 % | -0,1 | perd même sans frais |
| A exécutée à l'ouverture suivante, actions | 1287 | +0,237 % | 0,202 % | -0,012 % | -0,0 | +0,026 % | +0,1 | -0,6 % | +1,5 % | +0,5 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, marchés de la source | 647 | +0,226 % | 0,016 % | +0,058 % | +0,5 | +0,154 % | +0,6 | +1,6 % | +4,1 % | +0,1 | positive, sous la barre |
| B : tenu jusqu'à un IBS de 0,8, tous les marchés | 2053 | +0,313 % | 0,098 % | +0,239 % | +1,0 | -0,249 % | -0,7 | +6,8 % | -6,6 % | -0,2 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, matières premières | 324 | +0,256 % | 0,097 % | +0,279 % | +0,9 | -0,382 % | -0,6 | +7,9 % | -10,1 % | -0,1 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, crypto | 193 | +0,092 % | 0,106 % | +0,156 % | +0,3 | -1,205 % | -1,2 | +5,1 % | -39,8 % | +0,0 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, devises | 242 | +0,061 % | 0,053 % | +0,015 % | +0,2 | -0,158 % | -1,6 | +0,4 % | -3,8 % | +0,9 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, actions | 647 | +0,590 % | 0,195 % | +0,514 % | +0,8 | -0,313 % | -0,4 | +14,3 % | -8,4 % | -0,3 | ne tient pas |
| C : Quantitativo, marchés de la source | 302 | +0,519 % | 0,016 % | +0,266 % | +1,1 | +0,569 % | +1,9 | +3,0 % | +9,4 % | +1,2 | positive, sous la barre |
| C : Quantitativo, tous les marchés | 967 | +0,875 % | 0,104 % | +0,789 % | +2,4 | +0,398 % | +1,0 | +9,5 % | +6,3 % | +2,1 | positive, sous la barre |
| C : Quantitativo, matières premières | 144 | +0,828 % | 0,097 % | +0,472 % | +0,9 | +0,858 % | +1,3 | +5,0 % | +13,7 % | +1,1 | positive, sous la barre |
| C : Quantitativo, crypto | 80 | +0,404 % | 0,097 % | +1,604 % | +2,1 | -3,565 % | -1,1 | +22,1 % | -47,4 % | +0,6 | ne tient pas |
| C : Quantitativo, devises | 90 | +0,155 % | 0,053 % | +0,073 % | +0,5 | -0,006 % | -0,0 | +0,7 % | -0,1 % | +1,1 | ne tient pas |
| C : Quantitativo, actions | 351 | +1,492 % | 0,199 % | +1,311 % | +1,6 | +0,898 % | +1,2 | +18,4 % | +15,3 % | +1,5 | positive, sous la barre |
| C exécutée à l'ouverture suivante, marchés de la source | 303 | +0,525 % | 0,016 % | +0,350 % | +1,4 | +0,461 % | +1,5 | +3,9 % | +7,7 % | +1,2 | positive, sous la barre |
| C exécutée à l'ouverture suivante, tous les marchés | 968 | +0,829 % | 0,104 % | +0,831 % | +2,4 | +0,214 % | +0,5 | +10,0 % | +3,4 % | +1,8 | positive, sous la barre |
| C exécutée à l'ouverture suivante, matières premières | 144 | +0,800 % | 0,097 % | +0,443 % | +0,8 | +0,836 % | +1,2 | +4,7 % | +13,3 % | +1,1 | positive, sous la barre |
| C exécutée à l'ouverture suivante, crypto | 80 | +0,404 % | 0,097 % | +1,604 % | +2,1 | -3,564 % | -1,1 | +22,1 % | -47,4 % | +0,6 | ne tient pas |
| C exécutée à l'ouverture suivante, devises | 90 | +0,154 % | 0,055 % | +0,059 % | +0,4 | +0,012 % | +0,1 | +0,6 % | +0,1 % | +1,1 | positive, sous la barre |
| C exécutée à l'ouverture suivante, actions | 351 | +1,372 % | 0,197 % | +1,372 % | +1,5 | +0,473 % | +0,5 | +19,2 % | +8,0 % | +1,2 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, marchés de la source | 106 | +0,990 % | 0,014 % | +0,877 % | +2,0 | +0,890 % | +3,2 | +3,5 % | +5,0 % | +3,1 | trop peu de trades |
| D : RSI(3) sous 10 et IBS sous 0,5, tous les marchés | 352 | +0,819 % | 0,095 % | +0,730 % | +1,4 | +0,408 % | +0,6 | +3,2 % | +2,4 % | +1,5 | positive, sous la barre |
| D : RSI(3) sous 10 et IBS sous 0,5, matières premières | 48 | +1,325 % | 0,093 % | +1,458 % | +1,9 | +0,600 % | +0,4 | +5,7 % | +2,7 % | +1,1 | trop peu de trades |
| D : RSI(3) sous 10 et IBS sous 0,5, crypto | 51 | +0,505 % | 0,107 % | +1,999 % | +2,3 | -4,667 % | -1,8 | +18,5 % | -34,8 % | +0,8 | trop peu de trades |
| D : RSI(3) sous 10 et IBS sous 0,5, devises | 41 | +0,062 % | 0,050 % | +0,059 % | +0,2 | -0,148 % | -0,6 | +0,2 % | -1,0 % | +0,1 | trop peu de trades |
| D : RSI(3) sous 10 et IBS sous 0,5, actions | 106 | +0,862 % | 0,187 % | -0,304 % | -0,2 | +1,728 % | +1,3 | -1,2 % | +10,2 % | +0,5 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, SHOP (un des trois meilleurs marchés à la sélection) | 86 | +1,423 % | 0,214 % | +1,911 % | +3,2 | -0,833 % | -0,7 | +57,4 % | -23,2 % | +1,2 | ne tient pas |
| C : Quantitativo, MSTR (un des trois meilleurs marchés à la sélection) | 44 | +2,871 % | 0,295 % | +5,011 % | +2,7 | -3,721 % | -1,1 | +77,8 % | -51,9 % | +1,9 | ne tient pas |
| B : tenu jusqu'à un IBS de 0,8, PLTR (un des trois meilleurs marchés à la sélection) | 79 | +2,296 % | 0,225 % | +2,862 % | +2,6 | -0,130 % | -0,1 | +78,8 % | -3,3 % | +1,0 | ne tient pas |

### IBS entre indices : acheter le plus faible, vendre le plus fort

Source : Aditya Pandey et Kunal Joshi (NYU Stern, arXiv 2306.12434) (https://arxiv.org/html/2306.12434v1). Sharpe de 2,9 à 3,9 de clôture à clôture sur 15 ETF de pays (2009-2019), sans frais ; -0,25 d'ouverture à ouverture.

Règle codée : chaque jour à la clôture, parmi les quatre indices américains puis parmi les quatre européens : achat de celui dont l'IBS est le plus bas, vente de celui dont l'IBS est le plus haut, sortie à la clôture suivante.

Relecture de la source : prépublication non relue par des pairs, tableau incohérent relevé par la relecture.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| le plus bas contre le plus haut, marchés de la source | 12172 | +0,030 % | 0,020 % | -0,009 % | -1,4 | -0,006 % | -0,7 | -1,2 % | -0,8 % | +5,7 | perd, mangée par les frais |
| le plus bas contre le plus haut, DE40 (un des trois meilleurs marchés à la sélection) | 1865 | +0,143 % | 0,032 % | +0,094 % | +2,7 | +0,089 % | +2,1 | +15,4 % | +12,3 % | +5,0 | positive, sous la barre |
| le plus bas contre le plus haut, US30 (un des trois meilleurs marchés à la sélection) | 1560 | +0,056 % | 0,004 % | +0,060 % | +1,6 | -0,016 % | -0,5 | +7,5 % | -2,2 % | +2,1 | ne tient pas |
| le plus bas contre le plus haut, FR40 (un des trois meilleurs marchés à la sélection) | 1373 | +0,039 % | 0,016 % | -0,006 % | -0,1 | +0,024 % | +0,5 | -0,6 % | +3,2 % | +1,1 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| le plus bas contre le plus haut, marchés de la source | 3008 | +0,001 % | 0,015 % | -0,027 % | -2,2 | -0,045 % | -2,6 | -3,5 % | -5,7 % | +0,3 | perd, mangée par les frais |
| le plus bas contre le plus haut, EU50 (un des trois meilleurs marchés à la sélection) | 287 | +0,051 % | 0,034 % | +0,101 % | +1,6 | -0,177 % | -2,1 | +9,2 % | -19,9 % | +1,1 | ne tient pas |
| le plus bas contre le plus haut, US500 (un des trois meilleurs marchés à la sélection) | 205 | +0,079 % | 0,008 % | +0,102 % | +1,5 | -0,049 % | -0,4 | +7,0 % | -3,6 % | +1,4 | ne tient pas |
| le plus bas contre le plus haut, DE40 (un des trois meilleurs marchés à la sélection) | 380 | +0,049 % | 0,007 % | +0,038 % | +0,7 | -0,005 % | -0,1 | +5,0 % | -0,6 % | +1,1 | ne tient pas |

### Baisses de suite au-dessus de la moyenne 200 jours

Source : Quantpedia (étude du 19 juin 2026), Quantified Strategies (https://quantpedia.com/testing-an-ai-assisted-research-workflow-for-multi-asset-pullback-strategy-discovery/). Quantpedia, six classes d'actifs, 2006-2025, sans frais : 9 % par an, Sharpe 0,95 (deux jours) ou 0,78 (trois jours) ; par actif seul, Sharpe de 0,1 à 0,2.

Règle codée : clôture au-dessus de la moyenne 200 jours et deux clôtures en baisse de suite (ou trois) : achat à la clôture, vente à la clôture suivante. Variante Quantified Strategies : trois baisses, sans filtre, vente à l'ouverture suivante. Le dosage par la volatilité de l'étude n'est pas repris.

Relecture de la source : règle confirmée ; elle sort d'une grille de 100 combinaisons, sans période de contrôle ni frais dans la source.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| deux baisses de suite, marchés de la source | 1363 | +0,078 % | 0,016 % | +0,011 % | +0,2 | +0,078 % | +1,5 | +0,3 % | +2,9 % | +1,3 | positive, sous la barre |
| deux baisses de suite, tous les marchés | 7813 | +0,147 % | 0,091 % | +0,033 % | +0,6 | +0,017 % | +0,3 | +1,3 % | +0,7 % | +1,3 | positive, sous la barre |
| deux baisses de suite, matières premières | 1226 | +0,150 % | 0,075 % | -0,028 % | -0,3 | +0,183 % | +1,7 | -0,7 % | +5,6 % | +1,3 | ne tient pas |
| deux baisses de suite, crypto | 613 | +0,430 % | 0,075 % | +0,413 % | +1,3 | +0,203 % | +1,4 | +10,8 % | +9,1 % | +1,3 | positive, sous la barre |
| deux baisses de suite, devises | 911 | +0,025 % | 0,008 % | +0,012 % | +0,7 | -0,004 % | -0,2 | +0,3 % | -0,1 % | +1,5 | ne tient pas |
| deux baisses de suite, indices | 3106 | +0,045 % | 0,019 % | -0,014 % | -0,3 | +0,004 % | +0,1 | -0,4 % | +0,2 % | +0,4 | ne tient pas |
| deux baisses de suite, actions | 1957 | +0,275 % | 0,259 % | +0,080 % | +0,6 | -0,089 % | -0,6 | +2,0 % | -3,2 % | +0,4 | ne tient pas |
| trois baisses de suite, marchés de la source | 567 | +0,028 % | 0,016 % | -0,084 % | -1,2 | +0,081 % | +1,1 | -0,8 % | +1,3 % | -0,0 | ne tient pas |
| trois baisses de suite, tous les marchés | 3250 | +0,209 % | 0,093 % | +0,095 % | +1,3 | +0,078 % | +1,1 | +1,4 % | +1,3 % | +2,1 | positive, sous la barre |
| trois baisses de suite, matières premières | 501 | +0,121 % | 0,075 % | -0,087 % | -0,7 | +0,192 % | +1,2 | -0,8 % | +2,5 % | +0,6 | ne tient pas |
| trois baisses de suite, crypto | 241 | +0,860 % | 0,074 % | +1,139 % | +2,3 | +0,449 % | +2,2 | +10,9 % | +8,3 % | +2,8 | positive, sous la barre |
| trois baisses de suite, devises | 391 | +0,043 % | 0,008 % | +0,012 % | +0,5 | +0,039 % | +1,2 | +0,1 % | +0,6 % | +2,1 | positive, sous la barre |
| trois baisses de suite, indices | 1265 | +0,063 % | 0,019 % | -0,023 % | -0,3 | +0,056 % | +1,0 | -0,2 % | +1,0 % | +0,6 | ne tient pas |
| trois baisses de suite, actions | 852 | +0,369 % | 0,257 % | +0,248 % | +1,2 | -0,036 % | -0,2 | +2,2 % | -0,6 % | +1,0 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, marchés de la source | 1276 | +0,020 % | 0,018 % | +0,006 % | +0,3 | -0,022 % | -1,1 | +0,2 % | -0,6 % | +1,0 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, tous les marchés | 7083 | +0,012 % | 0,098 % | -0,100 % | -3,7 | -0,082 % | -2,3 | -5,1 % | -2,3 % | -0,7 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, matières premières | 1289 | +0,020 % | 0,083 % | -0,061 % | -1,8 | -0,086 % | -1,8 | -1,7 % | -2,3 % | +0,0 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, crypto | 654 | -0,004 % | 0,075 % | -0,090 % | -4,8 | -0,067 % | -8,6 | -3,1 % | -2,7 % | -0,4 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, devises | 1095 | -0,001 % | 0,008 % | -0,012 % | -7,1 | -0,012 % | -2,4 | -0,4 % | -0,4 % | +1,3 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, indices | 2232 | -0,001 % | 0,020 % | -0,022 % | -1,0 | -0,048 % | -1,5 | -0,5 % | -1,2 % | +0,1 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, actions | 1813 | +0,038 % | 0,267 % | -0,330 % | -3,2 | -0,143 % | -1,6 | -13,7 % | -4,0 % | -0,9 | perd, mangée par les frais |
| trois baisses de suite, EURUSD (un des trois meilleurs marchés à la sélection) | 131 | +0,032 % | 0,006 % | +0,076 % | +2,2 | -0,032 % | -0,7 | +0,5 % | -0,6 % | +1,0 | ne tient pas |
| trois baisses de suite, BTCUSD (un des trois meilleurs marchés à la sélection) | 135 | +0,691 % | 0,068 % | +1,051 % | +1,9 | +0,273 % | +1,2 | +10,5 % | +5,9 % | +2,0 | positive, sous la barre |
| deux baisses de suite, NVDA (un des trois meilleurs marchés à la sélection) | 305 | +0,498 % | 0,090 % | +0,551 % | +1,8 | +0,273 % | +1,6 | +15,5 % | +13,4 % | +1,4 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| deux baisses de suite, tous les marchés | 11737 | +0,111 % | 0,198 % | -0,109 % | -2,2 | -0,132 % | -2,1 | -4,6 % | -4,4 % | +1,4 | perd, mangée par les frais |
| deux baisses de suite, matières premières | 1016 | +0,109 % | 0,281 % | -0,242 % | -3,0 | -0,103 % | -0,8 | -6,4 % | -2,3 % | +1,2 | perd, mangée par les frais |
| deux baisses de suite, crypto | 1761 | +0,222 % | 0,500 % | -0,262 % | -0,7 | -0,369 % | -1,9 | -9,0 % | -12,0 % | +0,9 | perd, mangée par les frais |
| deux baisses de suite, devises | 2097 | +0,018 % | 0,017 % | -0,022 % | -1,6 | +0,012 % | +0,6 | -0,5 % | +0,3 % | +1,8 | ne tient pas |
| deux baisses de suite, indices | 2484 | +0,032 % | 0,043 % | -0,065 % | -1,5 | -0,015 % | -0,4 | -1,6 % | -0,6 % | +0,3 | perd, mangée par les frais |
| deux baisses de suite, actions | 4379 | +0,155 % | 0,232 % | -0,115 % | -1,7 | -0,105 % | -1,0 | -4,4 % | -3,9 % | +0,8 | perd, mangée par les frais |
| trois baisses de suite, tous les marchés | 4988 | +0,164 % | 0,203 % | -0,063 % | -0,8 | -0,082 % | -1,0 | -1,9 % | -1,2 % | +1,9 | perd, mangée par les frais |
| trois baisses de suite, matières premières | 404 | +0,046 % | 0,294 % | -0,352 % | -2,6 | -0,122 % | -0,6 | -3,4 % | -1,1 % | +0,2 | perd, mangée par les frais |
| trois baisses de suite, crypto | 725 | +0,502 % | 0,501 % | -0,013 % | -0,0 | -0,079 % | -0,3 | -4,1 % | -1,1 % | +1,6 | perd, mangée par les frais |
| trois baisses de suite, devises | 900 | +0,017 % | 0,017 % | +0,002 % | +0,1 | -0,032 % | -1,0 | +0,0 % | -0,4 % | +1,1 | ne tient pas |
| trois baisses de suite, indices | 1028 | +0,072 % | 0,045 % | -0,059 % | -1,1 | +0,059 % | +1,0 | -0,6 % | +1,0 % | +1,2 | ne tient pas |
| trois baisses de suite, actions | 1931 | +0,178 % | 0,243 % | -0,038 % | -0,4 | -0,175 % | -1,3 | -1,4 % | -2,9 % | +0,9 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, tous les marchés | 12528 | -0,004 % | 0,247 % | -0,226 % | -7,8 | -0,300 % | -12,3 | -11,6 % | -9,5 % | -1,5 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, matières premières | 1222 | +0,006 % | 0,308 % | -0,292 % | -6,2 | -0,341 % | -10,9 | -7,9 % | -9,7 % | -0,3 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, crypto | 2853 | -0,016 % | 0,501 % | -0,546 % | -11,3 | -0,498 % | -44,8 | -21,7 % | -22,2 % | -0,8 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, devises | 2468 | -0,001 % | 0,017 % | -0,021 % | -9,4 | -0,021 % | -5,7 | -0,6 % | -0,6 % | +1,7 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, indices | 2104 | +0,039 % | 0,049 % | -0,007 % | -0,2 | -0,046 % | -2,0 | -0,2 % | -1,2 % | +1,2 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, actions | 3881 | -0,023 % | 0,293 % | -0,334 % | -4,6 | -0,315 % | -4,4 | -16,9 % | -9,0 % | -1,8 | perd même sans frais |
| trois baisses de suite, AAPL (un des trois meilleurs marchés à la sélection) | 191 | +0,274 % | 0,091 % | +0,405 % | +2,8 | -0,192 % | -1,2 | +5,5 % | -4,0 % | +1,8 | ne tient pas |
| trois baisses de suite, USDCAD (un des trois meilleurs marchés à la sélection) | 146 | +0,072 % | 0,014 % | +0,116 % | +2,5 | -0,049 % | -1,1 | +1,2 % | -0,8 % | +2,3 | ne tient pas |
| trois baisses de suite, MSFT (un des trois meilleurs marchés à la sélection) | 169 | +0,419 % | 0,103 % | +0,373 % | +2,2 | +0,103 % | +0,5 | +5,2 % | +1,5 % | +2,7 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| deux baisses de suite, marchés de la source | 276 | +0,072 % | 0,024 % | +0,008 % | +0,1 | +0,048 % | +0,3 | +0,1 % | +1,7 % | +0,4 | positive, sous la barre |
| deux baisses de suite, tous les marchés | 1911 | +0,051 % | 0,071 % | -0,059 % | -0,5 | -0,039 % | -0,3 | -1,4 % | -1,2 % | +0,1 | perd, mangée par les frais |
| deux baisses de suite, matières premières | 248 | +0,359 % | 0,084 % | +0,325 % | +1,8 | +0,130 % | +0,4 | +6,4 % | +3,1 % | +1,6 | positive, sous la barre |
| deux baisses de suite, crypto | 155 | +0,144 % | 0,066 % | -0,039 % | -0,1 | +0,239 % | +0,6 | -1,2 % | +3,9 % | +0,4 | ne tient pas |
| deux baisses de suite, devises | 186 | +0,018 % | 0,054 % | -0,040 % | -0,7 | -0,062 % | -1,1 | -0,8 % | -1,4 % | +0,7 | perd, mangée par les frais |
| deux baisses de suite, indices | 740 | +0,076 % | 0,014 % | +0,017 % | +0,2 | +0,048 % | +0,6 | +0,4 % | +2,2 % | +0,9 | positive, sous la barre |
| deux baisses de suite, actions | 582 | -0,127 % | 0,144 % | -0,310 % | -1,1 | -0,296 % | -0,8 | -7,4 % | -8,1 % | -0,9 | perd même sans frais |
| trois baisses de suite, marchés de la source | 122 | +0,066 % | 0,026 % | -0,013 % | -0,1 | +0,062 % | +0,2 | -0,1 % | +0,9 % | +0,3 | ne tient pas |
| trois baisses de suite, tous les marchés | 855 | +0,186 % | 0,076 % | +0,094 % | +0,5 | +0,057 % | +0,4 | +1,0 % | +0,8 % | +1,2 | positive, sous la barre |
| trois baisses de suite, matières premières | 104 | +0,746 % | 0,089 % | +0,941 % | +2,4 | +0,082 % | +0,1 | +7,9 % | +0,8 % | +2,0 | positive, sous la barre |
| trois baisses de suite, crypto | 73 | +0,484 % | 0,063 % | +0,297 % | +0,7 | +0,598 % | +1,3 | +4,3 % | +4,8 % | +1,3 | positive, sous la barre |
| trois baisses de suite, devises | 80 | -0,002 % | 0,054 % | -0,080 % | -1,2 | -0,039 % | -0,5 | -0,7 % | -0,3 % | +0,2 | trop peu de trades |
| trois baisses de suite, indices | 310 | +0,096 % | 0,013 % | -0,055 % | -0,6 | +0,175 % | +1,5 | -0,6 % | +3,5 % | +1,0 | ne tient pas |
| trois baisses de suite, actions | 288 | +0,055 % | 0,148 % | -0,093 % | -0,2 | -0,183 % | -0,5 | -1,1 % | -2,5 % | -0,0 | perd, mangée par les frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, marchés de la source | 304 | +0,075 % | 0,033 % | -0,006 % | -0,2 | +0,091 % | +1,2 | -0,2 % | +2,6 % | +1,7 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, tous les marchés | 1941 | +0,218 % | 0,111 % | +0,032 % | +0,4 | +0,182 % | +1,4 | +0,8 % | +5,3 % | +2,1 | positive, sous la barre |
| trois baisses, sans filtre, vente à l'ouverture suivante, matières premières | 263 | +0,022 % | 0,101 % | -0,163 % | -3,6 | +0,055 % | +0,3 | -3,7 % | +1,2 % | -0,3 | ne tient pas |
| trois baisses, sans filtre, vente à l'ouverture suivante, crypto | 221 | -0,000 % | 0,106 % | -0,118 % | -10,8 | -0,082 % | -12,9 | -4,3 % | -3,4 % | +1,9 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, devises | 243 | -0,000 % | 0,052 % | -0,055 % | -4,9 | -0,057 % | -7,3 | -1,5 % | -1,7 % | +1,1 | perd même sans frais |
| trois baisses, sans filtre, vente à l'ouverture suivante, indices | 503 | +0,170 % | 0,015 % | +0,082 % | +0,7 | +0,191 % | +2,3 | +1,6 % | +4,9 % | +1,5 | positive, sous la barre |
| trois baisses, sans filtre, vente à l'ouverture suivante, actions | 711 | +0,466 % | 0,203 % | +0,150 % | +0,8 | +0,381 % | +1,2 | +4,4 % | +12,6 % | +1,9 | positive, sous la barre |
| trois baisses, sans filtre, vente à l'ouverture suivante, US500 (un des trois meilleurs marchés à la sélection) | 62 | +0,414 % | 0,008 % | +0,293 % | +2,3 | +0,494 % | +2,4 | +5,3 % | +13,8 % | +3,1 | positive, sous la barre |
| trois baisses, sans filtre, vente à l'ouverture suivante, NVDA (un des trois meilleurs marchés à la sélection) | 70 | +1,145 % | 0,100 % | +0,904 % | +1,9 | +1,127 % | +1,1 | +16,3 % | +41,1 % | +1,8 | positive, sous la barre |
| deux baisses de suite, SILVER (un des trois meilleurs marchés à la sélection) | 68 | +0,432 % | 0,105 % | +0,219 % | +1,4 | +0,509 % | +0,7 | +5,3 % | +10,8 % | +1,2 | positive, sous la barre |

### Double 7 de Connors

Source : Larry Connors et Cesar Alvarez (chapitre 10), rejoué par StrategyQuant (https://strategyquant.com/blog/larry-connors-double-7-strategy-tested-on-spy-and-8-other-markets/). Livre, sans frais : S&P 500 depuis 1993, 153 trades, 80 % de gagnants, +0,85 % par trade. StrategyQuant jusqu'en 2026 : 333 trades, facteur de profit 2,35.

Règle codée : clôture au-dessus de la moyenne 200 jours et clôture la plus basse de 7 jours : achat à la clôture ; vente à la clôture la plus haute de 7 jours. Sans stop. 5 et 10 jours en contrôle de solidité.

Relecture de la source : chapitre du livre et article ouverts, règle et chiffres conformes ; ni frais ni période de contrôle.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 7 jours, marchés de la source | 859 | +0,290 % | 0,020 % | -0,162 % | -0,4 | +0,245 % | +1,3 | -1,2 % | +2,9 % | -0,1 | ne tient pas |
| 7 jours, tous les marchés | 2075 | +0,718 % | 0,089 % | +0,293 % | +0,8 | +0,456 % | +1,3 | +2,5 % | +4,4 % | -0,5 | positive, sous la barre |
| 7 jours, matières premières | 326 | +0,210 % | 0,073 % | -0,029 % | -0,1 | -0,097 % | -0,2 | -0,2 % | -0,7 % | -0,9 | perd, mangée par les frais |
| 7 jours, crypto | 168 | +1,059 % | 0,075 % | +1,108 % | +0,7 | -0,166 % | -0,1 | +8,2 % | -2,0 % | -0,7 | ne tient pas |
| 7 jours, devises | 230 | +0,027 % | 0,008 % | -0,083 % | -0,6 | -0,092 % | -0,7 | -0,5 % | -0,8 % | +0,1 | perd, mangée par les frais |
| 7 jours, actions | 492 | +2,008 % | 0,264 % | +1,564 % | +2,3 | +1,395 % | +1,5 | +7,3 % | +12,1 % | -0,1 | positive, sous la barre |
| 5 jours, marchés de la source | 1284 | +0,300 % | 0,020 % | +0,109 % | +0,7 | +0,090 % | +0,6 | +1,3 % | +1,5 % | +0,7 | positive, sous la barre |
| 5 jours, tous les marchés | 3079 | +0,512 % | 0,087 % | +0,211 % | +1,2 | +0,282 % | +1,3 | +2,4 % | +4,0 % | -0,5 | positive, sous la barre |
| 5 jours, matières premières | 473 | +0,211 % | 0,072 % | +0,036 % | +0,1 | -0,058 % | -0,1 | +0,3 % | -0,6 % | -0,7 | ne tient pas |
| 5 jours, crypto | 252 | +0,906 % | 0,075 % | +0,669 % | +0,8 | +0,263 % | +0,4 | +7,3 % | +4,8 % | -0,5 | positive, sous la barre |
| 5 jours, devises | 337 | +0,005 % | 0,008 % | -0,095 % | -0,9 | -0,050 % | -0,5 | -0,7 % | -0,6 % | -0,1 | perd, mangée par les frais |
| 5 jours, actions | 733 | +1,174 % | 0,253 % | +0,629 % | +1,2 | +0,806 % | +1,5 | +4,4 % | +10,3 % | -0,7 | positive, sous la barre |
| 10 jours, marchés de la source | 611 | +0,551 % | 0,020 % | +0,054 % | +0,1 | +0,344 % | +1,2 | +0,3 % | +2,7 % | +0,2 | positive, sous la barre |
| 10 jours, tous les marchés | 1421 | +0,854 % | 0,086 % | +0,405 % | +0,8 | +0,372 % | +0,8 | +2,3 % | +2,4 % | -1,1 | positive, sous la barre |
| 10 jours, matières premières | 224 | +0,326 % | 0,073 % | -0,240 % | -0,3 | +0,291 % | +0,4 | -1,0 % | +1,7 % | -0,8 | ne tient pas |
| 10 jours, crypto | 117 | +0,986 % | 0,075 % | +0,525 % | +0,3 | -0,267 % | -0,2 | +2,7 % | -2,2 % | -1,1 | ne tient pas |
| 10 jours, devises | 156 | +0,093 % | 0,008 % | -0,016 % | -0,1 | -0,140 % | -0,7 | -0,1 % | -0,8 % | +0,4 | perd, mangée par les frais |
| 10 jours, actions | 313 | +2,154 % | 0,268 % | +2,075 % | +1,9 | +0,924 % | +0,7 | +6,7 % | +4,9 % | -1,2 | positive, sous la barre |
| 7 jours, AMD (un des trois meilleurs marchés à la sélection) | 109 | +2,994 % | 0,093 % | +2,560 % | +2,2 | +2,745 % | +2,4 | +20,7 % | +30,8 % | +0,8 | positive, sous la barre |
| 10 jours, AMD (un des trois meilleurs marchés à la sélection) | 66 | +4,124 % | 0,094 % | +4,201 % | +2,2 | +2,596 % | +1,4 | +21,9 % | +15,9 % | +0,3 | positive, sous la barre |
| 7 jours, SHOP (un des trois meilleurs marchés à la sélection) | 97 | +2,309 % | 0,672 % | +1,633 % | +1,7 | +1,036 % | +0,7 | +14,7 % | +10,3 % | +1,2 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 7 jours, marchés de la source | 690 | +0,118 % | 0,043 % | -0,427 % | -1,1 | +0,090 % | +0,5 | -2,9 % | +1,0 % | -0,7 | ne tient pas |
| 7 jours, tous les marchés | 3106 | +0,385 % | 0,191 % | -0,179 % | -0,6 | +0,004 % | +0,0 | -3,5 % | +0,0 % | -0,8 | ne tient pas |
| 7 jours, matières premières | 284 | +0,387 % | 0,277 % | -0,029 % | -0,1 | -0,211 % | -0,3 | -0,3 % | -1,3 % | +0,0 | perd, mangée par les frais |
| 7 jours, crypto | 448 | -0,507 % | 0,499 % | -3,769 % | -2,1 | -0,931 % | -0,9 | -15,1 % | -7,8 % | -1,4 | perd même sans frais |
| 7 jours, devises | 568 | -0,006 % | 0,017 % | -0,201 % | -2,0 | -0,015 % | -0,1 | -1,3 % | -0,1 % | +0,0 | perd même sans frais |
| 7 jours, actions | 1116 | +1,105 % | 0,227 % | +0,577 % | +1,5 | +0,659 % | +1,2 | +2,9 % | +6,1 % | +0,3 | positive, sous la barre |
| 5 jours, marchés de la source | 1015 | +0,114 % | 0,043 % | -0,247 % | -0,9 | +0,066 % | +0,4 | -2,5 % | +1,1 % | -0,4 | ne tient pas |
| 5 jours, tous les marchés | 4601 | +0,326 % | 0,194 % | -0,071 % | -0,4 | -0,060 % | -0,3 | -2,0 % | -0,8 % | -0,3 | perd, mangée par les frais |
| 5 jours, matières premières | 419 | +0,036 % | 0,285 % | -0,368 % | -1,3 | -0,427 % | -0,8 | -3,9 % | -3,9 % | -0,8 | perd, mangée par les frais |
| 5 jours, crypto | 685 | +0,254 % | 0,501 % | -0,793 % | -0,6 | -0,631 % | -1,0 | -7,2 % | -8,0 % | -0,3 | perd, mangée par les frais |
| 5 jours, devises | 817 | -0,032 % | 0,017 % | -0,152 % | -2,2 | -0,080 % | -0,8 | -1,4 % | -0,9 % | -0,4 | perd même sans frais |
| 5 jours, actions | 1665 | +0,733 % | 0,225 % | +0,296 % | +1,3 | +0,358 % | +1,0 | +2,7 % | +4,8 % | +0,3 | positive, sous la barre |
| 10 jours, marchés de la source | 492 | +0,362 % | 0,043 % | -0,411 % | -0,8 | +0,415 % | +1,7 | -2,0 % | +3,3 % | -0,1 | ne tient pas |
| 10 jours, tous les marchés | 2113 | +0,433 % | 0,186 % | -0,092 % | -0,2 | -0,260 % | -0,5 | -2,4 % | -1,6 % | -1,1 | perd, mangée par les frais |
| 10 jours, matières premières | 183 | +0,365 % | 0,266 % | -0,052 % | -0,1 | -0,466 % | -0,5 | -0,3 % | -2,0 % | -0,5 | perd, mangée par les frais |
| 10 jours, crypto | 300 | -0,889 % | 0,498 % | -3,297 % | -1,2 | -2,015 % | -1,3 | -11,5 % | -10,9 % | -1,5 | perd même sans frais |
| 10 jours, devises | 385 | +0,060 % | 0,016 % | -0,195 % | -1,6 | +0,025 % | +0,1 | -0,8 % | +0,1 % | +0,8 | ne tient pas |
| 10 jours, actions | 753 | +1,214 % | 0,222 % | +0,795 % | +1,4 | +0,364 % | +0,6 | +3,0 % | +2,3 % | -0,4 | positive, sous la barre |
| 10 jours, MSFT (un des trois meilleurs marchés à la sélection) | 83 | +1,702 % | 0,103 % | +1,618 % | +4,2 | +0,542 % | +0,5 | +11,7 % | +3,4 % | +2,0 | positive, sous la barre |
| 7 jours, MSFT (un des trois meilleurs marchés à la sélection) | 121 | +1,289 % | 0,103 % | +1,211 % | +3,6 | +0,356 % | +0,4 | +12,8 % | +3,2 % | +1,9 | positive, sous la barre |
| 5 jours, MSFT (un des trois meilleurs marchés à la sélection) | 178 | +0,710 % | 0,103 % | +0,621 % | +3,1 | -0,083 % | -0,1 | +10,2 % | -1,0 % | +1,0 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 7 jours, marchés de la source | 210 | +0,529 % | 0,014 % | +0,365 % | +0,9 | +0,126 % | +0,3 | +2,5 % | +1,7 % | +0,2 | trop peu de trades |
| 7 jours, tous les marchés | 522 | +0,793 % | 0,067 % | +0,863 % | +1,4 | -0,158 % | -0,2 | +5,5 % | -1,4 % | +0,1 | ne tient pas |
| 7 jours, matières premières | 71 | +0,798 % | 0,078 % | +1,320 % | +1,8 | -1,051 % | -0,7 | +7,9 % | -6,4 % | -0,5 | trop peu de trades |
| 7 jours, crypto | 46 | -1,061 % | 0,069 % | -1,172 % | -0,8 | -2,893 % | -0,5 | -9,1 % | -23,1 % | -0,5 | trop peu de trades |
| 7 jours, devises | 53 | +0,185 % | 0,062 % | +0,127 % | +0,7 | -0,119 % | -0,5 | +0,7 % | -0,9 % | +1,1 | trop peu de trades |
| 7 jours, actions | 142 | +2,007 % | 0,141 % | +2,125 % | +1,2 | +0,536 % | +0,3 | +12,6 % | +3,4 % | +0,4 | trop peu de trades |
| 5 jours, marchés de la source | 306 | +0,318 % | 0,014 % | +0,070 % | +0,2 | +0,206 % | +0,7 | +0,7 % | +3,9 % | +0,2 | positive, sous la barre |
| 5 jours, tous les marchés | 763 | +0,551 % | 0,067 % | +0,636 % | +1,4 | -0,242 % | -0,6 | +6,1 % | -3,0 % | +0,3 | ne tient pas |
| 5 jours, matières premières | 95 | +0,534 % | 0,077 % | +0,869 % | +1,4 | -0,803 % | -0,6 | +7,0 % | -6,6 % | -0,6 | trop peu de trades |
| 5 jours, crypto | 64 | -0,040 % | 0,068 % | -0,176 % | -0,2 | -1,279 % | -0,4 | -2,0 % | -12,9 % | -0,0 | trop peu de trades |
| 5 jours, devises | 78 | +0,042 % | 0,054 % | +0,045 % | +0,4 | -0,266 % | -1,5 | +0,3 % | -2,9 % | +0,4 | trop peu de trades |
| 5 jours, actions | 220 | +1,237 % | 0,140 % | +1,574 % | +1,3 | -0,611 % | -0,5 | +15,1 % | -5,5 % | +0,5 | ne tient pas |
| 10 jours, marchés de la source | 136 | +0,663 % | 0,014 % | +0,514 % | +1,0 | -0,042 % | -0,1 | +2,4 % | -0,4 % | -0,0 | trop peu de trades |
| 10 jours, tous les marchés | 335 | +0,551 % | 0,063 % | +0,861 % | +1,1 | -1,179 % | -0,8 | +3,5 % | -6,5 % | -0,5 | trop peu de trades |
| 10 jours, matières premières | 49 | +1,311 % | 0,081 % | +2,608 % | +2,6 | -2,446 % | -0,7 | +10,8 % | -10,4 % | -0,3 | trop peu de trades |
| 10 jours, crypto | 30 | -1,662 % | 0,062 % | -0,977 % | -0,5 | -6,623 % | -0,8 | -5,1 % | -31,7 % | -0,5 | trop peu de trades |
| 10 jours, devises | 37 | +0,098 % | 0,055 % | -0,061 % | -0,2 | -0,195 % | -0,5 | -0,2 % | -1,0 % | +0,3 | trop peu de trades |
| 10 jours, actions | 83 | +0,921 % | 0,136 % | +1,349 % | +0,6 | -1,774 % | -0,4 | +4,7 % | -6,4 % | -0,3 | trop peu de trades |

### Mardi de rebond

Source : Alpha Algo Trading Research, Quantified Strategies (règles payantes) (https://algotr.substack.com/p/turnaround-tuesday-the-one-day-edge). Alpha Algo, contrat S&P 500, 1997-2026 : facteur de profit 1,48. Quantified Strategies : 212 trades, +0,3 % par trade.

Règle codée : lundi qui clôture sous la clôture précédente : achat à la clôture du lundi, vente à la clôture suivante, stop à 2 ATR(14). Rejoué sans stop, avec un filtre IBS (seuils 0,2 et 0,5 : notre hypothèse, la source payante ne les donne pas), et en contrôle sur les quatre autres jours et sur tous les lundis.

Relecture de la source : seule la règle d'Alpha Algo est publique ; elle ne donne ni frais ni nombre de trades.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lundi en baisse, stop à 2 ATR(14), marchés de la source | 1300 | +0,107 % | 0,014 % | +0,116 % | +1,6 | -0,037 % | -0,4 | +2,6 % | -0,7 % | +1,1 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), tous les marchés | 6004 | +0,080 % | 0,088 % | -0,035 % | -0,5 | -0,019 % | -0,2 | -1,8 % | -0,4 % | +0,2 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), matières premières | 1174 | -0,026 % | 0,078 % | -0,142 % | -1,6 | -0,076 % | -0,6 | -3,4 % | -1,9 % | -1,0 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), crypto | 462 | -0,013 % | 0,075 % | -0,181 % | -0,5 | -0,100 % | -0,3 | -4,9 % | -2,4 % | -0,4 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), devises | 876 | -0,014 % | 0,008 % | -0,027 % | -1,1 | -0,038 % | -1,2 | -0,7 % | -0,9 % | -0,8 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), indices | 2165 | +0,073 % | 0,021 % | +0,079 % | +1,2 | -0,080 % | -1,0 | +1,8 % | -1,7 % | +0,7 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), actions | 1327 | +0,281 % | 0,263 % | -0,108 % | -0,5 | +0,119 % | +0,4 | -4,2 % | +2,3 % | +0,5 | ne tient pas |
| lundi en baisse, sans stop, marchés de la source | 1300 | +0,113 % | 0,014 % | +0,123 % | +1,7 | -0,035 % | -0,4 | +2,8 % | -0,7 % | +1,2 | ne tient pas |
| lundi en baisse, sans stop, tous les marchés | 6004 | +0,083 % | 0,088 % | -0,032 % | -0,4 | -0,018 % | -0,2 | -1,8 % | -0,4 % | +0,2 | perd, mangée par les frais |
| lundi en baisse, sans stop, matières premières | 1174 | -0,030 % | 0,078 % | -0,150 % | -1,7 | -0,072 % | -0,6 | -3,6 % | -1,8 % | -1,0 | perd même sans frais |
| lundi en baisse, sans stop, crypto | 462 | -0,025 % | 0,075 % | -0,218 % | -0,6 | -0,081 % | -0,3 | -5,9 % | -2,0 % | -0,5 | perd même sans frais |
| lundi en baisse, sans stop, devises | 876 | -0,014 % | 0,008 % | -0,027 % | -1,1 | -0,036 % | -1,2 | -0,7 % | -0,8 % | -0,8 | perd même sans frais |
| lundi en baisse, sans stop, indices | 2165 | +0,077 % | 0,021 % | +0,084 % | +1,3 | -0,080 % | -1,0 | +2,0 % | -1,7 % | +0,8 | ne tient pas |
| lundi en baisse, sans stop, actions | 1327 | +0,293 % | 0,263 % | -0,082 % | -0,3 | +0,113 % | +0,4 | -3,9 % | +2,2 % | +0,6 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), marchés de la source | 417 | +0,225 % | 0,015 % | +0,259 % | +2,4 | +0,026 % | +0,2 | +1,9 % | +0,2 % | +2,1 | positive, sous la barre |
| lundi en baisse et IBS sous 0,2 (hypothèse), tous les marchés | 2074 | +0,113 % | 0,094 % | -0,102 % | -1,0 | +0,172 % | +0,9 | -2,3 % | +1,3 % | +0,4 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), matières premières | 401 | -0,030 % | 0,080 % | -0,183 % | -1,5 | -0,017 % | -0,1 | -1,5 % | -0,2 % | -0,7 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), crypto | 136 | -0,695 % | 0,074 % | -1,383 % | -1,9 | +0,031 % | +0,1 | -11,5 % | +0,2 % | -1,6 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), devises | 307 | -0,059 % | 0,008 % | -0,100 % | -2,5 | -0,018 % | -0,4 | -0,9 % | -0,1 % | -1,9 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), indices | 722 | +0,166 % | 0,022 % | +0,197 % | +2,1 | -0,046 % | -0,4 | +1,5 % | -0,3 % | +1,7 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), actions | 508 | +0,469 % | 0,265 % | -0,183 % | -0,6 | +0,596 % | +1,3 | -4,9 % | +4,5 % | +1,0 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), marchés de la source | 996 | +0,148 % | 0,014 % | +0,151 % | +1,8 | +0,022 % | +0,2 | +2,6 % | +0,3 % | +1,6 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), tous les marchés | 4670 | +0,106 % | 0,088 % | -0,034 % | -0,4 | +0,052 % | +0,4 | -2,1 % | +0,9 % | +0,5 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), matières premières | 904 | -0,011 % | 0,077 % | -0,142 % | -1,4 | -0,027 % | -0,2 | -2,6 % | -0,5 % | -0,7 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), crypto | 368 | +0,026 % | 0,075 % | -0,205 % | -0,5 | +0,030 % | +0,1 | -4,5 % | +0,6 % | -0,2 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), devises | 715 | -0,018 % | 0,008 % | -0,037 % | -1,5 | -0,025 % | -0,8 | -0,8 % | -0,5 % | -0,9 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), indices | 1653 | +0,122 % | 0,021 % | +0,130 % | +1,8 | -0,034 % | -0,4 | +2,3 % | -0,6 % | +1,5 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), actions | 1030 | +0,298 % | 0,264 % | -0,182 % | -0,7 | +0,242 % | +0,8 | -6,2 % | +3,6 % | +0,5 | ne tient pas |
| contrôle : tous les lundis, marchés de la source | 3073 | +0,038 % | 0,014 % | -0,000 % | -0,0 | +0,007 % | +0,1 | -0,0 % | +0,3 % | -0,2 | ne tient pas |
| contrôle : tous les lundis, tous les marchés | 13169 | +0,049 % | 0,088 % | -0,039 % | -0,7 | -0,097 % | -1,1 | -3,0 % | -4,8 % | -0,6 | perd, mangée par les frais |
| contrôle : tous les lundis, matières premières | 2417 | +0,025 % | 0,079 % | -0,070 % | -1,0 | -0,069 % | -0,8 | -3,4 % | -3,6 % | -0,4 | perd, mangée par les frais |
| contrôle : tous les lundis, crypto | 932 | -0,070 % | 0,075 % | -0,166 % | -0,6 | -0,258 % | -1,4 | -8,7 % | -13,5 % | -1,1 | perd même sans frais |
| contrôle : tous les lundis, devises | 1875 | +0,006 % | 0,008 % | -0,013 % | -0,9 | -0,003 % | -0,2 | -0,7 % | -0,2 % | +0,4 | perd, mangée par les frais |
| contrôle : tous les lundis, indices | 4906 | +0,033 % | 0,020 % | -0,002 % | -0,0 | -0,023 % | -0,4 | -0,1 % | -1,2 % | -0,2 | perd, mangée par les frais |
| contrôle : tous les lundis, actions | 3039 | +0,157 % | 0,258 % | -0,065 % | -0,4 | -0,190 % | -0,9 | -5,2 % | -8,7 % | -0,4 | perd, mangée par les frais |
| contrôle : mardi en baisse, marchés de la source | 1504 | +0,127 % | 0,014 % | +0,093 % | +1,3 | +0,089 % | +0,7 | +2,3 % | +2,3 % | +1,3 | positive, sous la barre |
| contrôle : mardi en baisse, tous les marchés | 6732 | +0,198 % | 0,093 % | +0,049 % | +0,6 | +0,142 % | +0,9 | -0,6 % | +3,7 % | +1,6 | positive, sous la barre |
| contrôle : mardi en baisse, matières premières | 1200 | +0,179 % | 0,079 % | +0,086 % | +1,0 | +0,082 % | +0,6 | +2,1 % | +2,1 % | +1,7 | positive, sous la barre |
| contrôle : mardi en baisse, crypto | 487 | +0,416 % | 0,075 % | +0,197 % | +0,5 | +0,378 % | +1,3 | +5,2 % | +10,6 % | +1,3 | positive, sous la barre |
| contrôle : mardi en baisse, devises | 955 | -0,005 % | 0,008 % | -0,012 % | -0,5 | -0,040 % | -1,5 | -0,3 % | -1,0 % | -0,3 | perd même sans frais |
| contrôle : mardi en baisse, indices | 2401 | +0,116 % | 0,020 % | +0,069 % | +1,1 | +0,084 % | +0,7 | +1,7 % | +2,2 % | +1,4 | positive, sous la barre |
| contrôle : mardi en baisse, actions | 1689 | +0,381 % | 0,258 % | -0,022 % | -0,1 | +0,234 % | +0,7 | -5,7 % | +6,0 % | +1,0 | ne tient pas |
| contrôle : mercredi en baisse, marchés de la source | 1401 | +0,045 % | 0,014 % | -0,010 % | -0,1 | +0,045 % | +0,5 | -0,2 % | +1,1 % | -0,1 | ne tient pas |
| contrôle : mercredi en baisse, tous les marchés | 6387 | +0,028 % | 0,094 % | -0,034 % | -0,3 | -0,173 % | -1,4 | -1,0 % | -4,4 % | -0,7 | perd, mangée par les frais |
| contrôle : mercredi en baisse, matières premières | 1175 | +0,098 % | 0,081 % | -0,023 % | -0,3 | +0,050 % | +0,4 | -0,5 % | +1,3 % | +0,7 | ne tient pas |
| contrôle : mercredi en baisse, crypto | 449 | -0,227 % | 0,075 % | -0,252 % | -0,6 | -0,497 % | -1,5 | -6,1 % | -12,9 % | -1,1 | perd même sans frais |
| contrôle : mercredi en baisse, devises | 911 | -0,019 % | 0,008 % | -0,021 % | -0,8 | -0,064 % | -2,0 | -0,5 % | -1,6 % | -1,1 | perd même sans frais |
| contrôle : mercredi en baisse, indices | 2228 | +0,046 % | 0,020 % | -0,028 % | -0,3 | +0,063 % | +0,8 | -0,6 % | +1,5 % | +0,1 | ne tient pas |
| contrôle : mercredi en baisse, actions | 1624 | +0,049 % | 0,257 % | -0,000 % | -0,0 | -0,475 % | -1,8 | -0,3 % | -11,9 % | -0,8 | perd, mangée par les frais |
| contrôle : jeudi en baisse, marchés de la source | 1464 | +0,003 % | 0,014 % | -0,002 % | -0,0 | -0,099 % | -0,8 | -0,0 % | -2,4 % | -0,7 | perd, mangée par les frais |
| contrôle : jeudi en baisse, tous les marchés | 6710 | +0,047 % | 0,096 % | -0,051 % | -0,6 | -0,105 % | -0,7 | -2,8 % | -2,7 % | -0,4 | perd, mangée par les frais |
| contrôle : jeudi en baisse, matières premières | 1224 | +0,071 % | 0,082 % | -0,009 % | -0,1 | -0,066 % | -0,4 | -0,2 % | -1,7 % | +0,3 | perd, mangée par les frais |
| contrôle : jeudi en baisse, crypto | 508 | +0,210 % | 0,075 % | +0,381 % | +1,0 | -0,287 % | -1,0 | +10,5 % | -8,6 % | +0,5 | ne tient pas |
| contrôle : jeudi en baisse, devises | 940 | -0,017 % | 0,008 % | -0,054 % | -2,3 | +0,011 % | +0,4 | -1,4 % | +0,3 % | -0,9 | ne tient pas |
| contrôle : jeudi en baisse, indices | 2342 | +0,002 % | 0,020 % | -0,015 % | -0,2 | -0,098 % | -0,9 | -0,4 % | -2,3 % | -0,6 | perd, mangée par les frais |
| contrôle : jeudi en baisse, actions | 1696 | +0,080 % | 0,265 % | -0,297 % | -1,4 | -0,120 % | -0,4 | -10,4 % | -3,2 % | -0,7 | perd, mangée par les frais |
| contrôle : vendredi en baisse, marchés de la source | 1419 | +0,139 % | 0,014 % | -0,034 % | -0,3 | +0,250 % | +3,1 | -0,8 % | +6,0 % | +1,3 | ne tient pas |
| contrôle : vendredi en baisse, tous les marchés | 6414 | +0,194 % | 0,093 % | -0,072 % | -0,8 | +0,246 % | +2,2 | -3,6 % | +5,9 % | +1,6 | ne tient pas |
| contrôle : vendredi en baisse, matières premières | 1150 | +0,123 % | 0,080 % | -0,104 % | -1,0 | +0,209 % | +1,3 | -2,5 % | +5,0 % | +0,9 | ne tient pas |
| contrôle : vendredi en baisse, crypto | 447 | +0,181 % | 0,075 % | +0,303 % | +1,3 | -0,283 % | -1,5 | +7,6 % | -7,1 % | +0,5 | ne tient pas |
| contrôle : vendredi en baisse, devises | 935 | +0,039 % | 0,008 % | -0,012 % | -0,5 | +0,047 % | +1,5 | -0,3 % | +1,2 % | +2,1 | ne tient pas |
| contrôle : vendredi en baisse, indices | 2258 | +0,115 % | 0,020 % | -0,072 % | -0,7 | +0,229 % | +3,1 | -1,7 % | +5,5 % | +1,1 | ne tient pas |
| contrôle : vendredi en baisse, actions | 1624 | +0,448 % | 0,256 % | -0,194 % | -0,8 | +0,500 % | +1,8 | -10,1 % | +11,9 % | +1,3 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), RTY (un des trois meilleurs marchés à la sélection) | 83 | +0,335 % | 0,018 % | +0,376 % | +2,6 | +0,117 % | +0,4 | +2,7 % | +0,8 % | +2,3 | positive, sous la barre |
| contrôle : mardi en baisse, US100 (un des trois meilleurs marchés à la sélection) | 285 | +0,270 % | 0,006 % | +0,260 % | +2,6 | +0,204 % | +1,1 | +6,2 % | +4,8 % | +2,2 | positive, sous la barre |
| contrôle : mercredi en baisse, NVDA (un des trois meilleurs marchés à la sélection) | 192 | +0,555 % | 0,090 % | +0,875 % | +2,2 | +0,019 % | +0,1 | +20,8 % | +0,5 % | +1,3 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lundi en baisse, stop à 2 ATR(14), tous les marchés | 9772 | +0,096 % | 0,217 % | -0,098 % | -1,1 | -0,226 % | -1,9 | -4,3 % | -5,2 % | +0,5 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), matières premières | 1067 | -0,089 % | 0,285 % | -0,362 % | -3,7 | -0,441 % | -3,3 | -8,8 % | -10,3 % | -1,5 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), crypto | 1818 | +0,113 % | 0,500 % | -0,443 % | -1,0 | -0,452 % | -1,5 | -10,5 % | -11,4 % | +0,1 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), devises | 2042 | -0,007 % | 0,017 % | -0,030 % | -1,7 | -0,036 % | -1,4 | -0,7 % | -0,9 % | -0,4 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), indices | 1906 | +0,057 % | 0,046 % | +0,048 % | +0,7 | -0,140 % | -1,8 | +1,1 % | -3,0 % | +0,5 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), actions | 2939 | +0,248 % | 0,266 % | -0,002 % | -0,0 | -0,108 % | -0,6 | -3,1 % | -2,2 % | +1,3 | perd, mangée par les frais |
| lundi en baisse, sans stop, tous les marchés | 9772 | +0,103 % | 0,217 % | -0,092 % | -1,0 | -0,218 % | -1,8 | -4,0 % | -5,0 % | +0,6 | perd, mangée par les frais |
| lundi en baisse, sans stop, matières premières | 1067 | -0,079 % | 0,285 % | -0,347 % | -3,7 | -0,441 % | -3,3 | -8,5 % | -10,3 % | -1,4 | perd même sans frais |
| lundi en baisse, sans stop, crypto | 1818 | +0,125 % | 0,500 % | -0,443 % | -1,0 | -0,433 % | -1,5 | -10,1 % | -10,9 % | +0,2 | perd, mangée par les frais |
| lundi en baisse, sans stop, devises | 2042 | -0,005 % | 0,017 % | -0,029 % | -1,7 | -0,030 % | -1,2 | -0,7 % | -0,7 % | -0,3 | perd même sans frais |
| lundi en baisse, sans stop, indices | 1906 | +0,056 % | 0,046 % | +0,045 % | +0,7 | -0,138 % | -1,8 | +1,1 % | -3,0 % | +0,5 | ne tient pas |
| lundi en baisse, sans stop, actions | 2939 | +0,262 % | 0,266 % | +0,016 % | +0,1 | -0,102 % | -0,6 | -2,5 % | -2,1 % | +1,5 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), tous les marchés | 3329 | +0,133 % | 0,215 % | -0,143 % | -1,2 | -0,050 % | -0,3 | -2,6 % | -0,4 % | +0,8 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), matières premières | 358 | +0,045 % | 0,275 % | -0,332 % | -2,1 | -0,097 % | -0,5 | -2,5 % | -0,8 % | +0,1 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), crypto | 622 | -0,058 % | 0,500 % | -1,042 % | -1,7 | -0,245 % | -0,5 | -8,9 % | -2,0 % | -0,3 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), devises | 709 | -0,007 % | 0,017 % | -0,025 % | -0,9 | -0,048 % | -1,3 | -0,2 % | -0,4 % | -0,2 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), indices | 657 | +0,131 % | 0,046 % | +0,096 % | +1,1 | -0,013 % | -0,1 | +0,8 % | -0,1 % | +1,5 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), actions | 983 | +0,387 % | 0,267 % | +0,083 % | +0,4 | +0,120 % | +0,5 | -0,7 % | +0,9 % | +1,7 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), tous les marchés | 7651 | +0,130 % | 0,219 % | -0,076 % | -0,8 | -0,176 % | -1,4 | -2,6 % | -3,2 % | +1,0 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), matières premières | 864 | -0,042 % | 0,292 % | -0,319 % | -3,0 | -0,400 % | -2,8 | -6,1 % | -8,0 % | -0,8 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), crypto | 1491 | +0,176 % | 0,500 % | -0,479 % | -1,0 | -0,312 % | -1,0 | -7,2 % | -6,6 % | +0,4 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), devises | 1663 | +0,001 % | 0,017 % | -0,027 % | -1,4 | -0,019 % | -0,8 | -0,5 % | -0,4 % | +0,1 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), indices | 1396 | +0,074 % | 0,047 % | +0,057 % | +0,8 | -0,107 % | -1,4 | +1,0 % | -1,7 % | +0,9 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), actions | 2237 | +0,298 % | 0,261 % | +0,076 % | +0,5 | -0,092 % | -0,5 | -1,2 % | -1,5 % | +1,7 | ne tient pas |
| contrôle : tous les lundis, tous les marchés | 20957 | +0,055 % | 0,210 % | -0,107 % | -1,7 | -0,296 % | -3,3 | -8,0 % | -14,9 % | -0,1 | perd, mangée par les frais |
| contrôle : tous les lundis, matières premières | 2293 | -0,009 % | 0,294 % | -0,297 % | -4,1 | -0,357 % | -3,9 | -15,5 % | -18,6 % | -0,7 | perd même sans frais |
| contrôle : tous les lundis, crypto | 3551 | -0,076 % | 0,500 % | -0,454 % | -1,4 | -0,769 % | -3,7 | -21,1 % | -40,2 % | -0,9 | perd même sans frais |
| contrôle : tous les lundis, devises | 4382 | +0,009 % | 0,017 % | -0,014 % | -1,3 | -0,018 % | -1,3 | -0,7 % | -0,9 % | +1,0 | perd, mangée par les frais |
| contrôle : tous les lundis, indices | 4231 | +0,044 % | 0,046 % | +0,000 % | +0,0 | -0,073 % | -1,4 | +0,0 % | -3,7 % | +0,4 | ne tient pas |
| contrôle : tous les lundis, actions | 6500 | +0,185 % | 0,259 % | -0,052 % | -0,5 | -0,169 % | -1,3 | -3,9 % | -8,0 % | +0,9 | perd, mangée par les frais |
| contrôle : mardi en baisse, tous les marchés | 10774 | +0,222 % | 0,218 % | -0,035 % | -0,4 | -0,004 % | -0,0 | -2,5 % | -0,1 % | +2,0 | perd, mangée par les frais |
| contrôle : mardi en baisse, matières premières | 1147 | +0,131 % | 0,296 % | -0,136 % | -1,6 | -0,259 % | -1,8 | -3,7 % | -6,8 % | +1,3 | perd, mangée par les frais |
| contrôle : mardi en baisse, crypto | 1877 | +0,548 % | 0,501 % | -0,144 % | -0,3 | +0,073 % | +0,2 | -2,7 % | +2,1 % | +1,6 | ne tient pas |
| contrôle : mardi en baisse, devises | 2136 | +0,005 % | 0,017 % | -0,014 % | -0,8 | -0,033 % | -1,2 | -0,4 % | -0,8 % | +0,3 | perd, mangée par les frais |
| contrôle : mardi en baisse, indices | 2099 | +0,098 % | 0,046 % | +0,047 % | +0,9 | -0,004 % | -0,0 | +1,2 % | -0,1 % | +1,5 | ne tient pas |
| contrôle : mardi en baisse, actions | 3515 | +0,282 % | 0,267 % | -0,029 % | -0,2 | +0,028 % | +0,1 | -5,0 % | +0,7 % | +1,6 | ne tient pas |
| contrôle : mercredi en baisse, tous les marchés | 10420 | -0,004 % | 0,218 % | -0,137 % | -1,2 | -0,413 % | -2,9 | -2,2 % | -10,6 % | -0,7 | perd même sans frais |
| contrôle : mercredi en baisse, matières premières | 1135 | +0,063 % | 0,295 % | -0,290 % | -2,6 | -0,175 % | -1,4 | -7,4 % | -4,7 % | +0,4 | perd, mangée par les frais |
| contrôle : mercredi en baisse, crypto | 1775 | -0,296 % | 0,499 % | -0,247 % | -0,5 | -1,280 % | -3,5 | +2,7 % | -33,9 % | -1,2 | perd même sans frais |
| contrôle : mercredi en baisse, devises | 2128 | -0,020 % | 0,017 % | -0,055 % | -2,5 | -0,025 % | -1,0 | -1,4 % | -0,6 % | -1,3 | perd même sans frais |
| contrôle : mercredi en baisse, indices | 1983 | +0,038 % | 0,046 % | -0,084 % | -1,0 | +0,067 % | +0,9 | -1,9 % | +1,7 % | +0,2 | ne tient pas |
| contrôle : mercredi en baisse, actions | 3399 | +0,111 % | 0,271 % | -0,135 % | -0,9 | -0,258 % | -1,3 | -4,8 % | -6,6 % | +0,0 | perd, mangée par les frais |
| contrôle : jeudi en baisse, tous les marchés | 10796 | -0,006 % | 0,220 % | -0,230 % | -2,5 | -0,288 % | -1,9 | -9,4 % | -7,6 % | -0,8 | perd même sans frais |
| contrôle : jeudi en baisse, matières premières | 1127 | -0,037 % | 0,302 % | -0,263 % | -3,1 | -0,530 % | -3,3 | -7,4 % | -13,1 % | -0,9 | perd même sans frais |
| contrôle : jeudi en baisse, crypto | 1918 | +0,018 % | 0,500 % | -0,552 % | -1,2 | -0,538 % | -1,5 | -18,5 % | -15,6 % | -0,2 | perd, mangée par les frais |
| contrôle : jeudi en baisse, devises | 2203 | +0,000 % | 0,017 % | -0,036 % | -1,8 | -0,002 % | -0,1 | -0,9 % | -0,1 % | -0,0 | perd, mangée par les frais |
| contrôle : jeudi en baisse, indices | 2046 | -0,017 % | 0,047 % | -0,097 % | -1,4 | -0,071 % | -0,7 | -2,4 % | -1,7 % | -0,8 | perd même sans frais |
| contrôle : jeudi en baisse, actions | 3502 | -0,007 % | 0,269 % | -0,321 % | -2,6 | -0,266 % | -1,5 | -11,2 % | -6,9 % | -1,1 | perd même sans frais |
| contrôle : vendredi en baisse, tous les marchés | 10446 | +0,091 % | 0,213 % | -0,182 % | -2,2 | -0,168 % | -1,7 | -5,7 % | -4,1 % | +0,6 | perd, mangée par les frais |
| contrôle : vendredi en baisse, matières premières | 1105 | +0,118 % | 0,298 % | -0,363 % | -3,3 | +0,009 % | +0,1 | -8,7 % | +0,2 % | +1,1 | ne tient pas |
| contrôle : vendredi en baisse, crypto | 1656 | +0,007 % | 0,500 % | -0,102 % | -0,3 | -0,932 % | -3,4 | -6,1 % | -21,3 % | -0,3 | perd, mangée par les frais |
| contrôle : vendredi en baisse, devises | 2154 | +0,055 % | 0,017 % | +0,010 % | +0,5 | +0,024 % | +1,2 | +0,3 % | +0,6 % | +3,9 | positive, sous la barre |
| contrôle : vendredi en baisse, indices | 1980 | +0,071 % | 0,047 % | -0,143 % | -1,7 | +0,169 % | +2,2 | -3,4 % | +3,9 % | +0,6 | ne tient pas |
| contrôle : vendredi en baisse, actions | 3551 | +0,156 % | 0,264 % | -0,300 % | -2,1 | +0,037 % | +0,2 | -8,8 % | +1,0 % | +0,4 | ne tient pas |
| contrôle : mardi en baisse, IT40 (un des trois meilleurs marchés à la sélection) | 278 | +0,237 % | 0,030 % | +0,252 % | +2,6 | +0,036 % | +0,2 | +6,0 % | +0,8 % | +2,5 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), MU (un des trois meilleurs marchés à la sélection) | 200 | +0,582 % | 0,070 % | +0,651 % | +2,3 | +0,160 % | +0,4 | +10,9 % | +2,7 % | +1,9 | positive, sous la barre |
| contrôle : vendredi en baisse, EURJPY (un des trois meilleurs marchés à la sélection) | 318 | +0,121 % | 0,012 % | +0,082 % | +2,3 | +0,091 % | +2,2 | +2,3 % | +2,1 % | +4,1 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lundi en baisse, stop à 2 ATR(14), marchés de la source | 290 | +0,029 % | 0,010 % | +0,009 % | +0,1 | -0,027 % | -0,1 | +0,2 % | -0,5 % | -0,3 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), tous les marchés | 1597 | +0,030 % | 0,096 % | -0,100 % | -0,6 | -0,058 % | -0,3 | -2,2 % | -1,2 % | -0,4 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), matières premières | 287 | +0,177 % | 0,092 % | +0,067 % | +0,4 | +0,077 % | +0,2 | +1,6 % | +2,0 % | +0,6 | positive, sous la barre |
| lundi en baisse, stop à 2 ATR(14), crypto | 124 | -0,213 % | 0,102 % | -0,383 % | -0,8 | -0,350 % | -0,5 | -8,8 % | -6,0 % | -0,6 | perd même sans frais |
| lundi en baisse, stop à 2 ATR(14), devises | 197 | +0,003 % | 0,052 % | -0,065 % | -1,6 | -0,039 % | -0,7 | -1,5 % | -0,9 % | -0,2 | perd, mangée par les frais |
| lundi en baisse, stop à 2 ATR(14), indices | 499 | +0,035 % | 0,016 % | +0,033 % | +0,4 | -0,081 % | -0,5 | +0,7 % | -1,7 % | -0,1 | ne tient pas |
| lundi en baisse, stop à 2 ATR(14), actions | 490 | +0,012 % | 0,195 % | -0,261 % | -0,7 | -0,069 % | -0,1 | -5,7 % | -1,3 % | -0,5 | perd, mangée par les frais |
| lundi en baisse, sans stop, marchés de la source | 290 | +0,033 % | 0,010 % | +0,009 % | +0,1 | -0,016 % | -0,1 | +0,2 % | -0,3 % | -0,2 | ne tient pas |
| lundi en baisse, sans stop, tous les marchés | 1597 | +0,030 % | 0,096 % | -0,098 % | -0,6 | -0,066 % | -0,3 | -2,2 % | -1,4 % | -0,4 | perd, mangée par les frais |
| lundi en baisse, sans stop, matières premières | 287 | +0,177 % | 0,092 % | +0,067 % | +0,4 | +0,077 % | +0,2 | +1,6 % | +2,0 % | +0,6 | positive, sous la barre |
| lundi en baisse, sans stop, crypto | 124 | -0,153 % | 0,102 % | -0,312 % | -0,6 | -0,333 % | -0,5 | -7,2 % | -5,7 % | -0,5 | perd même sans frais |
| lundi en baisse, sans stop, devises | 197 | +0,005 % | 0,052 % | -0,065 % | -1,6 | -0,032 % | -0,6 | -1,5 % | -0,7 % | -0,1 | perd, mangée par les frais |
| lundi en baisse, sans stop, indices | 499 | +0,031 % | 0,016 % | +0,035 % | +0,4 | -0,096 % | -0,5 | +0,7 % | -2,0 % | -0,2 | ne tient pas |
| lundi en baisse, sans stop, actions | 490 | -0,001 % | 0,195 % | -0,273 % | -0,7 | -0,086 % | -0,2 | -5,9 % | -1,7 % | -0,5 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), marchés de la source | 82 | -0,085 % | 0,010 % | -0,185 % | -1,3 | -0,011 % | -0,0 | -0,9 % | -0,1 % | -1,0 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), tous les marchés | 532 | +0,024 % | 0,103 % | -0,240 % | -1,0 | +0,150 % | +0,6 | -1,6 % | +1,2 % | -0,3 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), matières premières | 90 | -0,045 % | 0,101 % | -0,316 % | -1,1 | +0,147 % | +0,4 | -2,4 % | +1,2 % | -0,4 | ne tient pas |
| lundi en baisse et IBS sous 0,2 (hypothèse), crypto | 37 | -0,226 % | 0,099 % | -0,339 % | -0,3 | -0,466 % | -0,3 | -1,9 % | -3,5 % | -0,3 | trop peu de trades |
| lundi en baisse et IBS sous 0,2 (hypothèse), devises | 74 | +0,048 % | 0,055 % | -0,020 % | -0,3 | -0,008 % | -0,1 | -0,1 % | -0,1 % | +0,9 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), indices | 154 | -0,107 % | 0,016 % | -0,169 % | -1,2 | -0,103 % | -0,4 | -1,0 % | -0,8 % | -1,2 | perd même sans frais |
| lundi en baisse et IBS sous 0,2 (hypothèse), actions | 177 | +0,215 % | 0,202 % | -0,330 % | -0,6 | +0,588 % | +1,1 | -2,4 % | +4,9 % | +0,1 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), marchés de la source | 203 | +0,000 % | 0,010 % | -0,058 % | -0,4 | +0,017 % | +0,1 | -0,8 % | +0,3 % | -0,4 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), tous les marchés | 1164 | +0,026 % | 0,097 % | -0,169 % | -0,9 | +0,063 % | +0,2 | -2,7 % | +1,0 % | -0,4 | ne tient pas |
| lundi en baisse et IBS sous 0,5 (hypothèse), matières premières | 217 | +0,171 % | 0,093 % | +0,023 % | +0,1 | +0,142 % | +0,4 | +0,4 % | +2,7 % | +0,5 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), crypto | 103 | +0,025 % | 0,102 % | -0,178 % | -0,3 | -0,021 % | -0,0 | -3,4 % | -0,3 % | -0,1 | perd, mangée par les frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), devises | 156 | -0,010 % | 0,051 % | -0,077 % | -1,8 | -0,051 % | -0,8 | -1,4 % | -0,9 % | -0,5 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), indices | 340 | -0,020 % | 0,016 % | -0,025 % | -0,2 | -0,124 % | -0,6 | -0,4 % | -1,9 % | -0,6 | perd même sans frais |
| lundi en baisse et IBS sous 0,5 (hypothèse), actions | 348 | -0,003 % | 0,198 % | -0,467 % | -1,0 | +0,264 % | +0,4 | -6,8 % | +4,1 % | -0,4 | ne tient pas |
| contrôle : tous les lundis, marchés de la source | 760 | +0,000 % | 0,010 % | -0,043 % | -0,6 | -0,008 % | -0,1 | -2,3 % | -0,4 % | -0,9 | perd, mangée par les frais |
| contrôle : tous les lundis, tous les marchés | 3711 | -0,045 % | 0,090 % | -0,144 % | -1,2 | -0,190 % | -1,0 | -7,3 % | -9,6 % | -1,4 | perd même sans frais |
| contrôle : tous les lundis, matières premières | 612 | +0,087 % | 0,091 % | -0,042 % | -0,3 | +0,027 % | +0,1 | -2,2 % | +1,4 % | -0,1 | ne tient pas |
| contrôle : tous les lundis, crypto | 308 | -0,390 % | 0,104 % | -0,478 % | -1,7 | -0,726 % | -2,1 | -25,1 % | -37,9 % | -1,9 | perd même sans frais |
| contrôle : tous les lundis, devises | 459 | +0,015 % | 0,052 % | -0,055 % | -2,5 | -0,024 % | -0,9 | -2,9 % | -1,3 % | +0,4 | perd, mangée par les frais |
| contrôle : tous les lundis, indices | 1213 | -0,011 % | 0,015 % | -0,057 % | -0,9 | -0,031 % | -0,3 | -2,9 % | -1,6 % | -1,1 | perd même sans frais |
| contrôle : tous les lundis, actions | 1119 | -0,085 % | 0,184 % | -0,238 % | -0,8 | -0,406 % | -1,0 | -11,4 % | -19,1 % | -1,1 | perd même sans frais |
| contrôle : mardi en baisse, marchés de la source | 375 | +0,155 % | 0,010 % | +0,161 % | +0,9 | +0,039 % | +0,2 | +4,1 % | +1,0 % | +0,8 | positive, sous la barre |
| contrôle : mardi en baisse, tous les marchés | 1919 | +0,221 % | 0,096 % | +0,256 % | +1,1 | -0,227 % | -0,9 | +6,7 % | -6,0 % | +0,8 | ne tient pas |
| contrôle : mardi en baisse, matières premières | 288 | +0,397 % | 0,090 % | +0,344 % | +1,9 | +0,181 % | +0,5 | +8,4 % | +4,5 % | +1,9 | positive, sous la barre |
| contrôle : mardi en baisse, crypto | 172 | +0,450 % | 0,102 % | +0,674 % | +1,6 | -0,479 % | -0,9 | +19,2 % | -14,8 % | +1,3 | ne tient pas |
| contrôle : mardi en baisse, devises | 222 | -0,001 % | 0,046 % | -0,030 % | -0,7 | -0,110 % | -2,0 | -0,8 % | -2,7 % | -0,1 | perd même sans frais |
| contrôle : mardi en baisse, indices | 591 | +0,167 % | 0,015 % | +0,147 % | +1,2 | +0,095 % | +0,6 | +3,7 % | +2,4 % | +1,2 | positive, sous la barre |
| contrôle : mardi en baisse, actions | 646 | +0,206 % | 0,189 % | +0,312 % | +0,6 | -0,656 % | -1,3 | +8,5 % | -18,6 % | +0,1 | ne tient pas |
| contrôle : mercredi en baisse, marchés de la source | 337 | +0,143 % | 0,011 % | +0,141 % | +1,3 | +0,052 % | +0,3 | +3,1 % | +1,3 % | +0,9 | positive, sous la barre |
| contrôle : mercredi en baisse, tous les marchés | 1768 | +0,046 % | 0,100 % | -0,025 % | -0,2 | -0,177 % | -0,6 | -0,6 % | -4,5 % | -0,2 | perd, mangée par les frais |
| contrôle : mercredi en baisse, matières premières | 276 | +0,270 % | 0,092 % | +0,141 % | +0,9 | +0,213 % | +0,7 | +3,4 % | +4,8 % | +1,4 | positive, sous la barre |
| contrôle : mercredi en baisse, crypto | 150 | -0,388 % | 0,115 % | -0,280 % | -0,7 | -1,213 % | -1,7 | -7,3 % | -29,7 % | -1,3 | perd même sans frais |
| contrôle : mercredi en baisse, devises | 219 | -0,037 % | 0,046 % | -0,085 % | -1,9 | -0,101 % | -1,4 | -2,0 % | -2,8 % | -1,1 | perd même sans frais |
| contrôle : mercredi en baisse, indices | 546 | +0,165 % | 0,015 % | +0,172 % | +1,6 | +0,041 % | +0,3 | +3,9 % | +1,0 % | +1,4 | positive, sous la barre |
| contrôle : mercredi en baisse, actions | 577 | -0,029 % | 0,199 % | -0,205 % | -0,5 | -0,339 % | -0,6 | -4,9 % | -9,0 % | -0,6 | perd même sans frais |
| contrôle : jeudi en baisse, marchés de la source | 348 | -0,139 % | 0,010 % | -0,163 % | -0,8 | -0,191 % | -0,8 | -3,7 % | -4,9 % | -1,4 | perd même sans frais |
| contrôle : jeudi en baisse, tous les marchés | 1869 | -0,044 % | 0,100 % | -0,096 % | -0,5 | -0,305 % | -0,8 | -2,4 % | -8,5 % | -0,8 | perd même sans frais |
| contrôle : jeudi en baisse, matières premières | 281 | -0,108 % | 0,097 % | -0,198 % | -1,1 | -0,262 % | -0,5 | -4,5 % | -6,9 % | -1,0 | perd même sans frais |
| contrôle : jeudi en baisse, crypto | 176 | -0,280 % | 0,097 % | -0,199 % | -0,5 | -0,905 % | -1,2 | -5,8 % | -28,9 % | -0,7 | perd même sans frais |
| contrôle : jeudi en baisse, devises | 232 | +0,039 % | 0,054 % | -0,006 % | -0,2 | -0,056 % | -1,1 | -0,2 % | -1,6 % | +1,2 | perd, mangée par les frais |
| contrôle : jeudi en baisse, indices | 540 | -0,149 % | 0,014 % | -0,229 % | -1,3 | -0,115 % | -0,6 | -4,9 % | -3,1 % | -1,6 | perd même sans frais |
| contrôle : jeudi en baisse, actions | 640 | +0,108 % | 0,192 % | +0,049 % | +0,1 | -0,425 % | -0,6 | +1,3 % | -12,1 % | -0,3 | ne tient pas |
| contrôle : vendredi en baisse, marchés de la source | 345 | +0,287 % | 0,011 % | +0,159 % | +1,2 | +0,309 % | +1,5 | +3,6 % | +7,8 % | +2,0 | positive, sous la barre |
| contrôle : vendredi en baisse, tous les marchés | 1835 | +0,351 % | 0,096 % | +0,231 % | +1,4 | +0,130 % | +0,4 | +5,7 % | +3,4 % | +1,9 | positive, sous la barre |
| contrôle : vendredi en baisse, matières premières | 290 | +0,334 % | 0,093 % | +0,385 % | +1,9 | -0,222 % | -0,5 | +9,6 % | -5,3 % | +1,3 | ne tient pas |
| contrôle : vendredi en baisse, crypto | 157 | -0,172 % | 0,101 % | -0,163 % | -0,6 | -0,621 % | -1,2 | -4,0 % | -19,5 % | -0,7 | perd même sans frais |
| contrôle : vendredi en baisse, devises | 233 | +0,086 % | 0,061 % | -0,003 % | -0,1 | +0,008 % | +0,1 | -0,1 % | +0,2 % | +2,4 | ne tient pas |
| contrôle : vendredi en baisse, indices | 578 | +0,242 % | 0,016 % | +0,127 % | +1,1 | +0,228 % | +1,4 | +3,1 % | +5,7 % | +1,9 | positive, sous la barre |
| contrôle : vendredi en baisse, actions | 577 | +0,719 % | 0,191 % | +0,457 % | +1,1 | +0,469 % | +0,7 | +10,9 % | +12,3 % | +1,6 | positive, sous la barre |
| contrôle : mercredi en baisse, GOLD (un des trois meilleurs marchés à la sélection) | 67 | +0,362 % | 0,016 % | +0,466 % | +3,0 | +0,012 % | +0,0 | +11,0 % | +0,3 % | +1,8 | positive, sous la barre |
| contrôle : mardi en baisse, SILVER (un des trois meilleurs marchés à la sélection) | 70 | +0,634 % | 0,119 % | +0,584 % | +2,5 | +0,325 % | +0,4 | +13,7 % | +8,0 % | +1,8 | positive, sous la barre |
| lundi en baisse et IBS sous 0,5 (hypothèse), GOLD (un des trois meilleurs marchés à la sélection) | 54 | +0,156 % | 0,017 % | +0,249 % | +2,5 | -0,106 % | -0,4 | +4,4 % | -2,1 % | +0,7 | ne tient pas |

### Mardi de rebond, version actions

Source : StrategyQuant (Ellie Souckova) (https://strategyquant.com/blog/tuesday-reversal-strategy-tested-on-nasdaq-100-and-sp-500-stocks/). Actions du Nasdaq 100, 20 ans, 0,1 % de frais : environ 5 900 trades, 66 % de gagnants, facteur de profit 1,35.

Règle codée : lundi qui clôture à moins de 99 % de son ouverture, au-dessus de la moyenne 200 jours de la veille : achat à l'ouverture suivante ; sortie quand la clôture dépasse celle d'il y a deux jours, ou après 10 jours. Sans stop.

Relecture de la source : règle lue dans l'article.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de l'article, marchés de la source | 487 | +0,736 % | 0,266 % | +0,160 % | +0,4 | +0,586 % | +1,3 | +0,6 % | +5,0 % | +0,5 | positive, sous la barre |
| réglages de l'article, tous les marchés | 1089 | +0,477 % | 0,153 % | +0,103 % | +0,4 | +0,401 % | +1,4 | +0,2 % | +2,1 % | +0,4 | positive, sous la barre |
| réglages de l'article, matières premières | 238 | +0,313 % | 0,094 % | +0,026 % | +0,1 | +0,395 % | +1,0 | +0,1 % | +2,3 % | +0,6 | positive, sous la barre |
| réglages de l'article, crypto | 136 | +0,154 % | 0,075 % | -0,530 % | -0,5 | +0,301 % | +0,6 | -3,5 % | +2,7 % | -0,8 | ne tient pas |
| réglages de l'article, devises | 7 | -0,217 % | 0,008 % | -0,057 % | -0,1 | -0,759 % | n. d. | -0,0 % | -0,1 % | -0,5 | trop peu de trades |
| réglages de l'article, indices | 221 | +0,305 % | 0,019 % | +0,386 % | +1,0 | -0,132 % | -0,4 | +0,9 % | -0,3 % | +0,6 | ne tient pas |
| réglages de l'article, OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 69 | +0,650 % | 0,047 % | +0,838 % | +1,6 | -0,090 % | -0,1 | +5,0 % | -0,5 % | +1,5 | ne tient pas |
| réglages de l'article, AMD (un des trois meilleurs marchés à la sélection) | 103 | +0,885 % | 0,093 % | +0,692 % | +1,2 | +0,773 % | +0,8 | +5,4 % | +7,9 % | +0,6 | positive, sous la barre |
| réglages de l'article, US100 (un des trois meilleurs marchés à la sélection) | 47 | +0,513 % | 0,006 % | +0,382 % | +1,0 | +0,520 % | +1,1 | +1,5 % | +2,1 % | +1,0 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de l'article, marchés de la source | 762 | +0,801 % | 0,282 % | +0,512 % | +2,3 | +0,379 % | +1,1 | +2,5 % | +2,7 % | +2,7 | positive, sous la barre |
| réglages de l'article, tous les marchés | 1676 | +0,437 % | 0,324 % | -0,109 % | -0,3 | +0,124 % | +0,4 | -1,5 % | +0,7 % | +1,1 | ne tient pas |
| réglages de l'article, matières premières | 227 | -0,084 % | 0,323 % | -0,519 % | -1,3 | -0,355 % | -0,8 | -2,6 % | -2,0 % | -0,6 | perd même sans frais |
| réglages de l'article, crypto | 493 | +0,216 % | 0,500 % | -1,365 % | -1,0 | -0,063 % | -0,1 | -8,2 % | -0,5 % | +0,1 | perd, mangée par les frais |
| réglages de l'article, devises | 31 | +0,414 % | 0,017 % | +0,395 % | +1,4 | -0,012 % | n. d. | +0,2 % | -0,0 % | +1,6 | trop peu de trades |
| réglages de l'article, indices | 163 | +0,132 % | 0,047 % | -0,206 % | -0,4 | +0,284 % | +0,8 | -0,3 % | +0,7 % | +0,2 | ne tient pas |
| réglages de l'article, AAPL (un des trois meilleurs marchés à la sélection) | 61 | +1,244 % | 0,092 % | +1,374 % | +4,2 | +0,698 % | +1,4 | +6,0 % | +4,6 % | +3,6 | pas confirmée |
| réglages de l'article, MSFT (un des trois meilleurs marchés à la sélection) | 51 | +1,192 % | 0,103 % | +0,961 % | +3,1 | +1,167 % | +1,4 | +4,3 % | +4,4 % | +3,2 | pas confirmée |
| réglages de l'article, MU (un des trois meilleurs marchés à la sélection) | 78 | +1,218 % | 0,070 % | +0,953 % | +1,8 | +1,244 % | +1,2 | +5,1 % | +11,0 % | +1,4 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de l'article, marchés de la source | 134 | +0,987 % | 0,169 % | +0,542 % | +0,7 | +1,215 % | +1,4 | +3,0 % | +7,5 % | +1,5 | positive, sous la barre |
| réglages de l'article, tous les marchés | 265 | +0,794 % | 0,117 % | +0,428 % | +1,0 | +0,998 % | +1,6 | +1,6 % | +3,9 % | +1,7 | positive, sous la barre |
| réglages de l'article, matières premières | 70 | +0,707 % | 0,086 % | +0,162 % | +0,3 | +1,175 % | +1,3 | +0,8 % | +9,1 % | +0,9 | trop peu de trades |
| réglages de l'article, crypto | 32 | +0,955 % | 0,064 % | +1,013 % | +1,2 | -0,824 % | -0,9 | +6,8 % | -2,2 % | +1,1 | trop peu de trades |
| réglages de l'article, devises | 2 | -0,754 % | 0,039 % | -0,095 % | n. d. | -1,581 % | n. d. | -0,0 % | -0,8 % | n. d. | trop peu de trades |
| réglages de l'article, indices | 27 | -0,017 % | 0,015 % | -0,291 % | -0,7 | +0,512 % | +0,4 | -0,4 % | +0,5 % | -0,6 | trop peu de trades |

### Variantes RSI de Connors

Source : Larry Connors et Cesar Alvarez, repris par Autochartist, WH SelfInvest, TuringTrader (https://trader.autochartist.com/?p=66427). RSI cumulé, S&P 500 1993-2007 : 50 trades, 88 % de gagnants, +1,26 % par trade. RSI-25, 2009-2017 : 62 trades, 97 % de gagnants, +1,32 %. Tous sans frais, chiffres du vendeur.

Règle codée : toujours au-dessus de la moyenne 200 jours, à la clôture, sans stop. RSI cumulé : RSI(2) du jour plus celui de la veille sous 35 (ou 50), sortie au RSI(2) au-dessus de 65. R3 : RSI(2) en baisse trois jours de suite, parti de sous 60, arrivé sous 10, sortie au-dessus de 70. RSI-25 : RSI(4) sous 25, une moitié ; l'autre moitié s'il passe sous 20 ; sortie au-dessus de 55. TPS : RSI(2) sous 25 deux jours de suite, 10 % de la position, puis 20, 30 et 40 % à chaque clôture sous le dernier prix d'achat ; sortie au RSI(2) au-dessus de 70. Trois jours : sous la moyenne 5 jours après trois bougies au haut et au bas plus bas que la veille, sortie au-dessus de la moyenne 5 jours. À compter comme une seule idée avec le RSI(2). Deux garde-fous ajoutés au TPS, absents de la source, parce qu'une position chargée quatre fois sans stop peut perdre plus du tiers de sa mise : sortie au plus tard à la clôture du quinzième jour, ou sortie à la première clôture où la position perd 15 % de la mise pleine.

Relecture de la source : règles confirmées ; R3 sur 11 à 17 trades seulement, TPS et Trois jours sans chiffres lisibles.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI cumulé sous 35, marchés de la source | 674 | +0,244 % | 0,019 % | +0,067 % | +0,4 | +0,130 % | +0,9 | +0,4 % | +1,2 % | +0,7 | positive, sous la barre |
| RSI cumulé sous 35, tous les marchés | 1660 | +0,478 % | 0,089 % | +0,312 % | +1,6 | +0,188 % | +0,9 | +1,8 % | +1,5 % | +0,0 | positive, sous la barre |
| RSI cumulé sous 35, matières premières | 260 | +0,106 % | 0,074 % | +0,028 % | +0,1 | -0,242 % | -0,5 | +0,1 % | -1,6 % | -0,7 | ne tient pas |
| RSI cumulé sous 35, crypto | 138 | +1,775 % | 0,075 % | +1,376 % | +1,1 | +1,490 % | +3,2 | +8,4 % | +14,6 % | +1,3 | positive, sous la barre |
| RSI cumulé sous 35, devises | 182 | +0,010 % | 0,008 % | -0,076 % | -0,7 | -0,029 % | -0,2 | -0,3 % | -0,2 % | +0,0 | perd, mangée par les frais |
| RSI cumulé sous 35, actions | 406 | +0,875 % | 0,255 % | +0,924 % | +1,6 | +0,093 % | +0,2 | +3,1 % | +0,7 % | -0,6 | positive, sous la barre |
| RSI cumulé sous 50, marchés de la source | 946 | +0,245 % | 0,019 % | +0,074 % | +0,4 | +0,135 % | +1,0 | +0,6 % | +1,8 % | +0,8 | positive, sous la barre |
| RSI cumulé sous 50, tous les marchés | 2311 | +0,428 % | 0,087 % | +0,248 % | +1,5 | +0,161 % | +0,8 | +2,0 % | +1,8 % | -0,1 | positive, sous la barre |
| RSI cumulé sous 50, matières premières | 359 | +0,223 % | 0,074 % | +0,113 % | +0,4 | -0,070 % | -0,2 | +0,8 % | -0,6 % | -0,3 | ne tient pas |
| RSI cumulé sous 50, crypto | 190 | +0,921 % | 0,075 % | +0,782 % | +0,8 | +0,420 % | +0,8 | +6,3 % | +5,8 % | +0,1 | positive, sous la barre |
| RSI cumulé sous 50, devises | 265 | -0,019 % | 0,008 % | -0,145 % | -1,3 | +0,005 % | +0,0 | -0,9 % | +0,0 % | -0,4 | ne tient pas |
| RSI cumulé sous 50, actions | 551 | +0,918 % | 0,255 % | +0,817 % | +1,6 | +0,263 % | +0,5 | +3,9 % | +2,5 % | -0,5 | positive, sous la barre |
| R3, marchés de la source | 270 | +0,176 % | 0,019 % | -0,319 % | -0,7 | +0,378 % | +1,4 | -0,7 % | +1,5 % | -0,1 | ne tient pas |
| R3, tous les marchés | 725 | +0,967 % | 0,100 % | +0,764 % | +2,7 | +0,667 % | +2,1 | +2,0 % | +2,4 % | +1,9 | positive, sous la barre |
| R3, matières premières | 116 | +0,246 % | 0,078 % | +0,169 % | +0,3 | -0,138 % | -0,2 | +0,4 % | -0,4 % | -0,4 | ne tient pas |
| R3, crypto | 54 | +2,951 % | 0,075 % | +3,190 % | +2,0 | +2,204 % | +2,9 | +7,0 % | +9,0 % | +2,5 | trop peu de trades |
| R3, devises | 90 | +0,117 % | 0,008 % | +0,187 % | +1,3 | -0,116 % | -0,6 | +0,4 % | -0,4 % | +0,9 | ne tient pas |
| R3, actions | 195 | +2,334 % | 0,273 % | +2,912 % | +3,5 | +1,176 % | +1,5 | +5,0 % | +4,3 % | +1,8 | positive, sous la barre |
| RSI-25, achat en deux fois, marchés de la source | 832 | +0,159 % | 0,010 % | -0,067 % | -0,2 | +0,204 % | +1,7 | -0,5 % | +2,3 % | +0,0 | ne tient pas |
| RSI-25, achat en deux fois, tous les marchés | 1957 | +0,395 % | 0,043 % | +0,137 % | +0,6 | +0,376 % | +2,5 | +1,0 % | +3,5 % | +0,3 | positive, sous la barre |
| RSI-25, achat en deux fois, matières premières | 305 | +0,193 % | 0,037 % | +0,033 % | +0,1 | +0,148 % | +0,4 | +0,2 % | +1,1 % | -0,2 | positive, sous la barre |
| RSI-25, achat en deux fois, crypto | 156 | +1,183 % | 0,038 % | +1,186 % | +2,2 | +0,733 % | +1,4 | +7,8 % | +8,4 % | +1,5 | positive, sous la barre |
| RSI-25, achat en deux fois, devises | 219 | +0,029 % | 0,004 % | +0,036 % | +0,4 | -0,088 % | -0,9 | +0,2 % | -0,7 % | +0,2 | ne tient pas |
| RSI-25, achat en deux fois, actions | 445 | +0,878 % | 0,131 % | +0,444 % | +1,1 | +0,772 % | +2,1 | +1,6 % | +6,2 % | +0,1 | positive, sous la barre |
| TPS, achat en quatre fois, marchés de la source | 1616 | +0,085 % | 0,004 % | +0,013 % | +0,2 | +0,102 % | +2,7 | +0,2 % | +2,3 % | +0,9 | positive, sous la barre |
| TPS, achat en quatre fois, tous les marchés | 4174 | +0,199 % | 0,018 % | +0,147 % | +3,5 | +0,156 % | +3,2 | +1,9 % | +3,2 % | +2,7 | gagne avec le marché, pas mieux que lui |
| TPS, achat en quatre fois, matières premières | 690 | +0,104 % | 0,016 % | +0,070 % | +0,7 | +0,054 % | +0,6 | +0,9 % | +1,0 % | +0,3 | positive, sous la barre |
| TPS, achat en quatre fois, crypto | 339 | +0,538 % | 0,014 % | +0,539 % | +3,4 | +0,425 % | +4,8 | +7,6 % | +10,7 % | +4,2 | gagne avec le marché, pas mieux que lui |
| TPS, achat en quatre fois, devises | 506 | +0,016 % | 0,002 % | +0,009 % | +0,3 | -0,009 % | -0,3 | +0,1 % | -0,2 % | +0,5 | ne tient pas |
| TPS, achat en quatre fois, actions | 1023 | +0,422 % | 0,052 % | +0,463 % | +3,6 | +0,241 % | +1,6 | +3,3 % | +4,5 % | +1,5 | positive, sous la barre |
| TPS, quinze jours au plus (garde-fou maison), marchés de la source | 1624 | +0,077 % | 0,004 % | -0,000 % | -0,0 | +0,101 % | +2,7 | -0,0 % | +2,3 % | +0,7 | ne tient pas |
| TPS, quinze jours au plus (garde-fou maison), tous les marchés | 4192 | +0,191 % | 0,018 % | +0,142 % | +3,2 | +0,146 % | +2,8 | +1,8 % | +3,0 % | +2,5 | gagne avec le marché, pas mieux que lui |
| TPS, quinze jours au plus (garde-fou maison), matières premières | 690 | +0,107 % | 0,016 % | +0,105 % | +1,3 | +0,013 % | +0,1 | +1,3 % | +0,2 % | +0,6 | positive, sous la barre |
| TPS, quinze jours au plus (garde-fou maison), crypto | 341 | +0,539 % | 0,014 % | +0,539 % | +3,4 | +0,430 % | +5,0 | +7,6 % | +10,9 % | +4,4 | gagne avec le marché, pas mieux que lui |
| TPS, quinze jours au plus (garde-fou maison), devises | 506 | +0,009 % | 0,002 % | +0,008 % | +0,2 | -0,021 % | -0,6 | +0,1 % | -0,4 % | +0,2 | ne tient pas |
| TPS, quinze jours au plus (garde-fou maison), actions | 1031 | +0,400 % | 0,052 % | +0,431 % | +3,2 | +0,230 % | +1,5 | +2,9 % | +4,3 % | +1,4 | positive, sous la barre |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), marchés de la source | 1616 | +0,100 % | 0,004 % | +0,041 % | +0,7 | +0,102 % | +2,7 | +0,6 % | +2,3 % | +1,6 | positive, sous la barre |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), tous les marchés | 4195 | +0,180 % | 0,018 % | +0,141 % | +3,3 | +0,126 % | +2,3 | +1,7 % | +2,6 % | +2,3 | gagne avec le marché, pas mieux que lui |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), matières premières | 690 | +0,094 % | 0,016 % | +0,074 % | +0,8 | +0,024 % | +0,2 | +0,9 % | +0,4 % | +0,3 | positive, sous la barre |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), crypto | 338 | +0,467 % | 0,014 % | +0,375 % | +1,4 | +0,425 % | +4,8 | +5,3 % | +10,7 % | +2,7 | positive, sous la barre |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), devises | 506 | +0,016 % | 0,002 % | +0,009 % | +0,3 | -0,009 % | -0,3 | +0,1 % | -0,2 % | +0,5 | ne tient pas |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), actions | 1045 | +0,348 % | 0,052 % | +0,417 % | +3,0 | +0,153 % | +1,0 | +2,9 % | +2,9 % | +1,1 | positive, sous la barre |
| Trois jours de plus bas, marchés de la source | 406 | +0,279 % | 0,018 % | +0,138 % | +0,8 | +0,177 % | +1,3 | +0,5 % | +1,0 % | +1,3 | positive, sous la barre |
| Trois jours de plus bas, tous les marchés | 1127 | +0,551 % | 0,096 % | +0,279 % | +1,5 | +0,428 % | +1,9 | +1,1 % | +2,4 % | +1,1 | positive, sous la barre |
| Trois jours de plus bas, matières premières | 191 | -0,060 % | 0,083 % | -0,031 % | -0,1 | -0,549 % | -1,0 | -0,1 % | -2,6 % | -1,0 | perd même sans frais |
| Trois jours de plus bas, crypto | 76 | +1,654 % | 0,076 % | +0,900 % | +0,6 | +1,849 % | +2,7 | +3,3 % | +9,2 % | +1,2 | trop peu de trades |
| Trois jours de plus bas, devises | 134 | -0,101 % | 0,008 % | -0,209 % | -1,4 | -0,082 % | -0,7 | -0,6 % | -0,4 % | -1,1 | perd même sans frais |
| Trois jours de plus bas, actions | 320 | +1,271 % | 0,245 % | +0,911 % | +1,6 | +0,913 % | +1,7 | +2,4 % | +5,6 % | +1,0 | positive, sous la barre |
| TPS, achat en quatre fois, SHOP (un des trois meilleurs marchés à la sélection) | 191 | +0,309 % | 0,132 % | +0,525 % | +4,4 | -0,398 % | -1,3 | +9,2 % | -8,0 % | +1,1 | à la portée du hasard : 1,0 % des marchés fabriqués font aussi bien |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), SHOP (un des trois meilleurs marchés à la sélection) | 196 | +0,231 % | 0,131 % | +0,525 % | +4,4 | -0,540 % | -1,3 | +9,2 % | -11,5 % | +0,6 | à la portée du hasard : 1,0 % des marchés fabriqués font aussi bien |
| TPS, achat en quatre fois, AMD (un des trois meilleurs marchés à la sélection) | 228 | +0,752 % | 0,018 % | +0,790 % | +3,8 | +0,560 % | +2,9 | +14,2 % | +11,8 % | +3,2 | gagne avec le marché, pas mieux que lui |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI cumulé sous 35, marchés de la source | 552 | +0,195 % | 0,044 % | -0,165 % | -0,5 | +0,247 % | +1,7 | -0,9 % | +2,2 % | +0,3 | ne tient pas |
| RSI cumulé sous 35, tous les marchés | 2558 | +0,472 % | 0,195 % | +0,129 % | +0,7 | +0,134 % | +0,7 | +0,1 % | +1,0 % | +1,4 | positive, sous la barre |
| RSI cumulé sous 35, matières premières | 222 | +0,163 % | 0,274 % | -0,029 % | -0,1 | -0,553 % | -1,2 | -0,4 % | -2,8 % | -0,1 | perd, mangée par les frais |
| RSI cumulé sous 35, crypto | 390 | +1,014 % | 0,502 % | -0,123 % | -0,1 | +0,320 % | +0,6 | -1,4 % | +2,4 % | +1,3 | ne tient pas |
| RSI cumulé sous 35, devises | 456 | +0,057 % | 0,017 % | -0,060 % | -0,8 | +0,061 % | +0,6 | -0,3 % | +0,4 % | +1,2 | ne tient pas |
| RSI cumulé sous 35, actions | 938 | +0,686 % | 0,223 % | +0,472 % | +2,0 | +0,095 % | +0,2 | +2,1 % | +0,7 % | +0,7 | positive, sous la barre |
| RSI cumulé sous 50, marchés de la source | 767 | +0,159 % | 0,043 % | -0,072 % | -0,3 | +0,069 % | +0,5 | -0,6 % | +0,8 % | +0,2 | ne tient pas |
| RSI cumulé sous 50, tous les marchés | 3501 | +0,323 % | 0,195 % | -0,060 % | -0,4 | +0,029 % | +0,2 | -1,9 % | +0,3 % | +0,4 | ne tient pas |
| RSI cumulé sous 50, matières premières | 324 | +0,139 % | 0,276 % | -0,122 % | -0,4 | -0,463 % | -1,1 | -1,2 % | -3,3 % | -0,2 | perd, mangée par les frais |
| RSI cumulé sous 50, crypto | 537 | +0,393 % | 0,501 % | -0,995 % | -0,7 | -0,215 % | -0,4 | -6,1 % | -2,2 % | +0,2 | perd, mangée par les frais |
| RSI cumulé sous 50, devises | 637 | +0,061 % | 0,017 % | -0,042 % | -0,7 | +0,044 % | +0,6 | -0,3 % | +0,4 % | +1,5 | ne tient pas |
| RSI cumulé sous 50, actions | 1236 | +0,576 % | 0,227 % | +0,147 % | +0,6 | +0,280 % | +0,8 | -0,4 % | +2,9 % | +0,3 | positive, sous la barre |
| R3, marchés de la source | 229 | +0,121 % | 0,048 % | -0,586 % | -0,8 | +0,503 % | +3,0 | -1,3 % | +1,9 % | +0,0 | ne tient pas |
| R3, tous les marchés | 1129 | +0,688 % | 0,205 % | +0,379 % | +1,4 | +0,251 % | +0,7 | +0,7 % | +0,8 % | +1,6 | positive, sous la barre |
| R3, matières premières | 89 | +0,045 % | 0,297 % | -0,326 % | -0,5 | -0,502 % | -0,6 | -0,7 % | -1,0 % | -0,3 | perd, mangée par les frais |
| R3, crypto | 168 | +1,775 % | 0,504 % | +0,292 % | +0,1 | +1,161 % | +1,5 | -0,6 % | +3,6 % | +2,2 | positive, sous la barre |
| R3, devises | 213 | +0,085 % | 0,016 % | +0,097 % | +0,9 | -0,180 % | -0,8 | +0,2 % | -0,5 % | +1,0 | ne tient pas |
| R3, actions | 430 | +0,997 % | 0,245 % | +1,232 % | +3,0 | -0,189 % | -0,2 | +3,6 % | -0,7 % | +0,7 | ne tient pas |
| RSI-25, achat en deux fois, marchés de la source | 645 | +0,122 % | 0,021 % | -0,142 % | -0,4 | +0,180 % | +2,0 | -0,9 % | +1,8 % | -0,0 | ne tient pas |
| RSI-25, achat en deux fois, tous les marchés | 2893 | +0,329 % | 0,097 % | +0,092 % | +0,5 | +0,134 % | +0,8 | +0,6 % | +1,1 % | +0,7 | positive, sous la barre |
| RSI-25, achat en deux fois, matières premières | 251 | +0,085 % | 0,133 % | +0,014 % | +0,0 | -0,385 % | -1,3 | +0,0 % | -2,3 % | -0,4 | ne tient pas |
| RSI-25, achat en deux fois, crypto | 464 | +1,065 % | 0,253 % | +0,813 % | +1,0 | +0,435 % | +0,7 | +2,7 % | +3,6 % | +1,6 | positive, sous la barre |
| RSI-25, achat en deux fois, devises | 528 | +0,054 % | 0,008 % | +0,006 % | +0,1 | -0,008 % | -0,1 | +0,0 % | -0,1 % | +1,1 | ne tient pas |
| RSI-25, achat en deux fois, actions | 1005 | +0,326 % | 0,112 % | +0,136 % | +0,5 | +0,052 % | +0,2 | +0,3 % | +0,4 % | -0,3 | positive, sous la barre |
| TPS, achat en quatre fois, marchés de la source | 1299 | +0,052 % | 0,009 % | -0,076 % | -0,7 | +0,118 % | +4,7 | -0,9 % | +2,6 % | +0,3 | ne tient pas |
| TPS, achat en quatre fois, tous les marchés | 6423 | +0,168 % | 0,042 % | +0,085 % | +2,0 | +0,102 % | +1,5 | +1,5 % | +1,9 % | +2,6 | positive, sous la barre |
| TPS, achat en quatre fois, matières premières | 545 | +0,078 % | 0,057 % | +0,023 % | +0,2 | -0,043 % | -0,4 | -0,0 % | -0,6 % | +0,4 | ne tient pas |
| TPS, achat en quatre fois, crypto | 1048 | +0,607 % | 0,104 % | +0,585 % | +3,7 | +0,385 % | +2,0 | +4,6 % | +7,5 % | +3,7 | confirmée |
| TPS, achat en quatre fois, devises | 1199 | +0,010 % | 0,003 % | +0,002 % | +0,1 | -0,027 % | -0,9 | +0,0 % | -0,4 % | +0,7 | ne tient pas |
| TPS, achat en quatre fois, actions | 2332 | +0,137 % | 0,048 % | +0,130 % | +2,5 | -0,043 % | -0,3 | +1,8 % | -0,8 % | +0,3 | ne tient pas |
| TPS, quinze jours au plus (garde-fou maison), marchés de la source | 1301 | +0,044 % | 0,009 % | -0,088 % | -0,7 | +0,117 % | +4,5 | -1,1 % | +2,5 % | +0,2 | ne tient pas |
| TPS, quinze jours au plus (garde-fou maison), tous les marchés | 6443 | +0,152 % | 0,042 % | +0,076 % | +1,7 | +0,082 % | +1,1 | +1,5 % | +1,5 % | +2,2 | positive, sous la barre |
| TPS, quinze jours au plus (garde-fou maison), matières premières | 545 | +0,057 % | 0,057 % | +0,019 % | +0,2 | -0,088 % | -0,7 | -0,1 % | -1,2 % | +0,2 | ne tient pas |
| TPS, quinze jours au plus (garde-fou maison), crypto | 1051 | +0,570 % | 0,104 % | +0,597 % | +4,0 | +0,334 % | +1,6 | +4,8 % | +6,5 % | +3,2 | pas confirmée |
| TPS, quinze jours au plus (garde-fou maison), devises | 1202 | +0,003 % | 0,003 % | -0,005 % | -0,3 | -0,026 % | -0,8 | -0,1 % | -0,4 % | +0,3 | perd, mangée par les frais |
| TPS, quinze jours au plus (garde-fou maison), actions | 2344 | +0,122 % | 0,048 % | +0,117 % | +2,1 | -0,053 % | -0,4 | +1,6 % | -1,1 % | +0,3 | ne tient pas |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), marchés de la source | 1299 | +0,066 % | 0,009 % | -0,049 % | -0,5 | +0,118 % | +4,7 | -0,6 % | +2,6 % | +0,7 | ne tient pas |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), tous les marchés | 6449 | +0,148 % | 0,042 % | +0,059 % | +1,4 | +0,092 % | +1,4 | +0,7 % | +1,7 % | +2,4 | positive, sous la barre |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), matières premières | 545 | +0,069 % | 0,057 % | +0,037 % | +0,4 | -0,090 % | -0,7 | +0,2 % | -1,2 % | +0,3 | ne tient pas |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), crypto | 1059 | +0,469 % | 0,104 % | +0,270 % | +1,2 | +0,317 % | +1,5 | +1,5 % | +6,2 % | +2,5 | positive, sous la barre |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), devises | 1199 | +0,010 % | 0,003 % | +0,002 % | +0,1 | -0,027 % | -0,9 | +0,0 % | -0,4 % | +0,7 | ne tient pas |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), actions | 2347 | +0,137 % | 0,049 % | +0,109 % | +1,9 | -0,010 % | -0,1 | +1,2 % | -0,2 % | +0,7 | ne tient pas |
| Trois jours de plus bas, marchés de la source | 358 | +0,270 % | 0,042 % | -0,031 % | -0,1 | +0,325 % | +2,3 | -0,1 % | +1,9 % | +0,9 | ne tient pas |
| Trois jours de plus bas, tous les marchés | 1662 | +0,304 % | 0,191 % | +0,057 % | +0,3 | -0,064 % | -0,2 | -0,6 % | -0,3 % | +0,5 | ne tient pas |
| Trois jours de plus bas, matières premières | 138 | +0,381 % | 0,256 % | +0,574 % | +1,6 | -0,747 % | -1,4 | +1,5 % | -2,6 % | +0,9 | ne tient pas |
| Trois jours de plus bas, crypto | 237 | +0,105 % | 0,500 % | -3,306 % | -1,6 | +0,205 % | +0,3 | -6,6 % | +0,9 % | -0,2 | ne tient pas |
| Trois jours de plus bas, devises | 311 | -0,016 % | 0,017 % | -0,056 % | -0,7 | -0,118 % | -1,0 | -0,2 % | -0,4 % | -0,1 | perd même sans frais |
| Trois jours de plus bas, actions | 618 | +0,544 % | 0,233 % | +0,573 % | +2,6 | -0,330 % | -0,6 | +2,9 % | -1,6 % | +0,4 | ne tient pas |
| TPS, achat en quatre fois, MSFT (un des trois meilleurs marchés à la sélection) | 204 | +0,207 % | 0,020 % | +0,320 % | +6,2 | -0,177 % | -1,0 | +5,5 % | -2,9 % | +2,0 | pas confirmée |
| TPS, quinze jours au plus (garde-fou maison), MSFT (un des trois meilleurs marchés à la sélection) | 205 | +0,207 % | 0,020 % | +0,320 % | +6,2 | -0,169 % | -1,0 | +5,5 % | -2,9 % | +2,1 | pas confirmée |
| TPS, achat en quatre fois, MU (un des trois meilleurs marchés à la sélection) | 194 | +0,587 % | 0,014 % | +0,477 % | +5,2 | +0,635 % | +3,8 | +6,4 % | +14,0 % | +4,0 | pas confirmée |
| R3, actions, marché agité (adaptation retenue) | 191 | +2,192 % | 0,275 % | +2,380 % | +3,9 | +0,913 % | +0,7 | +3,8 % | +1,4 % | +2,4 | pas confirmée |
| TPS, achat en quatre fois, crypto, marché agité (adaptation retenue) | 597 | +0,726 % | 0,102 % | +0,657 % | +3,7 | +0,532 % | +1,9 | +2,3 % | +6,1 % | +3,0 | pas confirmée |
| TPS, quinze jours au plus (garde-fou maison), crypto, marché agité (adaptation retenue) | 600 | +0,688 % | 0,102 % | +0,642 % | +3,5 | +0,491 % | +1,7 | +2,2 % | +5,6 % | +2,8 | pas confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI cumulé sous 35, marchés de la source | 166 | +0,249 % | 0,014 % | -0,202 % | -0,4 | +0,457 % | +2,2 | -1,1 % | +4,7 % | +0,2 | trop peu de trades |
| RSI cumulé sous 35, tous les marchés | 407 | +0,667 % | 0,068 % | +0,515 % | +0,9 | +0,374 % | +0,8 | +2,6 % | +2,5 % | +0,9 | positive, sous la barre |
| RSI cumulé sous 35, matières premières | 48 | +0,344 % | 0,084 % | +0,912 % | +1,5 | -1,378 % | -0,7 | +3,6 % | -5,9 % | -0,7 | trop peu de trades |
| RSI cumulé sous 35, crypto | 41 | +2,435 % | 0,063 % | +2,223 % | +2,9 | +1,853 % | +1,9 | +17,8 % | +8,9 % | +3,7 | trop peu de trades |
| RSI cumulé sous 35, devises | 36 | +0,050 % | 0,057 % | -0,070 % | -0,4 | -0,051 % | -0,3 | -0,3 % | -0,2 % | +0,3 | trop peu de trades |
| RSI cumulé sous 35, actions | 116 | +0,967 % | 0,144 % | +0,650 % | +0,4 | +0,719 % | +0,5 | +3,1 % | +3,8 % | +0,5 | trop peu de trades |
| RSI cumulé sous 50, marchés de la source | 231 | +0,326 % | 0,014 % | +0,023 % | +0,1 | +0,376 % | +1,7 | +0,2 % | +5,3 % | +0,5 | positive, sous la barre |
| RSI cumulé sous 50, tous les marchés | 571 | +0,606 % | 0,067 % | +0,427 % | +1,0 | +0,364 % | +1,1 | +3,0 % | +3,4 % | +1,0 | positive, sous la barre |
| RSI cumulé sous 50, matières premières | 68 | +0,452 % | 0,080 % | +0,594 % | +1,0 | -0,308 % | -0,3 | +3,2 % | -2,0 % | -0,6 | trop peu de trades |
| RSI cumulé sous 50, crypto | 55 | +1,352 % | 0,067 % | +1,124 % | +1,6 | +0,679 % | +0,3 | +11,8 % | +4,7 % | +1,9 | positive, sous la barre |
| RSI cumulé sous 50, devises | 54 | +0,104 % | 0,052 % | +0,068 % | +0,5 | -0,116 % | -0,9 | +0,4 % | -0,8 % | +1,0 | trop peu de trades |
| RSI cumulé sous 50, actions | 163 | +0,983 % | 0,141 % | +0,676 % | +0,6 | +0,738 % | +0,7 | +4,5 % | +5,5 % | +0,7 | positive, sous la barre |
| R3, marchés de la source | 76 | +0,415 % | 0,014 % | -0,081 % | -0,1 | +0,628 % | +2,0 | -0,2 % | +2,9 % | +0,4 | trop peu de trades |
| R3, tous les marchés | 200 | +1,437 % | 0,074 % | +1,250 % | +2,0 | +1,149 % | +2,1 | +3,2 % | +3,6 % | +2,3 | positive, sous la barre |
| R3, matières premières | 25 | +1,853 % | 0,092 % | +2,292 % | +2,4 | +0,694 % | +0,5 | +4,3 % | +1,8 % | +0,9 | trop peu de trades |
| R3, crypto | 15 | +2,176 % | 0,059 % | +1,958 % | +1,4 | +1,344 % | n. d. | +5,9 % | +2,1 % | +1,7 | trop peu de trades |
| R3, devises | 17 | +0,046 % | 0,052 % | -0,174 % | -0,8 | +0,260 % | n. d. | -0,4 % | +0,4 % | +0,1 | trop peu de trades |
| R3, actions | 67 | +2,628 % | 0,145 % | +2,338 % | +1,6 | +2,321 % | +1,4 | +6,6 % | +6,8 % | +1,9 | trop peu de trades |
| RSI-25, achat en deux fois, marchés de la source | 201 | +0,220 % | 0,007 % | +0,040 % | +0,1 | +0,175 % | +0,8 | +0,3 % | +2,3 % | -0,1 | trop peu de trades |
| RSI-25, achat en deux fois, tous les marchés | 495 | +0,538 % | 0,031 % | +0,517 % | +1,7 | +0,229 % | +0,8 | +3,1 % | +2,0 % | +1,0 | positive, sous la barre |
| RSI-25, achat en deux fois, matières premières | 64 | +0,595 % | 0,040 % | +0,964 % | +3,2 | -0,256 % | -0,3 | +4,7 % | -1,7 % | -0,2 | trop peu de trades |
| RSI-25, achat en deux fois, crypto | 47 | +1,358 % | 0,031 % | +1,277 % | +2,8 | +0,484 % | +0,4 | +12,5 % | +2,1 % | +3,0 | trop peu de trades |
| RSI-25, achat en deux fois, devises | 53 | +0,095 % | 0,027 % | +0,000 % | +0,0 | +0,070 % | +0,6 | +0,0 % | +0,5 % | +0,9 | trop peu de trades |
| RSI-25, achat en deux fois, actions | 130 | +0,884 % | 0,067 % | +0,743 % | +0,8 | +0,619 % | +0,6 | +3,8 % | +4,0 % | +0,7 | trop peu de trades |
| TPS, achat en quatre fois, marchés de la source | 390 | +0,097 % | 0,003 % | +0,008 % | +0,1 | +0,137 % | +2,9 | +0,1 % | +3,2 % | +0,4 | trop peu de trades |
| TPS, achat en quatre fois, tous les marchés | 1026 | +0,266 % | 0,015 % | +0,209 % | +2,2 | +0,246 % | +3,2 | +2,7 % | +4,1 % | +1,5 | positive, sous la barre |
| TPS, achat en quatre fois, matières premières | 135 | +0,242 % | 0,018 % | +0,267 % | +2,4 | +0,095 % | +0,5 | +2,8 % | +1,3 % | -0,1 | trop peu de trades |
| TPS, achat en quatre fois, crypto | 94 | +0,607 % | 0,011 % | +0,600 % | +4,6 | +0,370 % | +3,5 | +11,4 % | +3,5 % | +5,4 | trop peu de trades |
| TPS, achat en quatre fois, devises | 101 | +0,052 % | 0,013 % | +0,003 % | +0,1 | +0,070 % | +1,3 | +0,0 % | +0,9 % | +1,1 | trop peu de trades |
| TPS, achat en quatre fois, actions | 306 | +0,457 % | 0,030 % | +0,324 % | +1,1 | +0,526 % | +2,3 | +4,0 % | +7,8 % | +0,9 | trop peu de trades |
| TPS, quinze jours au plus (garde-fou maison), marchés de la source | 392 | +0,093 % | 0,003 % | +0,006 % | +0,1 | +0,133 % | +2,8 | +0,1 % | +3,1 % | +0,4 | trop peu de trades |
| TPS, quinze jours au plus (garde-fou maison), tous les marchés | 1031 | +0,263 % | 0,015 % | +0,200 % | +2,0 | +0,254 % | +3,1 | +2,5 % | +4,3 % | +1,5 | positive, sous la barre |
| TPS, quinze jours au plus (garde-fou maison), matières premières | 135 | +0,209 % | 0,018 % | +0,267 % | +2,4 | +0,011 % | +0,0 | +2,8 % | +0,2 % | -0,2 | trop peu de trades |
| TPS, quinze jours au plus (garde-fou maison), crypto | 94 | +0,607 % | 0,011 % | +0,600 % | +4,6 | +0,370 % | +3,5 | +11,4 % | +3,5 % | +5,4 | trop peu de trades |
| TPS, quinze jours au plus (garde-fou maison), devises | 101 | +0,052 % | 0,013 % | +0,003 % | +0,1 | +0,070 % | +1,3 | +0,0 % | +0,9 % | +1,1 | trop peu de trades |
| TPS, quinze jours au plus (garde-fou maison), actions | 309 | +0,465 % | 0,031 % | +0,298 % | +1,0 | +0,593 % | +2,7 | +3,6 % | +9,1 % | +1,0 | trop peu de trades |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), marchés de la source | 390 | +0,097 % | 0,003 % | +0,008 % | +0,1 | +0,137 % | +2,9 | +0,1 % | +3,2 % | +0,4 | trop peu de trades |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), tous les marchés | 1032 | +0,251 % | 0,015 % | +0,192 % | +1,7 | +0,239 % | +2,8 | +2,5 % | +4,0 % | +1,3 | positive, sous la barre |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), matières premières | 135 | +0,242 % | 0,018 % | +0,267 % | +2,4 | +0,095 % | +0,5 | +2,8 % | +1,3 % | -0,1 | trop peu de trades |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), crypto | 94 | +0,607 % | 0,011 % | +0,600 % | +4,6 | +0,370 % | +3,5 | +11,4 % | +3,5 % | +5,4 | trop peu de trades |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), devises | 101 | +0,052 % | 0,013 % | +0,003 % | +0,1 | +0,070 % | +1,3 | +0,0 % | +0,9 % | +1,1 | trop peu de trades |
| TPS, perte arrêtée à 15 % de la mise (garde-fou maison), actions | 312 | +0,406 % | 0,030 % | +0,267 % | +0,8 | +0,496 % | +1,9 | +3,3 % | +7,5 % | +0,7 | trop peu de trades |
| Trois jours de plus bas, marchés de la source | 87 | -0,112 % | 0,013 % | -0,598 % | -0,9 | +0,184 % | +0,6 | -1,8 % | +1,0 % | -0,8 | trop peu de trades |
| Trois jours de plus bas, tous les marchés | 285 | +0,499 % | 0,085 % | +0,398 % | +0,8 | +0,151 % | +0,3 | +1,4 % | +0,7 % | +0,4 | positive, sous la barre |
| Trois jours de plus bas, matières premières | 42 | -0,171 % | 0,091 % | +0,305 % | +0,4 | -1,527 % | -0,9 | +1,0 % | -6,1 % | -1,0 | trop peu de trades |
| Trois jours de plus bas, crypto | 24 | +1,729 % | 0,066 % | +1,222 % | +1,2 | +3,303 % | n. d. | +6,4 % | +5,3 % | +1,7 | trop peu de trades |
| Trois jours de plus bas, devises | 33 | +0,241 % | 0,055 % | +0,286 % | +2,3 | -0,227 % | -0,9 | +1,1 % | -0,7 % | +2,4 | trop peu de trades |
| Trois jours de plus bas, actions | 99 | +1,109 % | 0,160 % | +1,048 % | +0,8 | +0,556 % | +0,5 | +3,6 % | +3,3 % | +0,7 | trop peu de trades |

### Smash Day de Larry Williams

Source : Larry Williams (Long-Term Secrets to Short-Term Trading), rejoué par The Rogue Quant (https://roguequant.substack.com/p/i-backtested-larry-williams-trading). Rogue Quant, contrats à terme 2014-2024 : S&P 500 à l'achat 80 % de gagnants sur peu de trades, or gagnant à l'achat seulement, euro des deux côtés, blé décevant ; un stop dégrade presque tout.

Règle codée : une journée clôture sous le bas de la veille (et son bas est le plus bas de 8 jours) : le lendemain seulement, achat stop à son plus haut. Miroir à la vente. Sortie sur le signal inverse, qui retourne la position. L'article ne dit pas clairement où entrent les 8 jours : les deux lectures sont jouées (plus bas, ou clôture la plus basse), ainsi que la version sans cette condition, chaque sens seul, et la sortie de Williams à la première ouverture gagnante.

Relecture de la source : période, frais et règle confirmés par trois relectures ; code payant, livre non ouvert.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus bas de 8 jours, retournement, marchés de la source | 1281 | +0,077 % | 0,034 % | -0,442 % | -1,4 | -0,686 % | -1,6 | -3,1 % | -5,0 % | +1,7 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, tous les marchés | 1829 | -0,644 % | 0,093 % | -1,343 % | -2,1 | -1,311 % | -2,4 | -11,6 % | -9,1 % | +1,4 | perd même sans frais |
| plus bas de 8 jours, retournement, matières premières | 331 | -0,052 % | 0,083 % | -0,677 % | -0,7 | -1,012 % | -0,9 | -4,7 % | -6,9 % | +0,6 | perd même sans frais |
| plus bas de 8 jours, retournement, crypto | 94 | -1,996 % | 0,078 % | -11,881 % | -1,2 | +5,308 % | +1,7 | -59,4 % | +29,7 % | +0,7 | trop peu de trades |
| plus bas de 8 jours, retournement, devises | 225 | +0,511 % | 0,008 % | +0,185 % | +0,7 | -0,565 % | -1,8 | +1,1 % | -3,8 % | +2,8 | ne tient pas |
| plus bas de 8 jours, retournement, indices | 725 | +0,001 % | 0,020 % | -0,523 % | -1,2 | -0,582 % | -1,6 | -3,9 % | -4,5 % | +1,2 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, actions | 454 | -2,398 % | 0,264 % | -2,302 % | -1,4 | -4,057 % | -2,3 | -15,6 % | -26,4 % | +0,4 | perd même sans frais |
| clôture la plus basse de 8 jours, retournement, marchés de la source | 1453 | +0,174 % | 0,034 % | -0,160 % | -0,5 | -0,730 % | -1,6 | -1,3 % | -6,2 % | +1,9 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, tous les marchés | 2114 | +0,235 % | 0,092 % | -0,127 % | -0,3 | -0,811 % | -1,4 | -1,4 % | -6,6 % | +2,8 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, matières premières | 371 | +0,032 % | 0,084 % | -0,195 % | -0,3 | -1,588 % | -0,9 | -1,5 % | -11,9 % | +0,7 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, crypto | 154 | +5,432 % | 0,077 % | +3,195 % | +1,0 | +5,655 % | +2,1 | +28,8 % | +46,0 % | +3,2 | positive, sous la barre |
| clôture la plus basse de 8 jours, retournement, devises | 277 | +0,499 % | 0,008 % | +0,175 % | +0,7 | -0,230 % | -1,2 | +1,3 % | -2,0 % | +3,4 | ne tient pas |
| clôture la plus basse de 8 jours, retournement, indices | 805 | +0,128 % | 0,020 % | -0,254 % | -0,7 | -0,553 % | -1,8 | -2,1 % | -4,9 % | +1,6 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, actions | 507 | -1,170 % | 0,263 % | -1,092 % | -0,7 | -2,787 % | -1,7 | -9,3 % | -20,4 % | +0,3 | perd même sans frais |
| sans condition de jours, retournement, marchés de la source | 2891 | -0,011 % | 0,035 % | -0,277 % | -2,0 | -0,377 % | -1,5 | -4,5 % | -5,8 % | +0,9 | perd même sans frais |
| sans condition de jours, retournement, tous les marchés | 4315 | +0,201 % | 0,097 % | -0,020 % | -0,1 | -0,425 % | -1,1 | -1,5 % | -6,8 % | +2,0 | perd, mangée par les frais |
| sans condition de jours, retournement, matières premières | 723 | +0,064 % | 0,085 % | -0,229 % | -0,6 | -0,544 % | -0,6 | -3,5 % | -7,7 % | +0,6 | perd, mangée par les frais |
| sans condition de jours, retournement, crypto | 308 | +2,512 % | 0,076 % | +2,070 % | +1,0 | +1,637 % | +1,2 | +37,3 % | +26,7 % | +2,5 | positive, sous la barre |
| sans condition de jours, retournement, devises | 469 | +0,190 % | 0,008 % | -0,082 % | -0,5 | -0,128 % | -0,9 | -1,0 % | -2,0 % | +1,8 | perd, mangée par les frais |
| sans condition de jours, retournement, indices | 1699 | -0,098 % | 0,021 % | -0,343 % | -2,2 | -0,396 % | -2,0 | -6,4 % | -6,3 % | +0,2 | perd même sans frais |
| sans condition de jours, retournement, actions | 1116 | +0,110 % | 0,263 % | +0,204 % | +0,3 | -1,012 % | -1,1 | -5,5 % | -16,8 % | +0,7 | ne tient pas |
| plus bas de 8 jours, achats seuls, marchés de la source | 642 | +1,225 % | 0,034 % | +0,364 % | +1,0 | +0,738 % | +1,4 | +1,3 % | +2,7 % | +0,9 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, tous les marchés | 917 | +2,192 % | 0,093 % | +0,810 % | +1,2 | +1,895 % | +2,1 | +0,2 % | +6,6 % | -0,0 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, matières premières | 166 | +1,774 % | 0,083 % | +0,898 % | +0,8 | +1,383 % | +0,9 | +3,1 % | +4,8 % | +0,4 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, crypto | 46 | +6,699 % | 0,078 % | -0,936 % | -0,1 | +7,739 % | +1,3 | -2,3 % | +20,7 % | +0,6 | trop peu de trades |
| plus bas de 8 jours, achats seuls, devises | 113 | +0,618 % | 0,008 % | +0,280 % | +1,1 | +0,040 % | +0,1 | +0,8 % | +0,1 % | +2,7 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, indices | 363 | +1,162 % | 0,020 % | +0,139 % | +0,3 | +0,683 % | +1,8 | +0,5 % | +2,7 % | +0,5 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, actions | 229 | +3,997 % | 0,261 % | +2,673 % | +1,3 | +3,139 % | +1,5 | -1,3 % | +10,4 % | -1,0 | positive, sous la barre |
| plus bas de 8 jours, ventes seules, marchés de la source | 639 | -1,076 % | 0,034 % | -1,243 % | -1,5 | -2,150 % | -3,4 | -4,4 % | -7,7 % | +1,0 | perd même sans frais |
| plus bas de 8 jours, ventes seules, tous les marchés | 912 | -3,495 % | 0,094 % | -3,485 % | -2,0 | -4,594 % | -3,2 | -11,8 % | -15,7 % | +1,3 | perd même sans frais |
| plus bas de 8 jours, ventes seules, matières premières | 165 | -1,890 % | 0,083 % | -2,253 % | -1,4 | -3,452 % | -2,0 | -7,8 % | -11,7 % | +0,5 | perd même sans frais |
| plus bas de 8 jours, ventes seules, crypto | 48 | -10,329 % | 0,079 % | -22,827 % | -1,0 | +3,089 % | +0,5 | -57,1 % | +9,0 % | +0,6 | trop peu de trades |
| plus bas de 8 jours, ventes seules, devises | 112 | +0,404 % | 0,008 % | +0,090 % | +0,2 | -1,185 % | -2,2 | +0,3 % | -3,9 % | +1,8 | ne tient pas |
| plus bas de 8 jours, ventes seules, indices | 362 | -1,163 % | 0,020 % | -1,177 % | -1,6 | -1,889 % | -2,6 | -4,4 % | -7,2 % | +1,1 | perd même sans frais |
| plus bas de 8 jours, ventes seules, actions | 225 | -8,906 % | 0,266 % | -7,278 % | -1,7 | -11,541 % | -3,0 | -14,2 % | -36,7 % | +1,1 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, marchés de la source | 2000 | +0,032 % | 0,034 % | -0,089 % | -0,8 | -0,127 % | -0,9 | -1,0 % | -1,4 % | +1,7 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, tous les marchés | 2859 | -0,337 % | 0,093 % | -0,624 % | -2,2 | -0,367 % | -1,3 | -8,4 % | -4,0 % | +0,7 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, matières premières | 507 | +0,091 % | 0,085 % | -0,102 % | -0,4 | -0,137 % | -0,3 | -1,1 % | -1,4 % | +1,1 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, crypto | 150 | -3,858 % | 0,076 % | -5,508 % | -1,2 | -2,264 % | -0,9 | -48,5 % | -17,9 % | -0,7 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, devises | 366 | +0,180 % | 0,008 % | +0,104 % | +1,2 | +0,047 % | +0,5 | +1,0 % | +0,5 % | +2,9 | positive, sous la barre |
| plus bas de 8 jours, sortie à la première ouverture gagnante, indices | 1127 | -0,042 % | 0,020 % | -0,142 % | -1,1 | -0,187 % | -1,2 | -1,7 % | -2,2 % | +0,8 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, actions | 709 | -0,634 % | 0,261 % | -1,409 % | -1,7 | -0,485 % | -0,8 | -12,3 % | -5,3 % | +1,1 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, EURUSD (un des trois meilleurs marchés à la sélection) | 129 | +0,210 % | 0,006 % | +0,245 % | +3,7 | -0,026 % | -0,2 | +2,5 % | -0,3 % | +3,6 | pas confirmée |
| plus bas de 8 jours, retournement, EURUSD (un des trois meilleurs marchés à la sélection) | 79 | +0,820 % | 0,006 % | +0,842 % | +2,2 | -0,643 % | -1,4 | +5,2 % | -4,7 % | +2,9 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, RTY (un des trois meilleurs marchés à la sélection) | 151 | +0,476 % | 0,018 % | +0,319 % | +1,8 | +0,490 % | +2,3 | +4,2 % | +5,7 % | +2,9 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus bas de 8 jours, retournement, marchés de la source | 1486 | +0,117 % | 0,076 % | -0,510 % | -1,6 | -0,626 % | -1,3 | -3,7 % | -4,2 % | +1,2 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, tous les marchés | 3004 | -0,003 % | 0,215 % | -0,561 % | -1,0 | -1,438 % | -1,3 | +1,1 % | -9,7 % | +0,7 | perd même sans frais |
| plus bas de 8 jours, retournement, matières premières | 248 | -0,538 % | 0,290 % | -1,996 % | -1,8 | -1,076 % | -0,6 | -10,7 % | -5,9 % | -0,0 | perd même sans frais |
| plus bas de 8 jours, retournement, crypto | 452 | +3,600 % | 0,515 % | +3,556 % | +0,9 | +0,154 % | +0,1 | +30,5 % | +1,0 % | +2,1 | positive, sous la barre |
| plus bas de 8 jours, retournement, devises | 495 | +0,083 % | 0,017 % | -0,420 % | -1,8 | -0,793 % | -3,3 | -2,4 % | -5,0 % | +0,4 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, indices | 743 | +0,358 % | 0,045 % | -0,112 % | -0,3 | -0,307 % | -0,7 | -1,1 % | -2,4 % | +1,9 | perd, mangée par les frais |
| plus bas de 8 jours, retournement, actions | 1066 | -1,697 % | 0,279 % | -1,847 % | -2,4 | -3,520 % | -1,9 | -14,9 % | -25,7 % | -2,1 | perd même sans frais |
| clôture la plus basse de 8 jours, retournement, marchés de la source | 1742 | +0,161 % | 0,078 % | -0,420 % | -1,9 | -0,401 % | -1,1 | -3,6 % | -3,2 % | +1,8 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, tous les marchés | 3604 | +0,178 % | 0,222 % | -0,393 % | -1,0 | -0,979 % | -1,3 | -3,8 % | -8,2 % | +1,0 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, matières premières | 302 | -0,123 % | 0,289 % | -1,185 % | -1,3 | -0,980 % | -0,7 | -7,8 % | -6,8 % | +0,3 | perd même sans frais |
| clôture la plus basse de 8 jours, retournement, crypto | 629 | +3,497 % | 0,512 % | +3,620 % | +1,0 | +0,520 % | +0,2 | +21,9 % | +4,7 % | +2,1 | positive, sous la barre |
| clôture la plus basse de 8 jours, retournement, devises | 613 | +0,191 % | 0,017 % | -0,233 % | -1,2 | -0,488 % | -3,1 | -1,6 % | -3,9 % | +1,4 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, indices | 827 | +0,242 % | 0,046 % | -0,293 % | -0,9 | -0,064 % | -0,2 | -3,0 % | -0,6 % | +1,6 | perd, mangée par les frais |
| clôture la plus basse de 8 jours, retournement, actions | 1233 | -1,491 % | 0,278 % | -1,731 % | -2,5 | -2,981 % | -2,4 | -23,9 % | -25,0 % | -2,0 | perd même sans frais |
| sans condition de jours, retournement, marchés de la source | 3416 | -0,011 % | 0,075 % | -0,402 % | -4,0 | -0,230 % | -1,2 | -6,8 % | -3,5 % | +0,7 | perd même sans frais |
| sans condition de jours, retournement, tous les marchés | 7251 | -0,119 % | 0,214 % | -0,602 % | -2,8 | -0,638 % | -1,6 | -15,8 % | -10,4 % | -0,5 | perd même sans frais |
| sans condition de jours, retournement, matières premières | 581 | -0,149 % | 0,275 % | -0,601 % | -1,4 | -1,132 % | -1,4 | -8,3 % | -14,7 % | +0,0 | perd même sans frais |
| sans condition de jours, retournement, crypto | 1166 | +0,682 % | 0,507 % | +0,190 % | +0,1 | -0,790 % | -0,6 | -10,1 % | -13,6 % | +0,6 | ne tient pas |
| sans condition de jours, retournement, devises | 1110 | +0,067 % | 0,017 % | -0,262 % | -2,8 | -0,167 % | -1,6 | -3,3 % | -2,5 % | +1,3 | perd, mangée par les frais |
| sans condition de jours, retournement, indices | 1725 | -0,016 % | 0,045 % | -0,420 % | -3,5 | +0,106 % | +0,5 | -9,4 % | +1,8 % | +0,5 | ne tient pas |
| sans condition de jours, retournement, actions | 2669 | -0,606 % | 0,264 % | -1,077 % | -3,8 | -1,029 % | -1,8 | -32,7 % | -17,4 % | -2,2 | perd même sans frais |
| plus bas de 8 jours, achats seuls, marchés de la source | 743 | +0,722 % | 0,076 % | -0,144 % | -0,4 | +0,190 % | +0,4 | -0,5 % | +0,6 % | +0,5 | ne tient pas |
| plus bas de 8 jours, achats seuls, tous les marchés | 1503 | +2,270 % | 0,214 % | +0,635 % | +0,6 | +1,558 % | +0,8 | +6,1 % | +5,3 % | -0,2 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, matières premières | 124 | +0,946 % | 0,288 % | -0,150 % | -0,1 | -0,226 % | -0,1 | -0,2 % | -0,6 % | -0,2 | perd, mangée par les frais |
| plus bas de 8 jours, achats seuls, crypto | 226 | +8,447 % | 0,524 % | +6,297 % | +0,9 | +4,129 % | +0,6 | +26,8 % | +12,8 % | +0,6 | positive, sous la barre |
| plus bas de 8 jours, achats seuls, devises | 247 | +0,139 % | 0,017 % | -0,281 % | -1,2 | -0,436 % | -1,3 | -0,8 % | -1,4 % | +0,3 | perd, mangée par les frais |
| plus bas de 8 jours, achats seuls, indices | 372 | +1,034 % | 0,045 % | -0,059 % | -0,1 | +0,869 % | +2,3 | -0,3 % | +3,4 % | +0,9 | ne tient pas |
| plus bas de 8 jours, achats seuls, actions | 534 | +1,810 % | 0,275 % | +0,090 % | +0,1 | +1,609 % | +1,0 | -0,7 % | +5,8 % | -1,8 | positive, sous la barre |
| plus bas de 8 jours, ventes seules, marchés de la source | 743 | -0,488 % | 0,077 % | -0,873 % | -1,9 | -1,452 % | -1,7 | -3,3 % | -4,8 % | +0,9 | perd même sans frais |
| plus bas de 8 jours, ventes seules, tous les marchés | 1501 | -2,278 % | 0,215 % | -1,764 % | -1,5 | -4,418 % | -2,1 | -5,1 % | -15,0 % | +0,9 | perd même sans frais |
| plus bas de 8 jours, ventes seules, matières premières | 124 | -2,023 % | 0,292 % | -3,820 % | -2,2 | -1,946 % | -0,6 | -10,5 % | -5,3 % | +0,1 | perd même sans frais |
| plus bas de 8 jours, ventes seules, crypto | 226 | -1,246 % | 0,507 % | +0,734 % | +0,1 | -3,726 % | -0,7 | +3,6 % | -11,9 % | +1,3 | trop peu de trades |
| plus bas de 8 jours, ventes seules, devises | 248 | +0,028 % | 0,017 % | -0,558 % | -1,7 | -1,154 % | -3,8 | -1,6 % | -3,6 % | +0,3 | perd, mangée par les frais |
| plus bas de 8 jours, ventes seules, indices | 371 | -0,319 % | 0,045 % | -0,165 % | -0,3 | -1,494 % | -1,6 | -0,8 % | -5,7 % | +1,6 | perd même sans frais |
| plus bas de 8 jours, ventes seules, actions | 532 | -5,218 % | 0,284 % | -3,812 % | -2,8 | -8,567 % | -2,4 | -14,2 % | -31,5 % | -0,6 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, marchés de la source | 2303 | +0,047 % | 0,077 % | -0,074 % | -0,9 | -0,258 % | -1,4 | -0,9 % | -2,6 % | +1,9 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, tous les marchés | 4592 | -0,487 % | 0,206 % | -0,416 % | -1,8 | -1,513 % | -3,3 | -10,4 % | -15,4 % | -0,9 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, matières premières | 418 | -0,123 % | 0,275 % | -0,376 % | -1,1 | -0,903 % | -1,1 | -3,9 % | -7,6 % | +0,2 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, crypto | 714 | -1,447 % | 0,506 % | -1,619 % | -1,0 | -2,640 % | -2,0 | -24,7 % | -26,0 % | -0,4 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, devises | 805 | +0,115 % | 0,017 % | +0,015 % | +0,2 | -0,027 % | -0,4 | +0,1 % | -0,3 % | +1,9 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, indices | 1080 | +0,063 % | 0,045 % | -0,022 % | -0,2 | -0,192 % | -1,0 | -0,3 % | -2,2 % | +2,2 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, actions | 1575 | -0,833 % | 0,258 % | -0,558 % | -1,8 | -2,416 % | -2,4 | -12,5 % | -24,8 % | -1,5 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, MU (un des trois meilleurs marchés à la sélection) | 151 | -1,769 % | 0,071 % | +0,857 % | +2,1 | -10,374 % | -1,0 | +12,2 % | -97,0 % | -0,5 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, LTCUSD (un des trois meilleurs marchés à la sélection) | 109 | +1,555 % | 0,503 % | +1,383 % | +1,7 | +0,356 % | +0,3 | +18,3 % | +3,9 % | +3,4 | positive, sous la barre |
| plus bas de 8 jours, sortie à la première ouverture gagnante, AMZN (un des trois meilleurs marchés à la sélection) | 143 | +0,432 % | 0,110 % | +0,430 % | +1,3 | -0,163 % | -0,2 | +5,6 % | -1,6 % | +1,8 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus bas de 8 jours, retournement, marchés de la source | 413 | -0,074 % | 0,035 % | -0,664 % | -1,6 | -0,284 % | -0,3 | -6,5 % | -2,4 % | +0,5 | trop peu de trades |
| plus bas de 8 jours, retournement, tous les marchés | 703 | -0,124 % | 0,092 % | -0,980 % | -1,5 | +0,030 % | +0,0 | -9,3 % | +0,3 % | +1,3 | trop peu de trades |
| plus bas de 8 jours, retournement, matières premières | 82 | -0,566 % | 0,093 % | -1,548 % | -0,9 | -0,650 % | -0,3 | -10,6 % | -4,7 % | +0,7 | trop peu de trades |
| plus bas de 8 jours, retournement, crypto | 36 | +8,554 % | 0,091 % | +6,732 % | +1,7 | +7,909 % | +1,0 | +40,4 % | +50,5 % | +2,8 | trop peu de trades |
| plus bas de 8 jours, retournement, devises | 52 | +0,063 % | 0,051 % | -0,269 % | -1,2 | -2,142 % | -2,0 | -1,9 % | -6,8 % | +1,3 | trop peu de trades |
| plus bas de 8 jours, retournement, indices | 279 | +0,044 % | 0,015 % | -0,503 % | -1,2 | +0,036 % | +0,1 | -6,2 % | +0,4 % | -0,2 | trop peu de trades |
| plus bas de 8 jours, retournement, actions | 254 | -1,434 % | 0,185 % | -2,740 % | -1,3 | -0,566 % | -0,3 | -27,1 % | -7,3 % | +0,0 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, marchés de la source | 465 | +0,049 % | 0,037 % | -0,735 % | -1,7 | +0,319 % | +0,4 | -7,6 % | +3,5 % | +1,0 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, tous les marchés | 782 | -0,240 % | 0,091 % | -0,791 % | -1,0 | -0,630 % | -0,8 | -8,0 % | -7,5 % | +0,8 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, matières premières | 94 | +0,542 % | 0,097 % | -1,806 % | -1,0 | +2,289 % | +0,7 | -12,4 % | +23,7 % | +1,5 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, crypto | 57 | +5,949 % | 0,090 % | +8,635 % | +2,8 | -2,951 % | -1,0 | +84,2 % | -28,3 % | +3,1 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, devises | 64 | +0,136 % | 0,055 % | -0,148 % | -0,5 | -1,287 % | -2,3 | -1,2 % | -6,8 % | +1,5 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, indices | 307 | -0,120 % | 0,015 % | -0,588 % | -1,9 | -0,193 % | -0,3 | -7,5 % | -2,7 % | -0,5 | trop peu de trades |
| clôture la plus basse de 8 jours, retournement, actions | 260 | -2,112 % | 0,188 % | -3,225 % | -1,6 | -1,682 % | -1,1 | -31,9 % | -23,0 % | -0,7 | trop peu de trades |
| sans condition de jours, retournement, marchés de la source | 976 | +0,011 % | 0,034 % | -0,083 % | -0,5 | -0,513 % | -1,0 | -1,9 % | -11,1 % | +1,0 | perd, mangée par les frais |
| sans condition de jours, retournement, tous les marchés | 1697 | +0,260 % | 0,093 % | +0,116 % | +0,3 | -0,306 % | -0,6 | +2,6 % | -7,3 % | +1,0 | ne tient pas |
| sans condition de jours, retournement, matières premières | 179 | +0,203 % | 0,095 % | +0,113 % | +0,1 | -0,705 % | -0,4 | +1,6 % | -12,4 % | +1,1 | trop peu de trades |
| sans condition de jours, retournement, crypto | 98 | +4,864 % | 0,107 % | +5,003 % | +2,6 | +3,015 % | +1,1 | +81,3 % | +52,9 % | +3,5 | trop peu de trades |
| sans condition de jours, retournement, devises | 111 | +0,128 % | 0,053 % | +0,024 % | +0,1 | -0,992 % | -2,1 | +0,3 % | -9,1 % | +1,0 | ne tient pas |
| sans condition de jours, retournement, indices | 686 | -0,058 % | 0,016 % | -0,150 % | -0,8 | -0,395 % | -1,3 | -4,4 % | -11,3 % | +0,0 | perd même sans frais |
| sans condition de jours, retournement, actions | 623 | -0,073 % | 0,182 % | -0,338 % | -0,3 | -0,519 % | -0,6 | -8,6 % | -15,2 % | -0,3 | perd même sans frais |
| plus bas de 8 jours, achats seuls, marchés de la source | 208 | +1,292 % | 0,035 % | +0,920 % | +1,9 | +0,110 % | +0,1 | +4,5 % | +0,5 % | +0,1 | trop peu de trades |
| plus bas de 8 jours, achats seuls, tous les marchés | 353 | +2,224 % | 0,091 % | +2,254 % | +2,2 | -0,212 % | -0,1 | +10,7 % | -1,1 % | +0,2 | trop peu de trades |
| plus bas de 8 jours, achats seuls, matières premières | 41 | +2,714 % | 0,094 % | +2,845 % | +1,7 | +0,432 % | +0,1 | +10,0 % | +1,5 % | +0,2 | trop peu de trades |
| plus bas de 8 jours, achats seuls, crypto | 18 | +10,944 % | 0,091 % | +11,818 % | +1,9 | +2,453 % | +0,3 | +32,5 % | +9,1 % | +2,4 | trop peu de trades |
| plus bas de 8 jours, achats seuls, devises | 26 | +0,288 % | 0,051 % | +0,470 % | +1,3 | -2,733 % | -2,3 | +1,6 % | -4,8 % | +0,9 | trop peu de trades |
| plus bas de 8 jours, achats seuls, indices | 141 | +1,063 % | 0,015 % | +0,467 % | +1,0 | +0,343 % | +0,6 | +2,9 % | +2,0 % | -0,2 | trop peu de trades |
| plus bas de 8 jours, achats seuls, actions | 127 | +2,516 % | 0,184 % | +3,403 % | +1,2 | -1,011 % | -0,3 | +16,8 % | -6,5 % | -0,5 | trop peu de trades |
| plus bas de 8 jours, ventes seules, marchés de la source | 205 | -1,461 % | 0,035 % | -2,249 % | -3,7 | -0,699 % | -0,6 | -11,0 % | -2,9 % | +0,6 | trop peu de trades |
| plus bas de 8 jours, ventes seules, tous les marchés | 350 | -2,493 % | 0,093 % | -4,187 % | -2,7 | +0,283 % | +0,2 | -20,0 % | +1,3 % | +1,0 | trop peu de trades |
| plus bas de 8 jours, ventes seules, matières premières | 41 | -3,845 % | 0,093 % | -6,103 % | -2,8 | -1,656 % | -0,5 | -20,6 % | -6,2 % | +0,9 | trop peu de trades |
| plus bas de 8 jours, ventes seules, crypto | 18 | +6,164 % | 0,091 % | +2,429 % | +0,5 | +15,548 % | +1,0 | +7,9 % | +41,3 % | +2,2 | trop peu de trades |
| plus bas de 8 jours, ventes seules, devises | 26 | -0,162 % | 0,051 % | -0,974 % | -1,4 | -1,402 % | n. d. | -3,6 % | -2,0 % | +0,9 | trop peu de trades |
| plus bas de 8 jours, ventes seules, indices | 138 | -0,997 % | 0,015 % | -1,474 % | -2,3 | -0,294 % | -0,2 | -9,0 % | -1,6 % | -0,1 | trop peu de trades |
| plus bas de 8 jours, ventes seules, actions | 127 | -5,385 % | 0,186 % | -8,882 % | -2,2 | -0,122 % | -0,0 | -43,9 % | -0,8 % | +0,5 | trop peu de trades |
| plus bas de 8 jours, sortie à la première ouverture gagnante, marchés de la source | 607 | -0,046 % | 0,036 % | -0,237 % | -1,1 | -0,046 % | -0,2 | -3,3 % | -0,6 % | +0,5 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, tous les marchés | 1006 | -0,379 % | 0,095 % | -0,618 % | -1,8 | -0,485 % | -0,9 | -8,2 % | -7,2 % | +0,0 | perd même sans frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, matières premières | 125 | -0,347 % | 0,090 % | -0,770 % | -1,0 | +0,016 % | +0,0 | -8,4 % | +0,2 % | +0,1 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, crypto | 54 | +0,438 % | 0,091 % | +0,058 % | +0,1 | +0,100 % | +0,1 | +0,6 % | +0,8 % | +1,2 | positive, sous la barre |
| plus bas de 8 jours, sortie à la première ouverture gagnante, devises | 86 | +0,121 % | 0,053 % | -0,012 % | -0,1 | -0,072 % | -0,3 | -0,1 % | -0,6 % | +2,6 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, indices | 396 | +0,012 % | 0,015 % | -0,114 % | -0,7 | -0,059 % | -0,2 | -1,9 % | -1,0 % | +0,1 | perd, mangée par les frais |
| plus bas de 8 jours, sortie à la première ouverture gagnante, actions | 345 | -1,093 % | 0,200 % | -1,502 % | -1,5 | -1,167 % | -1,0 | -19,6 % | -21,4 % | -0,4 | perd même sans frais |
| sans condition de jours, retournement, TSLA (un des trois meilleurs marchés à la sélection) | 89 | +1,347 % | 0,069 % | +2,152 % | +1,5 | -1,765 % | -1,3 | +71,1 % | -43,5 % | +1,1 | ne tient pas |
| plus bas de 8 jours, sortie à la première ouverture gagnante, TSLA (un des trois meilleurs marchés à la sélection) | 55 | +1,082 % | 0,068 % | +1,199 % | +1,1 | +0,487 % | +0,5 | +21,6 % | +9,9 % | +0,6 | positive, sous la barre |
| plus bas de 8 jours, sortie à la première ouverture gagnante, DE40 (un des trois meilleurs marchés à la sélection) | 52 | +0,198 % | 0,007 % | +0,198 % | +1,0 | +0,017 % | +0,0 | +3,4 % | +0,3 % | +2,0 | positive, sous la barre |

### Veille d'annonce de la Fed

Source : David Lucca et Emanuel Moench (Fed de New York, Journal of Finance 2015) ; Kurov, Wolfe et Gilbert pour la suite (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html). 1994 à mars 2011, 131 réunions programmées : +0,49 % par annonce de 14 h la veille à 14 h (Sharpe 1,14), Sharpe 0,84 de clôture à clôture ; 0,29 à 0,52 % sur le DAX, le FTSE 100 et le CAC 40. Kurov, Wolfe et Gilbert (24 heures finissant 15 minutes avant l'annonce) : +0,05 % d'avril 2011 à 2019 (70 annonces) ; +0,09 % sur 2016-2019 pour les 20 annonces suivies d'une conférence de presse. Sans frais.

Règle codée : achat à la clôture du jour de bourse qui précède chaque annonce programmée de la Fed (8 par an, liste de federalreserve.gov, sans les réunions d'urgence), vente à la clôture du jour de l'annonce : la version « clôture à clôture » de l'étude. Sans stop ni filtre. Quand la clôture est celle de la bourse (bougies de séance ; bougies journalières du courtier jusqu'à fin 2018, fin 2023 pour le DE40), elle tombe deux heures après l'annonce de 14 h (New York) pour les indices américains, comme dans l'étude, et avant l'annonce pour les européens, qui mesurent alors la seule attente. Ensuite les bougies journalières du courtier ferment à minuit UTC, cinq à six heures après l'annonce : la tenue prend aussi la réaction, pour les indices européens comme pour les américains. Un jour où la bourse du marché est fermée ne compte pas (le courtier cote quand même) : les annonces du 1er mai 2019 et 2024 ne sont pas jouées à Paris, à Francfort ni sur l'Euro Stoxx 50. Contrôle : le même achat d'un jour, tous les autres jours. Coupe de l'étude selon la volatilité : faute de VIX, la volatilité des 20 derniers jours est comparée à sa médiane des 250 derniers jours (seuil de notre choix).

Relecture de la source : les deux études ont été lues (les 100 000 premiers caractères du rapport de la Fed) ; rien n'a été vérifié après 2019.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| veille de chaque annonce, clôture à clôture, marchés de la source | 754 | +0,150 % | 0,020 % | +0,158 % | +1,2 | +0,002 % | +0,0 | +1,3 % | +0,0 % | +1,1 | positive, sous la barre |
| contrôle : tous les autres jours, marchés de la source | 23471 | +0,036 % | 0,020 % | -0,027 % | -1,1 | +0,006 % | +0,2 | -6,6 % | +1,4 % | -0,2 | ne tient pas |
| après une volatilité forte (seuil : notre hypothèse), marchés de la source | 316 | +0,286 % | 0,021 % | +0,302 % | +1,3 | +0,137 % | +0,8 | +1,0 % | +0,5 % | +1,4 | positive, sous la barre |
| après une volatilité faible (seuil : notre hypothèse), marchés de la source | 366 | +0,012 % | 0,020 % | +0,017 % | +0,1 | -0,114 % | -0,5 | +0,1 % | -0,5 % | -0,1 | ne tient pas |
| veille de chaque annonce, clôture à clôture, FR40 (un des trois meilleurs marchés à la sélection) | 93 | +0,153 % | 0,016 % | +0,224 % | +1,6 | -0,115 % | -1,0 | +1,7 % | -0,9 % | +1,2 | ne tient pas |
| veille de chaque annonce, clôture à clôture, DE40 (un des trois meilleurs marchés à la sélection) | 93 | +0,234 % | 0,032 % | +0,210 % | +1,6 | +0,114 % | +0,8 | +1,6 % | +0,9 % | +1,9 | positive, sous la barre |
| veille de chaque annonce, clôture à clôture, US100 (un des trois meilleurs marchés à la sélection) | 95 | +0,275 % | 0,006 % | +0,230 % | +1,2 | +0,282 % | +1,0 | +1,8 % | +2,2 % | +1,3 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| veille de chaque annonce, clôture à clôture, marchés de la source | 181 | -0,094 % | 0,015 % | +0,021 % | +0,1 | -0,470 % | -2,0 | +0,2 % | -3,5 % | -0,9 | trop peu de trades |
| contrôle : tous les autres jours, marchés de la source | 5738 | +0,056 % | 0,015 % | +0,012 % | +0,4 | +0,002 % | +0,0 | +2,9 % | +0,5 % | +0,1 | positive, sous la barre |
| après une volatilité forte (seuil : notre hypothèse), marchés de la source | 58 | -0,123 % | 0,013 % | +0,202 % | +0,9 | -0,472 % | -2,2 | +0,3 % | -2,0 % | -1,0 | trop peu de trades |
| après une volatilité faible (seuil : notre hypothèse), marchés de la source | 58 | -0,171 % | 0,014 % | -0,009 % | -0,2 | -0,467 % | -1,5 | -0,0 % | -1,6 % | -1,4 | trop peu de trades |
| contrôle : tous les autres jours, US500 (un des trois meilleurs marchés à la sélection) | 711 | +0,070 % | 0,008 % | +0,040 % | +1,0 | +0,010 % | +0,2 | +9,6 % | +2,5 % | +0,2 | positive, sous la barre |
| contrôle : tous les autres jours, DE40 (un des trois meilleurs marchés à la sélection) | 723 | +0,063 % | 0,007 % | +0,039 % | +1,0 | -0,006 % | -0,1 | +9,6 % | -1,5 % | -0,0 | ne tient pas |
| contrôle : tous les autres jours, US100 (un des trois meilleurs marchés à la sélection) | 711 | +0,077 % | 0,008 % | +0,049 % | +1,0 | +0,009 % | +0,1 | +12,0 % | +2,2 % | +0,1 | positive, sous la barre |

### Veille d'annonce de la Fed, de 14 h à 14 h

Source : David Lucca et Emanuel Moench (Fed de New York, Journal of Finance 2015) ; Kurov, Wolfe et Gilbert pour la suite (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr512.html). 1994 à mars 2011 : +0,49 % par annonce de 14 h la veille à 14 h, t au-dessus de 4,5, Sharpe 1,14. Kurov, Wolfe et Gilbert (24 heures finissant 15 minutes avant l'annonce) : +0,05 % d'avril 2011 à 2019 (70 annonces) ; +0,09 % sur 2016-2019 pour les 20 annonces suivies d'une conférence de presse. Sans frais.

Règle codée : heures de New York, indices américains. Achat à 14 h la veille d'une annonce programmée (si ce jour manque dans les cours, pas de trade), vente à 14 h le jour de l'annonce : les heures de l'étude, écrites quand le communiqué sortait à 14 h 15. Il sort à 14 h depuis 2013 : la vente se fait au dernier cours d'avant 14 h, sans la marge d'un quart d'heure que l'étude avait (sur nos bougies, la réaction ne commence qu'à la bougie de 14 h). Deuxième réglage (adaptation du collecteur ; Kurov, Wolfe et Gilbert s'arrêtent eux aussi 15 minutes avant l'annonce) : vente un quart d'heure avant l'annonce, à 13 h 45 sur les cours à la minute (bougies de 15 minutes), à 13 h 30 sur les bougies de 30 minutes, qui n'ont pas de clôture à 13 h 45. Troisième (fenêtre de Kurov, Wolfe et Gilbert après 2011) : achat à l'ouverture de la bourse la veille (9 h 30), même vente. Sans stop ni filtre. Si la bougie de vente manque, la vente se fait à la clôture de la suivante. Contrôle : tous les autres jours de bourse, de 14 h à 14 h le jour de bourse suivant.

Relecture de la source : les deux études ont été lues (les 100 000 premiers caractères du rapport de la Fed) ; rien n'a été vérifié après 2019.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 14 h la veille, 14 h le jour de l'annonce, marchés de la source | 92 | +0,134 % | 0,010 % | +0,227 % | +1,4 | -0,186 % | -0,8 | +1,8 % | -1,4 % | +0,7 | trop peu de trades |
| 14 h la veille, un quart d'heure avant l'annonce, marchés de la source | 92 | +0,113 % | 0,010 % | +0,232 % | +1,4 | -0,267 % | -1,1 | +1,9 % | -2,0 % | +0,5 | trop peu de trades |
| ouverture de la veille, un quart d'heure avant l'annonce (Kurov), marchés de la source | 92 | +0,030 % | 0,010 % | +0,153 % | +0,8 | -0,356 % | -1,4 | +1,2 % | -2,7 % | -0,1 | trop peu de trades |
| contrôle : tous les autres jours, de 14 h à 14 h, marchés de la source | 2839 | +0,055 % | 0,011 % | +0,018 % | +0,4 | -0,000 % | -0,0 | +4,4 % | -0,1 % | -0,1 | ne tient pas |
| contrôle : tous les autres jours, de 14 h à 14 h, US100 (un des trois meilleurs marchés à la sélection) | 710 | +0,070 % | 0,008 % | +0,046 % | +0,9 | -0,005 % | -0,1 | +11,1 % | -1,1 % | -0,1 | ne tient pas |
| contrôle : tous les autres jours, de 14 h à 14 h, US500 (un des trois meilleurs marchés à la sélection) | 709 | +0,062 % | 0,008 % | +0,034 % | +0,9 | -0,002 % | -0,0 | +8,1 % | -0,5 % | -0,0 | ne tient pas |
| contrôle : tous les autres jours, de 14 h à 14 h, US30 (un des trois meilleurs marchés à la sélection) | 710 | +0,044 % | 0,005 % | +0,009 % | +0,2 | +0,002 % | +0,0 | +2,2 % | +0,4 % | -0,1 | positive, sous la barre |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 14 h la veille, 14 h le jour de l'annonce, marchés de la source | 68 | +0,052 % | 0,009 % | +0,059 % | +0,6 | -0,049 % | -0,2 | +0,5 % | -0,4 % | +0,1 | trop peu de trades |
| 14 h la veille, un quart d'heure avant l'annonce, marchés de la source | 68 | +0,012 % | 0,009 % | +0,052 % | +0,4 | -0,149 % | -0,6 | +0,4 % | -1,3 % | -0,3 | trop peu de trades |
| ouverture de la veille, un quart d'heure avant l'annonce (Kurov), marchés de la source | 68 | -0,086 % | 0,009 % | -0,039 % | -0,3 | -0,263 % | -1,0 | -0,3 % | -2,4 % | -1,1 | trop peu de trades |
| contrôle : tous les autres jours, de 14 h à 14 h, marchés de la source | 1926 | +0,032 % | 0,010 % | -0,006 % | -0,1 | -0,019 % | -0,2 | -1,3 % | -4,6 % | -0,1 | perd, mangée par les frais |
| contrôle : tous les autres jours, de 14 h à 14 h, US100 (un des trois meilleurs marchés à la sélection) | 482 | +0,046 % | 0,007 % | +0,012 % | +0,2 | -0,007 % | -0,1 | +2,9 % | -1,8 % | -0,1 | ne tient pas |
| contrôle : tous les autres jours, de 14 h à 14 h, US500 (un des trois meilleurs marchés à la sélection) | 481 | +0,036 % | 0,006 % | +0,002 % | +0,0 | -0,010 % | -0,1 | +0,4 % | -2,5 % | -0,0 | ne tient pas |
| contrôle : tous les autres jours, de 14 h à 14 h, US30 (un des trois meilleurs marchés à la sélection) | 482 | +0,027 % | 0,004 % | -0,011 % | -0,2 | -0,010 % | -0,1 | -2,5 % | -2,4 % | -0,0 | perd, mangée par les frais |

### Tournant du mois

Source : Lakonishok et Smidt (1988), McConnell et Xu (Financial Analysts Journal 2008), Quantpedia, Quantseeker (2025) (https://quantpedia.com/strategies/turn-of-the-month-in-equity-indexes). McConnell et Xu, 1926-2005 : +0,15 % par jour sur les quatre jours du tournant, à peu près zéro les autres jours ; présent dans 31 pays sur 35. Quantseeker 2025 (0,05 % de frais par ordre) : la fenêtre classique n'est plus significative sur les ETF américains ; la fenêtre large l'est encore sur la plupart des ETF d'actions (0,05 à 0,12 % par jour), mais rapporte moins par an que l'indice gardé.

Règle codée : chaque indice sur ses propres jours de bourse. Fenêtre classique : achat à la clôture de l'avant-dernier jour de bourse du mois, vente à la clôture du troisième jour de bourse du mois suivant (le dernier jour et les trois premiers). Fenêtre large d'Etula et al., reprise par Quantseeker : achat à la clôture du cinquième jour avant la fin du mois, même vente (les quatre derniers jours et les trois premiers, 7 jours). Sans stop ni filtre. Contrôle : chacun des jours hors de la fenêtre classique, acheté à la clôture précédente et vendu à sa clôture. Le rang d'un jour dans son mois vient des dates des bougies, jamais des cours. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : confirmé par deux relectures ; l'article de McConnell et Xu n'a été lu que par son résumé, les chiffres de Quantseeker sont dans des images.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| fenêtre classique : dernier jour et trois premiers, marchés de la source | 1152 | +0,091 % | 0,020 % | -0,147 % | -0,7 | +0,114 % | +0,4 | -1,8 % | +1,4 % | -0,4 | ne tient pas |
| fenêtre large : quatre derniers jours et trois premiers, marchés de la source | 1152 | +0,320 % | 0,020 % | -0,017 % | -0,1 | +0,264 % | +0,9 | -0,2 % | +3,2 % | +0,2 | ne tient pas |
| contrôle : les autres jours du mois, marchés de la source | 19527 | +0,043 % | 0,020 % | -0,014 % | -0,5 | +0,004 % | +0,1 | -2,9 % | +0,7 % | +0,2 | ne tient pas |
| fenêtre large : quatre derniers jours et trois premiers, US30 (un des trois meilleurs marchés à la sélection) | 144 | +0,475 % | 0,004 % | +0,214 % | +0,9 | +0,304 % | +1,1 | +2,6 % | +3,6 % | +1,0 | positive, sous la barre |
| fenêtre large : quatre derniers jours et trois premiers, US500 (un des trois meilleurs marchés à la sélection) | 144 | +0,499 % | 0,008 % | +0,218 % | +0,9 | +0,360 % | +1,2 | +2,6 % | +4,3 % | +0,8 | positive, sous la barre |
| fenêtre large : quatre derniers jours et trois premiers, US100 (un des trois meilleurs marchés à la sélection) | 144 | +0,632 % | 0,006 % | +0,262 % | +0,8 | +0,682 % | +1,5 | +3,1 % | +8,2 % | +0,5 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| fenêtre classique : dernier jour et trois premiers, marchés de la source | 280 | +0,153 % | 0,015 % | -0,343 % | -0,9 | +0,770 % | +1,3 | -4,1 % | +9,1 % | -0,1 | trop peu de trades |
| fenêtre large : quatre derniers jours et trois premiers, marchés de la source | 280 | +0,323 % | 0,015 % | -0,224 % | -0,5 | +0,753 % | +1,5 | -2,7 % | +8,9 % | -0,1 | trop peu de trades |
| contrôle : les autres jours du mois, marchés de la source | 4634 | +0,051 % | 0,015 % | +0,036 % | +1,0 | -0,061 % | -1,1 | +7,1 % | -12,3 % | -0,1 | ne tient pas |
| contrôle : les autres jours du mois, DE40 (un des trois meilleurs marchés à la sélection) | 583 | +0,062 % | 0,007 % | +0,066 % | +1,6 | -0,062 % | -0,9 | +13,0 % | -12,6 % | -0,1 | ne tient pas |
| contrôle : les autres jours du mois, US500 (un des trois meilleurs marchés à la sélection) | 574 | +0,056 % | 0,007 % | +0,055 % | +1,3 | -0,062 % | -0,9 | +10,7 % | -12,3 % | -0,2 | ne tient pas |
| contrôle : les autres jours du mois, US100 (un des trois meilleurs marchés à la sélection) | 574 | +0,059 % | 0,008 % | +0,054 % | +0,9 | -0,056 % | -0,6 | +10,6 % | -11,1 % | -0,3 | ne tient pas |

### Semaines paires du cycle de la Fed

Source : Anna Cieslak, Adair Morse et Annette Vissing-Jorgensen (Journal of Finance 2019) (https://stern.nyu.edu/sites/default/files/assets/documents/cycle_paper_cieslak_morse_vissingjorgensen.pdf). 1994-2013, rendement moyen sur 5 jours au-delà du taux sans risque : +0,57 % (semaine 0), +0,30 % (semaine 2), +0,42 % (semaine 4), +0,61 % (semaine 6) ; de 0 à -0,17 % les semaines impaires. Rester dehors les semaines impaires : Sharpe 0,8 contre 0,4 pour l'indice gardé. Sans frais.

Règle codée : jour 0 : le jour d'une annonce programmée de la Fed. Comme dans l'étude, les jours se comptent en jours de semaine, jours fériés compris (dix jours font deux semaines de calendrier ; un jour férié garde son rang, on n'y traite pas), et un jour à six jours ou moins de l'annonce suivante compte pour elle (jours -6 à -1). Acheteur les semaines 0 (jours -1 à 3), 2 (9 à 13), 4 (19 à 23) et 6 (29 à 33) : achat à la clôture du dernier jour de bourse d'avant la semaine (jours -2, 8, 18, 28), vente à la clôture de son dernier jour de bourse (jours 3, 13, 23, 33). Dehors le reste du temps, semaine -1 comprise (jours -6 à -2). La semaine 6 n'existe donc que si deux annonces sont à plus de sept semaines l'une de l'autre, une fois par an environ : elle compte peu de trades. Sans stop ni filtre. Chaque semaine paire est aussi jouée seule : la semaine 0 contient la veille de Fed, les semaines 2, 4 et 6 sont la part indépendante. Contrôle : chaque jour des semaines impaires (-1, 1, 3, 5), acheté à la clôture précédente et vendu à sa clôture. Écarts : rendement brut de l'indice, pas l'excès sur le taux sans risque de l'étude ; le tableau de sa stratégie n'a pas pu être lu, le classement des jours vient de son graphique 1 et de sa note 5. DE40, EU50 et UK100 sont une extension, hors de la source. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : définition des semaines, les huit moyennes et le Sharpe de 0,8 contre 0,4 confirmés. Relu le 15 décembre 2026 pour le compte des jours : le graphique 1 « omet les week-ends et met le rendement à zéro les jours fériés », n'utilise pas depuis l'ancienne réunion un jour situé à six jours ou moins de la suivante, et seuls 3 jours en 20 ans tombent en semaine 7. Le tableau de la stratégie et les indices étrangers étaient dans la fin non lue du PDF ; aucune reprise après 2013.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| semaines 0, 2, 4 et 6, marchés de la source | 590 | +0,304 % | 0,007 % | +0,028 % | +0,2 | +0,397 % | +1,7 | +0,7 % | +9,7 % | +0,2 | positive, sous la barre |
| semaines 0, 2, 4 et 6, tous les marchés | 1475 | +0,195 % | 0,025 % | -0,065 % | -0,4 | +0,196 % | +1,1 | -1,6 % | +4,8 % | -0,0 | ne tient pas |
| semaine 0 seule, marchés de la source | 190 | +0,263 % | 0,007 % | -0,188 % | -0,5 | +0,703 % | +1,7 | -1,5 % | +5,6 % | -0,1 | ne tient pas |
| semaine 0 seule, tous les marchés | 475 | +0,082 % | 0,025 % | -0,219 % | -0,7 | +0,156 % | +0,6 | -1,7 % | +1,2 % | -0,5 | ne tient pas |
| semaine 2 seule, marchés de la source | 190 | +0,436 % | 0,007 % | +0,328 % | +1,4 | +0,195 % | +0,4 | +2,6 % | +1,5 % | +0,8 | positive, sous la barre |
| semaine 2 seule, tous les marchés | 475 | +0,356 % | 0,025 % | +0,197 % | +0,9 | +0,151 % | +0,4 | +1,6 % | +1,2 % | +0,8 | positive, sous la barre |
| semaine 4 seule, marchés de la source | 190 | +0,300 % | 0,007 % | +0,056 % | +0,2 | +0,318 % | +0,9 | +0,4 % | +2,6 % | +0,1 | positive, sous la barre |
| semaine 4 seule, tous les marchés | 475 | +0,281 % | 0,025 % | +0,007 % | +0,0 | +0,303 % | +1,3 | +0,1 % | +2,5 % | +0,4 | positive, sous la barre |
| semaine 6 seule, marchés de la source | 20 | -0,526 % | 0,007 % | -0,871 % | -0,5 | +0,047 % | n. d. | -0,9 % | +0,0 % | -0,4 | trop peu de trades |
| semaine 6 seule, tous les marchés | 50 | -1,070 % | 0,025 % | -1,480 % | -0,7 | -0,205 % | n. d. | -1,5 % | -0,1 % | -0,7 | trop peu de trades |
| semaines 2, 4 et 6, marchés de la source | 400 | +0,323 % | 0,007 % | +0,130 % | +0,7 | +0,251 % | +0,9 | +2,2 % | +4,2 % | +0,3 | positive, sous la barre |
| semaines 2, 4 et 6, tous les marchés | 1000 | +0,249 % | 0,025 % | +0,009 % | +0,0 | +0,215 % | +0,9 | +0,1 % | +3,6 % | +0,4 | positive, sous la barre |
| contrôle : les jours des semaines impaires, marchés de la source | 3182 | +0,044 % | 0,007 % | -0,003 % | -0,1 | +0,020 % | +0,4 | -0,4 % | +2,7 % | -0,6 | ne tient pas |
| contrôle : les jours des semaines impaires, tous les marchés | 8005 | +0,031 % | 0,025 % | -0,038 % | -1,1 | -0,001 % | -0,0 | -5,0 % | -0,1 % | -0,5 | perd, mangée par les frais |
| semaine 2 seule, US100 (un des trois meilleurs marchés à la sélection) | 95 | +0,509 % | 0,006 % | +0,397 % | +1,5 | +0,280 % | +0,6 | +3,2 % | +2,2 % | +0,8 | positive, sous la barre |
| semaine 2 seule, US500 (un des trois meilleurs marchés à la sélection) | 95 | +0,362 % | 0,008 % | +0,259 % | +1,2 | +0,111 % | +0,3 | +2,1 % | +0,9 % | +0,7 | positive, sous la barre |
| semaines 2, 4 et 6, US100 (un des trois meilleurs marchés à la sélection) | 200 | +0,399 % | 0,006 % | +0,220 % | +1,1 | +0,300 % | +1,0 | +3,7 % | +5,0 % | +0,4 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| semaines 0, 2, 4 et 6, marchés de la source | 142 | +0,288 % | 0,008 % | +0,038 % | +0,1 | +0,348 % | +0,7 | +0,9 % | +8,2 % | -0,1 | positive, sous la barre |
| semaines 0, 2, 4 et 6, tous les marchés | 355 | +0,173 % | 0,016 % | -0,084 % | -0,3 | +0,213 % | +0,7 | -2,1 % | +5,0 % | -0,5 | ne tient pas |
| semaine 0 seule, marchés de la source | 46 | +0,458 % | 0,008 % | +0,426 % | +0,7 | +0,001 % | +0,0 | +3,4 % | +0,0 % | +0,3 | trop peu de trades |
| semaine 0 seule, tous les marchés | 115 | -0,053 % | 0,016 % | -0,296 % | -0,7 | -0,054 % | -0,1 | -2,4 % | -0,4 % | -0,9 | trop peu de trades |
| semaine 2 seule, marchés de la source | 46 | +0,068 % | 0,008 % | -0,258 % | -0,3 | +0,320 % | +0,3 | -2,1 % | +2,4 % | -0,5 | trop peu de trades |
| semaine 2 seule, tous les marchés | 115 | +0,145 % | 0,016 % | -0,214 % | -0,3 | +0,424 % | +0,6 | -1,7 % | +3,2 % | -0,3 | trop peu de trades |
| semaine 4 seule, marchés de la source | 48 | +0,325 % | 0,008 % | -0,085 % | -0,2 | +0,678 % | +0,9 | -0,7 % | +5,8 % | +0,0 | trop peu de trades |
| semaine 4 seule, tous les marchés | 120 | +0,428 % | 0,016 % | +0,261 % | +0,8 | +0,262 % | +0,6 | +2,1 % | +2,2 % | +0,6 | trop peu de trades |
| semaine 6 seule, marchés de la source | 2 | +0,571 % | 0,008 % | +0,541 % | n. d. | n. d. % | n. d. | +0,3 % | n. d. % | n. d. | trop peu de trades |
| semaine 6 seule, tous les marchés | 5 | -0,084 % | 0,018 % | -0,123 % | n. d. | n. d. % | n. d. | -0,1 % | n. d. % | n. d. | trop peu de trades |
| semaines 2, 4 et 6, marchés de la source | 96 | +0,207 % | 0,008 % | -0,149 % | -0,3 | +0,511 % | +0,9 | -2,5 % | +8,2 % | -0,3 | ne tient pas |
| semaines 2, 4 et 6, tous les marchés | 240 | +0,281 % | 0,016 % | +0,019 % | +0,0 | +0,337 % | +0,9 | +0,3 % | +5,4 % | -0,0 | positive, sous la barre |
| contrôle : les jours des semaines impaires, marchés de la source | 804 | +0,074 % | 0,008 % | +0,081 % | +1,2 | -0,069 % | -0,7 | +11,2 % | -9,4 % | +0,1 | ne tient pas |
| contrôle : les jours des semaines impaires, tous les marchés | 2020 | +0,079 % | 0,016 % | +0,068 % | +1,5 | -0,048 % | -0,7 | +9,4 % | -6,7 % | +0,5 | ne tient pas |
| contrôle : les jours des semaines impaires, DE40 (un des trois meilleurs marchés à la sélection) | 406 | +0,082 % | 0,007 % | +0,097 % | +1,9 | -0,068 % | -0,8 | +13,4 % | -9,5 % | +0,3 | ne tient pas |
| contrôle : les jours des semaines impaires, UK100 (un des trois meilleurs marchés à la sélection) | 403 | +0,081 % | 0,022 % | +0,049 % | +1,4 | -0,019 % | -0,3 | +6,7 % | -2,6 % | +1,1 | ne tient pas |
| contrôle : les jours des semaines impaires, US500 (un des trois meilleurs marchés à la sélection) | 402 | +0,073 % | 0,008 % | +0,077 % | +1,4 | -0,060 % | -0,8 | +10,5 % | -8,2 % | +0,2 | ne tient pas |

### Veille de jour férié

Source : Hansen et Lunde (« Testing the significance of calendar effects »), résumés par Quantpedia (https://quantpedia.com/strategies/pre-holiday-effect). Dow Jones 1896-2002 : +0,239 % en moyenne le dernier jour de bourse avant un jour férié, environ 2,4 % par an sur une dizaine de trades.

Règle codée : achat à la clôture de l'avant-veille, vente à la clôture du dernier jour de bourse avant chaque jour férié de la liste de la source : nouvel an, Martin Luther King, Presidents' Day, vendredi saint, Memorial Day, 4 juillet, fête du travail, jour des élections, Thanksgiving, Noël (jours de fermeture de la bourse de New York). Le jour des élections n'est plus un jour de fermeture de la bourse et la source ne dit pas quelles années compter : il est joué chaque année (le mardi qui suit le premier lundi de novembre), et la règle est rejouée sans lui. Juneteenth, fermé depuis 2022, n'est pas dans la liste de la source. Sans stop ni filtre. Contrôle : le même achat d'un jour, tous les autres jours. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : confirmé sur la page Quantpedia ; l'étude n'a été lue que par son résumé, son échantillon s'arrête en 2002 et aucune reprise n'a été trouvée.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| liste de la source, jour des élections compris, marchés de la source | 476 | +0,179 % | 0,009 % | +0,163 % | +1,7 | +0,097 % | +1,1 | +1,6 % | +0,9 % | +1,9 | positive, sous la barre |
| sans le jour des élections, marchés de la source | 428 | +0,138 % | 0,009 % | +0,088 % | +0,9 | +0,143 % | +1,4 | +0,8 % | +1,2 % | +1,2 | positive, sous la barre |
| contrôle : tous les autres jours, marchés de la source | 11562 | +0,045 % | 0,009 % | -0,007 % | -0,3 | +0,025 % | +0,8 | -1,7 % | +6,1 % | -0,3 | ne tient pas |
| liste de la source, jour des élections compris, RTY (un des trois meilleurs marchés à la sélection) | 119 | +0,265 % | 0,018 % | +0,236 % | +1,9 | +0,185 % | +1,6 | +2,4 % | +1,8 % | +2,5 | positive, sous la barre |
| liste de la source, jour des élections compris, US500 (un des trois meilleurs marchés à la sélection) | 119 | +0,176 % | 0,008 % | +0,165 % | +1,7 | +0,087 % | +1,0 | +1,7 % | +0,8 % | +1,9 | positive, sous la barre |
| liste de la source, jour des élections compris, US30 (un des trois meilleurs marchés à la sélection) | 119 | +0,128 % | 0,004 % | +0,121 % | +1,3 | +0,042 % | +0,5 | +1,2 % | +0,4 % | +1,2 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| liste de la source, jour des élections compris, marchés de la source | 112 | +0,079 % | 0,011 % | +0,059 % | +0,4 | -0,005 % | -0,0 | +0,6 % | -0,0 % | +0,1 | trop peu de trades |
| sans le jour des élections, marchés de la source | 100 | +0,110 % | 0,011 % | +0,084 % | +0,6 | +0,058 % | +0,4 | +0,8 % | +0,4 % | +0,3 | trop peu de trades |
| contrôle : tous les autres jours, marchés de la source | 2824 | +0,057 % | 0,011 % | +0,024 % | +0,6 | -0,007 % | -0,1 | +5,7 % | -1,8 % | -0,1 | ne tient pas |
| contrôle : tous les autres jours, US100 (un des trois meilleurs marchés à la sélection) | 706 | +0,077 % | 0,008 % | +0,049 % | +1,0 | +0,009 % | +0,1 | +11,9 % | +2,2 % | +0,1 | positive, sous la barre |
| contrôle : tous les autres jours, US500 (un des trois meilleurs marchés à la sélection) | 706 | +0,062 % | 0,008 % | +0,035 % | +0,9 | -0,004 % | -0,1 | +8,4 % | -1,0 % | -0,0 | ne tient pas |
| contrôle : tous les autres jours, US30 (un des trois meilleurs marchés à la sélection) | 706 | +0,045 % | 0,005 % | +0,020 % | +0,5 | -0,019 % | -0,3 | +4,8 % | -4,5 % | -0,0 | ne tient pas |

### Veille de jour férié, version pétrole

Source : Quantpedia (note du 14 octobre 2024) (https://quantpedia.com/pre-holiday-effect-in-commodities/). ETF pétrole USO (depuis 2006) et essence UGA (depuis 2008), jusqu'en août 2024 : courbe décrite comme montant régulièrement ; aucun chiffre dans le texte, pas de frais.

Règle codée : achat à la clôture du cinquième jour de bourse avant un jour férié américain, vente à la clôture du dernier jour de bourse avant (4 jours tenus). Neuf fêtes, jours de fermeture complète de la bourse de New York : nouvel an, Martin Luther King, Presidents' Day, Memorial Day, Juneteenth (depuis 2022), 4 juillet, fête du travail, Thanksgiving, Noël. Les jours de bourse sont ceux de New York, où cote l'ETF de la source ; notre pétrole est un CFD sur le contrat à terme, pas cet ETF. Sans stop ni filtre. Contrôle : les autres jours, en tenues de 4 jours mises bout à bout. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : confirmé sur la page Quantpedia : tous les chiffres sont dans des images, aucun frais compté.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| du cinquième jour avant la fête à la veille, marchés de la source | 100 | +0,675 % | 0,047 % | +0,566 % | +1,0 | +0,528 % | +0,8 | +4,6 % | +4,6 % | +1,1 | positive, sous la barre |
| contrôle : les autres jours, par 4, marchés de la source | 715 | +0,138 % | 0,047 % | +0,037 % | +0,2 | -0,043 % | -0,1 | +2,2 % | -2,6 % | -0,2 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| du cinquième jour avant la fête à la veille, marchés de la source | 25 | -0,058 % | 0,059 % | +0,596 % | +0,9 | -2,225 % | -1,2 | +5,4 % | -16,6 % | -0,3 | trop peu de trades |
| contrôle : les autres jours, par 4, marchés de la source | 176 | +0,160 % | 0,057 % | -0,382 % | -1,2 | +0,892 % | +1,0 | -22,9 % | +53,2 % | -0,1 | ne tient pas |

### Semaine d'expiration des options

Source : Chris Stivers et Licheng Sun (Journal of Banking & Finance 2013), résumés par Quantpedia (https://quantpedia.com/strategies/option-expiration-week-effect). Actions du S&P 100, 1988-2010 : +0,528 % en moyenne la semaine du troisième vendredi du mois, environ 6,3 % par an pour 12 semaines (estimation de Quantpedia, sans frais) ; la semaine du quatrième vendredi est un peu faible.

Règle codée : achat à la clôture du dernier jour de bourse avant la semaine du troisième vendredi du mois, vente à la clôture du dernier jour de bourse de cette semaine (le vendredi d'expiration, le jeudi quand c'est un vendredi saint). La source achète les actions du S&P 100 : nous jouons les indices américains de grandes valeurs. Elle ne donne pas les heures : « rendement de la semaine » est lu de la clôture du vendredi à celle du vendredi suivant. Aussi jouée : la semaine d'après (celle du quatrième vendredi). Sans stop ni filtre. Contrôle : le même achat d'un jour, tous les jours hors de la semaine d'expiration. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : classique ajouté de mémoire puis contrôlé en ligne le 15 décembre 2026 : résumé de l'étude (RePEc) et page Quantpedia lus, l'étude elle-même non ouverte.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| semaine du troisième vendredi, marchés de la source | 432 | -0,016 % | 0,006 % | -0,230 % | -0,8 | -0,063 % | -0,2 | -2,8 % | -0,8 % | -1,3 | perd même sans frais |
| semaine suivante (quatrième vendredi), marchés de la source | 432 | +0,435 % | 0,006 % | +0,223 % | +0,8 | +0,383 % | +1,4 | +2,7 % | +4,6 % | +0,9 | positive, sous la barre |
| contrôle : tous les autres jours, marchés de la source | 6921 | +0,071 % | 0,006 % | +0,024 % | +0,9 | +0,051 % | +1,7 | +4,7 % | +9,8 % | +0,8 | positive, sous la barre |
| semaine suivante (quatrième vendredi), US100 (un des trois meilleurs marchés à la sélection) | 144 | +0,584 % | 0,006 % | +0,359 % | +1,2 | +0,555 % | +1,5 | +4,3 % | +6,6 % | +1,1 | positive, sous la barre |
| contrôle : tous les autres jours, US100 (un des trois meilleurs marchés à la sélection) | 2307 | +0,089 % | 0,006 % | +0,032 % | +1,0 | +0,089 % | +2,1 | +6,1 % | +17,2 % | +0,7 | positive, sous la barre |
| contrôle : tous les autres jours, US30 (un des trois meilleurs marchés à la sélection) | 2307 | +0,058 % | 0,004 % | +0,023 % | +0,8 | +0,020 % | +0,7 | +4,4 % | +3,9 % | +0,9 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| semaine du troisième vendredi, marchés de la source | 105 | -0,094 % | 0,007 % | +0,160 % | +0,4 | -1,154 % | -1,1 | +1,9 % | -13,6 % | -0,9 | trop peu de trades |
| semaine suivante (quatrième vendredi), marchés de la source | 105 | +0,733 % | 0,007 % | +0,756 % | +2,0 | +0,165 % | +0,2 | +9,1 % | +1,9 % | +1,3 | trop peu de trades |
| contrôle : tous les autres jours, marchés de la source | 1698 | +0,084 % | 0,007 % | +0,037 % | +0,9 | +0,062 % | +0,9 | +7,2 % | +12,1 % | +0,6 | positive, sous la barre |
| contrôle : tous les autres jours, US100 (un des trois meilleurs marchés à la sélection) | 566 | +0,117 % | 0,008 % | +0,070 % | +1,3 | +0,090 % | +0,8 | +13,5 % | +17,4 % | +0,9 | positive, sous la barre |
| contrôle : tous les autres jours, US500 (un des trois meilleurs marchés à la sélection) | 566 | +0,083 % | 0,008 % | +0,040 % | +1,0 | +0,050 % | +0,8 | +7,7 % | +9,7 % | +0,6 | positive, sous la barre |
| contrôle : tous les autres jours, US30 (un des trois meilleurs marchés à la sélection) | 566 | +0,054 % | 0,005 % | +0,003 % | +0,1 | +0,047 % | +0,8 | +0,5 % | +9,1 % | +0,2 | positive, sous la barre |

### Indice américain de 1 h 30 à 3 h 30, heure de New York

Source : Nina Boyarchenko, Lars Larsen et Paul Whelan (Réserve fédérale de New York, « The Overnight Drift ») ; Oleg Bondarenko et Dmitriy Muravyev, résumés par Alpha Architect (https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf). Contrat E-mini S&P 500, 1998-2020 : de 2 h à 3 h, +1,48 point de base par nuit (t de 7,1). Sharpe avant puis après frais : 2 h à 3 h, 1,1 puis -0,5 ; 1 h 30 à 3 h 30, 1,3 puis 0,3 ; 1 h 30 à 3 h 30 seulement après des ventes en fin de séance, 1,8 puis 1,1. Les auteurs : sans condition, « pas rentable en pratique ». Bondarenko et Muravyev, 2004-2018 : de 23 h 30 à 3 h 30, 7,6 % par an, Sharpe 1,67.

Règle codée : bougies de 15 minutes, heure de New York, sans stop : achat à l'ouverture de la bougie de 1 h 30, vente à l'ouverture de celle de 3 h 30, toutes les nuits cotées (si la bougie de vente manque, la première des trois heures suivantes). Autres fenêtres des sources : 2 h à 3 h, et 23 h 30 à 3 h 30. Version conditionnelle : la source mesure le sens des ordres de 15 h 15 à 16 h 15, que nous n'avons pas ; à la place (notre hypothèse) la nuit n'est jouée que si l'indice a baissé de 15 h 15 à 16 h 15 lors de la dernière séance, datant de trois jours au plus ; second remplaçant : la séance de 9 h 30 à 16 h a clôturé sous son ouverture. Le filtre de Bondarenko et Muravyev (hausse du VIX) n'est pas codable. L'US Tech 100 est une extension.

Relecture de la source : deux relectures (les 100 000 premiers caractères du rapport de la Fed, les deux résumés d'Alpha Architect) ; échantillons arrêtés en 2018 et 2020.

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 h 30 à 3 h 30, toutes les nuits, marchés de la source | 515 | +0,016 % | 0,008 % | +0,005 % | +0,4 | +0,013 % | +1,1 | +1,3 % | +3,5 % | +1,2 | positive, sous la barre |
| 1 h 30 à 3 h 30, toutes les nuits, tous les marchés | 1031 | +0,021 % | 0,008 % | +0,010 % | +0,7 | +0,018 % | +1,2 | +2,6 % | +4,8 % | +1,5 | positive, sous la barre |
| 2 h à 3 h, toutes les nuits, marchés de la source | 516 | +0,007 % | 0,008 % | -0,003 % | -0,4 | +0,002 % | +0,2 | -0,8 % | +0,4 % | +0,8 | ne tient pas |
| 2 h à 3 h, toutes les nuits, tous les marchés | 1032 | +0,009 % | 0,008 % | -0,001 % | -0,1 | +0,005 % | +0,4 | -0,3 % | +1,2 % | +1,0 | ne tient pas |
| 23 h 30 à 3 h 30, toutes les nuits, marchés de la source | 516 | +0,008 % | 0,008 % | -0,003 % | -0,2 | +0,006 % | +0,4 | -0,8 % | +1,6 % | +0,8 | ne tient pas |
| 23 h 30 à 3 h 30, toutes les nuits, tous les marchés | 1032 | +0,013 % | 0,008 % | +0,003 % | +0,2 | +0,010 % | +0,5 | +0,9 % | +2,7 % | +0,9 | positive, sous la barre |
| 1 h 30 à 3 h 30 après une baisse de 15 h 15 à 16 h 15 (hypothèse), marchés de la source | 271 | +0,008 % | 0,008 % | -0,009 % | -0,5 | +0,015 % | +0,9 | -1,1 % | +2,2 % | +0,3 | ne tient pas |
| 1 h 30 à 3 h 30 après une baisse de 15 h 15 à 16 h 15 (hypothèse), tous les marchés | 519 | +0,014 % | 0,008 % | +0,001 % | +0,1 | +0,015 % | +0,7 | +0,2 % | +2,0 % | +0,6 | positive, sous la barre |
| 1 h 30 à 3 h 30 après une séance en baisse (hypothèse), marchés de la source | 245 | +0,033 % | 0,008 % | +0,013 % | +0,5 | +0,046 % | +2,4 | +1,6 % | +5,8 % | +1,6 | positive, sous la barre |
| 1 h 30 à 3 h 30 après une séance en baisse (hypothèse), tous les marchés | 486 | +0,034 % | 0,008 % | +0,018 % | +0,7 | +0,041 % | +1,7 | +2,1 % | +5,3 % | +1,5 | positive, sous la barre |
| 1 h 30 à 3 h 30, toutes les nuits, US100 (un des trois meilleurs marchés à la sélection) | 516 | +0,025 % | 0,007 % | +0,015 % | +0,9 | +0,024 % | +1,1 | +3,8 % | +6,2 % | +1,6 | positive, sous la barre |
| 1 h 30 à 3 h 30 après une séance en baisse (hypothèse), US100 (un des trois meilleurs marchés à la sélection) | 241 | +0,035 % | 0,007 % | +0,023 % | +0,8 | +0,037 % | +1,2 | +2,6 % | +4,8 % | +1,4 | positive, sous la barre |
| 23 h 30 à 3 h 30, toutes les nuits, US100 (un des trois meilleurs marchés à la sélection) | 516 | +0,019 % | 0,007 % | +0,010 % | +0,6 | +0,015 % | +0,5 | +2,5 % | +3,9 % | +0,9 | positive, sous la barre |

### Zone de bruit : garder la nuit les achats encore ouverts à la clôture

Source : Concretum Group (Carlo Zarattini), « Breaking the Rules of Intraday Trading », 26 mars 2026 (https://concretumgroup.com/breaking-the-rules-of-intraday-trading/). SPY, janvier 2006 à janvier 2026, sans frais. Achats vendus à la clôture : 7,3 % par an (Sharpe 0,76) ; gardés jusqu'à l'ouverture suivante : 13,4 % (0,97). Les ventes se dégradent la nuit (6,3 % à 1,5 %). Version mixte (achats gardés, ventes fermées) : environ 20 % par an, Sharpe 1,07, pire baisse -34,1 %.

Règle codée : notre règle de zone de bruit (fast/rules.py, réglages du bot sur l'US Tech 100 : bougies de 30 minutes, 14 jours, position coupée dès que le cours rentre dans la zone), entrées inchangées. Seul ajout, celui de la source : un achat encore ouvert pendant la dernière bougie n'est pas vendu à la clôture mais à l'ouverture de la séance suivante ; les ventes sont rachetées à la clôture. Un vendredi gardé paie trois nuits. Contrôles : tout fermé à la clôture (la règle du bot), et le miroir, ventes gardées la nuit, que la source dit perdant. Rejouée avec la sortie du bot sur l'Allemagne 40 (position tenue jusqu'à la fin de séance). Ce qui s'écarte : le signal de la source (bandes d'ATR autour de l'ouverture, sortie au retour à l'ouverture) n'est pas publié en entier et n'est pas recodé, c'est notre signal qui est joué ; ni dosage par la volatilité ni levier ; l'US 500 et l'Allemagne 40 sont des extensions.

Relecture de la source : date, marché, période et chiffres conformes ; le multiple d'ATR, sa durée et la taille des bougies ne sont pas publiés ; résultats du vendeur, sans frais.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achats gardés la nuit, marchés de la source | 585 | +0,062 % | 0,008 % | +0,054 % | +1,7 | +0,036 % | +0,8 | +10,6 % | +7,4 % | +1,8 | positive, sous la barre |
| achats gardés la nuit, tous les marchés | 1988 | +0,040 % | 0,007 % | +0,033 % | +1,9 | +0,014 % | +0,6 | +7,2 % | +3,4 % | +2,0 | positive, sous la barre |
| contrôle : tout fermé à la clôture, marchés de la source | 585 | +0,050 % | 0,008 % | +0,049 % | +1,5 | +0,029 % | +0,7 | +9,6 % | +6,0 % | +1,9 | positive, sous la barre |
| contrôle : tout fermé à la clôture, tous les marchés | 1988 | +0,030 % | 0,007 % | +0,029 % | +1,7 | +0,011 % | +0,5 | +6,3 % | +2,8 % | +2,2 | positive, sous la barre |
| miroir : ventes gardées la nuit, marchés de la source | 585 | +0,020 % | 0,008 % | +0,038 % | +1,0 | -0,045 % | -0,9 | +7,4 % | -9,3 % | +1,2 | ne tient pas |
| miroir : ventes gardées la nuit, tous les marchés | 1988 | +0,018 % | 0,007 % | +0,027 % | +1,1 | -0,026 % | -1,0 | +6,0 % | -6,2 % | +1,4 | ne tient pas |
| achats gardés la nuit, position tenue jusqu'à la fin de séance, marchés de la source | 429 | +0,115 % | 0,008 % | +0,108 % | +1,8 | +0,056 % | +0,7 | +15,7 % | +8,4 % | +1,6 | positive, sous la barre |
| achats gardés la nuit, position tenue jusqu'à la fin de séance, tous les marchés | 1405 | +0,080 % | 0,007 % | +0,074 % | +2,1 | +0,023 % | +0,5 | +11,4 % | +3,9 % | +1,8 | positive, sous la barre |
| contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, marchés de la source | 429 | +0,084 % | 0,008 % | +0,077 % | +1,3 | +0,072 % | +1,0 | +11,1 % | +10,9 % | +1,8 | positive, sous la barre |
| contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, tous les marchés | 1405 | +0,058 % | 0,008 % | +0,060 % | +1,9 | +0,032 % | +0,8 | +9,3 % | +5,5 % | +2,3 | positive, sous la barre |
| contrôle : tenue jusqu'à la fin de séance, tout fermé à la clôture, DE40 (un des trois meilleurs marchés à la sélection) | 514 | +0,064 % | 0,007 % | +0,063 % | +2,0 | +0,044 % | +0,9 | +10,8 % | +8,3 % | +2,4 | positive, sous la barre |
| contrôle : tout fermé à la clôture, DE40 (un des trois meilleurs marchés à la sélection) | 762 | +0,033 % | 0,007 % | +0,031 % | +1,8 | +0,017 % | +0,6 | +7,8 % | +4,6 % | +2,3 | positive, sous la barre |
| achats gardés la nuit, DE40 (un des trois meilleurs marchés à la sélection) | 762 | +0,037 % | 0,007 % | +0,029 % | +1,6 | +0,014 % | +0,5 | +7,4 % | +3,8 % | +1,8 | positive, sous la barre |

### Indice européen acheté en fin de séance, vendu à l'ouverture

Source : Andrea Unger (Unger Academy, stratégie « bias » sur le DAX) ; contrôles de Rene Berteit (stock3) et d'une note de STOXX (https://ungeracademy.com/blog/trading-dax-futures-eur122-000-in-2-years-with-these-strategies-explanation-rules). Unger, un contrat DAX : 173 trades depuis avril 2021, 56 % de gagnants, plus de 38 000 euros. stock3 : 4 499 nuits, environ 0,034 % brut par nuit, « pas utilisable tel quel ». STOXX, EURO STOXX 50, 2016-2025 : la nuit +12,9 % par an, la journée -4,3 % ; la nuit moins 2 points de base par jour, 7,3 %, sous l'indice gardé.

Règle codée : achat seul, chaque jour coté, sans stop ni filtre. À la minute (bougies de 15 minutes) : achat à 17 h 15, vente à 9 h le jour coté suivant, heure de Francfort (fuseau supposé, la source n'en donne pas). Bougies de 30 minutes, séance seule : 17 h 15 n'existe pas, l'achat se fait à la clôture de la séance (17 h 30) et la vente à l'ouverture de la séance suivante (9 h). Second réglage : achat à 17 h. L'US 500 et l'US Tech 100 servent de contrôle : achat à la clôture de 16 h (15 h 30 pour le second réglage), vente à l'ouverture de 9 h 30, heure de New York. Un vendredi paie trois nuits. Les jours fériés ne sont pas retirés. La source compte 173 trades en deux ans environ, bien moins qu'un par jour, sans donner de filtre : ici chaque jour coté.

Relecture de la source : entrée à 17 h 15 et sortie à 9 h confirmées ; le gain moyen par trade d'Unger ne colle pas avec ses totaux et sa phrase sur les frais se contredit.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, marchés de la source | 757 | +0,055 % | 0,007 % | +0,035 % | +1,0 | -0,023 % | -0,5 | +8,9 % | -6,1 % | +0,0 | ne tient pas |
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, tous les marchés | 3774 | +0,048 % | 0,014 % | +0,012 % | +0,4 | -0,016 % | -0,4 | +3,1 % | -4,1 % | -0,0 | ne tient pas |
| achat à 17 h, vente à 9 h, marchés de la source | 759 | +0,053 % | 0,007 % | +0,043 % | +1,3 | -0,047 % | -0,9 | +11,1 % | -12,1 % | -0,1 | ne tient pas |
| achat à 17 h, vente à 9 h, tous les marchés | 3784 | +0,047 % | 0,014 % | +0,016 % | +0,6 | -0,028 % | -0,7 | +4,0 % | -7,2 % | -0,1 | ne tient pas |
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, US100 (un des trois meilleurs marchés à la sélection) | 756 | +0,070 % | 0,008 % | +0,042 % | +1,1 | +0,007 % | +0,1 | +10,8 % | +1,9 % | -0,0 | positive, sous la barre |
| achat à 17 h, vente à 9 h, US100 (un des trois meilleurs marchés à la sélection) | 758 | +0,074 % | 0,008 % | +0,043 % | +1,1 | +0,017 % | +0,3 | +11,0 % | +4,5 % | +0,1 | positive, sous la barre |
| achat à 17 h, vente à 9 h, US500 (un des trois meilleurs marchés à la sélection) | 758 | +0,056 % | 0,008 % | +0,021 % | +0,7 | +0,010 % | +0,2 | +5,4 % | +2,6 % | +0,0 | positive, sous la barre |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, marchés de la source | 516 | +0,041 % | 0,007 % | +0,017 % | +0,3 | -0,022 % | -0,5 | +4,3 % | -5,9 % | +0,3 | ne tient pas |
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, tous les marchés | 2536 | +0,034 % | 0,013 % | -0,006 % | -0,2 | -0,017 % | -0,4 | -1,6 % | -4,5 % | +0,3 | perd, mangée par les frais |
| achat à 17 h, vente à 9 h, marchés de la source | 516 | +0,043 % | 0,007 % | +0,029 % | +0,5 | -0,042 % | -0,9 | +7,3 % | -11,1 % | +0,3 | ne tient pas |
| achat à 17 h, vente à 9 h, tous les marchés | 2565 | +0,035 % | 0,013 % | -0,000 % | -0,0 | -0,024 % | -0,6 | -0,1 % | -6,4 % | +0,3 | perd, mangée par les frais |
| achat à 17 h, vente à 9 h, US100 (un des trois meilleurs marchés à la sélection) | 514 | +0,055 % | 0,008 % | +0,008 % | +0,1 | +0,034 % | +0,4 | +2,0 % | +8,9 % | +0,5 | positive, sous la barre |
| achat à 17 h 15 (à 30 minutes : à la clôture de 17 h 30), vente à 9 h, US100 (un des trois meilleurs marchés à la sélection) | 500 | +0,049 % | 0,008 % | +0,005 % | +0,1 | +0,023 % | +0,3 | +1,2 % | +5,7 % | +0,4 | positive, sous la barre |
| achat à 17 h, vente à 9 h, FR40 (un des trois meilleurs marchés à la sélection) | 506 | +0,014 % | 0,011 % | -0,005 % | -0,1 | -0,073 % | -1,8 | -1,3 % | -19,1 % | +0,2 | perd, mangée par les frais |

### Or acheté la nuit

Source : Istvan Oldemar Schuch Schuch (blog MQL5, 6 novembre 2026) ; mining.com (SK Options Trading) ; Quantified Strategies (https://www.mql5.com/en/blogs/post/779464). MQL5, or, 2011 à octobre 2026, écart et financement payés : 2 489 trades, +2,74 points de base par trade (t de 2,86) ; +0,07 jusqu'à mi-2020, +5,49 ensuite ; +1,56 avec le dimanche soir. Quantified Strategies, clôture à ouverture : environ +0,04 % par nuit, « sans doute pas jouable après frais ». mining.com, 2001-2010, sans frais : du fixing de l'après-midi à celui du matin, +947 %.

Règle codée : achat seul, sans stop, à l'ouverture des bougies de 30 minutes. Ligne principale (MQL5) : achat à 18 h, heure de New York, les lundi, mardi, mercredi et jeudi, vente à 3 h. Le même avec le dimanche soir. Fixings de Londres : achat à 15 h, vente à 10 h 30 le jour coté suivant, et le miroir de mining.com, vente à 10 h 30 rachetée à 15 h. Clôture à ouverture de la bourse : achat à 16 h, vente à 9 h 30, heure de New York. Contrôle : la journée, achat à 3 h, vente à 16 h 30. Si la bougie de vente manque (fermeture avancée, jour férié), la vente se fait à la première bougie des trois heures suivantes : pour le contrôle, c'est parfois la reprise de 18 h. L'écart achat-vente payé à 18 h est celui de la fin de cette bougie (18 h 30), le seul que nos bougies gardent : celui de la reprise elle-même peut être plus large. Un vendredi gardé paie trois nuits. Nos cours commencent en 2024, dans la période où la source dit que la règle marche : ce n'est pas un contrôle indépendant. L'argent est une extension.

Relecture de la source : chiffres conformes dans toutes les sources ; le résultat de MQL5 est un survivant parmi environ 49 000 essais, avec des jours choisis après coup, nul pendant ses neuf premières années.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 18 h à 3 h (New York), du lundi au jeudi, marchés de la source | 608 | +0,063 % | 0,012 % | +0,055 % | +2,3 | +0,042 % | +0,5 | +11,3 % | +8,7 % | +0,9 | positive, sous la barre |
| 18 h à 3 h (New York), du lundi au jeudi, tous les marchés | 1216 | +0,054 % | 0,051 % | +0,011 % | +0,4 | -0,013 % | -0,1 | +2,3 % | -2,6 % | +0,4 | ne tient pas |
| 18 h à 3 h, dimanche soir compris, marchés de la source | 761 | +0,057 % | 0,012 % | +0,058 % | +2,5 | +0,015 % | +0,2 | +15,1 % | +3,8 % | +0,7 | positive, sous la barre |
| 18 h à 3 h, dimanche soir compris, tous les marchés | 1521 | +0,065 % | 0,052 % | +0,024 % | +0,8 | -0,008 % | -0,1 | +6,1 % | -2,1 % | +0,7 | ne tient pas |
| 15 h à 10 h 30 le lendemain (Londres), marchés de la source | 760 | +0,067 % | 0,012 % | +0,113 % | +3,0 | -0,132 % | -1,3 | +29,1 % | -34,1 % | -0,2 | ne tient pas |
| 15 h à 10 h 30 le lendemain (Londres), tous les marchés | 1519 | +0,095 % | 0,044 % | +0,133 % | +2,8 | -0,192 % | -1,2 | +34,5 % | -49,6 % | +0,1 | ne tient pas |
| miroir : vente de 10 h 30 à 15 h (Londres), marchés de la source | 760 | -0,018 % | 0,012 % | -0,013 % | -0,5 | -0,065 % | -1,2 | -3,4 % | -16,8 % | -0,3 | perd même sans frais |
| miroir : vente de 10 h 30 à 15 h (Londres), tous les marchés | 1520 | -0,004 % | 0,044 % | -0,031 % | -1,0 | -0,084 % | -1,0 | -8,1 % | -21,6 % | +0,3 | perd même sans frais |
| 16 h à 9 h 30 le lendemain (New York), marchés de la source | 733 | +0,094 % | 0,013 % | +0,091 % | +2,4 | -0,006 % | -0,1 | +22,7 % | -1,5 % | +0,5 | ne tient pas |
| 16 h à 9 h 30 le lendemain (New York), tous les marchés | 1467 | +0,103 % | 0,050 % | +0,075 % | +1,6 | -0,060 % | -0,4 | +18,8 % | -15,1 % | +0,3 | ne tient pas |
| contrôle : la journée, 3 h à 16 h 30 (New York), marchés de la source | 761 | +0,006 % | 0,013 % | +0,047 % | +1,2 | -0,124 % | -1,4 | +12,1 % | -32,3 % | -0,7 | ne tient pas |
| contrôle : la journée, 3 h à 16 h 30 (New York), tous les marchés | 1522 | +0,003 % | 0,054 % | +0,044 % | +0,9 | -0,255 % | -1,9 | +11,4 % | -66,2 % | -0,7 | ne tient pas |
| 15 h à 10 h 30 le lendemain (Londres), SILVER (un des trois meilleurs marchés à la sélection) | 759 | +0,123 % | 0,077 % | +0,154 % | +2,3 | -0,252 % | -1,1 | +39,8 % | -65,0 % | +0,2 | ne tient pas |
| 16 h à 9 h 30 le lendemain (New York), SILVER (un des trois meilleurs marchés à la sélection) | 734 | +0,113 % | 0,088 % | +0,060 % | +0,9 | -0,115 % | -0,5 | +14,9 % | -28,6 % | +0,2 | ne tient pas |
| contrôle : la journée, 3 h à 16 h 30 (New York), SILVER (un des trois meilleurs marchés à la sélection) | 761 | -0,001 % | 0,094 % | +0,042 % | +0,6 | -0,386 % | -2,0 | +10,7 % | -100,2 % | -0,7 | ne tient pas |

### Bitcoin au plus haut de 10 jours

Source : Quantpedia : Padysak et Vojtko (mars 2022), relu par Beluska (septembre 2024) (https://quantpedia.com/trend-following-and-mean-reversion-in-bitcoin/). Règle du plus haut ou du plus bas de 10 jours, novembre 2015 à février 2022, sans frais : 98,4 % par an, volatilité 47,8 %, pire baisse -37,7 %. Relecture de février 2022 à août 2024 : la règle du plus haut « tient toujours », 20 jours mieux que 10, celle du plus bas a échoué.

Règle codée : à la clôture de la bougie du jour (minuit UTC ; 18 h à New York sur les bougies refaites) : si cette clôture est la plus haute des 10 dernières, celle du jour comprise, le bitcoin est tenu jusqu'à la clôture suivante, sinon rien. Tant que la condition tient, la position reste ouverte. Sans stop. Aussi sur 20 jours. La formule de la source est dans une image : 10 clôtures, celle du jour comprise, est notre lecture. L'ether est une extension.

Relecture de la source : règles, dates et chiffres confirmés par deux relectures ; les chiffres de la règle du plus haut seule sont dans des images ; aucun frais.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus haut de 10 jours, marchés de la source | 309 | +0,725 % | 0,068 % | +0,722 % | +1,7 | +0,329 % | +1,0 | +23,5 % | +12,2 % | +1,8 | positive, sous la barre |
| plus haut de 10 jours, tous les marchés | 594 | +0,848 % | 0,075 % | +0,918 % | +2,1 | +0,337 % | +0,9 | +29,6 % | +11,6 % | +1,9 | positive, sous la barre |
| plus haut de 20 jours, marchés de la source | 221 | +0,853 % | 0,068 % | +0,824 % | +1,5 | +0,485 % | +1,1 | +18,8 % | +13,2 % | +1,7 | positive, sous la barre |
| plus haut de 20 jours, tous les marchés | 429 | +0,945 % | 0,075 % | +1,134 % | +2,0 | +0,301 % | +0,7 | +26,0 % | +7,7 % | +1,8 | positive, sous la barre |
| plus haut de 20 jours, ETHUSD (un des trois meilleurs marchés à la sélection) | 208 | +1,043 % | 0,083 % | +1,442 % | +1,7 | +0,091 % | +0,2 | +33,2 % | +2,1 % | +1,3 | positive, sous la barre |
| plus haut de 10 jours, ETHUSD (un des trois meilleurs marchés à la sélection) | 285 | +0,982 % | 0,083 % | +1,118 % | +1,7 | +0,346 % | +0,7 | +35,6 % | +11,1 % | +1,5 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plus haut de 10 jours, marchés de la source | 94 | +0,558 % | 0,103 % | +0,454 % | +1,1 | -0,048 % | -0,1 | +15,9 % | -1,2 % | +1,1 | ne tient pas |
| plus haut de 10 jours, tous les marchés | 184 | +0,417 % | 0,109 % | +0,323 % | +0,7 | -0,186 % | -0,3 | +10,8 % | -4,9 % | +0,7 | ne tient pas |
| plus haut de 20 jours, marchés de la source | 70 | +0,573 % | 0,103 % | +0,525 % | +1,0 | -0,223 % | -0,3 | +13,9 % | -4,0 % | +0,9 | ne tient pas |
| plus haut de 20 jours, tous les marchés | 131 | +0,564 % | 0,107 % | +0,535 % | +0,8 | -0,223 % | -0,4 | +12,8 % | -4,2 % | +0,8 | ne tient pas |
| plus haut de 20 jours, ETHUSD (un des trois meilleurs marchés à la sélection) | 61 | +0,552 % | 0,112 % | +0,546 % | +0,5 | -0,224 % | -0,3 | +11,8 % | -4,3 % | +0,5 | ne tient pas |
| plus haut de 10 jours, ETHUSD (un des trois meilleurs marchés à la sélection) | 90 | +0,271 % | 0,115 % | +0,180 % | +0,3 | -0,313 % | -0,4 | +5,8 % | -8,7 % | +0,2 | ne tient pas |

### Bitcoin au plus haut de 10 jours, tenu quand la bourse de New York est fermée

Source : Quantpedia : Dujava (novembre 2024), d'après Padysak et Vojtko (https://quantpedia.com/how-to-profitably-trade-bitcoins-overnight-sessions/). Hors échantillon depuis octobre 2021 : « plus de 35 % » pour une pire baisse d'environ -12 %, sans frais ; la phrase ne dit pas pour quelle version, et semble parler de la règle de base (achat à 16 h, tenu un jour de bourse entier). Les chiffres de la version de nuit sont dans des images. Les trois nuits de la variante finale ont été choisies après avoir vu les résultats.

Règle codée : un jour où la bourse de New York ouvre, à 16 h : achat si le cours du bitcoin à 16 h est le plus haut des dix derniers relevés de 16 h (un par jour, week-ends compris, celui du jour compris) ; vente à 10 h le jour de bourse suivant (la source compte la séance de 10 h à 16 h). Un vendredi est donc tenu jusqu'au lundi, et un jour férié de la bourse est traversé (calendrier de NYSE en dur ; les clôtures avancées à 13 h sont ignorées). Sans stop. La source ne dit pas comment mesurer le plus haut de 10 jours en cours de journée : seconde lecture, le cours de 16 h est le plus haut des cours de demi-heure des 240 dernières heures. Variante finale de la source : seulement les nuits du vendredi, du lundi et du mardi. Vente à 9 h 30, l'ouverture réelle de la bourse. Contrôle : toutes les nuits, sans condition. L'ether est une extension.

Relecture de la source : règles et chiffres confirmés par deux relectures ; le chiffre hors échantillon tient en une phrase vague, aucun frais.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| au plus haut de 10 jours à 16 h, vendu à 10 h, marchés de la source | 151 | +0,217 % | 0,098 % | +0,153 % | +0,7 | -0,309 % | -0,8 | +8,5 % | -13,2 % | +0,6 | ne tient pas |
| au plus haut de 10 jours à 16 h, vendu à 10 h, tous les marchés | 274 | +0,279 % | 0,105 % | +0,279 % | +1,2 | -0,472 % | -1,2 | +14,2 % | -17,8 % | +0,9 | ne tient pas |
| au plus haut des 240 dernières heures, marchés de la source | 24 | -0,390 % | 0,110 % | -0,312 % | -0,7 | -1,901 % | -2,0 | -3,1 % | -8,1 % | -1,2 | trop peu de trades |
| au plus haut des 240 dernières heures, tous les marchés | 48 | +0,576 % | 0,113 % | +0,342 % | +0,7 | +0,643 % | +0,3 | +3,6 % | +2,1 % | +0,9 | positive, sous la barre |
| seulement les nuits du vendredi, du lundi et du mardi, marchés de la source | 93 | +0,148 % | 0,102 % | +0,044 % | +0,2 | -0,314 % | -0,7 | +1,5 % | -8,7 % | +0,1 | ne tient pas |
| seulement les nuits du vendredi, du lundi et du mardi, tous les marchés | 167 | +0,200 % | 0,108 % | +0,150 % | +0,5 | -0,478 % | -1,1 | +4,6 % | -11,2 % | +0,3 | ne tient pas |
| vendu à 9 h 30, marchés de la source | 151 | +0,189 % | 0,098 % | +0,108 % | +0,6 | -0,287 % | -0,8 | +6,0 % | -12,2 % | +0,5 | ne tient pas |
| vendu à 9 h 30, tous les marchés | 274 | +0,284 % | 0,105 % | +0,239 % | +1,1 | -0,338 % | -0,9 | +12,1 % | -12,8 % | +1,0 | ne tient pas |
| contrôle : toutes les nuits, sans condition, marchés de la source | 738 | +0,082 % | 0,095 % | +0,026 % | +0,2 | -0,376 % | -2,3 | +6,5 % | -94,5 % | +0,4 | ne tient pas |
| contrôle : toutes les nuits, sans condition, tous les marchés | 1476 | +0,097 % | 0,104 % | +0,046 % | +0,4 | -0,402 % | -2,2 | +11,7 % | -101,0 % | +0,6 | ne tient pas |
| au plus haut de 10 jours à 16 h, vendu à 10 h, ETHUSD (un des trois meilleurs marchés à la sélection) | 123 | +0,356 % | 0,114 % | +0,430 % | +1,2 | -0,681 % | -1,4 | +19,8 % | -22,5 % | +0,9 | ne tient pas |
| vendu à 9 h 30, ETHUSD (un des trois meilleurs marchés à la sélection) | 123 | +0,401 % | 0,114 % | +0,397 % | +1,1 | -0,404 % | -0,8 | +18,3 % | -13,3 % | +1,1 | ne tient pas |
| seulement les nuits du vendredi, du lundi et du mardi, ETHUSD (un des trois meilleurs marchés à la sélection) | 74 | +0,264 % | 0,116 % | +0,278 % | +0,6 | -0,714 % | -1,2 | +7,8 % | -13,7 % | +0,4 | ne tient pas |

### Rebond des perdants de la nuit entre indices

Source : Pasquale Della Corte, Robert Kosowski et Tianyu Wang (« Market Closure and Short-Term Reversal », 2015), résumé par CXO Advisory ; rejoué par Quant Returns (https://www.cxoadvisory.com/technical-trading/overnightintraday-return-reversal-trading/). Actions américaines, 1993-2014, sans frais : 1,68 % par jour, Sharpe de 24 (des chiffres qui sentent l'effet du premier cours coté). Paniers d'ETF de secteurs, 2007-2025 : 0,13 à 0,29 % par jour brut. Aucun chiffre lisible pour les indices.

Règle codée : trois paniers joués séparément : les quatre indices américains, les quatre européens, les huit actions. Chaque jour à l'ouverture de la séance : rendement de nuit de chaque marché (ouverture contre clôture de la veille) moins la moyenne du panier ; chaque marché est pesé par l'opposé de cet écart (les perdants de la nuit sont achetés, les gagnants vendus), le tout ramené à 100 % d'achats et 100 % de ventes ; tout est fermé à la clôture du jour. Sans stop ni filtre. Le signal lit l'ouverture qui sert aussi de prix d'entrée : la règle est rejouée avec une entrée à l'ouverture de la deuxième bougie de 30 minutes. Un jour n'est joué que si tout le panier cote la veille et ouvre ce jour-là à la même minute. Les jours fériés où un indice cote sans que sa bourse ouvre ne sont pas retirés (une vingtaine de jours sur 756 pour les indices américains). Les actions sont une extension (c'est le résultat le plus fort de l'étude).

Relecture de la source : règle, poids et périodes conformes ; l'étude elle-même n'a pas été ouverte, rien après frais.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| entrée à l'ouverture, marchés de la source | 5984 | +0,006 % | 0,007 % | -0,003 % | -0,7 | +0,003 % | +0,5 | -0,8 % | +0,8 % | +1,4 | ne tient pas |
| entrée à l'ouverture, tous les marchés | 11832 | -0,020 % | 0,025 % | -0,041 % | -4,0 | -0,054 % | -3,7 | -10,3 % | -13,8 % | -2,6 | perd même sans frais |
| entrée à l'ouverture, actions | 5848 | -0,047 % | 0,043 % | -0,080 % | -4,0 | -0,113 % | -4,1 | -19,8 % | -28,4 % | -3,0 | perd même sans frais |
| contrôle : entrée à l'ouverture de la deuxième bougie, marchés de la source | 5984 | +0,000 % | 0,007 % | -0,007 % | -2,0 | -0,005 % | -1,1 | -1,9 % | -1,4 % | +0,0 | perd, mangée par les frais |
| contrôle : entrée à l'ouverture de la deuxième bougie, tous les marchés | 11832 | -0,013 % | 0,024 % | -0,036 % | -4,6 | -0,040 % | -3,8 | -9,1 % | -10,2 % | -2,2 | perd même sans frais |
| contrôle : entrée à l'ouverture de la deuxième bougie, actions | 5848 | -0,027 % | 0,041 % | -0,066 % | -4,3 | -0,075 % | -3,7 | -16,3 % | -18,9 % | -2,3 | perd même sans frais |
| entrée à l'ouverture, US30 (un des trois meilleurs marchés à la sélection) | 756 | +0,032 % | 0,003 % | +0,029 % | +1,4 | +0,029 % | +1,0 | +7,5 % | +7,4 % | +1,7 | positive, sous la barre |
| contrôle : entrée à l'ouverture de la deuxième bougie, US30 (un des trois meilleurs marchés à la sélection) | 756 | +0,026 % | 0,003 % | +0,024 % | +1,3 | +0,022 % | +0,9 | +6,2 % | +5,6 % | +1,6 | positive, sous la barre |
| entrée à l'ouverture, RTY (un des trois meilleurs marchés à la sélection) | 756 | +0,048 % | 0,014 % | +0,043 % | +1,2 | +0,015 % | +0,4 | +11,1 % | +4,0 % | +1,8 | positive, sous la barre |

### Écart du week-end à contre-pied (devises et or)

Source : EarnForex (« Forex Gap Strategy ») ; FXNX (« Forex Weekend Gap Size: 500 Sunday Opens and Their Fill Rates ») (https://www.earnforex.com/forex-strategy/forex-gap-strategy). EarnForex : 1 612 pips en sept semaines sur le GBP/JPY (mai 2010), six signaux bons sur sept, rien d'autre. FXNX (https://fxnx.com/en/blog/forex-weekend-gap-size-500-sunday-opens-their-fill-rates) : 73 % des écarts comblés en 24 heures, 85 % sous un demi-ATR, 28 % au-dessus de 0,75 ATR ; aucun résultat de trading.

Règle codée : classique ajouté, deux sources en ligne. Écart : première cotation de la semaine contre la dernière du vendredi. EarnForex (ligne principale) : si l'écart vaut au moins 5 fois l'écart achat-vente moyen des cinq derniers jours, position contre l'écart à la reprise, ni stop ni objectif, fermée à la dernière clôture de la semaine. FXNX : écart entre 0,2 et 0,5 fois l'ATR(14) des journées, entrée contre l'écart, objectif à la clôture du vendredi, stop à 1,2 fois la distance entre l'entrée et cet objectif (la page se contredit : ailleurs elle mesure cette distance à la reprise) ; la source attend 35 à 45 minutes après la reprise : ici l'ouverture de la deuxième bougie de 30 minutes, si l'écart n'est pas déjà comblé ; elle ne donne pas de sortie au temps : fin de la première journée (notre choix, c'est sa fenêtre de 24 heures). Sur les bougies journalières, la reprise du dimanche est l'ouverture de la bougie du lundi, l'entrée FXNX se fait à cette ouverture, et l'écart achat-vente compté est l'habituel, plus étroit que celui de la reprise : ces lignes sont flattées ; à l'inverse, quand la bougie du lundi touche le stop et l'objectif de FXNX, le moteur compte le stop, ce qui noircit cette ligne-là : pour FXNX, la mesure à 30 minutes fait foi. EarnForex recommande le GBP/JPY, que nous n'avons pas ; l'or est une extension.

Relecture de la source : règles lues en ligne le 15 décembre 2026 ; aucune des deux pages ne publie de test sérieux.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, marchés de la source | 976 | +0,081 % | 0,008 % | +0,045 % | +0,7 | -0,014 % | -0,2 | +1,2 % | -0,4 % | +1,6 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, tous les marchés | 1390 | +0,053 % | 0,009 % | +0,057 % | +0,9 | -0,139 % | -1,5 | +1,6 % | -4,1 % | +0,9 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, matières premières | 414 | -0,012 % | 0,011 % | +0,083 % | +0,7 | -0,470 % | -1,9 | +3,0 % | -15,2 % | -0,2 | ne tient pas |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, marchés de la source | 188 | -0,043 % | 0,008 % | -0,053 % | -1,7 | -0,050 % | -1,4 | -0,2 % | -0,3 % | -2,0 | perd même sans frais |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, tous les marchés | 279 | -0,053 % | 0,009 % | -0,046 % | -1,6 | -0,091 % | -2,0 | -0,2 % | -0,6 % | -2,3 | perd même sans frais |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, matières premières | 91 | -0,073 % | 0,011 % | -0,033 % | -0,6 | -0,208 % | -1,5 | -0,3 % | -1,4 % | -1,4 | perd même sans frais |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, USDJPY (un des trois meilleurs marchés à la sélection) | 344 | +0,193 % | 0,008 % | +0,165 % | +1,9 | +0,085 % | +0,7 | +4,6 % | +2,6 % | +2,6 | positive, sous la barre |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, EURUSD (un des trois meilleurs marchés à la sélection) | 352 | +0,008 % | 0,006 % | -0,006 % | -0,1 | -0,120 % | -1,4 | -0,2 % | -3,9 % | +0,2 | perd, mangée par les frais |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, USDJPY (un des trois meilleurs marchés à la sélection) | 68 | -0,044 % | 0,008 % | -0,008 % | -0,2 | -0,121 % | -2,3 | -0,0 % | -0,8 % | -1,4 | perd même sans frais |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, marchés de la source | 1652 | +0,102 % | 0,015 % | +0,051 % | +0,9 | +0,015 % | +0,2 | +1,0 % | +0,3 % | +2,4 | positive, sous la barre |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, marchés de la source | 510 | -0,027 % | 0,017 % | -0,057 % | -2,6 | -0,024 % | -1,2 | -0,3 % | -0,2 % | -1,9 | perd même sans frais |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, GBPJPY (un des trois meilleurs marchés à la sélection) | 278 | +0,276 % | 0,014 % | +0,232 % | +1,9 | +0,178 % | +1,7 | +5,3 % | +4,2 % | +2,8 | positive, sous la barre |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, EURJPY (un des trois meilleurs marchés à la sélection) | 276 | +0,158 % | 0,012 % | +0,130 % | +1,3 | +0,036 % | +0,3 | +2,9 % | +0,8 % | +1,9 | positive, sous la barre |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, NZDUSD (un des trois meilleurs marchés à la sélection) | 176 | +0,141 % | 0,027 % | +0,144 % | +0,9 | -0,156 % | -0,7 | +2,4 % | -1,8 % | +1,3 | ne tient pas |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, marchés de la source | 217 | +0,008 % | 0,052 % | -0,089 % | -0,8 | -0,095 % | -0,7 | -2,0 % | -2,9 % | -0,4 | perd, mangée par les frais |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, tous les marchés | 311 | -0,115 % | 0,041 % | -0,025 % | -0,2 | -0,480 % | -2,6 | -0,6 % | -15,7 % | -1,3 | perd même sans frais |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, matières premières | 94 | -0,398 % | 0,014 % | +0,126 % | +0,3 | -1,342 % | -2,3 | +3,5 % | -54,2 % | -1,3 | ne tient pas |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, marchés de la source | 46 | +0,023 % | 0,028 % | -0,055 % | -0,7 | +0,040 % | +0,9 | -0,2 % | +0,3 % | +0,4 | trop peu de trades |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, tous les marchés | 67 | -0,051 % | 0,023 % | -0,053 % | -0,8 | -0,108 % | -0,6 | -0,2 % | -0,9 % | -0,7 | trop peu de trades |
| FXNX : 0,2 à 0,5 ATR, objectif à la clôture du vendredi, fin de journée, matières premières | 21 | -0,215 % | 0,013 % | -0,048 % | -0,4 | -0,392 % | -0,8 | -0,2 % | -4,6 % | -0,9 | trop peu de trades |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, USDJPY (un des trois meilleurs marchés à la sélection) | 75 | +0,041 % | 0,042 % | -0,085 % | -0,5 | +0,024 % | +0,1 | -2,1 % | +0,6 % | -0,4 | ne tient pas |
| EarnForex : au moins 5 écarts achat-vente, tenu jusqu'au vendredi, EURUSD (un des trois meilleurs marchés à la sélection) | 90 | -0,103 % | 0,040 % | -0,196 % | -1,2 | -0,187 % | -1,3 | -5,4 % | -7,0 % | -1,2 | perd même sans frais |

### Plage asiatique des devises à contre-pied

Source : article MQL5 n° 4102, « Night trading during the Asian session: How to stay profitable » (robot BollingerBandsForFlat) (https://www.mql5.com/en/articles/4102). EUR/USD en bougies de 30 minutes, du 1er janvier au 3 novembre 2017, dépôt de 100 : +152 % en cours reconstruits, +48 % en cours réels, réglages optimisés sur cette même période.

Règle codée : classique ajouté. Bougies de 30 minutes, bandes de Bollinger à 2 écarts-types calculées sur les bougies closes. Ligne principale, réglages optimisés de l'article : bandes de 11 bougies, de 1 h à 11 h à Moscou (22 h à 8 h UTC), tous les jours sauf le mardi ; vente quand le cours touche la bande haute, achat sur la bande basse, objectif à 12 pips, stop à 14 pips, tout est fermé à la fin de la fenêtre. Ce qui s'écarte : l'article déclenche au marché quand le cours acheteur dépasse la bande d'environ 0,1 pip, ici un ordre à cours limité sur la bande ; son retournement sur signal inverse n'est pas repris ; l'article donne ses heures en heure de Moscou, mais le robot lit l'heure du serveur du courtier, supposée ici égale à celle de Moscou (UTC+3 toute l'année). Second réglage, les conventions usuelles de ce genre de robot (de mémoire, sans source fiable) : bandes de 20 bougies, de minuit à 6 h GMT, objectif à la moyenne mobile, stop à 25 pips ; ces conventions parlent de bougies de 5 ou 15 minutes, jouées ici à 30 minutes. L'article juge l'EUR/USD le plus adapté ; GBP/USD et USD/JPY sont des extensions.

Relecture de la source : règle lue en ligne le 15 décembre 2026 ; dix mois de test, sur la période qui a servi à régler le robot.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de l'article : 11 bougies, 1 h à 11 h à Moscou, marchés de la source | 1437 | +0,001 % | 0,006 % | -0,005 % | -1,7 | -0,004 % | -0,9 | -2,6 % | -2,1 % | +0,5 | perd, mangée par les frais |
| réglages de l'article : 11 bougies, 1 h à 11 h à Moscou, tous les marchés | 6022 | -0,007 % | 0,008 % | -0,016 % | -9,6 | -0,011 % | -4,5 | -11,3 % | -6,9 % | -5,0 | perd même sans frais |
| conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne, marchés de la source | 834 | -0,002 % | 0,006 % | -0,007 % | -1,8 | -0,008 % | -1,7 | -2,1 % | -2,3 % | -0,4 | perd même sans frais |
| conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne, tous les marchés | 3119 | -0,007 % | 0,008 % | -0,015 % | -4,8 | -0,012 % | -3,2 | -5,6 % | -4,1 % | -2,5 | perd même sans frais |
| conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne, GBPUSD (un des trois meilleurs marchés à la sélection) | 863 | -0,003 % | 0,011 % | -0,016 % | -4,2 | -0,011 % | -2,5 | -4,7 % | -3,4 % | -1,1 | perd même sans frais |
| conventions usuelles : 20 bougies, minuit à 6 h GMT, objectif à la moyenne, USDJPY (un des trois meilleurs marchés à la sélection) | 1422 | -0,011 % | 0,007 % | -0,019 % | -4,3 | -0,016 % | -2,4 | -10,1 % | -6,6 % | -3,0 | perd même sans frais |
| réglages de l'article : 11 bougies, 1 h à 11 h à Moscou, GBPUSD (un des trois meilleurs marchés à la sélection) | 1673 | -0,003 % | 0,010 % | -0,014 % | -5,3 | -0,012 % | -3,1 | -8,0 % | -6,7 % | -1,4 | perd même sans frais |

### Oops de Larry Williams : l'écart d'ouverture qui échoue

Source : Larry Williams ; rejoué par Andrea Unger (Unger Academy, 4 juin 2025) et par Oxfordstrat (https://ungeracademy.com/?p=7737). Unger, contrat DAX, 2010 à mi-2025 : tout écart, environ 163 000 euros nets, pire baisse 45 000, 230 euros par trade ; écart d'au moins 15 points, 400 euros par trade ; l'achat nettement meilleur que la vente ; en perte en 2023, 2024 et 2025. Oxfordstrat (https://oxfordstrat.com/?p=4503), 42 contrats à terme, 1980-2011 : note D, la plus basse.

Règle codée : la séance ouvre sous le plus bas de la séance de la veille : achat stop à ce plus bas, valable la journée. Elle ouvre au-dessus du plus haut de la veille : vente stop à ce plus haut. Ligne principale (Unger) : sortie à la première ouverture de séance où le trade gagne, stop de 2 000 euros par contrat, soit 80 points de DAX : 80 points tels quels sur l'Allemagne 40 ; sur les autres marchés, la même part du cours pour un DAX à 12 000, son niveau moyen de 2010 à 2025, soit 0,67 % de la clôture de la veille (notre conversion). Le second réglage d'Unger, un écart d'au moins 15 points (0,125 % du cours), est codé (réglage gap) mais n'est pas une ligne mesurée : les cours fabriqués des tests n'ont aucun écart de cette taille. Oxfordstrat : sortie à la clôture du jour d'entrée, ou du cinquième jour (n = 1 et n = 5 de son « n-ième jour à la clôture », balayé de 1 à 40 ; compter le jour d'entrée comme le premier est notre lecture), stop à 6 ATR(20) de la veille. Cette règle n'a de sens que sur une vraie ouverture de bourse : elle n'est pas jouée sur les bougies de minuit à minuit. Elle n'est pas jouée non plus sur les bougies de séance, qui couvrent la même période : un plus bas du jour sous le stop y compterait comme un stop même s'il précède l'entrée. Bougies de 30 minutes : l'entrée est servie dans la demi-heure qui touche le niveau (pas dans la dernière de la séance), la position est ensuite suivie de séance en séance. Quand cette demi-heure passe aussi au-delà du stop, on ne sait pas lequel est venu d'abord et le pire est compté, un stop (26 trades sur 185 sur l'Allemagne 40, dont 9 sûrs : la bougie clôture au-delà du stop) ; ce pire cas noircit le résultat. Une exception : si la demi-heure a ouvert au-delà du stop (la séance ouvre plus de 80 points sous le plus bas de la veille, puis y remonte), le cours qui touche le stop précède l'entrée, et le trade n'est compté stoppé que si la bougie clôture au-delà (10 trades sur 185 échappent ainsi à un stop que le moteur aurait compté). Unger joue la séance du contrat, de 8 h à 22 h ; ici la séance au comptant. Les autres indices et les actions sont des extensions.

Relecture de la source : règles, stop, séance et chiffres des deux scénarios d'Unger confirmés, ainsi que la baisse depuis 2022 ; ses frais ne sont pas dits ; les statistiques d'Oxfordstrat sont dans des images.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Unger : première ouverture gagnante, stop de 80 points de DAX, marchés de la source | 185 | +0,008 % | 0,007 % | +0,009 % | +0,2 | -0,051 % | -0,6 | +0,6 % | -2,8 % | +0,3 | ne tient pas |
| Unger : première ouverture gagnante, stop de 80 points de DAX, tous les marchés | 2446 | +0,081 % | 0,053 % | -0,009 % | -0,2 | +0,078 % | +1,2 | -0,5 % | +4,1 % | +2,0 | ne tient pas |
| Unger : première ouverture gagnante, stop de 80 points de DAX, indices | 1478 | +0,051 % | 0,014 % | +0,009 % | +0,2 | +0,056 % | +1,0 | +0,6 % | +3,6 % | +1,8 | positive, sous la barre |
| Unger : première ouverture gagnante, stop de 80 points de DAX, actions | 968 | +0,126 % | 0,112 % | -0,036 % | -0,4 | +0,114 % | +0,9 | -1,5 % | +4,5 % | +1,5 | ne tient pas |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), marchés de la source | 188 | -0,023 % | 0,007 % | -0,072 % | -1,2 | +0,076 % | +0,9 | -4,8 % | +4,3 % | -0,5 | ne tient pas |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), tous les marchés | 2837 | +0,094 % | 0,082 % | +0,050 % | +0,7 | -0,070 % | -0,7 | +3,0 % | -4,3 % | +1,7 | ne tient pas |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), indices | 1541 | +0,026 % | 0,015 % | -0,008 % | -0,2 | +0,053 % | +1,2 | -0,5 % | +3,4 % | +0,9 | ne tient pas |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), actions | 1296 | +0,175 % | 0,163 % | +0,119 % | +0,8 | -0,213 % | -1,1 | +6,5 % | -12,0 % | +1,6 | ne tient pas |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), marchés de la source | 94 | -0,238 % | 0,007 % | -0,524 % | -1,7 | +0,259 % | +0,7 | -17,6 % | +7,5 % | -0,6 | ne tient pas |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), tous les marchés | 1461 | +0,078 % | 0,084 % | -0,003 % | -0,0 | -0,207 % | -0,5 | -0,1 % | -6,4 % | +0,8 | perd, mangée par les frais |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), indices | 762 | +0,060 % | 0,015 % | -0,079 % | -0,6 | +0,109 % | +0,7 | -2,5 % | +3,6 % | +0,7 | ne tient pas |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), actions | 699 | +0,097 % | 0,161 % | +0,078 % | +0,2 | -0,563 % | -0,7 | +2,4 % | -16,4 % | +0,7 | ne tient pas |
| Unger : première ouverture gagnante, stop de 80 points de DAX, FR40 (un des trois meilleurs marchés à la sélection) | 180 | +0,153 % | 0,012 % | +0,125 % | +1,7 | +0,124 % | +1,1 | +7,8 % | +7,3 % | +2,5 | positive, sous la barre |
| Oxfordstrat : clôture du jour d'entrée, stop à 6 ATR(20), PLTR (un des trois meilleurs marchés à la sélection) | 172 | +0,404 % | 0,217 % | +0,312 % | +1,3 | -0,158 % | -0,4 | +19,7 % | -7,8 % | +2,0 | ne tient pas |
| Oxfordstrat : clôture du cinquième jour, stop à 6 ATR(20), PLTR (un des trois meilleurs marchés à la sélection) | 88 | +1,833 % | 0,218 % | +1,716 % | +1,2 | +1,119 % | +0,7 | +54,1 % | +30,0 % | +1,7 | positive, sous la barre |

### Plage de l'or avant Londres

Source : Rene Balke (YouTube, 5 août 2025), rejoué par Trader's Second Brain ; Shanawaz Pinjori (blog MQL5, 13 octobre 2026, vendeur du robot « Gold London Range Breakout ») (https://traderssecondbrain.com/strategies/gold-time-range-breakout). Trader's Second Brain, règle de Balke, or, trois ans : 793 trades, 54 % de gagnants, facteur de profit 1,40, +128 %, pire baisse -13,5 %. Pinjori (https://www.mql5.com/en/blogs/post/777540), or, janvier 2023 à septembre 2026 : 715 trades, facteur de profit 1,38, pire baisse 17,3 % ; 1,61 sur 157 trades en 2026. Contre-exemple : la même idée sur le GBP/USD, 2016-2026, -60 %, facteur de profit 0,72 (Backtrex).

Règle codée : A (Balke) : plage = plus haut et plus bas de 3 h 05 à 6 h 05, heure du serveur ; ensuite achat stop au plus haut et vente stop au plus bas, stop à 1 % du prix d'entrée, pas d'objectif, tout est fermé à 18 h 55 ; journée sautée si la plage dépasse 1 % ; un achat et une vente au plus par jour, joués à part parce qu'ils peuvent être ouverts ensemble chez la source. Deux ajouts non confirmés (résumé automatique de la vidéo), chacun à part : seule la première cassure est jouée ; plage entre 0,15 et 0,85 % du cours. B (Pinjori) : plage de 3 h à 8 h ; à 8 h, achat stop au-dessus et vente stop au-dessous, le premier servi annule l'autre, un trade par jour ; stop de l'autre côté de la plage, plafonné à 0,6 % ; objectif à 2,5 fois le risque ; stop ramené au prix d'entrée une fois 1,5 fois le risque gagné (dès la bougie suivante) ; fermé à 21 h ; journée sautée si la plage fait moins de 0,30 % ou plus de 1,60 %. La « petite marge » de Pinjori n'est pas chiffrée : zéro, puis un écart achat-vente. Aucune source ne donne le fuseau du serveur : l'horloge habituelle des courtiers MetaTrader est supposée (New York plus 7 heures, soit UTC+2 l'hiver et UTC+3 l'été, deux heures de plus qu'à Londres), et les mêmes heures sont rejouées en UTC. Bougies de 30 minutes : 3 h 05, 6 h 05 et 18 h 55 deviennent 3 h, 6 h et 19 h ; à la minute (bougies de 5 minutes) les heures sont exactes. Une journée dont une bougie de la plage manque est sautée. Contrôle : l'or simplement acheté à la fin de la plage A et vendu à 18 h 55. Nos cours de 2024 à 2026 sont la période de test des sources et celle de la hausse de l'or : seuls les ventes, le contrôle et les autres marchés (argent, EUR/USD, GBP/USD, des extensions) apprennent quelque chose.

Relecture de la source : règles et chiffres confirmés pour les deux versions ; ni fuseau du serveur, ni écart achat-vente, ni dates de test chez Trader's Second Brain ; « compte réel vérifié » n'est qu'un titre de vidéo.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, marchés de la source | 904 | +0,069 % | 0,012 % | +0,030 % | +1,4 | +0,148 % | +2,1 | +10,6 % | +32,5 % | +2,7 | positive, sous la barre |
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, tous les marchés | 3908 | +0,016 % | 0,018 % | -0,010 % | -0,9 | +0,020 % | +1,2 | -3,7 % | +5,4 % | +1,3 | ne tient pas |
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, matières premières | 1431 | +0,041 % | 0,036 % | -0,016 % | -0,6 | +0,119 % | +1,7 | -4,8 % | +14,2 % | +1,4 | ne tient pas |
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, devises | 2477 | +0,001 % | 0,008 % | -0,006 % | -1,0 | -0,008 % | -1,1 | -2,6 % | -3,4 % | +0,1 | perd, mangée par les frais |
| A, horloge UTC, marchés de la source | 1120 | +0,022 % | 0,012 % | +0,013 % | +0,6 | +0,003 % | +0,1 | +5,1 % | +1,1 % | +0,9 | positive, sous la barre |
| A, horloge UTC, tous les marchés | 4485 | +0,006 % | 0,021 % | -0,015 % | -1,3 | -0,017 % | -0,9 | -5,9 % | -5,7 % | +0,3 | perd, mangée par les frais |
| A, horloge UTC, matières premières | 1911 | +0,005 % | 0,039 % | -0,032 % | -1,4 | -0,039 % | -0,7 | -12,0 % | -8,6 % | -0,1 | perd, mangée par les frais |
| A, horloge UTC, devises | 2574 | +0,006 % | 0,008 % | +0,000 % | +0,0 | -0,007 % | -1,0 | +0,1 % | -2,9 % | +1,2 | ne tient pas |
| A, première cassure seulement (non confirmé), marchés de la source | 625 | +0,121 % | 0,012 % | +0,075 % | +2,2 | +0,219 % | +2,4 | +17,9 % | +34,8 % | +3,3 | positive, sous la barre |
| A, première cassure seulement (non confirmé), tous les marchés | 2484 | +0,031 % | 0,018 % | +0,005 % | +0,3 | +0,037 % | +1,4 | +1,0 % | +6,4 % | +1,7 | positive, sous la barre |
| A, première cassure seulement (non confirmé), matières premières | 960 | +0,077 % | 0,035 % | +0,016 % | +0,4 | +0,176 % | +1,9 | +3,1 % | +14,8 % | +2,0 | positive, sous la barre |
| A, première cassure seulement (non confirmé), devises | 1524 | +0,003 % | 0,008 % | -0,004 % | -0,3 | -0,008 % | -0,5 | -1,0 % | -2,1 % | +0,0 | perd, mangée par les frais |
| A, plage entre 0,15 et 0,85 % (non confirmé), marchés de la source | 807 | +0,058 % | 0,012 % | +0,024 % | +1,1 | +0,127 % | +1,8 | +7,7 % | +23,0 % | +2,3 | positive, sous la barre |
| A, plage entre 0,15 et 0,85 % (non confirmé), tous les marchés | 2113 | +0,016 % | 0,023 % | -0,017 % | -1,1 | +0,030 % | +1,0 | -3,6 % | +3,6 % | +0,8 | ne tient pas |
| A, plage entre 0,15 et 0,85 % (non confirmé), matières premières | 1237 | +0,033 % | 0,034 % | -0,020 % | -0,8 | +0,105 % | +1,5 | -5,2 % | +10,0 % | +1,1 | ne tient pas |
| A, plage entre 0,15 et 0,85 % (non confirmé), devises | 876 | -0,007 % | 0,008 % | -0,013 % | -1,0 | -0,019 % | -1,2 | -1,9 % | -2,8 % | -0,9 | perd même sans frais |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, marchés de la source | 624 | +0,079 % | 0,012 % | +0,048 % | +1,6 | +0,106 % | +1,9 | +10,2 % | +23,1 % | +2,6 | positive, sous la barre |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, tous les marchés | 1236 | +0,043 % | 0,038 % | -0,010 % | -0,4 | +0,052 % | +1,1 | -1,2 % | +4,0 % | +1,4 | ne tient pas |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, matières premières | 1101 | +0,051 % | 0,042 % | -0,008 % | -0,3 | +0,064 % | +1,2 | -1,7 % | +9,0 % | +1,6 | ne tient pas |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, devises | 135 | -0,026 % | 0,008 % | -0,027 % | -0,5 | -0,058 % | -0,9 | -0,7 % | -0,9 % | -0,7 | perd même sans frais |
| B, horloge UTC, marchés de la source | 660 | +0,015 % | 0,012 % | +0,026 % | +0,9 | -0,043 % | -0,9 | +5,6 % | -10,2 % | +0,2 | ne tient pas |
| B, horloge UTC, tous les marchés | 1493 | -0,012 % | 0,037 % | -0,045 % | -2,1 | -0,062 % | -1,5 | -6,3 % | -6,2 % | -1,1 | perd même sans frais |
| B, horloge UTC, matières premières | 1194 | -0,010 % | 0,042 % | -0,045 % | -1,8 | -0,070 % | -1,4 | -10,0 % | -11,8 % | -0,8 | perd même sans frais |
| B, horloge UTC, devises | 299 | -0,022 % | 0,016 % | -0,043 % | -1,6 | -0,018 % | -0,4 | -2,6 % | -0,6 % | -1,1 | perd même sans frais |
| B, marge d'un écart achat-vente, marchés de la source | 623 | +0,085 % | 0,012 % | +0,056 % | +1,8 | +0,110 % | +2,0 | +11,7 % | +24,0 % | +2,8 | positive, sous la barre |
| B, marge d'un écart achat-vente, tous les marchés | 1233 | +0,041 % | 0,038 % | -0,016 % | -0,6 | +0,065 % | +1,3 | -1,9 % | +5,0 % | +1,3 | ne tient pas |
| B, marge d'un écart achat-vente, matières premières | 1098 | +0,051 % | 0,041 % | -0,013 % | -0,5 | +0,079 % | +1,5 | -2,6 % | +11,1 % | +1,6 | ne tient pas |
| B, marge d'un écart achat-vente, devises | 135 | -0,037 % | 0,009 % | -0,041 % | -0,8 | -0,065 % | -1,0 | -1,1 % | -1,0 % | -1,0 | perd même sans frais |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, marchés de la source | 761 | +0,013 % | 0,012 % | +0,040 % | +1,1 | -0,081 % | -0,9 | +10,4 % | -20,9 % | -0,5 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, tous les marchés | 3050 | +0,012 % | 0,027 % | +0,016 % | +0,6 | -0,083 % | -1,2 | +4,3 % | -21,6 % | -0,4 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, matières premières | 1522 | +0,025 % | 0,047 % | +0,035 % | +0,7 | -0,145 % | -1,1 | +9,2 % | -37,6 % | -0,3 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, devises | 1528 | -0,001 % | 0,008 % | -0,003 % | -0,2 | -0,022 % | -1,2 | -0,7 % | -5,6 % | -0,4 | perd même sans frais |
| A, horloge UTC, GBPUSD (un des trois meilleurs marchés à la sélection) | 1280 | +0,010 % | 0,010 % | +0,005 % | +0,6 | -0,013 % | -1,6 | +2,0 % | -5,5 % | +1,7 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, SILVER (un des trois meilleurs marchés à la sélection) | 761 | +0,036 % | 0,082 % | +0,031 % | +0,4 | -0,209 % | -1,2 | +7,9 % | -54,3 % | -0,2 | ne tient pas |
| A, première cassure seulement (non confirmé), GBPUSD (un des trois meilleurs marchés à la sélection) | 763 | +0,005 % | 0,010 % | -0,001 % | -0,0 | -0,015 % | -0,7 | -0,2 % | -3,9 % | +0,3 | perd, mangée par les frais |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, marchés de la source | 563 | +0,085 % | 0,010 % | +0,052 % | +1,4 | +0,137 % | +2,0 | +15,9 % | +31,9 % | +2,3 | positive, sous la barre |
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, tous les marchés | 2517 | +0,024 % | 0,016 % | +0,003 % | +0,2 | +0,020 % | +1,1 | +1,1 % | +5,5 % | +1,8 | positive, sous la barre |
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, matières premières | 851 | +0,071 % | 0,031 % | +0,024 % | +0,7 | +0,100 % | +1,5 | +6,0 % | +13,3 % | +2,1 | positive, sous la barre |
| A (Balke) : plage de 3 h 05 à 6 h 05, heure du serveur, devises | 1666 | -0,000 % | 0,008 % | -0,009 % | -1,2 | -0,006 % | -0,7 | -3,8 % | -2,4 % | -0,2 | perd même sans frais |
| A, horloge UTC, marchés de la source | 726 | +0,023 % | 0,010 % | -0,002 % | -0,1 | +0,044 % | +0,8 | -0,6 % | +15,5 % | +0,6 | ne tient pas |
| A, horloge UTC, tous les marchés | 2906 | +0,022 % | 0,018 % | -0,002 % | -0,2 | +0,016 % | +0,7 | -0,8 % | +5,4 % | +1,5 | ne tient pas |
| A, horloge UTC, matières premières | 1174 | +0,048 % | 0,034 % | +0,003 % | +0,1 | +0,041 % | +0,6 | +1,0 % | +9,9 % | +1,4 | positive, sous la barre |
| A, horloge UTC, devises | 1732 | +0,004 % | 0,008 % | -0,006 % | -0,8 | +0,002 % | +0,3 | -2,7 % | +0,9 % | +0,6 | ne tient pas |
| A, première cassure seulement (non confirmé), marchés de la source | 395 | +0,136 % | 0,010 % | +0,097 % | +1,8 | +0,200 % | +2,2 | +20,5 % | +34,0 % | +2,6 | positive, sous la barre |
| A, première cassure seulement (non confirmé), tous les marchés | 1611 | +0,029 % | 0,016 % | +0,009 % | +0,4 | +0,024 % | +0,8 | +1,8 % | +4,3 % | +1,2 | positive, sous la barre |
| A, première cassure seulement (non confirmé), matières premières | 578 | +0,081 % | 0,030 % | +0,031 % | +0,6 | +0,123 % | +1,3 | +5,3 % | +11,5 % | +1,5 | positive, sous la barre |
| A, première cassure seulement (non confirmé), devises | 1033 | -0,000 % | 0,008 % | -0,007 % | -0,4 | -0,011 % | -0,5 | -1,7 % | -2,9 % | -0,2 | perd même sans frais |
| A, plage entre 0,15 et 0,85 % (non confirmé), marchés de la source | 491 | +0,059 % | 0,010 % | +0,031 % | +0,9 | +0,098 % | +1,4 | +8,5 % | +19,0 % | +1,6 | positive, sous la barre |
| A, plage entre 0,15 et 0,85 % (non confirmé), tous les marchés | 1432 | +0,032 % | 0,019 % | +0,010 % | +0,6 | +0,026 % | +0,7 | +2,2 % | +2,8 % | +1,7 | positive, sous la barre |
| A, plage entre 0,15 et 0,85 % (non confirmé), matières premières | 727 | +0,070 % | 0,030 % | +0,029 % | +0,9 | +0,086 % | +1,2 | +6,3 % | +9,0 % | +2,0 | positive, sous la barre |
| A, plage entre 0,15 et 0,85 % (non confirmé), devises | 705 | -0,006 % | 0,008 % | -0,009 % | -0,7 | -0,033 % | -2,1 | -1,9 % | -3,5 % | -0,7 | perd même sans frais |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, marchés de la source | 438 | +0,096 % | 0,010 % | +0,030 % | +0,8 | +0,188 % | +3,0 | +6,5 % | +43,6 % | +2,4 | positive, sous la barre |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, tous les marchés | 823 | +0,062 % | 0,032 % | -0,004 % | -0,1 | +0,126 % | +2,2 | -0,5 % | +10,3 % | +1,8 | ne tient pas |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, matières premières | 706 | +0,078 % | 0,036 % | +0,003 % | +0,1 | +0,135 % | +2,3 | +0,6 % | +21,1 % | +2,0 | positive, sous la barre |
| B (Pinjori) : plage de 3 h à 8 h, heure du serveur, devises | 117 | -0,035 % | 0,008 % | -0,041 % | -0,8 | -0,075 % | -0,6 | -1,7 % | -0,5 % | -0,9 | perd même sans frais |
| B, horloge UTC, marchés de la source | 456 | +0,026 % | 0,010 % | -0,012 % | -0,3 | +0,063 % | +1,1 | -2,6 % | +16,0 % | +0,5 | ne tient pas |
| B, horloge UTC, tous les marchés | 1008 | +0,010 % | 0,033 % | -0,048 % | -1,9 | +0,042 % | +0,8 | -6,6 % | +4,4 % | +0,0 | ne tient pas |
| B, horloge UTC, matières premières | 777 | +0,016 % | 0,038 % | -0,055 % | -1,6 | +0,048 % | +0,8 | -10,7 % | +9,1 % | +0,2 | ne tient pas |
| B, horloge UTC, devises | 231 | -0,014 % | 0,016 % | -0,032 % | -1,0 | -0,013 % | -0,3 | -2,4 % | -0,3 % | -0,6 | perd même sans frais |
| B, marge d'un écart achat-vente, marchés de la source | 437 | +0,101 % | 0,010 % | +0,038 % | +0,9 | +0,187 % | +2,9 | +8,1 % | +43,3 % | +2,5 | positive, sous la barre |
| B, marge d'un écart achat-vente, tous les marchés | 820 | +0,070 % | 0,031 % | -0,004 % | -0,1 | +0,156 % | +2,6 | -0,4 % | +12,7 % | +2,0 | ne tient pas |
| B, marge d'un écart achat-vente, matières premières | 703 | +0,090 % | 0,035 % | +0,007 % | +0,2 | +0,166 % | +2,6 | +1,4 % | +26,1 % | +2,4 | positive, sous la barre |
| B, marge d'un écart achat-vente, devises | 117 | -0,048 % | 0,008 % | -0,054 % | -1,2 | -0,083 % | -0,7 | -2,2 % | -0,6 % | -1,2 | perd même sans frais |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, marchés de la source | 516 | +0,013 % | 0,010 % | +0,033 % | +0,5 | -0,055 % | -0,6 | +8,4 % | -14,4 % | -0,1 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, tous les marchés | 2068 | +0,013 % | 0,027 % | +0,022 % | +0,5 | -0,084 % | -1,2 | +5,8 % | -21,9 % | -0,1 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, matières premières | 1032 | +0,022 % | 0,045 % | +0,034 % | +0,4 | -0,135 % | -1,1 | +8,8 % | -35,4 % | -0,0 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, devises | 1036 | +0,004 % | 0,008 % | +0,011 % | +0,6 | -0,032 % | -1,5 | +2,8 % | -8,3 % | -0,2 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, EURUSD (un des trois meilleurs marchés à la sélection) | 518 | +0,003 % | 0,006 % | +0,018 % | +0,9 | -0,044 % | -2,1 | +4,7 % | -11,6 % | -0,3 | ne tient pas |
| A, plage entre 0,15 et 0,85 % (non confirmé), SILVER (un des trois meilleurs marchés à la sélection) | 236 | +0,093 % | 0,072 % | +0,024 % | +0,4 | -0,062 % | -0,1 | +4,1 % | -1,0 % | +1,5 | ne tient pas |
| contrôle : acheté à la fin de la plage A, vendu à 18 h 55, SILVER (un des trois meilleurs marchés à la sélection) | 516 | +0,032 % | 0,081 % | +0,036 % | +0,3 | -0,216 % | -1,2 | +9,2 % | -56,5 % | -0,0 | ne tient pas |

### Faux franchissement du plus haut ou du plus bas de la veille (pétrole)

Source : Andrea Unger (Unger Academy, article repris par Benzinga le 5 mai 2025) (https://benzinga.com/z/45202553). Contrat pétrole, bougies de 30 minutes, 2010-2024, frais non précisés : règle de base 2 989 trades, 33 dollars par trade (environ 0,05 % du contrat, la taille de notre écart achat-vente) ; 64 avec le filtre de volume ; 78 avec stop à 1 400 dollars et objectif à 1 800 ; 98 avec un filtre de figure au coefficient non publié.

Règle codée : bougies de 30 minutes, journée de 18 h à 17 h (New York). Une bougie passe au-dessus du plus haut de la veille et la bougie suivante clôture dessous : vente à cette clôture. Miroir à l'achat sous le plus bas de la veille. Stop à 1,50 dollar le baril (1 500 dollars par contrat de 1 000 barils), tout est fermé à la fin de la journée (17 h), aucune entrée dans la dernière bougie. Second réglage, optimisé par la source : stop à 1,40 dollar, objectif à 1,80. La source ne dit pas si l'entrée se fait à la clôture de la bougie ou à l'ouverture suivante (c'est le même cours à l'écart près), ni si « repasse dessous » est une clôture : c'est notre lecture. Le filtre de volume (volume de la bougie de cassure sous sa moyenne de 15 bougies) n'est pas codé : nos bougies de pétrole n'ont pas de volume. Le filtre de figure n'est pas publié en entier.

Relecture de la source : règles du pétrole et tous les chiffres confirmés ; résultats du promoteur, optimisés sur les mêmes données.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle de base, stop à 1,50 dollar, marchés de la source | 593 | +0,009 % | 0,050 % | -0,046 % | -0,6 | -0,042 % | -0,3 | -9,0 % | -9,0 % | +0,0 | perd, mangée par les frais |
| stop à 1,40 dollar et objectif à 1,80 (optimisés par la source), marchés de la source | 638 | -0,024 % | 0,050 % | -0,055 % | -0,8 | -0,116 % | -1,2 | -11,2 % | -28,4 % | -0,5 | perd même sans frais |

### Faux franchissement du plus haut ou du plus bas de la veille (or, Allemagne 40)

Source : Andrea Unger (Unger Academy, stratégies à contre-tendance sur l'or et le DAX) (https://ungeracademy.com/blog/intraday-strategies-on-gold-that-trade-against-the-trend-or-or-rules-performance). Or, bougies de 15 minutes : environ 135 dollars par trade, hors échantillon depuis 2018, sans tableau ; les frais ne sont pas précisés pour cette règle. DAX : « marche plutôt bien », sans chiffre.

Règle codée : une bougie clôture au-dessus du plus haut de la veille, puis la première bougie qui clôture dessous : vente à cette clôture. Miroir à l'achat sous le plus bas de la veille. Tout est fermé à la fin de la journée, aucune entrée dans la dernière bougie. La source ne publie ni stop, ni objectif, ni fenêtre horaire : sans stop ni objectif, toute la séance (notre choix, pour ne rien inventer). Or : journée de 18 h à 17 h, New York (la source ne dit pas où elle coupe la journée). Allemagne 40 : séance au comptant de 9 h à 17 h 30, veille et jour ; la source joue le contrat, coté plus longtemps. Bougies de 15 minutes sur les cours à la minute (celles de la source), de 30 minutes sinon. Le résultat par heure d'entrée, demandé par la relecture, n'est pas dans ce tableau.

Relecture de la source : la page, transcription d'une vidéo, décrit l'entrée en termes généraux (cassure du plus haut de la veille puis retour dessous) : « clôture au-dessus puis clôture dessous » est la lecture de la relecture ; stop, objectif et fenêtre non publiés, aucun tableau : des affirmations non vérifiées.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| clôture au-dessus puis clôture dessous, sans stop, marchés de la source | 735 | -0,012 % | 0,011 % | -0,044 % | -1,4 | +0,016 % | +0,2 | -5,5 % | +2,0 % | -0,2 | ne tient pas |
| clôture au-dessus puis clôture dessous, sans stop, matières premières | 417 | -0,011 % | 0,014 % | -0,040 % | -0,8 | -0,007 % | -0,1 | -5,7 % | -1,0 % | +0,1 | perd même sans frais |
| clôture au-dessus puis clôture dessous, sans stop, indices | 318 | -0,012 % | 0,007 % | -0,049 % | -1,4 | +0,046 % | +0,7 | -5,3 % | +4,9 % | -0,6 | ne tient pas |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| clôture au-dessus puis clôture dessous, sans stop, marchés de la source | 586 | -0,011 % | 0,009 % | -0,081 % | -1,9 | +0,092 % | +1,2 | -11,8 % | +13,6 % | -0,1 | ne tient pas |
| clôture au-dessus puis clôture dessous, sans stop, matières premières | 319 | -0,007 % | 0,012 % | -0,099 % | -1,4 | +0,114 % | +1,0 | -15,2 % | +19,4 % | +0,1 | ne tient pas |
| clôture au-dessus puis clôture dessous, sans stop, indices | 267 | -0,016 % | 0,007 % | -0,061 % | -1,4 | +0,061 % | +1,0 | -8,4 % | +7,7 % | -0,6 | ne tient pas |

### 80-20 de Linda Raschke

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995) (https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf). Le livre ne donne aucune statistique.

Règle codée : la veille a ouvert dans les 20 % du haut de son amplitude et clôturé dans les 20 % du bas. Aujourd'hui, une fois le cours passé d'au moins 5 ticks sous le plus bas de la veille (le livre dit 5 à 15, à titre indicatif), achat stop au plus bas de la veille ; stop « près du plus bas du jour », dit le livre : un tick sous le plus bas du jour connu à ce moment, comme pour Turtle Soup (notre chiffrage) ; sortie à la clôture du jour, aucune entrée dans la dernière bougie. L'ordre est consommé à sa première touche, même si le trade est refusé parce que le stop est à moins de trois écarts achat-vente. Miroir à la vente. Un tick est compté 0,01 % du cours (0,05 point du contrat S&P 500 de 1995, vers 500 points : notre conversion). Le stop remonté à la main pour protéger le gain n'est pas codé. Le livre parle de la séance de jour : c'est le cas pour les indices ; l'or et le pétrole sont joués sur la journée de 18 h à 17 h (New York). Deux limites des bougies de 30 minutes, qui noircissent le résultat : l'ordre n'existe qu'à partir de la bougie qui suit le passage sous le plus bas, si bien qu'un retour dans la même demi-heure est servi plus tard et plus haut, à l'ouverture de la suivante (26 % des entrées sur nos cours) ; et quand la demi-heure d'entrée marque aussi un nouveau plus bas, on ne sait pas lequel est venu d'abord et le moteur compte un stop (32 % des trades). Des bougies plus fines trancheraient.

Relecture de la source : règles conformes au livre.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages du livre, 5 ticks, marchés de la source | 794 | -0,051 % | 0,017 % | -0,079 % | -3,3 | -0,047 % | -0,9 | -2,1 % | -1,3 % | -2,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| réglages du livre, 5 ticks, matières premières | 210 | -0,015 % | 0,028 % | -0,095 % | -1,5 | +0,063 % | +0,4 | -3,4 % | +2,3 % | -0,1 | ne tient pas |
| réglages du livre, 5 ticks, indices | 584 | -0,064 % | 0,013 % | -0,073 % | -2,9 | -0,085 % | -2,4 | -1,8 % | -2,3 % | -3,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| réglages du livre, 5 ticks, US30 (un des trois meilleurs marchés à la sélection) | 63 | -0,022 % | 0,005 % | +0,011 % | +0,2 | -0,097 % | -1,1 | +0,2 % | -2,3 % | -0,4 | ne tient pas |
| réglages du livre, 5 ticks, US500 (un des trois meilleurs marchés à la sélection) | 80 | -0,050 % | 0,008 % | -0,024 % | -0,5 | -0,142 % | -3,3 | -0,7 % | -3,5 % | -1,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| réglages du livre, 5 ticks, UK100 (un des trois meilleurs marchés à la sélection) | 74 | -0,061 % | 0,014 % | -0,092 % | -0,7 | -0,057 % | -1,4 | -1,8 % | -2,1 % | -0,9 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |

### Cassure de volatilité de Larry Williams

Source : Larry Williams (Long-Term Secrets to Short-Term Trading, chapitre 4) ; script TradingView de Jayadev Rana ; article de Michael Wang (https://www.tradingview.com/script/ZHInQrDP-Larry-Williams-Volatility-Breakout-Jayadev-Rana/). Aucun résultat chiffré lisible dans les sources.

Règle codée : niveau haut = ouverture du jour + k fois l'amplitude de la veille (plus haut moins plus bas), niveau bas = ouverture - k fois cette amplitude ; achat stop en haut, vente stop en bas, un signal par jour. Ligne principale (script de Rana) : k = 0,5, sortie à la première ouverture de journée où le trade gagne (une option du script), stop au niveau opposé (le script place son stop à un multiple de l'amplitude sous l'entrée, multiple illisible sur sa page : le niveau opposé, soit 1 fois l'amplitude, est la lecture de la relecture). Wang (https://www.tradingview.com/chart/TSLA/vlvAMwqN-Volatility-Breakout-Trading-Explained/) : achat seul au-dessus de la clôture de la veille + 0,6 fois l'amplitude, vente à l'ouverture du lendemain, sans stop. Filtre du script, facultatif : seulement après une barre « étroite ou intérieure », lue ici NR7 ou jour intérieur (la page ne nomme pas le NR7). Le chapitre de Williams n'a pas été lu. Ouverture du jour : celle de la bourse sur les bougies de séance et de 30 minutes ; minuit UTC sur les bougies du courtier depuis 2019 environ (avant, la bourse : voir « Comment lire »), ce qui n'est pas l'ouverture de la bourse (mesure grossière sur 12 ans) ; 18 h à New York (17 h pour l'euro) pour l'or, le pétrole et l'EUR/USD, notre choix, la source n'en dit rien. Quand les deux niveaux sont touchés le même jour, c'est une perte quel que soit l'ordre (le stop est le niveau opposé) : les bougies du jour suffisent.

Relecture de la source : réglages conformes à chaque page ; aucune source ne montre de résultat lisible ; k et le prix de référence changent d'une source à l'autre.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source | 12334 | +0,038 % | 0,020 % | +0,022 % | +0,9 | -0,062 % | -1,8 | +2,8 % | -8,0 % | +2,0 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), tous les marchés | 16677 | +0,036 % | 0,020 % | +0,003 % | +0,1 | -0,029 % | -1,0 | +0,4 % | -3,7 % | +2,1 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), matières premières | 2890 | +0,050 % | 0,029 % | -0,054 % | -1,1 | +0,091 % | +1,2 | -6,4 % | +11,3 % | +1,1 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), devises | 1453 | -0,003 % | 0,006 % | -0,047 % | -2,8 | +0,007 % | +0,3 | -5,7 % | +0,9 % | -0,5 | ne tient pas |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), marchés de la source | 9226 | +0,037 % | 0,020 % | -0,009 % | -0,4 | -0,023 % | -0,8 | -0,9 % | -2,2 % | +0,8 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), tous les marchés | 12530 | +0,036 % | 0,020 % | -0,015 % | -0,7 | -0,004 % | -0,1 | -1,4 % | -0,3 % | +1,0 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), matières premières | 2205 | +0,060 % | 0,029 % | -0,024 % | -0,6 | +0,079 % | +1,1 | -2,2 % | +7,4 % | +0,8 | ne tient pas |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), devises | 1099 | -0,016 % | 0,006 % | -0,044 % | -2,9 | -0,010 % | -0,5 | -4,0 % | -0,9 % | -1,1 | perd même sans frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source | 4712 | +0,007 % | 0,020 % | +0,002 % | +0,1 | -0,100 % | -2,4 | +0,1 % | -4,7 % | +0,3 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés | 6493 | +0,025 % | 0,020 % | +0,007 % | +0,3 | -0,055 % | -1,5 | +0,3 % | -2,6 % | +1,2 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières | 1177 | +0,115 % | 0,028 % | +0,056 % | +0,9 | +0,094 % | +1,1 | +2,7 % | +4,6 % | +2,2 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, devises | 604 | -0,015 % | 0,006 % | -0,049 % | -2,1 | -0,006 % | -0,2 | -2,4 % | -0,3 % | -0,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), US100 (un des trois meilleurs marchés à la sélection) | 1601 | +0,086 % | 0,006 % | +0,079 % | +1,8 | +0,013 % | +0,2 | +10,6 % | +1,7 % | +2,5 | positive, sous la barre |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), GOLD (un des trois meilleurs marchés à la sélection) | 1120 | +0,112 % | 0,011 % | +0,045 % | +1,6 | +0,149 % | +3,2 | +4,2 % | +14,2 % | +3,5 | positive, sous la barre |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), US500 (un des trois meilleurs marchés à la sélection) | 1577 | +0,071 % | 0,008 % | +0,067 % | +1,6 | -0,016 % | -0,3 | +8,9 % | -2,1 % | +2,3 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source | 10898 | +0,032 % | 0,046 % | -0,047 % | -2,3 | -0,017 % | -0,6 | -6,2 % | -2,2 % | +2,0 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), marchés de la source | 8345 | +0,045 % | 0,046 % | -0,039 % | -1,7 | -0,016 % | -0,6 | -4,0 % | -1,5 % | +1,2 | perd, mangée par les frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source | 3978 | +0,058 % | 0,046 % | +0,006 % | +0,2 | -0,029 % | -0,9 | +0,3 % | -1,4 % | +3,2 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, J225 (un des trois meilleurs marchés à la sélection) | 606 | +0,099 % | 0,016 % | +0,109 % | +2,0 | -0,028 % | -0,3 | +5,6 % | -1,4 % | +2,2 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, AU200 (un des trois meilleurs marchés à la sélection) | 580 | +0,115 % | 0,045 % | +0,079 % | +1,7 | -0,010 % | -0,2 | +3,9 % | -0,5 % | +3,3 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), AU200 (un des trois meilleurs marchés à la sélection) | 1570 | +0,082 % | 0,045 % | +0,027 % | +0,8 | -0,025 % | -0,6 | +3,7 % | -3,1 % | +3,1 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source | 3115 | +0,022 % | 0,015 % | -0,018 % | -0,4 | -0,004 % | -0,1 | -2,4 % | -0,6 % | +0,7 | perd, mangée par les frais |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), tous les marchés | 4204 | +0,041 % | 0,021 % | -0,013 % | -0,4 | +0,025 % | +0,4 | -1,7 % | +3,2 % | +1,2 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), matières premières | 736 | +0,119 % | 0,037 % | +0,006 % | +0,1 | +0,173 % | +0,7 | +0,8 % | +20,7 % | +1,0 | positive, sous la barre |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), devises | 353 | +0,042 % | 0,037 % | -0,008 % | -0,3 | -0,016 % | -0,4 | -0,9 % | -1,9 % | +1,5 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), marchés de la source | 2683 | +0,017 % | 0,015 % | -0,015 % | -0,4 | -0,057 % | -0,9 | -1,7 % | -6,6 % | -1,0 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), tous les marchés | 3499 | +0,036 % | 0,020 % | -0,011 % | -0,4 | -0,013 % | -0,2 | -1,2 % | -1,4 % | -0,4 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), matières premières | 550 | +0,143 % | 0,035 % | +0,018 % | +0,2 | +0,250 % | +1,0 | +1,8 % | +21,8 % | +1,0 | positive, sous la barre |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), devises | 266 | -0,001 % | 0,037 % | -0,029 % | -1,2 | -0,079 % | -2,2 | -2,8 % | -6,6 % | -0,0 | perd même sans frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source | 1084 | -0,037 % | 0,015 % | -0,067 % | -1,5 | -0,078 % | -1,2 | -3,2 % | -3,4 % | -1,0 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés | 1524 | +0,014 % | 0,021 % | -0,025 % | -0,6 | -0,024 % | -0,3 | -1,2 % | -1,1 % | +0,3 | perd, mangée par les frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières | 291 | +0,183 % | 0,036 % | +0,116 % | +1,1 | +0,154 % | +0,5 | +5,7 % | +7,8 % | +1,3 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, devises | 149 | +0,053 % | 0,037 % | +0,016 % | +0,3 | -0,013 % | -0,3 | +0,8 % | -0,7 % | +1,3 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, GOLD (un des trois meilleurs marchés à la sélection) | 146 | +0,228 % | 0,016 % | +0,235 % | +2,0 | +0,101 % | +0,4 | +11,7 % | +4,9 % | +2,0 | positive, sous la barre |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), GOLD (un des trois meilleurs marchés à la sélection) | 287 | +0,142 % | 0,016 % | +0,085 % | +1,4 | +0,161 % | +1,2 | +8,9 % | +13,0 % | +1,5 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, DE40 (un des trois meilleurs marchés à la sélection) | 139 | +0,049 % | 0,008 % | +0,157 % | +1,4 | -0,239 % | -1,9 | +7,2 % | -12,0 % | +0,5 | ne tient pas |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), marchés de la source | 3360 | +0,022 % | 0,014 % | -0,014 % | -0,3 | -0,009 % | -0,2 | -2,0 % | -1,3 % | +0,7 | perd, mangée par les frais |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), tous les marchés | 4473 | +0,038 % | 0,017 % | -0,006 % | -0,2 | +0,014 % | +0,2 | -0,9 % | +1,9 % | +1,1 | ne tient pas |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), matières premières | 758 | +0,105 % | 0,032 % | +0,014 % | +0,2 | +0,127 % | +0,5 | +1,9 % | +15,5 % | +0,9 | positive, sous la barre |
| k = 0,5, première ouverture gagnante, stop au niveau opposé (Rana), devises | 355 | +0,046 % | 0,016 % | +0,019 % | +0,7 | +0,001 % | +0,0 | +2,4 % | +0,1 % | +1,6 | positive, sous la barre |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), marchés de la source | 2683 | +0,017 % | 0,014 % | -0,013 % | -0,4 | -0,056 % | -0,9 | -1,5 % | -6,4 % | -1,0 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), tous les marchés | 3499 | +0,036 % | 0,017 % | -0,008 % | -0,2 | -0,011 % | -0,2 | -0,8 % | -1,2 % | -0,3 | perd, mangée par les frais |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), matières premières | 550 | +0,143 % | 0,030 % | +0,023 % | +0,3 | +0,253 % | +1,1 | +2,2 % | +22,1 % | +1,1 | positive, sous la barre |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), devises | 266 | -0,002 % | 0,021 % | -0,012 % | -0,5 | -0,064 % | -1,8 | -1,2 % | -5,4 % | -0,0 | perd même sans frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, marchés de la source | 1100 | -0,032 % | 0,013 % | -0,059 % | -1,3 | -0,074 % | -1,1 | -2,8 % | -3,3 % | -0,8 | perd même sans frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, tous les marchés | 1544 | +0,024 % | 0,017 % | -0,005 % | -0,1 | -0,020 % | -0,3 | -0,2 % | -1,0 % | +0,5 | perd, mangée par les frais |
| k = 0,5, seulement après un NR7 ou un jour intérieur, matières premières | 294 | +0,222 % | 0,031 % | +0,180 % | +1,5 | +0,157 % | +0,6 | +9,0 % | +7,9 % | +1,5 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, devises | 150 | +0,052 % | 0,015 % | +0,041 % | +0,9 | -0,002 % | -0,0 | +2,0 % | -0,1 % | +1,3 | ne tient pas |
| k = 0,5, seulement après un NR7 ou un jour intérieur, GOLD (un des trois meilleurs marchés à la sélection) | 148 | +0,226 % | 0,013 % | +0,236 % | +2,1 | +0,102 % | +0,4 | +12,1 % | +5,0 % | +2,0 | positive, sous la barre |
| k = 0,6 depuis la clôture de la veille, achat seul, vendu à l'ouverture suivante (Wang), GOLD (un des trois meilleurs marchés à la sélection) | 287 | +0,142 % | 0,013 % | +0,088 % | +1,5 | +0,163 % | +1,3 | +9,3 % | +13,2 % | +1,7 | positive, sous la barre |
| k = 0,5, seulement après un NR7 ou un jour intérieur, DE40 (un des trois meilleurs marchés à la sélection) | 140 | +0,044 % | 0,008 % | +0,156 % | +1,4 | -0,263 % | -2,1 | +7,3 % | -13,0 % | +0,5 | ne tient pas |

### Cassure de volatilité, version WH SelfInvest dans la séance

Source : WH SelfInvest (stratégie gratuite « Volatility Break-out Larry Williams ») (https://www.whselfinvest.de/en-de/trading-platform/free-trading-strategies/tradingsystem/56-volatility-break-out-larry-williams-free). Tests « sur plusieurs années » sur DAX, Dow, Nasdaq, S&P 500, CAC 40 et Bund : « aucun n'est négatif », chiffres dans des images seulement.

Règle codée : niveaux = ouverture du jour plus et moins 0,25 fois l'amplitude de la veille ; achat stop en haut, vente stop en bas, un signal par jour ; objectif et stop à 2 fois la distance de cassure (soit 0,5 fois l'amplitude de la veille : la page dit « 2 fois la taille de la plage de cassure », lue ainsi) ; sinon fermé à la fin de la séance, aucune entrée dans la dernière bougie. La source ferme à 21 h 59 et part de l'ouverture de 14 h 30 ou 15 h 30 pour les marchés américains ; ici la séance au comptant de chaque indice (17 h 30 pour l'Europe). Elle joue en bougies de 5 minutes, ici 30. Or, pétrole et EUR/USD : journée de 18 h (17 h) à New York, notre choix.

Relecture de la source : réglages conformes à la page ; aucun chiffre lisible.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, marchés de la source | 3642 | +0,015 % | 0,008 % | +0,020 % | +1,6 | -0,020 % | -1,1 | +5,0 % | -5,0 % | +1,2 | ne tient pas |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, tous les marchés | 8084 | +0,004 % | 0,016 % | -0,011 % | -1,1 | -0,016 % | -0,8 | -2,8 % | -4,0 % | +0,1 | perd, mangée par les frais |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, matières premières | 1492 | -0,009 % | 0,031 % | -0,046 % | -1,5 | -0,030 % | -0,4 | -11,8 % | -7,6 % | -0,4 | perd même sans frais |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, devises | 740 | +0,002 % | 0,009 % | -0,009 % | -0,8 | -0,005 % | -0,3 | -2,4 % | -1,3 % | -0,1 | perd, mangée par les frais |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, indices | 5852 | +0,008 % | 0,014 % | -0,002 % | -0,2 | -0,014 % | -0,8 | -0,6 % | -3,4 % | +0,6 | perd, mangée par les frais |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, DE40 (un des trois meilleurs marchés à la sélection) | 734 | +0,036 % | 0,007 % | +0,046 % | +2,2 | -0,007 % | -0,2 | +11,4 % | -1,9 % | +2,0 | ne tient pas |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, US100 (un des trois meilleurs marchés à la sélection) | 723 | +0,025 % | 0,008 % | +0,033 % | +1,2 | -0,017 % | -0,4 | +8,1 % | -4,0 % | +0,9 | ne tient pas |
| k = 0,25, objectif et stop à 2 fois la distance, fin de séance, US500 (un des trois meilleurs marchés à la sélection) | 728 | +0,017 % | 0,008 % | +0,016 % | +0,7 | -0,004 % | -0,1 | +3,9 % | -0,9 % | +0,8 | ne tient pas |

### NR7 et « stretch » de Crabel

Source : Toby Crabel (Day Trading with Short Term Price Patterns and Opening Range Breakout), rejoué par Oxfordstrat (https://oxfordstrat.com/trading-strategies/narrow-range/). Oxfordstrat, 42 contrats à terme, 1980 à février 2013 : note C (chiffres dans des images).

Règle codée : jour de préparation : l'amplitude des N derniers jours est la plus étroite des fenêtres de N jours des 20 derniers jours. Deux réglages fixés : N = 1 sur 7 jours (le NR7 classique) et N = 4 sur 20 jours ; Oxfordstrat balaie N de 2 à 19. Le lendemain : « stretch » = 2 fois la moyenne sur 10 jours du plus petit de (plus haut - ouverture) et (ouverture - plus bas) ; achat stop à l'ouverture + stretch, vente stop à l'ouverture - stretch ; le premier touché fait la position, l'autre niveau devient son stop ; sortie à la clôture du dixième jour, celui de l'entrée compris (Oxfordstrat dit « n-ième jour », n = 10 : compter le jour d'entrée est notre lecture). Les deux niveaux touchés le même jour sur des bougies du jour : une perte, comme chez Oxfordstrat. Son stop de secours à 6 ATR(20) n'est pas codé : l'autre niveau est toujours plus près. Ouverture du jour : minuit UTC sur les bougies du courtier depuis 2019 environ, la bourse avant et sur les autres.

Relecture de la source : Oxfordstrat teste l'amplitude étroite de N jours de Crabel, pas le NR7 lui-même ; chiffres dans des images.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7 : le jour le plus étroit de 7, marchés de la source | 3686 | -0,053 % | 0,034 % | -0,140 % | -1,9 | -0,242 % | -2,3 | -2,9 % | -4,9 % | -0,9 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| NR7 : le jour le plus étroit de 7, tous les marchés | 5462 | +0,137 % | 0,088 % | -0,018 % | -0,2 | -0,087 % | -0,5 | +0,5 % | -1,8 % | +1,0 | perd, mangée par les frais |
| NR7 : le jour le plus étroit de 7, matières premières | 987 | -0,089 % | 0,079 % | -0,250 % | -1,4 | -0,273 % | -0,9 | -5,1 % | -5,8 % | -0,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| NR7 : le jour le plus étroit de 7, crypto | 535 | +0,305 % | 0,075 % | +0,688 % | +1,2 | -0,763 % | -2,0 | +21,3 % | -21,8 % | +0,6 | ne tient pas |
| NR7 : le jour le plus étroit de 7, devises | 717 | +0,007 % | 0,008 % | -0,105 % | -1,9 | -0,020 % | -0,3 | -2,0 % | -0,4 % | -0,1 | perd, mangée par les frais |
| NR7 : le jour le plus étroit de 7, indices | 1982 | -0,056 % | 0,020 % | -0,100 % | -1,1 | -0,313 % | -3,0 | -2,1 % | -6,2 % | -0,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| NR7 : le jour le plus étroit de 7, actions | 1241 | +0,627 % | 0,255 % | +0,108 % | +0,3 | +0,490 % | +1,0 | +1,6 % | +9,1 % | +1,6 | positive, sous la barre |
| 4 jours les plus étroits de 20, marchés de la source | 2006 | +0,165 % | 0,032 % | +0,003 % | +0,0 | +0,132 % | +1,0 | +0,0 % | +1,4 % | +1,6 | positive, sous la barre |
| 4 jours les plus étroits de 20, tous les marchés | 2961 | +0,192 % | 0,085 % | +0,017 % | +0,1 | +0,004 % | +0,0 | -0,7 % | +0,0 % | +1,1 | positive, sous la barre |
| 4 jours les plus étroits de 20, matières premières | 517 | +0,416 % | 0,077 % | +0,054 % | +0,2 | +0,650 % | +1,5 | +0,6 % | +6,8 % | +1,6 | positive, sous la barre |
| 4 jours les plus étroits de 20, crypto | 299 | +0,450 % | 0,075 % | +0,158 % | +0,2 | +0,322 % | +0,5 | +2,8 % | +5,0 % | +0,8 | positive, sous la barre |
| 4 jours les plus étroits de 20, devises | 415 | -0,011 % | 0,008 % | -0,099 % | -1,4 | -0,067 % | -0,7 | -1,1 % | -0,8 % | -0,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| 4 jours les plus étroits de 20, indices | 1074 | +0,112 % | 0,020 % | +0,016 % | +0,1 | -0,038 % | -0,3 | +0,2 % | -0,4 % | +0,7 | ne tient pas |
| 4 jours les plus étroits de 20, actions | 656 | +0,154 % | 0,251 % | -0,001 % | -0,0 | -0,377 % | -0,8 | -3,1 % | -3,8 % | -0,1 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, RTY (un des trois meilleurs marchés à la sélection) | 143 | +0,372 % | 0,018 % | +0,558 % | +1,6 | -0,253 % | -0,7 | +6,4 % | -3,2 % | +1,5 | ne tient pas |
| NR7 : le jour le plus étroit de 7, ETHUSD (un des trois meilleurs marchés à la sélection) | 262 | +0,686 % | 0,082 % | +1,415 % | +1,5 | -0,918 % | -1,6 | +43,3 % | -25,5 % | +1,1 | ne tient pas |
| 4 jours les plus étroits de 20, OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 133 | +0,439 % | 0,047 % | +0,901 % | +1,4 | -1,124 % | -1,7 | +10,4 % | -11,5 % | +0,8 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7 : le jour le plus étroit de 7, marchés de la source | 4305 | -0,074 % | 0,077 % | -0,183 % | -2,6 | -0,326 % | -4,5 | -3,7 % | -6,9 % | -1,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| NR7 : le jour le plus étroit de 7, tous les marchés | 8877 | +0,004 % | 0,223 % | -0,143 % | -1,2 | -0,559 % | -3,7 | -2,3 % | -12,5 % | -0,4 | perd, mangée par les frais |
| NR7 : le jour le plus étroit de 7, matières premières | 847 | -0,339 % | 0,261 % | -0,620 % | -2,8 | -0,801 % | -3,0 | -10,6 % | -16,7 % | -1,9 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, crypto | 1905 | +0,151 % | 0,502 % | +0,094 % | +0,1 | -0,898 % | -2,3 | -2,5 % | -25,4 % | +0,3 | ne tient pas |
| NR7 : le jour le plus étroit de 7, devises | 1706 | +0,009 % | 0,017 % | -0,051 % | -1,0 | -0,131 % | -2,7 | -1,0 % | -2,8 % | +0,0 | perd, mangée par les frais |
| NR7 : le jour le plus étroit de 7, indices | 1752 | -0,027 % | 0,046 % | -0,117 % | -1,3 | -0,254 % | -2,8 | -2,4 % | -5,4 % | -0,4 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| NR7 : le jour le plus étroit de 7, actions | 2667 | +0,025 % | 0,260 % | -0,188 % | -1,0 | -0,530 % | -1,8 | -0,3 % | -10,3 % | -0,4 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, marchés de la source | 2336 | +0,041 % | 0,075 % | -0,079 % | -1,1 | -0,197 % | -2,1 | -0,9 % | -2,2 % | +0,5 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, tous les marchés | 4841 | +0,143 % | 0,224 % | -0,136 % | -1,0 | -0,248 % | -1,4 | -2,6 % | -3,0 % | +1,0 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, matières premières | 441 | -0,046 % | 0,262 % | -0,242 % | -1,0 | -0,678 % | -1,8 | -2,1 % | -7,2 % | -0,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| 4 jours les plus étroits de 20, crypto | 1058 | +0,321 % | 0,501 % | +0,030 % | +0,0 | -0,608 % | -1,2 | -7,3 % | -9,3 % | +0,7 | ne tient pas |
| 4 jours les plus étroits de 20, devises | 964 | -0,050 % | 0,017 % | -0,126 % | -2,4 | -0,162 % | -3,2 | -1,4 % | -1,9 % | -1,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| 4 jours les plus étroits de 20, indices | 931 | +0,177 % | 0,047 % | +0,041 % | +0,3 | +0,032 % | +0,2 | +0,5 % | +0,3 % | +1,7 | positive, sous la barre |
| 4 jours les plus étroits de 20, actions | 1447 | +0,177 % | 0,263 % | -0,315 % | -1,4 | +0,082 % | +0,3 | -1,5 % | +0,9 % | +0,6 | ne tient pas |
| NR7 : le jour le plus étroit de 7, AMZN (un des trois meilleurs marchés à la sélection) | 223 | +0,733 % | 0,110 % | +0,581 % | +1,5 | +0,426 % | +0,7 | +11,1 % | +7,5 % | +2,3 | positive, sous la barre |
| NR7 : le jour le plus étroit de 7, MARA (un des trois meilleurs marchés à la sélection) | 121 | +1,583 % | 0,933 % | +4,576 % | +1,3 | -1,469 % | -0,8 | +94,5 % | -29,7 % | +0,7 | ne tient pas |
| 4 jours les plus étroits de 20, AAPL (un des trois meilleurs marchés à la sélection) | 130 | +0,416 % | 0,091 % | +0,483 % | +1,3 | -0,223 % | -0,4 | +5,1 % | -2,5 % | +1,1 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7 : le jour le plus étroit de 7, marchés de la source | 903 | +0,013 % | 0,043 % | +0,015 % | +0,1 | -0,390 % | -1,9 | +0,3 % | -8,0 % | +0,0 | ne tient pas |
| NR7 : le jour le plus étroit de 7, tous les marchés | 1565 | -0,085 % | 0,096 % | -0,006 % | -0,0 | -0,796 % | -2,9 | -0,1 % | -17,3 % | -0,9 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| NR7 : le jour le plus étroit de 7, matières premières | 242 | -0,026 % | 0,092 % | +0,326 % | +0,7 | -1,240 % | -2,1 | +6,5 % | -27,4 % | -0,4 | ne tient pas |
| NR7 : le jour le plus étroit de 7, crypto | 165 | -0,793 % | 0,102 % | -0,957 % | -1,7 | -1,173 % | -1,2 | -27,3 % | -31,8 % | -1,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| NR7 : le jour le plus étroit de 7, devises | 177 | +0,108 % | 0,052 % | +0,086 % | +0,9 | -0,244 % | -2,5 | +1,7 % | -5,0 % | +1,0 | ne tient pas |
| NR7 : le jour le plus étroit de 7, indices | 484 | -0,002 % | 0,015 % | -0,158 % | -1,3 | +0,029 % | +0,1 | -3,3 % | +0,6 % | +0,4 | ne tient pas |
| NR7 : le jour le plus étroit de 7, actions | 497 | -0,028 % | 0,189 % | +0,286 % | +0,5 | -1,380 % | -1,9 | +5,9 % | -31,1 % | -0,4 | ne tient pas |
| 4 jours les plus étroits de 20, marchés de la source | 488 | +0,012 % | 0,041 % | +0,035 % | +0,2 | -0,397 % | -1,8 | +0,4 % | -4,5 % | +0,1 | ne tient pas |
| 4 jours les plus étroits de 20, tous les marchés | 823 | +0,051 % | 0,088 % | -0,144 % | -0,5 | -0,080 % | -0,2 | -1,6 % | -1,0 % | -0,3 | perd, mangée par les frais |
| 4 jours les plus étroits de 20, matières premières | 125 | +0,031 % | 0,087 % | +0,273 % | +0,4 | -0,906 % | -1,3 | +2,7 % | -10,8 % | -0,0 | ne tient pas |
| 4 jours les plus étroits de 20, crypto | 88 | -0,466 % | 0,097 % | -1,128 % | -1,3 | -0,096 % | -0,1 | -14,4 % | -1,9 % | -0,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| 4 jours les plus étroits de 20, devises | 99 | +0,081 % | 0,052 % | +0,022 % | +0,1 | -0,163 % | -1,1 | +0,2 % | -1,8 % | +0,8 | ne tient pas |
| 4 jours les plus étroits de 20, indices | 264 | -0,024 % | 0,015 % | -0,066 % | -0,4 | -0,213 % | -1,0 | -0,7 % | -2,4 % | -0,0 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| 4 jours les plus étroits de 20, actions | 247 | +0,312 % | 0,179 % | -0,197 % | -0,3 | +0,513 % | +0,5 | -2,0 % | +6,0 % | -0,1 | ne tient pas |
| NR7 : le jour le plus étroit de 7, MSTR (un des trois meilleurs marchés à la sélection) | 62 | +1,982 % | 0,293 % | +3,105 % | +1,2 | -1,292 % | -0,6 | +63,8 % | -29,1 % | +0,7 | ne tient pas |
| NR7 : le jour le plus étroit de 7, GBPUSD (un des trois meilleurs marchés à la sélection) | 61 | +0,206 % | 0,073 % | +0,120 % | +1,0 | -0,120 % | -0,6 | +2,6 % | -2,3 % | +1,7 | ne tient pas |
| NR7 : le jour le plus étroit de 7, EU50 (un des trois meilleurs marchés à la sélection) | 58 | +0,182 % | 0,035 % | +0,311 % | +0,9 | -0,492 % | -1,2 | +6,2 % | -9,5 % | +1,1 | ne tient pas |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7 : le jour le plus étroit de 7, marchés de la source | 905 | +0,025 % | 0,032 % | +0,034 % | +0,3 | -0,362 % | -1,7 | +0,7 % | -7,4 % | +0,1 | ne tient pas |
| NR7 : le jour le plus étroit de 7, tous les marchés | 1574 | -0,035 % | 0,085 % | +0,074 % | +0,3 | -0,781 % | -2,9 | +1,6 % | -17,0 % | -0,7 | ne tient pas |
| NR7 : le jour le plus étroit de 7, matières premières | 243 | +0,001 % | 0,082 % | +0,334 % | +0,8 | -1,140 % | -1,8 | +6,6 % | -25,5 % | -0,3 | ne tient pas |
| NR7 : le jour le plus étroit de 7, crypto | 165 | -0,802 % | 0,101 % | -0,938 % | -1,7 | -1,237 % | -1,3 | -26,5 % | -34,2 % | -1,8 | perd même sans frais |
| NR7 : le jour le plus étroit de 7, devises | 181 | +0,111 % | 0,013 % | +0,126 % | +1,4 | -0,203 % | -2,1 | +2,6 % | -4,2 % | +1,0 | ne tient pas |
| NR7 : le jour le plus étroit de 7, indices | 481 | +0,005 % | 0,014 % | -0,143 % | -1,2 | +0,017 % | +0,1 | -3,0 % | +0,3 % | +0,4 | ne tient pas |
| NR7 : le jour le plus étroit de 7, actions | 504 | +0,108 % | 0,173 % | +0,485 % | +0,8 | -1,367 % | -1,8 | +10,2 % | -30,6 % | -0,2 | ne tient pas |
| 4 jours les plus étroits de 20, marchés de la source | 492 | +0,036 % | 0,029 % | +0,070 % | +0,4 | -0,360 % | -1,7 | +0,8 % | -4,2 % | +0,3 | ne tient pas |
| 4 jours les plus étroits de 20, tous les marchés | 832 | +0,132 % | 0,076 % | +0,015 % | +0,1 | -0,115 % | -0,3 | +0,2 % | -1,4 % | +0,1 | ne tient pas |
| 4 jours les plus étroits de 20, matières premières | 126 | +0,070 % | 0,078 % | +0,312 % | +0,5 | -0,857 % | -1,2 | +3,2 % | -10,3 % | +0,0 | ne tient pas |
| 4 jours les plus étroits de 20, crypto | 88 | -0,204 % | 0,097 % | -0,689 % | -0,7 | -0,094 % | -0,1 | -8,8 % | -1,9 % | -0,5 | perd même sans frais |
| 4 jours les plus étroits de 20, devises | 101 | +0,129 % | 0,011 % | +0,088 % | +0,5 | -0,026 % | -0,2 | +1,0 % | -0,3 % | +1,1 | ne tient pas |
| 4 jours les plus étroits de 20, indices | 265 | -0,016 % | 0,013 % | -0,046 % | -0,2 | -0,229 % | -1,1 | -0,5 % | -2,6 % | +0,1 | perd même sans frais |
| 4 jours les plus étroits de 20, actions | 252 | +0,438 % | 0,161 % | +0,124 % | +0,2 | +0,335 % | +0,3 | +1,3 % | +3,9 % | +0,2 | positive, sous la barre |
| NR7 : le jour le plus étroit de 7, GBPUSD (un des trois meilleurs marchés à la sélection) | 63 | +0,226 % | 0,018 % | +0,198 % | +1,7 | -0,059 % | -0,3 | +4,5 % | -1,1 % | +1,9 | ne tient pas |
| NR7 : le jour le plus étroit de 7, NVDA (un des trois meilleurs marchés à la sélection) | 60 | +0,762 % | 0,078 % | +0,958 % | +0,9 | -0,232 % | -0,2 | +19,7 % | -4,7 % | +0,4 | ne tient pas |
| NR7 : le jour le plus étroit de 7, EU50 (un des trois meilleurs marchés à la sélection) | 58 | +0,183 % | 0,035 % | +0,305 % | +0,9 | -0,492 % | -1,2 | +6,1 % | -9,5 % | +1,0 | ne tient pas |

### NR7 acheté à la clôture

Source : Quantified Strategies (https://quantifiedstrategies.substack.com/p/nr7-trading-strategy-the-narrow-range-b35). Règle donnée pour le SPY depuis 1993, sans aucun chiffre dans le texte ; sur le GLD (règles payantes) : 445 trades, +0,3 % par trade.

Règle codée : l'amplitude du jour est la plus étroite des 7 derniers jours : achat à la clôture ; vente à la première clôture au-dessus du plus haut de la veille. Achat seul, sans stop. Les autres indices sont des extensions.

Relecture de la source : règle lue sur la page ; aucun chiffre pour le SPY.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7, vente au-dessus du plus haut de la veille, marchés de la source | 370 | +0,154 % | 0,008 % | +0,064 % | +0,7 | -0,005 % | -0,0 | +2,1 % | -0,1 % | -0,1 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, tous les marchés | 2913 | +0,200 % | 0,020 % | +0,111 % | +1,6 | -0,014 % | -0,2 | +3,5 % | -0,4 % | +1,2 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, FR40 (un des trois meilleurs marchés à la sélection) | 368 | +0,274 % | 0,016 % | +0,208 % | +2,1 | +0,035 % | +0,2 | +6,5 % | +1,0 % | +2,2 | positive, sous la barre |
| NR7, vente au-dessus du plus haut de la veille, RTY (un des trois meilleurs marchés à la sélection) | 346 | +0,262 % | 0,018 % | +0,203 % | +1,6 | -0,050 % | -0,2 | +6,2 % | -1,3 % | +1,1 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, US100 (un des trois meilleurs marchés à la sélection) | 376 | +0,234 % | 0,006 % | +0,192 % | +1,5 | -0,054 % | -0,3 | +6,4 % | -1,5 % | +0,0 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7, vente au-dessus du plus haut de la veille, tous les marchés | 2470 | +0,131 % | 0,045 % | -0,088 % | -1,1 | +0,106 % | +1,4 | -2,6 % | +3,1 % | +0,6 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, NL25 (un des trois meilleurs marchés à la sélection) | 360 | +0,198 % | 0,009 % | +0,079 % | +0,6 | +0,089 % | +0,8 | +2,5 % | +2,5 % | +0,8 | positive, sous la barre |
| NR7, vente au-dessus du plus haut de la veille, J225 (un des trois meilleurs marchés à la sélection) | 381 | +0,257 % | 0,016 % | +0,021 % | +0,2 | +0,399 % | +3,0 | +0,7 % | +11,9 % | +1,1 | positive, sous la barre |
| NR7, vente au-dessus du plus haut de la veille, IT40 (un des trois meilleurs marchés à la sélection) | 362 | +0,171 % | 0,030 % | +0,025 % | +0,2 | +0,067 % | +0,5 | +0,7 % | +2,1 % | +0,4 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| NR7, vente au-dessus du plus haut de la veille, marchés de la source | 95 | +0,160 % | 0,009 % | +0,112 % | +0,9 | -0,097 % | -0,4 | +4,0 % | -2,5 % | -0,3 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, tous les marchés | 702 | +0,120 % | 0,016 % | +0,030 % | +0,3 | -0,056 % | -0,3 | +0,9 % | -1,5 % | -0,6 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, DE40 (un des trois meilleurs marchés à la sélection) | 88 | +0,270 % | 0,008 % | +0,308 % | +2,3 | -0,152 % | -0,4 | +9,6 % | -4,2 % | +0,8 | ne tient pas |
| NR7, vente au-dessus du plus haut de la veille, US30 (un des trois meilleurs marchés à la sélection) | 86 | +0,229 % | 0,006 % | +0,098 % | +0,6 | +0,227 % | +1,1 | +3,0 % | +6,1 % | +0,6 | positive, sous la barre |
| NR7, vente au-dessus du plus haut de la veille, FR40 (un des trois meilleurs marchés à la sélection) | 91 | +0,178 % | 0,012 % | +0,108 % | +0,6 | -0,019 % | -0,1 | +3,4 % | -0,6 % | +0,5 | ne tient pas |

### NR7 de Bulkowski : sortie de la figure de 7 jours

Source : Thomas Bulkowski (ThePatternSite) (https://thepatternsite.com/nr7.html). 1 201 actions, 1990-2013, 29 021 trades de 10 000 dollars : sortie par le haut en marché haussier +78,79 dollars nets, 57 % de gagnants ; les trois autres cas perdent. Avec objectif à deux hauteurs : l'action moyenne fait mieux que la figure en tendance haussière (138 dollars contre 116).

Règle codée : figure = les 7 jours qui finissent par un NR7 (amplitude plus étroite que celle des six jours d'avant) ; haut et bas de la figure = plus haut et plus bas de ces 7 jours, hauteur = l'écart entre les deux. Première clôture au-dessus du haut : achat à l'ouverture suivante, objectif au haut plus deux hauteurs, stop au bas de la figure. Miroir à la vente sous le bas. La figure vaut jusqu'à sa première sortie ou jusqu'au NR7 suivant. La relecture parlait du haut de la bougie NR7 : la page dit bien les 7 jours. La source mesure l'entrée à l'ouverture jusqu'au sommet suivant, connu après coup ; l'objectif et le stop viennent de ses tableaux 4 à 6, dont la seconde ligne reprend l'entrée : ordre stop au-dessus du haut de la figure tant qu'aucun cours n'en est sorti, achats seuls. Pas d'entrée si la journée ouvre déjà au-delà de l'objectif. Le centime de marge est ignoré. Les indices sont une extension.

Relecture de la source : seule source avec des règles NR7 exactes et des chiffres lisibles ; résultats médiocres hors d'un cas sur quatre.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| clôture hors de la figure, entrée à l'ouverture suivante, marchés de la source | 332 | +1,919 % | 0,258 % | +3,173 % | +1,8 | -1,466 % | -0,7 | +10,8 % | -7,0 % | +0,6 | ne tient pas |
| clôture hors de la figure, entrée à l'ouverture suivante, tous les marchés | 787 | +1,101 % | 0,121 % | +0,717 % | +0,8 | -1,068 % | -0,8 | +3,6 % | -5,1 % | +0,1 | ne tient pas |
| clôture hors de la figure, entrée à l'ouverture suivante, indices | 455 | +0,505 % | 0,020 % | -0,746 % | -1,0 | -0,668 % | -0,6 | -3,6 % | -3,1 % | -0,9 | perd, mangée par les frais |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), marchés de la source | 334 | +5,227 % | 0,262 % | +3,353 % | +1,4 | +4,734 % | +1,8 | +8,8 % | +22,8 % | -1,2 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), tous les marchés | 688 | +3,311 % | 0,138 % | +0,995 % | +0,7 | +3,287 % | +1,9 | +3,0 % | +13,1 % | -1,1 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), indices | 354 | +1,503 % | 0,020 % | -0,698 % | -0,6 | +1,080 % | +1,0 | -2,8 % | +3,4 % | -0,6 | ne tient pas |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), AMD (un des trois meilleurs marchés à la sélection) | 75 | +5,061 % | 0,095 % | +4,742 % | +1,5 | +3,223 % | +0,8 | +28,8 % | +21,3 % | -0,6 | positive, sous la barre |
| clôture hors de la figure, entrée à l'ouverture suivante, TSLA (un des trois meilleurs marchés à la sélection) | 67 | +0,066 % | 0,052 % | +4,548 % | +1,3 | -10,728 % | -1,9 | +25,4 % | -60,1 % | +0,6 | ne tient pas |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), TSLA (un des trois meilleurs marchés à la sélection) | 56 | +4,509 % | 0,052 % | +4,635 % | +1,0 | +0,975 % | +0,2 | +20,1 % | +5,2 % | -0,6 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| clôture hors de la figure, entrée à l'ouverture suivante, marchés de la source | 726 | +1,516 % | 0,215 % | +0,941 % | +1,0 | +0,053 % | +0,0 | +5,4 % | +0,2 % | +0,4 | positive, sous la barre |
| clôture hors de la figure, entrée à l'ouverture suivante, tous les marchés | 1139 | +0,852 % | 0,154 % | -0,060 % | -0,1 | -0,162 % | -0,2 | +0,3 % | -0,7 % | -0,2 | perd, mangée par les frais |
| clôture hors de la figure, entrée à l'ouverture suivante, indices | 413 | -0,316 % | 0,046 % | -1,737 % | -2,6 | -0,584 % | -0,6 | -9,1 % | -2,5 % | -2,1 | perd même sans frais |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), marchés de la source | 636 | +3,129 % | 0,269 % | +1,217 % | +0,9 | +2,578 % | +1,5 | +4,5 % | +11,8 % | -1,3 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), tous les marchés | 953 | +2,403 % | 0,196 % | +0,373 % | +0,3 | +1,918 % | +1,4 | +1,3 % | +8,1 % | -1,1 | positive, sous la barre |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), indices | 317 | +0,948 % | 0,050 % | -1,194 % | -1,2 | +0,382 % | +0,3 | -4,6 % | +1,4 % | -0,6 | ne tient pas |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), NFLX (un des trois meilleurs marchés à la sélection) | 55 | +4,034 % | 0,264 % | +4,355 % | +1,6 | -0,395 % | -0,1 | +19,0 % | -2,0 % | -0,3 | ne tient pas |
| clôture hors de la figure, entrée à l'ouverture suivante, AMZN (un des trois meilleurs marchés à la sélection) | 55 | +4,800 % | 0,113 % | +3,408 % | +1,5 | +4,938 % | +1,4 | +18,3 % | +15,0 % | +1,6 | positive, sous la barre |
| clôture hors de la figure, entrée à l'ouverture suivante, MSFT (un des trois meilleurs marchés à la sélection) | 61 | +2,651 % | 0,105 % | +1,851 % | +1,4 | +1,345 % | +0,4 | +10,6 % | +5,1 % | +1,4 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| clôture hors de la figure, entrée à l'ouverture suivante, marchés de la source | 141 | -3,140 % | 0,204 % | -3,211 % | -1,4 | -4,801 % | -1,5 | -18,5 % | -31,5 % | -1,9 | trop peu de trades |
| clôture hors de la figure, entrée à l'ouverture suivante, tous les marchés | 263 | -1,129 % | 0,116 % | -1,197 % | -0,8 | -3,323 % | -1,6 | -6,4 % | -20,3 % | -1,6 | trop peu de trades |
| clôture hors de la figure, entrée à l'ouverture suivante, indices | 122 | +1,194 % | 0,014 % | +1,119 % | +0,9 | -1,600 % | -1,0 | +5,6 % | -9,0 % | +0,3 | trop peu de trades |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), marchés de la source | 121 | +2,339 % | 0,183 % | +2,001 % | +0,8 | -0,257 % | -0,1 | +10,8 % | -1,2 % | -1,1 | trop peu de trades |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), tous les marchés | 211 | +2,214 % | 0,111 % | +1,765 % | +1,1 | -0,749 % | -0,3 | +8,1 % | -3,2 % | -1,0 | trop peu de trades |
| ordre stop au-dessus de la figure, achats seuls (tableaux 4 à 6), indices | 90 | +2,046 % | 0,015 % | +1,433 % | +1,1 | -1,343 % | -0,7 | +5,5 % | -5,2 % | -0,3 | trop peu de trades |

### Écart d'ouverture comblé sur les indices

Source : Dicton de particuliers ; test de MyPivots (contrat S&P 500, 2002-2004) ; statistiques de TradingStats réunies par le blog Thor (24 novembre 2026) (https://mypivots.com/gapfill). MyPivots, 2002-2004, 514 trades sans stop : 77 % de gagnants, +0,57 point net par trade, la plus grosse perte 24,5 points. TradingStats, Nasdaq 2015-2025 : 60,3 % des écarts comblés à la clôture ; 77,8 % sous 0,3 ATR (une marche au hasard donne 81,3 %) ; 70,4 % quand l'ouverture est dans l'amplitude de la veille. Thor (https://thortradecopier.com/blog/do-gaps-always-fill) : « un taux de comblement n'est pas un avantage ».

Règle codée : écart = ouverture de la séance moins clôture de la séance de la veille. A (MyPivots, la seule règle testée par une source) : chaque écart est pris à contre-pied à l'ouverture (vente d'un écart à la hausse, achat d'un écart à la baisse), objectif à la clôture de la veille, sinon sortie à la clôture de la séance, sans stop. B : objectif à la moitié de l'écart. C, deux cases des statistiques (un codage du compilateur, pas une règle de source) : écart de moins de 0,3 fois l'ATR(14) des séances (durée supposée, la source ne la donne pas) ; ouverture dans l'amplitude de la veille. Jouée sur les bougies de séance seulement : sans stop, l'objectif est touché ou non dans la journée et les bougies de 30 minutes donneraient les mêmes trades ; les bougies de minuit à minuit n'ont pas d'écart d'ouverture. Le taux de comblement d'une marche au hasard n'est pas calculé ici.

Relecture de la source : chaque statistique est conforme ; les sources publient des fréquences, pas une espérance ; le seul test est celui de MyPivots, sur deux ans.

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A : tout écart, objectif à la clôture de la veille, marchés de la source | 1511 | +0,003 % | 0,008 % | +0,009 % | +0,3 | -0,036 % | -0,8 | +2,3 % | -9,2 % | +0,1 | ne tient pas |
| A : tout écart, objectif à la clôture de la veille, tous les marchés | 4526 | +0,015 % | 0,014 % | +0,008 % | +0,5 | -0,014 % | -0,6 | +2,1 % | -3,5 % | +1,1 | ne tient pas |
| B : objectif à la moitié de l'écart, marchés de la source | 1511 | -0,008 % | 0,008 % | -0,009 % | -0,4 | -0,032 % | -0,9 | -2,3 % | -8,2 % | -0,5 | perd même sans frais |
| B : objectif à la moitié de l'écart, tous les marchés | 4526 | +0,007 % | 0,014 % | -0,003 % | -0,2 | -0,016 % | -0,8 | -0,7 % | -4,0 % | +0,7 | perd, mangée par les frais |
| C : écart de moins de 0,3 ATR(14), marchés de la source | 792 | -0,012 % | 0,009 % | -0,010 % | -0,5 | -0,047 % | -1,3 | -1,4 % | -5,8 % | -0,6 | perd même sans frais |
| C : écart de moins de 0,3 ATR(14), tous les marchés | 2458 | -0,005 % | 0,014 % | -0,021 % | -1,7 | -0,013 % | -0,8 | -3,0 % | -1,8 % | -0,4 | perd même sans frais |
| C : ouverture dans l'amplitude de la veille, marchés de la source | 873 | -0,021 % | 0,008 % | -0,017 % | -0,6 | -0,057 % | -1,2 | -2,6 % | -8,1 % | -0,8 | perd même sans frais |
| C : ouverture dans l'amplitude de la veille, tous les marchés | 2668 | -0,012 % | 0,013 % | -0,022 % | -1,5 | -0,034 % | -1,5 | -3,3 % | -5,2 % | -0,9 | perd même sans frais |
| A : tout écart, objectif à la clôture de la veille, RTY (un des trois meilleurs marchés à la sélection) | 756 | +0,061 % | 0,023 % | +0,057 % | +1,8 | -0,001 % | -0,0 | +14,8 % | -0,3 % | +2,3 | ne tient pas |
| B : objectif à la moitié de l'écart, RTY (un des trois meilleurs marchés à la sélection) | 756 | +0,056 % | 0,023 % | +0,037 % | +1,5 | +0,025 % | +0,8 | +9,5 % | +6,4 % | +2,8 | positive, sous la barre |
| C : écart de moins de 0,3 ATR(14), US500 (un des trois meilleurs marchés à la sélection) | 400 | -0,001 % | 0,008 % | +0,016 % | +0,8 | -0,068 % | -1,5 | +2,2 % | -8,7 % | +0,0 | ne tient pas |

### TTM Squeeze de John Carter

Source : John Carter (Mastering the Trade), décrit par StockCharts ChartSchool et TrendSpider (https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/ttm-squeeze). Aucun chiffre : « une des façons les plus fiables » de prendre une cassure tôt.

Règle codée : compression tant que les bandes de Bollinger (20 bougies, 2 écarts-types) sont à l'intérieur des canaux de Keltner (moyenne de 20 bougies, exponentielle par convention, la page ne le dit pas ; 1,5 fois l'ATR(20)). Signal : première bougie hors compression après au moins une bougie de compression. Élan = droite de régression sur 20 bougies de (clôture moins la moyenne du milieu du canal de Donchian 20 et de la moyenne 20). Achat à la clôture si l'élan est positif et monte, vente s'il est négatif et baisse. Sortie de Carter : deux bougies de suite où l'élan recule. Stop (TrendSpider, celui de Carter n'est pas donné) : le plus bas de la compression pour un achat, son plus haut pour une vente. Les filtres facultatifs de TrendSpider n'ont pas de réglage et sont laissés de côté.

Relecture de la source : description conforme sur les deux pages ; le livre de Carter n'a pas été ouvert ; aucune statistique.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de Carter d'après StockCharts, marchés de la source | 1152 | +0,349 % | 0,085 % | +0,139 % | +0,5 | +0,034 % | +0,1 | +0,7 % | +0,2 % | +0,8 | positive, sous la barre |
| réglages de Carter d'après StockCharts, matières premières | 212 | +0,527 % | 0,076 % | +0,584 % | +1,0 | -0,246 % | -0,3 | +2,5 % | -1,1 % | +0,7 | ne tient pas |
| réglages de Carter d'après StockCharts, crypto | 123 | +2,172 % | 0,076 % | +2,279 % | +1,2 | +1,321 % | +0,9 | +14,6 % | +9,9 % | +1,2 | positive, sous la barre |
| réglages de Carter d'après StockCharts, devises | 179 | +0,005 % | 0,008 % | -0,042 % | -0,4 | -0,289 % | -1,7 | -0,2 % | -1,2 % | -0,1 | perd, mangée par les frais |
| réglages de Carter d'après StockCharts, indices | 413 | -0,249 % | 0,022 % | -0,470 % | -1,7 | -0,398 % | -2,0 | -1,8 % | -2,1 % | -1,4 | perd même sans frais |
| réglages de Carter d'après StockCharts, actions | 225 | +0,557 % | 0,278 % | -0,075 % | -0,1 | +0,291 % | +0,3 | -0,7 % | +1,1 % | +0,4 | ne tient pas |
| réglages de Carter d'après StockCharts, BTCUSD (un des trois meilleurs marchés à la sélection) | 59 | +3,321 % | 0,069 % | +4,677 % | +2,1 | +0,786 % | +0,4 | +30,9 % | +5,2 % | +2,1 | positive, sous la barre |
| réglages de Carter d'après StockCharts, NATURALGAS (un des trois meilleurs marchés à la sélection) | 52 | +1,451 % | 0,161 % | +2,391 % | +1,3 | -0,869 % | -0,4 | +9,5 % | -4,4 % | +0,7 | ne tient pas |
| réglages de Carter d'après StockCharts, US30 (un des trois meilleurs marchés à la sélection) | 60 | +0,298 % | 0,004 % | +0,330 % | +0,9 | -0,223 % | -0,7 | +1,4 % | -1,5 % | +0,9 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de Carter d'après StockCharts, marchés de la source | 2050 | +0,440 % | 0,242 % | +0,334 % | +0,7 | -0,367 % | -0,8 | +6,1 % | -2,0 % | +0,9 | ne tient pas |
| réglages de Carter d'après StockCharts, matières premières | 247 | -0,334 % | 0,281 % | -0,835 % | -2,2 | -0,627 % | -1,1 | -4,4 % | -3,5 % | -1,4 | perd même sans frais |
| réglages de Carter d'après StockCharts, crypto | 522 | +1,858 % | 0,505 % | +2,759 % | +1,0 | -0,045 % | -0,0 | +27,2 % | -0,3 % | +1,4 | ne tient pas |
| réglages de Carter d'après StockCharts, devises | 436 | -0,040 % | 0,017 % | -0,100 % | -1,1 | -0,291 % | -2,8 | -0,5 % | -1,5 % | -0,8 | perd même sans frais |
| réglages de Carter d'après StockCharts, indices | 332 | -0,105 % | 0,048 % | -0,206 % | -1,0 | -0,493 % | -2,4 | -0,7 % | -2,3 % | -0,9 | perd même sans frais |
| réglages de Carter d'après StockCharts, actions | 513 | +0,129 % | 0,272 % | -0,016 % | -0,0 | -0,684 % | -0,8 | +0,2 % | -2,9 % | -0,4 | perd, mangée par les frais |
| réglages de Carter d'après StockCharts, XRPUSD (un des trois meilleurs marchés à la sélection) | 79 | +3,628 % | 0,514 % | +7,164 % | +1,1 | -0,703 % | -0,5 | +51,6 % | -7,6 % | +1,1 | ne tient pas |
| réglages de Carter d'après StockCharts, GBPJPY (un des trois meilleurs marchés à la sélection) | 61 | +0,063 % | 0,014 % | +0,060 % | +0,2 | -0,222 % | -1,0 | +0,3 % | -1,3 % | +0,1 | ne tient pas |
| réglages de Carter d'après StockCharts, EURJPY (un des trois meilleurs marchés à la sélection) | 60 | +0,066 % | 0,012 % | +0,042 % | +0,2 | -0,239 % | -0,9 | +0,2 % | -1,1 % | -0,0 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de Carter d'après StockCharts, marchés de la source | 288 | -0,182 % | 0,079 % | -0,632 % | -1,3 | -0,074 % | -0,1 | -2,2 % | -0,4 % | -0,5 | perd même sans frais |
| réglages de Carter d'après StockCharts, matières premières | 55 | +0,340 % | 0,092 % | -0,899 % | -0,9 | +2,144 % | +1,0 | -4,2 % | +10,3 % | +0,0 | trop peu de trades |
| réglages de Carter d'après StockCharts, crypto | 39 | +0,716 % | 0,091 % | -0,024 % | -0,0 | +1,354 % | +0,5 | -0,2 % | +9,4 % | +0,8 | trop peu de trades |
| réglages de Carter d'après StockCharts, devises | 33 | -0,402 % | 0,052 % | -0,718 % | -2,8 | -0,285 % | -1,2 | -2,5 % | -1,2 % | -2,4 | trop peu de trades |
| réglages de Carter d'après StockCharts, indices | 93 | -0,357 % | 0,015 % | -0,276 % | -0,7 | -0,833 % | -2,9 | -0,9 % | -4,7 % | -0,3 | trop peu de trades |
| réglages de Carter d'après StockCharts, actions | 68 | -0,774 % | 0,163 % | -1,188 % | -0,6 | -0,935 % | -0,4 | -3,0 % | -3,5 % | -0,7 | trop peu de trades |

### TTM Squeeze en bougies de 30 minutes

Source : John Carter (Mastering the Trade), décrit par StockCharts ChartSchool et TrendSpider (https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/ttm-squeeze). Aucun chiffre.

Règle codée : la même règle que sur les bougies du jour, en bougies de 30 minutes. Pour un indice, les bougies de la séance se suivent d'un jour à l'autre sans la nuit, et une position n'est pas fermée en fin de séance : les sources n'en parlent pas.

Relecture de la source : description conforme sur les deux pages ; aucune statistique.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages de Carter d'après StockCharts, marchés de la source | 4135 | +0,012 % | 0,011 % | -0,007 % | -0,7 | +0,009 % | +0,6 | -0,9 % | +1,1 % | +1,1 | ne tient pas |
| réglages de Carter d'après StockCharts, matières premières | 699 | +0,013 % | 0,012 % | -0,022 % | -1,2 | +0,044 % | +0,8 | -5,3 % | +10,0 % | +0,4 | ne tient pas |
| réglages de Carter d'après StockCharts, devises | 2304 | +0,002 % | 0,009 % | -0,009 % | -1,6 | -0,008 % | -1,2 | -2,3 % | -2,1 % | +0,3 | perd, mangée par les frais |
| réglages de Carter d'après StockCharts, indices | 1132 | +0,033 % | 0,014 % | +0,004 % | +0,1 | +0,025 % | +0,5 | +0,2 % | +1,1 % | +1,0 | positive, sous la barre |
| réglages de Carter d'après StockCharts, FR40 (un des trois meilleurs marchés à la sélection) | 159 | +0,073 % | 0,011 % | +0,033 % | +0,5 | +0,091 % | +1,2 | +1,7 % | +5,4 % | +1,6 | positive, sous la barre |
| réglages de Carter d'après StockCharts, US100 (un des trois meilleurs marchés à la sélection) | 130 | +0,104 % | 0,008 % | +0,050 % | +0,5 | +0,188 % | +0,8 | +2,5 % | +6,4 % | +1,1 | positive, sous la barre |
| réglages de Carter d'après StockCharts, US500 (un des trois meilleurs marchés à la sélection) | 118 | +0,100 % | 0,008 % | +0,026 % | +0,4 | +0,247 % | +2,1 | +1,1 % | +7,9 % | +1,6 | positive, sous la barre |

### Turtle Soup : la fausse cassure du plus bas de 20 jours

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995) (https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf). Le livre ne donne aucune statistique.

Règle codée : le plus bas des 20 journées précédentes date d'au moins 4 séances. Aujourd'hui, une fois le cours passé sous ce plus bas, achat stop 5 ticks au-dessus (le livre dit 5 à 10), valable la journée et consommé à sa première touche, même si le trade est refusé parce que le stop est à moins de trois écarts achat-vente ; stop un tick sous le plus bas du jour connu à ce moment. Miroir à la vente sur le plus haut de 20 jours. Un tick est compté 0,01 % du cours (notre conversion). Le livre suit la position avec un stop remonté à la main, sans chiffre : à la place, sortie à la clôture du 4e jour, celui de l'entrée compris, puis du 2e et du 6e (la fenêtre de 2 à 6 bougies que le livre donne pour la version Plus One ; 4 est le milieu, notre choix). La seconde entrée permise après un stop le premier ou le deuxième jour n'est pas codée. L'ordre dépend de ce que le cours a fait dans la journée : la règle ne se joue pas sur des bougies du jour. Deux limites des bougies de 30 minutes, qui noircissent le résultat : l'ordre n'existe qu'à partir de la bougie qui suit la chute, si bien qu'un retour dans la même demi-heure est servi plus tard et plus haut, à l'ouverture de la suivante (39 % des entrées sur nos cours) ; et quand la demi-heure d'entrée marque aussi un nouveau plus bas, on ne sait pas lequel est venu d'abord et le moteur compte un stop (32 % des trades). La règle est donc aussi jouée sur les cours à la minute, en bougies de 5 minutes ; un indice ou une action y cote aussi la nuit, et sa journée va alors de 18 h à 18 h, heure de New York, comme celle des autres marchés.

Relecture de la source : règles conformes au livre sur chaque réglage ; aucun test indépendant de cette version.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie à la clôture du 4e jour, marchés de la source | 742 | -0,102 % | 0,060 % | -0,228 % | -1,6 | -0,080 % | -0,5 | -2,3 % | -1,0 % | -0,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 4e jour, tous les marchés | 835 | -0,088 % | 0,064 % | -0,204 % | -1,6 | -0,103 % | -0,7 | -2,2 % | -1,3 % | -0,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 4e jour, matières premières | 108 | -0,051 % | 0,068 % | +0,073 % | +0,3 | -0,485 % | -0,8 | +0,6 % | -5,2 % | -0,2 | ne tient pas |
| sortie à la clôture du 4e jour, crypto | 93 | +0,016 % | 0,091 % | -0,006 % | -0,0 | -0,274 % | -0,9 | -0,1 % | -5,2 % | +0,0 | perd, mangée par les frais |
| sortie à la clôture du 4e jour, devises | 96 | -0,097 % | 0,010 % | -0,150 % | -3,9 | -0,021 % | -0,3 | -1,8 % | -0,2 % | -2,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 4e jour, indices | 293 | -0,109 % | 0,012 % | -0,215 % | -3,5 | -0,006 % | -0,1 | -2,4 % | -0,1 % | -2,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 4e jour, actions | 245 | -0,117 % | 0,134 % | -0,412 % | -1,0 | -0,013 % | -0,0 | -4,0 % | -0,2 % | -0,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 2e jour, marchés de la source | 746 | -0,089 % | 0,060 % | -0,185 % | -1,9 | -0,103 % | -1,0 | -1,9 % | -1,3 % | -1,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 2e jour, tous les marchés | 840 | -0,092 % | 0,063 % | -0,203 % | -2,2 | -0,095 % | -1,0 | -2,2 % | -1,3 % | -1,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 2e jour, matières premières | 109 | -0,054 % | 0,068 % | +0,143 % | +0,7 | -0,580 % | -1,3 | +1,2 % | -6,3 % | -0,3 | ne tient pas |
| sortie à la clôture du 2e jour, crypto | 94 | -0,117 % | 0,091 % | -0,353 % | -1,5 | -0,031 % | -0,1 | -5,1 % | -0,6 % | -0,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 2e jour, devises | 96 | -0,112 % | 0,011 % | -0,163 % | -5,6 | -0,027 % | -0,5 | -1,9 % | -0,2 % | -4,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 2e jour, indices | 293 | +0,030 % | 0,012 % | -0,046 % | -0,9 | +0,103 % | +1,2 | -0,5 % | +1,6 % | +0,7 | ne tient pas |
| sortie à la clôture du 2e jour, actions | 248 | -0,237 % | 0,132 % | -0,495 % | -1,8 | -0,170 % | -0,7 | -4,8 % | -2,1 % | -1,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, marchés de la source | 735 | -0,121 % | 0,060 % | -0,192 % | -1,0 | -0,208 % | -1,4 | -2,0 % | -2,6 % | -0,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, tous les marchés | 827 | -0,059 % | 0,063 % | -0,101 % | -0,5 | -0,214 % | -1,5 | -1,1 % | -2,8 % | -0,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, matières premières | 108 | -0,200 % | 0,068 % | -0,187 % | -0,8 | -0,458 % | -0,8 | -1,6 % | -4,9 % | -0,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, crypto | 92 | +0,433 % | 0,091 % | +0,661 % | +0,9 | -0,263 % | -0,6 | +9,3 % | -5,0 % | +0,9 | ne tient pas |
| sortie à la clôture du 6e jour, devises | 94 | -0,081 % | 0,009 % | -0,140 % | -3,1 | +0,017 % | +0,2 | -1,7 % | +0,1 % | -1,8 | ne tient pas |
| sortie à la clôture du 6e jour, indices | 292 | -0,155 % | 0,012 % | -0,260 % | -4,4 | -0,068 % | -0,6 | -2,9 % | -1,0 % | -2,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, actions | 241 | -0,059 % | 0,133 % | -0,139 % | -0,2 | -0,333 % | -0,8 | -1,3 % | -4,0 % | +0,0 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, BTCUSD (un des trois meilleurs marchés à la sélection) | 53 | -0,022 % | 0,085 % | -0,156 % | -0,3 | -0,165 % | -0,3 | -2,6 % | -3,3 % | -0,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 2e jour, BTCUSD (un des trois meilleurs marchés à la sélection) | 54 | -0,187 % | 0,087 % | -0,350 % | -1,3 | -0,206 % | -0,6 | -6,1 % | -4,2 % | -0,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 4e jour, BTCUSD (un des trois meilleurs marchés à la sélection) | 54 | -0,295 % | 0,087 % | -0,636 % | -2,4 | -0,026 % | -0,1 | -11,1 % | -0,5 % | -1,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie à la clôture du 4e jour, marchés de la source | 902 | -0,013 % | 0,044 % | -0,015 % | -0,2 | -0,168 % | -1,6 | -0,2 % | -2,1 % | +0,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 4e jour, tous les marchés | 989 | -0,020 % | 0,054 % | -0,036 % | -0,4 | -0,184 % | -1,8 | -0,4 % | -2,3 % | +0,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 4e jour, matières premières | 111 | -0,171 % | 0,057 % | -0,450 % | -2,4 | +0,083 % | +0,2 | -3,8 % | +0,9 % | -0,5 | ne tient pas |
| sortie à la clôture du 4e jour, crypto | 87 | -0,102 % | 0,159 % | -0,255 % | -0,5 | -0,358 % | -0,9 | -2,7 % | -4,0 % | -0,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 4e jour, devises | 249 | -0,004 % | 0,018 % | -0,062 % | -2,0 | +0,026 % | +0,5 | -0,8 % | +0,3 % | +0,3 | ne tient pas |
| sortie à la clôture du 4e jour, indices | 296 | -0,057 % | 0,016 % | -0,102 % | -2,1 | -0,048 % | -0,7 | -1,4 % | -0,8 % | -0,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 4e jour, actions | 246 | +0,105 % | 0,100 % | +0,299 % | +1,1 | -0,693 % | -2,1 | +3,2 % | -6,6 % | +0,6 | ne tient pas |
| sortie à la clôture du 2e jour, marchés de la source | 909 | -0,010 % | 0,045 % | -0,006 % | -0,1 | -0,165 % | -1,9 | -0,1 % | -2,1 % | +0,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 2e jour, tous les marchés | 996 | -0,030 % | 0,055 % | -0,043 % | -0,6 | -0,186 % | -2,2 | -0,5 % | -2,3 % | -0,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 2e jour, matières premières | 112 | -0,020 % | 0,057 % | -0,225 % | -1,0 | +0,129 % | +0,4 | -1,9 % | +1,5 % | +0,2 | ne tient pas |
| sortie à la clôture du 2e jour, crypto | 87 | -0,241 % | 0,159 % | -0,425 % | -0,9 | -0,408 % | -1,1 | -4,5 % | -4,6 % | -0,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 2e jour, devises | 250 | -0,006 % | 0,018 % | -0,043 % | -1,9 | -0,006 % | -0,2 | -0,5 % | -0,1 % | +0,1 | perd même sans frais |
| sortie à la clôture du 2e jour, indices | 296 | +0,027 % | 0,016 % | +0,008 % | +0,1 | +0,003 % | +0,0 | +0,1 % | +0,0 % | +0,9 | positive, sous la barre |
| sortie à la clôture du 2e jour, actions | 251 | -0,053 % | 0,101 % | +0,099 % | +0,6 | -0,746 % | -3,0 | +1,1 % | -7,2 % | -0,2 | ne tient pas |
| sortie à la clôture du 6e jour, marchés de la source | 899 | -0,050 % | 0,044 % | -0,054 % | -0,6 | -0,214 % | -1,9 | -0,6 % | -2,6 % | -0,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, tous les marchés | 986 | -0,061 % | 0,054 % | -0,084 % | -0,9 | -0,222 % | -2,0 | -1,0 % | -2,7 % | -0,4 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, matières premières | 111 | -0,229 % | 0,057 % | -0,566 % | -3,0 | +0,107 % | +0,3 | -4,7 % | +1,2 % | -0,8 | ne tient pas |
| sortie à la clôture du 6e jour, crypto | 87 | -0,173 % | 0,159 % | -0,398 % | -0,8 | -0,313 % | -0,6 | -4,3 % | -3,5 % | -0,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, devises | 246 | -0,014 % | 0,017 % | -0,081 % | -2,6 | +0,029 % | +0,5 | -1,0 % | +0,3 % | +0,2 | ne tient pas |
| sortie à la clôture du 6e jour, indices | 296 | -0,129 % | 0,015 % | -0,167 % | -3,9 | -0,137 % | -2,3 | -2,3 % | -2,3 % | -2,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| sortie à la clôture du 6e jour, actions | 246 | +0,088 % | 0,101 % | +0,297 % | +1,0 | -0,759 % | -2,1 | +3,2 % | -7,2 % | +0,5 | ne tient pas |

### Turtle Soup Plus One

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995), rejoué par Oxfordstrat (https://oxfordstrat.com/?p=5614). Le livre ne donne aucune statistique. Oxfordstrat, 42 contrats à terme, 1980-2011 : note D, la plus basse, pour les deux sorties testées.

Règle codée : jour 1 : nouveau plus bas de 20 jours, l'ancien plus bas datant d'au moins 3 séances, et clôture à ce niveau ou dessous. Jour 2 seulement : achat stop à l'ancien plus bas ; stop un tick sous le plus bas des jours 1 et 2. Miroir à la vente. Un tick est compté 0,01 % du cours (notre conversion). Le livre prend une partie du gain en 2 à 6 bougies puis suit le reste, sans chiffre : sortie à la clôture du 4e jour, celui de l'entrée compris (le milieu, notre choix), puis du 2e et du 6e. Ligne principale, le codage d'Oxfordstrat, le seul testé : stop à 6 ATR(20) du prix d'entrée et sortie au temps. Dernière ligne : le stop du livre, où le plus bas du jour 2 est celui connu au moment de l'ordre ; elle n'est jouée que sur les bougies de 30 minutes, une bougie du jour ne disant pas si le creux du jour 2 précède l'entrée.

Relecture de la source : règles du livre conformes ; Oxfordstrat ne teste que cette version, chiffres dans des images.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| stop à 6 ATR(20), sortie à la clôture du 4e jour, marchés de la source | 1479 | -0,126 % | 0,087 % | -0,308 % | -1,8 | -0,205 % | -0,7 | -2,2 % | -1,2 % | -0,4 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, tous les marchés | 1611 | -0,085 % | 0,086 % | -0,311 % | -1,7 | -0,099 % | -0,4 | -2,2 % | -0,6 % | -0,1 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, matières premières | 262 | +0,151 % | 0,079 % | -0,041 % | -0,1 | +0,109 % | +0,2 | -0,2 % | +0,6 % | +0,8 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, crypto | 132 | +0,375 % | 0,075 % | -0,345 % | -0,3 | +0,817 % | +1,1 | -2,4 % | +6,4 % | +0,8 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, devises | 249 | +0,091 % | 0,008 % | +0,065 % | +0,6 | -0,035 % | -0,3 | +0,4 % | -0,3 % | +1,3 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, indices | 628 | -0,092 % | 0,021 % | -0,203 % | -1,4 | -0,108 % | -0,7 | -1,3 % | -0,7 % | -0,8 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, actions | 340 | -0,562 % | 0,275 % | -1,154 % | -1,7 | -0,582 % | -0,6 | -5,1 % | -3,0 % | -0,6 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, marchés de la source | 1497 | -0,206 % | 0,087 % | -0,267 % | -2,2 | -0,414 % | -2,2 | -1,6 % | -2,5 % | -1,8 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, tous les marchés | 1630 | -0,172 % | 0,086 % | -0,265 % | -2,1 | -0,324 % | -1,9 | -1,6 % | -2,0 % | -1,4 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, matières premières | 264 | -0,162 % | 0,079 % | -0,252 % | -1,2 | -0,313 % | -0,8 | -1,4 % | -1,6 % | -0,7 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, crypto | 133 | +0,210 % | 0,075 % | -0,240 % | -0,3 | +0,460 % | +1,0 | -1,7 % | +3,6 % | +0,7 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, devises | 251 | +0,019 % | 0,008 % | -0,014 % | -0,2 | -0,014 % | -0,2 | -0,1 % | -0,1 % | +0,5 | perd, mangée par les frais |
| stop à 6 ATR(20), clôture du 2e jour, indices | 637 | -0,114 % | 0,021 % | -0,226 % | -2,3 | -0,027 % | -0,3 | -1,5 % | -0,2 % | -1,5 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, actions | 345 | -0,575 % | 0,275 % | -0,593 % | -1,3 | -1,185 % | -2,1 | -2,2 % | -6,1 % | -1,4 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, marchés de la source | 1412 | -0,174 % | 0,089 % | -0,414 % | -2,0 | -0,241 % | -0,7 | -3,1 % | -1,4 % | -0,5 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, tous les marchés | 1540 | -0,172 % | 0,088 % | -0,487 % | -2,1 | -0,127 % | -0,4 | -3,7 % | -0,7 % | -0,4 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, matières premières | 252 | -0,040 % | 0,079 % | -0,486 % | -1,4 | +0,405 % | +0,6 | -2,7 % | +1,9 % | +0,2 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, crypto | 128 | -0,154 % | 0,075 % | -1,479 % | -1,0 | +0,827 % | +0,9 | -9,9 % | +6,4 % | +0,1 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, devises | 235 | +0,045 % | 0,008 % | +0,012 % | +0,1 | -0,137 % | -1,0 | +0,1 % | -1,0 % | +0,7 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, indices | 596 | -0,090 % | 0,021 % | -0,274 % | -1,4 | -0,054 % | -0,3 | -1,7 % | -0,3 % | -0,6 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, actions | 329 | -0,586 % | 0,278 % | -1,017 % | -1,2 | -0,849 % | -0,8 | -5,9 % | -4,2 % | -0,4 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, EURUSD (un des trois meilleurs marchés à la sélection) | 82 | +0,260 % | 0,006 % | +0,392 % | +2,0 | -0,110 % | -0,6 | +2,2 % | -1,0 % | +2,1 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, UK100 (un des trois meilleurs marchés à la sélection) | 72 | +0,090 % | 0,029 % | +0,291 % | +1,3 | -0,424 % | -1,5 | +1,7 % | -2,8 % | +0,5 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, EURUSD (un des trois meilleurs marchés à la sélection) | 88 | +0,181 % | 0,006 % | +0,202 % | +1,3 | +0,009 % | +0,1 | +1,3 % | +0,1 % | +1,8 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| stop à 6 ATR(20), sortie à la clôture du 4e jour, marchés de la source | 2172 | -0,103 % | 0,143 % | -0,379 % | -2,8 | -0,161 % | -0,9 | -2,5 % | -1,0 % | -0,4 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, tous les marchés | 2661 | -0,179 % | 0,209 % | -0,512 % | -2,7 | -0,371 % | -1,7 | -4,3 % | -2,4 % | -0,7 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, matières premières | 268 | -0,173 % | 0,284 % | -0,448 % | -1,4 | -0,657 % | -1,4 | -2,4 % | -4,0 % | -0,5 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, crypto | 489 | -0,516 % | 0,503 % | -1,372 % | -1,4 | -0,976 % | -1,5 | -9,9 % | -6,8 % | -0,7 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, devises | 527 | -0,037 % | 0,017 % | -0,181 % | -2,3 | +0,016 % | +0,2 | -1,1 % | +0,1 % | -0,6 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, indices | 541 | -0,060 % | 0,045 % | -0,229 % | -1,7 | -0,046 % | -0,3 | -1,4 % | -0,3 % | -0,4 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, actions | 836 | -0,150 % | 0,241 % | -0,580 % | -2,3 | -0,188 % | -0,4 | -3,9 % | -1,1 % | -0,0 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, marchés de la source | 2210 | -0,113 % | 0,142 % | -0,313 % | -3,3 | -0,224 % | -1,9 | -2,4 % | -1,5 % | -1,1 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, tous les marchés | 2710 | -0,201 % | 0,209 % | -0,442 % | -3,8 | -0,443 % | -2,6 | -3,8 % | -3,0 % | -1,7 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, matières premières | 271 | -0,083 % | 0,284 % | -0,282 % | -1,2 | -0,607 % | -1,8 | -1,5 % | -3,7 % | -0,4 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, crypto | 500 | -0,589 % | 0,503 % | -1,280 % | -2,0 | -1,065 % | -2,0 | -8,1 % | -7,6 % | -1,3 | perd même sans frais |
| stop à 6 ATR(20), clôture du 2e jour, devises | 532 | -0,021 % | 0,017 % | -0,102 % | -2,2 | +0,006 % | +0,1 | -0,6 % | +0,0 % | -0,6 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, indices | 551 | -0,061 % | 0,045 % | -0,210 % | -2,0 | +0,008 % | +0,1 | -1,3 % | +0,1 % | -0,7 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, actions | 856 | -0,213 % | 0,238 % | -0,524 % | -3,0 | -0,388 % | -1,5 | -4,2 % | -2,4 % | -1,0 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, marchés de la source | 2095 | -0,025 % | 0,143 % | -0,320 % | -1,9 | -0,129 % | -0,5 | -2,3 % | -0,8 % | +0,6 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, tous les marchés | 2565 | -0,169 % | 0,209 % | -0,469 % | -2,1 | -0,498 % | -1,7 | -3,4 % | -3,2 % | -0,3 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, matières premières | 260 | +0,035 % | 0,280 % | -0,357 % | -1,0 | -0,332 % | -0,6 | -1,9 % | -2,0 % | +0,3 | perd, mangée par les frais |
| stop à 6 ATR(20), clôture du 6e jour, crypto | 470 | -0,813 % | 0,502 % | -1,445 % | -1,2 | -1,557 % | -1,8 | -7,0 % | -10,5 % | -0,9 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, devises | 499 | -0,040 % | 0,017 % | -0,181 % | -2,0 | -0,063 % | -0,6 | -1,0 % | -0,4 % | -0,6 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, indices | 526 | -0,071 % | 0,045 % | -0,276 % | -1,6 | -0,081 % | -0,4 | -1,7 % | -0,5 % | -0,4 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, actions | 810 | -0,005 % | 0,242 % | -0,422 % | -1,3 | -0,136 % | -0,2 | -3,4 % | -0,8 % | +0,8 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, AU200 (un des trois meilleurs marchés à la sélection) | 75 | +0,223 % | 0,045 % | +0,341 % | +1,1 | -0,272 % | -1,0 | +2,0 % | -1,9 % | +1,1 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, NFLX (un des trois meilleurs marchés à la sélection) | 71 | +0,031 % | 0,259 % | +0,389 % | +1,1 | -1,583 % | -3,0 | +2,3 % | -9,2 % | +0,3 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, MSFT (un des trois meilleurs marchés à la sélection) | 66 | +0,090 % | 0,103 % | +0,448 % | +1,0 | -0,993 % | -1,6 | +2,4 % | -5,8 % | +0,5 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| stop à 6 ATR(20), sortie à la clôture du 4e jour, marchés de la source | 405 | -0,130 % | 0,087 % | -0,565 % | -1,2 | +0,225 % | +0,5 | -3,1 % | +1,6 % | -0,2 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, tous les marchés | 450 | -0,046 % | 0,088 % | -0,416 % | -1,0 | +0,177 % | +0,5 | -2,3 % | +1,3 % | +0,1 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, matières premières | 57 | +0,523 % | 0,099 % | -0,252 % | -0,3 | +1,284 % | +1,0 | -1,1 % | +7,9 % | +1,0 | trop peu de trades |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, crypto | 45 | +0,715 % | 0,097 % | +1,024 % | +0,7 | -0,212 % | -0,2 | +6,7 % | -2,1 % | +1,0 | trop peu de trades |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, devises | 65 | -0,032 % | 0,050 % | -0,122 % | -1,0 | -0,143 % | -0,5 | -0,9 % | -1,0 % | -0,2 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, indices | 152 | -0,115 % | 0,015 % | -0,242 % | -1,0 | -0,072 % | -0,3 | -1,5 % | -0,5 % | -0,6 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, actions | 131 | -0,481 % | 0,183 % | -1,380 % | -1,0 | +0,212 % | +0,2 | -6,6 % | +1,6 % | -0,4 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, marchés de la source | 412 | -0,173 % | 0,083 % | -0,744 % | -2,6 | +0,482 % | +1,5 | -4,1 % | +3,6 % | -0,7 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, tous les marchés | 458 | -0,125 % | 0,085 % | -0,715 % | -2,7 | +0,532 % | +1,8 | -4,0 % | +4,1 % | -0,5 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, matières premières | 57 | -0,206 % | 0,099 % | -0,054 % | -0,1 | -0,727 % | -0,7 | -0,2 % | -4,4 % | -0,3 | trop peu de trades |
| stop à 6 ATR(20), clôture du 2e jour, crypto | 46 | +0,308 % | 0,096 % | -0,438 % | -0,6 | +0,926 % | +1,5 | -2,9 % | +9,9 % | +0,7 | trop peu de trades |
| stop à 6 ATR(20), clôture du 2e jour, devises | 65 | +0,038 % | 0,047 % | -0,000 % | -0,0 | -0,095 % | -0,4 | -0,0 % | -0,6 % | +0,4 | perd, mangée par les frais |
| stop à 6 ATR(20), clôture du 2e jour, indices | 156 | +0,024 % | 0,015 % | -0,045 % | -0,5 | +0,050 % | +0,3 | -0,3 % | +0,4 % | +0,3 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, actions | 134 | -0,490 % | 0,174 % | -2,373 % | -2,6 | +1,610 % | +2,1 | -11,4 % | +12,3 % | -0,7 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, marchés de la source | 388 | -0,234 % | 0,088 % | -0,880 % | -1,8 | +0,380 % | +0,6 | -4,6 % | +2,6 % | -0,4 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, tous les marchés | 432 | -0,086 % | 0,089 % | -0,633 % | -1,5 | +0,331 % | +0,7 | -3,4 % | +2,3 % | +0,0 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, matières premières | 55 | +0,570 % | 0,103 % | -0,557 % | -0,6 | +1,773 % | +1,2 | -2,3 % | +10,4 % | +0,9 | trop peu de trades |
| stop à 6 ATR(20), clôture du 6e jour, crypto | 44 | +1,221 % | 0,098 % | +1,664 % | +1,2 | -0,070 % | -0,0 | +10,8 % | -0,7 % | +1,4 | trop peu de trades |
| stop à 6 ATR(20), clôture du 6e jour, devises | 63 | -0,111 % | 0,049 % | -0,295 % | -1,4 | -0,097 % | -0,3 | -2,2 % | -0,7 % | -0,6 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, indices | 141 | -0,169 % | 0,015 % | -0,386 % | -1,0 | -0,063 % | -0,2 | -2,2 % | -0,4 % | -0,7 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, actions | 129 | -0,709 % | 0,180 % | -1,953 % | -1,3 | +0,406 % | +0,3 | -9,2 % | +2,9 % | -0,5 | ne tient pas |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| stop à 6 ATR(20), sortie à la clôture du 4e jour, marchés de la source | 403 | -0,120 % | 0,071 % | -0,533 % | -1,1 | +0,238 % | +0,6 | -2,9 % | +1,7 % | -0,2 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, tous les marchés | 448 | -0,036 % | 0,074 % | -0,386 % | -0,9 | +0,188 % | +0,5 | -2,1 % | +1,4 % | +0,1 | ne tient pas |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, matières premières | 57 | +0,523 % | 0,090 % | -0,246 % | -0,3 | +1,296 % | +1,0 | -1,0 % | +7,9 % | +1,0 | trop peu de trades |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, crypto | 45 | +0,715 % | 0,097 % | +1,024 % | +0,7 | -0,212 % | -0,2 | +6,7 % | -2,1 % | +1,0 | trop peu de trades |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, devises | 65 | -0,032 % | 0,025 % | -0,099 % | -0,8 | -0,115 % | -0,4 | -0,8 % | -0,8 % | -0,2 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, indices | 152 | -0,115 % | 0,015 % | -0,242 % | -1,0 | -0,072 % | -0,3 | -1,5 % | -0,5 % | -0,7 | perd même sans frais |
| stop à 6 ATR(20), sortie à la clôture du 4e jour, actions | 129 | -0,454 % | 0,153 % | -1,311 % | -0,9 | +0,232 % | +0,2 | -6,1 % | +1,7 % | -0,4 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, marchés de la source | 410 | -0,161 % | 0,069 % | -0,712 % | -2,5 | +0,493 % | +1,5 | -3,9 % | +3,6 % | -0,6 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, tous les marchés | 456 | -0,114 % | 0,072 % | -0,686 % | -2,7 | +0,542 % | +1,8 | -3,8 % | +4,1 % | -0,4 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, matières premières | 57 | -0,206 % | 0,093 % | -0,047 % | -0,1 | -0,721 % | -0,7 | -0,2 % | -4,4 % | -0,2 | trop peu de trades |
| stop à 6 ATR(20), clôture du 2e jour, crypto | 46 | +0,308 % | 0,096 % | -0,438 % | -0,6 | +0,926 % | +1,5 | -2,9 % | +9,9 % | +0,7 | trop peu de trades |
| stop à 6 ATR(20), clôture du 2e jour, devises | 65 | +0,038 % | 0,023 % | +0,022 % | +0,3 | -0,070 % | -0,3 | +0,2 % | -0,5 % | +0,4 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, indices | 156 | +0,024 % | 0,015 % | -0,044 % | -0,5 | +0,050 % | +0,3 | -0,3 % | +0,4 % | +0,3 | ne tient pas |
| stop à 6 ATR(20), clôture du 2e jour, actions | 132 | -0,457 % | 0,145 % | -2,326 % | -2,5 | +1,629 % | +2,1 | -10,9 % | +12,4 % | -0,7 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, marchés de la source | 386 | -0,214 % | 0,070 % | -0,833 % | -1,7 | +0,394 % | +0,7 | -4,3 % | +2,7 % | -0,4 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, tous les marchés | 430 | -0,067 % | 0,073 % | -0,588 % | -1,4 | +0,343 % | +0,7 | -3,1 % | +2,4 % | +0,1 | ne tient pas |
| stop à 6 ATR(20), clôture du 6e jour, matières premières | 55 | +0,570 % | 0,095 % | -0,550 % | -0,5 | +1,782 % | +1,2 | -2,3 % | +10,4 % | +0,9 | trop peu de trades |
| stop à 6 ATR(20), clôture du 6e jour, crypto | 44 | +1,221 % | 0,098 % | +1,664 % | +1,2 | -0,070 % | -0,0 | +10,8 % | -0,7 % | +1,4 | trop peu de trades |
| stop à 6 ATR(20), clôture du 6e jour, devises | 63 | -0,111 % | 0,024 % | -0,271 % | -1,3 | -0,073 % | -0,3 | -2,0 % | -0,5 % | -0,6 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, indices | 141 | -0,169 % | 0,015 % | -0,386 % | -1,0 | -0,063 % | -0,2 | -2,1 % | -0,4 % | -0,7 | perd même sans frais |
| stop à 6 ATR(20), clôture du 6e jour, actions | 127 | -0,654 % | 0,144 % | -1,844 % | -1,2 | +0,432 % | +0,3 | -8,4 % | +3,1 % | -0,5 | ne tient pas |
| stop du livre, clôture du 4e jour (30 minutes seulement), marchés de la source | 399 | -0,289 % | 0,069 % | -0,728 % | -2,8 | +0,161 % | +0,5 | -3,9 % | +1,2 % | -1,3 | ne tient pas |
| stop du livre, clôture du 4e jour (30 minutes seulement), tous les marchés | 445 | -0,241 % | 0,072 % | -0,652 % | -2,5 | +0,136 % | +0,5 | -3,5 % | +1,0 % | -1,1 | ne tient pas |
| stop du livre, clôture du 4e jour (30 minutes seulement), matières premières | 55 | -0,047 % | 0,090 % | -0,050 % | -0,1 | -0,339 % | -0,3 | -0,2 % | -2,0 % | +0,1 | trop peu de trades |
| stop du livre, clôture du 4e jour (30 minutes seulement), crypto | 46 | +0,180 % | 0,096 % | +0,065 % | +0,1 | -0,050 % | -0,1 | +0,4 % | -0,5 % | +0,3 | trop peu de trades |
| stop du livre, clôture du 4e jour (30 minutes seulement), devises | 59 | -0,091 % | 0,016 % | -0,131 % | -1,8 | -0,125 % | -0,6 | -0,9 % | -0,8 % | -0,9 | perd même sans frais |
| stop du livre, clôture du 4e jour (30 minutes seulement), indices | 155 | -0,095 % | 0,014 % | -0,143 % | -1,2 | -0,135 % | -0,6 | -0,9 % | -1,1 % | -1,0 | perd même sans frais |
| stop du livre, clôture du 4e jour (30 minutes seulement), actions | 130 | -0,714 % | 0,149 % | -2,130 % | -2,5 | +0,755 % | +1,1 | -9,9 % | +5,7 % | -1,2 | ne tient pas |

### Points pivots

Source : BabyPips (School of Pipsology) ; formules de StockCharts ChartSchool (https://www.babypips.com/learn/forex/range-trading-with-pivot-points). Aucun test dans les sources : des niveaux « qui peuvent servir » de support et de résistance.

Règle codée : classique ajouté, règles lues en ligne le 15 décembre 2026. Pivot P = (plus haut + plus bas + clôture de la veille) / 3 ; R1 = 2P - plus bas ; S1 = 2P - plus haut ; R2 = P + amplitude ; S2 = P - amplitude (StockCharts). Ligne principale, le jeu de la plage de BabyPips : vente à cours limité sur R1 avec stop à R2, achat sur S1 avec stop à S2 (son stop « prudent »), objectif au pivot. Seconde règle, la cassure (https://www.babypips.com/learn/forex/playing-the-breaks-with-pivot-points) : une bougie de 30 minutes clôture au-delà de R1 (ou de S1), entrée à cette clôture, objectif au niveau suivant (R2 ou S2). Nos choix, que la source laisse libres : une entrée par journée ; pour la plage, seulement si la journée ouvre entre S1 et R1 ; pour la cassure, stop au pivot (la source dit « au-delà du niveau cassé ») ; tout est fermé à la fin de la journée, aucune entrée dans la dernière bougie. Veille : la séance au comptant pour un indice ou une action (les plateformes prennent d'ordinaire la journée entière du contrat), la journée de 18 h (17 h pour les devises) à New York pour le reste. Le simple biais « acheteur au-dessus du pivot » n'est pas une règle complète et n'est pas joué.

Relecture de la source : formules et conseils lus sur les pages ; BabyPips les donne comme des possibilités, sans test.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| plage : vente sur R1, achat sur S1, objectif au pivot, marchés de la source | 4914 | -0,018 % | 0,013 % | -0,031 % | -3,1 | -0,030 % | -2,2 | -4,8 % | -4,6 % | -2,0 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, tous les marchés | 11896 | -0,058 % | 0,077 % | -0,121 % | -5,9 | -0,170 % | -5,8 | -19,6 % | -27,5 % | -3,3 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, matières premières | 2252 | -0,032 % | 0,080 % | -0,105 % | -3,0 | -0,132 % | -1,6 | -20,3 % | -24,9 % | -0,7 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, crypto | 1533 | -0,130 % | 0,103 % | -0,238 % | -3,9 | -0,254 % | -2,9 | -61,8 % | -67,0 % | -2,6 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, devises | 1686 | -0,011 % | 0,012 % | -0,026 % | -3,0 | -0,022 % | -2,0 | -5,0 % | -4,1 % | -1,5 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, indices | 3228 | -0,021 % | 0,014 % | -0,034 % | -2,4 | -0,034 % | -1,7 | -4,7 % | -4,8 % | -1,7 | perd même sans frais |
| plage : vente sur R1, achat sur S1, objectif au pivot, actions | 3197 | -0,104 % | 0,160 % | -0,212 % | -3,6 | -0,379 % | -5,2 | -29,2 % | -50,4 % | -2,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, marchés de la source | 5058 | -0,001 % | 0,013 % | -0,010 % | -1,2 | -0,025 % | -2,0 | -1,5 % | -4,0 % | -0,3 | perd même sans frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, tous les marchés | 11715 | +0,013 % | 0,075 % | -0,067 % | -4,0 | -0,054 % | -2,4 | -10,6 % | -8,8 % | +0,8 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, matières premières | 2077 | +0,039 % | 0,080 % | -0,034 % | -1,0 | -0,061 % | -0,9 | -5,9 % | -10,8 % | +1,1 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, crypto | 1385 | +0,031 % | 0,104 % | -0,109 % | -1,9 | -0,024 % | -0,3 | -25,8 % | -5,6 % | +0,7 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, devises | 1525 | +0,001 % | 0,012 % | -0,010 % | -1,3 | -0,016 % | -1,5 | -1,8 % | -2,7 % | +0,1 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, indices | 3533 | -0,002 % | 0,014 % | -0,010 % | -0,9 | -0,029 % | -1,7 | -1,4 % | -4,5 % | -0,3 | perd même sans frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, actions | 3195 | +0,011 % | 0,156 % | -0,162 % | -3,6 | -0,109 % | -2,0 | -21,8 % | -15,2 % | +0,2 | perd, mangée par les frais |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, DE40 (un des trois meilleurs marchés à la sélection) | 447 | +0,013 % | 0,007 % | +0,037 % | +1,8 | -0,056 % | -1,5 | +5,5 % | -8,8 % | +0,7 | ne tient pas |
| cassure : clôture au-delà de R1 ou de S1, objectif à R2 ou S2, RTY (un des trois meilleurs marchés à la sélection) | 445 | +0,039 % | 0,021 % | +0,034 % | +1,1 | -0,015 % | -0,4 | +5,0 % | -2,4 % | +1,7 | ne tient pas |
| plage : vente sur R1, achat sur S1, objectif au pivot, UK100 (un des trois meilleurs marchés à la sélection) | 422 | +0,015 % | 0,013 % | +0,010 % | +0,6 | -0,014 % | -0,4 | +1,4 % | -2,1 % | +1,2 | ne tient pas |

### Jour extérieur de Larry Williams

Source : Larry Williams (Long-Term Secrets to Short-Term Trading), résumé par Options Trading IQ (https://optionstradingiq.com/long-term-secrets-to-short-term-trading/). Williams tient pour haussière cette figure que les manuels disent baissière ; la page ne donne aucun chiffre.

Règle codée : classique ajouté, règle lue en ligne le 15 décembre 2026. Jour extérieur : plus haut au-dessus de celui de la veille, plus bas dessous, et clôture sous le plus bas de la veille. Si le lendemain ouvre sous cette clôture et n'est pas un jeudi : achat à l'ouverture ; sortie à la première ouverture où le trade gagne. La page ne donne pas le montant du stop en argent de Williams : 0,67 % du cours, soit les 80 points de DAX qu'Unger emploie pour l'Oops du même auteur, rapportés à un DAX à 12 000 (notre choix ; sans stop, une position perdante resterait ouverte jusqu'à redevenir gagnante). Seconde ligne, la règle retenue de mémoire : achat à l'ouverture suivante, sans condition d'ouverture ni de jour. Sur les bougies du courtier d'après 2019 environ, l'ouverture de minuit UTC suit la clôture sans pause : la condition d'ouverture plus basse n'y veut presque rien dire, seule la mesure sur les bougies de séance compte pour la première ligne. Le livre n'a pas été ouvert.

Relecture de la source : règle lue dans un résumé du livre, sans chiffre ; le pourcentage de gagnants annoncé par Williams n'a pas été retrouvé en ligne.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ouverture sous la clôture, sauf le jeudi, marchés de la source | 309 | +0,106 % | 0,020 % | +0,023 % | +0,2 | +0,137 % | +1,1 | +0,1 % | +0,5 % | +0,9 | positive, sous la barre |
| ouverture sous la clôture, sauf le jeudi, tous les marchés | 700 | +0,061 % | 0,043 % | +0,010 % | +0,1 | -0,004 % | -0,1 | +0,0 % | -0,0 % | +0,6 | ne tient pas |
| ouverture sous la clôture, sauf le jeudi, matières premières | 130 | -0,015 % | 0,072 % | -0,082 % | -0,7 | -0,123 % | -0,7 | -0,2 % | -0,4 % | -0,4 | perd même sans frais |
| ouverture sous la clôture, sauf le jeudi, crypto | 79 | +0,141 % | 0,075 % | +0,004 % | +0,0 | +0,102 % | +0,4 | +0,0 % | +0,5 % | +0,5 | positive, sous la barre |
| ouverture sous la clôture, sauf le jeudi, devises | 104 | -0,014 % | 0,008 % | -0,044 % | -0,7 | -0,020 % | -0,3 | -0,1 % | -0,1 % | -0,3 | perd même sans frais |
| ouverture sous la clôture, sauf le jeudi, actions | 78 | +0,033 % | 0,101 % | +0,243 % | +0,6 | -0,374 % | -1,9 | +0,4 % | -1,0 % | -0,3 | ne tient pas |
| sans condition d'ouverture ni de jour, marchés de la source | 834 | +0,084 % | 0,020 % | +0,008 % | +0,1 | +0,111 % | +1,4 | +0,1 % | +1,1 % | +1,1 | positive, sous la barre |
| sans condition d'ouverture ni de jour, tous les marchés | 1935 | +0,050 % | 0,044 % | -0,023 % | -0,6 | +0,017 % | +0,3 | -0,2 % | +0,2 % | +0,5 | ne tient pas |
| sans condition d'ouverture ni de jour, matières premières | 376 | -0,004 % | 0,075 % | -0,094 % | -1,3 | -0,075 % | -0,5 | -0,7 % | -0,6 % | -0,4 | perd même sans frais |
| sans condition d'ouverture ni de jour, crypto | 189 | +0,157 % | 0,074 % | +0,114 % | +0,6 | +0,010 % | +0,1 | +1,2 % | +0,1 % | +0,8 | positive, sous la barre |
| sans condition d'ouverture ni de jour, devises | 292 | +0,006 % | 0,008 % | -0,044 % | -1,1 | +0,038 % | +0,7 | -0,3 % | +0,3 % | +0,2 | ne tient pas |
| sans condition d'ouverture ni de jour, actions | 244 | -0,010 % | 0,096 % | -0,104 % | -0,6 | -0,117 % | -0,5 | -0,7 % | -1,0 % | -0,7 | perd même sans frais |
| sans condition d'ouverture ni de jour, EU50 (un des trois meilleurs marchés à la sélection) | 110 | +0,280 % | 0,049 % | +0,248 % | +2,3 | +0,129 % | +0,8 | +2,2 % | +1,2 % | +2,9 | positive, sous la barre |
| sans condition d'ouverture ni de jour, US30 (un des trois meilleurs marchés à la sélection) | 106 | +0,156 % | 0,004 % | +0,102 % | +0,9 | +0,180 % | +1,6 | +0,8 % | +1,8 % | +1,6 | positive, sous la barre |
| sans condition d'ouverture ni de jour, ETHUSD (un des trois meilleurs marchés à la sélection) | 83 | +0,151 % | 0,083 % | +0,151 % | +0,5 | -0,044 % | -0,2 | +1,3 % | -0,5 % | +0,5 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ouverture sous la clôture, sauf le jeudi, marchés de la source | 225 | +0,042 % | 0,047 % | -0,049 % | -0,6 | +0,027 % | +0,2 | -0,1 % | +0,1 % | +0,3 | ne tient pas |
| ouverture sous la clôture, sauf le jeudi, tous les marchés | 753 | +0,076 % | 0,062 % | +0,024 % | +0,4 | -0,042 % | -0,6 | +0,1 % | -0,1 % | +1,2 | ne tient pas |
| ouverture sous la clôture, sauf le jeudi, matières premières | 64 | -0,005 % | 0,065 % | -0,115 % | -0,6 | -0,021 % | -0,1 | -0,3 % | -0,1 % | -0,1 | perd même sans frais |
| ouverture sous la clôture, sauf le jeudi, devises | 231 | -0,006 % | 0,017 % | -0,020 % | -0,4 | -0,062 % | -1,1 | -0,0 % | -0,2 % | -0,3 | perd même sans frais |
| ouverture sous la clôture, sauf le jeudi, actions | 233 | +0,211 % | 0,121 % | +0,189 % | +1,3 | -0,081 % | -0,5 | +0,4 % | -0,2 % | +1,5 | ne tient pas |
| sans condition d'ouverture ni de jour, marchés de la source | 595 | +0,044 % | 0,044 % | -0,004 % | -0,1 | -0,044 % | -0,7 | -0,0 % | -0,3 % | +0,5 | perd, mangée par les frais |
| sans condition d'ouverture ni de jour, tous les marchés | 2075 | -0,010 % | 0,060 % | -0,049 % | -1,5 | -0,139 % | -3,5 | -0,3 % | -1,1 % | -1,3 | perd même sans frais |
| sans condition d'ouverture ni de jour, matières premières | 180 | -0,150 % | 0,065 % | -0,180 % | -1,8 | -0,290 % | -2,5 | -1,2 % | -2,5 % | -2,2 | perd même sans frais |
| sans condition d'ouverture ni de jour, devises | 652 | -0,040 % | 0,017 % | -0,089 % | -2,9 | -0,032 % | -0,8 | -0,7 % | -0,3 % | -1,8 | perd même sans frais |
| sans condition d'ouverture ni de jour, actions | 648 | +0,010 % | 0,117 % | -0,011 % | -0,1 | -0,269 % | -3,3 | -0,1 % | -2,2 % | -0,6 | perd, mangée par les frais |
| sans condition d'ouverture ni de jour, J225 (un des trois meilleurs marchés à la sélection) | 78 | +0,120 % | 0,016 % | +0,162 % | +1,0 | -0,035 % | -0,2 | +1,0 % | -0,3 % | +0,6 | ne tient pas |
| sans condition d'ouverture ni de jour, MU (un des trois meilleurs marchés à la sélection) | 82 | +0,217 % | 0,070 % | +0,242 % | +0,8 | +0,005 % | +0,0 | +1,4 % | +0,0 % | +0,7 | positive, sous la barre |
| sans condition d'ouverture ni de jour, SP35 (un des trois meilleurs marchés à la sélection) | 90 | +0,188 % | 0,082 % | +0,099 % | +0,8 | +0,057 % | +0,3 | +0,8 % | +0,4 % | +1,7 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ouverture sous la clôture, sauf le jeudi, marchés de la source | 61 | -0,130 % | 0,017 % | -0,189 % | -1,6 | -0,094 % | -0,3 | -0,5 % | -0,2 % | -1,2 | trop peu de trades |
| ouverture sous la clôture, sauf le jeudi, tous les marchés | 179 | +0,005 % | 0,065 % | -0,063 % | -0,5 | -0,100 % | -0,4 | -0,2 % | -0,2 % | -0,2 | perd, mangée par les frais |
| ouverture sous la clôture, sauf le jeudi, matières premières | 27 | +0,781 % | 0,085 % | +0,686 % | +1,4 | +0,677 % | +0,5 | +1,9 % | +0,9 % | +1,6 | trop peu de trades |
| ouverture sous la clôture, sauf le jeudi, crypto | 23 | +0,346 % | 0,078 % | +0,241 % | +0,5 | +0,276 % | +0,2 | +1,0 % | +1,0 % | +0,8 | trop peu de trades |
| ouverture sous la clôture, sauf le jeudi, devises | 26 | +0,047 % | 0,050 % | +0,067 % | +0,5 | -0,127 % | -0,8 | +0,2 % | -0,5 % | +0,3 | trop peu de trades |
| ouverture sous la clôture, sauf le jeudi, actions | 42 | -0,511 % | 0,126 % | -0,595 % | -3,3 | -0,798 % | -4,3 | -1,2 % | -1,0 % | -3,3 | trop peu de trades |
| sans condition d'ouverture ni de jour, marchés de la source | 186 | +0,011 % | 0,015 % | -0,012 % | -0,1 | -0,060 % | -0,4 | -0,1 % | -0,4 % | -0,3 | perd, mangée par les frais |
| sans condition d'ouverture ni de jour, tous les marchés | 534 | -0,001 % | 0,063 % | -0,068 % | -1,0 | -0,100 % | -1,0 | -0,5 % | -0,7 % | -0,5 | perd même sans frais |
| sans condition d'ouverture ni de jour, matières premières | 88 | +0,272 % | 0,087 % | +0,275 % | +1,3 | -0,056 % | -0,2 | +2,1 % | -0,4 % | +1,3 | ne tient pas |
| sans condition d'ouverture ni de jour, crypto | 64 | -0,031 % | 0,089 % | -0,092 % | -0,4 | -0,205 % | -0,6 | -0,9 % | -2,5 % | -0,2 | perd même sans frais |
| sans condition d'ouverture ni de jour, devises | 71 | +0,031 % | 0,050 % | -0,056 % | -0,6 | +0,006 % | +0,0 | -0,4 % | +0,1 % | +0,4 | ne tient pas |
| sans condition d'ouverture ni de jour, actions | 125 | -0,212 % | 0,111 % | -0,361 % | -2,5 | -0,227 % | -0,8 | -2,1 % | -0,9 % | -1,8 | perd même sans frais |

### Cassure d'un jour intérieur

Source : script TradingView « Inside Day Breakout Strategy » (waranyutrkm) (https://www.tradingview.com/script/E7jfjUgH-Inside-Day-Breakout-Strategy/). Aucun test dans la source.

Règle codée : classique ajouté, règle lue en ligne le 15 décembre 2026. Jour intérieur : plus haut sous celui de la veille et plus bas au-dessus. Le lendemain seulement : achat stop à son plus haut, vente stop à son plus bas ; le stop est l'autre côté du jour intérieur. L'objectif du script, facultatif, est un multiple non donné de l'ATR du jour : à la place, 1 fois puis 2 fois l'amplitude du jour intérieur, la convention usuelle (de mémoire). Le script peut aussi tout fermer en fin de séance (une option) ; ici pas de sortie au temps : la position tient jusqu'au stop ou à l'objectif. Les deux côtés touchés le même jour : le moteur compte un stop.

Relecture de la source : règle lue sur la page du script ; ses réglages par défaut n'y sont pas donnés.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| objectif à 1 fois l'amplitude, marchés de la source | 7627 | -0,059 % | 0,084 % | -0,184 % | -3,2 | -0,168 % | -2,4 | -6,3 % | -5,0 % | -1,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, matières premières | 1332 | -0,109 % | 0,073 % | -0,154 % | -1,5 | -0,328 % | -2,1 | -4,3 % | -9,2 % | -1,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, crypto | 960 | -0,005 % | 0,075 % | -0,082 % | -0,3 | -0,206 % | -1,3 | -4,3 % | -11,4 % | -0,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, devises | 1114 | -0,026 % | 0,008 % | -0,058 % | -2,2 | -0,048 % | -1,4 | -1,7 % | -1,6 % | -1,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, indices | 2575 | -0,097 % | 0,020 % | -0,119 % | -2,1 | -0,227 % | -3,3 | -3,2 % | -6,0 % | -2,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, actions | 1646 | -0,012 % | 0,250 % | -0,535 % | -2,5 | -0,061 % | -0,3 | -12,5 % | -1,6 % | -0,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, marchés de la source | 6506 | +0,097 % | 0,087 % | -0,066 % | -0,7 | -0,037 % | -0,4 | -2,9 % | -0,9 % | +0,9 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, matières premières | 1162 | +0,001 % | 0,073 % | -0,028 % | -0,2 | -0,323 % | -1,4 | -0,7 % | -7,8 % | -0,1 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, crypto | 822 | +0,240 % | 0,075 % | +0,385 % | +0,9 | -0,304 % | -1,3 | +17,3 % | -14,4 % | +0,8 | ne tient pas |
| objectif à 2 fois l'amplitude, devises | 909 | -0,008 % | 0,008 % | -0,055 % | -1,4 | -0,069 % | -1,4 | -1,4 % | -1,8 % | -0,4 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, indices | 2177 | -0,036 % | 0,020 % | -0,124 % | -1,4 | -0,162 % | -1,7 | -2,8 % | -3,7 % | -1,4 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, actions | 1436 | +0,363 % | 0,255 % | -0,282 % | -0,9 | +0,389 % | +1,3 | -9,8 % | +8,9 % | +1,5 | ne tient pas |
| objectif à 2 fois l'amplitude, TSLA (un des trois meilleurs marchés à la sélection) | 274 | +1,027 % | 0,051 % | +1,015 % | +2,1 | +0,707 % | +0,9 | +22,9 % | +16,6 % | +2,5 | positive, sous la barre |
| objectif à 1 fois l'amplitude, TSLA (un des trois meilleurs marchés à la sélection) | 325 | +0,477 % | 0,051 % | +0,342 % | +1,1 | +0,490 % | +1,2 | +9,1 % | +14,0 % | +1,8 | positive, sous la barre |
| objectif à 2 fois l'amplitude, ETHUSD (un des trois meilleurs marchés à la sélection) | 394 | +0,337 % | 0,082 % | +0,734 % | +1,1 | -0,479 % | -1,4 | +30,1 % | -23,0 % | +0,8 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| objectif à 1 fois l'amplitude, marchés de la source | 12272 | -0,108 % | 0,234 % | -0,322 % | -4,5 | -0,454 % | -7,3 | -14,1 % | -14,5 % | -0,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, matières premières | 1042 | -0,179 % | 0,252 % | -0,526 % | -4,6 | -0,367 % | -2,4 | -11,5 % | -9,1 % | -2,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, crypto | 3209 | -0,183 % | 0,500 % | -0,845 % | -2,8 | -0,662 % | -4,8 | -41,4 % | -31,2 % | +0,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, devises | 2454 | -0,050 % | 0,017 % | -0,093 % | -4,8 | -0,076 % | -2,9 | -2,7 % | -2,3 % | -3,4 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, indices | 2075 | -0,008 % | 0,046 % | -0,075 % | -1,7 | -0,117 % | -1,9 | -1,9 % | -2,9 % | -0,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, actions | 3492 | -0,118 % | 0,248 % | -0,264 % | -2,7 | -0,592 % | -5,0 | -6,7 % | -16,1 % | -1,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, marchés de la source | 10471 | -0,054 % | 0,232 % | -0,324 % | -3,2 | -0,390 % | -4,0 | -13,0 % | -10,6 % | +0,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, matières premières | 897 | -0,262 % | 0,257 % | -0,560 % | -3,2 | -0,630 % | -2,9 | -10,5 % | -13,3 % | -2,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, crypto | 2657 | -0,053 % | 0,501 % | -0,864 % | -1,9 | -0,497 % | -2,2 | -39,5 % | -19,8 % | +1,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, devises | 2088 | -0,033 % | 0,017 % | -0,105 % | -3,6 | -0,065 % | -1,8 | -2,6 % | -1,7 % | -1,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, indices | 1789 | +0,075 % | 0,045 % | -0,061 % | -0,9 | +0,001 % | +0,0 | -1,3 % | +0,0 % | +0,7 | ne tient pas |
| objectif à 2 fois l'amplitude, actions | 3040 | -0,082 % | 0,248 % | -0,270 % | -2,0 | -0,566 % | -3,3 | -5,4 % | -13,3 % | -0,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, MU (un des trois meilleurs marchés à la sélection) | 319 | +0,105 % | 0,070 % | +0,360 % | +1,4 | -0,638 % | -1,6 | +9,3 % | -17,9 % | +0,6 | ne tient pas |
| objectif à 2 fois l'amplitude, J225 (un des trois meilleurs marchés à la sélection) | 259 | +0,294 % | 0,016 % | +0,158 % | +0,9 | +0,263 % | +0,9 | +3,4 % | +5,7 % | +1,3 | positive, sous la barre |
| objectif à 1 fois l'amplitude, J225 (un des trois meilleurs marchés à la sélection) | 313 | +0,171 % | 0,016 % | +0,086 % | +0,8 | +0,171 % | +1,0 | +2,1 % | +5,0 % | +1,4 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| objectif à 1 fois l'amplitude, marchés de la source | 2069 | -0,034 % | 0,093 % | -0,097 % | -1,0 | -0,294 % | -1,5 | -2,8 % | -8,2 % | -0,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, matières premières | 336 | -0,414 % | 0,085 % | -0,154 % | -0,9 | -1,272 % | -2,8 | -4,3 % | -37,5 % | -2,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, crypto | 317 | +0,009 % | 0,105 % | -0,274 % | -1,0 | +0,104 % | +0,3 | -14,3 % | +5,9 % | +0,1 | ne tient pas |
| objectif à 1 fois l'amplitude, devises | 279 | -0,021 % | 0,051 % | -0,079 % | -1,4 | -0,119 % | -2,0 | -2,4 % | -4,0 % | -0,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, indices | 545 | -0,137 % | 0,015 % | -0,138 % | -1,1 | -0,319 % | -2,9 | -3,3 % | -7,0 % | -2,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 1 fois l'amplitude, actions | 592 | +0,247 % | 0,181 % | +0,051 % | +0,2 | +0,011 % | +0,0 | +1,3 % | +0,3 % | +0,8 | positive, sous la barre |
| objectif à 2 fois l'amplitude, marchés de la source | 1784 | +0,025 % | 0,091 % | -0,147 % | -1,0 | -0,092 % | -0,4 | -3,6 % | -2,2 % | -0,4 | perd, mangée par les frais |
| objectif à 2 fois l'amplitude, matières premières | 289 | -0,257 % | 0,085 % | +0,026 % | +0,1 | -1,213 % | -2,0 | +0,6 % | -31,3 % | -1,0 | ne tient pas |
| objectif à 2 fois l'amplitude, crypto | 269 | -0,137 % | 0,104 % | -0,707 % | -2,0 | +0,410 % | +0,7 | -31,7 % | +19,6 % | -0,6 | ne tient pas |
| objectif à 2 fois l'amplitude, devises | 221 | -0,087 % | 0,051 % | -0,203 % | -2,7 | -0,141 % | -1,5 | -5,2 % | -3,4 % | -1,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, indices | 493 | -0,106 % | 0,015 % | -0,157 % | -1,1 | -0,278 % | -2,1 | -3,4 % | -5,6 % | -1,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 2 fois l'amplitude, actions | 512 | +0,442 % | 0,180 % | +0,073 % | +0,2 | +0,538 % | +0,8 | +1,6 % | +10,8 % | +0,8 | positive, sous la barre |
| objectif à 1 fois l'amplitude, TSLA (un des trois meilleurs marchés à la sélection) | 74 | +1,150 % | 0,067 % | +1,746 % | +2,4 | -0,385 % | -0,4 | +43,7 % | -9,9 % | +2,1 | ne tient pas |
| objectif à 2 fois l'amplitude, MSTR (un des trois meilleurs marchés à la sélection) | 60 | +2,785 % | 0,270 % | +3,666 % | +2,1 | -0,060 % | -0,0 | +75,3 % | -1,2 % | +1,9 | ne tient pas |
| objectif à 2 fois l'amplitude, GOLD (un des trois meilleurs marchés à la sélection) | 84 | +0,460 % | 0,018 % | +0,418 % | +1,7 | +0,356 % | +0,6 | +12,7 % | +8,7 % | +1,5 | positive, sous la barre |

### Bougies japonaises avec filtre de tendance

Source : Thomas Bulkowski (ThePatternSite, Encyclopedia of Candlestick Charts) (https://thepatternsite.com/BullEngulfing.html). Avalement haussier : retournement à la hausse dans 63 % des cas, 84e sur 103 figures pour la performance. Marteau (https://thepatternsite.com/Hammer.html) : 60 % des cas, « pas loin du hasard », 65e sur 103.

Règle codée : classique ajouté, définitions lues en ligne le 15 décembre 2026. Avalement haussier (Bulkowski) : une bougie noire puis une bougie blanche qui ouvre sous la clôture de la noire et clôture au-dessus de son ouverture, après une baisse. Son conseil : seulement quand la tendance de fond monte. Ligne principale : la clôture de la bougie noire est sous sa moyenne 10 jours (la baisse) et celle de la blanche au-dessus de la moyenne 200 jours (la tendance de fond) ; achat à la clôture, vente 10 jours plus tard, l'horizon des statistiques de Bulkowski, sans stop. Ensuite : avec un stop au plus bas de la figure (convention usuelle) ; sans la moyenne 200 jours ; le marteau (corps non nul, ombre basse d'au moins 2 fois le corps, ombre haute d'au plus 10 % de la bougie, clôture de la veille sous sa moyenne 10 jours) ; l'avalement baissier, miroir vendu sous la moyenne 200 jours. Bulkowski ne publie pas sa mesure de la tendance : les moyennes 10 et 200 jours et le seuil de 10 % sont des conventions, pas les siennes. Sur un marché coté jour et nuit, l'ouverture colle à la clôture de la veille et « ouvrir sous la clôture » ne tient qu'à un souffle.

Relecture de la source : définitions et pourcentages lus sur les pages ; ses statistiques comptent une clôture au-dessus de la figure, pas un résultat de trade.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, marchés de la source | 176 | +1,731 % | 0,286 % | +2,616 % | +1,8 | -0,142 % | -0,1 | +2,9 % | -0,4 % | -0,5 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, tous les marchés | 821 | +0,654 % | 0,088 % | +0,657 % | +1,1 | -0,142 % | -0,3 | +1,4 % | -0,6 % | -0,8 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, matières premières | 121 | +0,165 % | 0,068 % | +0,130 % | +0,1 | -0,558 % | -0,4 | +0,3 % | -1,5 % | -0,5 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, crypto | 94 | +0,964 % | 0,076 % | +1,151 % | +0,4 | -0,543 % | -0,4 | +5,2 % | -3,4 % | -0,9 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, devises | 125 | +0,068 % | 0,008 % | -0,194 % | -1,0 | +0,117 % | +0,7 | -0,5 % | +0,6 % | +0,3 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, indices | 305 | +0,372 % | 0,019 % | +0,093 % | +0,2 | +0,002 % | +0,0 | +0,2 % | +0,0 % | -0,0 | positive, sous la barre |
| le même, stop au plus bas de la figure, marchés de la source | 186 | +1,011 % | 0,279 % | +2,444 % | +2,2 | -1,065 % | -1,0 | +3,0 % | -3,5 % | -0,7 | ne tient pas |
| le même, stop au plus bas de la figure, tous les marchés | 911 | +0,477 % | 0,084 % | +0,849 % | +2,4 | -0,413 % | -1,2 | +2,3 % | -1,9 % | -0,6 | ne tient pas |
| le même, stop au plus bas de la figure, matières premières | 136 | +0,311 % | 0,069 % | +0,422 % | +0,6 | -0,417 % | -0,4 | +1,1 % | -1,3 % | -0,0 | ne tient pas |
| le même, stop au plus bas de la figure, crypto | 103 | +1,333 % | 0,076 % | +2,747 % | +1,4 | -0,705 % | -0,7 | +13,2 % | -4,9 % | -0,3 | ne tient pas |
| le même, stop au plus bas de la figure, devises | 150 | -0,011 % | 0,008 % | -0,121 % | -1,0 | -0,042 % | -0,3 | -0,4 % | -0,3 % | -0,2 | perd même sans frais |
| le même, stop au plus bas de la figure, indices | 336 | +0,204 % | 0,020 % | +0,114 % | +0,4 | -0,107 % | -0,5 | +0,3 % | -0,6 % | -0,1 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, marchés de la source | 301 | +1,915 % | 0,285 % | +1,610 % | +1,2 | +0,983 % | +0,8 | +4,3 % | +4,4 % | -0,0 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, tous les marchés | 1482 | +0,689 % | 0,090 % | +0,345 % | +0,7 | +0,229 % | +0,5 | +1,8 % | +1,4 % | -0,3 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, matières premières | 270 | +0,146 % | 0,079 % | +0,158 % | +0,2 | -0,696 % | -0,8 | +0,9 % | -4,3 % | -0,7 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, crypto | 197 | +1,292 % | 0,076 % | +0,617 % | +0,4 | +0,570 % | +0,5 | +6,9 % | +6,2 % | +0,3 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, devises | 239 | -0,005 % | 0,008 % | -0,158 % | -1,3 | -0,067 % | -0,5 | -1,0 % | -0,5 % | -0,4 | perd même sans frais |
| avalement haussier sans la moyenne 200 jours, indices | 475 | +0,321 % | 0,019 % | -0,095 % | -0,2 | +0,119 % | +0,4 | -0,4 % | +0,7 % | -0,4 | ne tient pas |
| marteau après une baisse, tendance de fond haussière, marchés de la source | 105 | +1,442 % | 0,237 % | -0,003 % | -0,0 | +1,989 % | +0,8 | +0,2 % | +3,0 % | -0,6 | ne tient pas |
| marteau après une baisse, tendance de fond haussière, tous les marchés | 416 | +1,004 % | 0,088 % | +0,546 % | +0,8 | +0,673 % | +0,8 | +0,8 % | +1,3 % | -0,0 | positive, sous la barre |
| marteau après une baisse, tendance de fond haussière, matières premières | 55 | +1,650 % | 0,081 % | +2,165 % | +1,7 | -0,174 % | -0,1 | +2,4 % | -0,2 % | +1,0 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, crypto | 41 | +2,666 % | 0,076 % | +3,182 % | +0,9 | +1,195 % | +0,4 | +5,1 % | +3,8 % | +0,5 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, devises | 32 | -0,548 % | 0,008 % | -1,249 % | -1,1 | -0,440 % | -1,5 | -0,5 % | -0,9 % | -1,5 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, indices | 183 | +0,457 % | 0,020 % | +0,074 % | +0,2 | +0,212 % | +0,5 | +0,1 % | +0,5 % | +0,4 | positive, sous la barre |
| avalement baissier après une hausse, sous la moyenne 200 jours, marchés de la source | 101 | -3,233 % | 0,238 % | -2,534 % | -1,0 | -4,354 % | -1,7 | -2,4 % | -7,2 % | -0,8 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, tous les marchés | 497 | -0,952 % | 0,085 % | -0,277 % | -0,4 | -2,632 % | -2,4 | -0,6 % | -4,8 % | -0,4 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, matières premières | 127 | -0,778 % | 0,082 % | +0,056 % | +0,1 | -2,612 % | -2,1 | +0,1 % | -8,5 % | -0,1 | ne tient pas |
| avalement baissier après une hausse, sous la moyenne 200 jours, crypto | 58 | -1,144 % | 0,076 % | -0,017 % | -0,0 | -2,196 % | -0,9 | -0,0 % | -8,9 % | -0,5 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, devises | 88 | +0,070 % | 0,008 % | -0,017 % | -0,1 | -0,428 % | -1,0 | -0,0 % | -0,7 % | +0,2 | perd, mangée par les frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, indices | 123 | +0,102 % | 0,023 % | +0,334 % | +0,4 | -1,266 % | -1,1 | +0,5 % | -1,0 % | +1,0 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, AMD (un des trois meilleurs marchés à la sélection) | 52 | +3,391 % | 0,093 % | +3,715 % | +1,7 | +1,358 % | +0,5 | +16,6 % | +5,5 % | +0,5 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, GOLD (un des trois meilleurs marchés à la sélection) | 73 | +0,810 % | 0,011 % | +0,560 % | +1,4 | +0,673 % | +0,6 | +3,9 % | +2,9 % | +1,0 | positive, sous la barre |
| avalement haussier sans la moyenne 200 jours, NATURALGAS (un des trois meilleurs marchés à la sélection) | 66 | +1,390 % | 0,163 % | +1,488 % | +1,0 | +0,184 % | +0,1 | +7,8 % | +1,1 % | +0,7 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, marchés de la source | 325 | +0,907 % | 0,231 % | +0,215 % | +0,4 | +0,518 % | +0,6 | -0,9 % | +1,5 % | -0,5 | positive, sous la barre |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, tous les marchés | 1189 | +0,041 % | 0,209 % | -0,497 % | -1,0 | -0,491 % | -1,0 | -1,7 % | -1,9 % | -1,5 | perd, mangée par les frais |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, matières premières | 129 | +0,132 % | 0,281 % | -0,999 % | -0,9 | +0,753 % | +0,9 | -3,1 % | +2,2 % | -0,3 | ne tient pas |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, crypto | 248 | -1,324 % | 0,497 % | -4,026 % | -1,5 | -1,841 % | -1,2 | -5,2 % | -8,4 % | -1,6 | perd même sans frais |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, devises | 246 | +0,032 % | 0,016 % | -0,061 % | -0,4 | -0,140 % | -0,9 | -0,1 % | -0,5 % | +0,5 | perd, mangée par les frais |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, indices | 241 | +0,240 % | 0,041 % | +0,349 % | +1,2 | -0,543 % | -1,6 | +0,7 % | -2,5 % | -0,2 | ne tient pas |
| le même, stop au plus bas de la figure, marchés de la source | 357 | +0,095 % | 0,230 % | -0,163 % | -0,3 | -0,506 % | -0,8 | -1,4 % | -1,7 % | -1,7 | perd, mangée par les frais |
| le même, stop au plus bas de la figure, tous les marchés | 1296 | +0,026 % | 0,207 % | -0,245 % | -0,8 | -0,489 % | -1,4 | -1,1 % | -2,0 % | -1,4 | perd, mangée par les frais |
| le même, stop au plus bas de la figure, matières premières | 136 | +0,513 % | 0,271 % | -0,444 % | -0,9 | +1,045 % | +2,1 | -1,4 % | +3,3 % | +0,6 | ne tient pas |
| le même, stop au plus bas de la figure, crypto | 269 | -0,347 % | 0,498 % | -1,227 % | -0,8 | -1,167 % | -1,1 | -2,2 % | -5,7 % | -0,9 | perd même sans frais |
| le même, stop au plus bas de la figure, devises | 274 | +0,057 % | 0,016 % | -0,012 % | -0,1 | -0,040 % | -0,4 | -0,0 % | -0,2 % | +1,0 | perd, mangée par les frais |
| le même, stop au plus bas de la figure, indices | 260 | +0,029 % | 0,041 % | +0,094 % | +0,4 | -0,466 % | -2,0 | +0,2 % | -2,3 % | -0,8 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, marchés de la source | 565 | +0,280 % | 0,262 % | -0,560 % | -1,0 | +0,096 % | +0,1 | -5,6 % | +0,4 % | -2,0 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, tous les marchés | 2453 | +0,210 % | 0,246 % | -0,411 % | -0,8 | -0,345 % | -0,7 | -2,6 % | -2,4 % | -1,2 | perd, mangée par les frais |
| avalement haussier sans la moyenne 200 jours, matières premières | 279 | +0,453 % | 0,301 % | +0,055 % | +0,1 | -0,226 % | -0,4 | +0,5 % | -1,6 % | +0,4 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, crypto | 691 | +0,103 % | 0,500 % | -1,287 % | -0,8 | -0,824 % | -0,7 | -3,4 % | -8,5 % | -0,9 | perd, mangée par les frais |
| avalement haussier sans la moyenne 200 jours, devises | 524 | -0,048 % | 0,016 % | -0,297 % | -2,8 | +0,009 % | +0,1 | -1,7 % | +0,1 % | -0,6 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, indices | 394 | +0,470 % | 0,044 % | +0,394 % | +1,0 | -0,295 % | -1,0 | +1,6 % | -1,7 % | +0,5 | ne tient pas |
| marteau après une baisse, tendance de fond haussière, marchés de la source | 212 | +0,035 % | 0,217 % | -0,529 % | -0,5 | -0,460 % | -0,4 | -1,8 % | -0,7 % | -1,4 | perd, mangée par les frais |
| marteau après une baisse, tendance de fond haussière, tous les marchés | 587 | -0,480 % | 0,212 % | -0,566 % | -0,8 | -1,534 % | -1,8 | -1,5 % | -2,7 % | -2,1 | perd même sans frais |
| marteau après une baisse, tendance de fond haussière, matières premières | 40 | -1,720 % | 0,273 % | -2,419 % | -1,3 | -1,969 % | -1,6 | -1,8 % | -2,4 % | -1,8 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, crypto | 123 | -2,633 % | 0,493 % | -2,692 % | -0,7 | -4,102 % | -1,7 | -3,3 % | -9,5 % | -1,7 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, devises | 64 | +0,209 % | 0,015 % | +0,027 % | +0,1 | +0,137 % | +0,6 | +0,0 % | +0,2 % | +1,4 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, indices | 148 | +0,609 % | 0,040 % | +0,398 % | +1,2 | +0,073 % | +0,2 | +0,6 % | +0,2 % | +1,2 | positive, sous la barre |
| avalement baissier après une hausse, sous la moyenne 200 jours, marchés de la source | 187 | +0,518 % | 0,311 % | -0,227 % | -0,2 | +0,869 % | +0,6 | -0,3 % | +1,2 % | +1,9 | ne tient pas |
| avalement baissier après une hausse, sous la moyenne 200 jours, tous les marchés | 1044 | -0,043 % | 0,282 % | -0,393 % | -0,7 | -0,381 % | -0,5 | -0,4 % | -1,1 % | +0,9 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, matières premières | 131 | +0,208 % | 0,326 % | -0,484 % | -0,6 | -0,004 % | -0,0 | -1,2 % | -0,0 % | +0,8 | perd, mangée par les frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, crypto | 365 | -0,267 % | 0,501 % | -0,623 % | -0,3 | -0,869 % | -0,7 | +0,0 % | -4,7 % | +0,1 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, devises | 228 | -0,257 % | 0,017 % | -0,454 % | -2,1 | -0,417 % | -2,4 | -1,2 % | -1,2 % | -1,2 | perd même sans frais |
| avalement baissier après une hausse, sous la moyenne 200 jours, indices | 133 | -0,100 % | 0,051 % | -0,092 % | -0,2 | -0,637 % | -0,8 | -0,2 % | -0,6 % | +0,7 | perd même sans frais |
| avalement haussier sans la moyenne 200 jours, J225 (un des trois meilleurs marchés à la sélection) | 71 | +0,914 % | 0,016 % | +0,901 % | +1,3 | -0,061 % | -0,1 | +5,4 % | -0,4 % | +0,8 | ne tient pas |
| avalement haussier sans la moyenne 200 jours, MSFT (un des trois meilleurs marchés à la sélection) | 43 | +1,624 % | 0,103 % | +0,972 % | +1,2 | +1,869 % | +1,8 | +3,9 % | +5,2 % | +0,8 | positive, sous la barre |
| le même, stop au plus bas de la figure, J225 (un des trois meilleurs marchés à la sélection) | 51 | +0,479 % | 0,016 % | +0,571 % | +1,1 | -0,171 % | -0,2 | +2,1 % | -0,9 % | +0,7 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, marchés de la source | 41 | -1,663 % | 0,143 % | -0,569 % | -0,2 | -4,331 % | -1,3 | -0,9 % | -9,9 % | -1,3 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, tous les marchés | 161 | -0,383 % | 0,071 % | -0,178 % | -0,2 | -1,724 % | -1,4 | -0,4 % | -4,6 % | -1,3 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, matières premières | 20 | +2,797 % | 0,089 % | +1,578 % | +1,2 | +6,166 % | +0,8 | +3,2 % | +6,6 % | +0,5 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, crypto | 25 | -1,477 % | 0,058 % | -1,003 % | -0,4 | -6,768 % | -1,4 | -5,0 % | -18,0 % | -0,9 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, devises | 25 | -0,007 % | 0,062 % | -0,133 % | -0,4 | -0,253 % | -0,8 | -0,3 % | -0,9 % | +0,5 | trop peu de trades |
| avalement haussier après une baisse, tendance de fond haussière, 10 jours, indices | 50 | -0,248 % | 0,016 % | -0,298 % | -0,4 | -0,829 % | -1,3 | -0,4 % | -2,9 % | -1,3 | trop peu de trades |
| le même, stop au plus bas de la figure, marchés de la source | 46 | -1,842 % | 0,139 % | -0,851 % | -0,5 | -3,837 % | -1,9 | -1,4 % | -10,3 % | -2,0 | trop peu de trades |
| le même, stop au plus bas de la figure, tous les marchés | 180 | -0,440 % | 0,070 % | -0,270 % | -0,3 | -1,299 % | -1,6 | -0,6 % | -4,0 % | -1,3 | perd même sans frais |
| le même, stop au plus bas de la figure, matières premières | 21 | +2,304 % | 0,092 % | +0,740 % | +0,5 | +7,662 % | +1,2 | +1,6 % | +8,2 % | +0,9 | trop peu de trades |
| le même, stop au plus bas de la figure, crypto | 26 | -0,789 % | 0,060 % | -0,769 % | -0,4 | -2,417 % | -2,9 | -3,8 % | -7,7 % | -0,6 | trop peu de trades |
| le même, stop au plus bas de la figure, devises | 31 | -0,081 % | 0,058 % | -0,233 % | -0,9 | -0,182 % | -0,9 | -0,7 % | -0,8 % | +0,0 | trop peu de trades |
| le même, stop au plus bas de la figure, indices | 56 | -0,354 % | 0,015 % | -0,001 % | -0,0 | -1,055 % | -2,1 | -0,0 % | -4,1 % | -1,4 | trop peu de trades |
| avalement haussier sans la moyenne 200 jours, marchés de la source | 78 | -0,556 % | 0,179 % | +0,229 % | +0,1 | -2,718 % | -0,9 | +0,6 % | -12,4 % | -1,2 | trop peu de trades |
| avalement haussier sans la moyenne 200 jours, tous les marchés | 343 | -0,070 % | 0,090 % | -0,101 % | -0,2 | -1,174 % | -0,9 | -0,4 % | -6,2 % | -1,2 | perd même sans frais |
| avalement haussier sans la moyenne 200 jours, matières premières | 57 | +1,044 % | 0,092 % | +0,707 % | +0,9 | +0,829 % | +0,2 | +3,7 % | +3,3 % | +0,1 | trop peu de trades |
| avalement haussier sans la moyenne 200 jours, crypto | 75 | -0,813 % | 0,095 % | -1,496 % | -0,9 | -1,561 % | -0,6 | -18,0 % | -22,4 % | -0,6 | perd même sans frais |
| avalement haussier sans la moyenne 200 jours, devises | 58 | -0,069 % | 0,053 % | -0,123 % | -0,6 | -0,438 % | -1,6 | -0,8 % | -3,1 % | -0,6 | trop peu de trades |
| avalement haussier sans la moyenne 200 jours, indices | 75 | +0,329 % | 0,017 % | +0,312 % | +0,7 | -0,526 % | -0,8 | +0,9 % | -2,0 % | -0,7 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, marchés de la source | 21 | +1,736 % | 0,147 % | +4,920 % | +0,6 | -6,020 % | -1,5 | +4,9 % | -6,5 % | -0,2 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, tous les marchés | 97 | +0,163 % | 0,067 % | +0,692 % | +0,3 | -2,082 % | -1,6 | +1,0 % | -3,1 % | -0,6 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, matières premières | 12 | -0,686 % | 0,120 % | +2,006 % | +0,7 | -5,257 % | -0,8 | +2,3 % | -9,3 % | -1,1 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, crypto | 11 | -4,424 % | 0,086 % | -5,238 % | -1,2 | -4,644 % | n. d. | -11,8 % | -4,9 % | -1,3 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, devises | 7 | +0,290 % | 0,048 % | +0,164 % | +0,4 | +0,040 % | n. d. | +0,1 % | +0,0 % | +1,3 | trop peu de trades |
| marteau après une baisse, tendance de fond haussière, indices | 46 | +0,745 % | 0,014 % | +0,278 % | +0,4 | +0,688 % | +1,1 | +0,5 % | +1,5 % | +0,9 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, marchés de la source | 22 | +2,348 % | 0,150 % | +5,255 % | +0,8 | +0,451 % | +0,3 | +3,0 % | +1,0 % | +1,2 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, tous les marchés | 99 | -0,668 % | 0,093 % | -1,807 % | -1,0 | +0,083 % | +0,1 | -2,2 % | +0,2 % | -0,4 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, matières premières | 25 | -2,139 % | 0,092 % | -1,465 % | -0,7 | -2,996 % | -0,9 | -1,8 % | -12,0 % | -1,0 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, crypto | 26 | -2,491 % | 0,102 % | -6,951 % | -1,5 | +3,349 % | +0,8 | -26,1 % | +19,6 % | -0,9 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, devises | 17 | -0,182 % | 0,047 % | -0,423 % | -0,8 | -0,367 % | -0,7 | -0,6 % | -1,0 % | +0,1 | trop peu de trades |
| avalement baissier après une hausse, sous la moyenne 200 jours, indices | 9 | +0,390 % | 0,015 % | -1,006 % | -0,8 | +2,985 % | +1,4 | -0,8 % | +2,4 % | +0,9 | trop peu de trades |

### Trou de 9 h 30 : entrée au milieu du trou, objectif à 4 fois le risque (bougies d'une minute)

Source : Craig Percoco (YouTube, « My SIMPLE 9:30AM Open Scalping Strategy [300 Trade Backtest] »), règles transcrites et rejouées par Trader's Second Brain (https://traderssecondbrain.com/strategies/9-30-open-fair-value-gap-scalp-nasdaq). Trader's Second Brain, contrat Micro Nasdaq-100, trois dernières années : 698 trades (environ 4,5 par semaine), 31 % de gagnants, facteur de profit 1,19, +64 %, pire baisse -15,3 %, gain annuel en recul (+25,5, +21,7 puis +16,9 milliers de dollars). Tient aussi sur Alphabet, Nvidia, Amazon et le Russell 2000 : 5 marchés sur 34.

Règle codée : heure de New York. Après l'ouverture de 9 h 30, le premier trou de trois bougies dans le sens du départ : à la hausse, le bas de la troisième bougie est au-dessus du haut de la première ; à la baisse, le miroir. Ordre à cours limité au milieu du trou, stop au bas de la bougie du milieu (à son haut pour une vente), objectif à 4 fois le risque, un trade par jour. Nos lectures, que la source ne tranche pas : les trois bougies se suivent sans coupure et tiennent entre 9 h 30 et 10 h ; « sens du départ » : la troisième bougie clôture au-dessus (achat) ou au-dessous (vente) de l'ouverture de 9 h 30, un trou dans l'autre sens est ignoré et le suivant attendu ; l'ordre reste posé jusqu'à la fin de la séance ; sans stop ni objectif touché, sortie à la clôture de 16 h. L'invalidation « trou entièrement comblé avant l'entrée » ne peut pas jouer avec un ordre posé d'avance : le cours passe par le milieu avant de combler le trou. Les conditions de la vidéo absentes du test de Trader's Second Brain (niveaux tracés avant 9 h 30, changement de caractère, gestion à la cassure de structure) ne sont pas codées. La source ne dit pas la taille des bougies de son test principal (la vidéo parle de 1 ou 5 minutes ; la page dit seulement que son application rejoue la règle en 1 et 15 minutes) : la règle est jouée en bougies d'une minute et de 5 minutes (deux fiches) ; trois bougies de 15 minutes ne tiennent pas dans la première demi-heure. Le moteur annule un trade dont le stop est à moins de 3 écarts achat-vente : avec un stop d'une seule bougie, des jours sautent. Les jours fériés de la bourse de New York sont retirés, les séances écourtées à 13 h sont jouées comme les autres. US 500, Wall Street 30, Russell 2000 et Nvidia : contrôles.

Relecture de la source : règles, invalidations et tableau par marché relus sur la page de Trader's Second Brain le 15 décembre 2026 ; la vidéo n'a pas été ouverte ; taille des bougies, frais et dates du test non publiés.

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| objectif à 4 fois le risque, marchés de la source | 415 | -0,012 % | 0,007 % | -0,005 % | -0,3 | -0,046 % | -3,4 | -1,0 % | -10,1 % | -1,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 4 fois le risque, tous les marchés | 1815 | -0,010 % | 0,017 % | -0,014 % | -1,5 | -0,050 % | -5,2 | -2,6 % | -9,3 % | -1,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 4 fois le risque, indices | 1587 | -0,003 % | 0,009 % | -0,007 % | -1,0 | -0,021 % | -2,8 | -1,4 % | -4,4 % | -0,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 4 fois le risque, actions | 228 | -0,056 % | 0,071 % | -0,064 % | -1,1 | -0,253 % | -4,3 | -7,3 % | -29,0 % | -1,3 | perd même sans frais |
| objectif à 4 fois le risque, US30 (un des trois meilleurs marchés à la sélection) | 440 | +0,005 % | 0,004 % | -0,001 % | -0,1 | +0,004 % | +0,3 | -0,1 % | +0,8 % | +0,6 | ne tient pas |
| objectif à 4 fois le risque, RTY (un des trois meilleurs marchés à la sélection) | 321 | +0,003 % | 0,020 % | -0,013 % | -0,6 | -0,025 % | -1,2 | -2,0 % | -4,3 % | +0,2 | perd, mangée par les frais |
| objectif à 4 fois le risque, US500 (un des trois meilleurs marchés à la sélection) | 411 | -0,008 % | 0,006 % | -0,012 % | -1,3 | -0,019 % | -2,2 | -2,3 % | -4,0 % | -1,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |

### Trou de 9 h 30 : entrée au milieu du trou, objectif à 4 fois le risque (bougies de 5 minutes)

Source : Craig Percoco (YouTube, « My SIMPLE 9:30AM Open Scalping Strategy [300 Trade Backtest] »), règles transcrites et rejouées par Trader's Second Brain (https://traderssecondbrain.com/strategies/9-30-open-fair-value-gap-scalp-nasdaq). Trader's Second Brain, contrat Micro Nasdaq-100, trois dernières années : 698 trades (environ 4,5 par semaine), 31 % de gagnants, facteur de profit 1,19, +64 %, pire baisse -15,3 %, gain annuel en recul (+25,5, +21,7 puis +16,9 milliers de dollars). Tient aussi sur Alphabet, Nvidia, Amazon et le Russell 2000 : 5 marchés sur 34.

Règle codée : heure de New York. Après l'ouverture de 9 h 30, le premier trou de trois bougies dans le sens du départ : à la hausse, le bas de la troisième bougie est au-dessus du haut de la première ; à la baisse, le miroir. Ordre à cours limité au milieu du trou, stop au bas de la bougie du milieu (à son haut pour une vente), objectif à 4 fois le risque, un trade par jour. Nos lectures, que la source ne tranche pas : les trois bougies se suivent sans coupure et tiennent entre 9 h 30 et 10 h ; « sens du départ » : la troisième bougie clôture au-dessus (achat) ou au-dessous (vente) de l'ouverture de 9 h 30, un trou dans l'autre sens est ignoré et le suivant attendu ; l'ordre reste posé jusqu'à la fin de la séance ; sans stop ni objectif touché, sortie à la clôture de 16 h. L'invalidation « trou entièrement comblé avant l'entrée » ne peut pas jouer avec un ordre posé d'avance : le cours passe par le milieu avant de combler le trou. Les conditions de la vidéo absentes du test de Trader's Second Brain (niveaux tracés avant 9 h 30, changement de caractère, gestion à la cassure de structure) ne sont pas codées. La source ne dit pas la taille des bougies de son test principal (la vidéo parle de 1 ou 5 minutes ; la page dit seulement que son application rejoue la règle en 1 et 15 minutes) : la règle est jouée en bougies d'une minute et de 5 minutes (deux fiches) ; trois bougies de 15 minutes ne tiennent pas dans la première demi-heure. Le moteur annule un trade dont le stop est à moins de 3 écarts achat-vente : avec un stop d'une seule bougie, des jours sautent. Les jours fériés de la bourse de New York sont retirés, les séances écourtées à 13 h sont jouées comme les autres. US 500, Wall Street 30, Russell 2000 et Nvidia : contrôles.

Relecture de la source : règles, invalidations et tableau par marché relus sur la page de Trader's Second Brain le 15 décembre 2026 ; la vidéo n'a pas été ouverte ; taille des bougies, frais et dates du test non publiés.

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| objectif à 4 fois le risque, marchés de la source | 218 | -0,028 % | 0,007 % | -0,016 % | -0,6 | -0,066 % | -1,8 | -1,6 % | -8,2 % | -1,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 4 fois le risque, tous les marchés | 1062 | -0,019 % | 0,019 % | -0,033 % | -1,8 | -0,046 % | -1,8 | -3,5 % | -4,9 % | -1,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 4 fois le risque, indices | 908 | -0,013 % | 0,009 % | -0,018 % | -1,3 | -0,030 % | -1,5 | -2,0 % | -3,6 % | -1,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 4 fois le risque, actions | 154 | -0,054 % | 0,073 % | -0,112 % | -1,5 | -0,170 % | -1,3 | -9,5 % | -10,5 % | -0,8 | perd même sans frais |
| objectif à 4 fois le risque, RTY (un des trois meilleurs marchés à la sélection) | 212 | -0,007 % | 0,020 % | -0,021 % | -0,6 | -0,037 % | -0,9 | -2,1 % | -4,2 % | -0,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 4 fois le risque, US30 (un des trois meilleurs marchés à la sélection) | 235 | -0,007 % | 0,004 % | -0,014 % | -0,7 | -0,004 % | -0,2 | -1,7 % | -0,5 % | -0,4 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| objectif à 4 fois le risque, US500 (un des trois meilleurs marchés à la sélection) | 243 | -0,011 % | 0,006 % | -0,020 % | -1,1 | -0,011 % | -0,4 | -2,4 % | -1,4 % | -0,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |

### Tendance VWAP de Zarattini et Aziz : acheteur au-dessus du VWAP de la séance, vendeur dessous

Source : Carlo Zarattini (Concretum) et Andrew Aziz (Bear Bull Traders), article SSRN 4631351 (2023) (https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/). QQQ, janvier 2018 à septembre 2023, « net de commissions », sans écart achat-vente : +671 %, Sharpe 2,1, pire baisse 9,4 % (le QQQ gardé : +126 %). Réplication publique sur QuantConnect, même période, sans écart : +593 %, Sharpe 1,75, 24 387 ordres, 17 % de gagnants ; son auteur parle d'un Sharpe d'environ 0,7 hors échantillon et d'un coût d'équilibre sous 1 point de base par aller-retour.

Règle codée : séance de 9 h 30 à 16 h, heure de New York (9 h à 17 h 30 pour l'Allemagne 40). VWAP : moyenne du cours typique (haut + bas + clôture) / 3 des bougies de la séance, repartie de zéro à l'ouverture, pesée par le volume. La première bougie est sautée. Ensuite, à chaque clôture de bougie : au-dessus du VWAP, acheteur ; dessous, vendeur ; exécution à l'ouverture de la bougie suivante, position retournée à chaque croisement, sans stop. À la minute, bougies d'une minute, à plat à 15 h 59 (une minute avant la clôture). En bougies de 30 minutes : la même règle, donc bien plus lente, à plat à la clôture. Ce qui s'écarte : l'article n'a pas été lu, la taille des bougies, la minute d'attente et la sortie à 15 h 59 viennent du code de la réplication ; le volume est celui du courtier (un nombre de cotations), pas celui de la bourse, d'où la variante sans pondération ; rien n'est comparable aux chiffres de l'article. Bande morte : un réplicateur n'entre pas tant que le cours est trop près du VWAP, sans publier la distance ; 0,1 % est notre réglage (au-delà, on se place ; dedans, on garde la position). Les jours où la bourse est fermée sont retirés (le courtier cote quand même l'indice) ; les séances écourtées à 13 h, trois par an à New York, sont jouées jusqu'au bout. US 500 et Allemagne 40 : extensions.

Relecture de la source : chiffres conformes aux pages des auteurs ; règle relue dans le code de la réplication QuantConnect le 15 décembre 2026 (une minute, cours typique pesé par le volume, première bougie sautée, exécution à l'ouverture suivante, à plat une minute avant la clôture, pas de bande morte) ; le PDF de l'article n'a pas été lu.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| VWAP pesé par le volume du courtier, marchés de la source | 1972 | +0,000 % | 0,008 % | -0,014 % | -0,9 | +0,004 % | +0,2 | -9,4 % | +2,9 % | -0,1 | ne tient pas |
| VWAP pesé par le volume du courtier, tous les marchés | 6327 | +0,008 % | 0,008 % | +0,001 % | +0,1 | +0,000 % | +0,0 | +0,6 % | +0,1 % | +1,0 | positive, sous la barre |
| sans pondération, marchés de la source | 2009 | -0,003 % | 0,008 % | -0,015 % | -1,1 | -0,001 % | -0,0 | -10,6 % | -0,4 % | -0,3 | perd même sans frais |
| sans pondération, tous les marchés | 6621 | +0,007 % | 0,008 % | -0,000 % | -0,0 | -0,001 % | -0,1 | -0,1 % | -0,7 % | +0,9 | perd, mangée par les frais |
| bande morte de 0,1 % autour du VWAP (notre réglage), marchés de la source | 1260 | +0,007 % | 0,008 % | -0,009 % | -0,4 | +0,015 % | +0,5 | -3,9 % | +6,2 % | +0,3 | ne tient pas |
| bande morte de 0,1 % autour du VWAP (notre réglage), tous les marchés | 3684 | +0,012 % | 0,008 % | +0,003 % | +0,2 | +0,007 % | +0,4 | +1,1 % | +3,1 % | +0,9 | positive, sous la barre |
| VWAP pesé par le volume du courtier, DE40 (un des trois meilleurs marchés à la sélection) | 2473 | +0,013 % | 0,007 % | +0,010 % | +1,1 | -0,003 % | -0,2 | +8,5 % | -2,9 % | +1,4 | ne tient pas |
| bande morte de 0,1 % autour du VWAP (notre réglage), DE40 (un des trois meilleurs marchés à la sélection) | 1329 | +0,016 % | 0,007 % | +0,013 % | +0,8 | +0,001 % | +0,0 | +5,8 % | +0,4 % | +1,0 | positive, sous la barre |
| sans pondération, DE40 (un des trois meilleurs marchés à la sélection) | 2627 | +0,010 % | 0,007 % | +0,006 % | +0,7 | -0,003 % | -0,2 | +5,1 % | -2,4 % | +1,2 | ne tient pas |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| VWAP pesé par le volume du courtier, marchés de la source | 8477 | +0,003 % | 0,008 % | -0,004 % | -1,2 | -0,006 % | -1,2 | -17,0 % | -26,1 % | +0,9 | perd, mangée par les frais |
| VWAP pesé par le volume du courtier, tous les marchés | 27304 | +0,003 % | 0,007 % | -0,004 % | -2,1 | -0,004 % | -1,4 | -19,1 % | -18,8 % | +1,4 | perd, mangée par les frais |
| sans pondération, marchés de la source | 8977 | +0,002 % | 0,008 % | -0,005 % | -1,4 | -0,006 % | -1,3 | -20,3 % | -28,4 % | +0,8 | perd, mangée par les frais |
| sans pondération, tous les marchés | 29006 | +0,002 % | 0,007 % | -0,004 % | -2,2 | -0,004 % | -1,6 | -20,5 % | -22,2 % | +1,3 | perd, mangée par les frais |
| bande morte de 0,1 % autour du VWAP (notre réglage), marchés de la source | 2234 | +0,008 % | 0,008 % | +0,002 % | +0,1 | -0,003 % | -0,2 | +1,8 % | -3,8 % | +0,6 | ne tient pas |
| bande morte de 0,1 % autour du VWAP (notre réglage), tous les marchés | 5804 | +0,009 % | 0,007 % | +0,002 % | +0,2 | +0,003 % | +0,2 | +1,8 % | +3,0 % | +1,1 | positive, sous la barre |
| bande morte de 0,1 % autour du VWAP (notre réglage), US500 (un des trois meilleurs marchés à la sélection) | 1663 | +0,014 % | 0,006 % | +0,006 % | +0,4 | +0,013 % | +0,7 | +4,8 % | +10,1 % | +1,3 | positive, sous la barre |
| bande morte de 0,1 % autour du VWAP (notre réglage), DE40 (un des trois meilleurs marchés à la sélection) | 1907 | +0,006 % | 0,007 % | -0,001 % | -0,1 | +0,003 % | +0,2 | -1,3 % | +2,6 % | +0,5 | ne tient pas |
| VWAP pesé par le volume du courtier, US500 (un des trois meilleurs marchés à la sélection) | 8256 | +0,003 % | 0,006 % | -0,004 % | -1,4 | -0,001 % | -0,4 | -16,4 % | -5,6 % | +1,3 | perd, mangée par les frais |

### Supertrend (ATR 10, multiplicateur 3) : toujours en position, retournée à chaque signal

Source : script TradingView « SuperTrend STRATEGY » de KivancOzbilgic, repris par de nombreuses chaînes YouTube ; test indépendant de Truong Pham (HackerNoon, 7 octobre 2026) (https://hackernoon.com/the-truth-about-tradingviews-supertrend-strategy-after-67-years-of-backtesting). HackerNoon, or, janvier 2020 à septembre 2026, écart payé, nuits non financées. Bougies de 4 heures : 267 trades, facteur de profit 1,97, mais 1,09 en 2020-2021, 1,02 en 2022-2023 et 3,19 depuis 2024 (97 % du gain). Bougies de 15 minutes 1,03, d'une heure 1,11, du jour 0,93 (63 trades, perdant). Le NZD/USD perd de 15 minutes à 4 heures.

Règle codée : deux lignes à 3 ATR(10) de Wilder de part et d'autre du milieu de la bougie, (haut + bas) / 2 ; la ligne basse ne peut que monter tant que la tendance monte, la ligne haute ne peut que descendre tant qu'elle baisse. Une bougie clôture au-dessus de la ligne haute : achat ; sous la ligne basse : vente. Exécution à l'ouverture de la bougie suivante, position retournée à chaque signal, ni stop ni objectif. Ici sur les bougies du jour, où la source perd sur l'or ; l'or est la ligne principale, les 24 autres marchés sont des extensions. Le financement des nuits est compté (la source l'ignore). Ce qui s'écarte : la source joue des cotations Exness, dont la semaine compte une courte bougie du dimanche soir ; nos bougies du jour n'en ont pas. De janvier 2020 à septembre 2026 elle compte 63 trades sur l'or, nous 46.

Relecture de la source : règle et chiffres relus sur HackerNoon le 15 décembre 2026, découpage par période compris.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ATR 10, multiplicateur 3, marchés de la source | 79 | +0,623 % | 0,011 % | -0,166 % | -0,3 | +0,014 % | +0,0 | -1,1 % | +0,1 % | +0,4 | ne tient pas |
| ATR 10, multiplicateur 3, tous les marchés | 1951 | +1,381 % | 0,088 % | +0,795 % | +0,9 | +0,347 % | +0,4 | +12,0 % | +2,5 % | +1,5 | positive, sous la barre |
| ATR 10, multiplicateur 3, matières premières | 323 | +0,536 % | 0,082 % | -0,527 % | -0,6 | +0,401 % | +0,4 | -3,6 % | +2,6 % | +0,5 | ne tient pas |
| ATR 10, multiplicateur 3, crypto | 154 | +7,065 % | 0,077 % | +12,251 % | +1,7 | -0,619 % | -0,3 | +93,1 % | -6,1 % | +1,5 | trop peu de trades |
| ATR 10, multiplicateur 3, devises | 264 | -0,241 % | 0,008 % | -0,886 % | -3,6 | -0,376 % | -1,1 | -6,9 % | -2,5 % | -1,4 | perd même sans frais |
| ATR 10, multiplicateur 3, indices | 754 | -0,476 % | 0,020 % | -1,137 % | -3,1 | -1,117 % | -2,3 | -9,2 % | -8,4 % | -1,3 | perd même sans frais |
| ATR 10, multiplicateur 3, actions | 456 | +4,070 % | 0,255 % | +3,837 % | +1,5 | +2,551 % | +1,2 | +27,8 % | +17,3 % | +1,7 | positive, sous la barre |
| ATR 10, multiplicateur 3, TSLA (un des trois meilleurs marchés à la sélection) | 90 | +4,496 % | 0,052 % | +5,086 % | +1,2 | +1,183 % | +0,3 | +39,8 % | +8,1 % | +1,6 | positive, sous la barre |
| ATR 10, multiplicateur 3, AMD (un des trois meilleurs marchés à la sélection) | 91 | +1,717 % | 0,095 % | +1,980 % | +0,5 | -0,838 % | -0,2 | +15,0 % | -6,4 % | +0,2 | ne tient pas |
| ATR 10, multiplicateur 3, OIL_CRUDE (un des trois meilleurs marchés à la sélection) | 73 | +1,482 % | 0,047 % | +0,764 % | +0,3 | +0,477 % | +0,2 | +4,8 % | +2,7 % | +1,2 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ATR 10, multiplicateur 3, tous les marchés | 3095 | +1,227 % | 0,218 % | +0,495 % | +0,5 | +0,045 % | +0,0 | +16,3 % | +0,3 % | +1,2 | positive, sous la barre |
| ATR 10, multiplicateur 3, matières premières | 270 | +0,545 % | 0,290 % | -0,400 % | -0,4 | -0,779 % | -0,6 | -2,3 % | -4,8 % | +0,3 | perd, mangée par les frais |
| ATR 10, multiplicateur 3, crypto | 562 | +4,975 % | 0,511 % | +4,795 % | +0,7 | +2,419 % | +0,7 | +52,8 % | +20,7 % | +1,6 | positive, sous la barre |
| ATR 10, multiplicateur 3, devises | 583 | -0,222 % | 0,017 % | -0,775 % | -4,3 | -0,711 % | -2,8 | -5,5 % | -4,7 % | -1,4 | perd même sans frais |
| ATR 10, multiplicateur 3, indices | 688 | -0,516 % | 0,044 % | -1,020 % | -2,8 | -1,458 % | -2,8 | -8,5 % | -11,7 % | -1,7 | perd même sans frais |
| ATR 10, multiplicateur 3, actions | 992 | +1,350 % | 0,270 % | +1,147 % | +0,6 | -0,625 % | -0,4 | +19,1 % | -4,5 % | +0,2 | ne tient pas |
| ATR 10, multiplicateur 3, AAPL (un des trois meilleurs marchés à la sélection) | 80 | +2,111 % | 0,093 % | +1,612 % | +1,0 | +0,679 % | +0,4 | +11,0 % | +4,3 % | +0,8 | positive, sous la barre |
| ATR 10, multiplicateur 3, OIL_BRENT (un des trois meilleurs marchés à la sélection) | 75 | +1,283 % | 0,091 % | +1,453 % | +0,6 | -1,387 % | -0,6 | +8,9 % | -9,1 % | +0,8 | ne tient pas |
| ATR 10, multiplicateur 3, BABA (un des trois meilleurs marchés à la sélection) | 93 | +1,612 % | 0,220 % | +0,750 % | +0,4 | +1,086 % | +0,4 | +5,4 % | +9,6 % | +0,8 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ATR 10, multiplicateur 3, marchés de la source | 15 | +1,195 % | 0,017 % | -1,066 % | -0,5 | +6,443 % | n. d. | -6,4 % | +20,6 % | -0,5 | trop peu de trades |
| ATR 10, multiplicateur 3, tous les marchés | 539 | +1,067 % | 0,099 % | +0,475 % | +0,4 | +0,104 % | +0,1 | +3,5 % | +0,7 % | +1,2 | trop peu de trades |
| ATR 10, multiplicateur 3, matières premières | 67 | +1,799 % | 0,095 % | +1,560 % | +0,8 | -0,264 % | -0,2 | +9,0 % | -1,5 % | +0,6 | trop peu de trades |
| ATR 10, multiplicateur 3, crypto | 56 | +2,412 % | 0,113 % | -0,820 % | -0,4 | +6,312 % | +0,8 | -8,2 % | +53,7 % | +0,5 | trop peu de trades |
| ATR 10, multiplicateur 3, devises | 54 | +0,265 % | 0,054 % | -0,001 % | -0,0 | -0,879 % | -1,6 | -0,0 % | -6,2 % | +0,3 | trop peu de trades |
| ATR 10, multiplicateur 3, indices | 194 | -0,440 % | 0,015 % | -1,219 % | -1,6 | -0,455 % | -0,4 | -10,5 % | -3,4 % | -0,2 | trop peu de trades |
| ATR 10, multiplicateur 3, actions | 168 | +2,326 % | 0,206 % | +2,787 % | +1,1 | -0,586 % | -0,2 | +19,0 % | -4,6 % | +1,0 | trop peu de trades |

### Supertrend (ATR 10, multiplicateur 3) sur l'or en bougies de 4 heures

Source : script TradingView « SuperTrend STRATEGY » de KivancOzbilgic, repris par de nombreuses chaînes YouTube ; test indépendant de Truong Pham (HackerNoon, 7 octobre 2026) (https://hackernoon.com/the-truth-about-tradingviews-supertrend-strategy-after-67-years-of-backtesting). HackerNoon, or, janvier 2020 à septembre 2026, écart payé, nuits non financées. Bougies de 4 heures : 267 trades, facteur de profit 1,97, mais 1,09 en 2020-2021, 1,02 en 2022-2023 et 3,19 depuis 2024 (97 % du gain). Bougies de 15 minutes 1,03, d'une heure 1,11, du jour 0,93 (63 trades, perdant). Le NZD/USD perd de 15 minutes à 4 heures.

Règle codée : la même règle que sur les bougies du jour, sur des bougies de 4 heures refaites à partir des bougies de 30 minutes ; l'ordre part à l'ouverture de la première bougie de 30 minutes qui suit. La source ne dit pas comment ses bougies de 4 heures sont calées : calées sur minuit UTC, puis sur 22 h UTC. Nos cours vont de 2024 à 2026, exactement la période où la source trouve tout son gain (facteur de profit 3,19) : seule, cette ligne ne prouve rien. Les trois devises sont des extensions (la source perd sur le NZD/USD, que nous n'avons pas). Le financement des nuits est compté.

Relecture de la source : règle et chiffres relus sur HackerNoon le 15 décembre 2026, découpage par période compris.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| bougies de 4 heures calées sur minuit UTC, marchés de la source | 114 | +0,732 % | 0,012 % | +0,330 % | +1,4 | +1,312 % | +1,4 | +13,7 % | +43,3 % | +2,0 | positive, sous la barre |
| bougies de 4 heures calées sur minuit UTC, tous les marchés | 482 | +0,184 % | 0,010 % | +0,064 % | +0,8 | +0,112 % | +0,6 | +2,6 % | +4,7 % | +1,8 | positive, sous la barre |
| bougies de 4 heures calées sur minuit UTC, devises | 368 | +0,014 % | 0,009 % | -0,028 % | -0,4 | -0,181 % | -1,8 | -1,1 % | -8,1 % | +0,2 | perd, mangée par les frais |
| bougies de 4 heures calées sur 22 h UTC, marchés de la source | 108 | +0,841 % | 0,012 % | +0,374 % | +1,3 | +1,587 % | +1,5 | +14,8 % | +49,0 % | +2,1 | positive, sous la barre |
| bougies de 4 heures calées sur 22 h UTC, tous les marchés | 462 | +0,238 % | 0,010 % | +0,063 % | +0,6 | +0,287 % | +1,3 | +2,6 % | +10,5 % | +2,1 | positive, sous la barre |
| bougies de 4 heures calées sur 22 h UTC, devises | 354 | +0,054 % | 0,009 % | -0,037 % | -0,5 | -0,062 % | -0,6 | -1,5 % | -2,4 % | +0,8 | perd, mangée par les frais |
| bougies de 4 heures calées sur minuit UTC, USDJPY (un des trois meilleurs marchés à la sélection) | 114 | +0,139 % | 0,010 % | +0,130 % | +1,0 | -0,139 % | -0,8 | +4,9 % | -5,8 % | +1,3 | ne tient pas |
| bougies de 4 heures calées sur 22 h UTC, USDJPY (un des trois meilleurs marchés à la sélection) | 118 | +0,149 % | 0,008 % | +0,042 % | +0,3 | +0,073 % | +0,4 | +1,7 % | +2,7 % | +1,4 | positive, sous la barre |
| bougies de 4 heures calées sur minuit UTC, EURUSD (un des trois meilleurs marchés à la sélection) | 120 | +0,028 % | 0,008 % | -0,026 % | -0,2 | -0,143 % | -1,4 | -1,0 % | -6,4 % | +0,1 | perd, mangée par les frais |

### Cassure d'une action meneuse après une consolidation serrée (Qullamaggie)

Source : Kristjan Kullamägi (« Qullamaggie », son site) ; Martin Luk et Mark Minervini (US Investing Championship) ; modèle de Niv Goren (Stonks Capital, 17 février 2025) (https://qullamaggie.com/my-3-timeless-setups-that-have-made-me-tens-of-millions/). Kullamägi, déclaré par lui : 25 à 30 % de gagnants, des gains de 10 à 20 fois le risque. Luk en 2024, selon Financial Wisdom : 104 gagnants, 319 perdants, +15 % contre -3 % en moyenne. Modèle de Stonks Capital, fin 2007 à 2025 : 19 % par an, pire baisse -21 %, 2 382 trades ; il écrit que le stop d'un ATR et la vente partielle au troisième jour « ne marchaient pas » et les a changés.

Règle codée : nos 8 actions seulement : le tri des meilleures actions du marché, auquel ces traders attribuent l'essentiel du gain, n'est pas reproductible. Seule la figure d'entrée est jouée. Préparation, lue à la clôture de la veille sur les bougies du jour. La source dit : hausse de 30 à 100 % en 1 à 3 mois, puis 2 semaines à 2 mois de consolidation ordonnée, creux de plus en plus hauts, amplitude qui se resserre, le long des moyennes 10 et 20 jours qui montent ; elle ne chiffre rien d'autre. Nos seuils : clôture à 30 % au moins au-dessus du plus bas des 63 dernières séances ; le plus haut des 42 dernières séances date de plus de 10 séances (c'est le haut de la consolidation) et vient après ce plus bas (la hausse d'abord, la consolidation ensuite : une action qui remonte d'un trou sous un ancien sommet n'est pas la figure) ; le plus bas des 5 dernières séances est au-dessus de celui des 5 précédentes ; amplitude moyenne des 5 dernières séances sous celle des 20 dernières ; clôture au-dessus des moyennes 10 et 20 jours, toutes deux plus hautes que la veille. Entrée : achat stop au haut de la consolidation, le lendemain. Stop : la source dit le bas du jour, jamais plus loin qu'une amplitude moyenne ; sur une bougie du jour, le bas au moment de l'entrée n'est pas connu, le stop est donc à un ATR(14) sous l'entrée, et une journée de cassure dont le bas est à plus d'un ATR sous l'entrée est comptée stoppée, même si ce bas a précédé l'entrée (le pire cas, comme le moteur) ; les bougies de 30 minutes n'ont pas ce biais. Sortie : la source vend un tiers à la moitié après 3 à 5 jours ; ici la moitié à la clôture du troisième jour après l'entrée, stop du reste remonté au prix d'entrée ; tout est vendu à la première clôture sous la moyenne 10 jours (20 jours en second réglage), dès le jour de l'entrée. En bougies de 30 minutes : achat stop au plus haut de la première heure (la source cite 1, 5 ou 60 minutes) s'il dépasse le haut de la consolidation, sinon à ce dernier, après la première heure ; stop au bas du jour au moment de l'entrée, à un ATR au plus. Filtre de Stonks Capital : seulement si l'US 500 clôture au-dessus de sa moyenne exponentielle 140 jours (bougies du jour supposées). Non codés : la plage d'ouverture de 5 minutes, la variante de Martin Luk (moyennes exponentielles 9, 21 et 50 « qui convergent », sans chiffre).

Relecture de la source : page de Kullamägi relue le 15 décembre 2026 (les 100 000 premiers caractères) : figure, entrée, stop et sortie conformes ; aucun seuil chiffré pour « ordonnée » ou « resserrée » ; compte non audité ; le modèle de Stonks Capital ne publie ni ses seuils ni ses frais.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie sous la moyenne 10 jours, marchés de la source | 63 | +0,151 % | 0,199 % | -0,406 % | -0,3 | +0,168 % | +0,2 | +0,2 % | +0,2 % | -0,7 | trop peu de trades |
| sortie sous la moyenne 20 jours, marchés de la source | 62 | +1,716 % | 0,199 % | +2,998 % | +0,7 | -0,065 % | -0,1 | +4,2 % | -0,1 % | +0,3 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), marchés de la source | 61 | -0,028 % | 0,200 % | -0,406 % | -0,3 | -0,172 % | -0,2 | +0,2 % | -0,2 % | -0,9 | trop peu de trades |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie sous la moyenne 10 jours, marchés de la source | 15 | +1,949 % | 0,077 % | +2,676 % | +1,0 | -1,712 % | n. d. | +2,7 % | -0,9 % | +0,8 | trop peu de trades |
| sortie sous la moyenne 20 jours, marchés de la source | 15 | +1,138 % | 0,078 % | +1,647 % | +1,0 | -1,712 % | n. d. | +1,6 % | -0,9 % | +0,6 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), marchés de la source | 11 | -0,567 % | 0,088 % | -0,329 % | -0,3 | -1,712 % | n. d. | -0,2 % | -0,9 % | -0,7 | trop peu de trades |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie sous la moyenne 10 jours, marchés de la source | 7 | +0,690 % | 0,075 % | +1,275 % | +0,6 | -3,862 % | n. d. | +1,0 % | -1,0 % | +0,2 | trop peu de trades |
| sortie sous la moyenne 20 jours, marchés de la source | 7 | +0,125 % | 0,073 % | +0,604 % | +0,4 | -3,862 % | n. d. | +0,5 % | -1,0 % | +0,0 | trop peu de trades |
| avec le filtre de Stonks Capital (US 500 au-dessus de sa moyenne 140 jours), marchés de la source | 4 | -1,116 % | 0,086 % | -0,393 % | n. d. | -3,862 % | n. d. | -0,2 % | -1,4 % | -1,4 | trop peu de trades |

### Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995) ; version codée différente de Pineify (https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf). Aucun résultat annoncé, ni par le livre ni par Pineify, qui écrit que ses règles n'ont pas été testées.

Règle codée : règle du livre, à l'achat (la vente est le miroir). L'ADX(14) est au-dessus de 30 et monte, la bougie entière au-dessus de la moyenne exponentielle 20 : le marché est « armé ». Première bougie qui touche ensuite la moyenne (bas au niveau de la moyenne ou dessous) : à partir de la bougie suivante, achat stop au plus haut de la bougie précédente, redescendu de bougie en bougie tant qu'il n'est pas servi. Stop au plus bas du repli (du contact à la bougie qui précède l'entrée), objectif au plus haut atteint depuis que l'ADX a passé 30. Stoppé : une seule réentrée, achat stop au prix de la première entrée. Après un trade, il faut un nouvel armement. Nos encodages, là où le livre ne chiffre rien : le sens se lit sur la place de la bougie par rapport à la moyenne ; l'armement tombe si l'ADX repasse sous 30 avant le contact ; l'ordre part le lendemain du contact (dans une bougie, on ne sait pas si le contact précède le dépassement du haut de la veille) ; pas d'ordre tant que le haut de la veille n'est pas sous l'objectif, et si une bougie d'après le contact revoit l'objectif sans que l'ordre ait été servi, ce repli est abandonné ; l'ordre de réentrée est retiré si une bougie clôture sous le creux enfoncé ; le livre « remonte le stop à mesure des gains » sans dire comment : le stop reste fixe ; le nouvel armement est exigé après tout trade, gagnant ou non. Comme dans le moteur, un ordre servi en cours de bougie est compté stoppé si la même bougie descend aussi jusqu'au stop, même quand ce bas a précédé l'entrée : près d'un trade sur cinq sort ainsi dès sa bougie d'entrée, et sur 2024-2026, où les bougies de 30 minutes donnent l'ordre des cours, 16 de ces 35 stops en bougies du jour sont faux. La mesure penche donc du côté de la perte. Seconde version, celle de Pineify, achats seuls : armé quand l'ADX croise 30 à la hausse avec la clôture au-dessus de la moyenne, la moyenne plus haute que trois bougies avant et un plus haut de 20 bougies ; dans les dix bougies, une bougie touche la moyenne et clôture dessus, son haut sous le plus haut atteint depuis l'armement (l'objectif) ; dans les trois suivantes, une clôture au-dessus du haut de cette bougie : achat à l'ouverture suivante, stop au bas de la bougie du contact (la source dit un échelon dessous), sortie à la clôture de la cinquième bougie après celle de l'entrée ; une clôture sous la moyenne, un bas sous celui du contact ou un haut à l'objectif avant l'entrée annulent tout.

Relecture de la source : les six règles du livre relues dans le PDF le 15 décembre 2026 ; la page de Pineify relue en entier (elle ne publie pas de code) ; aucun test publié d'aucune version.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle du livre, achats et ventes, marchés de la source | 801 | -0,447 % | 0,034 % | -0,529 % | -2,4 | -0,672 % | -2,6 | -2,3 % | -3,2 % | -2,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, tous les marchés | 1213 | -0,511 % | 0,090 % | -0,674 % | -2,3 | -0,781 % | -2,4 | -3,5 % | -3,7 % | -3,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, matières premières | 236 | -0,982 % | 0,077 % | -0,858 % | -1,9 | -1,723 % | -2,4 | -4,1 % | -9,1 % | -2,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, crypto | 155 | -0,329 % | 0,075 % | -0,411 % | -0,3 | -0,807 % | -1,0 | -3,7 % | -6,8 % | -1,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, devises | 174 | +0,014 % | 0,008 % | -0,216 % | -1,3 | +0,052 % | +0,3 | -1,0 % | +0,3 % | -0,1 | ne tient pas |
| règle du livre, achats et ventes, indices | 391 | -0,330 % | 0,020 % | -0,465 % | -1,4 | -0,367 % | -1,7 | -1,9 % | -1,5 % | -1,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, actions | 257 | -0,819 % | 0,275 % | -1,397 % | -1,5 | -1,019 % | -1,2 | -5,7 % | -3,9 % | -2,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| version de Pineify, achats seuls, marchés de la source | 18 | -0,379 % | 0,041 % | -0,765 % | -0,7 | -0,223 % | -0,4 | -0,1 % | -0,1 % | -0,8 | trop peu de trades |
| version de Pineify, achats seuls, tous les marchés | 25 | -0,925 % | 0,118 % | -1,225 % | -1,1 | -0,916 % | -1,0 | -0,1 % | -0,2 % | -1,4 | trop peu de trades |
| version de Pineify, achats seuls, matières premières | 5 | -1,723 % | 0,102 % | -1,720 % | -0,7 | -2,515 % | n. d. | -0,3 % | -0,2 % | -0,9 | trop peu de trades |
| version de Pineify, achats seuls, crypto | 1 | +8,098 % | 0,084 % | +8,014 % | n. d. | n. d. % | n. d. | +1,6 % | n. d. % | n. d. | trop peu de trades |
| version de Pineify, achats seuls, indices | 13 | +0,138 % | 0,018 % | +0,190 % | +0,9 | +0,032 % | +0,1 | +0,0 % | +0,0 % | +0,3 | trop peu de trades |
| version de Pineify, achats seuls, actions | 6 | -4,066 % | 0,355 % | -3,810 % | -1,9 | -7,852 % | n. d. | -0,7 % | -0,5 % | -2,3 | trop peu de trades |
| règle du livre, achats et ventes, BTCUSD (un des trois meilleurs marchés à la sélection) | 77 | +0,089 % | 0,068 % | +0,524 % | +0,3 | -1,153 % | -1,3 | +4,6 % | -9,7 % | -0,7 | ne tient pas |
| règle du livre, achats et ventes, US100 (un des trois meilleurs marchés à la sélection) | 56 | -0,306 % | 0,006 % | -0,224 % | -0,4 | -0,749 % | -1,2 | -1,1 % | -3,1 % | -0,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, US500 (un des trois meilleurs marchés à la sélection) | 54 | -0,240 % | 0,008 % | -0,243 % | -0,4 | -0,386 % | -1,0 | -1,1 % | -1,8 % | -0,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle du livre, achats et ventes, marchés de la source | 871 | -0,297 % | 0,085 % | -0,487 % | -3,2 | -0,465 % | -1,8 | -2,1 % | -1,9 % | -2,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, tous les marchés | 1978 | -0,040 % | 0,243 % | -0,157 % | -0,5 | -0,742 % | -2,1 | +1,1 % | -3,9 % | -1,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, matières premières | 184 | -0,643 % | 0,293 % | -1,282 % | -2,6 | -0,734 % | -0,8 | -5,0 % | -3,2 % | -1,6 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, crypto | 512 | +0,836 % | 0,501 % | +1,201 % | +0,8 | -0,500 % | -0,7 | +10,3 % | -4,0 % | +0,3 | ne tient pas |
| règle du livre, achats et ventes, devises | 384 | -0,146 % | 0,017 % | -0,235 % | -2,8 | -0,252 % | -2,6 | -1,1 % | -1,1 % | -2,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, indices | 303 | -0,278 % | 0,046 % | -0,365 % | -1,5 | -0,533 % | -2,3 | -1,3 % | -1,9 % | -1,7 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, actions | 595 | -0,418 % | 0,252 % | -0,363 % | -0,7 | -1,349 % | -2,8 | -1,7 % | -6,7 % | -2,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| version de Pineify, achats seuls, marchés de la source | 17 | -0,881 % | 0,079 % | -1,305 % | -2,1 | -0,702 % | -0,8 | -0,2 % | -0,2 % | -2,0 | trop peu de trades |
| version de Pineify, achats seuls, tous les marchés | 35 | -1,225 % | 0,217 % | -0,872 % | -1,3 | -2,215 % | -1,6 | -0,1 % | -0,5 % | -2,1 | trop peu de trades |
| version de Pineify, achats seuls, matières premières | 5 | -0,753 % | 0,223 % | -3,289 % | n. d. | +0,462 % | +0,3 | -0,4 % | +0,2 % | -0,7 | trop peu de trades |
| version de Pineify, achats seuls, crypto | 4 | -0,539 % | 0,510 % | +2,375 % | n. d. | -2,295 % | -0,3 | +0,2 % | -0,6 % | -0,1 | trop peu de trades |
| version de Pineify, achats seuls, devises | 6 | -0,313 % | 0,020 % | -0,260 % | -0,5 | -0,571 % | n. d. | -0,0 % | -0,1 % | -0,9 | trop peu de trades |
| version de Pineify, achats seuls, indices | 6 | -1,557 % | 0,019 % | -1,376 % | -1,2 | -1,952 % | -1,0 | -0,1 % | -0,4 % | -1,7 | trop peu de trades |
| version de Pineify, achats seuls, actions | 14 | -1,839 % | 0,299 % | -0,791 % | -0,6 | -4,194 % | -2,3 | -0,2 % | -0,7 % | -1,9 | trop peu de trades |
| règle du livre, achats et ventes, LTCUSD (un des trois meilleurs marchés à la sélection) | 69 | +1,992 % | 0,503 % | +1,908 % | +0,9 | +0,546 % | +0,4 | +14,9 % | +4,1 % | +1,1 | positive, sous la barre |
| règle du livre, achats et ventes, NFLX (un des trois meilleurs marchés à la sélection) | 68 | +0,947 % | 0,260 % | +0,949 % | +0,9 | -0,043 % | -0,1 | +4,8 % | -0,3 % | +0,6 | ne tient pas |
| règle du livre, achats et ventes, AMZN (un des trois meilleurs marchés à la sélection) | 56 | +0,236 % | 0,110 % | +0,938 % | +0,7 | -1,510 % | -1,7 | +4,1 % | -8,0 % | +0,2 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle du livre, achats et ventes, marchés de la source | 163 | -0,505 % | 0,051 % | -0,156 % | -0,4 | -1,443 % | -2,2 | -0,5 % | -6,4 % | -1,8 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, tous les marchés | 275 | -0,857 % | 0,100 % | -0,618 % | -1,2 | -1,908 % | -2,8 | -2,3 % | -7,6 % | -2,9 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, matières premières | 58 | -1,718 % | 0,082 % | -1,272 % | -1,5 | -2,892 % | -1,8 | -5,6 % | -17,7 % | -3,0 | trop peu de trades |
| règle du livre, achats et ventes, crypto | 47 | -1,563 % | 0,087 % | -0,976 % | -0,8 | -3,387 % | -2,2 | -7,8 % | -27,0 % | -1,7 | trop peu de trades |
| règle du livre, achats et ventes, devises | 47 | +0,201 % | 0,056 % | +0,476 % | +1,6 | -0,459 % | -2,6 | +2,1 % | -3,3 % | +1,1 | trop peu de trades |
| règle du livre, achats et ventes, indices | 58 | +0,135 % | 0,015 % | +0,408 % | +0,7 | -0,725 % | -0,8 | +1,0 % | -1,8 % | +0,5 | trop peu de trades |
| règle du livre, achats et ventes, actions | 65 | -1,227 % | 0,231 % | -1,337 % | -0,8 | -2,320 % | -1,0 | -4,1 % | -5,0 % | -1,8 | perd même sans frais |
| version de Pineify, achats seuls, marchés de la source | 3 | +0,038 % | 0,029 % | +1,126 % | n. d. | -2,523 % | n. d. | +0,4 % | -0,9 % | n. d. | trop peu de trades |
| version de Pineify, achats seuls, tous les marchés | 4 | -1,564 % | 0,081 % | -1,457 % | n. d. | -2,523 % | n. d. | -0,5 % | -0,7 % | -0,6 | trop peu de trades |
| version de Pineify, achats seuls, matières premières | 1 | -2,341 % | 0,062 % | n. d. % | n. d. | -2,523 % | n. d. | n. d. % | -2,7 % | n. d. | trop peu de trades |
| version de Pineify, achats seuls, indices | 2 | +1,227 % | 0,012 % | +1,126 % | n. d. | n. d. % | n. d. | +0,6 % | n. d. % | n. d. | trop peu de trades |
| version de Pineify, achats seuls, actions | 1 | -6,367 % | 0,236 % | -6,625 % | n. d. | n. d. % | n. d. | -3,3 % | n. d. % | n. d. | trop peu de trades |

### Holy Grail de Linda Raschke : premier repli sur la moyenne 20 quand l'ADX dépasse 30 (bougies de 30 minutes)

Source : Linda Raschke et Laurence Connors (Street Smarts, 1995) ; version codée différente de Pineify (https://thechartist.com.au/wp-content/uploads/2024/12/504/StreetSmarts(LaurenceConnors).pdf). Aucun résultat annoncé, ni par le livre ni par Pineify, qui écrit que ses règles n'ont pas été testées.

Règle codée : règle du livre, à l'achat (la vente est le miroir). L'ADX(14) est au-dessus de 30 et monte, la bougie entière au-dessus de la moyenne exponentielle 20 : le marché est « armé ». Première bougie qui touche ensuite la moyenne (bas au niveau de la moyenne ou dessous) : à partir de la bougie suivante, achat stop au plus haut de la bougie précédente, redescendu de bougie en bougie tant qu'il n'est pas servi. Stop au plus bas du repli (du contact à la bougie qui précède l'entrée), objectif au plus haut atteint depuis que l'ADX a passé 30. Stoppé : une seule réentrée, achat stop au prix de la première entrée. Après un trade, il faut un nouvel armement. Nos encodages, là où le livre ne chiffre rien : le sens se lit sur la place de la bougie par rapport à la moyenne ; l'armement tombe si l'ADX repasse sous 30 avant le contact ; l'ordre part le lendemain du contact (dans une bougie, on ne sait pas si le contact précède le dépassement du haut de la veille) ; pas d'ordre tant que le haut de la veille n'est pas sous l'objectif, et si une bougie d'après le contact revoit l'objectif sans que l'ordre ait été servi, ce repli est abandonné ; l'ordre de réentrée est retiré si une bougie clôture sous le creux enfoncé ; le livre « remonte le stop à mesure des gains » sans dire comment : le stop reste fixe ; le nouvel armement est exigé après tout trade, gagnant ou non. Comme dans le moteur, un ordre servi en cours de bougie est compté stoppé si la même bougie descend aussi jusqu'au stop, même quand ce bas a précédé l'entrée : près d'un trade sur cinq sort ainsi dès sa bougie d'entrée, et sur 2024-2026, où les bougies de 30 minutes donnent l'ordre des cours, 16 de ces 35 stops en bougies du jour sont faux. La mesure penche donc du côté de la perte. Seconde version, celle de Pineify, achats seuls : armé quand l'ADX croise 30 à la hausse avec la clôture au-dessus de la moyenne, la moyenne plus haute que trois bougies avant et un plus haut de 20 bougies ; dans les dix bougies, une bougie touche la moyenne et clôture dessus, son haut sous le plus haut atteint depuis l'armement (l'objectif) ; dans les trois suivantes, une clôture au-dessus du haut de cette bougie : achat à l'ouverture suivante, stop au bas de la bougie du contact (la source dit un échelon dessous), sortie à la clôture de la cinquième bougie après celle de l'entrée ; une clôture sous la moyenne, un bas sous celui du contact ou un haut à l'objectif avant l'entrée annulent tout.

Relecture de la source : les six règles du livre relues dans le PDF le 15 décembre 2026 ; la page de Pineify relue en entier (elle ne publie pas de code) ; aucun test publié d'aucune version.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| règle du livre, achats et ventes, marchés de la source | 4288 | -0,037 % | 0,011 % | -0,049 % | -2,9 | -0,061 % | -3,7 | -5,9 % | -7,7 % | -3,0 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, matières premières | 682 | -0,013 % | 0,012 % | -0,013 % | -0,6 | -0,056 % | -1,3 | -2,8 % | -14,3 % | -0,9 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, devises | 1860 | -0,011 % | 0,008 % | -0,021 % | -3,5 | -0,024 % | -3,8 | -4,4 % | -4,9 % | -2,5 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, indices | 1746 | -0,074 % | 0,014 % | -0,095 % | -2,2 | -0,102 % | -2,8 | -6,9 % | -7,9 % | -2,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| version de Pineify, achats seuls, marchés de la source | 70 | -0,018 % | 0,013 % | -0,038 % | -1,1 | -0,027 % | -0,5 | -0,1 % | -0,1 % | -0,6 | perd même sans frais |
| version de Pineify, achats seuls, matières premières | 12 | -0,083 % | 0,015 % | -0,006 % | -0,1 | -0,556 % | n. d. | -0,0 % | -1,2 % | -1,0 | trop peu de trades |
| version de Pineify, achats seuls, devises | 32 | -0,007 % | 0,009 % | -0,029 % | -1,0 | +0,005 % | +0,3 | -0,1 % | +0,0 % | -0,4 | trop peu de trades |
| version de Pineify, achats seuls, indices | 26 | -0,001 % | 0,017 % | -0,073 % | -0,8 | +0,029 % | +0,2 | -0,1 % | +0,0 % | -0,0 | trop peu de trades |
| règle du livre, achats et ventes, US30 (un des trois meilleurs marchés à la sélection) | 185 | -0,004 % | 0,005 % | -0,011 % | -0,2 | -0,049 % | -0,5 | -0,7 % | -2,9 % | -0,2 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, UK100 (un des trois meilleurs marchés à la sélection) | 238 | -0,005 % | 0,012 % | -0,019 % | -0,4 | -0,033 % | -0,7 | -1,5 % | -2,9 % | -0,1 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| règle du livre, achats et ventes, US100 (un des trois meilleurs marchés à la sélection) | 210 | -0,010 % | 0,008 % | -0,058 % | -0,7 | +0,033 % | +0,2 | -4,2 % | +2,3 % | +0,0 | ne tient pas |

### Ichimoku : sortie du nuage confirmée par les trois signaux

Source : script TradingView « Ichimoku Kinko Hyo: Basic Strategy » ; formules de StockCharts ChartSchool (https://www.tradingview.com/script/XZcsLIEW-Ichimoku-Kinko-Hyo-Basic-Strategy/). Aucun résultat annoncé : ni la page du script ni StockCharts ne publient de test.

Règle codée : classique ajouté. Réglages usuels 9, 26, 52, décalage de 26 (formules de StockCharts, https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/ichimoku-cloud). Tenkan : milieu du plus haut et du plus bas de 9 bougies ; Kijun : de 26 bougies ; le nuage du jour va de la moyenne de Tenkan et Kijun au milieu des 52 bougies, tous deux calculés il y a 26 bougies. Achat quand les trois signaux du script sont haussiers à la clôture : clôture au-dessus du nuage, Tenkan au-dessus de Kijun, clôture au-dessus du cours d'il y a 26 bougies (la « lagging span », qui ne décale rien vers l'avenir) ; vente sur le miroir ; exécution à l'ouverture suivante. Ligne principale, le réglage par défaut du script : la position est gardée jusqu'au signal inverse, qui la retourne. Second réglage, la convention usuelle (de mémoire, sans source fiable) : sortie à l'ouverture qui suit une clôture du mauvais côté de Kijun, et pas d'entrée tant que la clôture est de ce côté. Ce qui s'écarte : le code du script n'a pas pu être lu, seule sa description ; exiger les trois signaux à la fois est notre lecture ; bougies du jour seulement, pas de 4 heures. Devises et crypto, où la méthode est la plus suivie, font la ligne principale.

Relecture de la source : description du script et formules de StockCharts lues en ligne le 15 décembre 2026 ; aucun test publié.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardée jusqu'au signal inverse, marchés de la source | 260 | +4,912 % | 0,035 % | +5,051 % | +1,4 | +1,424 % | +0,7 | +31,9 % | +7,5 % | +1,4 | positive, sous la barre |
| gardée jusqu'au signal inverse, tous les marchés | 1257 | +1,622 % | 0,100 % | +0,764 % | +0,6 | -0,136 % | -0,1 | +6,5 % | -0,6 % | -0,1 | ne tient pas |
| gardée jusqu'au signal inverse, matières premières | 223 | +0,974 % | 0,083 % | -0,857 % | -0,8 | +1,615 % | +0,4 | -4,1 % | +7,1 % | +0,5 | ne tient pas |
| gardée jusqu'au signal inverse, crypto | 98 | +12,223 % | 0,079 % | +15,530 % | +1,4 | +3,873 % | +0,8 | +80,8 % | +22,7 % | +1,3 | trop peu de trades |
| gardée jusqu'au signal inverse, devises | 162 | +0,489 % | 0,008 % | -0,139 % | -0,4 | -0,553 % | -1,4 | -0,6 % | -2,7 % | +1,3 | perd, mangée par les frais |
| gardée jusqu'au signal inverse, indices | 454 | -0,535 % | 0,021 % | -1,808 % | -3,2 | -1,627 % | -2,4 | -8,8 % | -7,2 % | -1,9 | perd même sans frais |
| gardée jusqu'au signal inverse, actions | 320 | +2,460 % | 0,276 % | +3,052 % | +0,8 | -0,628 % | -0,2 | +11,2 % | -3,0 % | -1,1 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), marchés de la source | 636 | +1,422 % | 0,033 % | +1,340 % | +1,7 | +0,536 % | +0,8 | +22,8 % | +6,2 % | +1,6 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), tous les marchés | 2913 | +0,768 % | 0,090 % | +0,417 % | +1,0 | +0,258 % | +0,5 | +7,7 % | +2,9 % | +0,9 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), matières premières | 518 | +0,209 % | 0,081 % | -0,005 % | -0,0 | -0,399 % | -0,6 | -0,0 % | -4,7 % | +0,1 | perd, mangée par les frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), crypto | 237 | +3,804 % | 0,076 % | +4,770 % | +1,8 | +1,316 % | +0,9 | +60,6 % | +18,4 % | +1,6 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), devises | 399 | +0,007 % | 0,008 % | -0,210 % | -1,5 | -0,191 % | -1,3 | -2,4 % | -1,9 % | -0,2 | perd, mangée par les frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), indices | 1086 | -0,230 % | 0,021 % | -0,633 % | -2,4 | -0,568 % | -2,7 | -7,0 % | -6,8 % | -1,7 | perd même sans frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), actions | 673 | +2,193 % | 0,261 % | +1,864 % | +1,2 | +1,406 % | +1,0 | +16,9 % | +14,4 % | +0,9 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), BTCUSD (un des trois meilleurs marchés à la sélection) | 121 | +3,577 % | 0,069 % | +4,639 % | +1,5 | +0,961 % | +0,6 | +60,3 % | +13,7 % | +1,4 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), ETHUSD (un des trois meilleurs marchés à la sélection) | 116 | +4,041 % | 0,083 % | +4,908 % | +1,4 | +1,684 % | +0,9 | +60,9 % | +23,1 % | +1,2 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), TSLA (un des trois meilleurs marchés à la sélection) | 143 | +1,220 % | 0,051 % | +1,917 % | +1,0 | -1,077 % | -0,6 | +22,6 % | -13,2 % | +0,9 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardée jusqu'au signal inverse, marchés de la source | 885 | +3,100 % | 0,257 % | +1,120 % | +0,6 | +2,771 % | +1,0 | +20,2 % | +16,4 % | +1,7 | positive, sous la barre |
| gardée jusqu'au signal inverse, tous les marchés | 2121 | +2,180 % | 0,224 % | +0,928 % | +0,8 | +0,955 % | +0,5 | +14,4 % | +5,0 % | +1,5 | positive, sous la barre |
| gardée jusqu'au signal inverse, matières premières | 205 | +0,919 % | 0,274 % | -0,323 % | -0,3 | -0,458 % | -0,2 | -1,2 % | -2,1 % | +0,9 | perd, mangée par les frais |
| gardée jusqu'au signal inverse, crypto | 433 | +6,805 % | 0,508 % | +5,234 % | +0,9 | +4,779 % | +1,1 | +39,1 % | +30,9 % | +1,8 | trop peu de trades |
| gardée jusqu'au signal inverse, devises | 452 | -0,449 % | 0,017 % | -1,222 % | -6,4 | -0,876 % | -3,5 | -6,8 % | -4,5 % | -2,2 | perd même sans frais |
| gardée jusqu'au signal inverse, indices | 416 | -0,953 % | 0,045 % | -2,201 % | -4,7 | -1,775 % | -2,5 | -11,1 % | -8,5 % | -3,0 | perd même sans frais |
| gardée jusqu'au signal inverse, actions | 615 | +3,396 % | 0,281 % | +3,554 % | +1,1 | -0,085 % | -0,0 | +25,3 % | -0,4 % | +0,5 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), marchés de la source | 2016 | +1,113 % | 0,267 % | +0,448 % | +0,6 | +0,712 % | +0,7 | +11,5 % | +10,4 % | +1,5 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), tous les marchés | 5026 | +0,534 % | 0,221 % | +0,001 % | +0,0 | +0,061 % | +0,1 | +5,4 % | +0,8 % | +0,8 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), matières premières | 501 | +0,218 % | 0,289 % | -0,182 % | -0,4 | -0,618 % | -1,0 | -2,2 % | -7,2 % | +0,4 | perd, mangée par les frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), crypto | 1037 | +2,297 % | 0,504 % | +1,773 % | +0,9 | +1,255 % | +0,8 | +22,5 % | +20,5 % | +1,6 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), devises | 979 | -0,140 % | 0,017 % | -0,355 % | -4,8 | -0,343 % | -3,4 | -4,1 % | -4,1 % | -2,2 | perd même sans frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), indices | 1031 | -0,439 % | 0,045 % | -0,801 % | -3,6 | -0,753 % | -3,3 | -9,7 % | -9,6 % | -2,9 | perd même sans frais |
| sortie sur une clôture du mauvais côté de Kijun (convention), actions | 1478 | +0,531 % | 0,258 % | +0,155 % | +0,3 | -0,329 % | -0,4 | +7,8 % | -3,7 % | -0,4 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), LTCUSD (un des trois meilleurs marchés à la sélection) | 133 | +1,368 % | 0,505 % | +3,573 % | +1,5 | -2,252 % | -1,5 | +44,3 % | -40,4 % | +0,8 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), OIL_BRENT (un des trois meilleurs marchés à la sélection) | 137 | +0,572 % | 0,090 % | +1,169 % | +1,0 | -1,096 % | -1,3 | +11,5 % | -16,1 % | +0,5 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), AAPL (un des trois meilleurs marchés à la sélection) | 109 | +1,117 % | 0,092 % | +0,950 % | +0,9 | -0,036 % | -0,0 | +8,5 % | -0,3 % | +0,1 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| gardée jusqu'au signal inverse, marchés de la source | 73 | +2,793 % | 0,076 % | +1,088 % | +0,3 | +2,337 % | +0,6 | +5,1 % | +12,9 % | +0,6 | trop peu de trades |
| gardée jusqu'au signal inverse, tous les marchés | 326 | +1,820 % | 0,101 % | +0,696 % | +0,4 | +0,642 % | +0,2 | +2,9 % | +3,3 % | -0,1 | trop peu de trades |
| gardée jusqu'au signal inverse, matières premières | 41 | +5,649 % | 0,098 % | +3,702 % | +0,9 | +5,919 % | +0,8 | +13,0 % | +20,5 % | +0,2 | trop peu de trades |
| gardée jusqu'au signal inverse, crypto | 34 | +5,760 % | 0,105 % | +2,284 % | +0,4 | +7,794 % | +0,9 | +13,7 % | +41,5 % | +0,6 | trop peu de trades |
| gardée jusqu'au signal inverse, devises | 39 | +0,206 % | 0,051 % | -0,160 % | -0,2 | -1,074 % | -1,6 | -0,6 % | -6,1 % | +0,1 | trop peu de trades |
| gardée jusqu'au signal inverse, indices | 105 | -0,978 % | 0,015 % | -2,512 % | -1,8 | -1,513 % | -1,6 | -10,2 % | -8,1 % | -1,1 | trop peu de trades |
| gardée jusqu'au signal inverse, actions | 107 | +2,434 % | 0,202 % | +2,327 % | +0,4 | +0,012 % | +0,0 | +9,5 % | +0,1 % | -0,3 | trop peu de trades |
| sortie sur une clôture du mauvais côté de Kijun (convention), marchés de la source | 155 | +1,009 % | 0,078 % | -0,065 % | -0,1 | +2,024 % | +1,1 | -0,7 % | +20,7 % | +0,7 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), tous les marchés | 776 | +0,482 % | 0,093 % | +0,032 % | +0,0 | +0,199 % | +0,3 | +0,3 % | +2,4 % | +0,1 | positive, sous la barre |
| sortie sur une clôture du mauvais côté de Kijun (convention), matières premières | 132 | +0,382 % | 0,084 % | +0,116 % | +0,1 | -0,028 % | -0,0 | +1,2 % | -0,4 % | -0,9 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), crypto | 76 | +2,003 % | 0,106 % | -0,020 % | -0,0 | +5,819 % | +1,3 | -0,3 % | +58,8 % | +0,7 | ne tient pas |
| sortie sur une clôture du mauvais côté de Kijun (convention), devises | 79 | +0,054 % | 0,052 % | -0,117 % | -0,6 | -0,462 % | -1,4 | -1,0 % | -4,7 % | +0,2 | trop peu de trades |
| sortie sur une clôture du mauvais côté de Kijun (convention), indices | 257 | -0,408 % | 0,015 % | -0,692 % | -1,6 | -0,855 % | -2,7 | -6,6 % | -11,9 % | -1,2 | trop peu de trades |
| sortie sur une clôture du mauvais côté de Kijun (convention), actions | 232 | +1,173 % | 0,196 % | +0,809 % | +0,5 | +0,587 % | +0,3 | +7,4 % | +6,7 % | +0,5 | positive, sous la barre |

### Bandes VWAP à contre-pied : retour au VWAP depuis 2 écarts-types

Source : CrossTrade (« VWAP Reversion ») ; TradeZella pour les conventions (https://crosstrade.io/learn/trading-strategies/vwap-reversion). Aucun test publié. CrossTrade donne des attentes, pas des mesures : 55 à 65 % de gagnants avec ses filtres (45 % sans), facteur de profit 1,2 à 1,6, 2 à 5 trades par jour sur le contrat S&P 500.

Règle codée : classique ajouté. VWAP de la séance et ses bandes à 2 écarts-types (écart-type du cours typique autour du VWAP, pesé par le volume). Ligne principale, CrossTrade : une bougie touche la bande basse, sa mèche basse fait plus de deux fois son corps, elle clôture en hausse : achat à l'ouverture suivante, stop à 1 ATR(14) sous le bas de cette bougie, objectif au VWAP ; miroir à la vente. Pas de signal dans la première demi-heure, ni quand l'ADX(14) dépasse 25 ; à plat à 15 h 55. Ce qui s'écarte : la bougie doit aussi clôturer sous le VWAP (notre garde, pour que l'objectif soit du bon côté) ; l'objectif est le VWAP connu à l'entrée (le moteur ne déplace pas un objectif), plus une sortie à la clôture d'une bougie qui a rejoint le VWAP du moment ; les autres filtres de la page (première heure deux fois plus large que d'habitude, annonces économiques, heures conseillées) ne sont pas codés ; à la minute, bougies de 5 minutes (la page ne nomme que les 5 minutes de l'ADX) ; en bougies de 30 minutes la règle est bien plus grossière (une douzaine de bougies par séance, à plat à la clôture) ; volume du courtier, pas celui de la bourse ; ATR et ADX sont calculés sur les bougies de la séance seule, saut de la nuit compris ; en bougies de 30 minutes le stop est plus loin que l'objectif dans 19 trades sur 20 ; les jours fériés de New York sont retirés. Second réglage, les conventions usuelles (de mémoire ; TradeZella en décrit une proche, https://www.tradezella.com/blog/vwap-trading-strategy) : ordre à cours limité sur la bande à 2 écarts-types connue à l'ouverture de la bougie, stop à 3 écarts-types, objectif au VWAP, pas dans la première demi-heure ; « pas les jours de tendance » n'a pas de définition sourcée et n'est pas codé.

Relecture de la source : pages de CrossTrade et de TradeZella lues en ligne le 15 décembre 2026 ; aucune ne publie de test.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, marchés de la source | 257 | -0,009 % | 0,008 % | -0,010 % | -0,5 | -0,035 % | -0,9 | -0,5 % | -1,3 % | -0,5 | perd même sans frais |
| conventions usuelles : ordre sur la bande, stop à 3 écarts-types, marchés de la source | 5053 | -0,012 % | 0,008 % | -0,022 % | -4,6 | -0,015 % | -2,1 | -19,6 % | -12,5 % | -3,0 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, US100 (un des trois meilleurs marchés à la sélection) | 107 | -0,027 % | 0,008 % | -0,005 % | -0,2 | -0,132 % | -1,4 | -0,2 % | -3,7 % | -0,8 | perd même sans frais |
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, US500 (un des trois meilleurs marchés à la sélection) | 150 | +0,004 % | 0,008 % | -0,014 % | -0,6 | +0,022 % | +0,9 | -0,7 % | +1,0 % | +0,2 | ne tient pas |
| conventions usuelles : ordre sur la bande, stop à 3 écarts-types, US100 (un des trois meilleurs marchés à la sélection) | 2495 | -0,012 % | 0,008 % | -0,023 % | -3,8 | -0,014 % | -1,4 | -20,0 % | -11,0 % | -2,3 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, marchés de la source | 399 | -0,017 % | 0,007 % | -0,026 % | -1,6 | -0,017 % | -0,7 | -2,9 % | -1,4 % | -1,3 | perd même sans frais |
| conventions usuelles : ordre sur la bande, stop à 3 écarts-types, marchés de la source | 6152 | -0,010 % | 0,007 % | -0,019 % | -3,6 | -0,013 % | -2,0 | -29,6 % | -19,5 % | -2,4 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, US500 (un des trois meilleurs marchés à la sélection) | 220 | -0,012 % | 0,006 % | -0,020 % | -1,2 | -0,012 % | -0,5 | -2,4 % | -1,2 % | -0,9 | perd même sans frais |
| CrossTrade : bougie de rejet sur la bande, stop à 1 ATR, US100 (un des trois meilleurs marchés à la sélection) | 179 | -0,023 % | 0,007 % | -0,033 % | -1,4 | -0,024 % | -0,6 | -3,4 % | -1,6 % | -1,1 | perd même sans frais |
| conventions usuelles : ordre sur la bande, stop à 3 écarts-types, US100 (un des trois meilleurs marchés à la sélection) | 2890 | -0,010 % | 0,007 % | -0,019 % | -2,9 | -0,015 % | -1,7 | -28,2 % | -21,3 % | -1,9 | perd, stop compté dans la bougie d'entrée : à trancher sur des bougies fines |

### Bitcoin : quatre baisses de suite entre ses moyennes 50 et 100 jours, tenu 7 jours

Source : REKTelligence (lettre Substack), billets de mai 2023, d'octobre 2023 et de février 2025 (https://rektelligence.substack.com/p/4-days-down-for-bitcoin-heres-whats). Comptages sur le BTC/USD depuis 2011, sans frais. Quatre baisses, sous la moyenne 50 jours et au-dessus de la 100 jours : 21 cas, 62 % de gagnants à 7 jours, +7,8 % en moyenne (gagnant moyen +15,9 %, perdant moyen -5,5 %), facteur de profit 4,66. Cinq baisses au plus bas de 10 jours, au-dessus de la moyenne 365 jours : +1,0 % à 7 jours, +1,2 % à 15 et à 30 jours (faible).

Règle codée : quatre clôtures en baisse de suite, la dernière sous la moyenne 50 jours et au-dessus de la moyenne 100 jours : achat à l'ouverture de la bougie suivante, vente 7 jours plus tard (clôture de la septième bougie), sans stop. Second billet : cinq baisses de suite, clôture la plus basse de 10 jours, au-dessus de la moyenne 365 jours, même achat, même vente à 7 jours. La source ne dit pas le type de moyenne : moyenne simple. Une position à la fois par marché : un signal qui tombe pendant une tenue est perdu. Ce billet ne dit pas si la source fait de même ; celui des huit baisses de suite, du même auteur, dit que oui. Elle teste le bitcoin depuis 2011 ; nos cours commencent en 2018. L'ether et les cryptos hors univers sont une extension.

Relecture de la source : relu le 16 décembre 2026 : conditions, achat à l'ouverture suivante, sortie à 7 jours et chiffres conformes pour les deux billets ; ce sont des comptages d'occurrences, sans frais ni période de contrôle, et les tableaux par durée sont dans des images. Le même auteur publie un cas contraire (huit baisses de suite, 4 cas depuis 2011, -9,3 % à 7 jours, sans proposer de vente), trop rare pour être joué : deux cas sur nos cours du bitcoin depuis 2018.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| quatre baisses, sous la moyenne 50 jours, au-dessus de la 100 jours, marchés de la source | 9 | +1,041 % | 0,068 % | -0,744 % | -0,4 | +1,181 % | +0,2 | -0,4 % | +1,8 % | -0,1 | trop peu de trades |
| quatre baisses, sous la moyenne 50 jours, au-dessus de la 100 jours, tous les marchés | 21 | +2,192 % | 0,077 % | +1,697 % | +0,7 | +1,672 % | +0,6 | +1,4 % | +2,8 % | +0,5 | trop peu de trades |
| cinq baisses, plus bas de 10 jours, au-dessus de la moyenne 365 jours, marchés de la source | 14 | +3,915 % | 0,070 % | +7,712 % | +1,3 | +0,187 % | +0,1 | +9,3 % | +0,4 % | +1,1 | trop peu de trades |
| cinq baisses, plus bas de 10 jours, au-dessus de la moyenne 365 jours, tous les marchés | 22 | +3,702 % | 0,075 % | +6,261 % | +1,4 | +0,637 % | +0,3 | +6,3 % | +1,0 % | +1,1 | trop peu de trades |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| quatre baisses, sous la moyenne 50 jours, au-dessus de la 100 jours, tous les marchés | 78 | +0,519 % | 0,502 % | -0,223 % | -0,1 | -0,479 % | -0,4 | -0,3 % | -0,7 % | +0,1 | trop peu de trades |
| cinq baisses, plus bas de 10 jours, au-dessus de la moyenne 365 jours, tous les marchés | 56 | +4,488 % | 0,514 % | +0,888 % | +0,1 | +3,919 % | +2,0 | -0,5 % | +4,9 % | +2,0 | trop peu de trades |

### Bitcoin : trois baisses de suite et -10 % en trois jours, tenu 90 jours

Source : REKTelligence (lettre Substack), billets de mai 2023, d'octobre 2023 et de février 2025 (https://rektelligence.substack.com/p/ugly-with-a-positive-edge). BTC/USD depuis 2015, sans frais, vendu 90 jours après : 23 trades, 60,9 % de gagnants, +18,7 % en moyenne, facteur de profit 2,99 ; avec une moyenne 200 jours qui monte : 16 trades, 68,75 % de gagnants, +30,2 %, facteur de profit 5,71.

Règle codée : trois clôtures en baisse de suite et une baisse d'au moins 10 % sur ces trois jours : achat à l'ouverture de la bougie suivante, vente 90 jours plus tard, sans stop. Second réglage de la source : en plus, la moyenne 200 jours monte. La source ne dit ni comment les 10 % sont mesurés (ici de la clôture d'il y a trois jours à celle du signal), ni l'instant de l'achat (ici l'ouverture suivante, comme dans ses autres billets), ni sur quelle durée la moyenne « monte » (ici : au-dessus de sa valeur de la veille). Une position à la fois par marché : un signal qui tombe pendant une tenue est perdu. Ce billet ne dit pas si la source fait de même ; celui des huit baisses de suite, du même auteur, dit que oui. Avec 90 jours de tenue, quatre trades par an au plus. L'ether et les cryptos hors univers sont une extension. Les actions aussi, bien plus loin de la source : ce sont les seuls autres marchés où une baisse de 10 % en trois jours arrive assez souvent pour être comptée ; pour elles, 90 bougies sont 90 séances, soit plus de quatre mois. La ligne « tous les marchés » mêle donc cryptos et actions : pour la source, lire la ligne du bitcoin ou celle de la classe crypto.

Relecture de la source : relu le 16 décembre 2026 : les deux jeux de conditions, la sortie à 90 jours et les chiffres sont conformes ; l'instant d'entrée et la mesure des 10 % ne sont pas écrits. Une vingtaine de cas, sans frais.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trois baisses et -10 % en trois jours, marchés de la source | 22 | +4,788 % | 0,069 % | -3,129 % | -0,2 | +2,884 % | +0,4 | -8,1 % | +6,6 % | -0,6 | trop peu de trades |
| trois baisses et -10 % en trois jours, tous les marchés | 156 | +14,581 % | 0,232 % | +6,280 % | +0,6 | +16,338 % | +1,9 | +2,9 % | +29,5 % | -0,6 | trop peu de trades |
| trois baisses et -10 % en trois jours, crypto | 46 | +7,629 % | 0,078 % | +2,678 % | +0,2 | +1,466 % | +0,2 | +7,5 % | +3,4 % | -0,1 | trop peu de trades |
| trois baisses et -10 % en trois jours, actions | 110 | +17,488 % | 0,297 % | +8,049 % | +0,6 | +21,389 % | +2,0 | +1,8 % | +36,1 % | -0,6 | trop peu de trades |
| le même, moyenne 200 jours montante, marchés de la source | 12 | +21,118 % | 0,075 % | +23,260 % | +0,7 | +7,665 % | +0,8 | +27,9 % | +11,7 % | +0,3 | trop peu de trades |
| le même, moyenne 200 jours montante, tous les marchés | 83 | +27,688 % | 0,277 % | +27,176 % | +1,7 | +20,521 % | +1,7 | +23,5 % | +21,4 % | +0,5 | trop peu de trades |
| le même, moyenne 200 jours montante, crypto | 22 | +20,127 % | 0,082 % | +27,907 % | +0,8 | -1,666 % | -0,3 | +33,5 % | -2,1 % | +0,1 | trop peu de trades |
| le même, moyenne 200 jours montante, actions | 61 | +30,415 % | 0,348 % | +26,884 % | +1,5 | +27,678 % | +1,7 | +21,0 % | +27,3 % | +0,4 | trop peu de trades |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trois baisses et -10 % en trois jours, tous les marchés | 333 | +6,991 % | 0,468 % | +1,901 % | +0,2 | +2,572 % | +0,3 | +14,6 % | +4,6 % | -1,5 | trop peu de trades |
| trois baisses et -10 % en trois jours, crypto | 198 | +6,677 % | 0,520 % | +2,265 % | +0,2 | -0,408 % | -0,0 | +33,7 % | -1,1 % | -1,2 | trop peu de trades |
| trois baisses et -10 % en trois jours, actions | 135 | +7,450 % | 0,391 % | +1,491 % | +0,3 | +8,425 % | +1,0 | -0,1 % | +9,0 % | -1,7 | trop peu de trades |
| le même, moyenne 200 jours montante, tous les marchés | 153 | +5,073 % | 0,468 % | +0,336 % | +0,0 | +0,325 % | +0,0 | -3,3 % | +0,3 % | -1,4 | trop peu de trades |
| le même, moyenne 200 jours montante, crypto | 82 | -5,314 % | 0,489 % | -12,144 % | -0,8 | -10,944 % | -0,9 | -11,6 % | -15,5 % | -1,5 | trop peu de trades |
| le même, moyenne 200 jours montante, actions | 71 | +17,068 % | 0,444 % | +10,803 % | +2,3 | +16,101 % | +1,6 | +3,1 % | +12,5 % | -0,4 | trop peu de trades |

### Bitcoin acheté le lundi : de minuit à minuit UTC

Source : Guglielmo Maria Caporale et Alex Plastun (CESifo Working Paper 6716, 2017) ; mémoire de master d'Ossola (Universidade Católica Portuguesa, 2022) ; note de CXO Advisory (août 2025) (https://www.ifo.de/DocDL/cesifo1_wp6716.pdf). Sans frais. Caporale et Plastun, bitcoin 2013-2017 : +0,91 % en moyenne le lundi contre +0,47 % le mardi, -0,13 % le mercredi, +0,37 % le jeudi, +0,05 % le vendredi ; simulation : 245 trades, 60 % de gagnants, t de 2,01 sur l'ensemble, mais quatre années sur cinq ne se distinguent pas du hasard ; rien sur Litecoin, Ripple et Dash. Ossola, Binance 2017-2022 : lundi +0,8 % (BTC), +0,9 % (ETH), +1,4 % (XRP) de plus que les autres jours, vendredi -0,5 % (BTC) et -0,6 % (ETH) ; rien de net sur les données CoinGecko depuis 2013. CXO, 2014 à juillet 2025 : le lundi reste le jour le plus fort, mais les écarts sont petits devant la dispersion et irréguliers d'une année à l'autre.

Règle codée : achat à l'ouverture de la bougie du lundi (minuit UTC), vente à sa clôture (minuit suivant) : la simulation de Caporale et Plastun, « achat le lundi à 0 h, vente à 23 h 59 ». Une nuit financée par trade. Sans stop. Contrôle : la même tenue d'un jour, chacun des six autres jours (les tableaux de la source s'arrêtent au vendredi, le samedi et le dimanche sont ajoutés). Miroir tiré du mémoire d'Ossola, qui ne teste aucune règle : vente à découvert à l'ouverture du vendredi, rachat à sa clôture. L'ether et les cryptos hors univers sont une extension.

Relecture de la source : relu le 16 décembre 2026 : moyennes par jour, coefficient du lundi (0,0091, p = 0,002) et tableau de la simulation conformes ; rendements de clôture à clôture, cours CoinMarketCap. Mémoire d'Ossola : ce sont des coefficients de régression, pas des moyennes, et aucun test de trading. CXO : seul le résumé est lisible, le détail est payant.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lundi, marchés de la source | 466 | +0,311 % | 0,068 % | +0,136 % | +0,5 | +0,240 % | +1,2 | +7,1 % | +12,5 % | +1,2 | positive, sous la barre |
| lundi, tous les marchés | 932 | +0,260 % | 0,075 % | +0,070 % | +0,2 | +0,189 % | +0,9 | +3,7 % | +9,9 % | +0,8 | positive, sous la barre |
| contrôle : les six autres jours, marchés de la source | 2796 | +0,058 % | 0,068 % | -0,069 % | -0,7 | -0,074 % | -1,1 | -21,6 % | -23,1 % | -0,6 | perd, mangée par les frais |
| contrôle : les six autres jours, tous les marchés | 5592 | +0,081 % | 0,075 % | -0,025 % | -0,2 | -0,095 % | -1,3 | -7,8 % | -29,7 % | -0,4 | perd, mangée par les frais |
| miroir : vente à découvert le vendredi (Ossola), marchés de la source | 466 | -0,199 % | 0,068 % | -0,353 % | -1,5 | -0,157 % | -0,8 | -18,4 % | -8,2 % | -0,6 | perd même sans frais |
| miroir : vente à découvert le vendredi (Ossola), tous les marchés | 932 | -0,210 % | 0,075 % | -0,396 % | -1,5 | -0,145 % | -0,7 | -20,7 % | -7,5 % | -0,6 | perd même sans frais |
| contrôle : les six autres jours, ETHUSD (un des trois meilleurs marchés à la sélection) | 2796 | +0,104 % | 0,082 % | +0,019 % | +0,2 | -0,116 % | -1,3 | +5,9 % | -36,3 % | -0,2 | ne tient pas |
| lundi, ETHUSD (un des trois meilleurs marchés à la sélection) | 466 | +0,208 % | 0,082 % | +0,004 % | +0,0 | +0,139 % | +0,6 | +0,2 % | +7,2 % | +0,4 | positive, sous la barre |
| miroir : vente à découvert le vendredi (Ossola), ETHUSD (un des trois meilleurs marchés à la sélection) | 466 | -0,221 % | 0,082 % | -0,439 % | -1,4 | -0,132 % | -0,5 | -22,9 % | -6,9 % | -0,5 | perd même sans frais |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lundi, tous les marchés | 3551 | -0,078 % | 0,500 % | -0,767 % | -1,8 | -0,549 % | -2,2 | -42,8 % | -28,7 % | -0,7 | perd même sans frais |
| contrôle : les six autres jours, tous les marchés | 21276 | +0,115 % | 0,500 % | -0,410 % | -3,2 | -0,474 % | -5,0 | -118,3 % | -148,3 % | +0,4 | perd, mangée par les frais |
| miroir : vente à découvert le vendredi (Ossola), tous les marchés | 3546 | -0,382 % | 0,502 % | -0,761 % | -2,0 | -0,972 % | -3,4 | -34,2 % | -50,6 % | -1,3 | perd même sans frais |
| contrôle : les six autres jours, DOGEUSD (un des trois meilleurs marchés à la sélection) | 1839 | +0,249 % | 0,501 % | +0,106 % | +0,3 | -0,518 % | -4,4 | +33,2 % | -162,0 % | +0,4 | ne tient pas |
| miroir : vente à découvert le vendredi (Ossola), ADAUSD (un des trois meilleurs marchés à la sélection) | 305 | -0,172 % | 0,501 % | +0,038 % | +0,1 | -1,015 % | -2,7 | +2,0 % | -52,8 % | -0,5 | ne tient pas |
| miroir : vente à découvert le vendredi (Ossola), SOLUSD (un des trois meilleurs marchés à la sélection) | 305 | -0,210 % | 0,501 % | +0,032 % | +0,0 | -1,069 % | -3,1 | +1,7 % | -55,6 % | +0,1 | ne tient pas |

### Bitcoin acheté le lundi (bougies de 30 minutes)

Source : Guglielmo Maria Caporale et Alex Plastun (CESifo Working Paper 6716, 2017) (https://www.ifo.de/DocDL/cesifo1_wp6716.pdf). Sans frais, bitcoin 2013-2017 : +0,91 % en moyenne le lundi ; simulation : 245 trades, 60 % de gagnants, t de 2,01 sur l'ensemble.

Règle codée : la même règle sur les bougies de 30 minutes (2024-2026) : achat à l'ouverture de la bougie de 0 h UTC le lundi, vente à l'ouverture de celle de 0 h le mardi. Second réglage, le nôtre et pas celui de la source : vente à 21 h 30 UTC, avant la nuit financée de 22 h. Contrôle : les six autres jours, de 0 h à 0 h. Si la bougie de vente manque, la première des trois heures suivantes, sinon le lendemain. Sans stop. L'ether est une extension.

Relecture de la source : voir « Bitcoin acheté le lundi : de minuit à minuit UTC ».

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| lundi, de 0 h à 0 h UTC, marchés de la source | 153 | +0,459 % | 0,095 % | +0,244 % | +0,8 | +0,426 % | +1,3 | +12,7 % | +22,2 % | +1,8 | positive, sous la barre |
| lundi, de 0 h à 0 h UTC, tous les marchés | 306 | +0,467 % | 0,104 % | +0,181 % | +0,5 | +0,556 % | +1,6 | +9,4 % | +29,0 % | +1,7 | positive, sous la barre |
| lundi, vendu à 21 h 30 UTC, avant la nuit financée (notre réglage), marchés de la source | 153 | +0,485 % | 0,095 % | +0,302 % | +1,1 | +0,578 % | +1,8 | +15,7 % | +30,1 % | +2,0 | positive, sous la barre |
| lundi, vendu à 21 h 30 UTC, avant la nuit financée (notre réglage), tous les marchés | 306 | +0,457 % | 0,104 % | +0,165 % | +0,5 | +0,753 % | +2,3 | +8,6 % | +39,2 % | +1,7 | positive, sous la barre |
| contrôle : les six autres jours, de 0 h à 0 h UTC, marchés de la source | 920 | -0,030 % | 0,095 % | -0,093 % | -1,1 | -0,387 % | -2,5 | -29,2 % | -121,3 % | -0,9 | perd même sans frais |
| contrôle : les six autres jours, de 0 h à 0 h UTC, tous les marchés | 1840 | -0,044 % | 0,104 % | -0,110 % | -1,0 | -0,422 % | -2,4 | -34,4 % | -132,3 % | -0,8 | perd même sans frais |
| lundi, de 0 h à 0 h UTC, ETHUSD (un des trois meilleurs marchés à la sélection) | 153 | +0,475 % | 0,113 % | +0,118 % | +0,3 | +0,686 % | +1,8 | +6,1 % | +35,7 % | +1,4 | positive, sous la barre |
| lundi, vendu à 21 h 30 UTC, avant la nuit financée (notre réglage), ETHUSD (un des trois meilleurs marchés à la sélection) | 153 | +0,429 % | 0,113 % | +0,028 % | +0,1 | +0,927 % | +2,5 | +1,4 % | +48,3 % | +1,4 | positive, sous la barre |
| contrôle : les six autres jours, de 0 h à 0 h UTC, ETHUSD (un des trois meilleurs marchés à la sélection) | 920 | -0,057 % | 0,114 % | -0,127 % | -0,9 | -0,457 % | -2,3 | -39,6 % | -143,3 % | -0,6 | perd même sans frais |

### RSI(2) sur les cryptos, filtré par le bitcoin, les trois plus fortes sur 7 jours

Source : Pavel, de Robuxio (vendeur de stratégies crypto), fil X du 28 juillet 2025 lu sur Thread Reader (https://threadreaderapp.com/thread/1949739147616305185). Sans frais, 2020 à mi-2023, résultats en courbes. RSI(2) de base sur le bitcoin : environ +50 %, courbe plate, le plus souvent hors du marché ; plat aussi sur l'ether. Les 100 plus grosses cryptos, les trois signaux les plus forts sur 7 jours : environ +370 %, plat en 2022, baisses jusqu'à 50 %. Avec le filtre « bitcoin au-dessus de sa moyenne 50 » : évite l'essentiel de 2022 et repart en 2023, sans chiffre.

Règle codée : tout à la clôture, sans stop. Signal par crypto : clôture au-dessus de la moyenne 200 jours, sous la moyenne 5 jours, RSI(2) sous 10 ; sortie à la première clôture au-dessus de la moyenne 5 jours. Ligne principale, la version complète de la source : pas d'entrée quand le bitcoin clôture sous sa moyenne 50 jours (le filtre ne force pas les sorties, la source n'en dit rien) ; trois positions au plus, d'un tiers chacune (poids non précisé par la source) ; quand plusieurs cryptos donnent le signal le même jour, celles dont le rendement sur 7 jours est le plus fort passent d'abord. Puis le filtre sans le classement (chaque signal est pris, position entière), puis la règle de base seule, qui est le RSI(2) du catalogue à une condition près. Ce qui s'écarte : la source classe les 100 plus grosses cryptos, nous en avons 12 (bitcoin, ether et les dix hors univers, cinq seulement avant 2021). Le classement et les trois places portent sur les 12 à la fois, que la passe joue l'univers ou les marchés hors univers : les cryptos que la passe ne donne pas sont lues dans le dépôt, et chaque passe ne compte que ses propres marchés. Ces 12 sont de grosses cryptos d'aujourd'hui, choisies après coup : celles qui ont disparu depuis 2018 n'y sont pas. La source ne dit pas le type de ses moyennes : moyennes simples. La variante d'un second auteur (setup4alpha : moyenne 50 jours, RSI(2) sous 30, sortie au-dessus de 80, dix positions parmi 500 contrats) n'est pas jouée : son code visible ne dit ni comment choisir quand il y a plus de signaux que de places ni l'instant d'exécution, et ses résultats sont ceux d'une version payante.

Relecture de la source : relu le 16 décembre 2026 sur Thread Reader : les trois conditions d'entrée, la sortie, « entrée et sortie à la clôture », le filtre et le choix des trois plus fortes sur 7 jours sont conformes ; aucun chiffre pour la version filtrée, pas de frais, pas de nombre de trades, poids des positions non dit.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| filtre bitcoin et trois plus fortes sur 7 jours, marchés de la source | 52 | +0,884 % | 0,025 % | +1,226 % | +3,0 | +0,331 % | +1,5 | +3,3 % | +1,1 % | +2,4 | trop peu de trades |
| filtre bitcoin, tous les signaux, marchés de la source | 72 | +2,203 % | 0,075 % | +2,807 % | +2,2 | +1,255 % | +2,6 | +8,7 % | +6,5 % | +2,3 | trop peu de trades |
| règle de base, sans filtre ni classement, marchés de la source | 137 | +1,221 % | 0,075 % | +1,027 % | +0,9 | +0,831 % | +1,9 | +6,1 % | +8,2 % | +0,8 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| filtre bitcoin et trois plus fortes sur 7 jours, marchés de la source | 163 | +0,213 % | 0,167 % | +0,045 % | +0,1 | -0,081 % | -0,3 | +0,3 % | -0,2 % | +0,5 | ne tient pas |
| filtre bitcoin, tous les signaux, marchés de la source | 237 | +0,663 % | 0,502 % | +0,027 % | +0,0 | -0,143 % | -0,2 | +1,0 % | -0,6 % | +0,6 | ne tient pas |
| règle de base, sans filtre ni classement, marchés de la source | 387 | +0,568 % | 0,501 % | -0,674 % | -0,5 | -0,015 % | -0,0 | -2,4 % | -0,1 % | +0,5 | perd, mangée par les frais |

### Ether acheté à 11 h UTC, vendu en fin de journée

Source : Andrea Unger (The Cryptonomist, 18 mars 2023 ; Unger Academy pour la version de 2021) (https://en.cryptonomist.ch/2023/03/18/intraday-bias-trading-system-ethereum/). Ether, 2017 à début 2023, 1 000 dollars par trade : achat à 11 h, vente à 23 h 45, +0,327 % brut par trade, environ +0,127 % une fois retirés 0,2 % de frais. Avec le filtre : +0,75 % brut, plus de 450 trades, positif chaque année, 2022 comprise (hors échantillon). Version de 2021 (vendeur de minuit à 11 h, acheteur de 11 h à 23 h 50, Binance 2018-2021) : 2 800 trades, +0,2 % en moyenne, les achats meilleurs que les ventes. « Bons résultats » sur le bitcoin, sans chiffre.

Règle codée : heures UTC (la source dit GMT, journée commençant à minuit), un achat par jour, ni stop ni objectif. Achat à l'ouverture de la bougie de 11 h, vente à 23 h 45 : sur les cours à la minute (bougies de 15 minutes) à l'ouverture de la bougie de 23 h 45, sur les bougies de 30 minutes à celle de 23 h 30, un quart d'heure plus tôt. La position traverse 22 h UTC : une nuit financée par trade. Filtre de la source : n'acheter que si le plus haut de la journée en cours, de 0 h à 11 h, dépasse d'au moins 0,75 % le plus haut de la journée précédente entière ; la source ne dit pas plus précisément comment ces plus hauts se mesurent. Contrôle, la moitié vendeuse de la version de 2021 : vente à découvert à 0 h, rachat à 11 h. Notre réglage, pas celui de la source : vente à 21 h 30, avant la nuit financée. Si la bougie de vente manque, la vente se fait à la première bougie des trois heures suivantes de la même journée, sinon le lendemain à la même heure. Le bitcoin est une extension que la source cite sans chiffre.

Relecture de la source : relu le 16 décembre 2026 : heures, filtre, absence de stop, frais estimés et chiffres conformes ; les résultats par an sont dans une image, le code n'est pas publié. La version de 2021 sort à 23 h 50 dans son code et parle de 23 h 45 dans son texte.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 11 h à 23 h 45 UTC, tous les jours, marchés de la source | 1070 | -0,023 % | 0,113 % | -0,211 % | -1,9 | -0,170 % | -1,2 | -76,8 % | -61,7 % | -0,3 | perd même sans frais |
| 11 h à 23 h 45 UTC, tous les jours, tous les marchés | 2141 | +0,002 % | 0,104 % | -0,156 % | -1,7 | -0,180 % | -1,5 | -56,9 % | -65,6 % | -0,2 | perd, mangée par les frais |
| seulement si le plus haut du jour dépasse de 0,75 % celui de la veille, marchés de la source | 188 | +0,036 % | 0,109 % | -0,169 % | -0,7 | -0,036 % | -0,1 | -11,8 % | -1,9 % | +0,1 | perd, mangée par les frais |
| seulement si le plus haut du jour dépasse de 0,75 % celui de la veille, tous les marchés | 322 | +0,094 % | 0,106 % | -0,138 % | -0,7 | +0,091 % | +0,3 | -8,0 % | +4,3 % | +0,5 | ne tient pas |
| contrôle : vente à découvert de 0 h à 11 h UTC (version de 2021), marchés de la source | 1070 | -0,039 % | 0,113 % | -0,241 % | -3,0 | +0,033 % | +0,4 | -87,5 % | +12,2 % | -0,5 | ne tient pas |
| contrôle : vente à découvert de 0 h à 11 h UTC (version de 2021), tous les marchés | 2141 | -0,028 % | 0,104 % | -0,206 % | -3,2 | +0,024 % | +0,3 | -75,1 % | +8,7 % | -0,3 | ne tient pas |
| 11 h à 21 h 30 UTC, avant la nuit financée (notre réglage), marchés de la source | 1070 | -0,053 % | 0,113 % | -0,233 % | -2,2 | -0,024 % | -0,2 | -84,7 % | -8,9 % | -0,7 | perd même sans frais |
| 11 h à 21 h 30 UTC, avant la nuit financée (notre réglage), tous les marchés | 2141 | -0,021 % | 0,104 % | -0,162 % | -1,9 | -0,047 % | -0,4 | -59,0 % | -17,3 % | -0,5 | perd même sans frais |
| seulement si le plus haut du jour dépasse de 0,75 % celui de la veille, BTCUSD (un des trois meilleurs marchés à la sélection) | 134 | +0,175 % | 0,102 % | -0,090 % | -0,4 | +0,241 % | +0,9 | -4,2 % | +10,5 % | +0,8 | ne tient pas |
| 11 h à 21 h 30 UTC, avant la nuit financée (notre réglage), BTCUSD (un des trois meilleurs marchés à la sélection) | 1071 | +0,010 % | 0,095 % | -0,091 % | -1,3 | -0,070 % | -0,7 | -33,4 % | -25,6 % | -0,2 | perd, mangée par les frais |
| 11 h à 23 h 45 UTC, tous les jours, BTCUSD (un des trois meilleurs marchés à la sélection) | 1071 | +0,027 % | 0,095 % | -0,102 % | -1,3 | -0,191 % | -1,8 | -37,0 % | -69,4 % | +0,1 | perd, mangée par les frais |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 11 h à 23 h 45 UTC, tous les jours, marchés de la source | 730 | -0,046 % | 0,072 % | -0,173 % | -1,2 | -0,191 % | -1,2 | -63,2 % | -69,7 % | -0,1 | perd même sans frais |
| 11 h à 23 h 45 UTC, tous les jours, tous les marchés | 1460 | -0,042 % | 0,066 % | -0,158 % | -1,4 | -0,192 % | -1,5 | -57,8 % | -70,0 % | -0,0 | perd même sans frais |
| seulement si le plus haut du jour dépasse de 0,75 % celui de la veille, marchés de la source | 126 | -0,026 % | 0,070 % | -0,068 % | -0,2 | -0,446 % | -1,0 | -4,9 % | -20,0 % | -0,1 | perd même sans frais |
| seulement si le plus haut du jour dépasse de 0,75 % celui de la veille, tous les marchés | 210 | +0,054 % | 0,066 % | -0,060 % | -0,3 | -0,111 % | -0,3 | -3,5 % | -4,7 % | +0,4 | perd, mangée par les frais |
| contrôle : vente à découvert de 0 h à 11 h UTC (version de 2021), marchés de la source | 729 | +0,015 % | 0,072 % | -0,082 % | -0,8 | -0,005 % | -0,0 | -29,9 % | -1,8 % | -0,2 | perd, mangée par les frais |
| contrôle : vente à découvert de 0 h à 11 h UTC (version de 2021), tous les marchés | 1458 | +0,024 % | 0,066 % | -0,063 % | -0,8 | +0,000 % | +0,0 | -22,8 % | +0,1 % | -0,1 | ne tient pas |
| 11 h à 21 h 30 UTC, avant la nuit financée (notre réglage), marchés de la source | 730 | -0,055 % | 0,072 % | -0,173 % | -1,2 | -0,033 % | -0,2 | -63,1 % | -12,0 % | -0,2 | perd même sans frais |
| 11 h à 21 h 30 UTC, avant la nuit financée (notre réglage), tous les marchés | 1460 | -0,044 % | 0,066 % | -0,137 % | -1,2 | -0,054 % | -0,4 | -50,1 % | -19,5 % | -0,2 | perd même sans frais |
| seulement si le plus haut du jour dépasse de 0,75 % celui de la veille, BTCUSD (un des trois meilleurs marchés à la sélection) | 84 | +0,174 % | 0,060 % | -0,048 % | -0,2 | +0,262 % | +0,8 | -2,1 % | +10,6 % | +1,3 | ne tient pas |
| contrôle : vente à découvert de 0 h à 11 h UTC (version de 2021), BTCUSD (un des trois meilleurs marchés à la sélection) | 729 | +0,032 % | 0,059 % | -0,043 % | -0,7 | +0,005 % | +0,1 | -15,7 % | +2,0 % | +0,0 | ne tient pas |
| 11 h à 21 h 30 UTC, avant la nuit financée (notre réglage), BTCUSD (un des trois meilleurs marchés à la sélection) | 730 | -0,033 % | 0,059 % | -0,101 % | -1,1 | -0,074 % | -0,7 | -37,0 % | -27,0 % | -0,0 | perd même sans frais |

### Neuf canaux de clôtures sur les cryptos, stop suiveur au milieu du canal

Source : Carlo Zarattini, Alberto Pagani et Andrea Barbon, de Concretum (« Catching Crypto Trends », Swiss Finance Institute Research Paper 25-80, 2025) (https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf). Bitcoin seul, 2015 à mars 2025, sans frais (tableaux 1 et 2) : les neuf modèles ensemble +30 % par an, Sharpe 1,58, pire baisse 19 % ; fenêtre de 5 jours seule +36 % (Sharpe 1,66, 292 trades), 60 jours +28 % (1,30, 28 trades), 360 jours +29 % (1,28, 5 trades). Portefeuille tournant des 20 cryptos les plus liquides, 0,10 % de frais par échange : +18 % par an, Sharpe 1,57, pire baisse 11 %, alpha annualisé de 10,8 % contre le bitcoin.

Règle codée : tout à la clôture, achat seul. Pour chacune des neuf fenêtres (5, 10, 20, 30, 60, 90, 150, 250 et 360 jours) : entrée quand la clôture est la plus haute des n dernières, celle du jour comprise ; le stop part du milieu entre la plus haute et la plus basse clôture de ces n jours, puis prend chaque soir le milieu du jour s'il est plus haut (il ne redescend jamais) ; sortie quand une clôture touche le stop arrêté la veille. Ligne principale : les neuf modèles ensemble, un neuvième de la position chacun, chaque position dosée pour viser 25 % de volatilité par an (25 % divisé par l'écart-type annualisé des rendements des 90 derniers jours, 200 % au plus). Ce qui s'écarte : la source revoit ce dosage en cours de route (dès qu'il s'écarte de 20 % de sa cible), ici il est fixé à l'entrée ; elle n'écrit pas comment elle annualise (ici sur 365 jours) ni ce qui se passe quand une sortie et une entrée tombent le même jour (ici pas de rentrée ce jour-là) ; son portefeuille fait tourner les 20 cryptos les plus liquides, ici chaque crypto est jouée seule, comme dans son tableau du bitcoin seul. Chaque ligne du lot est la position d'un modèle : avec un dosage de 2 à 7 % de la mise par modèle (5 % sur le bitcoin), les résultats par trade sont petits par construction. Trois fenêtres sont aussi jouées seules (la plus courte, celle du milieu, la plus longue), avec le même dosage. Le financement des nuits (0,062 % par nuit sur la part engagée) est le coût qui compte.

Relecture de la source : relu le 16 décembre 2026 dans l'article lui-même (PDF de Concretum) : formules du canal sur les clôtures, jour compris, entrée, stop au milieu et sa mise à jour, dosage à 25 %, levier de 200 %, neuf fenêtres et tableaux du bitcoin seul conformes. Nombre de trades sur le bitcoin, par an : 29 (5 jours), 2,7 (60 jours) et 0,5 (360 jours) dans la source. Le texte dit « plus haut » là où la formule prend des clôtures, et « 90 jours » puis « 3 mois » pour la volatilité ; un tableau dit « sans frais » quand le texte dit frais compris.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| les neuf fenêtres ensemble, marchés de la source | 1196 | +0,296 % | 0,003 % | +0,398 % | +2,5 | +0,076 % | +1,5 | +24,2 % | +5,7 % | +1,7 | positive, sous la barre |
| 5 jours seule, marchés de la source | 573 | +0,405 % | 0,030 % | +0,498 % | +1,8 | -0,002 % | -0,0 | +14,7 % | -0,1 % | +0,9 | ne tient pas |
| 60 jours seule, marchés de la source | 48 | +9,263 % | 0,034 % | +13,225 % | +1,1 | +2,975 % | +1,2 | +30,4 % | +9,5 % | +1,0 | trop peu de trades |
| 360 jours seule, marchés de la source | 9 | +43,123 % | 0,049 % | +53,833 % | +0,8 | +13,998 % | n. d. | +26,9 % | +7,1 % | +0,4 | trop peu de trades |
| les neuf fenêtres ensemble, BTCUSD (un des trois meilleurs marchés à la sélection) | 606 | +0,315 % | 0,004 % | +0,375 % | +2,1 | +0,118 % | +1,4 | +23,1 % | +8,9 % | +1,5 | positive, sous la barre |
| les neuf fenêtres ensemble, ETHUSD (un des trois meilleurs marchés à la sélection) | 590 | +0,277 % | 0,003 % | +0,421 % | +2,1 | +0,034 % | +0,7 | +25,2 % | +2,5 % | +1,4 | positive, sous la barre |
| 5 jours seule, BTCUSD (un des trois meilleurs marchés à la sélection) | 282 | +0,535 % | 0,032 % | +0,556 % | +1,6 | +0,159 % | +0,5 | +16,1 % | +5,5 % | +1,2 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| les neuf fenêtres ensemble, marchés de la source | 4478 | +0,131 % | 0,018 % | +0,020 % | +0,6 | +0,122 % | +1,3 | +0,7 % | +8,6 % | +1,6 | positive, sous la barre |
| 5 jours seule, marchés de la source | 2106 | +0,395 % | 0,161 % | -0,063 % | -0,3 | +0,280 % | +1,0 | -4,4 % | +9,0 % | +1,6 | ne tient pas |
| 60 jours seule, marchés de la source | 189 | +3,386 % | 0,177 % | +0,390 % | +0,2 | +3,729 % | +1,3 | +1,6 % | +11,4 % | +1,3 | trop peu de trades |
| 360 jours seule, marchés de la source | 27 | +7,588 % | 0,191 % | -0,134 % | -0,0 | +6,248 % | +1,1 | -0,0 % | +3,3 % | -0,6 | trop peu de trades |
| les neuf fenêtres ensemble, AVAXUSD (un des trois meilleurs marchés à la sélection) | 356 | +0,290 % | 0,017 % | +0,244 % | +1,5 | +0,249 % | +1,5 | +12,6 % | +16,3 % | +1,9 | positive, sous la barre |
| les neuf fenêtres ensemble, SOLUSD (un des trois meilleurs marchés à la sélection) | 371 | +0,366 % | 0,017 % | +0,183 % | +1,2 | +0,365 % | +1,3 | +9,4 % | +25,3 % | +1,2 | positive, sous la barre |
| les neuf fenêtres ensemble, LTCUSD (un des trois meilleurs marchés à la sélection) | 630 | +0,025 % | 0,019 % | +0,067 % | +1,0 | -0,107 % | -2,2 | +4,2 % | -8,6 % | -0,4 | ne tient pas |

### Bitcoin acheté en élan : RSI(5) au-dessus de 50, ou cassure de la bande haute de Bollinger

Source : Quantified Strategies (blog de backtests) (https://www.quantifiedstrategies.com/bitcoin-rsi-trading-strategy/). Sans frais. RSI(5) au-dessus de 50 : 122 % par an contre 101 % pour le bitcoin gardé, pire baisse 39 % contre 83 % ; acheter un RSI bas « ne marche pas » sur le bitcoin, l'ether et le dogecoin. Bollinger (20 jours, 2 écarts-types) depuis 2015 : 49,7 % par an contre 60,6 %, en position 34 % du temps, pire baisse -66,9 % contre -83,4 %.

Règle codée : tout à la clôture, achat seul, sans stop. RSI : achat quand le RSI(5) passe au-dessus de 50, vente quand il repasse dessous. Bollinger : achat quand la clôture passe au-dessus de la bande haute (moyenne 20 jours plus 2 écarts-types), vente quand elle repasse sous la moyenne 20 jours ; c'est la lecture des « points clés » de la page, la règle exacte étant réservée aux abonnés. L'exemple du RSI est pris parmi les meilleurs de 360 réglages essayés sur 2015-2021 : notre période de sélection recouvre cet échantillon. L'ether et les cryptos hors univers sont une extension.

Relecture de la source : non relu le 16 décembre 2026 : les deux pages ne rendent qu'une vérification contre les robots (deux essais ce jour-là). Règles et chiffres viennent du relevé du 15 décembre et n'ont pas pu être vérifiés.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(5) au-dessus de 50, marchés de la source | 316 | +0,945 % | 0,068 % | +0,503 % | +0,6 | +0,607 % | +1,0 | +17,9 % | +21,3 % | +0,6 | positive, sous la barre |
| RSI(5) au-dessus de 50, tous les marchés | 629 | +1,087 % | 0,075 % | +1,001 % | +1,3 | +0,297 % | +0,5 | +34,8 % | +10,6 % | +0,7 | positive, sous la barre |
| cassure de la bande haute de Bollinger, marchés de la source | 69 | +3,521 % | 0,069 % | +4,041 % | +1,2 | +1,002 % | +0,5 | +28,3 % | +8,7 % | +0,8 | positive, sous la barre |
| cassure de la bande haute de Bollinger, tous les marchés | 124 | +4,724 % | 0,076 % | +5,870 % | +2,0 | +1,302 % | +0,6 | +37,6 % | +9,9 % | +1,1 | positive, sous la barre |
| RSI(5) au-dessus de 50, ETHUSD (un des trois meilleurs marchés à la sélection) | 313 | +1,231 % | 0,083 % | +1,521 % | +1,4 | -0,002 % | -0,0 | +51,7 % | -0,1 % | +0,6 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(5) au-dessus de 50, tous les marchés | 2388 | +1,396 % | 0,503 % | +1,358 % | +1,1 | +0,105 % | +0,2 | +52,3 % | +3,8 % | +1,4 | positive, sous la barre |
| cassure de la bande haute de Bollinger, tous les marchés | 437 | +7,085 % | 0,518 % | +7,048 % | +1,2 | +4,744 % | +1,4 | +56,0 % | +31,4 % | +1,9 | positive, sous la barre |
| RSI(5) au-dessus de 50, DOGEUSD (un des trois meilleurs marchés à la sélection) | 199 | +3,252 % | 0,508 % | +8,128 % | +1,2 | +0,468 % | +0,4 | +220,2 % | +17,4 % | +1,1 | positive, sous la barre |
| RSI(5) au-dessus de 50, XRPUSD (un des trois meilleurs marchés à la sélection) | 315 | +1,978 % | 0,505 % | +1,783 % | +1,1 | +0,556 % | +0,2 | +58,5 % | +21,2 % | +1,0 | positive, sous la barre |
| RSI(5) au-dessus de 50, BNBUSD (un des trois meilleurs marchés à la sélection) | 199 | +1,246 % | 0,503 % | +1,963 % | +0,9 | -0,287 % | -0,6 | +63,5 % | -10,0 % | +0,5 | ne tient pas |

### Dernière demi-heure du bitcoin avant 17 h, heure de New York

Source : Shen, Urquhart et Wang (« Bitcoin intraday time series momentum », The Financial Review, 2022) (https://reading-9.eprints-hosting.org/100181/3/21Sep2021Bitcoin%20Intraday%20Time-Series%20Momentum.R2.pdf). Cinq bourses, cours à la minute jusqu'à fin 2020. Pente de la dernière demi-heure sur l'avant-dernière : -9,778 (t de -10,2) ; sur la première : +0,968 (t de 4,4). Par an : contre l'avant-dernière +17,3 % (Sharpe 1,72) ; dans le sens de la première +7,8 % (0,65) ; les deux d'accord +16,7 % (1,72). Seuils de rentabilité : 7, 3 et 10 points de base par trade ; les auteurs jugent la règle non rentable aux frais d'une bourse (25 points de base). Le lien avec la première demi-heure n'est net que les jours de forte volatilité (pente 2,01, t de 6,3) ou de fort volume.

Règle codée : bougies de 30 minutes, heure de New York (la source écrit « EST » sans parler de l'heure d'été ; ici l'heure légale de New York toute l'année), sept jours sur sept ; la journée de la source ferme à 17 h. Position prise à 16 h 30 (clôture de la bougie de 16 h), rendue à 17 h, sans stop. Ligne principale : achat si la bougie de 16 h à 16 h 30 a baissé, vente sinon. Deuxième : achat si le cours de 9 h 30 dépasse celui de 17 h la veille, vente sinon. Troisième : seulement quand les deux signaux sont d'accord. Ce qui s'écarte : la source place l'ouverture au pic de volume de chaque bourse (entre 9 h et 9 h 40) et mesure jusqu'à 30 minutes après : ici 9 h 30 ; ses cours sont des prix de transaction, les nôtres des prix milieu, sans le rebond achat-vente qui peut fabriquer un contre-pied entre deux demi-heures voisines. L'hiver, 17 h à New York tombe à 22 h UTC et le moteur compte une nuit financée à un achat rendu pile à cette minute. Si la bougie de 16 h 30 manque, la position est rendue à la clôture de la suivante. Les jours agités de la source sont lus dans l'adaptation « marché agité » du banc.

Relecture de la source : relu le 16 décembre 2026 : définitions des trois rendements, règles d'achat et de vente (« sinon vendeur »), pentes, rendements par an et seuils de rentabilité conformes. Le texte cite un R² de 2,12 % que son tableau donne à 2,32 %.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| contre l'avant-dernière demi-heure, marchés de la source | 1072 | -0,008 % | 0,095 % | -0,127 % | -9,6 | -0,081 % | -5,0 | -46,3 % | -29,3 % | -0,8 | perd même sans frais |
| dans le sens de la première demi-heure, marchés de la source | 1071 | -0,006 % | 0,095 % | -0,131 % | -10,0 | -0,066 % | -4,1 | -47,9 % | -24,0 % | -0,6 | perd même sans frais |
| les deux signaux d'accord, marchés de la source | 584 | -0,012 % | 0,095 % | -0,140 % | -7,9 | -0,068 % | -3,0 | -27,4 % | -13,9 % | -0,9 | perd même sans frais |

### Bitcoin et ether achetés sur un RSI(8) fort, seuils selon le régime du bitcoin

Source : Trading Strategy (stratégie « enzyme-arbitrum-eth-btc-rsi », un coffre sur Arbitrum), code source publié (https://tradingstrategy.ai/strategies/enzyme-arbitrum-eth-btc-rsi/source). Backtest Binance, 2020 à août 2024, 0,30 % de frais : 84 % par an, pire baisse -34 %, Sharpe 1,78 (bitcoin seul 76 % et -76 %, ether seul 85 % et -79 %) ; un rééquilibrage tous les 20 jours environ. Le texte de la page dit ailleurs 80 % et -30 %.

Règle codée : tout à la clôture, achat seul, sans stop. Régime, le même pour les deux : haussier si le bitcoin clôture au-dessus de sa moyenne simple 200 jours, baissier sinon. Pour chaque marché, RSI sur 8 jours. Régime haussier : entrée quand le RSI passe au-dessus de 80, sortie quand il repasse sous 65. Régime baissier : entrée au passage au-dessus de 65, sortie au passage sous 70 ; ces seuils sont ceux du code, avec une sortie plus haute que l'entrée : un achat pris entre 65 et 70 n'est rendu qu'après être monté au-dessus de 70. Les seuils du jour sont ceux du régime du jour. Pas de trade tant que la moyenne 200 jours n'existe pas (le code tient alors le régime pour haussier). Ce qui s'écarte : la source répartit 98 % du capital entre les marchés tenus selon le RSI(5) du rapport ether/bitcoin (poids à la puissance 3,5) et ne rééquilibre que si l'écart dépasse 27,5 % du capital ; ici chaque marché est joué seul, position entière, et cette répartition n'est pas codée : le seuil est appliqué par une fonction de la bibliothèque du vendeur, et ni le code publié ni la documentation lisible ne disent si une sortie plus petite que le seuil est exécutée. Paramètres ajustés sur 2020-2024 : notre période de sélection recouvre cet échantillon.

Relecture de la source : relu le 16 décembre 2026 dans le code : RSI de 8 jours, entrée et sortie sur un franchissement (valeur du jour contre celle de la veille), seuils 80 et 65 (haussier), 65 et 70 (baissier), moyenne 200 jours lue sur le bitcoin seul, bougies du jour, ni stop ni stop suiveur, frais de 0,30 % conformes. Le texte de la page dit 2019-2024, le code 2020 à août 2024.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| réglages du code, marchés de la source | 109 | +4,345 % | 0,076 % | +4,797 % | +2,3 | +2,129 % | +1,1 | +28,3 % | +13,5 % | +2,4 | positive, sous la barre |

### Bitcoin acheté le 25, vendu à l'ouverture du 3

Source : Andrea Unger (The Cryptonomist, 16 juillet 2022) (https://en.cryptonomist.ch/2022/07/16/trading-on-bitcoins-monthly-bias/). Bitcoin, 2014 à 2022, 10 000 dollars par trade : résultats en courbes seulement, aucun chiffre dans le texte, ni frais ni stop. Ether depuis juin 2016 : gains plus élevés en moins de temps, mais plus long à se remettre du creux de 2018.

Règle codée : achat « au coup du 25 » de chaque mois : à l'ouverture de la bougie du 25 (minuit UTC, notre lecture) ; vente à l'ouverture de celle du 3 du mois suivant. Un trade par mois, 6 à 9 nuits financées. Sans stop, comme la source. Contrôle : deux tenues de même longueur dans le reste du mois, du 5 à l'ouverture du 13 et du 15 à l'ouverture du 23. L'ether est dans la source ; les cryptos hors univers sont une extension.

Relecture de la source : relu le 16 décembre 2026 : jour d'achat, vente à l'ouverture du 3, un trade par mois et absence de stop conformes ; aucun résultat chiffré.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| du 25 à l'ouverture du 3, marchés de la source | 107 | +1,740 % | 0,068 % | +2,541 % | +2,0 | -0,624 % | -0,8 | +30,5 % | -7,5 % | +1,1 | ne tient pas |
| du 25 à l'ouverture du 3, tous les marchés | 214 | +1,974 % | 0,076 % | +3,177 % | +2,3 | -0,922 % | -1,0 | +38,1 % | -11,0 % | +1,1 | ne tient pas |
| contrôle : du 5 au 13 et du 15 au 23, marchés de la source | 215 | +0,156 % | 0,068 % | -1,239 % | -1,2 | +0,646 % | +0,9 | -29,7 % | +15,6 % | -0,9 | ne tient pas |
| contrôle : du 5 au 13 et du 15 au 23, tous les marchés | 430 | -0,063 % | 0,075 % | -1,649 % | -1,4 | +0,652 % | +0,7 | -39,6 % | +15,7 % | -1,2 | ne tient pas |
| du 25 à l'ouverture du 3, ETHUSD (un des trois meilleurs marchés à la sélection) | 107 | +2,207 % | 0,083 % | +3,813 % | +2,4 | -1,220 % | -1,2 | +45,8 % | -14,6 % | +1,0 | ne tient pas |
| contrôle : du 5 au 13 et du 15 au 23, ETHUSD (un des trois meilleurs marchés à la sélection) | 215 | -0,282 % | 0,082 % | -2,059 % | -1,4 | +0,658 % | +0,6 | -49,4 % | +15,9 % | -1,3 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| du 25 à l'ouverture du 3, tous les marchés | 813 | +1,777 % | 0,504 % | +2,477 % | +1,5 | -0,507 % | -0,4 | +38,4 % | -6,0 % | +1,0 | ne tient pas |
| contrôle : du 5 au 13 et du 15 au 23, tous les marchés | 1640 | -0,125 % | 0,501 % | -3,096 % | -1,7 | +0,281 % | +0,2 | -88,0 % | +6,8 % | -0,9 | ne tient pas |
| du 25 à l'ouverture du 3, LTCUSD (un des trois meilleurs marchés à la sélection) | 107 | +2,447 % | 0,507 % | +1,620 % | +1,1 | +1,162 % | +0,7 | +19,4 % | +13,8 % | +1,8 | positive, sous la barre |
| du 25 à l'ouverture du 3, BCHUSD (un des trois meilleurs marchés à la sélection) | 107 | +2,520 % | 0,506 % | +1,080 % | +0,6 | +2,019 % | +0,8 | +13,0 % | +24,0 % | +1,4 | positive, sous la barre |
| du 25 à l'ouverture du 3, XRPUSD (un des trois meilleurs marchés à la sélection) | 107 | +1,207 % | 0,501 % | +0,306 % | +0,2 | +0,028 % | +0,0 | +3,7 % | +0,3 % | +0,1 | positive, sous la barre |

### Or ou bitcoin : celui qui a le plus monté en 8 semaines

Source : Quantpedia (étude maison de mai 2026 sur l'or et le bitcoin) (https://quantpedia.com/dual-momentum-allocation-between-physical-gold-and-bitcoin-digital-gold/). ETF GLD et IBIT (de 2018 à 2024 : des cours Bitfinex du bitcoin à sa place), fin 2018 à avril 2026 ; la page ne dit pas si des frais sont comptés. 8 semaines : +79,9 % par an, Sharpe 1,64, pire baisse -43,9 %. Moyenne des durées 4, 8 et 12 semaines : +64,7 %, Sharpe 1,47, pire baisse -49,4 %. La même, part plafonnée pour viser 20 % de volatilité : +12,0 % par an, volatilité 8,8 %, Sharpe 1,37, pire baisse -12,3 % (la conclusion de la page dit 14,4 % et -10,8 %). Repères : bitcoin gardé +46,7 % (Sharpe 0,73, -77,5 %), or +18,8 % (Sharpe 1,10).

Règle codée : revue une fois par semaine, à la clôture de la bougie du mercredi (minuit UTC ; la source prend la clôture de New York, trois à quatre heures plus tôt). Tenir le bitcoin si son rendement sur 8 semaines dépasse celui de l'or et est positif ; tenir l'or si le sien dépasse celui du bitcoin et est positif ; sinon rien. Jamais les deux. Second réglage de la source : trois stratégies de 4, 8 et 12 semaines, un tiers chacune. Troisième : les mêmes trois stratégies, la part engagée revue chaque mercredi pour viser 20 % de volatilité par an (20 % divisé par l'écart-type annualisé des 12 derniers rendements hebdomadaires de l'actif tenu, 100 % au plus, le reste en liquide) ; la formule de la page est abîmée, ses trois exemples donnent celle-ci. Sans stop. Ce qui s'écarte : nos CFD sur le bitcoin et l'or, pas les ETF de la source ; une semaine sans mercredi coté des deux côtés (Noël, jour de l'an) n'a pas de revue, et les « 8 semaines » sont 8 revues ; dans le troisième réglage chaque semaine tenue est une ligne à part, qui paie l'écart achat-vente en entier alors que seule la variation de la part s'échange (coût un peu surestimé). La durée de 8 semaines est la meilleure de dix essayées par la source sur une période que nos cours couvrent aussi.

Relecture de la source : relu le 16 décembre 2026 : revue à la clôture du mercredi, règle d'allocation, dix durées essayées (1 à 28 semaines), moyenne des durées 4, 8 et 12, plafond de volatilité et chiffres conformes ; les tableaux par durée sont dans des images, et la page donne deux résultats différents pour la version plafonnée.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 8 semaines, marchés de la source | 52 | +13,497 % | 0,043 % | +12,398 % | +1,0 | +9,666 % | +2,0 | +38,8 % | +24,6 % | +1,3 | trop peu de trades |
| 8 semaines, matières premières | 26 | +3,338 % | 0,011 % | +1,372 % | +1,0 | +4,961 % | +1,7 | +2,7 % | +12,6 % | +1,6 | trop peu de trades |
| 8 semaines, crypto | 26 | +23,656 % | 0,075 % | +23,423 % | +1,0 | +14,371 % | +1,6 | +75,0 % | +36,6 % | +1,1 | trop peu de trades |
| moyenne des durées 4, 8 et 12 semaines, marchés de la source | 204 | +3,253 % | 0,014 % | +3,261 % | +1,4 | +1,841 % | +1,9 | +40,0 % | +18,7 % | +1,5 | positive, sous la barre |
| moyenne des durées 4, 8 et 12 semaines, matières premières | 103 | +0,782 % | 0,004 % | +0,183 % | +1,0 | +1,357 % | +2,6 | +1,5 % | +13,5 % | +2,0 | positive, sous la barre |
| moyenne des durées 4, 8 et 12 semaines, crypto | 101 | +5,774 % | 0,024 % | +6,543 % | +1,4 | +2,301 % | +1,6 | +78,5 % | +24,0 % | +1,0 | positive, sous la barre |
| durées 4, 8 et 12 semaines, part plafonnée pour viser 20 % de volatilité, marchés de la source | 1091 | +0,199 % | 0,007 % | +0,128 % | +1,6 | +0,163 % | +2,3 | +6,8 % | +10,9 % | +1,6 | positive, sous la barre |
| durées 4, 8 et 12 semaines, part plafonnée pour viser 20 % de volatilité, matières premières | 445 | +0,191 % | 0,004 % | +0,045 % | +0,6 | +0,273 % | +2,4 | +1,3 % | +14,9 % | +1,5 | positive, sous la barre |
| durées 4, 8 et 12 semaines, part plafonnée pour viser 20 % de volatilité, crypto | 646 | +0,205 % | 0,009 % | +0,186 % | +1,5 | +0,087 % | +0,9 | +12,4 % | +6,9 % | +1,0 | positive, sous la barre |

### Élan de deux semaines entre cryptos : acheter les plus fortes, vendre les plus faibles

Source : Borri, Liu, Tsyvinski et Wu (revue pour l'Annual Review of Financial Economics, version de février 2026), d'après le facteur de Liu, Tsyvinski et Wu (https://arxiv.org/pdf/2510.14435v3). Toutes les cryptos de plus d'un million de dollars, tris hebdomadaires par cinquièmes pesés par la capitalisation, sans frais. Cinquième le plus fort sur deux semaines moins le plus faible : +2,6 % par semaine (t de 3,89) de 2014 à septembre 2025, +2,1 % (t de 3,70) depuis 2020. Le cinquième le plus fort seul : +2,4 % puis +2,1 % par semaine ; le plus faible : à peu près zéro.

Règle codée : à la fin de chaque semaine (à la clôture), les cryptos sont classées par leur rendement des deux dernières semaines : achat du cinquième le plus fort, vente à découvert du cinquième le plus faible, à parts égales dans chaque groupe, jusqu'à la fin de semaine suivante ; une crypto qui reste dans son groupe n'est ni revendue ni rachetée. Semaines de l'étude : sept jours comptés depuis le 1er janvier, la dernière de l'année prend les jours qui restent. Ce qui s'écarte : la source trie des centaines de cryptos et pèse par la capitalisation, que nous n'avons pas ; nous en avons 12 (cinq avant 2021), soit une crypto par groupe jusqu'en 2020, deux ensuite. Ces 12 sont de grosses cryptos d'aujourd'hui, choisies après coup, alors que la source garde les cryptos disparues : nos perdantes vendues à découvert sont toutes des survivantes. Le classement porte sur les 12 à la fois, que la passe joue l'univers ou les marchés hors univers (les autres sont lues dans le dépôt), et chaque passe ne compte que ses propres marchés. La jambe acheteuse seule se lit dans l'adaptation « achats seuls » du banc.

Relecture de la source : relu le 16 décembre 2026 : élan mesuré sur deux semaines, tris par cinquièmes pesés par la capitalisation, tri fait la semaine t et rendement mesuré la semaine suivante, seuil d'un million de dollars, définition des semaines et tableau des deux périodes (cinquième fort +2,4 % puis +2,1 % par semaine, faible -0,2 % puis +0,1 %) conformes ; les frais ne sont pas évoqués.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| cinquième le plus fort contre cinquième le plus faible, marchés de la source | 168 | +0,745 % | 0,051 % | +0,863 % | +0,6 | -0,378 % | -0,7 | +8,3 % | -3,5 % | +0,3 | ne tient pas |
| cinquième le plus fort contre cinquième le plus faible, BTCUSD (un des trois meilleurs marchés à la sélection) | 95 | +1,282 % | 0,048 % | +1,565 % | +0,9 | -0,274 % | -0,5 | +17,8 % | -2,6 % | +0,8 | ne tient pas |
| cinquième le plus fort contre cinquième le plus faible, ETHUSD (un des trois meilleurs marchés à la sélection) | 73 | +0,047 % | 0,055 % | -0,162 % | -0,1 | -0,495 % | -0,6 | -1,3 % | -4,3 % | -0,5 | perd, mangée par les frais |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| cinquième le plus fort contre cinquième le plus faible, marchés de la source | 734 | +0,626 % | 0,288 % | +0,416 % | +0,6 | -0,045 % | -0,1 | +2,5 % | -0,5 % | +0,7 | ne tient pas |
| cinquième le plus fort contre cinquième le plus faible, LTCUSD (un des trois meilleurs marchés à la sélection) | 79 | +2,959 % | 0,352 % | +5,221 % | +1,8 | -0,823 % | -0,9 | +43,9 % | -7,7 % | +1,6 | ne tient pas |
| cinquième le plus fort contre cinquième le plus faible, BCHUSD (un des trois meilleurs marchés à la sélection) | 100 | +0,839 % | 0,345 % | -0,445 % | -0,1 | +1,082 % | +0,6 | -4,8 % | +12,6 % | +0,4 | ne tient pas |
| cinquième le plus fort contre cinquième le plus faible, XRPUSD (un des trois meilleurs marchés à la sélection) | 91 | +0,156 % | 0,353 % | -1,143 % | -0,6 | +0,676 % | +0,5 | -12,6 % | +6,1 % | +0,2 | ne tient pas |

### VIX Stretches de Connors : acheter quand le VIX reste 5 % au-dessus de sa moyenne 10 jours

Source : Larry Connors et Cesar Alvarez (Short Term Trading Strategies That Work, partie « cinq stratégies pour suivre le marché »), d'après un résumé du livre ; rejoué sur un fil NexusFi et, en version brute, par CXO Advisory (https://thechartist.com.au/wp-content/uploads/2024/12/504/ShortTermTradingStrategiesThatWork.pdf). Aucun chiffre dans le résumé du livre (tests de 1995 à 2007). NexusFi : « juste 75 % du temps » sur le contrat E-mini de 1997 à mars 2011, 20 dollars de frais par aller-retour, sans nombre de trades ni gain moyen lisible. CXO Advisory, version brute tenue 5 jours, 1990 à 2007 : 196 % contre 322 % pour l'indice gardé.

Règle codée : indice au-dessus de sa moyenne 200 jours et VIX à 5 % ou plus au-dessus de sa moyenne 10 jours, trois jours de suite ou plus : achat à la clôture ; vente à la clôture quand le RSI(2) de l'indice dépasse 65. Sans stop. Le VIX est sa dernière clôture connue à la fin de chaque bougie, et ses moyennes sont prises sur nos bougies : un jour que le courtier cote sans clôture du VIX (bourse fermée) répète celle de la veille. Les bougies de séance (jusqu'à fin 2018 chez le courtier, et toutes celles de la source « seance ») ferment à 16 h à New York, un quart d'heure avant le VIX : un achat « à la clôture » y lit un VIX qui n'est pas encore tout à fait connu, comme dans le livre. Depuis 2019 les bougies du courtier ferment à minuit UTC, des heures après le VIX. La deuxième ligne achète donc à l'ouverture suivante. Deux hypothèses maison, pas des règles publiées : la même condition VIX ajoutée à l'entrée de l'IBS « B » et du TPS déjà au catalogue, pour voir ce que le filtre leur apporte. La règle annexe du livre (ne rien acheter quand le VIX est 5 % sous sa moyenne) n'ajoute rien à une règle qui exige le contraire.

Relecture de la source : résumé du livre, fil NexusFi et page de CXO relus le 16 décembre 2026 : les quatre lignes de la règle sont conformes mot pour mot ; aucun chiffre dans le résumé, tableaux de NexusFi illisibles, suite de l'étude de CXO payante. Calage du VIX contrôlé sur nos bougies (24 juin 2016, 16 mars 2020, 5 août 2024, 7 avril 2025 : la clôture du VIX du jour même).

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achat à la clôture, marchés de la source | 109 | +0,222 % | 0,008 % | -0,178 % | -0,4 | +0,594 % | +3,1 | -1,5 % | +6,5 % | +0,3 | ne tient pas |
| achat à la clôture, tous les marchés | 407 | +0,288 % | 0,009 % | -0,050 % | -0,2 | +0,524 % | +3,2 | -0,4 % | +5,6 % | +0,8 | ne tient pas |
| achat à l'ouverture suivante, marchés de la source | 109 | +0,257 % | 0,008 % | -0,103 % | -0,3 | +0,587 % | +3,1 | -0,8 % | +6,4 % | +0,4 | ne tient pas |
| achat à l'ouverture suivante, tous les marchés | 407 | +0,296 % | 0,009 % | -0,014 % | -0,1 | +0,512 % | +3,2 | -0,1 % | +5,5 % | +0,8 | ne tient pas |
| hypothèse maison : IBS « B » filtré par le VIX, marchés de la source | 74 | +0,864 % | 0,008 % | +0,563 % | +2,1 | +1,292 % | +5,1 | +3,6 % | +7,2 % | +3,5 | positive, sous la barre |
| hypothèse maison : IBS « B » filtré par le VIX, tous les marchés | 289 | +0,878 % | 0,009 % | +0,580 % | +3,3 | +1,324 % | +4,4 | +3,8 % | +6,7 % | +4,6 | confirmée |
| hypothèse maison : TPS filtré par le VIX, marchés de la source | 96 | +0,177 % | 0,002 % | +0,163 % | +3,1 | +0,119 % | +0,7 | +1,3 % | +1,0 % | +1,7 | trop peu de trades |
| hypothèse maison : TPS filtré par le VIX, tous les marchés | 334 | +0,097 % | 0,002 % | +0,054 % | +0,4 | +0,093 % | +0,8 | +0,4 % | +0,7 % | +0,4 | positive, sous la barre |
| hypothèse maison : IBS « B » filtré par le VIX, US100 (un des trois meilleurs marchés à la sélection) | 75 | +1,285 % | 0,006 % | +0,989 % | +3,3 | +1,729 % | +4,4 | +6,6 % | +9,2 % | +4,7 | confirmée |
| hypothèse maison : IBS « B » filtré par le VIX, US30 (un des trois meilleurs marchés à la sélection) | 70 | +0,612 % | 0,004 % | +0,406 % | +1,9 | +0,860 % | +2,2 | +2,7 % | +3,7 % | +2,3 | positive, sous la barre |
| hypothèse maison : IBS « B » filtré par le VIX, RTY (un des trois meilleurs marchés à la sélection) | 70 | +0,723 % | 0,018 % | +0,347 % | +1,2 | +1,328 % | +3,1 | +2,2 % | +6,4 % | +2,3 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achat à la clôture, marchés de la source | 26 | +0,580 % | 0,007 % | +0,354 % | +0,8 | +0,724 % | +2,2 | +2,8 % | +7,8 % | +1,2 | trop peu de trades |
| achat à la clôture, tous les marchés | 98 | +0,721 % | 0,010 % | +0,534 % | +1,6 | +0,771 % | +2,1 | +3,9 % | +8,3 % | +1,9 | trop peu de trades |
| achat à l'ouverture suivante, marchés de la source | 26 | +0,371 % | 0,006 % | +0,153 % | +0,3 | +0,576 % | +1,9 | +1,2 % | +6,2 % | +0,7 | trop peu de trades |
| achat à l'ouverture suivante, tous les marchés | 98 | +0,480 % | 0,009 % | +0,322 % | +1,0 | +0,557 % | +1,6 | +2,3 % | +6,0 % | +1,3 | trop peu de trades |
| hypothèse maison : IBS « B » filtré par le VIX, marchés de la source | 17 | +1,063 % | 0,008 % | +1,152 % | +4,1 | +0,310 % | +0,3 | +7,5 % | +1,3 % | +3,2 | trop peu de trades |
| hypothèse maison : IBS « B » filtré par le VIX, tous les marchés | 63 | +1,085 % | 0,012 % | +0,911 % | +3,1 | +1,110 % | +1,7 | +5,1 % | +5,4 % | +2,9 | trop peu de trades |
| hypothèse maison : TPS filtré par le VIX, marchés de la source | 17 | +0,015 % | 0,001 % | -0,157 % | -0,4 | +0,192 % | +2,8 | -0,8 % | +1,4 % | -0,3 | trop peu de trades |
| hypothèse maison : TPS filtré par le VIX, tous les marchés | 46 | +0,092 % | 0,001 % | -0,042 % | -0,1 | +0,252 % | +2,6 | -0,2 % | +1,1 % | +0,0 | trop peu de trades |

### Repli d'Alvarez : ordre limité sous la clôture, vente après la première clôture en hausse

Source : Cesar Alvarez (Alvarez Quant Trading, 5 août 2015 et 16 mars 2016) (https://alvarezquanttrading.com/blog/maximum-loss-stops-do-you-really-need-them/). Actions du Russell 1000, 2005 à mi-2015, portefeuille de 15 positions, frais non précisés : 14,1 % par an et 20,7 % de baisse maximale sans stop ; tout stop en pourcentage baisse le rendement (12,0 % avec un stop de 12 %).

Règle codée : clôture au-dessus de la moyenne 100 jours, sous la moyenne 5 jours, et trois plus bas de suite plus bas que le précédent : le lendemain seulement, achat à cours limité à la clôture moins 0,5 fois l'ATR(10) (au prix d'ouverture si elle est déjà dessous). Vente à l'ouverture qui suit la première clôture supérieure à celle de la veille, le soir de l'achat compris. Sans stop. Variante de l'article de 2016 : le signal est un RSI(2) qui passe sous 5, la vente suit un RSI(2) au-dessus de 30. Écarts : marché par marché, sans le portefeuille de la source (15 positions classées par volatilité, filtres de prix et de volume du Russell 1000).

Relecture de la source : les deux articles relus le 16 décembre 2026 : règles conformes mot pour mot ; tableaux en images, frais absents, aucune période de contrôle, et l'article de 2016 ne donne ni période ni chiffre dans son texte. Nos bougies d'actions couvrent aussi les cotations d'avant et d'après séance : de 2024 à 2026, un ordre servi sur dix ne l'est que hors séance.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trois plus bas de suite, vente après une clôture en hausse, marchés de la source | 204 | +1,449 % | 0,269 % | +0,972 % | +1,9 | +1,205 % | +2,1 | +2,3 % | +4,4 % | +2,5 | positive, sous la barre |
| trois plus bas de suite, vente après une clôture en hausse, tous les marchés | 845 | +0,483 % | 0,090 % | +0,206 % | +1,2 | +0,473 % | +2,3 | +0,8 % | +1,8 % | +2,5 | positive, sous la barre |
| trois plus bas de suite, vente après une clôture en hausse, matières premières | 130 | -0,038 % | 0,075 % | -0,138 % | -0,4 | -0,231 % | -0,5 | -0,3 % | -0,7 % | -0,5 | perd même sans frais |
| trois plus bas de suite, vente après une clôture en hausse, crypto | 44 | +0,629 % | 0,074 % | -0,022 % | -0,0 | +0,763 % | +0,9 | -0,0 % | +2,4 % | +0,8 | trop peu de trades |
| trois plus bas de suite, vente après une clôture en hausse, devises | 105 | +0,031 % | 0,008 % | -0,027 % | -0,2 | +0,032 % | +0,3 | -0,1 % | +0,1 % | +0,3 | ne tient pas |
| trois plus bas de suite, vente après une clôture en hausse, indices | 362 | +0,238 % | 0,019 % | +0,111 % | +0,5 | +0,200 % | +1,5 | +0,4 % | +0,9 % | +1,4 | positive, sous la barre |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, marchés de la source | 48 | +2,909 % | 0,233 % | +2,228 % | +1,6 | +2,879 % | +2,3 | +1,0 % | +2,7 % | +2,4 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, tous les marchés | 277 | +1,019 % | 0,068 % | +0,745 % | +2,1 | +1,028 % | +2,9 | +0,8 % | +1,3 % | +3,1 | positive, sous la barre |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, matières premières | 50 | +0,228 % | 0,070 % | +0,021 % | +0,0 | +0,194 % | +0,2 | +0,0 % | +0,2 % | +0,1 | positive, sous la barre |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, crypto | 22 | +3,973 % | 0,077 % | +7,640 % | +3,4 | +1,521 % | +1,5 | +6,1 % | +2,7 % | +3,0 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, devises | 38 | +0,106 % | 0,008 % | +0,154 % | +0,9 | -0,040 % | -0,2 | +0,1 % | -0,1 % | +0,6 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, indices | 119 | +0,334 % | 0,018 % | +0,052 % | +0,1 | +0,536 % | +2,4 | +0,1 % | +0,8 % | +1,0 | positive, sous la barre |
| trois plus bas de suite, vente après une clôture en hausse, EU50 (un des trois meilleurs marchés à la sélection) | 47 | +0,223 % | 0,049 % | +0,053 % | +0,2 | +0,218 % | +0,9 | +0,2 % | +0,8 % | +1,0 | positive, sous la barre |
| trois plus bas de suite, vente après une clôture en hausse, FR40 (un des trois meilleurs marchés à la sélection) | 46 | +0,092 % | 0,016 % | -0,056 % | -0,2 | +0,137 % | +0,4 | -0,2 % | +0,5 % | +0,5 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trois plus bas de suite, vente après une clôture en hausse, marchés de la source | 413 | +0,797 % | 0,244 % | +0,011 % | +0,0 | +1,089 % | +2,0 | -0,6 % | +3,7 % | +1,8 | positive, sous la barre |
| trois plus bas de suite, vente après une clôture en hausse, tous les marchés | 1189 | +0,357 % | 0,188 % | -0,253 % | -1,3 | +0,513 % | +1,5 | -1,3 % | +1,7 % | +1,3 | ne tient pas |
| trois plus bas de suite, vente après une clôture en hausse, matières premières | 108 | -0,388 % | 0,273 % | -1,137 % | -2,6 | -0,085 % | -0,2 | -2,6 % | -0,2 % | -1,4 | perd même sans frais |
| trois plus bas de suite, vente après une clôture en hausse, crypto | 154 | +0,454 % | 0,502 % | -2,243 % | -1,0 | +0,462 % | +0,4 | -3,6 % | +1,4 % | +0,4 | trop peu de trades |
| trois plus bas de suite, vente après une clôture en hausse, devises | 233 | -0,024 % | 0,017 % | -0,149 % | -2,0 | +0,063 % | +0,6 | -0,4 % | +0,2 % | -0,3 | ne tient pas |
| trois plus bas de suite, vente après une clôture en hausse, indices | 281 | +0,260 % | 0,042 % | +0,082 % | +0,5 | +0,232 % | +1,4 | +0,2 % | +1,0 % | +1,9 | positive, sous la barre |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, marchés de la source | 170 | +0,899 % | 0,222 % | +0,632 % | +1,4 | +0,507 % | +1,1 | +0,8 % | +0,7 % | +2,0 | positive, sous la barre |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, tous les marchés | 488 | +0,835 % | 0,201 % | +0,330 % | +1,1 | +0,832 % | +2,2 | +0,8 % | +1,1 % | +2,9 | positive, sous la barre |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, matières premières | 37 | -0,929 % | 0,307 % | -1,762 % | -1,3 | +0,070 % | +0,0 | -1,8 % | +0,0 % | -1,0 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, crypto | 84 | +2,985 % | 0,509 % | +2,629 % | +1,2 | +2,152 % | +1,9 | +2,8 % | +3,1 % | +2,8 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, devises | 79 | -0,120 % | 0,017 % | -0,112 % | -0,8 | -0,319 % | -1,0 | -0,1 % | -0,3 % | -0,8 | perd même sans frais |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, indices | 118 | +0,406 % | 0,039 % | +0,180 % | +0,7 | +0,451 % | +1,7 | +0,2 % | +0,8 % | +1,9 | positive, sous la barre |
| trois plus bas de suite, vente après une clôture en hausse, NFLX (un des trois meilleurs marchés à la sélection) | 42 | +0,533 % | 0,260 % | +0,123 % | +0,1 | +0,387 % | +0,5 | +0,5 % | +1,1 % | +0,3 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| trois plus bas de suite, vente après une clôture en hausse, marchés de la source | 76 | +1,658 % | 0,152 % | +1,888 % | +2,5 | +0,308 % | +0,1 | +6,4 % | +0,9 % | +1,7 | positive, sous la barre |
| trois plus bas de suite, vente après une clôture en hausse, tous les marchés | 227 | +0,814 % | 0,077 % | +0,827 % | +2,2 | +0,268 % | +0,4 | +2,6 % | +0,8 % | +2,1 | positive, sous la barre |
| trois plus bas de suite, vente après une clôture en hausse, matières premières | 26 | -0,202 % | 0,099 % | -0,665 % | -0,7 | +0,670 % | +0,5 | -1,7 % | +1,1 % | -0,5 | trop peu de trades |
| trois plus bas de suite, vente après une clôture en hausse, crypto | 15 | +2,014 % | 0,076 % | +1,898 % | +0,9 | +1,373 % | n. d. | +5,7 % | +2,2 % | +1,2 | trop peu de trades |
| trois plus bas de suite, vente après une clôture en hausse, devises | 24 | +0,196 % | 0,048 % | +0,263 % | +1,4 | -0,108 % | -0,9 | +0,7 % | -0,3 % | +1,9 | trop peu de trades |
| trois plus bas de suite, vente après une clôture en hausse, indices | 86 | +0,338 % | 0,013 % | +0,287 % | +1,5 | +0,149 % | +0,7 | +1,1 % | +0,5 % | +2,0 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, marchés de la source | 18 | +2,244 % | 0,178 % | +1,378 % | +2,4 | +2,754 % | +1,0 | +0,9 % | +3,0 % | +1,9 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, tous les marchés | 70 | +0,681 % | 0,075 % | +0,453 % | +1,1 | +0,631 % | +0,7 | +0,4 % | +0,7 % | +1,5 | positive, sous la barre |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, matières premières | 6 | -1,669 % | 0,068 % | -0,755 % | -0,4 | -3,904 % | n. d. | -0,5 % | -2,8 % | -1,1 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, crypto | 8 | +1,334 % | 0,100 % | +1,079 % | +0,5 | n. d. % | n. d. | +2,2 % | n. d. % | +0,5 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, devises | 10 | -0,089 % | 0,049 % | -0,177 % | -0,5 | -0,182 % | -0,5 | -0,2 % | -0,3 % | -0,4 | trop peu de trades |
| RSI(2) qui passe sous 5, vente après un RSI(2) au-dessus de 30, indices | 28 | +0,269 % | 0,013 % | +0,120 % | +0,4 | +0,207 % | +0,5 | +0,1 % | +0,3 % | +1,0 | trop peu de trades |

### Multiple Days Down de Connors : quatre clôtures en baisse sur cinq, sous la moyenne 5 jours

Source : Larry Connors et Cesar Alvarez (High Probability ETF Trading), d'après Autochartist qui cite le test de Sanz Prophet (https://trader.autochartist.com/?p=66774). Sanz Prophet, panier de 20 ETF mondiaux, janvier 2002 à août 2012, achats et ventes : 1 901 trades, 71 % de gagnants, 9,44 % par an, baisse maximale 13,37 %. Frais non indiqués.

Règle codée : achat à la clôture si elle est au-dessus de la moyenne 200 jours, sous la moyenne 5 jours, et si quatre des cinq dernières clôtures sont en baisse sur la veille ; vente à la première clôture au-dessus de la moyenne 5 jours. Miroir à la vente sous la moyenne 200 jours (quatre hausses sur cinq, au-dessus de la moyenne 5 jours, rachat dessous). La source joue les deux sens ensemble : c'est la première ligne ; chaque sens est aussi joué seul. Sans stop. Le billet ne dit pas quand l'ordre est servi : à la clôture, comme les autres règles du livre. La version en deux achats du livre n'est pas reprise : sa règle n'a été lue dans aucune source ouverte.

Relecture de la source : billet relu le 16 décembre 2026 : règle (quatre clôtures sur cinq, moyennes 5 et 200 jours, les deux sens) et chiffres conformes ; il ne dit ni le moment de l'ordre, ni les frais, ne sépare pas achats et ventes et n'a pas de période de contrôle.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achats et ventes, marchés de la source | 1023 | +0,134 % | 0,020 % | +0,062 % | +0,5 | -0,018 % | -0,1 | +0,6 % | -0,2 % | +1,3 | ne tient pas |
| achats et ventes, tous les marchés | 2913 | +0,258 % | 0,090 % | +0,194 % | +1,3 | -0,063 % | -0,3 | +3,7 % | -0,8 % | +1,2 | ne tient pas |
| achats et ventes, matières premières | 501 | -0,168 % | 0,082 % | -0,341 % | -1,4 | -0,305 % | -0,9 | -3,4 % | -3,5 % | -0,9 | perd même sans frais |
| achats et ventes, crypto | 281 | +0,738 % | 0,075 % | +0,536 % | +0,7 | +0,567 % | +1,4 | +7,7 % | +10,0 % | +1,1 | positive, sous la barre |
| achats et ventes, devises | 419 | -0,002 % | 0,008 % | -0,130 % | -1,9 | +0,056 % | +0,8 | -1,5 % | +0,7 % | +0,0 | ne tient pas |
| achats et ventes, actions | 689 | +0,715 % | 0,256 % | +1,080 % | +2,2 | -0,282 % | -0,6 | +11,3 % | -3,2 % | +1,0 | ne tient pas |
| achats seuls (Multiple Days Down), marchés de la source | 700 | +0,207 % | 0,019 % | +0,025 % | +0,2 | +0,154 % | +1,2 | +0,2 % | +1,5 % | +0,8 | positive, sous la barre |
| achats seuls (Multiple Days Down), tous les marchés | 1772 | +0,455 % | 0,093 % | +0,252 % | +1,3 | +0,258 % | +1,4 | +1,7 % | +2,2 % | +0,6 | positive, sous la barre |
| achats seuls (Multiple Days Down), matières premières | 260 | +0,046 % | 0,077 % | +0,042 % | +0,1 | -0,388 % | -0,8 | +0,2 % | -2,4 % | -0,8 | ne tient pas |
| achats seuls (Multiple Days Down), crypto | 151 | +1,242 % | 0,075 % | +0,895 % | +0,7 | +1,009 % | +2,5 | +5,9 % | +10,9 % | +0,8 | positive, sous la barre |
| achats seuls (Multiple Days Down), devises | 205 | -0,034 % | 0,008 % | -0,223 % | -1,9 | +0,062 % | +0,7 | -1,0 % | +0,5 % | -0,5 | ne tient pas |
| achats seuls (Multiple Days Down), actions | 456 | +1,029 % | 0,260 % | +0,912 % | +1,5 | +0,454 % | +1,0 | +3,9 % | +3,7 % | +0,5 | positive, sous la barre |
| ventes seules (Multiple Days Up), marchés de la source | 323 | -0,025 % | 0,023 % | +0,116 % | +0,4 | -0,952 % | -2,0 | +0,5 % | -1,7 % | +1,0 | ne tient pas |
| ventes seules (Multiple Days Up), tous les marchés | 1141 | -0,048 % | 0,086 % | +0,127 % | +0,6 | -0,866 % | -1,9 | +2,0 % | -3,0 % | +1,2 | ne tient pas |
| ventes seules (Multiple Days Up), matières premières | 241 | -0,399 % | 0,088 % | -0,733 % | -2,2 | -0,206 % | -0,4 | -3,6 % | -1,1 % | -0,4 | perd même sans frais |
| ventes seules (Multiple Days Up), crypto | 130 | +0,152 % | 0,075 % | +0,228 % | +0,3 | -0,142 % | -0,2 | +1,8 % | -1,0 % | +0,7 | ne tient pas |
| ventes seules (Multiple Days Up), devises | 214 | +0,030 % | 0,008 % | -0,069 % | -0,8 | +0,045 % | +0,4 | -0,5 % | +0,2 % | +0,5 | ne tient pas |
| ventes seules (Multiple Days Up), actions | 233 | +0,100 % | 0,249 % | +1,325 % | +1,7 | -2,254 % | -1,6 | +7,5 % | -6,9 % | +0,9 | ne tient pas |
| achats et ventes, US30 (un des trois meilleurs marchés à la sélection) | 134 | +0,256 % | 0,004 % | +0,302 % | +1,8 | -0,109 % | -0,5 | +3,4 % | -1,2 % | +1,7 | ne tient pas |
| achats et ventes, SHOP (un des trois meilleurs marchés à la sélection) | 113 | +1,255 % | 0,664 % | +0,976 % | +1,4 | -0,095 % | -0,1 | +9,6 % | -1,2 % | +2,1 | ne tient pas |
| achats seuls (Multiple Days Down), AMD (un des trois meilleurs marchés à la sélection) | 96 | +1,652 % | 0,093 % | +1,596 % | +1,4 | +1,201 % | +1,5 | +11,9 % | +11,0 % | +1,0 | positive, sous la barre |
| ventes seules (Multiple Days Up), actions, marché calme (adaptation retenue) | 84 | -0,359 % | 0,216 % | +2,218 % | +3,7 | -3,957 % | -1,5 | +2,8 % | -4,8 % | +0,1 | pas confirmée |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achats et ventes, marchés de la source | 942 | +0,022 % | 0,046 % | -0,094 % | -0,6 | -0,099 % | -0,8 | -1,0 % | -1,2 % | +0,2 | perd, mangée par les frais |
| achats et ventes, tous les marchés | 4961 | +0,151 % | 0,228 % | -0,012 % | -0,1 | -0,334 % | -1,8 | -1,5 % | -4,4 % | +1,2 | perd, mangée par les frais |
| achats et ventes, matières premières | 485 | +0,086 % | 0,294 % | -0,345 % | -1,5 | -0,170 % | -0,6 | -3,8 % | -2,0 % | +0,6 | perd, mangée par les frais |
| achats et ventes, crypto | 1083 | -0,014 % | 0,502 % | -0,338 % | -0,5 | -0,758 % | -1,9 | -6,6 % | -13,2 % | -0,1 | perd même sans frais |
| achats et ventes, devises | 942 | +0,039 % | 0,017 % | -0,021 % | -0,4 | -0,061 % | -1,0 | -0,2 % | -0,7 % | +1,4 | perd, mangée par les frais |
| achats et ventes, actions | 1509 | +0,439 % | 0,255 % | +0,310 % | +1,7 | -0,176 % | -0,5 | +2,1 % | -2,1 % | +1,8 | ne tient pas |
| achats seuls (Multiple Days Down), marchés de la source | 573 | +0,145 % | 0,043 % | -0,098 % | -0,5 | +0,115 % | +1,0 | -0,5 % | +1,1 % | +0,4 | ne tient pas |
| achats seuls (Multiple Days Down), tous les marchés | 2685 | +0,422 % | 0,205 % | +0,124 % | +0,9 | +0,076 % | +0,4 | -0,1 % | +0,6 % | +1,6 | positive, sous la barre |
| achats seuls (Multiple Days Down), matières premières | 228 | +0,355 % | 0,299 % | +0,039 % | +0,1 | -0,152 % | -0,3 | +0,3 % | -0,7 % | +0,9 | ne tient pas |
| achats seuls (Multiple Days Down), crypto | 421 | +0,808 % | 0,502 % | +0,546 % | +0,6 | -0,103 % | -0,3 | -1,5 % | -0,8 % | +1,5 | ne tient pas |
| achats seuls (Multiple Days Down), devises | 460 | +0,046 % | 0,017 % | +0,011 % | +0,2 | -0,065 % | -0,7 | +0,1 % | -0,4 % | +1,1 | ne tient pas |
| achats seuls (Multiple Days Down), actions | 1003 | +0,607 % | 0,237 % | +0,248 % | +1,1 | +0,265 % | +0,6 | +1,1 % | +2,3 % | +0,8 | positive, sous la barre |
| ventes seules (Multiple Days Up), marchés de la source | 369 | -0,169 % | 0,050 % | -0,090 % | -0,4 | -1,060 % | -2,5 | -0,5 % | -2,3 % | -0,1 | perd même sans frais |
| ventes seules (Multiple Days Up), tous les marchés | 2276 | -0,170 % | 0,255 % | -0,153 % | -0,7 | -0,914 % | -2,6 | -1,5 % | -5,0 % | +0,2 | perd même sans frais |
| ventes seules (Multiple Days Up), matières premières | 257 | -0,152 % | 0,290 % | -0,735 % | -2,0 | -0,183 % | -0,6 | -4,0 % | -1,3 % | +0,0 | perd même sans frais |
| ventes seules (Multiple Days Up), crypto | 662 | -0,536 % | 0,501 % | -0,697 % | -0,9 | -1,285 % | -2,0 | -5,1 % | -12,4 % | -0,8 | perd même sans frais |
| ventes seules (Multiple Days Up), devises | 482 | +0,032 % | 0,017 % | -0,051 % | -0,6 | -0,057 % | -0,8 | -0,3 % | -0,3 % | +1,1 | perd, mangée par les frais |
| ventes seules (Multiple Days Up), actions | 506 | +0,107 % | 0,291 % | +0,414 % | +1,2 | -1,288 % | -1,7 | +1,0 % | -4,5 % | +2,0 | ne tient pas |
| achats et ventes, MU (un des trois meilleurs marchés à la sélection) | 142 | +1,740 % | 0,070 % | +1,264 % | +3,1 | +2,291 % | +2,4 | +15,0 % | +27,2 % | +3,7 | pas confirmée |
| achats seuls (Multiple Days Down), MU (un des trois meilleurs marchés à la sélection) | 90 | +1,915 % | 0,071 % | +1,288 % | +2,7 | +2,388 % | +2,5 | +8,5 % | +22,3 % | +2,6 | positive, sous la barre |
| achats et ventes, MSFT (un des trois meilleurs marchés à la sélection) | 135 | +0,775 % | 0,103 % | +0,717 % | +2,7 | +0,408 % | +0,9 | +7,4 % | +5,4 % | +2,7 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achats et ventes, marchés de la source | 203 | -0,006 % | 0,015 % | -0,114 % | -0,4 | -0,115 % | -0,4 | -0,8 % | -1,4 % | -0,2 | perd même sans frais |
| achats et ventes, tous les marchés | 661 | +0,572 % | 0,083 % | +0,578 % | +1,6 | +0,181 % | +0,5 | +4,4 % | +2,1 % | +1,7 | positive, sous la barre |
| achats et ventes, matières premières | 101 | +0,543 % | 0,090 % | +0,866 % | +1,6 | -0,350 % | -0,5 | +6,6 % | -3,7 % | +0,3 | ne tient pas |
| achats et ventes, crypto | 71 | +1,265 % | 0,084 % | +1,174 % | +1,7 | +0,971 % | +1,6 | +12,6 % | +14,5 % | +2,3 | positive, sous la barre |
| achats et ventes, devises | 75 | +0,151 % | 0,048 % | +0,088 % | +0,9 | -0,002 % | -0,0 | +0,7 % | -0,0 % | +2,8 | ne tient pas |
| achats et ventes, actions | 211 | +1,060 % | 0,158 % | +1,088 % | +1,0 | +0,502 % | +0,6 | +8,0 % | +6,3 % | +1,2 | positive, sous la barre |
| achats seuls (Multiple Days Down), marchés de la source | 170 | +0,139 % | 0,014 % | -0,114 % | -0,3 | +0,177 % | +1,1 | -0,7 % | +1,8 % | -0,0 | ne tient pas |
| achats seuls (Multiple Days Down), tous les marchés | 443 | +0,541 % | 0,072 % | +0,580 % | +1,3 | +0,017 % | +0,0 | +3,2 % | +0,1 % | +0,8 | positive, sous la barre |
| achats seuls (Multiple Days Down), matières premières | 54 | +0,575 % | 0,082 % | +1,102 % | +1,5 | -1,089 % | -0,7 | +5,1 % | -4,9 % | -0,2 | trop peu de trades |
| achats seuls (Multiple Days Down), crypto | 33 | +1,687 % | 0,065 % | +1,391 % | +1,5 | +1,628 % | +1,9 | +9,4 % | +5,2 % | +2,0 | trop peu de trades |
| achats seuls (Multiple Days Down), devises | 45 | +0,092 % | 0,050 % | -0,013 % | -0,1 | +0,017 % | +0,1 | -0,1 % | +0,1 % | +1,2 | trop peu de trades |
| achats seuls (Multiple Days Down), actions | 141 | +0,886 % | 0,147 % | +0,999 % | +0,9 | -0,050 % | -0,0 | +5,7 % | -0,3 % | +0,6 | ne tient pas |
| ventes seules (Multiple Days Up), marchés de la source | 33 | -0,757 % | 0,017 % | -0,116 % | -0,2 | -2,180 % | -1,1 | -0,2 % | -3,2 % | -0,3 | trop peu de trades |
| ventes seules (Multiple Days Up), tous les marchés | 218 | +0,637 % | 0,106 % | +0,571 % | +0,9 | +0,442 % | +0,7 | +1,3 % | +2,0 % | +1,8 | positive, sous la barre |
| ventes seules (Multiple Days Up), matières premières | 47 | +0,506 % | 0,100 % | +0,503 % | +0,8 | +0,197 % | +0,3 | +1,5 % | +1,2 % | +1,0 | trop peu de trades |
| ventes seules (Multiple Days Up), crypto | 38 | +0,898 % | 0,100 % | +0,806 % | +0,6 | +0,792 % | +1,1 | +3,2 % | +9,3 % | +1,2 | trop peu de trades |
| ventes seules (Multiple Days Up), devises | 30 | +0,240 % | 0,045 % | +0,202 % | +1,6 | -0,055 % | -0,2 | +0,8 % | -0,1 % | +3,5 | trop peu de trades |
| ventes seules (Multiple Days Up), actions | 70 | +1,410 % | 0,180 % | +1,399 % | +0,6 | +1,130 % | +1,0 | +2,3 % | +6,7 % | +1,5 | trop peu de trades |

### %b de Bollinger de Connors : trois jours sous 0,2 au-dessus de la moyenne 200 jours

Source : Larry Connors et Cesar Alvarez (High Probability ETF Trading), d'après un script TradingView ouvert et le tableau de règles d'Oxford Capital Strategies (https://oxfordstrat.com/?p=5109). Aucun chiffre lisible. Oxford Capital Strategies, 42 marchés à terme, 1980 à 2011 : note D sur une échelle de A à D.

Règle codée : bandes de Bollinger sur 5 jours à 1 écart-type ; %b = (clôture - bande basse) / (bande haute - bande basse). Clôture au-dessus de la moyenne 200 jours et %b sous 0,2 trois jours de suite : achat à la clôture ; vente à la clôture quand %b dépasse 0,8. Sans stop : c'est la règle de Connors telle que le script TradingView (in.tradingview.com/script/yXkWPSlU) la donne, avec les réglages des bandes du tableau d'Oxford. Deuxième ligne, la version d'Oxford : entrée à l'ouverture suivante, stop à 6 fois l'ATR(20), et le miroir à la vente sous la moyenne 200 jours (%b au-dessus de 0,8 trois jours, rachat sous 0,2). Écart-type calculé sur les 5 jours sans correction (convention des bandes). La version en deux achats du livre n'est pas reprise.

Relecture de la source : les deux pages relues le 16 décembre 2026 : règles conformes ; le script ne donne pas les réglages des bandes (5 jours et 1 écart-type sont les réglages par défaut d'Oxford). Oxford écrit « vente à la clôture après un %b au-dessus de 0,8 », lu ici comme la clôture du jour même, et ne donne ses résultats qu'en images.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Connors : achat à la clôture, sans stop, marchés de la source | 619 | +0,312 % | 0,019 % | +0,123 % | +0,5 | +0,214 % | +1,5 | +0,7 % | +1,9 % | +1,0 | positive, sous la barre |
| Connors : achat à la clôture, sans stop, tous les marchés | 1576 | +0,493 % | 0,093 % | +0,300 % | +1,5 | +0,224 % | +1,0 | +1,5 % | +1,7 % | +0,2 | positive, sous la barre |
| Connors : achat à la clôture, sans stop, matières premières | 248 | +0,179 % | 0,076 % | +0,096 % | +0,2 | -0,159 % | -0,4 | +0,4 % | -1,0 % | -0,4 | ne tient pas |
| Connors : achat à la clôture, sans stop, crypto | 137 | +0,447 % | 0,075 % | +0,178 % | +0,2 | +0,020 % | +0,0 | +1,1 % | +0,2 % | -0,5 | positive, sous la barre |
| Connors : achat à la clôture, sans stop, devises | 176 | -0,030 % | 0,008 % | -0,131 % | -1,3 | -0,049 % | -0,3 | -0,6 % | -0,3 % | -0,4 | perd même sans frais |
| Connors : achat à la clôture, sans stop, actions | 396 | +1,220 % | 0,263 % | +1,153 % | +2,1 | +0,556 % | +0,9 | +3,6 % | +4,0 % | +0,2 | positive, sous la barre |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), marchés de la source | 922 | +0,126 % | 0,020 % | +0,133 % | +0,7 | -0,192 % | -0,9 | +1,2 % | -2,0 % | +1,1 | ne tient pas |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), tous les marchés | 2633 | +0,169 % | 0,090 % | +0,207 % | +1,2 | -0,329 % | -1,4 | +4,0 % | -3,6 % | +0,5 | ne tient pas |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), matières premières | 461 | -0,117 % | 0,081 % | -0,299 % | -0,9 | -0,274 % | -0,7 | -2,7 % | -3,0 % | -0,5 | perd même sans frais |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), crypto | 271 | -0,038 % | 0,075 % | -0,346 % | -0,4 | -0,124 % | -0,2 | -5,0 % | -2,0 % | -0,7 | perd même sans frais |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), devises | 369 | +0,058 % | 0,008 % | -0,047 % | -0,6 | +0,044 % | +0,4 | -0,5 % | +0,5 % | +1,0 | ne tient pas |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), actions | 610 | +0,607 % | 0,257 % | +1,357 % | +2,8 | -0,726 % | -1,1 | +14,2 % | -7,4 % | +0,6 | ne tient pas |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), SHOP (un des trois meilleurs marchés à la sélection) | 100 | +1,107 % | 0,666 % | +2,258 % | +3,8 | -1,928 % | -1,4 | +19,0 % | -22,6 % | +1,4 | pas confirmée |
| Connors : achat à la clôture, sans stop, AMD (un des trois meilleurs marchés à la sélection) | 87 | +2,453 % | 0,093 % | +1,997 % | +2,5 | +2,599 % | +2,5 | +13,4 % | +21,8 % | +2,0 | positive, sous la barre |
| Connors : achat à la clôture, sans stop, UK100 (un des trois meilleurs marchés à la sélection) | 77 | +0,378 % | 0,029 % | +0,458 % | +2,4 | -0,127 % | -0,4 | +2,7 % | -1,0 % | +1,8 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Connors : achat à la clôture, sans stop, marchés de la source | 503 | +0,147 % | 0,044 % | -0,245 % | -0,7 | +0,228 % | +1,4 | -1,2 % | +1,9 % | +0,1 | ne tient pas |
| Connors : achat à la clôture, sans stop, tous les marchés | 2446 | +0,294 % | 0,200 % | +0,001 % | +0,0 | -0,121 % | -0,5 | -0,8 % | -0,8 % | +0,2 | ne tient pas |
| Connors : achat à la clôture, sans stop, matières premières | 224 | -0,038 % | 0,289 % | -0,363 % | -0,9 | -0,555 % | -1,4 | -1,7 % | -3,1 % | -0,8 | perd même sans frais |
| Connors : achat à la clôture, sans stop, crypto | 394 | +0,225 % | 0,500 % | -1,109 % | -0,9 | -0,372 % | -0,6 | -4,4 % | -2,6 % | -0,1 | perd, mangée par les frais |
| Connors : achat à la clôture, sans stop, devises | 432 | -0,052 % | 0,017 % | -0,129 % | -1,5 | -0,131 % | -1,1 | -0,6 % | -0,7 % | -0,6 | perd même sans frais |
| Connors : achat à la clôture, sans stop, actions | 893 | +0,659 % | 0,221 % | +0,536 % | +2,0 | -0,038 % | -0,1 | +2,3 % | -0,3 % | +0,7 | ne tient pas |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), marchés de la source | 843 | +0,108 % | 0,048 % | +0,003 % | +0,0 | -0,074 % | -0,4 | +0,0 % | -0,7 % | +0,9 | ne tient pas |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), tous les marchés | 4495 | +0,083 % | 0,226 % | +0,011 % | +0,1 | -0,564 % | -2,3 | -1,0 % | -6,6 % | +0,5 | ne tient pas |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), matières premières | 459 | +0,072 % | 0,298 % | -0,301 % | -1,2 | -0,323 % | -1,1 | -3,2 % | -3,8 % | +0,4 | perd, mangée par les frais |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), crypto | 954 | -0,300 % | 0,501 % | -0,661 % | -0,8 | -1,077 % | -2,0 | -5,8 % | -16,5 % | -0,7 | perd même sans frais |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), devises | 862 | -0,055 % | 0,017 % | -0,153 % | -2,2 | -0,117 % | -1,4 | -1,5 % | -1,3 % | -0,6 | perd même sans frais |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), actions | 1377 | +0,422 % | 0,252 % | +0,511 % | +2,2 | -0,566 % | -1,1 | +3,1 % | -6,0 % | +1,6 | ne tient pas |
| Connors : achat à la clôture, sans stop, MSFT (un des trois meilleurs marchés à la sélection) | 93 | +0,825 % | 0,103 % | +0,907 % | +4,4 | -0,223 % | -0,3 | +7,7 % | -1,4 % | +2,3 | pas confirmée |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), MSFT (un des trois meilleurs marchés à la sélection) | 118 | +0,827 % | 0,103 % | +0,866 % | +3,5 | +0,133 % | +0,2 | +8,7 % | +1,2 % | +2,6 | pas confirmée |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), MU (un des trois meilleurs marchés à la sélection) | 126 | +2,007 % | 0,070 % | +1,614 % | +3,0 | +2,339 % | +2,3 | +16,5 % | +26,0 % | +3,8 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Connors : achat à la clôture, sans stop, marchés de la source | 147 | +0,193 % | 0,013 % | -0,111 % | -0,3 | +0,212 % | +0,9 | -0,5 % | +2,0 % | -0,2 | ne tient pas |
| Connors : achat à la clôture, sans stop, tous les marchés | 401 | +0,635 % | 0,074 % | +0,652 % | +1,2 | +0,058 % | +0,1 | +3,2 % | +0,4 % | +0,5 | positive, sous la barre |
| Connors : achat à la clôture, sans stop, matières premières | 56 | +0,105 % | 0,084 % | +0,301 % | +0,5 | -0,829 % | -0,6 | +1,4 % | -4,2 % | -1,1 | trop peu de trades |
| Connors : achat à la clôture, sans stop, crypto | 37 | -0,284 % | 0,070 % | +0,769 % | +0,8 | -4,660 % | -0,9 | +5,2 % | -24,8 % | +0,0 | trop peu de trades |
| Connors : achat à la clôture, sans stop, devises | 35 | +0,264 % | 0,059 % | +0,092 % | +0,5 | +0,246 % | +1,5 | +0,3 % | +1,1 % | +1,9 | trop peu de trades |
| Connors : achat à la clôture, sans stop, actions | 126 | +1,758 % | 0,145 % | +1,629 % | +1,2 | +1,210 % | +1,1 | +8,4 % | +7,1 % | +0,9 | positive, sous la barre |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), marchés de la source | 176 | -0,312 % | 0,014 % | -0,505 % | -1,1 | -0,319 % | -0,8 | -2,9 % | -3,6 % | -1,2 | perd même sans frais |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), tous les marchés | 610 | +0,260 % | 0,088 % | +0,274 % | +0,6 | -0,138 % | -0,3 | +1,9 % | -1,6 % | +0,4 | ne tient pas |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), matières premières | 95 | +0,234 % | 0,089 % | +0,081 % | +0,1 | +0,070 % | +0,1 | +0,5 % | +0,8 % | -0,5 | trop peu de trades |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), crypto | 79 | +0,272 % | 0,090 % | +0,557 % | +0,7 | -0,701 % | -0,5 | +6,5 % | -11,9 % | +0,4 | ne tient pas |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), devises | 66 | +0,234 % | 0,053 % | +0,095 % | +0,5 | +0,164 % | +1,4 | +0,6 % | +1,6 % | +2,4 | trop peu de trades |
| Oxford : achats et ventes à l'ouverture suivante, stop à 6 ATR(20), actions | 194 | +0,796 % | 0,165 % | +0,983 % | +0,9 | +0,052 % | +0,1 | +6,6 % | +0,6 % | +0,8 | positive, sous la barre |

### ConnorsRSI avec achat à cours limité sous la clôture

Source : Cesar Alvarez (15 mars 2017) ; guide « ConnorsRSI Pullbacks » de Connors Research (https://alvarezquanttrading.com/blog/simple-connorsrsi-strategy-on-sp500-stocks/). Alvarez, actions du S&P 500, 2007 à 2016 : plusieurs réglages au-dessus de 20 % par an avec moins de 25 % de baisse maximale, chiffres en images ; il dit ne trader aucun des premiers. Guide, sans frais, 2001 à 2012 : 472 trades à +14,97 % en moyenne avec une limite 10 % sous la clôture.

Règle codée : ConnorsRSI(3,2,100) : moyenne du RSI(3), du RSI(2) de la série de hausses ou de baisses de suite, et du rang du rendement du jour parmi les 100 précédents. Version d'Alvarez : moins de 20 jours depuis une clôture au plus haut de 39 semaines (195 jours) et ConnorsRSI sous 20 : le lendemain seulement, achat à cours limité 1 % sous la clôture ; vente à l'ouverture qui suit un ConnorsRSI au-dessus de 65. Sans stop. Alvarez ne retient aucun réglage : celui-ci a été fixé d'avance dans sa grille, sans regarder nos cours (20 jours parmi 10 à 30, seuil 20 parmi 10 à 40, limite 1 % parmi 0,5 à 2 %, sortie 65 parmi 50, 55, 65 et 70) ; ce n'est pas un réglage publié. Version du guide : ADX(10) au-dessus de 30, plus bas du jour au moins 2 % sous la clôture de la veille, clôture dans le quart bas de la bougie, ConnorsRSI sous 15, limite 4 % sous la clôture, vente à la clôture quand le ConnorsRSI dépasse 50 : le coin de la grille du guide qui donne le plus de signaux, choisi d'avance ; ses lignes vantées (limite à 10 %) ne se déclenchent presque jamais sur une poignée d'actions. Écarts : marché par marché, sans portefeuille ni filtres de prix et de volume.

Relecture de la source : article et guide relus le 16 décembre 2026 : formule et règles conformes ; Alvarez lit le plus haut de 39 semaines sur les clôtures de 195 jours. Son article ne dit ni ses frais, ni si les actions sont les membres de l'indice à chaque date ; un lecteur n'a pas retrouvé ses chiffres. Guide sans frais, lignes choisies après coup. Chez nous, la version du guide vend le soir même un achat sur cinq, et ces trades font la moitié de son gain sur les actions.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, marchés de la source | 175 | +1,322 % | 0,272 % | +0,834 % | +1,0 | +1,020 % | +1,2 | +2,0 % | +2,9 % | +0,6 | positive, sous la barre |
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, tous les marchés | 244 | +1,963 % | 0,216 % | +1,911 % | +2,5 | +1,279 % | +1,8 | +5,0 % | +3,8 % | +2,1 | positive, sous la barre |
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, crypto | 69 | +3,589 % | 0,076 % | +4,171 % | +2,8 | +2,102 % | +2,6 | +17,1 % | +7,5 % | +3,2 | trop peu de trades |
| guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture, marchés de la source | 64 | +3,710 % | 0,318 % | +2,767 % | +2,6 | +3,912 % | +2,3 | +1,3 % | +3,9 % | +3,6 | trop peu de trades |
| guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture, tous les marchés | 103 | +3,434 % | 0,227 % | +2,496 % | +2,0 | +3,718 % | +2,3 | +1,8 % | +4,9 % | +3,2 | positive, sous la barre |
| guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture, crypto | 39 | +2,983 % | 0,079 % | +1,998 % | +0,7 | +3,432 % | +1,7 | +3,6 % | +9,2 % | +1,6 | trop peu de trades |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, marchés de la source | 386 | +1,390 % | 0,208 % | +1,371 % | +2,8 | +0,666 % | +1,2 | +5,2 % | +2,2 % | +2,6 | positive, sous la barre |
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, tous les marchés | 560 | +1,701 % | 0,301 % | +1,472 % | +2,6 | +1,029 % | +2,1 | +4,5 % | +3,3 % | +3,4 | positive, sous la barre |
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, crypto | 174 | +2,390 % | 0,507 % | +1,889 % | +1,0 | +1,543 % | +1,8 | +3,7 % | +4,8 % | +2,3 | trop peu de trades |
| guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture, marchés de la source | 80 | +1,627 % | 0,445 % | +0,773 % | +0,8 | +1,643 % | +1,2 | +0,0 % | +1,0 % | +1,9 | positive, sous la barre |
| guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture, tous les marchés | 237 | +2,012 % | 0,488 % | -0,569 % | -0,6 | +2,968 % | +2,4 | -1,4 % | +4,3 % | +2,1 | ne tient pas |
| guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture, crypto | 157 | +2,209 % | 0,510 % | -1,790 % | -0,9 | +3,358 % | +2,2 | -3,2 % | +8,7 % | +1,6 | ne tient pas |
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, NFLX (un des trois meilleurs marchés à la sélection) | 43 | +0,474 % | 0,260 % | -0,122 % | -0,1 | +0,517 % | +0,6 | -0,5 % | +1,7 % | -0,0 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, marchés de la source | 45 | +1,835 % | 0,147 % | +2,311 % | +1,5 | -1,123 % | -0,3 | +5,8 % | -1,7 % | +0,4 | trop peu de trades |
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, tous les marchés | 62 | +1,763 % | 0,121 % | +2,069 % | +1,9 | -0,916 % | -0,4 | +5,8 % | -1,3 % | +0,8 | trop peu de trades |
| Alvarez : ConnorsRSI sous 20, limite 1 % sous la clôture, crypto | 17 | +1,574 % | 0,054 % | +1,504 % | +1,5 | +0,117 % | n. d. | +5,6 % | +0,1 % | +1,7 | trop peu de trades |
| guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture, marchés de la source | 18 | +3,153 % | 0,296 % | +4,269 % | +1,9 | +0,504 % | +0,1 | +3,4 % | +0,5 % | +1,3 | trop peu de trades |
| guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture, tous les marchés | 37 | +2,810 % | 0,191 % | +3,287 % | +2,0 | +1,694 % | +0,6 | +3,5 % | +3,6 % | +1,8 | trop peu de trades |
| guide Connors Research : repli de 2 %, ConnorsRSI sous 15, limite 4 % sous la clôture, crypto | 19 | +2,484 % | 0,092 % | +1,938 % | +1,1 | +2,452 % | +0,7 | +3,9 % | +14,3 % | +1,3 | trop peu de trades |

### Repli filtré par un VIX au-dessus de 20 (RSI(7) qui passe sous 30)

Source : lettre Backtest (Substack) ; VIX RSI de Connors d'après TuringTrader (https://backtest.substack.com/p/when-spy-pulls-back-and-vix-spikes). Lettre, SPY, période et frais non indiqués : 57 trades, 86 % de gagnants, facteur de profit 5,64 avec le filtre VIX, contre 81 % et 3,47 sans. TuringTrader : rendements maigres pour un risque égal à celui de l'indice.

Règle codée : le RSI(7) de l'indice passe sous 30, clôture au-dessus de la moyenne 150 jours (simple : la lettre ne le précise pas) et VIX au-dessus de 20 ce jour-là : achat à l'ouverture suivante ; vente à l'ouverture qui suit une clôture au-dessus du plus haut d'il y a 3 bougies. Sans stop. Contrôle de la source : la même règle sans le filtre VIX. Troisième ligne, le VIX RSI de Connors : indice au-dessus de sa moyenne 200 jours, RSI(2) du VIX au-dessus de 90, RSI(2) de l'indice sous 30, achat à la clôture, vente quand le RSI(2) de l'indice dépasse 65 ; sa quatrième condition (ouverture du VIX au-dessus de sa clôture de la veille) manque, nous n'avons que les clôtures du VIX. Le VIX est sa dernière clôture connue à la fin de chaque bougie, et ses moyennes sont prises sur nos bougies : un jour que le courtier cote sans clôture du VIX (bourse fermée) répète celle de la veille. Les bougies de séance (jusqu'à fin 2018 chez le courtier, et toutes celles de la source « seance ») ferment à 16 h à New York, un quart d'heure avant le VIX : un achat « à la clôture » y lit un VIX qui n'est pas encore tout à fait connu, comme dans le livre. Depuis 2019 les bougies du courtier ferment à minuit UTC, des heures après le VIX.

Relecture de la source : lettre et page TuringTrader relues le 16 décembre 2026 : règles conformes (RSI(7) qui passe sous 30, moyenne 150 jours, VIX en clôture au-dessus de 20, achat et vente à l'ouverture suivante ; les quatre conditions du VIX RSI). Preuve mince : 57 trades, période et frais non dits, auteur qui vend un signal VIX ; TuringTrader n'affiche aucun chiffre.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(7) sous 30 et VIX au-dessus de 20, marchés de la source | 25 | +1,635 % | 0,008 % | +1,093 % | +1,5 | +1,908 % | +2,7 | +1,8 % | +5,8 % | +2,6 | trop peu de trades |
| RSI(7) sous 30 et VIX au-dessus de 20, tous les marchés | 73 | +1,703 % | 0,009 % | +1,356 % | +1,6 | +1,774 % | +3,6 | +1,7 % | +3,6 % | +2,7 | trop peu de trades |
| contrôle : sans le filtre VIX, marchés de la source | 41 | +1,180 % | 0,008 % | +0,647 % | +1,4 | +1,486 % | +2,5 | +1,8 % | +6,8 % | +2,4 | trop peu de trades |
| contrôle : sans le filtre VIX, tous les marchés | 146 | +1,025 % | 0,009 % | +0,850 % | +2,1 | +0,824 % | +1,7 | +2,2 % | +3,3 % | +2,2 | positive, sous la barre |
| VIX RSI de Connors, sans la condition sur l'ouverture du VIX, marchés de la source | 117 | +0,400 % | 0,008 % | +0,097 % | +0,4 | +0,485 % | +2,4 | +0,8 % | +6,7 % | +1,4 | positive, sous la barre |
| VIX RSI de Connors, sans la condition sur l'ouverture du VIX, tous les marchés | 410 | +0,407 % | 0,009 % | +0,045 % | +0,2 | +0,553 % | +2,8 | +0,3 % | +6,4 % | +1,2 | positive, sous la barre |
| VIX RSI de Connors, sans la condition sur l'ouverture du VIX, US100 (un des trois meilleurs marchés à la sélection) | 109 | +0,478 % | 0,006 % | +0,090 % | +0,3 | +0,647 % | +2,2 | +0,7 % | +8,1 % | +0,7 | positive, sous la barre |
| VIX RSI de Connors, sans la condition sur l'ouverture du VIX, RTY (un des trois meilleurs marchés à la sélection) | 85 | +0,556 % | 0,018 % | +0,102 % | +0,3 | +0,809 % | +2,1 | +0,6 % | +7,4 % | +1,5 | positive, sous la barre |
| VIX RSI de Connors, sans la condition sur l'ouverture du VIX, US30 (un des trois meilleurs marchés à la sélection) | 99 | +0,211 % | 0,004 % | -0,111 % | -0,4 | +0,317 % | +1,4 | -0,8 % | +3,5 % | +0,3 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| RSI(7) sous 30 et VIX au-dessus de 20, marchés de la source | 12 | +1,568 % | 0,006 % | +1,062 % | +1,3 | +1,985 % | +2,7 | +3,7 % | +10,6 % | +2,2 | trop peu de trades |
| RSI(7) sous 30 et VIX au-dessus de 20, tous les marchés | 27 | +1,848 % | 0,009 % | +1,895 % | +3,0 | +1,404 % | +1,7 | +4,0 % | +3,8 % | +3,0 | trop peu de trades |
| contrôle : sans le filtre VIX, marchés de la source | 13 | +1,334 % | 0,006 % | +0,717 % | +0,7 | +1,985 % | +2,7 | +2,9 % | +10,6 % | +1,4 | trop peu de trades |
| contrôle : sans le filtre VIX, tous les marchés | 41 | +1,035 % | 0,009 % | +0,856 % | +1,0 | +0,871 % | +1,1 | +2,7 % | +3,7 % | +1,2 | trop peu de trades |
| VIX RSI de Connors, sans la condition sur l'ouverture du VIX, marchés de la source | 25 | +0,744 % | 0,006 % | +0,621 % | +1,0 | +0,593 % | +1,6 | +4,4 % | +7,0 % | +1,4 | trop peu de trades |
| VIX RSI de Connors, sans la condition sur l'ouverture du VIX, tous les marchés | 89 | +0,910 % | 0,009 % | +0,870 % | +1,9 | +0,648 % | +1,4 | +5,7 % | +6,4 % | +2,0 | trop peu de trades |

### RSI(5) 30/70 d'Arthur Hill : attendre le rebond, régime lu sur l'US500

Source : Arthur Hill (StockCharts, SystemTrader, juillet et décembre 2016) (https://stockcharts.com/articles/arthurhill/2016/12/systemtrader---testing-and-tweaking-an-rsi-mean-reversion-system-for-spy-qqq-and-ijr.html). SPY, QQQ et IJR, décembre 2000 à décembre 2016, 10 dollars par trade : rendement annuel sur baisse maximale de 0,61 (test 1) à 0,68 (test 3) pour IJR, le meilleur des trois. Actions du S&P 500, achat au passage sous 30 : 9,52 % par an, 21,49 % de baisse maximale, 19 pertes de suite au pire.

Règle codée : aucun achat tant que la moyenne 50 jours de l'US500 est sous sa moyenne 200 jours. Test 3 : achat quand le RSI(5) repasse au-dessus de 30, vente quand il passe au-dessus de 70. Test 1 : achat dès le passage sous 30. Tests 2 et 4 : les mêmes achats, vente quand le RSI(5) repasse sous 70. Tout est exécuté à l'ouverture suivante, sans stop. Pour une action, la moyenne 50 jours du titre doit aussi dépasser sa moyenne 200 jours (article de juillet). La source ne désigne pas de test préféré : le 3 est celui dont elle relève le meilleur chiffre. Lectures choisies : le régime ne filtre que les achats, une position ouverte attend sa vente (la source dit seulement que le système ne traite pas sous le croisement baissier) ; le RTY tient lieu d'IJR (petites valeurs). Pas jouée hors univers : l'US500 n'y est pas.

Relecture de la source : les deux articles relus le 16 décembre 2026 : RSI(5), seuils 30 et 70, les quatre tests, régime lu sur le S&P 500, exécution à l'ouverture suivante, 10 dollars par trade : conformes. Tableaux en images, pas de période de contrôle.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, marchés de la source | 167 | +0,775 % | 0,011 % | +0,222 % | +0,4 | +0,428 % | +0,7 | +0,9 % | +2,4 % | -0,4 | positive, sous la barre |
| test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, tous les marchés | 441 | +1,267 % | 0,135 % | +0,670 % | +0,8 | +0,625 % | +0,6 | +0,8 % | +2,9 % | -1,3 | positive, sous la barre |
| test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, indices | 228 | +0,935 % | 0,009 % | +0,462 % | +0,8 | +0,507 % | +1,2 | +1,9 % | +3,0 % | +0,1 | positive, sous la barre |
| test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, actions | 213 | +1,622 % | 0,271 % | +0,979 % | +0,6 | +0,716 % | +0,4 | +0,2 % | +2,8 % | -1,6 | positive, sous la barre |
| test 1 : achat au passage sous 30, vente au-dessus de 70, marchés de la source | 169 | +0,954 % | 0,011 % | +0,224 % | +0,3 | +0,710 % | +1,0 | +0,9 % | +4,0 % | -0,2 | positive, sous la barre |
| test 1 : achat au passage sous 30, vente au-dessus de 70, tous les marchés | 443 | +1,848 % | 0,136 % | +0,898 % | +0,9 | +1,413 % | +1,3 | +1,7 % | +6,5 % | -1,0 | positive, sous la barre |
| test 1 : achat au passage sous 30, vente au-dessus de 70, indices | 230 | +1,002 % | 0,009 % | +0,306 % | +0,4 | +0,725 % | +1,2 | +1,3 % | +4,3 % | -0,0 | positive, sous la barre |
| test 1 : achat au passage sous 30, vente au-dessus de 70, actions | 213 | +2,762 % | 0,274 % | +1,804 % | +0,9 | +1,935 % | +1,1 | +2,0 % | +7,6 % | -1,3 | positive, sous la barre |
| test 2 : achat au passage sous 30, vente au retour sous 70, marchés de la source | 169 | +1,666 % | 0,011 % | +0,812 % | +1,1 | +1,257 % | +1,5 | +3,4 % | +7,1 % | +0,5 | positive, sous la barre |
| test 2 : achat au passage sous 30, vente au retour sous 70, tous les marchés | 443 | +2,371 % | 0,137 % | +1,111 % | +1,0 | +2,021 % | +1,4 | +2,1 % | +9,4 % | -0,9 | positive, sous la barre |
| test 2 : achat au passage sous 30, vente au retour sous 70, indices | 230 | +1,575 % | 0,009 % | +0,783 % | +1,1 | +1,111 % | +1,7 | +3,3 % | +6,6 % | +0,6 | positive, sous la barre |
| test 2 : achat au passage sous 30, vente au retour sous 70, actions | 213 | +3,231 % | 0,275 % | +1,613 % | +0,7 | +2,711 % | +1,2 | +1,5 % | +10,7 % | -1,4 | positive, sous la barre |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, marchés de la source | 167 | +1,498 % | 0,011 % | +0,843 % | +1,5 | +0,956 % | +1,4 | +3,5 % | +5,4 % | +0,6 | positive, sous la barre |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, tous les marchés | 440 | +1,708 % | 0,136 % | +0,858 % | +0,8 | +1,095 % | +0,8 | +1,0 % | +5,0 % | -1,3 | positive, sous la barre |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, indices | 227 | +1,483 % | 0,009 % | +0,911 % | +1,7 | +0,878 % | +1,6 | +3,8 % | +5,3 % | +0,9 | positive, sous la barre |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, actions | 213 | +1,948 % | 0,272 % | +0,778 % | +0,4 | +1,262 % | +0,6 | -0,4 % | +4,9 % | -1,7 | positive, sous la barre |
| test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, US30 (un des trois meilleurs marchés à la sélection) | 61 | +1,374 % | 0,004 % | +1,167 % | +2,1 | +0,701 % | +1,7 | +4,9 % | +4,8 % | +1,7 | positive, sous la barre |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, US100 (un des trois meilleurs marchés à la sélection) | 57 | +1,977 % | 0,006 % | +1,117 % | +2,0 | +1,795 % | +2,0 | +4,7 % | +10,5 % | +1,0 | positive, sous la barre |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, US30 (un des trois meilleurs marchés à la sélection) | 60 | +1,443 % | 0,004 % | +1,119 % | +1,9 | +0,684 % | +1,7 | +4,6 % | +4,7 % | +1,6 | positive, sous la barre |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, marchés de la source, marché calme (adaptation retenue) | 94 | +1,639 % | 0,011 % | +1,554 % | +3,5 | +0,334 % | +0,4 | +3,4 % | +1,2 % | +1,2 | pas confirmée |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, indices, marché calme (adaptation retenue) | 127 | +1,539 % | 0,009 % | +1,360 % | +3,9 | +0,438 % | +0,7 | +3,0 % | +1,6 % | +1,7 | pas confirmée |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, marchés de la source | 37 | +0,548 % | 0,012 % | +0,834 % | +0,8 | -1,251 % | -1,0 | +3,1 % | -6,7 % | -0,7 | trop peu de trades |
| test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, tous les marchés | 116 | -0,277 % | 0,085 % | +1,424 % | +0,8 | -4,797 % | -1,1 | +4,3 % | -18,9 % | -1,8 | trop peu de trades |
| test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, indices | 51 | +0,806 % | 0,010 % | +0,957 % | +1,0 | -0,593 % | -0,6 | +3,5 % | -3,5 % | -0,5 | trop peu de trades |
| test 3 : achat au retour au-dessus de 30, vente au-dessus de 70, actions | 65 | -1,128 % | 0,143 % | +1,738 % | +0,7 | -9,001 % | -1,2 | +4,7 % | -26,5 % | -1,4 | trop peu de trades |
| test 1 : achat au passage sous 30, vente au-dessus de 70, marchés de la source | 37 | +0,808 % | 0,012 % | +0,710 % | +0,4 | -0,609 % | -0,4 | +2,6 % | -3,3 % | -0,5 | trop peu de trades |
| test 1 : achat au passage sous 30, vente au-dessus de 70, tous les marchés | 113 | +1,057 % | 0,085 % | +2,467 % | +1,0 | -3,203 % | -0,7 | +7,3 % | -12,0 % | -1,0 | trop peu de trades |
| test 1 : achat au passage sous 30, vente au-dessus de 70, indices | 51 | +1,011 % | 0,010 % | +0,790 % | +0,5 | -0,071 % | -0,1 | +2,9 % | -0,4 % | -0,3 | trop peu de trades |
| test 1 : achat au passage sous 30, vente au-dessus de 70, actions | 62 | +1,096 % | 0,147 % | +3,624 % | +0,8 | -6,649 % | -0,8 | +9,5 % | -17,8 % | -1,0 | trop peu de trades |
| test 2 : achat au passage sous 30, vente au retour sous 70, marchés de la source | 37 | +1,522 % | 0,011 % | +1,091 % | +0,6 | +0,298 % | +0,2 | +4,0 % | +1,6 % | -0,2 | trop peu de trades |
| test 2 : achat au passage sous 30, vente au retour sous 70, tous les marchés | 113 | +1,212 % | 0,085 % | +2,700 % | +0,7 | -3,434 % | -0,7 | +8,0 % | -12,9 % | -1,0 | trop peu de trades |
| test 2 : achat au passage sous 30, vente au retour sous 70, indices | 51 | +1,441 % | 0,009 % | +1,051 % | +0,6 | +0,340 % | +0,2 | +3,8 % | +2,0 % | -0,1 | trop peu de trades |
| test 2 : achat au passage sous 30, vente au retour sous 70, actions | 62 | +1,024 % | 0,148 % | +3,838 % | +0,7 | -7,584 % | -0,8 | +10,1 % | -20,3 % | -1,2 | trop peu de trades |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, marchés de la source | 37 | +1,254 % | 0,011 % | +1,214 % | +1,0 | -0,363 % | -0,2 | +4,5 % | -1,9 % | -0,4 | trop peu de trades |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, tous les marchés | 115 | -0,396 % | 0,083 % | +1,185 % | +0,4 | -4,912 % | -1,0 | +3,5 % | -19,3 % | -1,4 | trop peu de trades |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, indices | 51 | +1,230 % | 0,009 % | +1,217 % | +1,1 | -0,198 % | -0,2 | +4,4 % | -1,2 % | -0,3 | trop peu de trades |
| test 4 : achat au retour au-dessus de 30, vente au retour sous 70, actions | 64 | -1,691 % | 0,141 % | +1,163 % | +0,3 | -9,626 % | -1,2 | +3,1 % | -28,4 % | -1,7 | trop peu de trades |

### Fin de mois réservée aux replis : à partir du 25, deux clôtures en baisse

Source : script TradingView de Botnet101 (22 janvier 2025) ; classement des jours du mois du livre de Connors (https://in.tradingview.com/script/fknZA6qS-Turn-of-the-Month-Strategy-on-Steroids). Aucun résultat publié. Le résumé du livre de Connors classe seulement les jours du mois, pour une action au-dessus de sa moyenne 200 jours : les meilleurs sont le 25, le 24, le 1er et du 26 au 30, y compris après une ou deux baisses de suite.

Règle codée : quantième du mois à 25 ou plus et deux clôtures en baisse de suite : achat à la clôture ; vente à la clôture quand le RSI(2) dépasse 65. Sans stop ni filtre de tendance. Le script ne dit pas quand ses ordres sont servis : la deuxième ligne achète et vend à l'ouverture suivante (réglage par défaut de TradingView). Troisième ligne : avec la clôture au-dessus de la moyenne 200 jours, comme dans le livre. Contrôle : la même règle les jours 1 à 24. Le quantième est celui du jour où la bougie se termine (UTC) ; la fenêtre de temps réglable du script n'est pas reprise. Sa description ne nomme aucun marché : la page est étiquetée SPY et QQQ, d'où la ligne principale.

Relecture de la source : description du script relue le 16 décembre 2026 (code non affiché) : règle conforme ; ni moment d'exécution, ni marché, ni chiffre. Classement des jours relu dans le résumé du livre. Sur nos bougies de l'US500, tous les signaux tombent bien du 25 au 31, heure de New York.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| à partir du 25, à la clôture, marchés de la source | 166 | +0,464 % | 0,007 % | +0,431 % | +1,6 | +0,151 % | +0,4 | +3,1 % | +1,0 % | +1,2 | positive, sous la barre |
| à partir du 25, à la clôture, tous les marchés | 673 | +0,350 % | 0,020 % | +0,279 % | +1,3 | +0,059 % | +0,2 | +2,1 % | +0,4 % | +1,2 | positive, sous la barre |
| à partir du 25, à l'ouverture suivante, marchés de la source | 166 | +0,404 % | 0,007 % | +0,326 % | +1,2 | +0,208 % | +0,6 | +2,3 % | +1,4 % | +0,9 | positive, sous la barre |
| à partir du 25, à l'ouverture suivante, tous les marchés | 673 | +0,285 % | 0,020 % | +0,175 % | +0,9 | +0,085 % | +0,3 | +1,3 % | +0,5 % | +0,8 | positive, sous la barre |
| à partir du 25, au-dessus de la moyenne 200 jours, marchés de la source | 117 | +0,234 % | 0,007 % | +0,004 % | +0,0 | +0,284 % | +0,8 | +0,0 % | +1,7 % | +0,1 | positive, sous la barre |
| à partir du 25, au-dessus de la moyenne 200 jours, tous les marchés | 424 | +0,152 % | 0,019 % | +0,013 % | +0,1 | +0,026 % | +0,1 | +0,1 % | +0,1 % | +0,1 | positive, sous la barre |
| contrôle : du 1er au 24, marchés de la source | 480 | +0,293 % | 0,007 % | +0,155 % | +0,9 | +0,209 % | +1,2 | +3,2 % | +4,0 % | +0,5 | positive, sous la barre |
| contrôle : du 1er au 24, tous les marchés | 2017 | +0,235 % | 0,021 % | +0,077 % | +0,5 | +0,139 % | +1,3 | +1,6 % | +2,8 % | +0,6 | positive, sous la barre |
| à partir du 25, à la clôture, US500 (un des trois meilleurs marchés à la sélection) | 85 | +0,474 % | 0,008 % | +0,429 % | +1,7 | +0,208 % | +0,6 | +3,2 % | +1,3 % | +1,5 | positive, sous la barre |
| à partir du 25, à l'ouverture suivante, US500 (un des trois meilleurs marchés à la sélection) | 85 | +0,439 % | 0,008 % | +0,371 % | +1,5 | +0,243 % | +0,7 | +2,8 % | +1,5 % | +1,3 | positive, sous la barre |
| à partir du 25, à la clôture, US100 (un des trois meilleurs marchés à la sélection) | 81 | +0,453 % | 0,006 % | +0,435 % | +1,4 | +0,099 % | +0,2 | +2,9 % | +0,7 % | +0,8 | positive, sous la barre |
| contrôle : du 1er au 24, marchés de la source, marché calme (adaptation retenue) | 250 | +0,390 % | 0,007 % | +0,341 % | +3,0 | +0,189 % | +0,8 | +3,2 % | +2,4 % | +1,9 | pas confirmée |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| à partir du 25, à la clôture, tous les marchés | 610 | +0,220 % | 0,046 % | -0,023 % | -0,1 | +0,231 % | +1,0 | -0,2 % | +1,5 % | +0,5 | ne tient pas |
| à partir du 25, à l'ouverture suivante, tous les marchés | 610 | +0,134 % | 0,046 % | -0,135 % | -0,5 | +0,213 % | +0,8 | -1,0 % | +1,4 % | +0,1 | ne tient pas |
| à partir du 25, au-dessus de la moyenne 200 jours, tous les marchés | 358 | +0,036 % | 0,042 % | -0,298 % | -0,7 | +0,145 % | +0,6 | -1,1 % | +0,7 % | -0,2 | ne tient pas |
| contrôle : du 1er au 24, tous les marchés | 1738 | +0,139 % | 0,046 % | -0,097 % | -0,7 | +0,101 % | +1,1 | -2,0 % | +2,1 % | +0,3 | ne tient pas |
| à partir du 25, à la clôture, SW20 (un des trois meilleurs marchés à la sélection) | 87 | +0,310 % | 0,021 % | +0,438 % | +2,2 | -0,505 % | -1,0 | +3,4 % | -3,2 % | +1,1 | ne tient pas |
| à partir du 25, à l'ouverture suivante, SW20 (un des trois meilleurs marchés à la sélection) | 87 | +0,207 % | 0,021 % | +0,278 % | +1,6 | -0,468 % | -0,8 | +2,1 % | -3,0 % | +0,6 | ne tient pas |
| à partir du 25, au-dessus de la moyenne 200 jours, SW20 (un des trois meilleurs marchés à la sélection) | 51 | +0,018 % | 0,021 % | +0,331 % | +1,3 | -0,968 % | -1,4 | +1,4 % | -4,4 % | -0,1 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| à partir du 25, à la clôture, marchés de la source | 41 | +0,341 % | 0,008 % | +0,101 % | +0,2 | +0,443 % | +0,9 | +0,7 % | +3,3 % | +0,0 | trop peu de trades |
| à partir du 25, à la clôture, tous les marchés | 161 | +0,306 % | 0,015 % | -0,076 % | -0,2 | +0,696 % | +1,8 | -0,5 % | +4,9 % | +0,2 | trop peu de trades |
| à partir du 25, à l'ouverture suivante, marchés de la source | 41 | +0,253 % | 0,009 % | -0,148 % | -0,2 | +0,657 % | +1,3 | -1,0 % | +4,9 % | -0,2 | trop peu de trades |
| à partir du 25, à l'ouverture suivante, tous les marchés | 161 | +0,284 % | 0,016 % | -0,159 % | -0,3 | +0,790 % | +2,1 | -1,1 % | +5,6 % | +0,1 | trop peu de trades |
| à partir du 25, au-dessus de la moyenne 200 jours, marchés de la source | 23 | -0,351 % | 0,007 % | -0,756 % | -0,7 | -0,180 % | -0,6 | -2,5 % | -1,0 % | -1,0 | trop peu de trades |
| à partir du 25, au-dessus de la moyenne 200 jours, tous les marchés | 99 | -0,057 % | 0,014 % | -0,570 % | -0,8 | +0,375 % | +1,2 | -2,1 % | +2,0 % | -0,5 | trop peu de trades |
| contrôle : du 1er au 24, marchés de la source | 123 | +0,570 % | 0,008 % | +0,689 % | +2,0 | +0,043 % | +0,1 | +13,5 % | +1,0 % | +1,3 | positive, sous la barre |
| contrôle : du 1er au 24, tous les marchés | 492 | +0,414 % | 0,015 % | +0,376 % | +2,8 | +0,104 % | +0,4 | +7,7 % | +2,3 % | +1,5 | positive, sous la barre |
| contrôle : du 1er au 24, US500 (un des trois meilleurs marchés à la sélection) | 61 | +0,597 % | 0,008 % | +0,662 % | +2,2 | +0,188 % | +0,7 | +12,6 % | +4,6 % | +1,7 | positive, sous la barre |
| contrôle : du 1er au 24, US100 (un des trois meilleurs marchés à la sélection) | 62 | +0,544 % | 0,008 % | +0,715 % | +1,8 | -0,108 % | -0,3 | +14,3 % | -2,5 % | +0,9 | ne tient pas |
| contrôle : du 1er au 24, EU50 (un des trois meilleurs marchés à la sélection) | 65 | +0,506 % | 0,035 % | +0,413 % | +1,7 | +0,300 % | +0,9 | +8,5 % | +7,7 % | +1,4 | positive, sous la barre |

### Ventes de Connors sous la moyenne 200 jours : quatre hausses de suite, TPS vendeur

Source : Larry Connors et Cesar Alvarez (résumé de Short Term Trading Strategies That Work) ; TPS vendeur d'après un script TradingView (https://thechartist.com.au/wp-content/uploads/2024/12/504/ShortTermTradingStrategiesThatWork.pdf). Aucun résultat lisible pour les ventes seules. Arthur Hill note que vendre en tendance baissière faisait pire que rester dehors.

Règle codée : « S&P Short » : clôture sous la moyenne 200 jours et quatre clôtures en hausse de suite ou plus : vente à la clôture ; rachat à la première clôture sous la moyenne 5 jours. Sans stop. TPS vendeur (tradingview.com/script/qMNMfsSa) : sous la moyenne 200 jours, RSI(2) au-dessus de 75 deux jours de suite : vente de 10 % de la position, puis 20, 30 et 40 % à chaque clôture au-dessus du dernier prix de vente ; rachat de tout quand le RSI(2) clôture sous 30. Le script rachète aussi quand la moyenne 10 jours passe au-dessus de la moyenne 30 jours : c'est la troisième ligne. La deuxième s'en passe, pour rester le miroir du TPS acheteur du catalogue (notre lecture : le livre du TPS n'a pas été ouvert). Le script ne dit pas quand ses ordres sont servis : à la clôture.

Relecture de la source : résumé du livre et description du script relus le 16 décembre 2026 : « S&P Short » conforme mot pour mot ; TPS vendeur conforme à la description du script, sa sortie par croisement des moyennes comprise (troisième ligne, qui change sept trades sur dix). Le résumé du livre ne parle pas du TPS. Aucun chiffre ; la phrase d'Arthur Hill est dans son article de décembre 2016.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| S&P Short : quatre hausses de suite, marchés de la source | 14 | +0,461 % | 0,008 % | +0,551 % | +1,0 | -0,278 % | n. d. | +0,8 % | -0,1 % | +1,8 | trop peu de trades |
| S&P Short : quatre hausses de suite, tous les marchés | 151 | +0,130 % | 0,023 % | +0,266 % | +0,6 | -0,671 % | -1,8 | +0,5 % | -0,6 % | +1,2 | ne tient pas |
| TPS vendeur, vente en quatre fois, marchés de la source | 90 | -0,041 % | 0,002 % | +0,140 % | +1,4 | -1,090 % | -1,2 | +1,3 % | -3,9 % | +0,7 | trop peu de trades |
| TPS vendeur, vente en quatre fois, tous les marchés | 881 | -0,095 % | 0,005 % | -0,029 % | -0,4 | -0,420 % | -2,0 | -0,3 % | -2,4 % | -0,2 | perd même sans frais |
| TPS vendeur du script : rachat aussi quand la moyenne 10 jours passe au-dessus de la 30, marchés de la source | 93 | +0,024 % | 0,002 % | +0,103 % | +1,2 | -0,457 % | -1,7 | +1,0 % | -1,6 % | +1,1 | trop peu de trades |
| TPS vendeur du script : rachat aussi quand la moyenne 10 jours passe au-dessus de la 30, tous les marchés | 924 | -0,034 % | 0,005 % | -0,011 % | -0,2 | -0,174 % | -2,2 | -0,1 % | -1,0 % | +0,3 | perd même sans frais |
| TPS vendeur du script : rachat aussi quand la moyenne 10 jours passe au-dessus de la 30, EU50 (un des trois meilleurs marchés à la sélection) | 140 | -0,023 % | 0,010 % | +0,010 % | +0,1 | -0,354 % | -1,9 | +0,2 % | -1,7 % | -0,1 | ne tient pas |
| TPS vendeur du script : rachat aussi quand la moyenne 10 jours passe au-dessus de la 30, RTY (un des trois meilleurs marchés à la sélection) | 131 | -0,003 % | 0,004 % | -0,007 % | -0,1 | -0,026 % | -0,2 | -0,1 % | -0,2 % | +0,5 | perd même sans frais |
| TPS vendeur, vente en quatre fois, EU50 (un des trois meilleurs marchés à la sélection) | 132 | -0,042 % | 0,011 % | -0,010 % | -0,1 | -0,394 % | -1,6 | -0,1 % | -1,7 % | -0,2 | perd même sans frais |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| S&P Short : quatre hausses de suite, tous les marchés | 167 | -0,216 % | 0,052 % | -0,105 % | -0,3 | -1,233 % | -1,9 | -0,3 % | -1,2 % | -0,2 | perd même sans frais |
| TPS vendeur, vente en quatre fois, tous les marchés | 934 | -0,013 % | 0,011 % | +0,001 % | +0,0 | -0,186 % | -1,6 | +0,0 % | -1,1 % | +0,6 | ne tient pas |
| TPS vendeur du script : rachat aussi quand la moyenne 10 jours passe au-dessus de la 30, tous les marchés | 972 | +0,005 % | 0,011 % | +0,004 % | +0,1 | -0,078 % | -1,2 | +0,1 % | -0,5 % | +0,9 | ne tient pas |
| TPS vendeur du script : rachat aussi quand la moyenne 10 jours passe au-dessus de la 30, HK50 (un des trois meilleurs marchés à la sélection) | 188 | +0,123 % | 0,024 % | +0,129 % | +2,7 | -0,005 % | -0,0 | +2,2 % | -0,1 % | +2,6 | ne tient pas |
| TPS vendeur, vente en quatre fois, HK50 (un des trois meilleurs marchés à la sélection) | 183 | +0,127 % | 0,025 % | +0,138 % | +2,1 | -0,023 % | -0,1 | +2,3 % | -0,3 % | +2,1 | ne tient pas |
| TPS vendeur, vente en quatre fois, J225 (un des trois meilleurs marchés à la sélection) | 116 | +0,077 % | 0,003 % | +0,117 % | +1,3 | -0,204 % | -0,4 | +1,4 % | -0,9 % | +1,9 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| S&P Short : quatre hausses de suite, marchés de la source | 2 | -4,163 % | 0,007 % | -1,534 % | n. d. | -6,909 % | n. d. | -0,8 % | -7,4 % | n. d. | trop peu de trades |
| S&P Short : quatre hausses de suite, tous les marchés | 15 | -1,696 % | 0,016 % | -0,884 % | -1,4 | -2,739 % | -0,9 | -0,5 % | -2,9 % | -0,8 | trop peu de trades |
| TPS vendeur, vente en quatre fois, marchés de la source | 10 | -1,731 % | 0,001 % | -1,418 % | n. d. | -1,987 % | n. d. | -2,8 % | -12,8 % | -1,2 | trop peu de trades |
| TPS vendeur, vente en quatre fois, tous les marchés | 98 | -0,541 % | 0,004 % | -0,493 % | -1,6 | -0,621 % | -0,9 | -1,5 % | -4,2 % | -1,2 | trop peu de trades |
| TPS vendeur du script : rachat aussi quand la moyenne 10 jours passe au-dessus de la 30, marchés de la source | 14 | -0,539 % | 0,002 % | -0,311 % | n. d. | -0,863 % | n. d. | -1,2 % | -5,6 % | -0,9 | trop peu de trades |
| TPS vendeur du script : rachat aussi quand la moyenne 10 jours passe au-dessus de la 30, tous les marchés | 106 | -0,236 % | 0,003 % | -0,251 % | -2,5 | -0,241 % | -0,9 | -0,9 % | -1,6 % | -1,2 | trop peu de trades |

### RSI(2) de Connors en bougies de 30 minutes

Source : Zhuo Kai Chen (article MQL5, avec le code du robot) (https://www.mql5.com/en/articles/17636). CFD US500 en bougies de 30 minutes, janvier 2024 à mars 2025, résultats en captures d'écran, frais non précisés : 1 à 2 trades par jour pour la première version ; la troisième a le meilleur taux de réussite et la plus forte baisse en cours de trade.

Règle codée : tout se décide sur la dernière bougie close et s'exécute à l'ouverture de la suivante. Version 1 : achat si RSI(2) sous 5 et clôture au-dessus de la moyenne 200 bougies, vente si RSI(2) au-dessus de 95 et clôture dessous ; sortie quand la clôture repasse du bon côté de la moyenne 5 bougies ou franchit la moyenne 200 ; stop à 0,15 % du prix d'entrée. Version 2 : trois RSI(2) de suite sous 10 (au-dessus de 90), sortie quand la clôture dépasse le plus haut de la bougie d'avant (passe sous son plus bas) ou franchit la moyenne 200 ; stop 0,15 %. Version 3 : RSI(2) sous 5 au-dessus de la moyenne 50 bougies (au-dessus de 95 dessous), sortie quand le RSI(2) dépasse 70 (passe sous 30) ; stop 1 %. Écart : nos bougies de 30 minutes ne couvrent que la séance (13 par jour pour un indice américain, la source en a près de 48), une moyenne 200 bougies y vaut quinze séances au lieu de quatre jours et une position y passe la nuit sans cours ; les cours à la minute, refaits en bougies de 30 minutes sur toutes les heures cotées, collent à la source.

Relecture de la source : article et code relus le 16 décembre 2026 : les trois versions conformes (seuils, moyennes, sorties, stops, décision sur la dernière bougie close) ; résultats en captures d'écran, 14 mois d'un marché qui monte, recouverts par notre période de sélection.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| version 1 : RSI(2) sous 5, moyenne 200, stop 0,15 %, marchés de la source | 394 | +0,026 % | 0,007 % | +0,031 % | +1,4 | -0,015 % | -0,6 | +4,1 % | -2,0 % | +1,4 | ne tient pas |
| version 1 : RSI(2) sous 5, moyenne 200, stop 0,15 %, tous les marchés | 3635 | +0,002 % | 0,014 % | -0,011 % | -1,0 | -0,021 % | -2,1 | -1,6 % | -3,4 % | +0,2 | perd, mangée par les frais |
| version 2 : trois RSI(2) sous 10, stop 0,15 %, marchés de la source | 152 | +0,000 % | 0,007 % | +0,008 % | +0,2 | -0,045 % | -1,1 | +0,4 % | -2,5 % | +0,1 | ne tient pas |
| version 2 : trois RSI(2) sous 10, stop 0,15 %, tous les marchés | 1562 | -0,006 % | 0,014 % | -0,017 % | -0,9 | -0,033 % | -2,5 | -1,1 % | -2,4 % | -0,4 | perd même sans frais |
| version 3 : RSI(2) sous 5, moyenne 50, stop 1 %, marchés de la source | 142 | +0,030 % | 0,007 % | +0,007 % | +0,1 | +0,027 % | +0,4 | +0,3 % | +1,3 % | +0,4 | positive, sous la barre |
| version 3 : RSI(2) sous 5, moyenne 50, stop 1 %, tous les marchés | 1441 | -0,028 % | 0,014 % | -0,042 % | -1,5 | -0,067 % | -2,0 | -2,5 % | -4,3 % | -1,3 | perd même sans frais |
| version 3 : RSI(2) sous 5, moyenne 50, stop 1 %, US30 (un des trois meilleurs marchés à la sélection) | 149 | +0,020 % | 0,005 % | +0,075 % | +1,5 | -0,137 % | -1,9 | +3,8 % | -6,9 % | +0,5 | ne tient pas |
| version 1 : RSI(2) sous 5, moyenne 200, stop 0,15 %, US30 (un des trois meilleurs marchés à la sélection) | 402 | +0,009 % | 0,005 % | +0,018 % | +1,0 | -0,034 % | -1,8 | +2,5 % | -4,6 % | +0,6 | ne tient pas |
| version 2 : trois RSI(2) sous 10, stop 0,15 %, US30 (un des trois meilleurs marchés à la sélection) | 163 | +0,013 % | 0,005 % | +0,019 % | +0,6 | -0,020 % | -0,7 | +1,0 % | -1,2 % | +0,6 | ne tient pas |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| version 1 : RSI(2) sous 5, moyenne 200, stop 0,15 %, marchés de la source | 780 | +0,010 % | 0,008 % | +0,003 % | +0,4 | -0,002 % | -0,2 | +1,2 % | -0,9 % | +1,3 | ne tient pas |
| version 1 : RSI(2) sous 5, moyenne 200, stop 0,15 %, tous les marchés | 7643 | +0,003 % | 0,016 % | -0,014 % | -3,4 | -0,012 % | -2,2 | -5,3 % | -4,8 % | +0,7 | perd, mangée par les frais |
| version 2 : trois RSI(2) sous 10, stop 0,15 %, marchés de la source | 329 | +0,026 % | 0,008 % | +0,023 % | +1,2 | +0,007 % | +0,5 | +3,7 % | +1,2 % | +1,7 | positive, sous la barre |
| version 2 : trois RSI(2) sous 10, stop 0,15 %, tous les marchés | 3214 | +0,007 % | 0,016 % | -0,005 % | -0,6 | -0,017 % | -2,3 | -0,7 % | -3,1 % | +1,1 | perd, mangée par les frais |
| version 3 : RSI(2) sous 5, moyenne 50, stop 1 %, marchés de la source | 343 | +0,005 % | 0,008 % | +0,005 % | +0,3 | -0,028 % | -1,0 | +0,9 % | -4,5 % | +0,2 | ne tient pas |
| version 3 : RSI(2) sous 5, moyenne 50, stop 1 %, tous les marchés | 3504 | +0,001 % | 0,021 % | -0,025 % | -2,0 | -0,019 % | -1,4 | -4,2 % | -3,7 % | -0,0 | perd, mangée par les frais |
| version 2 : trois RSI(2) sous 10, stop 0,15 %, US100 (un des trois meilleurs marchés à la sélection) | 369 | +0,021 % | 0,008 % | +0,028 % | +1,4 | -0,015 % | -0,7 | +5,0 % | -3,0 % | +1,3 | ne tient pas |
| version 2 : trois RSI(2) sous 10, stop 0,15 %, US30 (un des trois meilleurs marchés à la sélection) | 351 | +0,003 % | 0,005 % | +0,012 % | +0,8 | -0,027 % | -2,1 | +2,0 % | -5,4 % | +0,1 | ne tient pas |
| version 2 : trois RSI(2) sous 10, stop 0,15 %, UK100 (un des trois meilleurs marchés à la sélection) | 283 | +0,011 % | 0,020 % | +0,010 % | +0,7 | -0,037 % | -2,7 | +1,2 % | -6,6 % | +0,9 | ne tient pas |

### VIX Fix de Larry Williams : un VIX refait à partir des cours

Source : indicateur attribué à Larry Williams, règle de la page d'exemples de StockSharp (https://doc.stocksharp.com/en/api-examples/0454_Williams_Vix_Fix). Aucun résultat publié, aucun marché nommé.

Règle codée : VIX Fix = (plus haute clôture de 20 bougies - plus bas de la bougie) / plus haute clôture × 100. Il est extrême s'il atteint sa bande haute (moyenne 20 plus 2 écarts-types) ou 0,85 fois son plus haut de 50 bougies. Achat à la clôture si le VIX Fix est extrême et si la clôture est sous la bande de Bollinger basse des cours (20 bougies, 2 écarts-types). Vente à la clôture quand le VIX Fix inversé ((plus haut de la bougie - plus basse clôture de 20) / plus basse clôture × 100) est extrême (bande haute, ou 0,99 fois son plus haut de 50) et que la clôture dépasse la bande haute des cours. Sans stop. Bougies du jour : la page prend 30 minutes par défaut et dit « toute unité de temps » ; elle passe ses ordres au marché dès la bougie close, soit à la clôture ici. Deuxième ligne, hypothèse maison : même achat, vente au RSI(2) au-dessus de 65.

Relecture de la source : page relue le 16 décembre 2026 (formules et réglages lus dans son code : 20, 2, 20, 50, 0,85 et 0,99) : règle conforme ; l'article d'origine de Williams n'a pas été ouvert, aucune preuve publiée.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie de la source : VIX Fix inversé extrême, marchés de la source | 588 | +3,200 % | 0,096 % | -0,414 % | -0,3 | +3,631 % | +1,8 | -4,1 % | +9,3 % | -1,0 | ne tient pas |
| sortie de la source : VIX Fix inversé extrême, matières premières | 102 | +1,994 % | 0,081 % | +0,708 % | +0,5 | +0,994 % | +0,3 | +1,6 % | +1,8 % | -0,4 | positive, sous la barre |
| sortie de la source : VIX Fix inversé extrême, crypto | 55 | -1,334 % | 0,074 % | -4,093 % | -0,8 | -5,500 % | -1,0 | -12,7 % | -16,8 % | -1,5 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, devises | 80 | +0,368 % | 0,008 % | -1,067 % | -1,6 | +0,685 % | +1,2 | -2,0 % | +2,0 % | +0,8 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, indices | 198 | +3,372 % | 0,021 % | -0,244 % | -0,2 | +2,473 % | +2,3 | -0,4 % | +6,5 % | +0,0 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, actions | 153 | +6,891 % | 0,258 % | +0,185 % | +0,0 | +9,616 % | +2,1 | -9,3 % | +25,1 % | -0,5 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, marchés de la source | 1172 | +0,379 % | 0,078 % | -0,168 % | -0,5 | +0,678 % | +1,7 | -2,0 % | +3,0 % | +0,1 | ne tient pas |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, matières premières | 176 | +0,154 % | 0,077 % | -0,152 % | -0,3 | +0,189 % | +0,3 | -0,6 % | +0,6 % | -0,2 | ne tient pas |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, crypto | 88 | -1,540 % | 0,075 % | -2,838 % | -1,4 | -1,102 % | -0,6 | -13,3 % | -5,7 % | -1,5 | perd même sans frais |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, devises | 162 | +0,084 % | 0,008 % | -0,016 % | -0,1 | +0,071 % | +0,5 | -0,1 % | +0,3 % | +0,6 | ne tient pas |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, indices | 502 | +0,564 % | 0,021 % | +0,221 % | +0,6 | +0,783 % | +3,2 | +1,2 % | +4,0 % | +1,3 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, actions | 244 | +1,047 % | 0,243 % | -0,371 % | -0,4 | +1,625 % | +1,6 | -3,7 % | +6,3 % | +0,2 | ne tient pas |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, AMD (un des trois meilleurs marchés à la sélection) | 49 | +3,991 % | 0,094 % | +2,417 % | +2,3 | +6,050 % | +3,2 | +9,3 % | +27,7 % | +3,0 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, US100 (un des trois meilleurs marchés à la sélection) | 55 | +1,244 % | 0,006 % | +0,664 % | +1,7 | +1,926 % | +2,4 | +3,0 % | +9,3 % | +2,8 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, UK100 (un des trois meilleurs marchés à la sélection) | 72 | +0,598 % | 0,029 % | +0,380 % | +1,2 | +0,596 % | +1,9 | +2,4 % | +3,2 % | +1,7 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie de la source : VIX Fix inversé extrême, marchés de la source | 1002 | +1,276 % | 0,225 % | -1,408 % | -1,1 | -0,042 % | -0,0 | -8,9 % | -0,1 % | -1,7 | perd, mangée par les frais |
| sortie de la source : VIX Fix inversé extrême, matières premières | 104 | +2,479 % | 0,297 % | +1,349 % | +0,8 | +0,576 % | +0,3 | +3,4 % | +1,3 % | +0,8 | positive, sous la barre |
| sortie de la source : VIX Fix inversé extrême, crypto | 214 | -4,777 % | 0,488 % | -11,027 % | -1,9 | -7,291 % | -2,1 | -37,6 % | -23,4 % | -2,7 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, devises | 202 | +0,277 % | 0,017 % | -0,834 % | -1,7 | +0,411 % | +0,9 | -1,9 % | +1,1 % | +0,6 | ne tient pas |
| sortie de la source : VIX Fix inversé extrême, indices | 171 | +1,804 % | 0,048 % | -2,327 % | -1,4 | +2,227 % | +2,7 | -4,5 % | +5,1 % | -0,3 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, actions | 311 | +5,397 % | 0,254 % | +2,035 % | +1,5 | +6,282 % | +2,5 | +3,3 % | +13,9 % | -0,3 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, marchés de la source | 1911 | +0,560 % | 0,205 % | +0,220 % | +0,9 | +0,105 % | +0,3 | +1,3 % | +0,5 % | +1,3 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, matières premières | 193 | +0,425 % | 0,271 % | -0,149 % | -0,2 | +0,361 % | +1,0 | -0,7 % | +1,6 % | +0,6 | ne tient pas |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, crypto | 384 | +0,656 % | 0,502 % | +0,676 % | +0,5 | -0,852 % | -0,8 | +5,3 % | -4,9 % | +0,4 | ne tient pas |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, devises | 377 | +0,014 % | 0,016 % | -0,127 % | -1,5 | +0,058 % | +0,4 | -0,6 % | +0,3 % | -0,0 | ne tient pas |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, indices | 430 | +0,471 % | 0,044 % | +0,107 % | +0,3 | +0,690 % | +3,3 | +0,6 % | +3,2 % | +1,3 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, actions | 527 | +1,005 % | 0,232 % | +0,494 % | +1,3 | +0,826 % | +1,0 | +0,3 % | +2,9 % | +1,3 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, MSFT (un des trois meilleurs marchés à la sélection) | 49 | +2,315 % | 0,104 % | +2,887 % | +4,9 | +0,590 % | +0,5 | +11,5 % | +2,5 % | +3,8 | pas confirmée |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, AAPL (un des trois meilleurs marchés à la sélection) | 50 | +1,349 % | 0,092 % | +1,212 % | +2,2 | +0,883 % | +0,8 | +5,4 % | +3,1 % | +2,1 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, NL25 (un des trois meilleurs marchés à la sélection) | 66 | +0,746 % | 0,009 % | +0,595 % | +1,8 | +0,621 % | +2,0 | +3,4 % | +3,1 % | +2,2 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sortie de la source : VIX Fix inversé extrême, marchés de la source | 191 | +4,716 % | 0,091 % | +6,439 % | +2,5 | -2,486 % | -0,4 | +16,0 % | -7,1 % | +0,5 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, matières premières | 22 | +3,554 % | 0,092 % | +7,065 % | +1,9 | -5,322 % | -0,9 | +12,4 % | -11,3 % | +0,5 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, crypto | 20 | -3,300 % | 0,098 % | -1,118 % | -0,2 | -16,958 % | -1,1 | -3,6 % | -63,1 % | -0,5 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, devises | 23 | +0,583 % | 0,049 % | +0,360 % | +0,3 | -0,700 % | -0,7 | +0,8 % | -2,2 % | +0,4 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, indices | 61 | +3,500 % | 0,014 % | +3,228 % | +2,3 | -0,101 % | -0,1 | +8,3 % | -0,3 % | +0,6 | trop peu de trades |
| sortie de la source : VIX Fix inversé extrême, actions | 65 | +10,180 % | 0,175 % | +13,730 % | +2,2 | +0,133 % | +0,0 | +36,1 % | +0,4 % | +0,6 | trop peu de trades |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, marchés de la source | 338 | +1,196 % | 0,086 % | +1,343 % | +2,3 | +0,379 % | +0,5 | +5,4 % | +2,3 % | +2,1 | positive, sous la barre |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, matières premières | 36 | +0,339 % | 0,086 % | +0,456 % | +0,5 | -0,342 % | -0,4 | +1,2 % | -1,4 % | -0,3 | trop peu de trades |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, crypto | 39 | +0,695 % | 0,098 % | +2,613 % | +1,9 | -4,043 % | -0,9 | +16,3 % | -30,1 % | +0,9 | trop peu de trades |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, devises | 45 | +0,047 % | 0,050 % | -0,024 % | -0,1 | -0,148 % | -0,5 | -0,1 % | -0,9 % | +0,0 | trop peu de trades |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, indices | 116 | +0,798 % | 0,015 % | +0,525 % | +1,7 | +0,797 % | +2,0 | +2,2 % | +5,2 % | +1,4 | trop peu de trades |
| hypothèse maison : sortie au RSI(2) au-dessus de 65, actions | 102 | +2,649 % | 0,179 % | +2,724 % | +1,3 | +1,769 % | +1,6 | +9,9 % | +10,4 % | +1,8 | trop peu de trades |

### Retournement de fin de mois (« Dash for cash »)

Source : Erkko Etula, Kalle Rinne, Matti Suominen et Lauri Vaittinen (« Dash for Cash », Review of Financial Studies, 2020) (https://acris.aalto.fi/ws/portalfiles/portal/40965155/hhz054.pdf). Indice américain CRSP, juillet 1995 à décembre 2013, sans frais ; T est le dernier jour de bourse du mois. Par jour en moyenne : -0,03 % de T-8 à T-4, +0,12 % de T-3 à T-1, +0,12 % de T+1 à T+3. Le rendement de T-3 à T-1 se retourne contre celui de T-8 à T-4 : coefficient -0,35 (t de -2,5), régression faite sur janvier 1999 à décembre 2013. Moyenne de 22 autres pays développés : -0,03 % puis +0,10 % par jour. L'article ne chiffre aucune stratégie.

Règle codée : chaque indice sur ses propres jours de bourse ; T est le dernier jour de bourse du mois. Signal : le rendement des cinq séances T-8 à T-4 (clôture de T-4 contre clôture de T-9). S'il est négatif, achat à la clôture de T-4 ; s'il est positif, vente à découvert ; sortie à la clôture de T-1. Sans stop. Ce qui s'écarte : l'article n'écrit pas de règle, il publie des moyennes et une régression ; les jours sont les siens (sa note 13 : « la fin du jour T-4 est le meilleur moment pour investir »), jouer le signe du signal est notre traduction de sa régression. Autres lignes : les achats seuls ; un contrôle sans condition (achat à T-4 chaque mois) ; et l'ancre déplacée avec le délai de règlement, qui est notre lecture du mécanisme et pas une règle de l'article (pour avoir l'argent à la fin du mois il faut vendre au plus tard à T-4 quand le règlement prend 3 jours, à T-3 à 2 jours, à T-2 à 1 jour ; États-Unis : 3 jours jusqu'au 4 septembre 2017, 2 jours jusqu'au 27 mai 2024, 1 jour depuis ; Europe : 2 jours depuis octobre 2014 ; le signal reste les cinq séances qui finissent à l'ancre, la sortie la clôture de T-1). Les indices européens sont une extension : l'article les couvre, sa mesure principale est américaine. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : seconde relecture, le 16 décembre 2026 : T et les deux fenêtres, les moyennes par jour du tableau 1 (États-Unis et 22 autres pays), la régression du tableau 5 (-0,352, t de -2,51, sur 1999-2013 et non sur toute la période), la note 13, la vente au plus tard à T-4 pour avoir l'argent le jour T, le déplacement du retournement vers la fin du mois quand l'Europe est passée à 2 jours le 6 octobre 2014 ; aucune règle de trading ni résultat de stratégie dans l'article, lu cette fois jusqu'au bout. Règlement américain : 2 jours en septembre 2017 d'après l'article, 1 jour le 28 mai 2024 d'après investor.gov ; le jour exact de 2017 (le 5) n'a pas été relu. Sur nos cours, l'ancre tombe au T-4 du calendrier de chaque bourse, sauf quatre mois de décembre où le courtier n'a pas de bougie un jour de bourse (ancre un jour plus tôt : décembre 2019 sur trois indices américains, décembre 2019, 2020 et 2021 sur l'EU50).

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sens du signal : achat après une baisse, vente après une hausse, marchés de la source | 576 | +0,034 % | 0,009 % | -0,006 % | -0,0 | -0,060 % | -0,4 | -0,1 % | -0,7 % | +0,4 | perd, mangée par les frais |
| sens du signal : achat après une baisse, vente après une hausse, tous les marchés | 1152 | -0,047 % | 0,020 % | -0,062 % | -0,4 | -0,231 % | -2,0 | -0,7 % | -2,8 % | -0,4 | perd même sans frais |
| achats seuls, après une baisse, marchés de la source | 247 | +0,397 % | 0,009 % | +0,359 % | +0,9 | +0,175 % | +0,6 | +1,8 % | +0,9 % | +0,8 | positive, sous la barre |
| achats seuls, après une baisse, tous les marchés | 510 | +0,214 % | 0,021 % | +0,162 % | +0,5 | -0,019 % | -0,1 | +0,9 % | -0,1 % | +0,4 | ne tient pas |
| contrôle : achat à T-4 chaque mois, sans condition, marchés de la source | 576 | +0,306 % | 0,009 % | +0,236 % | +1,1 | +0,139 % | +0,7 | +2,8 % | +1,7 % | +1,0 | positive, sous la barre |
| contrôle : achat à T-4 chaque mois, sans condition, tous les marchés | 1152 | +0,236 % | 0,020 % | +0,118 % | +0,7 | +0,132 % | +0,8 | +1,4 % | +1,6 % | +0,9 | positive, sous la barre |
| ancre déplacée avec le délai de règlement (notre lecture), marchés de la source | 576 | +0,047 % | 0,009 % | -0,008 % | -0,0 | +0,043 % | +0,4 | -0,1 % | +0,5 % | +0,6 | ne tient pas |
| ancre déplacée avec le délai de règlement (notre lecture), tous les marchés | 1152 | +0,031 % | 0,020 % | +0,019 % | +0,2 | -0,102 % | -1,1 | +0,2 % | -1,2 % | +0,5 | ne tient pas |
| contrôle : achat à T-4 chaque mois, sans condition, US30 (un des trois meilleurs marchés à la sélection) | 144 | +0,298 % | 0,004 % | +0,267 % | +1,4 | +0,064 % | +0,4 | +3,2 % | +0,8 % | +1,2 | positive, sous la barre |
| ancre déplacée avec le délai de règlement (notre lecture), UK100 (un des trois meilleurs marchés à la sélection) | 144 | +0,167 % | 0,029 % | +0,187 % | +1,2 | -0,077 % | -0,7 | +2,3 % | -0,9 % | +1,4 | ne tient pas |
| contrôle : achat à T-4 chaque mois, sans condition, US500 (un des trois meilleurs marchés à la sélection) | 144 | +0,296 % | 0,008 % | +0,240 % | +1,2 | +0,101 % | +0,5 | +2,9 % | +1,2 % | +1,0 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| sens du signal : achat après une baisse, vente après une hausse, marchés de la source | 140 | +0,103 % | 0,011 % | +0,037 % | +0,1 | +0,061 % | +0,3 | +0,4 % | +0,7 % | +0,5 | trop peu de trades |
| sens du signal : achat après une baisse, vente après une hausse, tous les marchés | 280 | -0,092 % | 0,015 % | -0,193 % | -1,0 | -0,079 % | -0,4 | -2,3 % | -0,9 % | -0,9 | trop peu de trades |
| achats seuls, après une baisse, marchés de la source | 54 | +0,311 % | 0,010 % | +0,256 % | +0,4 | +0,133 % | +0,2 | +1,0 % | +0,8 % | +0,2 | trop peu de trades |
| achats seuls, après une baisse, tous les marchés | 122 | +0,092 % | 0,015 % | -0,004 % | -0,0 | -0,037 % | -0,1 | -0,0 % | -0,2 % | -0,5 | trop peu de trades |
| contrôle : achat à T-4 chaque mois, sans condition, marchés de la source | 140 | +0,137 % | 0,011 % | +0,038 % | +0,1 | +0,016 % | +0,0 | +0,5 % | +0,2 % | -0,2 | trop peu de trades |
| contrôle : achat à T-4 chaque mois, sans condition, tous les marchés | 280 | +0,172 % | 0,015 % | +0,101 % | +0,4 | -0,016 % | -0,0 | +1,2 % | -0,2 % | -0,0 | trop peu de trades |
| ancre déplacée avec le délai de règlement (notre lecture), marchés de la source | 140 | +0,053 % | 0,011 % | -0,133 % | -0,9 | +0,373 % | +1,5 | -1,6 % | +4,4 % | +0,5 | trop peu de trades |
| ancre déplacée avec le délai de règlement (notre lecture), tous les marchés | 280 | -0,061 % | 0,015 % | -0,238 % | -2,0 | +0,204 % | +0,8 | -2,9 % | +2,4 % | -0,7 | trop peu de trades |

### Jours d'annonce macro américaine (emploi, ISM, PIB, inflation)

Source : Hengjie Ai, Ravi Bansal et Hongye Guo (« Macroeconomic Announcement Premium », NBER 31923, 2023) ; Pavel Savor et Mungo Wilson (Journal of Financial and Quantitative Analysis, 2013) (https://www.nber.org/system/files/working_papers/w31923/w31923.pdf). Marché américain, 1961-2023, sans frais, rendement du jour au-delà du taux sans risque : +0,107 % les jours d'annonce (t de 5,4 ; 44 jours par an) contre +0,009 % les autres jours ; +0,176 % les jours de Fed, +0,087 % les jours d'annonce hors Fed (t de 3,7 ; 34 par an) ; +0,163 % par annonce de janvier 2020 à août 2023. Une moyenne par type de jour, pas une stratégie avec frais.

Règle codée : achat à la clôture du jour de bourse qui précède un jour d'annonce, vente à la clôture du jour d'annonce ; deux jours d'annonce de suite font deux trades ; sans stop. Jours d'annonce de l'étude : rapport sur l'emploi, indice ISM manufacturier, première et dernière estimations du PIB, et le premier publié, chaque mois, de l'indice des prix à la consommation ou à la production ; plus la Fed, ajoutée dans la deuxième ligne (la veille de Fed du catalogue est ce même achat). Dates écrites en dur, de janvier 2015 à décembre 2026 : archives des communiqués du BLS (emploi, prix) et du BEA (PIB, recoupé avec les dates relevées par la Fed de Saint-Louis). Ce qui s'écarte : l'ISM ne publie que son calendrier de l'année à venir, ses dates sont refaites par sa règle (premier jour ouvré du mois, sauf fermeture de la bourse de New York) et janvier, qu'il décale après le nouvel an, n'est pas joué ; après les fermetures de l'administration, l'estimation « initiale » du PIB (février 2019, décembre 2025) compte pour une première et l'estimation « mise à jour » de janvier 2026 pour une dernière ; une annonce tombée un jour où la bourse est fermée (vendredi saint) n'est pas jouée ; l'étude mesure un rendement au-delà du taux sans risque, ici le rendement brut ; elle ne dit pas ses heures, clôture à clôture est la lecture de Savor et Wilson. Il sort une quarantaine de jours d'annonce hors Fed par an, plus que les 34 de l'étude, dont la moyenne remonte à 1961. Contrôle : le même achat d'un jour, les jours sans aucune de ces annonces ni réunion de la Fed (les ISM de janvier, non datés, y tombent ; les jours de deuxième estimation du PIB ne sont ni annonce ni contrôle). US100, US30 et RTY sont des extensions. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : seconde relecture, le 16 décembre 2026 : la note du tableau 1 (Fed, emploi, première et dernière estimations du PIB, ISM manufacturier, le premier publié du CPI ou du PPI), 44 jours par an, +0,107 % (t de 5,4) contre +0,009 %, Fed +0,176 %, hors Fed +0,087 % (34 par an), +0,163 % de 2020 à août 2023 ; l'étude ne donne ni détail par type d'annonce ni heures du rendement. Calendriers : emploi, prix à la consommation, prix à la production et PIB comparés date par date aux dates de publication de la Fed de Saint-Louis (alfred.stlouisfed.org) : toutes nos dates y sont, sauf deux de décembre 2026 prises aux calendriers du BLS et du BEA ; PIB de 2026 relu sur bea.gov ; règle de l'ISM relue sur ismworld.org (premier jour ouvré du mois à 10 h, janvier décalé par le nouvel an). Sur nos cours : 139 emplois (143 moins quatre vendredis saints), 132 ISM, 94 PIB, 143 inflations, 499 jours une fois retirés ceux qui portent deux annonces.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| emploi, ISM, PIB et inflation (hors Fed), marchés de la source | 499 | +0,042 % | 0,008 % | -0,001 % | -0,0 | +0,022 % | +0,3 | -0,0 % | +0,9 % | -0,2 | ne tient pas |
| emploi, ISM, PIB et inflation (hors Fed), tous les marchés | 1996 | +0,039 % | 0,009 % | -0,004 % | -0,1 | +0,017 % | +0,2 | -0,2 % | +0,7 % | -0,2 | ne tient pas |
| avec la Fed : les cinq annonces de l'étude, marchés de la source | 577 | +0,041 % | 0,008 % | +0,013 % | +0,2 | -0,008 % | -0,1 | +0,6 % | -0,4 % | -0,2 | ne tient pas |
| avec la Fed : les cinq annonces de l'étude, tous les marchés | 2308 | +0,045 % | 0,009 % | +0,018 % | +0,3 | -0,010 % | -0,1 | +0,9 % | -0,5 % | -0,1 | ne tient pas |
| emploi seul, marchés de la source | 139 | +0,014 % | 0,008 % | +0,062 % | +0,6 | -0,181 % | -0,8 | +0,7 % | -2,1 % | -0,4 | ne tient pas |
| emploi seul, tous les marchés | 556 | +0,014 % | 0,009 % | +0,056 % | +0,5 | -0,171 % | -0,8 | +0,7 % | -2,0 % | -0,3 | ne tient pas |
| ISM seul, marchés de la source | 132 | +0,131 % | 0,008 % | +0,128 % | +1,1 | -0,014 % | -0,1 | +1,4 % | -0,2 % | +0,9 | ne tient pas |
| ISM seul, tous les marchés | 528 | +0,133 % | 0,009 % | +0,139 % | +1,2 | -0,032 % | -0,2 | +1,5 % | -0,4 % | +0,9 | ne tient pas |
| PIB seul (première et dernière estimations), marchés de la source | 94 | +0,232 % | 0,008 % | +0,159 % | +1,0 | +0,289 % | +2,4 | +1,2 % | +2,3 % | +1,6 | positive, sous la barre |
| PIB seul (première et dernière estimations), tous les marchés | 376 | +0,228 % | 0,009 % | +0,146 % | +0,9 | +0,302 % | +2,4 | +1,1 % | +2,4 % | +1,6 | positive, sous la barre |
| inflation seule (le premier publié des deux indices de prix), marchés de la source | 143 | -0,128 % | 0,008 % | -0,257 % | -2,0 | +0,046 % | +0,3 | -3,1 % | +0,5 % | -1,8 | ne tient pas |
| inflation seule (le premier publié des deux indices de prix), tous les marchés | 572 | -0,133 % | 0,009 % | -0,262 % | -1,9 | +0,035 % | +0,2 | -3,1 % | +0,4 % | -1,7 | ne tient pas |
| contrôle : les jours sans annonce, marchés de la source | 2368 | +0,049 % | 0,008 % | -0,009 % | -0,4 | +0,042 % | +1,5 | -1,8 % | +8,4 % | -0,1 | ne tient pas |
| contrôle : les jours sans annonce, tous les marchés | 9474 | +0,050 % | 0,009 % | -0,008 % | -0,3 | +0,039 % | +1,3 | -1,6 % | +7,8 % | -0,0 | ne tient pas |
| ISM seul, US100 (un des trois meilleurs marchés à la sélection) | 132 | +0,197 % | 0,006 % | +0,198 % | +1,4 | +0,049 % | +0,2 | +2,2 % | +0,6 % | +1,1 | positive, sous la barre |
| PIB seul (première et dernière estimations), US30 (un des trois meilleurs marchés à la sélection) | 94 | +0,229 % | 0,004 % | +0,179 % | +1,2 | +0,251 % | +2,1 | +1,4 % | +2,0 % | +1,8 | positive, sous la barre |
| emploi seul, US30 (un des trois meilleurs marchés à la sélection) | 139 | +0,056 % | 0,004 % | +0,109 % | +1,0 | -0,137 % | -0,7 | +1,3 % | -1,6 % | +0,2 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| emploi, ISM, PIB et inflation (hors Fed), marchés de la source | 123 | -0,049 % | 0,008 % | -0,120 % | -0,8 | -0,016 % | -0,1 | -4,9 % | -0,7 % | -1,1 | perd même sans frais |
| emploi, ISM, PIB et inflation (hors Fed), tous les marchés | 492 | -0,077 % | 0,011 % | -0,170 % | -1,1 | -0,008 % | -0,0 | -7,0 % | -0,3 % | -1,2 | perd même sans frais |
| avec la Fed : les cinq annonces de l'étude, marchés de la source | 143 | -0,073 % | 0,008 % | -0,109 % | -0,8 | -0,107 % | -0,8 | -5,2 % | -5,5 % | -1,4 | perd même sans frais |
| avec la Fed : les cinq annonces de l'étude, tous les marchés | 572 | -0,098 % | 0,011 % | -0,151 % | -1,1 | -0,108 % | -0,8 | -7,2 % | -5,6 % | -1,5 | perd même sans frais |
| emploi seul, marchés de la source | 34 | -0,292 % | 0,008 % | -0,338 % | -1,0 | -0,293 % | -0,8 | -3,9 % | -3,5 % | -1,4 | trop peu de trades |
| emploi seul, tous les marchés | 136 | -0,320 % | 0,011 % | -0,389 % | -1,1 | -0,283 % | -0,7 | -4,5 % | -3,3 % | -1,5 | trop peu de trades |
| ISM seul, marchés de la source | 33 | -0,037 % | 0,008 % | -0,265 % | -1,3 | +0,256 % | +1,3 | -2,9 % | +3,0 % | -0,7 | trop peu de trades |
| ISM seul, tous les marchés | 132 | -0,104 % | 0,011 % | -0,364 % | -1,6 | +0,247 % | +1,1 | -4,0 % | +2,9 % | -0,9 | trop peu de trades |
| PIB seul (première et dernière estimations), marchés de la source | 23 | +0,193 % | 0,007 % | +0,014 % | +0,1 | +0,443 % | +1,6 | +0,1 % | +3,8 % | +1,2 | trop peu de trades |
| PIB seul (première et dernière estimations), tous les marchés | 92 | +0,244 % | 0,010 % | +0,018 % | +0,1 | +0,576 % | +1,8 | +0,1 % | +4,9 % | +1,5 | trop peu de trades |
| inflation seule (le premier publié des deux indices de prix), marchés de la source | 35 | -0,014 % | 0,008 % | +0,095 % | +0,4 | -0,345 % | -1,8 | +1,1 % | -4,1 % | -0,5 | trop peu de trades |
| inflation seule (le premier publié des deux indices de prix), tous les marchés | 140 | -0,052 % | 0,011 % | +0,064 % | +0,3 | -0,411 % | -1,8 | +0,8 % | -4,9 % | -0,6 | trop peu de trades |
| contrôle : les jours sans annonce, marchés de la source | 580 | +0,101 % | 0,008 % | +0,078 % | +1,7 | +0,019 % | +0,3 | +15,7 % | +3,7 % | +1,0 | positive, sous la barre |
| contrôle : les jours sans annonce, tous les marchés | 2320 | +0,100 % | 0,011 % | +0,073 % | +1,5 | +0,020 % | +0,3 | +14,5 % | +3,9 % | +1,0 | positive, sous la barre |
| contrôle : les jours sans annonce, US100 (un des trois meilleurs marchés à la sélection) | 580 | +0,107 % | 0,008 % | +0,089 % | +1,5 | +0,012 % | +0,1 | +17,9 % | +2,3 % | +0,6 | positive, sous la barre |
| contrôle : les jours sans annonce, US30 (un des trois meilleurs marchés à la sélection) | 580 | +0,088 % | 0,005 % | +0,059 % | +1,4 | +0,031 % | +0,5 | +11,7 % | +6,0 % | +1,2 | positive, sous la barre |
| contrôle : les jours sans annonce, RTY (un des trois meilleurs marchés à la sélection) | 580 | +0,105 % | 0,022 % | +0,064 % | +1,0 | +0,018 % | +0,2 | +12,9 % | +3,5 % | +1,0 | positive, sous la barre |

### Dollar vendu le jour de la Fed

Source : Philippe Mueller, Alireza Tahbaz-Salehi et Andrea Vedolin (« Exchange Rates and Monetary Policy Uncertainty », Journal of Finance, 2017) (https://www.fmg.ac.uk/sites/default/files/publications/dp-54.pdf). Neuf devises du G10 contre dollar, 1994-2010, 136 annonces programmées de la Fed : vendre le dollar contre le panier de 16 h la veille à 16 h le jour de l'annonce (New York) rapporte +0,124 % (t de 2,4) contre +0,003 % les autres jours ; +0,168 % pour les devises à taux élevé, +0,057 % (t de 1,1) pour celles à taux bas ; écarts achat-vente déduits : +0,078 % (t de 1,6). Les trois quarts viennent avant l'annonce. Net pour les dollars australien, canadien, néo-zélandais et la livre ; rien pour le yen, le franc suisse et la couronne norvégienne.

Règle codée : jours d'annonce programmée de la Fed (liste de calendrier.py). Entrée à la clôture de la bougie qui précède le jour d'annonce, sortie à la clôture du jour d'annonce, sans stop, un trade par paire : EUR/USD, GBP/USD, AUD/USD et NZD/USD achetés, USD/CAD, USD/JPY et USD/CHF vendus (AUD, NZD, CAD et CHF sont des marchés hors univers). Ce qui s'écarte : il nous manque deux des neuf devises du panier (couronnes norvégienne et suédoise) ; l'étude va de 16 h à 16 h à New York, nos bougies refaites sur la séance de 17 h à 17 h, les bougies journalières du courtier de minuit à minuit UTC depuis 2020 (l'annonce de 14 h tombe dans la bougie dans les deux cas). Deuxième ligne : sans le yen ni le franc suisse, que l'étude trouve sans effet (elle trie chaque mois par niveau de taux ; nous retirons les deux devises qu'elle classe le plus souvent à taux bas, un tri fait sur ses propres résultats). Contrôle : les mêmes positions tous les autres jours.

Relecture de la source : seconde relecture, le 16 décembre 2026 : neuf devises, 1994-2010, 136 annonces programmées, de 16 h à 16 h à New York, dollar vendu ; tableau 2 (+0,124 %, t de 2,4, contre +0,003 % ; taux élevés +0,168 %, taux bas +0,057 %), tableau 8 après écarts achat-vente (+0,078 %, t de 1,6), détail par devise (t au-dessus de 2 pour les dollars australien, canadien, néo-zélandais et la livre ; rien pour le yen, le franc suisse et la couronne norvégienne), environ 75 % du gain avant 14 h 15 ; rien après 2010. Sur nos cours : la bougie du jour d'annonce contient bien l'annonce (EUR/USD +2,5 % le 18 mars 2015), 95 jours de Fed en douze ans.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| panier entier : sept devises contre le dollar, marchés de la source | 285 | +0,111 % | 0,008 % | +0,098 % | +1,4 | +0,086 % | +0,8 | +0,8 % | +0,7 % | +2,0 | positive, sous la barre |
| sans le yen ni le franc suisse, marchés de la source | 190 | +0,120 % | 0,008 % | +0,145 % | +1,9 | +0,019 % | +0,2 | +1,1 % | +0,2 % | +2,0 | positive, sous la barre |
| contrôle : tous les autres jours, marchés de la source | 9084 | -0,010 % | 0,008 % | -0,032 % | -3,5 | -0,028 % | -2,1 | -8,2 % | -7,1 % | -0,5 | perd même sans frais |
| panier entier : sept devises contre le dollar, GBPUSD (un des trois meilleurs marchés à la sélection) | 95 | +0,146 % | 0,010 % | +0,183 % | +2,3 | +0,016 % | +0,2 | +1,5 % | +0,1 % | +2,5 | positive, sous la barre |
| panier entier : sept devises contre le dollar, EURUSD (un des trois meilleurs marchés à la sélection) | 95 | +0,093 % | 0,006 % | +0,106 % | +1,2 | +0,023 % | +0,2 | +0,8 % | +0,2 % | +1,4 | positive, sous la barre |
| panier entier : sept devises contre le dollar, USDJPY (un des trois meilleurs marchés à la sélection) | 95 | +0,094 % | 0,008 % | +0,004 % | +0,0 | +0,221 % | +1,6 | +0,0 % | +1,7 % | +1,6 | positive, sous la barre |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| panier entier : sept devises contre le dollar, marchés de la source | 380 | +0,109 % | 0,017 % | +0,123 % | +1,5 | -0,001 % | -0,0 | +1,0 % | -0,0 % | +1,7 | ne tient pas |
| sans le yen ni le franc suisse, marchés de la source | 285 | +0,101 % | 0,017 % | +0,115 % | +1,3 | -0,004 % | -0,0 | +0,9 % | -0,0 % | +1,5 | ne tient pas |
| contrôle : tous les autres jours, marchés de la source | 12112 | -0,009 % | 0,017 % | -0,041 % | -3,8 | -0,037 % | -2,8 | -10,4 % | -9,3 % | -0,4 | perd même sans frais |
| panier entier : sept devises contre le dollar, USDCHF (un des trois meilleurs marchés à la sélection) | 95 | +0,130 % | 0,017 % | +0,148 % | +1,8 | +0,009 % | +0,1 | +1,2 % | +0,1 % | +2,0 | positive, sous la barre |
| panier entier : sept devises contre le dollar, AUDUSD (un des trois meilleurs marchés à la sélection) | 95 | +0,128 % | 0,009 % | +0,151 % | +1,3 | +0,035 % | +0,2 | +1,2 % | +0,3 % | +1,5 | positive, sous la barre |
| panier entier : sept devises contre le dollar, USDCAD (un des trois meilleurs marchés à la sélection) | 95 | +0,076 % | 0,014 % | +0,088 % | +1,1 | -0,026 % | -0,4 | +0,7 % | -0,2 % | +1,5 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| panier entier : sept devises contre le dollar, marchés de la source | 72 | -0,071 % | 0,047 % | -0,018 % | -0,1 | -0,345 % | -1,7 | -0,1 % | -2,9 % | -0,6 | trop peu de trades |
| sans le yen ni le franc suisse, marchés de la source | 48 | -0,123 % | 0,049 % | -0,108 % | -0,7 | -0,324 % | -1,4 | -0,9 % | -2,8 % | -1,1 | trop peu de trades |
| contrôle : tous les autres jours, marchés de la source | 2214 | -0,002 % | 0,051 % | -0,062 % | -3,3 | -0,077 % | -2,8 | -15,6 % | -19,4 % | +0,2 | perd même sans frais |
| contrôle : tous les autres jours, EURUSD (un des trois meilleurs marchés à la sélection) | 738 | +0,005 % | 0,038 % | -0,030 % | -1,6 | -0,072 % | -2,8 | -7,6 % | -18,0 % | +0,5 | perd, mangée par les frais |
| contrôle : tous les autres jours, USDJPY (un des trois meilleurs marchés à la sélection) | 738 | -0,020 % | 0,044 % | -0,089 % | -3,3 | -0,066 % | -1,8 | -22,3 % | -16,5 % | -0,0 | perd même sans frais |
| contrôle : tous les autres jours, GBPUSD (un des trois meilleurs marchés à la sélection) | 738 | +0,008 % | 0,072 % | -0,067 % | -3,6 | -0,094 % | -3,3 | -16,9 % | -23,6 % | +0,3 | perd, mangée par les frais |

### Yen vendu le jour de la Banque du Japon

Source : Philippe Mueller, Alireza Tahbaz-Salehi et Andrea Vedolin (« Exchange Rates and Monetary Policy Uncertainty », Journal of Finance, 2017) (https://www.fmg.ac.uk/sites/default/files/publications/dp-54.pdf). Jours de décision de la Banque du Japon, février 1998 à décembre 2010 (une quinzaine par an) : vendre le yen contre les autres devises du G10, de 16 h la veille à 16 h (New York), rapporte +0,182 % contre +0,008 % les autres jours (écart : t de 2,8). Aucun effet pour les autres banques centrales testées.

Règle codée : jours de décision programmée de la Banque du Japon, 2015-2026 (dernier jour de chaque réunion, liste de boj.or.jp ; sans les réunions non programmées des 16 mars et 22 mai 2020). USD/JPY acheté à la clôture de la bougie qui précède, vendu à la clôture du jour de décision ; EUR/JPY et GBP/JPY de même (hors univers). Sans stop. Ce qui s'écarte : l'étude vend le yen contre neuf devises, nous contre trois ; elle va de 16 h à 16 h à New York, comme nos bougies refaites sur la séance à une heure près ; sur les bougies journalières du courtier (minuit à minuit UTC depuis 2020) l'entrée se fait à 9 h à Tokyo, trois heures environ avant la décision, au lieu de six ou sept. Huit décisions par an (quatorze en 2015), contre une quinzaine dans l'étude. Contrôle : le même achat tous les autres jours.

Relecture de la source : seconde relecture, le 16 décembre 2026 : tableau 5 (toutes les devises achetées contre le yen, depuis février 1998, une quinzaine de décisions par an, +0,182 % contre +0,008 %, écart de 17,4 points de base, t de 2,8) ; aucun effet pour l'Australie, l'Angleterre, la Nouvelle-Zélande et la Suisse. Calendrier : les 101 dates comparées une à une aux pages de boj.or.jp (réunions passées et 2026). Sur nos cours : la bougie du jour contient la décision (USD/JPY +1,9 % le 29 janvier 2016, -3,7 % le 20 décembre 2022) ; les trois plus fortes baisses (28 avril et 29 juillet 2016, 20 décembre 2022) pèsent plus de la moitié de la perte moyenne d'avant 2023, négative sept années sur huit.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| jour de décision de la Banque du Japon, marchés de la source | 100 | -0,054 % | 0,008 % | -0,248 % | -2,1 | +0,325 % | +1,6 | -2,1 % | +2,6 % | -0,7 | ne tient pas |
| contrôle : tous les autres jours, marchés de la source | 2995 | +0,014 % | 0,008 % | -0,004 % | -0,4 | -0,007 % | -0,4 | -1,1 % | -1,8 % | +0,2 | perd, mangée par les frais |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| jour de décision de la Banque du Japon, tous les marchés | 200 | -0,017 % | 0,013 % | -0,227 % | -2,2 | +0,383 % | +2,0 | -2,0 % | +3,0 % | -0,2 | ne tient pas |
| contrôle : tous les autres jours, tous les marchés | 6004 | +0,009 % | 0,013 % | -0,018 % | -1,4 | -0,011 % | -0,7 | -4,4 % | -2,7 % | +0,2 | perd, mangée par les frais |
| contrôle : tous les autres jours, EURJPY (un des trois meilleurs marchés à la sélection) | 3002 | +0,010 % | 0,012 % | -0,014 % | -1,2 | -0,012 % | -0,8 | -3,5 % | -3,0 % | +0,3 | perd, mangée par les frais |
| contrôle : tous les autres jours, GBPJPY (un des trois meilleurs marchés à la sélection) | 3002 | +0,008 % | 0,014 % | -0,022 % | -1,3 | -0,010 % | -0,6 | -5,4 % | -2,5 % | +0,2 | perd, mangée par les frais |
| jour de décision de la Banque du Japon, EURJPY (un des trois meilleurs marchés à la sélection) | 100 | -0,019 % | 0,012 % | -0,216 % | -2,1 | +0,356 % | +1,9 | -1,9 % | +2,8 % | -0,3 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| jour de décision de la Banque du Japon, marchés de la source | 23 | +0,183 % | 0,043 % | +0,441 % | +1,7 | -0,577 % | -1,5 | +3,5 % | -4,3 % | +0,8 | trop peu de trades |
| contrôle : tous les autres jours, marchés de la source | 739 | +0,013 % | 0,044 % | -0,048 % | -1,9 | -0,030 % | -1,0 | -12,2 % | -7,6 % | -0,3 | perd, mangée par les frais |

### Or du jeudi soir au vendredi soir

Source : rapport In Gold We Trust 2024 (Incrementum) ; lettre Beyond Passive (Substack, « The Friday gold trade ») (https://ingoldwetrust.report/nuggets/calendar-anomalies-and-the-gold-market/?lang=en). In Gold We Trust, fonds GLD, novembre 2004 à décembre 2023, sans frais ni test : +0,11 % en moyenne le vendredi, le meilleur jour ; -0,01 % le lundi, seul jour négatif. Beyond Passive (beyondpassive.substack.com/p/the-friday-gold-trade-a-conditional), GLD depuis décembre 2007 : acheté chaque jeudi à la clôture, +0,10 % par trade, facteur de profit 1,29, Sharpe 0,57, pire baisse -18 % ; avec un filtre VIX / VIX3M entre 0,91 et 1,00 le jeudi, +0,267 % par trade (filtre choisi sur ces mêmes données).

Règle codée : achat seul, sans stop. Bougies de 30 minutes : achat le jeudi à 16 h, vente le vendredi à 16 h, heure de New York, la clôture du fonds de la source (si la bougie de 16 h manque le vendredi, la première des trois heures suivantes, sinon le jour coté suivant). Bougies journalières : achat à la clôture de la bougie du jeudi, vente à la clôture de la suivante (clôture de séance jusqu'à fin 2017 ; ensuite minuit UTC, soit 19 h ou 20 h à New York le jeudi, puis la dernière cotation du vendredi, 17 h) ; si le vendredi n'est pas coté, la vente se fait à la clôture du lundi. Contrôles : la même tenue d'un jour achetée chacun des quatre autres soirs (celle du vendredi passe le week-end). Ce qui s'écarte : notre or est un CFD, pas le fonds GLD ; la source ne dit pas clairement sa sortie (elle parle de trades d'un jour, et ailleurs d'une revente le lundi matin), la clôture du vendredi est notre lecture ; le filtre VIX / VIX3M n'est pas codé, nous n'avons pas le VIX à trois mois.

Relecture de la source : seconde relecture, le 16 décembre 2026 : In Gold We Trust (GLD de novembre 2004 à fin 2023, vendredi +0,11 %, lundi -0,01 %, les autres jours sans chiffre dans le texte, mode de calcul non dit) ; Beyond Passive (GLD depuis décembre 2007, achat le jeudi à la clôture, +0,099 % par vendredi, facteur de profit 1,29, Sharpe 0,57, pire baisse -18 %, +0,267 % avec le filtre ; la sortie n'est pas écrite, l'auteur parle de trades d'un jour ; aucun autre jour testé, ni nombre de trades). Sur nos cours de 30 minutes : 140 trades sur 146 tiennent 24 heures ; six vendredis fériés à New York, la bougie de 16 h manque et la vente se fait à la reprise du dimanche soir.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| jeudi soir au vendredi soir, marchés de la source | 621 | +0,075 % | 0,011 % | +0,043 % | +1,0 | +0,056 % | +0,6 | +2,2 % | +2,9 % | +0,7 | positive, sous la barre |
| contrôle : lundi soir au mardi soir, marchés de la source | 607 | +0,009 % | 0,011 % | -0,040 % | -0,9 | +0,028 % | +0,3 | -2,0 % | +1,4 % | -0,8 | ne tient pas |
| contrôle : mardi soir au mercredi soir, marchés de la source | 624 | +0,074 % | 0,011 % | +0,021 % | +0,5 | +0,102 % | +1,2 | +1,1 % | +5,3 % | +0,8 | positive, sous la barre |
| contrôle : mercredi soir au jeudi soir, marchés de la source | 621 | +0,023 % | 0,011 % | -0,011 % | -0,3 | +0,014 % | +0,2 | -0,6 % | +0,7 % | -0,4 | ne tient pas |
| contrôle : vendredi soir au lundi soir, marchés de la source | 602 | +0,028 % | 0,011 % | -0,062 % | -1,5 | +0,038 % | +0,4 | -3,1 % | +1,9 % | -0,4 | ne tient pas |

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| jeudi soir au vendredi soir, marchés de la source | 146 | -0,008 % | 0,011 % | +0,046 % | +0,4 | -0,209 % | -0,6 | +2,3 % | -10,4 % | -0,7 | ne tient pas |
| contrôle : lundi soir au mardi soir, marchés de la source | 141 | +0,052 % | 0,011 % | +0,097 % | +0,9 | -0,127 % | -0,5 | +4,7 % | -6,1 % | -0,3 | ne tient pas |
| contrôle : mardi soir au mercredi soir, marchés de la source | 152 | +0,116 % | 0,011 % | +0,026 % | +0,3 | +0,225 % | +0,8 | +1,4 % | +11,5 % | +0,3 | positive, sous la barre |
| contrôle : mercredi soir au jeudi soir, marchés de la source | 150 | +0,065 % | 0,011 % | +0,187 % | +1,9 | -0,268 % | -1,1 | +9,5 % | -14,0 % | -0,2 | ne tient pas |
| contrôle : vendredi soir au lundi soir, marchés de la source | 144 | +0,048 % | 0,013 % | -0,009 % | -0,4 | -0,012 % | -0,1 | -0,5 % | -0,6 % | +0,8 | perd, mangée par les frais |

### CVR3 de Connors, sur les clôtures du VIX : acheter quand il clôture 10 % au-dessus de sa moyenne 10 jours

Source : Larry Connors (TradingMarkets, « Connors VIX Reversals », 24 septembre 2002) (https://tradingmarkets.com/?p=661251). Contrats S&P 500, 1993-2002 : « mieux que 68 % » de retournements de deux à trois jours bien prédits, un signal toutes les deux semaines et demie environ. Ni gain moyen, ni frais, ni période de contrôle.

Règle codée : règle de la source : achat à la clôture le jour où le plus bas du VIX est au-dessus de sa moyenne 10 jours et où sa clôture la dépasse d'au moins 10 % ; sortie à la clôture le jour où le VIX passe en séance sous sa moyenne 10 jours de la veille, « ou en deux à quatre jours » ; miroir à la vente (plus haut du VIX sous sa moyenne, clôture au moins 10 % dessous). Ce qui s'écarte, et c'est beaucoup : faute du plus haut et du plus bas du VIX, la première condition est abandonnée (seule compte la clôture à 10 % de la moyenne) et la sortie attend que le VIX clôture, et non passe en séance, de l'autre côté de sa moyenne de la veille ; au plus tard à la clôture du quatrième jour. C'est une version approchée, plus large à l'entrée et parfois plus lente à la sortie. Moyenne simple (la source ne précise pas), prise sur nos bougies : un jour coté sans clôture du VIX répète celle de la veille. Nous n'avons du VIX que ses clôtures, tenues pour connues à 16 h à New York alors qu'elles tombent à 16 h 15 : un achat « à la clôture » sur une bougie de séance (jusqu'à fin 2018, et sur les bougies refaites) les lit un quart d'heure trop tôt, comme la source. La deuxième ligne entre donc à l'ouverture suivante. Non codées : la variante de StockCharts (clôture du VIX sous son ouverture, il faudrait l'ouverture du VIX) ; le RSI(7) filtré par un VIX au-dessus de 20 est déjà au catalogue (replis, deuxième tour). US100 est une extension.

Relecture de la source : seconde relecture, le 16 décembre 2026 : les règles d'achat, de vente et de sortie de l'article (plus bas ou plus haut du VIX contre sa moyenne 10 jours, clôture à 10 % de cette moyenne, entrée à la clôture, sortie quand le VIX passe en séance de l'autre côté de la moyenne de la veille ou en deux à quatre jours), « plus de 68 % » sur neuf ans, un signal toutes les deux semaines et demie, type de moyenne non précisé. Notre fichier du VIX n'a que des clôtures : ce qui est mesuré ici n'est pas la règle de Connors mais une version plus large (30 signaux par an au lieu de 21). La fiche de StockCharts n'a pas été relue.

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achats et ventes, à la clôture, marchés de la source | 365 | +0,043 % | 0,008 % | -0,039 % | -0,2 | -0,013 % | -0,1 | -1,2 % | -0,4 % | +0,3 | perd, mangée par les frais |
| achats et ventes, à la clôture, tous les marchés | 731 | +0,088 % | 0,007 % | +0,009 % | +0,1 | +0,029 % | +0,1 | +0,3 % | +0,8 % | +0,7 | positive, sous la barre |
| achats et ventes, à l'ouverture suivante, marchés de la source | 365 | +0,047 % | 0,008 % | -0,024 % | -0,2 | -0,014 % | -0,1 | -0,7 % | -0,4 % | +0,3 | perd, mangée par les frais |
| achats et ventes, à l'ouverture suivante, tous les marchés | 731 | +0,074 % | 0,007 % | -0,001 % | -0,0 | +0,026 % | +0,1 | -0,0 % | +0,8 % | +0,6 | ne tient pas |
| achats et ventes, à la clôture, US100 (un des trois meilleurs marchés à la sélection) | 366 | +0,133 % | 0,006 % | +0,056 % | +0,3 | +0,070 % | +0,3 | +1,7 % | +2,1 % | +1,0 | positive, sous la barre |
| achats et ventes, à l'ouverture suivante, US100 (un des trois meilleurs marchés à la sélection) | 366 | +0,102 % | 0,006 % | +0,022 % | +0,1 | +0,065 % | +0,3 | +0,7 % | +1,9 % | +0,8 | positive, sous la barre |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achats et ventes, à la clôture, marchés de la source | 93 | +0,096 % | 0,008 % | -0,151 % | -0,7 | +0,370 % | +1,0 | -4,7 % | +12,3 % | +0,6 | ne tient pas |
| achats et ventes, à la clôture, tous les marchés | 186 | +0,119 % | 0,008 % | -0,206 % | -0,9 | +0,546 % | +1,2 | -6,4 % | +18,1 % | +0,6 | ne tient pas |
| achats et ventes, à l'ouverture suivante, marchés de la source | 93 | +0,070 % | 0,007 % | -0,110 % | -0,5 | +0,272 % | +0,8 | -3,4 % | +9,0 % | +0,5 | ne tient pas |
| achats et ventes, à l'ouverture suivante, tous les marchés | 186 | +0,045 % | 0,008 % | -0,168 % | -0,6 | +0,312 % | +0,8 | -5,2 % | +10,4 % | +0,3 | ne tient pas |
| achats et ventes, à l'ouverture suivante, US100 (un des trois meilleurs marchés à la sélection) | 93 | +0,021 % | 0,009 % | -0,226 % | -0,7 | +0,352 % | +0,8 | -7,0 % | +11,7 % | +0,2 | ne tient pas |
| achats et ventes, à la clôture, US100 (un des trois meilleurs marchés à la sélection) | 93 | +0,141 % | 0,009 % | -0,262 % | -1,0 | +0,722 % | +1,3 | -8,1 % | +24,0 % | +0,6 | ne tient pas |

### Nuit avant l'emploi, l'ISM et le PIB

Source : Grace Xing Hu, Jun Pan, Jiang Wang et Haoxiang Zhu (« Premium for heightened uncertainty », Journal of Financial Economics, 2022) ; chiffres repris par Ai, Bansal et Guo (NBER 31923) (https://www.mit.edu/~zhuh/HuPanWangZhu_preannouncement.pdf). Contrats S&P 500, septembre 1994 à mai 2018, sans frais, de 16 h la veille à 5 minutes avant la publication : emploi +0,101 % (t de 3,6 ; 243 publications), ISM +0,091 % (t de 2,1 ; 276), PIB +0,075 % (t de 2,1 ; 233), Fed +0,271 % ; +0,007 % les nuits sans annonce ; rien avant les indices de prix. Hors Fed : +0,070 % sur 2012-2018 (t de 2,3). Quand le VIX a le plus monté sur les six jours d'avant (le cinquième le plus haut) : +0,170 % contre +0,071 % hors Fed. Ai, Bansal et Guo, 1997-2022 : emploi +0,085 %, ISM +0,144 %, PIB +0,084 %.

Règle codée : indices américains, heure de New York, achat seul, sans stop. Cours à la minute (bougies de 5 minutes) : achat à 16 h le jour de bourse qui précède la publication, vente à 8 h 25 pour l'emploi et le PIB (publiés à 8 h 30), à 9 h 55 pour l'ISM manufacturier (10 h) ; si la bougie de vente manque, à la clôture de la suivante. Bougies de 30 minutes, qui ne couvrent que la séance : achat à la clôture de la séance, vente à l'ouverture de la suivante (9 h 30) ; c'est encore avant le chiffre pour l'ISM, mais une heure après pour l'emploi et le PIB : ces lignes-là contiennent la réaction au chiffre, que l'étude évite. Dates : celles de la technique des jours d'annonce (bls.gov, bea.gov ; règle de l'ISM, sans janvier) ; pour le PIB, les trois estimations de chaque trimestre (l'étude compte 233 publications en 24 ans, sans dire lesquelles). Une publication un jour où la bourse est fermée (l'emploi du vendredi saint 2026) n'est pas jouée. Variante de l'étude : seulement si le VIX a monté plus que d'habitude sur les six séances jusqu'à la veille (clôture de la veille moins celle de six séances plus tôt, au-dessus des quatre cinquièmes de ses valeurs passées depuis 2014 ; l'étude prend le cinquième le plus haut de son échantillon entier, ce qui lit l'avenir ; le VIX clôture un quart d'heure après notre achat). Contrôle : mêmes heures, les nuits qui ne précèdent aucune annonce (emploi, ISM, PIB, prix, Fed ; les ISM de janvier, non datés, y tombent). US100 est une extension.

Relecture de la source : seconde relecture, le 16 décembre 2026 : fenêtre (16 h la veille à 5 minutes avant la publication), contrats S&P 500 de septembre 1994 à mai 2018, tableau 1 (Fed, emploi, ISM manufacturier, PIB, prix), sous-périodes hors Fed, tableau 6 (VIX de la veille moins celui de six séances plus tôt, cinquième le plus haut de l'échantillon : +0,170 % contre +0,071 % hors Fed) ; l'étude ne dit pas quelles estimations du PIB elle compte ; chiffres d'Ai, Bansal et Guo relus dans leur tableau 2. Sur nos bougies de 30 minutes : achats à la clôture de la veille, ventes à 9 h 30, 34 nuits par an ; ce n'est pas la fenêtre de l'étude pour l'emploi et le PIB. La règle à la minute n'a tourné que sur des bougies fabriquées.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| emploi, ISM et PIB, marchés de la source | 99 | +0,030 % | 0,008 % | +0,001 % | +0,0 | -0,022 % | -0,2 | +0,0 % | -0,8 % | -0,3 | ne tient pas |
| emploi, ISM et PIB, tous les marchés | 198 | +0,041 % | 0,008 % | +0,019 % | +0,2 | -0,026 % | -0,2 | +0,6 % | -0,9 % | -0,2 | ne tient pas |
| emploi seul, marchés de la source | 34 | +0,058 % | 0,008 % | +0,047 % | +0,3 | -0,013 % | -0,1 | +0,5 % | -0,2 % | +0,1 | trop peu de trades |
| emploi seul, tous les marchés | 68 | +0,082 % | 0,009 % | +0,067 % | +0,3 | +0,018 % | +0,1 | +0,8 % | +0,2 % | +0,2 | trop peu de trades |
| ISM seul, marchés de la source | 33 | -0,004 % | 0,008 % | -0,065 % | -0,5 | -0,037 % | -0,2 | -0,7 % | -0,4 % | -0,7 | trop peu de trades |
| ISM seul, tous les marchés | 66 | -0,025 % | 0,008 % | -0,054 % | -0,4 | -0,122 % | -0,6 | -0,6 % | -1,4 % | -0,8 | trop peu de trades |
| PIB seul, marchés de la source | 34 | +0,023 % | 0,007 % | -0,001 % | -0,0 | -0,017 % | -0,1 | -0,0 % | -0,2 % | -0,3 | trop peu de trades |
| PIB seul, tous les marchés | 68 | +0,044 % | 0,008 % | +0,010 % | +0,1 | +0,022 % | +0,1 | +0,1 % | +0,3 % | -0,1 | trop peu de trades |
| emploi, ISM et PIB après une montée du VIX sur six jours, marchés de la source | 22 | +0,027 % | 0,007 % | +0,088 % | +0,3 | -0,167 % | -0,4 | +0,6 % | -1,4 % | -0,1 | trop peu de trades |
| emploi, ISM et PIB après une montée du VIX sur six jours, tous les marchés | 44 | +0,107 % | 0,008 % | +0,130 % | +0,5 | -0,021 % | -0,0 | +0,9 % | -0,2 % | +0,2 | trop peu de trades |
| contrôle : les nuits sans annonce, marchés de la source | 580 | +0,065 % | 0,008 % | +0,023 % | +0,7 | +0,029 % | +0,6 | +4,6 % | +5,6 % | +0,3 | positive, sous la barre |
| contrôle : les nuits sans annonce, tous les marchés | 1160 | +0,069 % | 0,008 % | +0,033 % | +0,9 | +0,021 % | +0,3 | +6,6 % | +4,0 % | +0,1 | positive, sous la barre |
| contrôle : les nuits sans annonce, US100 (un des trois meilleurs marchés à la sélection) | 580 | +0,074 % | 0,008 % | +0,043 % | +1,0 | +0,013 % | +0,2 | +8,5 % | +2,5 % | +0,0 | positive, sous la barre |
| emploi, ISM et PIB, US100 (un des trois meilleurs marchés à la sélection) | 99 | +0,052 % | 0,008 % | +0,036 % | +0,3 | -0,029 % | -0,1 | +1,2 % | -1,1 % | -0,2 | ne tient pas |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| emploi, ISM et PIB, marchés de la source | 66 | +0,005 % | 0,007 % | -0,081 % | -0,7 | +0,054 % | +0,4 | -2,6 % | +1,9 % | -0,3 | ne tient pas |
| emploi, ISM et PIB, tous les marchés | 132 | +0,015 % | 0,007 % | -0,065 % | -0,5 | +0,053 % | +0,3 | -2,0 % | +1,9 % | -0,1 | ne tient pas |
| emploi seul, marchés de la source | 22 | -0,064 % | 0,007 % | -0,177 % | -0,7 | +0,051 % | +0,4 | -1,9 % | +0,6 % | -0,5 | trop peu de trades |
| emploi seul, tous les marchés | 44 | -0,046 % | 0,007 % | -0,176 % | -0,6 | +0,099 % | +0,4 | -1,8 % | +1,2 % | -0,3 | trop peu de trades |
| ISM seul, marchés de la source | 22 | -0,051 % | 0,006 % | -0,276 % | -1,4 | +0,201 % | +1,0 | -2,9 % | +2,4 % | -0,7 | trop peu de trades |
| ISM seul, tous les marchés | 44 | -0,063 % | 0,007 % | -0,257 % | -1,2 | +0,133 % | +0,5 | -2,7 % | +1,6 % | -0,7 | trop peu de trades |
| PIB seul, marchés de la source | 23 | +0,088 % | 0,007 % | +0,138 % | +1,2 | -0,091 % | -0,3 | +1,6 % | -1,1 % | +0,5 | trop peu de trades |
| PIB seul, tous les marchés | 46 | +0,109 % | 0,007 % | +0,161 % | +1,1 | -0,072 % | -0,2 | +1,8 % | -0,9 % | +0,5 | trop peu de trades |
| emploi, ISM et PIB après une montée du VIX sur six jours, marchés de la source | 15 | -0,061 % | 0,007 % | -0,116 % | -0,3 | -0,048 % | -0,1 | -0,9 % | -0,4 % | -0,1 | trop peu de trades |
| emploi, ISM et PIB après une montée du VIX sur six jours, tous les marchés | 30 | +0,041 % | 0,007 % | -0,105 % | -0,3 | +0,236 % | +0,3 | -0,8 % | +1,8 % | +0,2 | trop peu de trades |
| contrôle : les nuits sans annonce, marchés de la source | 393 | +0,045 % | 0,007 % | -0,018 % | -0,4 | +0,048 % | +1,0 | -3,5 % | +9,6 % | +0,7 | ne tient pas |
| contrôle : les nuits sans annonce, tous les marchés | 786 | +0,047 % | 0,007 % | -0,010 % | -0,2 | +0,038 % | +0,6 | -2,0 % | +7,6 % | +0,5 | ne tient pas |
| contrôle : les nuits sans annonce, US100 (un des trois meilleurs marchés à la sélection) | 393 | +0,048 % | 0,007 % | -0,003 % | -0,1 | +0,028 % | +0,3 | -0,6 % | +5,6 % | +0,3 | ne tient pas |
| emploi, ISM et PIB, US100 (un des trois meilleurs marchés à la sélection) | 66 | +0,026 % | 0,007 % | -0,049 % | -0,4 | +0,053 % | +0,2 | -1,5 % | +1,9 % | +0,0 | ne tient pas |

### Veille de BCE sur les indices européens

Source : Quantpedia (« Uncovering the Pre-ECB Drift and Its Trading Strategy Applications », et sa note sur les banques d'Angleterre, du Japon et de Suisse) (https://quantpedia.com/uncovering-the-pre-ecb-drift-and-its-trading-strategy-applications/). DAX depuis septembre 1998, STOXX 50 depuis 2007 : rendement « positif » la veille de la décision de la BCE (de la clôture de J-2 à celle de J-1), réaction négative de l'ouverture à la clôture le jour J. Seconde note (fonds EWU, EWJ, EWL, 2010-2025) : hausse sur J-2 et J-1. Tous les chiffres sont dans des images ; aucun frais.

Règle codée : J est le jour de décision de la BCE (jours de conférence de presse, 2015-2026, liste de ecb.europa.eu ; sans les décisions hors calendrier). DE40, EU50 et FR40 : achat à la clôture de J-2, vente à la clôture de J-1, en jours de bourse du marché ; une décision un jour où sa bourse est fermée n'est pas jouée. Sans stop. Deuxième ligne (seconde note) : achat à la clôture de J-3. Contrôle : le même achat d'un jour, tous les autres jours. Même règle sur le Japon 225 avec les décisions programmées de la Banque du Japon (boj.or.jp) et sur la Suisse 20 avec les examens trimestriels de la Banque nationale suisse (snb.ch) : marchés hors univers, dont les jours fériés ne sont pas retirés, là où la source joue des fonds cotés à New York. Non joué : le Royaume-Uni, faute d'une liste officielle des décisions de la Banque d'Angleterre relue pour toute la période (son site ne laisse lire que 2026 et mars à décembre 2015). Le FR40 est une extension. Clôture sur les bougies journalières du courtier : celle de la bourse jusqu'à fin 2018 (janvier 2019 pour le RTY et le pétrole, fin 2023 pour le DE40), puis minuit UTC ; sur les bougies de séance, la clôture de la bourse. Jours de bourse : les bougies du marché, sauf celles datées d'un jour où sa bourse est fermée (le courtier cote quand même ces jours-là).

Relecture de la source : seconde relecture, le 16 décembre 2026 : la règle est écrite en toutes lettres (achat à la clôture de J-2, vente à celle de J-1, J jour de la conférence de presse ; DAX depuis septembre 1998, STOXX 50 depuis 2007), la tenue de deux jours aussi ; aucun chiffre lisible, tout est en images, et la seconde note ne dit pas ses heures. Calendriers comparés date par date aux pages officielles : les 96 décisions de la BCE (communiqués « Monetary policy decisions » de chaque année, ecb.europa.eu), les 101 de la Banque du Japon (boj.or.jp), les 48 examens de la Banque nationale suisse (snb.ch).

Bougies journalières du courtier (douze ans) :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| veille : de la clôture de J-2 à celle de J-1, marchés de la source | 190 | +0,156 % | 0,041 % | +0,217 % | +1,2 | -0,163 % | -0,9 | +1,7 % | -1,3 % | +0,9 | ne tient pas |
| veille : de la clôture de J-2 à celle de J-1, tous les marchés | 285 | +0,156 % | 0,032 % | +0,216 % | +1,2 | -0,133 % | -0,8 | +1,7 % | -1,0 % | +0,9 | ne tient pas |
| deux jours : de la clôture de J-3 à celle de J-1, marchés de la source | 190 | +0,234 % | 0,041 % | +0,338 % | +1,4 | -0,247 % | -1,2 | +2,7 % | -2,0 % | +0,9 | ne tient pas |
| deux jours : de la clôture de J-3 à celle de J-1, tous les marchés | 285 | +0,241 % | 0,032 % | +0,346 % | +1,4 | -0,216 % | -1,2 | +2,7 % | -1,7 % | +1,0 | ne tient pas |
| contrôle : tous les autres jours, marchés de la source | 5859 | +0,029 % | 0,041 % | -0,061 % | -2,2 | -0,008 % | -0,3 | -14,8 % | -2,0 % | -0,2 | perd, mangée par les frais |
| contrôle : tous les autres jours, tous les marchés | 8803 | +0,027 % | 0,032 % | -0,050 % | -1,8 | -0,011 % | -0,5 | -12,2 % | -2,8 % | -0,2 | perd, mangée par les frais |
| deux jours : de la clôture de J-3 à celle de J-1, EU50 (un des trois meilleurs marchés à la sélection) | 95 | +0,258 % | 0,049 % | +0,367 % | +1,5 | -0,259 % | -1,2 | +2,9 % | -2,0 % | +1,1 | ne tient pas |
| deux jours : de la clôture de J-3 à celle de J-1, FR40 (un des trois meilleurs marchés à la sélection) | 95 | +0,255 % | 0,016 % | +0,362 % | +1,5 | -0,155 % | -0,8 | +2,9 % | -1,2 % | +1,1 | ne tient pas |
| veille : de la clôture de J-2 à celle de J-1, FR40 (un des trois meilleurs marchés à la sélection) | 95 | +0,158 % | 0,016 % | +0,214 % | +1,3 | -0,073 % | -0,4 | +1,7 % | -0,6 % | +1,0 | ne tient pas |

Bougies journalières de marchés hors univers, jamais regardés pendant la mise au point :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| veille : de la clôture de J-2 à celle de J-1, tous les marchés | 148 | +0,059 % | 0,018 % | -0,058 % | -0,6 | +0,166 % | +0,8 | -0,4 % | +1,0 % | +0,2 | ne tient pas |
| deux jours : de la clôture de J-3 à celle de J-1, tous les marchés | 148 | +0,305 % | 0,018 % | +0,193 % | +1,3 | +0,316 % | +1,3 | +1,2 % | +1,9 % | +1,8 | positive, sous la barre |
| contrôle : tous les autres jours, tous les marchés | 5894 | +0,034 % | 0,019 % | -0,028 % | -1,3 | +0,008 % | +0,3 | -6,9 % | +1,9 % | -0,0 | ne tient pas |
| deux jours : de la clôture de J-3 à celle de J-1, J225 (un des trois meilleurs marchés à la sélection) | 100 | +0,412 % | 0,016 % | +0,202 % | +1,1 | +0,632 % | +1,9 | +1,7 % | +5,0 % | +2,1 | positive, sous la barre |
| deux jours : de la clôture de J-3 à celle de J-1, SW20 (un des trois meilleurs marchés à la sélection) | 48 | +0,083 % | 0,021 % | +0,173 % | +0,7 | -0,298 % | -1,1 | +0,7 % | -1,2 % | +0,1 | ne tient pas |
| veille : de la clôture de J-2 à celle de J-1, SW20 (un des trois meilleurs marchés à la sélection) | 48 | +0,004 % | 0,021 % | +0,045 % | +0,3 | -0,208 % | -0,9 | +0,2 % | -0,8 % | -0,2 | ne tient pas |

Bougies du jour refaites sur la séance :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| veille : de la clôture de J-2 à celle de J-1, marchés de la source | 46 | +0,170 % | 0,021 % | +0,370 % | +1,5 | -0,428 % | -1,4 | +3,0 % | -3,2 % | +0,6 | trop peu de trades |
| veille : de la clôture de J-2 à celle de J-1, tous les marchés | 69 | +0,181 % | 0,018 % | +0,338 % | +1,5 | -0,309 % | -1,0 | +2,7 % | -2,3 % | +0,7 | trop peu de trades |
| deux jours : de la clôture de J-3 à celle de J-1, marchés de la source | 46 | -0,136 % | 0,021 % | -0,150 % | -0,6 | -0,317 % | -0,7 | -1,2 % | -2,4 % | -1,2 | trop peu de trades |
| deux jours : de la clôture de J-3 à celle de J-1, tous les marchés | 69 | -0,122 % | 0,018 % | -0,173 % | -0,8 | -0,209 % | -0,5 | -1,4 % | -1,6 % | -1,2 | trop peu de trades |
| contrôle : tous les autres jours, marchés de la source | 1447 | +0,051 % | 0,021 % | +0,000 % | +0,0 | -0,005 % | -0,1 | +0,0 % | -1,3 % | -0,1 | ne tient pas |
| contrôle : tous les autres jours, tous les marchés | 2172 | +0,038 % | 0,018 % | -0,011 % | -0,3 | -0,012 % | -0,2 | -2,8 % | -3,0 % | -0,2 | perd, mangée par les frais |
| contrôle : tous les autres jours, DE40 (un des trois meilleurs marchés à la sélection) | 722 | +0,060 % | 0,007 % | +0,029 % | +0,8 | +0,005 % | +0,1 | +7,1 % | +1,1 % | -0,1 | positive, sous la barre |
| contrôle : tous les autres jours, EU50 (un des trois meilleurs marchés à la sélection) | 725 | +0,042 % | 0,035 % | -0,028 % | -0,8 | -0,015 % | -0,2 | -7,0 % | -3,7 % | -0,2 | perd, mangée par les frais |
| contrôle : tous les autres jours, FR40 (un des trois meilleurs marchés à la sélection) | 725 | +0,012 % | 0,012 % | -0,034 % | -0,9 | -0,026 % | -0,4 | -8,4 % | -6,4 % | -0,2 | perd, mangée par les frais |

### Gotobi : USD/JPY autour du fixing de Tokyo les jours multiples de 5

Source : Bessho, Sugimoto et Suzuki (prépublication arXiv 2301.13204, 2023) ; script TradingView « Gotobi » d'un auteur anonyme (https://arxiv.org/pdf/2301.13204.pdf). Bessho et al., carnet d'ordres EBS 2018-2020, écart déduit, du mardi au vendredi : achat de 3 h à 9 h 55 (Tokyo) les jours gotobi, 185 trades, facteur de profit 1,46, 60 % de gagnants (les autres jours : 0,51 et 41 %) ; vente de 9 h 55 à midi quand l'achat gagnait à 9 h : 113 trades, facteur de profit 2,09, 57 % de gagnants. Script (tradingview.com/script/EZfE8HHe/), test MetaTrader de septembre 2016 à août 2026 : vente à 9 h 55, sortie à 10 h 20, stop à 0,15 %, 704 trades, facteur de profit 1,81, 58,7 % de gagnants ; perdant les autres jours.

Règle codée : jours gotobi : les 5, 10, 15, 20, 25 et 30 du mois ; celui qui tombe un week-end ou un jour férié japonais est remplacé par le jour ouvré japonais d'avant (jours fériés 2024-2026 du Cabinet Office ; les banques ferment aussi du 31 décembre au 3 janvier). Heures de Tokyo (UTC+9, sans heure d'été), sans filtre. Ligne principale, l'étude : achat à 3 h, vente à 9 h 55, du mardi au vendredi (le lundi à 3 h le marché est fermé). Deuxième : vente à 9 h 55, rachat à midi, seulement si le cours de 9 h dépasse celui de 3 h, du mardi au vendredi. Troisième, le script : vente à 9 h 55, rachat à 10 h 20, stop à 0,15 % du prix d'entrée, lundi compris. Contrôle : l'achat de 3 h à 9 h 55 les autres jours ouvrés japonais. Ce qui s'écarte : cours à la minute en bougies de 5 minutes ; sur les bougies de 30 minutes, 9 h 55 devient 10 h, cinq minutes après le fixing (l'achat y rend un peu de son gain, la vente part en retard) et la ligne du script, qui ne tient que 25 minutes, n'est pas jouée ; le script ajoute le dernier jour de février, pas nous ; la variante de l'étude filtrée par un croisement de moyennes n'est pas reprise. L'achat passe l'heure du financement de nuit (17 h à New York). Le 25 décembre est un jour ouvré au Japon mais le courtier ne cote pas à l'heure du fixing : l'achat de ce jour-là n'est vendu que le lendemain à la même heure (deux trades en trois ans).

Relecture de la source : seconde relecture, le 16 décembre 2026 : les jours (5, 10, 15, 20, 25, 30, le jour ouvré d'avant s'il est férié), l'achat de 3 h à 9 h 55 du mardi au vendredi, la vente de 9 h 55 à midi si l'achat gagnait à 9 h, données EBS 2018-2020, écart déduit ; chiffres des figures 4, 5 et 7 (185 trades, 1,46, 60 % ; autres jours 0,51 et 41 % ; 113 trades, 2,09, 57 %) ; avec le croisement de moyennes, non codé : 65 trades, 2,62. Page du script : vente à 9 h 55, sortie à 10 h 20, stop à 0,15 %, 704 trades, 1,81, 58,7 %, perte les autres jours. Ni l'étude ni le script ne donnent de gain moyen par trade. Jours fermés japonais comparés un à un au fichier du Cabinet Office (2024-2026) et à la page de la Banque du Japon (2026, 31 décembre au 3 janvier). Sur nos bougies de 30 minutes : 180 achats sur 182 tiennent 7 heures.

Bougies de 30 minutes :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achat de 3 h à 9 h 55, marchés de la source | 182 | -0,014 % | 0,007 % | -0,032 % | -1,4 | -0,022 % | -0,9 | -2,0 % | -1,4 % | -0,6 | perd même sans frais |
| vente de 9 h 55 à midi si l'achat gagnait à 9 h, marchés de la source | 93 | +0,005 % | 0,007 % | +0,001 % | +0,1 | -0,009 % | -0,4 | +0,0 % | -0,3 % | +0,5 | ne tient pas |
| contrôle : achat de 3 h à 9 h 55 les autres jours, marchés de la source | 404 | +0,008 % | 0,007 % | -0,014 % | -0,8 | +0,007 % | +0,4 | -1,9 % | +0,9 % | +0,9 | ne tient pas |

Cours à la minute :

| Réglage, lot | Trades | Brut | Coût | Net sélection | t | Net contrôle | t | Par an, sélection | Par an, contrôle | t hors marché | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| achat de 3 h à 9 h 55, marchés de la source | 124 | +0,016 % | 0,007 % | +0,009 % | +0,4 | -0,015 % | -0,6 | +0,5 % | -1,0 % | +1,1 | ne tient pas |
| vente de 9 h 55 à midi si l'achat gagnait à 9 h, marchés de la source | 62 | +0,029 % | 0,007 % | +0,033 % | +1,5 | +0,000 % | +0,0 | +1,0 % | +0,0 % | +1,8 | positive, sous la barre |
| script : vente de 9 h 55 à 10 h 20, stop à 0,15 %, marchés de la source | 139 | +0,037 % | 0,007 % | +0,031 % | +2,9 | +0,027 % | +2,2 | +2,1 % | +1,9 % | +4,6 | positive, sous la barre |
| contrôle : achat de 3 h à 9 h 55 les autres jours, marchés de la source | 270 | +0,013 % | 0,007 % | -0,008 % | -0,4 | +0,012 % | +0,6 | -1,1 % | +1,6 % | +1,1 | ne tient pas |
