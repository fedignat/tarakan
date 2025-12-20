
levels_dict = {
    1: {"spiders": 3, "maze_image": "./maze/maze1.png", "seconds": 150},
    2: {"spiders": 4, "maze_image": "./maze/maze2.png", "seconds": 140},
    3: {"spiders": 5, "maze_image": "./maze/maze3.png", "seconds": 130},
    4: {"spiders": 6, "maze_image": "./maze/maze4.png", "seconds": 120},
    5: {"spiders": 7, "maze_image": "./maze/maze5.png", "seconds": 120},
    6: {"spiders": 8, "maze_image": "./maze/maze6.png", "seconds": 120},
    7: {"spiders": 9, "maze_image": "./maze/maze7.png", "seconds": 110},
    8: {"spiders": 10, "maze_image": "./maze/maze8.png", "seconds": 110},
    9: {"spiders": 11, "maze_image": "./maze/maze9.png", "seconds": 100},
    10: {"spiders": 12, "maze_image": "./maze/maze10.png", "seconds": 90},
}

class State:

    def __init__(self):
        self.lives = 3
        self.level = 0
        self.spiders = 0
        self.maze_image = ''
        self.init_level(1)
        self.seconds = 60

    def init_level(self, level):

        if level not in levels_dict:
            return False

        self.level = level
        self.spiders = levels_dict[level]["spiders"]
        self.maze_image = levels_dict[level]["maze_image"]
        self.seconds = levels_dict[level]["seconds"]

        return True
