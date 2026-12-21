"""Le catalogue des techniques de traders mesurées par fast/traders.py, une famille par module.

Chaque module expose TECHNIQUES, une liste de traders.Technique. Une règle ne lit jamais l'avenir : un niveau d'ordre
ne dépend que des bougies précédentes et de l'ouverture de la sienne, un signal « à la clôture » de sa bougie au plus.
tests/test_techniques.py le vérifie pour tout le catalogue.
"""

from . import calendrier, cassures, crypto, flux, nuit, repli, repli_plus, reseaux

CATALOGUE = [*repli.TECHNIQUES, *calendrier.TECHNIQUES, *nuit.TECHNIQUES, *cassures.TECHNIQUES, *reseaux.TECHNIQUES,
             *crypto.TECHNIQUES, *repli_plus.TECHNIQUES, *flux.TECHNIQUES]
