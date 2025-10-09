import random


class Vehicle:
    def __init__(self):
        self.reg_number = ""
        self._create_reg_number()

    def _create_reg_number(self):
        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        digits = "0123456789"
        first_letter_amount = 3
        last_letter_amiunt = 1
        digits_amount = 2

        for _ in range(first_letter_amount):
            self.reg_number += random.choice(letters)
        for _ in range(digits_amount):
            self.reg_number += random.choice(digits)
        for _ in range(last_letter_amiunt):
            self.reg_number += random.choice(letters)

    def __hash__(self):
        prime1 = 17
        prime2 = 31

        hash_value = prime1 * prime2 + hash(self.reg_number)
        return hash_value
