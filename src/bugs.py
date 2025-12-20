from constants import *


class Bug:
    def __init__(self, point):
        self.row = point[0]
        self.column = point[1]
        self.weight = 0
        self.speed_reduce = SPEED


class Spider(Bug):

    def __init__(self, point):
        super().__init__(point)
        self.weight = SPIDER
        self.path = []
        self.follow_mode = False
        self.speed_reduce = 2.6
        self.wait_to_move = SPEED
        self.dead = False

    def move(self, tarakan_point):
        if len(self.path) != 0:
            self.row = self.path[0][0]
            self.column = self.path[0][1]
            self.path.remove(self.path[0])
            self.wait_to_move = SPEED

    def follow(self, is_follow):
        self.follow_mode = is_follow
        self.speed_reduce = SPEED if is_follow else 2.6

    def draw(self, screen, pygame):

        pygame.draw.rect(screen,
                         SPIDER_COLOR,
                         pygame.Rect(self.column * BOX_WIDTH + OFFSET,
                                     self.row * BOX_WIDTH + OFFSET,
                                     BOX_WIDTH,
                                     BOX_WIDTH)
                         )

        if self.follow_mode:
            for point in self.path:
                row, column = point
                pygame.draw.rect(screen,
                                 FOLLOW_COLOR,
                                 pygame.Rect(column * BOX_WIDTH + OFFSET,
                                             row * BOX_WIDTH + OFFSET,
                                             BOX_WIDTH,
                                             BOX_WIDTH)
                                 )


class Tarakan(Bug):

    def __init__(self, point):
        super().__init__(point)
        self.weight = TARAKAN
        self.tail_row = 0
        self.tail_column = 0
        self.move((0, +1))

    def move(self, direction):

        if direction == (0, 0):
            return

        self.row += direction[0]
        self.column += direction[1]
        self.tail_row = self.row - direction[0]
        self.tail_column = self.column - direction[1]

    def draw(self, screen, pygame):

        pygame.draw.rect(screen,
                         HEAD_COLOR,
                         pygame.Rect(self.column * BOX_WIDTH + OFFSET,
                                     self.row * BOX_WIDTH + OFFSET,
                                     BOX_WIDTH,
                                     BOX_WIDTH)
                         )

        pygame.draw.rect(screen,
                         TAIL_COLOR,
                         pygame.Rect(self.tail_column * BOX_WIDTH + OFFSET,
                                     self.tail_row * BOX_WIDTH + OFFSET,
                                     BOX_WIDTH,
                                     BOX_WIDTH)
                         )
