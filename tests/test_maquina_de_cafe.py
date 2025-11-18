import unittest
from models.maquina_de_cafe import MaquinaDeCafe
from models.cafetera import Cafetera
from models.azucarero import Azucarero

class TestMaquinaDeCafe(unittest.TestCase):
    def setUp(self):
        # Inicializamos la máquina con recursos conocidos
        self.maquina = MaquinaDeCafe(cups=10, coffee_oz=100, sugar_spoons=20)

    def test_make_coffee_success(self):
        """Debe hacer un café pequeño con 2 azúcares y actualizar todos los recursos."""
        result = self.maquina.make_coffee('Pequeño', 2)
        
        self.assertEqual(result, "Disfruta tu café pequeño con 2 cucharada(s) de azúcar.")
        self.assertEqual(self.maquina.cups, 9)
        self.assertEqual(self.maquina.cafetera.amount, 97) # 100 - 3
        self.assertEqual(self.maquina.azucarero.amount, 18) # 20 - 2

    def test_make_coffee_fails_no_cups(self):
        self.maquina.cups = 0
        result = self.maquina.make_coffee('Mediano', 0)
        self.assertEqual(result, "Lo siento, no hay vasos disponibles.")
        # Los otros recursos no deben cambiar
        self.assertEqual(self.maquina.cafetera.amount, 100)
        self.assertEqual(self.maquina.azucarero.amount, 20)

    def test_make_coffee_fails_no_coffee(self):
        self.maquina.cafetera.amount = 0
        result = self.maquina.make_coffee('Grande', 1)
        self.assertEqual(result, "Lo siento, no hay café disponible.")

    def test_make_coffee_fails_no_sugar(self):
        self.maquina.azucarero.amount = 0
        result = self.maquina.make_coffee('Pequeño', 1)
        self.assertEqual(result, "Lo siento, no hay suficiente azúcar.")