
"""Statistiques de la bibliothèque."""

from collections import Counter
import stockage


def _classer(cle, fichier, champ, n):
    compte = Counter(
        e[cle] for e in stockage.charger("emprunts")
    )

    noms = {
        element["id"]: element[champ]
        for element in stockage.charger(fichier)
    }

    return [
        (noms.get(identifiant, identifiant), total)
        for identifiant, total in compte.most_common(n)
    ]


def livres_plus_empruntes(n=5):
    return _classer("livre_id", "livres", "titre", n)
