# Essais sur l'apprentissage de l'explorateur

Sorti par `python -m fast.essais` le 26 décembre 2026, après le rejeu des 24 mois de cours à la minute (43 marchés,
`python -m fast.replay --mode run`). Seule la lecture ci-dessous est écrite à la main.

## Lecture

Aucun des essais ne fait mieux que les leçons en place. Rien n'a été changé dans le bot.

- Ampleur de la classe au lieu de celle de tous les marchés : même résultat sur 24 mois (-0,031 % par trade), un peu moins
  bien sur un journal neuf (-0,061 % contre -0,056 % sur ses vingt premiers jours). La piste venait de sept jours de direct.
- Le dixième des trades le mieux prévu chaque jour, ceux à qui les ordres de démo vont d'abord : -0,029 % contre -0,088 %
  pour tous les trades. Le tri divise la perte par trois en écartant les marchés chers ; le brut reste nul (-0,010 %).
- Arbres : -0,055 % contre -0,030 % pour les leçons sur les mêmes trades. Voir les combinaisons n'apporte rien.
- Durées : choisir pour chaque idée la meilleure tenue sur la première moitié donne -0,115 % sur la seconde, contre
  -0,094 % avec la durée de l'idée. Les idées à contre-pied perdent plus en durant.
- Seule famille positive sur les deux moitiés, sans être significative (t par jour de -0,1 à +0,7, peu de trades) :
  suivre un mouvement lent (lent-elan-240, lent-elan-60, rare-elan-15).

Les leçons arrivent à leur niveau en quelques semaines : la vitesse n'est pas le frein. Avec les seuls cours, le résultat
avant frais est nul, et aucune façon d'apprendre n'y trouve un sens gagnant. Ce qui manque est une information que les cours
ne portent pas : d'où le relevé de la part des clients d'IG (explorateur « Foule »), gardé depuis le 26 décembre 2026.

289770 trades du rejeu. Chaque jour est prévu avec les seuls trades clos avant. Le t compte un essai par jour.

## Ampleur : celle de tous les marchés, ou celle de la classe d'actifs

| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tout prendre | 289286 | -0,088 % | -89,6 | +0,000 % | +1,6 | 0,089 % | 43 % | -0,083 % | -0,093 % |
| Leçons, ampleur de tous les marchés (en place) | 25616 | -0,031 % | -4,0 | -0,011 % | -0,7 | 0,019 % | 48 % | -0,032 % | -0,030 % |
| Leçons, ampleur de la classe | 27582 | -0,031 % | -4,2 | -0,011 % | -0,8 | 0,019 % | 48 % | -0,031 % | -0,031 % |

Ampleur de la classe, trades rangés du pire au meilleur gain net prévu :

| Net prévu | Net réel | Brut prévu | Brut réel | Écart moyen | Trades |
|---:|---:|---:|---:|---:|---:|
| -0,272 % | -0,242 % | -0,014 % | +0,008 % | 0,258 % | 57858 |
| -0,101 % | -0,091 % | -0,012 % | -0,003 % | 0,089 % | 57857 |
| -0,053 % | -0,048 % | +0,001 % | +0,007 % | 0,054 % | 57857 |
| -0,023 % | -0,027 % | +0,003 % | -0,001 % | 0,026 % | 57857 |
| +0,004 % | -0,030 % | +0,022 % | -0,011 % | 0,018 % | 57857 |

