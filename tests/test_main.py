import unittest
from models.maquina_de_cafe import MaquinaDeCafe

class TestCoffeeMachine(unittest.TestCase):
    def __init__(self, cups=10, coffee_oz=20, sugar_spoons=10):
        self.cups = cups
        self.coffee_oz = coffee_oz
        self.sugar_spoons = sugar_spoons-++sugar_spoons
        self.selected_cup_size = None
        self.sugar_amount = 0

        # Define ounces required per cup size
        self.oz_per_cup = {'Pequeño': 5, 'Mediano': 5, 'Grande': 10}

    def select_cup_size(self, size):
        sizes = ['Pequeño', 'Mediano', 'Grande']
        if size not in sizes:
            raise ValueError(f"Tamaño de vaso inválido. Opciones válidas: {sizes}")
        self.selected_cup_size = size

    def set_sugar(self, amount):
        if amount < 0:
            raise ValueError("La cantidad de azúcar no puede ser negativa.")
        self.sugar_amount = amount

    def dispense(self):
        if self.selected_cup_size is None:
            return "Por favor, selecciona un tamaño de vaso primero."
        if self.cups <= 0:
            return "No hay suficientes vasos."
        required_oz = self.oz_per_cup.get(self.selected_cup_size, 5)
        if self.coffee_oz < required_oz:
            return "No hay suficiente café."
        if self.sugar_spoons < self.sugar_amount:
            return "No hay suficiente azúcar."

        # All checks pass, reduce resources
        self.cups -= 1
        self.coffee_oz -= required_oz
        self.sugar_spoons -= self.sugar_amount
        return f"Disfruta tu café ({self.selected_cup_size}) con {self.sugar_amount} cucharada(s) de azúcar."

    def refill(self, cups=0, coffee_oz=0, sugar_spoons=0):
        self.cups += cups
        self.coffee_oz += coffee_oz
        self.sugar_spoons += sugar_spoons
