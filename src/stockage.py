"""Lecture et écriture des fichiers JSON."""
import json
import os

DOSSIER = "data"


def chemin(nom):
    return os.path.join(DOSSIER, nom + ".json")


def charger(nom):
    """Renvoie la liste enregistrée, ou une liste vide si le fichier n'existe pas."""
    if not os.path.exists(chemin(nom)):
        return []
    with open(chemin(nom), encoding="utf-8") as fichier:
        return json.load(fichier)

def sauvegarder(nom, liste):
    os.makedirs(DOSSIER, exist_ok=True)
    with open(chemin(nom), "w", encoding="utf-8") as fichier:
        json.dump(liste, fichier, ensure_ascii=False, indent=2)

def prochain_id(liste, prefixe):
    """Exemple : L001, L002, L003..."""
    numeros = [int(element["id"][len(prefixe):]) for element in liste]
    return f"{prefixe}{max(numeros, default=0) + 1:03d}"