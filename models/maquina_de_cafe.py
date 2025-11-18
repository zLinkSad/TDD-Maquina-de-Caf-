from models.maquina_de_cafe import MaquinaDeCafe
from models.vaso import Vaso
from models.cafetera import Cafetera
from models.azucarero import Azucarero
import unittest

class MaquinaDeCafe:
    # Define los tipos de vaso disponibles
    CUP_TYPES = {
        'Pequeño': Vaso('Pequeño', 3),
        'Mediano': Vaso('Mediano', 5),
        'Grande': Vaso('Grande', 7)
    }

    def __init__(self, cups: int, coffee_oz: int, sugar_spoons: int):
        self.cups = cups
        self.cafetera = Cafetera(coffee_oz)
        self.azucarero = Azucarero(sugar_spoons)

    def make_coffee(self, size: str, sugar_spoons: int) -> str:
        # 1. Validar recursos
        if self.cups <= 0:
            return "Lo siento, no hay vasos disponibles."
        
        if size not in self.CUP_TYPES:
            return "Tamaño de vaso no válido."

        vaso = self.CUP_TYPES[size]
        if not self.cafetera.has_enough(vaso.coffee_oz):
            return "Lo siento, no hay café disponible."
        
        if not self.azucarero.has_enough(sugar_spoons):
            return "Lo siento, no hay suficiente azúcar."

        # 2. Dispensar recursos (sí todo está bien)
        self.cups -= 1
        self.cafetera.dispense(vaso.coffee_oz)
        self.azucarero.dispense(sugar_spoons)

        # 3. Devolver mensaje de éxito
        return f"Disfruta tu café {size.lower()} con {sugar_spoons} cucharada(s) de azúcar."