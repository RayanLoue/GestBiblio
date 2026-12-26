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

def modifier_livre(id_livre, titre=None, auteur=None, exemplaires=None):
    livres = lister_livres()
    for livre in livres:
        if livre["id"] == id_livre:
            if titre:
                livre["titre"] = titre
            if auteur:
                livre["auteur"] = auteur
            if exemplaires is not None:
                livre["exemplaires"] = exemplaires
            stockage.sauvegarder("livres", livres)
            return True
    return False


def supprimer_livre(id_livre):
    livres = lister_livres()
    restants = [livre for livre in livres if livre["id"] != id_livre]
    stockage.sauvegarder("livres", restants)
    return len(restants) < len(livres)

def rechercher_livres(texte):
    texte = texte.lower()
    return [livre for livre in lister_livres()
            if texte in livre["titre"].lower() or texte in livre["auteur"].lower()]
