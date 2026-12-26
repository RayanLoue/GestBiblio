import tempfile
import unittest
from datetime import date

import stockage
import membres


class Base(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.ancien = stockage.DOSSIER
        stockage.DOSSIER = self.dossier.name

    def tearDown(self):
        stockage.DOSSIER = self.ancien
        self.dossier.cleanup()


class TestInscription(Base):
    def test_inscrire(self):
        membre = membres.inscrire_membre("Awa", "70000000")
        self.assertEqual(membres.trouver_membre(membre["id"])["nom"], "Awa")
