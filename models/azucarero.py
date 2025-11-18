

class Azucarero:
    def __init__(self, initial_amount: int):
        self.amount = initial_amount

    def has_enough(self, spoons: int) -> bool:
        return self.amount >= spoons

    def dispense(self, spoons: int) -> bool:
        if self.has_enough(spoons):
            self.amount -= spoons
            return True
        return False