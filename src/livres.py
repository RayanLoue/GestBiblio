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
    for e in stockage.charger("emprunts"):
        if e["livre_id"] == id_livre and e["date_retour"] is None:
            return False

    livres = lister_livres()

    restants = [
        livre for livre in livres
        if livre["id"] != id_livre
    ]

    stockage.sauvegarder("livres", restants)

    return len(restants) < len(livres)


def rechercher_livres(texte):
    texte = texte.lower()

    return [
        livre for livre in lister_livres()
        if texte in livre["titre"].lower()
        or texte in livre["auteur"].lower()
    ]


def afficher(liste):
    if not liste:
        print("Aucun livre.")

    for livre in liste:
        print(
            f'{livre["id"]} | {livre["titre"]} | '
            f'{livre["auteur"]} | {livre["exemplaires"]} ex.'
        )


def menu_livres():
    print("\n1. Ajouter  2. Modifier  3. Supprimer  4. Lister  5. Rechercher")

    choix = input("Choix : ").strip()

    if choix == "1":
        titre = input("Titre : ").strip()
        auteur = input("Auteur : ").strip()
        nombre = input("Exemplaires : ").strip()

        if not titre or not auteur or not nombre.isdigit() or int(nombre) <= 0:
            print("Titre obligatoire et nombre positif.")
        else:
            livre = ajouter_livre(titre, auteur, int(nombre))
            print("Ajouté :", livre["id"])

    elif choix == "2":
        identifiant = input("Id : ").strip().upper()

        titre = input("Nouveau titre (vide = inchangé) : ")
        auteur = input("Nouvel auteur (vide = inchangé) : ")

        print(
            "Modifié."
            if modifier_livre(identifiant, titre, auteur)
            else "Livre introuvable."
        )

    elif choix == "3":
        identifiant = input("Id : ").strip().upper()

        print(
            "Supprimé."
            if supprimer_livre(identifiant)
            else "Suppression impossible."
        )

    elif choix == "4":
        afficher(lister_livres())

    elif choix == "5":
        afficher(rechercher_livres(input("Titre ou auteur : ")))

    else:
        print("Choix invalide.")