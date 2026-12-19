import random
from time import time
from monster import *
from player import Player
from item import Weapon
from item import Armor


class Room:
    """
    Inititalizes default values for room objects

    Parameters:
        difficulty (int): the difficulty value used to scale the room
        player (Player): the player character
    """

    def __init__(self, difficulty: int, player: Player):
        self.difficulty = difficulty
        self.description = ""
        self.player = player
        self.completed = False
        random.seed(time())

    def run(self):
        return

    def next_room(self):
        return "Combat"


class Combat(Room):
    """
    Initializes the combat room and fills it with monsters

    Parameters:
        difficulty (int): the difficulty value used to scale the room
        player (Player): the player character
    """

    def __init__(self, difficulty: int, player: Player):
        super().__init__(difficulty, player)
        self.monsters = []
        self.generate_monsters()

    """
    Helper class for generation that recursively generates monsters by allocating
    a portion of the rooms difficulty until the aloocation matches the rooms
    difficulty. Generated monsters are added to self.monsters

    Parameters:
        allocated=0 (int): the amount of difficulty that has been allocated so far
    """

    def generate_monsters(self, allocated=0):
        if allocated == self.difficulty:
            return
        else:
            a = random.randint(1, self.difficulty-allocated)
            self.monsters.append(random.choice([Skeleton(a), Zombie(a), Slime(a)]))
            allocated += a
            self.generate_monsters(allocated)

    """
    Runs the flow of a combat room. Displays the room, lists monsters, takes
    user input on which monster to attack, then deals damage to the monster and
    gives reward if monster is killed. Remaining monsters then deal damage and
    sets completed to true if all monsters are defeated.
    """

    def run(self):
        print("In Combat Room")
        print("monsters: " + str(self.monsters))
        i = input("Index of monster to attack: ")
        i = int(i)
        d = self.player.weapon.attack()
        self.monsters[i].damage(d)
        print("Dealt "+str(d)+" damage")
        if not self.monsters[i].alive:
            print("Killed "+str(self.monsters[i]))
            print("Gained "+str(self.monsters[i].reward)+" gold")
            self.player.money += self.monsters[i].reward
            self.monsters.pop(i)
        if len(self.monsters) == 0:
            print("You Won!")
            self.completed = True
            self.difficulty += 1
        if not self.completed:
            for m in self.monsters:
                md = m.attack()
                a = self.player.damage(md)
                print("Took " + str(a) + " damage from " + str(m))
        if self.player.dead:
            self.completed = True

    """
    Provides the type of room that follows combat rooms

    Returns:
        room_type (str): the name of the type of room
    """

    def next_room(self):
        return "Shop"


class Rest(Room):
    """
    Initializes the default state of a rest room
    """

    def __init__(self, difficulty: int, player: Player):
        super().__init__(difficulty, player)

    """
    allows players to equip items, then heals the player and completes the room
    once they are done equipping items
    """

    def run(self):
        print("In Rest Room")
        i = input("Equip items? (y/n): ")
        if i == 'y':
            i = input("weapon or armor? (w/a/q): ")
            if i == 'w':
                self.player.equip_weapon()
            elif i == 'a':
                self.player.equip_armor()
        else:
            print("You healed by resting")
            self.player.heal()
            self.completed = True

    """
    Provides the type of room that follows rest rooms

    Returns:
        room_type (str): the name of the type of room
    """

    def next_room(self):
        return "Combat"


class Shop(Room):
    """
    Initializes the initial state of the shop room and generates items

    Parameters:
        difficulty (int): the difficulty value to scale the room with
        player (Player): the player character
    """

    def __init__(self, difficulty: int, player: Player):
        super().__init__(difficulty, player)
        self.items = []
        self.gen_items()

    """
    Helper class for generation that recursively generates items by allocating
    a portion of the rooms difficulty until the aloocation matches the rooms
    difficulty. Generated items are added to self.items

    Parameters:
        allocated=0 (int): the amount of difficulty that has been allocated so far
    """

    def gen_items(self, allocated=0):
        if allocated == self.difficulty:
            return
        else:
            a = random.randint(1, self.difficulty-allocated)
            self.items.append(random.choice([Weapon(a), Armor(a)]))
            allocated += a
            self.gen_items(allocated)

    """
    Handles the workflow of a shop room. Allows players to choose to buy an
    item and completes the room when the player responds not to
    """

    def run(self):
        print("In Shop Room")
        i = input("Buy an item? (y/n): ")
        if i == 'y':
            for o in self.items:
                print(str(o) + ": " + str(o.price) + " gold", end=", ")
            print()
            i = input("Index of item you want to buy: ")
            if self.items[int(i)].price <= self.player.money:
                print("Bought " + str(self.items[int(i)]))
                self.player.money -= self.items[int(i)].price
                self.player.add_item(self.items.pop(int(i)))
            else:
                print("Not enough money")
        else:
            self.completed = True

    """
    Provides the type of room that follows shop rooms

    Returns:
        room_type (str): the name of the type of room
    """

    def next_room(self):
        return "Rest"



