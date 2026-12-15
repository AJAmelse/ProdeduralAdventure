from player import Player
import room
import monster
import item

p = Player()
area = room.Combat(difficulty=3, player=p)
while not p.dead:
    while not area.completed:
        area.run()
    if area.next_room() == "Rest":
        area = room.Rest(area.difficulty, p)
    if area.next_room() == "Combat":
        area = room.Combat(area.difficulty, p)
    if area.next_room == "Shop":
        area = room.Shop(area.difficulty, p)
print("You Died")

