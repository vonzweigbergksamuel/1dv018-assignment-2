import random
import string


class Vehicle:
    def __init__(self, reg_number=None, rng=None, **attributes):
        self.reg_number = self._build_reg_number(reg_number, rng)
        self.attributes = attributes

    def _build_reg_number(self, reg_number, rng):
        if reg_number:
            return reg_number.upper()
        generator = rng or random
        letters = string.ascii_uppercase
        digits = string.digits
        parts = [
            (letters, 3),
            (digits, 2),
            (letters, 1),
        ]
        plate = []
        for pool, count in parts:
            for _ in range(count):
                plate.append(generator.choice(pool))
        return "".join(plate)

    def hash_code(self):
        prime1 = 17
        prime2 = 31
        hash_value = prime1 * prime2 + hash(self.reg_number)
        return hash_value

    def __hash__(self):
        return self.hash_code()

    def __eq__(self, other):
        if not isinstance(other, Vehicle):
            return NotImplemented
        return self.reg_number == other.reg_number

    def __repr__(self):
        return f"Vehicle({self.reg_number!r})"


def generate_vehicles(count, seed=None):
    rng = random.Random(seed)
    brands = ["Volvo", "Saab", "Tesla", "BMW", "Audi"]
    types = ["Sedan", "SUV", "Truck", "Van", "Coupe"]
    vehicles = []
    for _ in range(count):
        vehicle = Vehicle(
            rng=rng,
            brand=rng.choice(brands),
            category=rng.choice(types),
        )
        vehicles.append(vehicle)
    return vehicles
