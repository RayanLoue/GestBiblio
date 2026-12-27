import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
import tempfile
import unittest
from datetime import date

import stockage
import livres


class Base(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.ancien = stockage.DOSSIER
        stockage.DOSSIER = self.dossier.name

    def tearDown(self):
        stockage.DOSSIER = self.ancien
        self.dossier.cleanup()


class TestAjout(Base):
    def test_ajouter(self):
        livres.ajouter_livre("Sous l'orage", "Seydou Badian", 2)
        self.assertEqual(len(livres.lister_livres()), 1)

    def test_modifier(self):
        livre = livres.ajouter_livre("Titre", "Auteur", 1)
        livres.modifier_livre(livre["id"], titre="Nouveau")
        self.assertEqual(livres.trouver_livre(livre["id"])["titre"], "Nouveau")

class TestRecherche(Base):
    def test_rechercher(self):
        livres.ajouter_livre("L'Enfant noir", "Camara Laye", 1)
        self.assertEqual(len(livres.rechercher_livres("camara")), 1)

    def test_supprimer(self):
        livre = livres.ajouter_livre("Titre", "Auteur", 1)
        self.assertTrue(livres.supprimer_livre(livre["id"]))
        self.assertEqual(livres.lister_livres(), [])
