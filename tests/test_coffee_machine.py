import unittest
from models.maquina_de_cafe import MaquinaDeCafe # <-- Esta línea marcará error

class TestCoffeeMachine(unittest.TestCase):

    def test_select_small_cup_size(self):
        """Debe ser posible seleccionar un vaso pequeño y guardarlo."""
        machine = MaquinaDeCafe() # <-- Esta clase no existe
        machine.select_cup_size('Pequeño') # <-- Este método no existe
        self.assertEqual(machine.selected_cup_size, 'Pequeño')

if __name__ == '__main__':
    unittest.main()