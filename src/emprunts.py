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

def emprunter_livre(id_livre, id_membre, aujourdhui=None):
    aujourdhui = aujourdhui or date.today()
    if livres.trouver_livre(id_livre) is None:
        raise ValueError("Livre inconnu.")
    if membres.trouver_membre(id_membre) is None:
        raise ValueError("Membre inconnu.")
    if exemplaires_disponibles(id_livre) <= 0:
        raise ValueError("Aucun exemplaire disponible.")
    emprunts = stockage.charger("emprunts")
    en_cours = [e for e in emprunts
                if e["membre_id"] == id_membre and e["date_retour"] is None]
    if len(en_cours) >= MAXIMUM:
        raise ValueError("Ce membre a déjà 3 emprunts en cours.")
    emprunt = {
        "id": stockage.prochain_id(emprunts, "E"),
        "livre_id": id_livre,
        "membre_id": id_membre,
        "date_emprunt": aujourdhui.isoformat(),
        "date_retour_prevue": (aujourdhui + timedelta(days=DUREE_JOURS)).isoformat(),
        "date_retour": None,
    }
    emprunts.append(emprunt)
    stockage.sauvegarder("emprunts", emprunts)
    return emprunt
def rendre_livre(id_emprunt, aujourdhui=None):
    aujourdhui = aujourdhui or date.today()

    emprunts = stockage.charger("emprunts")

    for emprunt in emprunts:
        if emprunt["id"] == id_emprunt:

            if emprunt["date_retour"] is not None:
                raise ValueError("Ce livre a déjà été rendu.")

            emprunt["date_retour"] = aujourdhui.isoformat()

            stockage.sauvegarder("emprunts", emprunts)

            return emprunt

    raise ValueError("Emprunt introuvable.")
def emprunts_en_retard(aujourdhui=None):
    aujourdhui = aujourdhui or date.today()

    emprunts = stockage.charger("emprunts")

    retards = []

    for emprunt in emprunts:
        date_prevue = date.fromisoformat(emprunt["date_retour_prevue"])

        if emprunt["date_retour"] is None and date_prevue < aujourdhui:
            retards.append(emprunt)

    return retards

def rendre_livre(id_emprunt, aujourdhui=None):
    aujourdhui = aujourdhui or date.today()
    emprunts = stockage.charger("emprunts")
    for emprunt in emprunts:
        if emprunt["id"] == id_emprunt:
            if emprunt["date_retour"] is not None:
                raise ValueError("Ce livre est déjà rendu.")
            emprunt["date_retour"] = aujourdhui.isoformat()
            stockage.sauvegarder("emprunts", emprunts)
            return emprunt
    raise ValueError("Emprunt inconnu.")

def emprunts_en_cours():
    return [e for e in stockage.charger("emprunts") if e["date_retour"] is None]

def emprunts_en_retard(aujourdhui=None):
    aujourdhui = aujourdhui or date.today()
    return [e for e in emprunts_en_cours()
            if date.fromisoformat(e["date_retour_prevue"]) < aujourdhui]

def afficher(liste):
    if not liste:
        print("Aucun emprunt.")
    for e in liste:
        print(f'{e["id"]} | livre {e["livre_id"]} | membre {e["membre_id"]} | à rendre le {e["date_retour_prevue"]}')


def menu_emprunts():
    print("\n1. Emprunter  2. Rendre  3. En cours  4. En retard")
    choix = input("Choix : ").strip()
    try:
        if choix == "1":
            emprunt = emprunter_livre(input("Id du livre : ").strip().upper(),
                                      input("Id du membre : ").strip().upper())

            print("Emprunt", emprunt["id"], "à rendre le", emprunt["date_retour_prevue"])
        elif choix == "2":
            rendre_livre(input("Id de l'emprunt : ").strip().upper())

            print("Livre rendu.")
        elif choix == "3":
            afficher(emprunts_en_cours())
        elif choix == "4":
            afficher(emprunts_en_retard())
        else:
            print("Choix invalide.")
    except ValueError as erreur:
        print("Erreur :", erreur)





