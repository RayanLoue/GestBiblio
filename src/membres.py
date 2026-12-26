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

def modifier_membre(id_membre, nom=None, contact=None):
    membres = lister_membres()
    for membre in membres:
        if membre["id"] == id_membre:
            if nom:
                membre["nom"] = nom
            if contact:
                membre["contact"] = contact
            stockage.sauvegarder("membres", membres)
            return True
    return False

def desinscrire_membre(id_membre):
    membres = lister_membres()
    restants = [m for m in membres if m["id"] != id_membre]
    stockage.sauvegarder("membres", restants)
    return len(restants) < len(membres)
