from constants import *


class Engine:

    @staticmethod
    def get_direction(pygame):
        keys = pygame.key.get_pressed()

        direction = (0, 0)
        if keys[pygame.K_DOWN]:
            direction = (+1, 0)
        elif keys[pygame.K_UP]:
            direction = (-1, 0)
        elif keys[pygame.K_LEFT]:
            direction = (0, -1)
        elif keys[pygame.K_RIGHT]:
            direction = (0, +1)

        return direction

    @staticmethod
    def perform_spiders(maze, spiders, tarakan, direction):

        dead_spiders = []
        for spider in spiders:

            if spider.wait_to_move > 0:
                spider.wait_to_move -= spider.speed_reduce
                continue

            if len(spider.path) == 0:
                spider.path = maze.path_to_point((spider.row, spider.column), maze.random_free_point())
                spider.follow(False)

            if not spider.follow_mode and maze.is_line_between((spider.row, spider.column),
                                                               (tarakan.row, tarakan.column)):
                spider.path = maze.path_to_point((spider.row, spider.column), (tarakan.row, tarakan.column), 20)
                spider.follow(True)

            spider.move((tarakan.row, tarakan.column))

            maze_state = maze.get_current_state(tarakan, spiders, direction)
            if maze_state == SPIDER_EAT_SPIDER:
                for _spider in spiders:
                    if (_spider.row, _spider.column) == (spider.row, _spider.column) and _spider != spider and not spider in dead_spiders:
                        spider.dead = True
                        dead_spiders.append(spider)

        for spider in dead_spiders:
            spiders.remove(spider)

    @staticmethod
    def perform_tarakan(maze, spiders, tarakan, direction):
        maze_state = maze.get_current_state(tarakan, spiders, direction)
        if maze_state == EXIT and direction != (0, 0):
            tarakan.move(direction)
