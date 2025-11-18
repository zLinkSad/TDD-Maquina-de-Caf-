import unittest
from models.cafetera import Cafetera

class TestCafetera(unittest.TestCase):
    def setUp(self):
        self.cafetera = Cafetera(100) # 100 onzas de café

    def test_has_enough_coffee_true(self):
        self.assertTrue(self.cafetera.has_enough(50))
        self.assertTrue(self.cafetera.has_enough(100))

    def test_has_enough_coffee_false(self):
        self.assertFalse(self.cafetera.has_enough(101))

    def test_dispense_coffee_success(self):
        result = self.cafetera.dispense(30)
        self.assertTrue(result)
        self.assertEqual(self.cafetera.amount, 70)

    def test_dispense_coffee_fails(self):
        initial_amount = self.cafetera.amount
        result = self.cafetera.dispense(150)
        self.assertFalse(result)
        self.assertEqual(self.cafetera.amount, initial_amount)