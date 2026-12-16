"""Le catalogue des techniques de traders mesurées par fast/traders.py, une famille par module.

Chaque module expose TECHNIQUES, une liste de traders.Technique. Une règle ne lit jamais l'avenir : un niveau d'ordre
ne dépend que des bougies précédentes et de l'ouverture de la sienne, un signal « à la clôture » de sa bougie au plus.
tests/test_techniques.py le vérifie pour tout le catalogue.
"""

from . import calendrier, cassures, crypto, flux, nuit, repli, repli_plus, reseaux

FAMILIES = {"repli": "Acheter le repli d'un indice qui monte", "calendrier": "Effets de calendrier", "nuit": "La nuit",
            "cassures": "Cassures et fausses cassures", "reseaux": "Ce qui tourne sur YouTube et TikTok",
            "crypto": "Crypto", "repli_plus": "Replis : variantes et filtres", "flux": "Flux et annonces, marchés à petit écart"}
CATALOGUE = [*repli.TECHNIQUES, *calendrier.TECHNIQUES, *nuit.TECHNIQUES, *cassures.TECHNIQUES, *reseaux.TECHNIQUES,
             *crypto.TECHNIQUES, *repli_plus.TECHNIQUES, *flux.TECHNIQUES]
