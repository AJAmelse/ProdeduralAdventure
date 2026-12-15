import random
from time import time


class Item:
    def __init__(self, difficulty):
        if not isinstance(difficulty, int):
            raise TypeError("Difficulty must be an int")
        if difficulty <= 0:
            raise ValueError("Difficulty must be greater than 0")
        random.seed(time())
        self.damage = 0
        self.armor = 0
        self.durability = 1
        self.price = 0
        self.difficulty = difficulty
        self.broken = False
        self.description = ""

    def generate(self, difficulty):
        self.damage = 0
        self.armor = 0

    def __str__(self):
        return self.description

    def __repr__(self):
        return self.description


class Weapon(Item):
    def __init__(self, difficulty):
        super().__init__(difficulty)
        self.weaponTypes = ["Bow", "Dagger", "Sword", "Axe", "Mace", "Spear"]
        self.materials = ["Wood", "Iron", "Steel", "Mithril", "Adamantite", "Orichalcos"]
        self.generate()

    def generate(self):
        self.damage = 1 + abs(self.difficulty + random.randint(-5, 5))
        self.durability = int(10 + self.difficulty * random.randint(1, 4))
        self.description = self.materials[random.randint(0, 1000000000) % (len(self.materials)-1)] + " " + self.weaponTypes[random.randint(0, 1000000000)% (len(self.weaponTypes)-1)] + ": " + str(self.damage) + " damage"

    def attack(self):
        if not self.broken:
            self.durability -= 1
            if self.durability <= 0:
                self.broken = True
            return self.damage
        print("Weapon is broken!")
        return 0


class Armor(Item):
    def __init__(self, difficulty):
        super().__init__(difficulty)
        self.materials = ["Leather", "Iron", "Steel", "Mithril", "Adamantite", "Orichalcos"]
        self.generate()

    def generate(self):
        self.armor = int(1 + abs(self.difficulty + random.randint(-5, 5)))
        self.description = self.materials[random.randint(0, 1000000000) % (len(self.materials)-1)] + " armor" + ": " + str(self.armor) + " defence"
