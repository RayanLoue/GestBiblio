"""Gestion des membres."""
import stockage


def inscrire_membre(nom, contact):
    membres = stockage.charger("membres")
    membre = {"id": stockage.prochain_id(membres, "M"), "nom": nom, "contact": contact}
    membres.append(membre)
    stockage.sauvegarder("membres", membres)
    return membre
