from item import *
class Player:
    def __init__(self):
        self.weapon = Weapon(5)
        self.armor = Armor(5)
        self.inventory = [self.weapon, self.armor]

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
