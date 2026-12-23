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
