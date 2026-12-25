"""Gestion des emprunts."""
from datetime import date, timedelta

import livres
import membres
import stockage

DUREE_JOURS = 14
MAXIMUM = 3


def exemplaires_disponibles(id_livre):
    livre = livres.trouver_livre(id_livre)
    if livre is None:
        return 0
    sortis = [e for e in stockage.charger("emprunts")
              if e["livre_id"] == id_livre and e["date_retour"] is None]
    return livre["exemplaires"] - len(sortis)