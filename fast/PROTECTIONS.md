# Protections pour l'argent réel

État au 11 décembre 2026 : codées, testées, aucune n'est active. Ben l'a demandé le 10 décembre : « Prépare les limites et protection mais ne les active pas pour l'instant, on ne les activera que quand on passera à de l'argent réel. » Depuis le relais de 13 h du 11 décembre elles tournent en observation (`fast/protections.yaml`, mode « observe ») : les bots passent exactement les mêmes ordres qu'avant, et chaque protection note ce qu'elle aurait refusé. Revenir à « off » coupe tout : rien n'est lu chez le courtier, rien n'est écrit.

Le code est dans `fast/guard.py`. Le bot complet (`fast/engine.py`) et l'explorateur (`fast/explore.py`) lui demandent son avis avant chaque nouvelle position.

## Ce que fait chaque protection

Une protection empêche d'ouvrir une position. Elle n'en ferme jamais une : une position ouverte garde son stop garanti et sa sortie normale.

| Protection | Ce qu'elle refuse | Seuil de départ |
|---|---|---|
| Perte du jour | Toute entrée quand le compte a perdu ce pourcentage depuis minuit (résultats encaissés, plus ce que perdent les positions ouvertes) | 2 % |
| Perte de la semaine | Toute entrée jusqu'au lundi | 5 % |
| Coupe-circuit | Toute entrée quand le compte est sous son plus haut de ce pourcentage. Il reste déclenché jusqu'à une relance à la main | 15 % |
| Levier | L'ordre qui porterait la somme des positions au-delà de ce multiple du compte | 2 |
| Taille par marché | L'ordre qui porterait un marché au-delà de ce pourcentage du compte | 100 % |
| Groupe de marchés liés | L'ordre qui porterait le pari commun d'un groupe (indices américains, dollar, métaux, pétrole, crypto...) au-delà de ce pourcentage du compte. Un ordre qui réduit le pari passe | 150 % |
| Annonces macro | Toute entrée autour d'une annonce américaine (inflation, emploi, Fed) | de 15 min avant à 30 min après |
| Écart achat-vente | L'entrée sur un marché dont l'écart dépasse ce multiple de son écart habituel (médiane des 30 dernières lectures) | 3 fois |
| Cours figé | L'entrée sur un cours qui n'a pas bougé depuis ce délai | 10 min |
| Écart d'exécution | Toute entrée ce jour-là après trois ordres servis à plus de ce pourcentage du prix décidé | 0,10 %, 3 ordres |
| Plafond d'ordres | Toute entrée au-delà de ce nombre d'ordres par bot et par jour | 100 |

Les seuils sont des valeurs de départ. Ils se règlent dans `fast/protections.yaml` et sont à fixer avec Ben au passage en argent réel. Un seuil vide coupe sa protection.

Avec ces seuils, le bot complet tel qu'il tourne en démo serait bloqué : il prend 2 000 € par position sur un compte de 1 000 €, soit deux fois le compte sur un seul marché. C'est voulu en démo. En réel, il faudra choisir entre baisser la taille et relever les seuils.

## Les trois modes

- `off` : protections coupées.
- `observe` : chaque protection est évaluée, aucun ordre n'est bloqué. Ce qu'elle aurait refusé est compté par jour dans `protections.json` (demandes, refus, détail par protection) et annoncé dans le journal du passage quand le motif change. Sert à vérifier les protections et à régler les seuils sur de vraies séances. C'est le mode de la démo depuis le 11 décembre.
- `on` : un ordre refusé ne part pas, et le journal du bot dit quelle protection l'a refusé.

Dans le doute, le mode « on » refuse : compte illisible, devise sans taux de change, calendrier des annonces périmé. Le mode « observe » ne bloque jamais rien, même en cas d'erreur.

Sur le serveur réel du courtier, un bot refuse de démarrer si le mode n'est pas « on ».

## D'où viennent les chiffres

- Le compte est lu chez le courtier, une fois par minute au plus : sa valeur (positions ouvertes comprises), ses positions, et les mouvements d'argent depuis minuit (trades fermés, frais de nuit, commissions). Dépôts et retraits ne comptent pas dans le résultat. C'est le compte entier qui est jugé, tous bots confondus.
- La perte de la semaine et le coupe-circuit s'appuient sur le résultat de chaque jour, gardé en pourcentage dans `protections.json` (dossier d'état du bot). La baisse sous le plus haut n'est donc suivie que depuis l'activation.
- Les annonces viennent du calendrier sourcé de `fast/ideas.py` (BLS et Fed, dates réelles de 2024 à décembre 2026).
- Relancer après un coupe-circuit : vider le champ `arret` de `protections.json`.

## Vérifier sans rien activer

Le workflow « Audit du compte démo », case « protections » cochée, montre ce que chaque protection dit du compte à l'instant, quel que soit le mode. Lecture seule, des pourcentages, aucun montant.

## Ce qui reste à faire avant l'argent réel

1. Lire ce que chaque protection aurait refusé pendant les séances en observation, puis fixer les seuils avec Ben.
2. Le dépôt est public. Avec les pourcentages de `protections.json` et les résultats en euros des journaux, la valeur du compte se déduit. Avant l'argent réel : dépôt privé, ou journaux gardés ailleurs. À décider avec Ben.
3. Le suivi des posts (`fast/news.py`) et le test de base (`fast/demo.py`, gelé jusqu'au 14 décembre) ne passent pas encore par les protections. À brancher avant.
4. Compléter le calendrier des annonces pour 2027. Sinon la protection refuse tout à partir de 45 jours après la dernière date connue.
5. Les bots de `fast/` ne parlent aujourd'hui qu'au serveur de démo : il n'existe pas d'interrupteur du réel à basculer par erreur. Le passage en réel demandera un changement de code, sur accord explicite de Ben.

## Limites connues

- La perte du jour compte en entier le résultat latent des positions ouvertes. Une position gardée plusieurs jours pèserait donc chaque jour de tout son résultat depuis l'ouverture. Les bots ferment tout chaque soir : le cas ne se présente pas aujourd'hui.
- Le cours figé se juge sur les lectures du bot : chaque minute pour l'explorateur, à chaque décision (30 minutes) pour le bot complet.
- La règle de zone de bruit de l'US Tech 100 gagne surtout les jours d'annonce (`fast/RESULTATS-idees.md`, section 4). La protection ne coupe que la fenêtre autour de l'annonce, pas la journée : inflation et emploi tombent à 14 h 30, avant l'ouverture de New York.
- Les tests couvrent chaque règle avec un faux compte. La lecture du vrai compte démo a été vérifiée le 11 décembre à 10 h sur les deux comptes (31 positions et 17 résultats lus sur celui de l'explorateur). Le mode « on » n'a jamais tourné.
