import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import stockage
import emprunts
import livres
import membres
import stats


class Base(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.ancien = stockage.DOSSIER
        stockage.DOSSIER = self.dossier.name

    def tearDown(self):
        stockage.DOSSIER = self.ancien
        self.dossier.cleanup()


class TestClassements(Base):
    def test_classements(self):
        livre = livres.ajouter_livre("Titre", "Auteur", 2)
        membre = membres.inscrire_membre("Awa", "70000000")
        emprunts.emprunter_livre(livre["id"], membre["id"])
        self.assertEqual(stats.livres_plus_empruntes(), [("Titre", 1)])
        self.assertEqual(stats.membres_plus_actifs(), [("Awa", 1)])


class TestTaux(Base):
    def test_sans_donnees(self):
        self.assertEqual(stats.taux_occupation(), 0)
        self.assertEqual(stats.livres_plus_empruntes(), [])

    def test_moitie(self):
        livre = livres.ajouter_livre("Titre", "Auteur", 2)
        membre = membres.inscrire_membre("Awa", "70000000")
        emprunts.emprunter_livre(livre["id"], membre["id"])
        self.assertEqual(stats.taux_occupation(), 50.0)