Le dixième des trades de chaque jour au meilleur gain net prévu (ceux à qui les ordres vont d'abord) :

| Choix | Trades | Net moyen | t | Brut moyen | Écart moyen |
|---|---:|---:|---:|---:|---:|
| Ampleur de tous les marchés | 29228 | -0,029 % | -5,1 | -0,010 % | 0,018 % |
| Ampleur de la classe | 29235 | -0,029 % | -4,8 | -0,010 % | 0,018 % |

### Journal neuf : les vingt premiers jours, un départ tous les quarante jours

| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tout prendre | 135904 | -0,088 % | -63,9 | +0,000 % | +1,8 | 0,089 % | 43 % | -0,084 % | -0,092 % |
| Leçons, ampleur de tous les marchés (en place) | 13867 | -0,056 % | -3,5 | -0,031 % | -1,3 | 0,024 % | 46 % | -0,054 % | -0,058 % |
| Leçons, ampleur de la classe | 12538 | -0,061 % | -3,4 | -0,031 % | -1,1 | 0,028 % | 47 % | -0,062 % | -0,060 % |

Le dixième des trades de chaque jour au meilleur gain net prévu (ceux à qui les ordres vont d'abord) :

| Choix | Trades | Net moyen | t | Brut moyen | Écart moyen |
|---|---:|---:|---:|---:|---:|
| Ampleur de tous les marchés | 13727 | -0,045 % | -3,7 | -0,021 % | 0,023 % |
| Ampleur de la classe | 13737 | -0,050 % | -3,8 | -0,024 % | 0,025 % |

## Arbres : un apprenant qui voit les combinaisons

Réappris tous les 30 jours, à partir du 90e. Les trois lignes portent sur les mêmes 255986 trades.

| Choix | Trades | Net moyen | t | Brut moyen | t du brut | Écart moyen | Gagnants | Net, 1re moitié | Net, 2e moitié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tout prendre | 255986 | -0,088 % | -95,4 | -0,000 % | +1,0 | 0,089 % | 43 % | -0,080 % | -0,094 % |
| Leçons, ampleur de la classe | 24484 | -0,030 % | -4,0 | -0,011 % | -0,8 | 0,019 % | 48 % | -0,032 % | -0,028 % |
| Arbres | 24966 | -0,055 % | -2,9 | -0,007 % | +0,1 | 0,047 % | 47 % | -0,065 % | -0,041 % |

Arbres, trades rangés du pire au meilleur gain net prévu :

| Net prévu | Net réel | Brut prévu | Brut réel | Écart moyen | Trades |
|---:|---:|---:|---:|---:|---:|
| -0,310 % | -0,244 % | -0,062 % | -0,003 % | 0,247 % | 51198 |
| -0,099 % | -0,085 % | -0,009 % | +0,004 % | 0,090 % | 51197 |
| -0,050 % | -0,050 % | +0,002 % | +0,003 % | 0,053 % | 51197 |
| -0,019 % | -0,022 % | +0,003 % | +0,001 % | 0,023 % | 51197 |
| +0,035 % | -0,036 % | +0,065 % | -0,005 % | 0,030 % | 51197 |

## Durées : la même entrée gardée plus longtemps

289308 trades comparables. Net moyen par trade, écart payé et nuits financées. Contrôle : la durée de l'idée recalculée donne -0,089 % par trade, le rejeu -0,088 %.

| Idée | Trades | durée de l'idée | x 2 | x 4 | x 8 | un jour | Choisie (1re moitié) | Net 1re moitié | Net 2e moitié | t | 2e moitié, durée de l'idée |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| cassure | 12486 | -0,028 % | -0,019 % | +0,004 % | -0,012 % | -0,028 % | x 4 | +0,025 % | -0,017 % | -1,5 | -0,037 % |
| contre-btc | 366 | -0,302 % | -0,416 % | -0,574 % | -0,751 % | -0,842 % | durée de l'idée | -0,207 % | -0,463 % | -4,1 | -0,463 % |
| contre-dax | 843 | -0,009 % | -0,008 % | +0,008 % | -0,007 % | -0,018 % | un jour | +0,025 % | -0,062 % | -1,8 | -0,001 % |
| contre-euro | 728 | -0,012 % | -0,014 % | -0,029 % | -0,034 % | -0,027 % | un jour | +0,001 % | -0,066 % | -2,6 | -0,021 % |
| contre-or | 630 | -0,247 % | -0,257 % | -0,305 % | -0,312 % | -0,211 % | un jour | -0,076 % | -0,384 % | -0,9 | -0,221 % |
| contre-us500 | 8610 | -0,078 % | -0,069 % | -0,057 % | -0,098 % | -0,077 % | x 4 | -0,051 % | -0,062 % | -2,6 | -0,079 % |
| ecart-retour | 141 | -0,374 % | -0,333 % | +0,019 % | -0,015 % | +0,233 % | un jour | +1,075 % | -1,163 % | -1,3 | -0,605 % |
| ecart-suivi | 141 | -0,086 % | -0,130 % | -0,480 % | -0,360 % | -0,800 % | durée de l'idée | -0,169 % | +0,052 % | -0,2 | +0,052 % |
| elan-15 | 15635 | -0,054 % | -0,039 % | -0,024 % | -0,055 % | -0,054 % | x 4 | -0,007 % | -0,041 % | -2,5 | -0,076 % |
| elan-5 | 28172 | -0,049 % | -0,052 % | -0,042 % | -0,028 % | -0,073 % | x 8 | -0,012 % | -0,043 % | -3,0 | -0,051 % |
| elan-60 | 4604 | -0,016 % | +0,032 % | -0,024 % | -0,039 % | -0,033 % | x 2 | +0,013 % | +0,049 % | -0,8 | -0,002 % |
| europe-9h05-achat | 2056 | -0,016 % | -0,018 % | -0,007 % | -0,005 % | +0,006 % | un jour | +0,032 % | -0,020 % | -0,3 | -0,012 % |
| europe-9h05-vente | 2056 | -0,014 % | -0,013 % | -0,023 % | -0,026 % | -0,066 % | x 2 | -0,013 % | -0,013 % | -0,6 | -0,014 % |
| fausse-cassure | 12486 | -0,060 % | -0,070 % | -0,100 % | -0,122 % | -0,106 % | durée de l'idée | -0,069 % | -0,050 % | -3,0 | -0,050 % |
| lent-elan-240 | 776 | +0,106 % | +0,075 % | +0,093 % | +0,310 % | +0,130 % | x 8 | +0,345 % | +0,277 % | -0,1 | +0,063 % |
| lent-elan-60 | 550 | +0,158 % | +0,096 % | -0,018 % | -0,166 % | -0,077 % | durée de l'idée | +0,128 % | +0,186 % | +0,4 | +0,186 % |
| lent-retour-240 | 776 | -0,287 % | -0,281 % | -0,315 % | -0,583 % | -0,320 % | x 4 | -0,288 % | -0,341 % | -0,6 | -0,259 % |
| lent-retour-60 | 550 | -0,318 % | -0,297 % | -0,221 % | -0,074 % | -0,134 % | un jour | -0,052 % | -0,210 % | -0,5 | -0,367 % |
| meneurs | 61722 | -0,117 % | -0,115 % | -0,114 % | -0,124 % | -0,131 % | durée de l'idée | -0,117 % | -0,118 % | -15,4 | -0,118 % |
| rare-elan-15 | 1279 | +0,047 % | +0,122 % | +0,010 % | -0,089 % | -0,089 % | x 2 | +0,064 % | +0,172 % | +0,7 | +0,053 % |
| rare-retour-15 | 1279 | -0,211 % | -0,288 % | -0,223 % | -0,173 % | -0,130 % | un jour | -0,077 % | -0,175 % | -0,4 | -0,227 % |
| rattrapage | 61722 | -0,133 % | -0,143 % | -0,159 % | -0,179 % | -0,171 % | un jour | -0,064 % | -0,265 % | -2,6 | -0,142 % |
| retour-15 | 15635 | -0,090 % | -0,105 % | -0,121 % | -0,143 % | -0,146 % | durée de l'idée | -0,104 % | -0,077 % | -3,2 | -0,077 % |
| retour-5 | 28172 | -0,074 % | -0,069 % | -0,080 % | -0,096 % | -0,102 % | durée de l'idée | -0,069 % | -0,078 % | -7,0 | -0,078 % |
| retour-60 | 4604 | -0,145 % | -0,195 % | -0,195 % | -0,221 % | -0,186 % | durée de l'idée | -0,116 % | -0,172 % | -2,1 | -0,172 % |
| sillage-btc | 366 | -0,425 % | -0,317 % | -0,161 % | -0,078 % | -0,024 % | x 8 | -0,204 % | +0,134 % | -0,7 | -0,344 % |
| sillage-dax | 843 | -0,023 % | -0,026 % | -0,043 % | -0,038 % | -0,043 % | x 2 | -0,015 % | -0,037 % | -0,1 | -0,029 % |
| sillage-euro | 728 | -0,020 % | -0,019 % | -0,005 % | -0,022 % | -0,053 % | x 4 | -0,001 % | -0,011 % | -0,3 | -0,009 % |
| sillage-or | 630 | -0,243 % | -0,242 % | -0,211 % | -0,295 % | -0,363 % | durée de l'idée | -0,195 % | -0,304 % | -3,8 | -0,304 % |
| sillage-us500 | 8610 | -0,047 % | -0,056 % | -0,072 % | -0,088 % | -0,091 % | durée de l'idée | -0,035 % | -0,058 % | -1,8 | -0,058 % |
| us-15h35-achat | 6056 | -0,033 % | -0,040 % | -0,004 % | -0,056 % | -0,053 % | x 4 | +0,018 % | -0,026 % | -0,5 | -0,056 % |
| us-15h35-vente | 6056 | -0,066 % | -0,057 % | -0,094 % | -0,105 % | -0,092 % | x 2 | -0,049 % | -0,065 % | -1,4 | -0,048 % |

Toutes les idées sur la seconde moitié (149234 trades) : -0,115 % par trade avec la durée choisie sur la première, -0,094 % avec la durée de l'idée.
