import random
from time import time
from math import ceil


class Monster:

    """
    Set the default values for monster objects

    Parameters:
        difficulty_allocation (int): the difficulty value to scale the monster
        off of
    """

    def __init__(self, difficulty_allocation):
        if not isinstance(difficulty_allocation, int):
            raise TypeError("Difficulty must be an integer value")
        random.seed(time())
        self.alive = True
        self.health = 1
        self.power = 1
        self.accuracy = 1.0
        self.description = ""
        self.reward = (5 + random.randint(1, 5)) * difficulty_allocation
        if difficulty_allocation < 1:
            raise ValueError("difficulty_allocation must be positive")
        try:
            self.difficulty = int(difficulty_allocation)
        except ValueError:
            raise TypeError("difficulty_allocation must be an integer")

    """
    Randomly generates a value from 0.01 to 1.00 and compares it to the
    monsters accuracy, dealing damage if the value is less than the monsters
    accuracy

    Returns:
        damage (int): the damage the monster deals
    """

    def attack(self):
        if (random.randint(1, 100) % 100)/100 < self.accuracy:
            return self.power
        return 0

    """
    Damages the monster the given amount and checks if the monster is still
    alive after taking damage. Raises a value error if damage is negative

    Parameters:
        amount (int): the damage to deal to the monster

    Returns:
        alive (bool): if the monster is still alive
    """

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

    """
    Set the default values for Skeleton objects

    Parameters:
        difficulty_allocation (int): the difficulty value to scale the monster
        off of
    """

    def __init__(self, difficulty_allocation):
        super().__init__(difficulty_allocation)
        self.health = 40 * ceil(1/3 * difficulty_allocation)
        self.power = 5 * ceil(1/3 * difficulty_allocation)
        self.accuracy = 0.8
        self.description = "Skeleton"


class Zombie(Monster):

    """
    Set the default values for Zombie objects

    Parameters:
        difficulty_allocation (int): the difficulty value to scale the monster
        off of
    """

    def __init__(self, difficulty_allocation):
        super().__init__(difficulty_allocation)
        self.health = 20 * ceil(1/2 * difficulty_allocation)
        self.power = 3 * ceil(1/3 * difficulty_allocation)
        self.accuracy = 0.9
        self.description = "Zombie"


class Slime(Monster):

    """
    Set the default values for Slime objects

    Parameters:
        difficulty_allocation (int): the difficulty value to scale the monster
        off of
    """

    def __init__(self, difficulty_allocation):
        super().__init__(difficulty_allocation)
        self.health = 10 * ceil(1/4 * difficulty_allocation)
        self.power = 8 * ceil(3/4 * difficulty_allocation)
        self.accuracy = 0.5
        self.description = "Slime"
