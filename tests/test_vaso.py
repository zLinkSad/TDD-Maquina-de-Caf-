import unittest
from models.vaso import Vaso

class TestVaso(unittest.TestCase):
    def test_vaso_creation(self):
        """Un vaso debe crearse con un tamaño y una capacidad de café."""
        vaso_pequeno = Vaso('Pequeño', 3)
        self.assertEqual(vaso_pequeno.size, 'Pequeño')
        self.assertEqual(vaso_pequeno.coffee_oz, 3)