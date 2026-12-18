import random
from time import time
from monster import *
from player import Player
from item import Weapon
from item import Armor


class Room:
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
    def __init__(self, difficulty: int, player: Player):
        super().__init__(difficulty, player)
        self.monsters = []
        self.generate_monsters()

    def generate_monsters(self, allocated=0):
        if allocated == self.difficulty:
            return
        else:
            a = random.randint(1, self.difficulty-allocated)
            self.monsters.append(random.choice([Skeleton(a), Zombie(a), Slime(a)]))
            allocated += a
            self.generate_monsters(allocated)

    def run(self):
        print("In Combat Room")
        print("monsters" + str(self.monsters))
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
                md = m.attack
                self.player.damage(md)
                print("Took " + str(md) + " damage from " + str(m))

    def next_room(self):
        return "Shop"


class Rest(Room):
    def __init__(self, difficulty: int, player: Player):
        super().__init__(difficulty, player)

    def run(self):
        print("In Rest Room")
        i = input("Equip items? (y/n): ")
        if i == 'y':
            i = input("weapon or armor? (w/a/q)")
            if i == 'w':
                self.player.equip_weapon()
            elif i == 'a':
                self.player.equip_armor()


class Shop(Room):
    def __init__(self, difficulty: int, player: Player):
        super().__init__(self, difficulty, player)
        self.items = []
        self.gen_items(self)

    def gen_items(self, allocated=0):
        if allocated == self.difficulty:
            return
        else:
            a = random.randint(1, self.difficulty-allocated)
            self.items.append(random.choice([Weapon(a), Armor(a)]))
            allocated += a
            self.generate_monsters(allocated)
