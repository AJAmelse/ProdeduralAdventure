import random
from time import time
from math import ceil


class Monster:
    def __init__(self, difficulty_allocation):
        random.seed(time())
        self.alive = True
        self.health = 1
        self.attack = 1
        self.accuracy = 1.0
        self.description = ""
        self.reward = 5 * difficulty_allocation
        if difficulty_allocation < 1:
            raise ValueError("difficulty_allocation must be positive")
        try:
            self.difficulty = int(difficulty_allocation)
        except ValueError:
            raise TypeError("difficulty_allocation must be an integer")

    def attack(self):
        if (random.randint(0, 99) % 100)/100 > self.accuracy:
            return self.damage
        return 0

    def reward(self):
        return self.difficulty * random.randint(1, 5)

    def damage(self, amount):
        if amount < 0:
            raise ValueError("cannot deal negative damage")
        if amount > self.health:
            self.health = 0
        else:
            self.health -= amount
        if self.health == 0:
            self.alive = False
        return self.alive

    def __str__(self):
        return self.description

    def __repr__(self):
        return self.description


class Skeleton(Monster):
    def __init__(self, difficulty_allocation):
        super().__init__(difficulty_allocation)
        self.health = 40 * ceil(1/3 * difficulty_allocation)
        self.attack = 5 * ceil(1/3 * difficulty_allocation)
        self.accuracy = 0.8
        self.description = "Skeleton"

class Zombie(Monster):
    def __init__(self, difficulty_allocation):
        super().__init__(difficulty_allocation)
        self.health = 30 * ceil(1/2 * difficulty_allocation)
        self.attack = 3 * ceil(1/2 * difficulty_allocation)
        self.accuracy = 0.9
        self.description = "Zombie"

class Slime(Monster):
    def __init__(self, difficulty_allocation):
        super().__init__(difficulty_allocation)
        self.health = 10 * ceil(1/4 * difficulty_allocation)
        self.attack = 8 * ceil(3/4 * difficulty_allocation)
        self.accuracy = 0.5
        self.description = "Slime"



