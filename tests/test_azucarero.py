import unittest
from models.azucarero import Azucarero

class TestAzucarero(unittest.TestCase):
    def setUp(self):
        self.azucarero = Azucarero(20) # 20 cucharadas

    def test_has_enough_sugar_true(self):
        """Debe devolver True si hay suficiente azúcar."""
        self.assertTrue(self.azucarero.has_enough(10))
        self.assertTrue(self.azucarero.has_enough(20))

    def test_has_enough_sugar_false(self):
        """Debe devolver False si no hay suficiente azúcar."""
        self.assertFalse(self.azucarero.has_enough(21))

    def test_dispense_sugar_success(self):
        """Debe restar la cantidad dispensada y devolver True."""
        result = self.azucarero.dispense(5)
        self.assertTrue(result)
        self.assertEqual(self.azucarero.amount, 15)

    def test_dispense_sugar_fails(self):
        """No debe dispensar si no hay suficiente y devolver False."""
        initial_amount = self.azucarero.amount
        result = self.azucarero.dispense(25)
        self.assertFalse(result)
        self.assertEqual(self.azucarero.amount, initial_amount) # No debe cambiar