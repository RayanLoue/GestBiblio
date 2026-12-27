"""Gestion des membres."""
import stockage


def inscrire_membre(nom, contact):
    if not nom.strip():
        print("Le nom est obligatoire.")
        return None
    membres = stockage.charger('membres')
    membre = {'id': stockage.prochain_id(membres, 'M'), 'nom': nom, 'contact': contact}
    membres.append(membre)
    stockage.sauvegarder('membres', membres)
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
    for e in stockage.charger('emprunts'):
        if e['membre_id'] == id_membre and e['date_retour'] is None:
            return False
    membres = lister_membres()
    restants = [m for m in membres if m["id"] != id_membre]
    stockage.sauvegarder("membres", restants)
    return len(restants) < len(membres)

def menu_membres():
    print("\n1. Inscrire  2. Modifier  3. Désinscrire  4. Lister")
    choix = input("Choix : ").strip()
    if choix == "1":
        membre = inscrire_membre(input("Nom : "), input("Contact : "))
        if membre:
            print("Inscrit :", membre["id"])
    elif choix == "2":
        identifiant = input("Id : ").strip().upper()
        nom = input("Nouveau nom (vide = inchangé) : ")
        contact = input("Nouveau contact (vide = inchangé) : ")
        print("Modifié." if modifier_membre(identifiant, nom, contact) else "Membre introuvable.")
    elif choix == "3":
        identifiant = input("Id : ").strip().upper()
        print("Désinscrit." if desinscrire_membre(identifiant) else "Désinscription impossible.")
    elif choix == "4":
        for m in lister_membres():
            print(f'{m["id"]} | {m["nom"]} | {m["contact"]}')
    else:
        print("Choix invalide.")
