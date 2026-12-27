import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
import tempfile
import unittest
from datetime import date

import stockage
import emprunts
import livres
import membres


class Base(unittest.TestCase):

    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.ancien = stockage.DOSSIER
        stockage.DOSSIER = self.dossier.name

    def tearDown(self):
        stockage.DOSSIER = self.ancien
        self.dossier.cleanup()


class TestRetour(Base):

    def test_emprunter_puis_rendre(self):
        livre = livres.ajouter_livre("Titre", "Auteur", 1)
        membre = membres.inscrire_membre("Awa", "70000000")

        emprunt = emprunts.emprunter_livre(
            livre["id"],
            membre["id"]
        )

        self.assertEqual(
            emprunts.exemplaires_disponibles(livre["id"]),
            0
        )

        emprunts.rendre_livre(emprunt["id"])

        self.assertEqual(
            emprunts.exemplaires_disponibles(livre["id"]),
            1
        )
class TestRefus(Base):
    def test_retard(self):
        livre = livres.ajouter_livre("Titre", "Auteur", 1)
        membre = membres.inscrire_membre("Awa", "70000000")

        emprunts.emprunter_livre(
            livre["id"],
            membre["id"],
            date(2026, 1, 1)
        )

        self.assertEqual(
            len(emprunts.emprunts_en_retard(date(2026, 2, 1))),
            1
        )

        with self.assertRaises(ValueError):
            emprunts.emprunter_livre(
                livre["id"],
                membre["id"]
            )
    def test_limite_de_trois(self):
        livre = livres.ajouter_livre("Titre", "Auteur", 10)
        membre = membres.inscrire_membre("Awa", "70000000")

        for _ in range(3):
            emprunts.emprunter_livre(
                livre["id"],
                membre["id"]
            )

        with self.assertRaises(ValueError):
            emprunts.emprunter_livre(
                livre["id"],
                membre["id"]
            )