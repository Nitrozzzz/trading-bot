# Résultats du backtest

Cours du 2017-01-01 au 2026-12-06. Mise de 150 €, dont 105 € en etf et 45 € en crypto. Frais inclus, ordre minimum du bot appliqué, dividendes réinvestis.

Un backtest décrit le passé avec des règles choisies aujourd'hui. Il ne prédit pas la suite.

## Sur 12 mois

108 périodes de 12 mois, une par mois de départ entre 01/2017 et 12/2025. Résultats en pourcentage de la mise.

| Profil | Résultat médian | Pire résultat | 1 fois sur 10 sous | 1 fois sur 10 au-dessus de | Périodes perdantes | Creux le plus bas en cours de route |
| --- | --- | --- | --- | --- | --- | --- |
| Mixte : ETF gardé, crypto en tendance | +14,3 % | -19,1 % | -5,9 % | +105,8 % | 19 % | -28,5 % |
| Actif : les tendances les plus fortes partout | +13,3 % | -21,7 % | -10,5 % | +99,8 % | 25 % | -22,5 % |
| Prudent : tout pondéré par la tendance | +10,5 % | -18,3 % | -7,9 % | +95,8 % | 24 % | -18,7 % |
| Passif : MSCI World et Bitcoin gardés | +19,4 % | -27,9 % | -12,9 % | +101,2 % | 22 % | -31,7 % |

## Sur toute la période, poche par poche

| Poche | Règle | Valeur finale | Rendement annuel | Pire baisse depuis un sommet | Ordres | Frais |
| --- | --- | --- | --- | --- | --- | --- |
| etf | acheter et garder | 315,69 € | +11,7 % | -33,2 % | 1 | 0,10 € |
| etf | tendance, tous les actifs | 143,05 € | +3,2 % | -10,8 % | 516 | 4,58 € |
| etf | tendance, les plus forts | 220,75 € | +7,8 % | -16,5 % | 286 | 12,19 € |
| crypto | acheter et garder | 1988,45 € | +46,5 % | -82,7 % | 1 | 0,13 € |
| crypto | tendance, tous les actifs | 2589,59 € | +50,4 % | -56,8 % | 518 | 179,59 € |
| crypto | tendance, les plus forts | 3293,97 € | +54,1 % | -65,1 % | 274 | 165,47 € |

## Année par année, sans remise à zéro

Rendement de chaque année civile pour une mise placée au départ et laissée en place.

| Année | Mixte : ETF gardé, crypto en tendance | Actif : les tendances les plus fortes partout | Prudent : tout pondéré par la tendance | Passif : MSCI World et Bitcoin gardés |
| --- | --- | --- | --- | --- |
| 2017 | +127,1 % | +97,5 % | +123,7 % | +340,1 % |
| 2018 | -31,4 % | -23,2 % | -31,4 % | -60,9 % |
| 2019 | +24,1 % | +7,3 % | +15,2 % | +69,3 % |
| 2020 | +95,7 % | +82,9 % | +102,3 % | +185,5 % |
| 2021 | +241,6 % | +598,6 % | +248,3 % | +66,8 % |
| 2022 | -27,7 % | -44,0 % | -27,8 % | -57,6 % |
| 2023 | +62,1 % | +74,1 % | +62,2 % | +123,7 % |
| 2024 | +73,5 % | +70,3 % | +74,6 % | +124,5 % |
| 2025 | -14,8 % | -29,0 % | -15,7 % | -15,9 % |
| 2026 | -13,4 % | -4,4 % | -15,2 % | -39,5 % |

## Coupe-circuit

Le bot vend tout et s'arrête si la valeur passe sous 60 % de la mise. Sur les 108 périodes de 12 mois :

- Mixte : ETF gardé, crypto en tendance : jamais déclenché, point le plus bas à -28,5 % de la mise.
- Actif : les tendances les plus fortes partout : jamais déclenché, point le plus bas à -22,5 % de la mise.
- Prudent : tout pondéré par la tendance : jamais déclenché, point le plus bas à -18,7 % de la mise.
- Passif : MSCI World et Bitcoin gardés : jamais déclenché, point le plus bas à -31,7 % de la mise.

## Limites de ce test

- La période est très favorable : les marchés d'actions et le Bitcoin ont fortement monté. Rien ne dit que la suite ressemblera à ça.
- Les 108 périodes de 12 mois se chevauchent. Elles reposent sur une dizaine d'années de cours, trop peu pour départager deux profils aux résultats proches.
- Les cryptos de la liste ont été choisies aujourd'hui, en sachant qu'elles ont survécu et monté. Avec BTC et ETH seulement, la poche crypto en tendance fait +43,8 % par an au lieu de +50,4 %.
- Les ordres sont supposés exécutés au cours de clôture. En réel, le prix obtenu s'en écarte.
- Les impôts ne sont pas comptés.

## Historique disponible par actif

| Actif | Premier cours | Dernier cours |
| --- | --- | --- |
| WORLD | 2009-09-25 | 2026-12-04 |
| SP500 | 2010-05-19 | 2026-12-04 |
| EUROPE | 2008-01-02 | 2026-12-04 |
| EM | 2014-06-11 | 2026-12-04 |
| GOLD | 2009-11-13 | 2026-12-04 |
| BONDS | 2009-04-17 | 2026-12-04 |
| BTC | 2014-09-17 | 2026-12-06 |
| ETH | 2017-11-11 | 2026-12-06 |
| SOL | 2020-04-10 | 2026-12-06 |
