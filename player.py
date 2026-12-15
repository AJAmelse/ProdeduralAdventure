from item import *
from math import ceil

class Player:
    def __init__(self):
        self.weapon = Weapon(5)
        self.armor = Armor(5)
        self.dead = False
        self.health = 100
        self.inventory = [self.weapon, self.armor]
        self.money = 0

    def add_item(self, item):
        self.inventory.append(item)

    def equip_weapon(self):
        weapons = [w for w in self.inventory if isinstance(w, Weapon)]
        print(weapons)
        i = -1
        while i < 0 or i > len(weapons) - 1:
            i = input("Index of weapon: ")
            if i < 0 or i > len(weapons) - 1:
                print("Invalid Index")
        self.weapon = weapons[i]

    def equip_armor(self):
        armor = [a for a in self.inventory if isinstance(a, Armor)]
        print(armor)
        i = -1
        while i < 0 or i > len(armor) - 1:
            i = input("Index of armor: ")
            if i < 0 or i > len(armor) - 1:
                print("Invalid Index")
        self.armor = armor[i]

    def damage(self, amount):
        damage = ceil(amount * (1-(1/(0.05*self.armor.armor+1))))
        if damage >= self.health:
            self.health = 0
            self.dead = True
        else:
            self.health -= damage
        return damage

    def heal(self):
        self.health = 100
