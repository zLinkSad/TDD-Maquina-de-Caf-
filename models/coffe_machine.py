from models.maquina_de_cafe import MaquinaDeCafe
from models.vaso import Vaso
from models.cafetera import Cafetera
from models.azucarero import Azucarero
import unittest

class CoffeeMachine:
    def __init__(self, cups: int, coffee_oz: int, sugar_spoons: int):
        self.cups = cups
        self.cafetera = Cafetera(coffee_oz)
        self.azucarero = Azucarero(sugar_spoons)

    def test_select_medium_cup_size(self):
        """Debe ser posible seleccionar un vaso mediano y guardarlo."""
        machine = CoffeeMachine()
        machine.select_cup_size('Mediano')
        self.assertEqual(machine.selected_cup_size, 'Mediano')

    def test_select_invalid_cup_size_raises(self):
        """Seleccionar un tamaño inválido debe levantar una excepción."""
        machine = CoffeeMachine()
        with self.assertRaises(ValueError):
            machine.select_cup_size('Gigante')

    def test_set_sugar(self):
        """Debe ser posible establecer la cantidad de azúcar."""
        machine = CoffeeMachine()
        machine.set_sugar(3)
        self.assertEqual(machine.sugar_amount, 3)

    def test_set_negative_sugar_raises(self):
        """No se puede establecer cantidad de azúcar negativa."""
        machine = CoffeeMachine()
        with self.assertRaises(ValueError):
            machine.set_sugar(-1)

    def test_dispense_without_cup_selected(self):
        """Dispensar sin seleccionar vaso debe pedir selección primero."""
        machine = CoffeeMachine()
        result = machine.dispense()
        self.assertEqual(result, "Por favor, selecciona un tamaño de vaso primero.")

    def test_dispense_without_cups(self):
        """Dispensar sin vasos debe dar mensaje de falta de vasos."""
        machine = CoffeeMachine(cups=0)
        machine.select_cup_size('Pequeño')
        result = machine.dispense()
        self.assertIn("vasos", result)

    def test_dispense_without_enough_coffee(self):
        """Dispensar sin suficiente café debe dar mensaje de falta de café."""
        machine = CoffeeMachine(coffee_oz=0)
        machine.select_cup_size('Pequeño')
        result = machine.dispense()
        self.assertIn("café", result)

    def test_dispense_without_enough_sugar(self):
        """Dispensar sin suficiente azúcar debe dar mensaje de falta de azúcar."""
        machine = CoffeeMachine(sugar_spoons=1)
        machine.select_cup_size('Pequeño')
        machine.set_sugar(2)
        result = machine.dispense()
        self.assertIn("azúcar", result)

    def test_dispense_successful(self):
        """Dispensar correctamente reduce recursos y devuelve mensaje de éxito."""
        machine = CoffeeMachine(cups=5, coffee_oz=20, sugar_spoons=10)
        machine.select_cup_size('Mediano')
        machine.set_sugar(2)
        result = machine.dispense()
        self.assertIn("Disfruta tu café", result)
        self.assertEqual(machine.cups, 4)
        self.assertEqual(machine.coffee_oz, 15)
        self.assertEqual(machine.sugar_spoons, 8)

    def test_refill(self):
        """Recargar la máquina aumenta los recursos."""
        machine = CoffeeMachine(cups=1, coffee_oz=2, sugar_spoons=3)
        machine.refill(cups=2, coffee_oz=3, sugar_spoons=4)
        self.assertEqual(machine.cups, 3)
        self.assertEqual(machine.coffee_oz, 5)
        self.assertEqual(machine.sugar_spoons, 7)
