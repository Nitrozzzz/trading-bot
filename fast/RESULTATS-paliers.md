# La sortie par paliers plaquée sur nos trois règles

Demande de Ben du 13 décembre 2026, après la vidéo Kasper Trading : sécuriser des gains plutôt que viser le maximum. Ce fichier est écrit par `python -m fast.paliers`. Aucun ordre n'est passé, rien n'est changé dans les bots.

Les paliers : à +1 fois le risque le stop passe au prix d'entrée, à +2 fois les deux tiers sont vendus, le reste suit la règle jusqu'à sa sortie. L'entrée ne change pas. Cours à 30 minutes du dépôt, écart payé, périodes 2024-2025 puis 2026. Dans une même bougie la sortie à l'entrée passe avant la vente partielle, et le stop remonté ne joue qu'à la bougie suivante.

Le risque de la vidéo est la distance au stop. Nos règles n'ont qu'un stop garanti à 2,5 %, hors de portée d'une séance : les paliers sont donc aussi mesurés avec un risque de 20 %, 33 % et 50 % de l'amplitude habituelle de la séance (moyenne des 14 précédentes). 20 % est l'échelle de la vidéo. Échelles fixées avant tout résultat.

Lecture : « par an » additionne les gains par jour à taille fixe, sans levier. « Écart » : le t de la différence, jour par jour, avec la règle seule ; au-delà de 2 ou sous -2 elle ne s'explique plus bien par le hasard. Avec douze lignes de paliers, une sur vingt passe la barre par chance.

## DE40 : zone de bruit, gardée jusqu'à la fin de séance

| Sortie | Risque moyen | Trades | Gagnants | Par an 2024-2025 | t | Par an 2026 | t | Pire jour | Écart 2024-2025 | Écart 2026 | Sortis à l'entrée | Deux tiers vendus |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| la règle seule |  | 514 | 52 % | +10,8 % | +2,0 | +8,4 % | +0,9 | -3,19 % |  |  | 0 % | 0 % |
| paliers, risque = stop garanti de 2,5 % | 2,50 % | 514 | 52 % | +10,8 % | +2,0 | +8,4 % | +0,9 | -3,19 % | +0,0 | +0,0 | 0 % | 0 % |
| paliers, risque = 20 % de l'amplitude habituelle | 0,22 % | 514 | 41 % | +3,1 % | +0,8 | +2,2 % | +0,3 | -2,33 % | -2,5 | -1,1 | 39 % | 33 % |
| paliers, risque = 33 % de l'amplitude habituelle | 0,37 % | 514 | 45 % | +9,9 % | +2,2 | +2,0 % | +0,3 | -2,32 % | -0,4 | -1,6 | 19 % | 24 % |
| paliers, risque = 50 % de l'amplitude habituelle | 0,55 % | 514 | 49 % | +10,7 % | +2,1 | +6,8 % | +0,8 | -2,65 % | -0,0 | -0,6 | 8 % | 9 % |

## GOLD : sens de l'ouverture

| Sortie | Risque moyen | Trades | Gagnants | Par an 2024-2025 | t | Par an 2026 | t | Pire jour | Écart 2024-2025 | Écart 2026 | Sortis à l'entrée | Deux tiers vendus |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| la règle seule |  | 746 | 52 % | +14,5 % | +2,4 | +8,3 % | +0,5 | -2,96 % |  |  | 0 % | 0 % |
| paliers, risque = stop garanti de 2,5 % | 2,50 % | 746 | 52 % | +14,5 % | +2,4 | +9,2 % | +0,6 | -2,96 % | +0,0 | +1,0 | 0 % | 0 % |
| paliers, risque = 20 % de l'amplitude habituelle | 0,22 % | 746 | 41 % | +5,4 % | +1,3 | -2,3 % | -0,2 | -2,44 % | -2,5 | -1,0 | 40 % | 36 % |
| paliers, risque = 33 % de l'amplitude habituelle | 0,36 % | 746 | 43 % | +8,7 % | +1,7 | +1,7 % | +0,2 | -2,44 % | -2,0 | -0,7 | 21 % | 22 % |
| paliers, risque = 50 % de l'amplitude habituelle | 0,54 % | 746 | 49 % | +13,1 % | +2,3 | +7,5 % | +0,6 | -2,44 % | -0,7 | -0,1 | 7 % | 11 % |

## USDJPY : cassure de la première demi-heure

| Sortie | Risque moyen | Trades | Gagnants | Par an 2024-2025 | t | Par an 2026 | t | Pire jour | Écart 2024-2025 | Écart 2026 | Sortis à l'entrée | Deux tiers vendus |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| la règle seule |  | 745 | 44 % | +6,0 % | +1,5 | +3,9 % | +0,9 | -1,19 % |  |  | 0 % | 0 % |
| paliers, risque = stop garanti de 2,5 % | 2,50 % | 745 | 44 % | +6,0 % | +1,5 | +3,9 % | +0,9 | -1,19 % | +0,0 | +0,0 | 0 % | 0 % |
| paliers, risque = 20 % de l'amplitude habituelle | 0,11 % | 745 | 39 % | +3,9 % | +1,4 | +1,1 % | +0,4 | -1,19 % | -0,9 | -1,0 | 38 % | 34 % |
| paliers, risque = 33 % de l'amplitude habituelle | 0,19 % | 745 | 36 % | +2,7 % | +0,9 | +0,8 % | +0,3 | -1,19 % | -1,9 | -1,4 | 22 % | 18 % |
| paliers, risque = 50 % de l'amplitude habituelle | 0,29 % | 745 | 41 % | +4,9 % | +1,4 | +2,7 % | +0,8 | -1,19 % | -1,0 | -0,7 | 9 % | 9 % |
