from models.maquina_de_cafe import MaquinaDeCafe
from models.vaso import Vaso
from models.cafetera import Cafetera
from models.azucarero import Azucarero
import unittest

class CoffeeMachine:
        def __init__(self):
            self.selected_cup_size = None

        def select_cup_size(self, size):
            self.selected_cup_size = size
        def get_selected_cup_size(self):
            return self.selected_cup_size