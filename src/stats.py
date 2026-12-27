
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
        (noms.get(identifiant, identifiant + ' (supprimé)'), total)
        for identifiant, total in compte.most_common(n)
    ]


def livres_plus_empruntes(n=5):
    return _classer("livre_id", "livres", "titre", n)

def membres_plus_actifs(n=5):
    return _classer("membre_id", "membres", "nom", n)
def taux_occupation():
    """Part des exemplaires actuellement empruntés, en pourcentage."""
    total = sum(
        livre["exemplaires"]
        for livre in stockage.charger("livres")
    )

    if total == 0:
        return 0

    sortis = sum(
        1 for e in stockage.charger("emprunts")
        if e["date_retour"] is None
    )

    return round(100 * sortis / total, 1)
def menu_stats():
    print("\nLivres les plus empruntés :")

    for titre, total in livres_plus_empruntes():
        print(f"  {titre} : {total}")

    print("Membres les plus actifs :")

    for nom, total in membres_plus_actifs():
        print(f"  {nom} : {total}")

    print("Taux d'occupation :", taux_occupation(), "%")