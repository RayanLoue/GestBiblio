"""Gestion des membres."""
import stockage


def inscrire_membre(nom, contact):
    membres = stockage.charger("membres")
    membre = {"id": stockage.prochain_id(membres, "M"), "nom": nom, "contact": contact}
    membres.append(membre)
    stockage.sauvegarder("membres", membres)
    return membre

def lister_membres():
    return stockage.charger("membres")


def trouver_membre(id_membre):
    for membre in lister_membres():
        if membre["id"] == id_membre:
            return membre
    return None

