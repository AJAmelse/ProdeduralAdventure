from item import Weapon, Armor
from math import ceil


class Player:

    """
    Sets the default values for player and generates a starting weapon and
    armor
    """

    def __init__(self):
        self.weapon = Weapon(5)
        self.armor = Armor(5)
        self.dead = False
        self.health = 100
        self.inventory = [self.weapon, self.armor]
        self.money = 0

    """
    Adds an item to the players inventory

    Parameters:
        item (item): the item object to add
    """

    def add_item(self, item):
        self.inventory.append(item)

    """
    Sorts the weapons from the players inventory and allows the player to
    select one to equip
    """

    def equip_weapon(self):
        weapons = [w for w in self.inventory if isinstance(w, Weapon)]
        print(weapons)
        i = -1
        while i < 0 or i > len(weapons) - 1:
            i = int(input("Index of weapon: "))
            if i < 0 or i > len(weapons) - 1:
                print("Invalid Index")
        self.weapon = weapons[i]

    """
    Sorts the armors from the players inventory and allows the player to
    select one to equip
    """

    def equip_armor(self):
        armor = [a for a in self.inventory if isinstance(a, Armor)]
        print(armor)
        i = -1
        while i < 0 or i > len(armor) - 1:
            i = int(input("Index of armor: "))
            if i < 0 or i > len(armor) - 1:
                print("Invalid Index")
        self.armor = armor[i]

    """
    Calculates the damage the player takes based on the amount given
    accounting for armor, the effects of armor scaling hyperbolicly

    Parameters:
        amount (int): the amount of damage the player is hit with

    Returns:
        damage(int): the amount of damage the player takes
    """

    def damage(self, amount):
        damage = ceil(amount * (1/(0.05*self.armor.armor+1)))
        if damage >= self.health:
            self.health = 0
            self.dead = True
        else:
            self.health -= damage
        return damage

    """
    Heals the player back to full
    """

    def heal(self):
        self.health = 100
