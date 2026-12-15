class Room:
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.description = ""

    def run(self):
        return

class Combat(Room):
    def __init__(self, difficulty):
        super.__init__(self, difficulty)

    def run(self):

