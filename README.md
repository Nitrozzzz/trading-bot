# Bot de trading

Bot autonome qui gère un petit capital sur deux comptes : des ETF chez Trading 212 et de la crypto chez Bitvavo. Il applique des règles fixes de suivi de tendance, une fois par semaine, sans levier ni produit dérivé. La perte maximale est le capital déposé.

## Ce que fait un passage

GitHub Actions lance le bot tous les jours. L'heure prévue est 14 h 05 UTC, mais GitHub le fait souvent partir des heures plus tard (voir `.github/workflows/bot.yml`).

1. Il récupère les cours de clôture (Yahoo Finance pour les ETF, Bitvavo pour la crypto) et refuse de trader sur des cours vieux de plus de 5 jours.
2. Il lit les deux comptes et calcule la valeur totale.
3. Coupe-circuit : si la valeur passe sous 60 % de la mise, il vend tout et s'arrête jusqu'à une relance manuelle.
4. Une fois par semaine, il calcule les poids cibles et passe les ordres nécessaires, ventes d'abord.
5. Il écrit le rapport dans `state/RAPPORT.md`, le journal des ordres dans `state/journal.csv` et la valeur du jour dans `state/equity.csv`.

## Les règles

Chaque poche suit une règle, réglée par `variant` dans `config.yaml`.

| Règle | Ce qu'elle fait |
| --- | --- |
| `hold` | Achète les actifs listés dans `hold` et les garde. |
| `trend_all` | Tient chaque actif en proportion du nombre d'horizons (1, 3, 6, 12 mois) où son prix a monté, avec une taille inverse à sa volatilité. |
| `top_n` | Ne tient que les N actifs au momentum le plus fort, à parts égales. |

Ce qui n'est pas investi reste en liquidités. Réglage actuel : `hold` sur le MSCI World pour les ETF, `trend_all` pour la crypto. Ce choix date du backtest d'avant le 26 décembre 2026, qui replaçait tous les gains. Avec le budget appliqué comme le fait le bot (`backtest/RESULTATS.md`), `trend_all` sur la crypto finit loin derrière acheter et garder (357,68 € contre 1 988,45 € pour 45 € de départ), avec une pire baisse de 22 % contre 83 %. Réglage laissé tel quel : à revoir avant tout argent réel.

## Les trois modes

| Mode | Trading 212 | Bitvavo | Argent réel |
| --- | --- | --- | --- |
| `paper` | portefeuille simulé | portefeuille simulé | non |
| `demo` | compte de démonstration | (non proposé) | non |
| `live` | compte réel | compte réel | oui |

Le mode se règle par compte dans `config.yaml`. Le mode `live` exige en plus la variable de dépôt `LIVE_TRADING` à `yes` : sans elle, aucun ordre réel ne part.

## Mise en route

1. Secrets du dépôt (Settings, Secrets and variables, Actions) : `T212_API_KEY`, `T212_API_SECRET`, `BITVAVO_API_KEY`, `BITVAVO_API_SECRET`. Clé Trading 212 avec le droit de lire l'historique des ordres (« history:orders »), sinon un ordre sorti de la liste reste noté « en attente ». Clé Bitvavo avec « Read-only » et « Trade digital assets », jamais « Withdraw digital assets ».
2. Lancer le workflow « Vérification » : il contrôle les cours, les instruments et l'accès aux comptes sans passer d'ordre.
3. Lancer le workflow « Backtest » et lire `backtest/RESULTATS.md`.
4. Passer `mode.t212` à `demo` pour la phase de démonstration.
5. Pour le réel : `mode` à `live` sur les deux comptes, `budget_eur` à `null` ou au plafond voulu, puis variable `LIVE_TRADING=yes`.

## Commandes

```
python -m pytest -q                 # tests
python -m bot.check                 # vérifications, aucun ordre
python -m bot.run --dry-run         # calcule les ordres sans les passer
python -m bot.run                   # passage normal
python -m bot.run --resume          # relance après un coupe-circuit
python -m bot.backtest --start 2017-01-01
```

## Arrêter le bot

Désactiver le workflow « Bot » dans l'onglet Actions suffit : plus aucun passage. Les positions ouvertes restent en place et se vendent à la main dans les deux applications.

## Limites connues

- L'API Trading 212 est en bêta et peut changer.
- Yahoo Finance est une source gratuite et non officielle. Si elle tombe, le bot ne passe aucun ordre ce jour-là et le passage est marqué en échec.
- Les ordres partent au marché : le prix d'exécution peut s'écarter du dernier cours connu.
- Chez Trading 212 l'ordre est en nombre de parts, calculé sur la clôture de la veille. Si le cours a monté depuis, ou si cette clôture est fausse, l'achat coûte plus que le budget et le passage finit quand même en vert (essai : 109 € pour 105 € après une ouverture en hausse de 6 %). Sur un compte partagé, la différence est prise sur le reste du compte. Rien ne borne ce coût aujourd'hui : à régler avant le réel.
- Le bot ne déclare rien aux impôts. Les deux comptes sont à l'étranger et se déclarent chaque année.
- Le coupe-circuit compare la valeur à la mise constatée au premier passage. Après un dépôt ou un retrait, mettre la nouvelle mise dans `risk.deposited_eur`, sinon un retrait ressemble à une perte.
- Le bot ne distingue pas ses lignes de celles achetées à la main. Avec un budget, il refuse de démarrer sur un compte où se trouve déjà un actif de ses poches (il le prendrait pour sien et pourrait le vendre) ; avec `budget_eur` à `null`, tout ce que le compte contient de ces actifs est à lui. Une fois le bot en route, ne pas acheter ni vendre à la main un de ces actifs sur ce compte.
- Une perte n'est jamais comblée par le reste du compte. Pour redonner de l'argent au bot, augmenter `budget_eur` de la somme ajoutée (sans effet sur un portefeuille simulé déjà ouvert).

## Trading rapide (en test)

Le dossier `fast/` sert à tester des règles d'achat-revente rapide : des bancs d'essai sur des cours réels, sans aucun ordre, et trois bots (`fast/engine.py`, `fast/news.py`, `fast/explore.py`) qui passent des ordres sur un compte de démonstration. Ces bots sont à l'arrêt depuis la fermeture du compte Capital.com, le 16 décembre 2026.

- `python -m fast.fetch` télécharge les cours (Yahoo Finance pour SPY et QQQ, Bitvavo pour BTC et ETH) dans `fast/data/`.
- `python -m fast.backtest` rejoue les règles avec spread et frais, et écrit `fast/RESULTATS.md`.
- Le workflow « Trading rapide » fait les deux sur GitHub.
