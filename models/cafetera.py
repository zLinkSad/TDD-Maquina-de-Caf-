

class Cafetera:
    def __init__(self, initial_amount: int):
        self.amount = initial_amount

    def has_enough(self, oz: int) -> bool:
        return self.amount >= oz

    def dispense(self, oz: int) -> bool:
        if self.has_enough(oz):
            self.amount -= oz
            return True
        return False