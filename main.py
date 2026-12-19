from player import Player
from room import Combat, Shop, Rest
from item import Weapon
import argparse

parser = argparse.ArgumentParser(description="A fun? little game I made")
parser.add_argument(
        "-d",
        "--developer",
        action="store_true",
        help="Start with a very powerful weapon")
args = parser.parse_args()
p = Player()
if args.developer:
    dev_weapon = Weapon(100)
    p.add_item(dev_weapon)
    p.weapon = dev_weapon
area = Combat(difficulty=3, player=p)
# main loop checks taht player isn't dead
while not p.dead:
    # do area's definition of run until it is completed
    while not area.completed:
        area.run()
    # swap area types in main to avoid complexities from super.__init__()
    if area.completed:
        if area.next_room() == "Rest":
            area = Rest(difficulty=area.difficulty, player=p)
        elif area.next_room() == "Combat":
            area = Combat(difficulty=area.difficulty, player=p)
        elif area.next_room() == "Shop":
            area = Shop(difficulty=area.difficulty, player=p)
print("You Died")

