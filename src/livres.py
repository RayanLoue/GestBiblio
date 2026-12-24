"""Gestion des livres."""
import stockage


def ajouter_livre(titre, auteur, exemplaires):
    livres = stockage.charger("livres")
    livre = {
        "id": stockage.prochain_id(livres, "L"),
        "titre": titre,
        "auteur": auteur,
        "exemplaires": exemplaires,
    }
    livres.append(livre)
    stockage.sauvegarder("livres", livres)
    return livre

def lister_livres():
    return stockage.charger("livres")


def trouver_livre(id_livre):
    for livre in lister_livres():
        if livre["id"] == id_livre:
            return livre
    return None