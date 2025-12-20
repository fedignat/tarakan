from PIL import Image
import numpy as np
from constants import *
import random


class Maze:

    def __init__(self, image_name):

        image = Image.open(image_name).convert('L')

        self.np_maze = WALL * (np.asarray(image) - 255)
        self.rows = self.np_maze.shape[0]
        self.columns = self.np_maze.shape[1]

        self.enter_row = np.where(self.np_maze[:, 0] == 0)[0][0]
        self.exit_row = np.where(self.np_maze[:, -1] == 0)[0][0]

        self.np_maze[self.exit_row, -1] = EXIT
        self.np_maze[self.enter_row, 0] = WALL

    def random_free_point(self, protected=False):

        protected_row, protected_column = (10, 10) if protected else (0, 0)
        row, column = 0, 0

        while self.np_maze[row, column] != 0:
            row = random.randint(protected_row, self.np_maze.shape[0] - 1)
            column = random.randint(protected_column, self.np_maze.shape[1] - 1)

        return row, column

    def path_to_point(self, point_from, pont_to, max_length=255):

        np_search_maze = 255 * (np.array(self.np_maze) // WALL)

        value = 1
        nodes = [point_from]
        np_search_maze[point_from] = value
        path_found = False

        while len(nodes) > 0 and not path_found:
            neighbor_nodes = []
            for node in nodes:
                for modifier in [-1, +1]:
                    row, column = node

                    self._add_passed_node(np_search_maze, neighbor_nodes, (row + modifier, column), value)
                    self._add_passed_node(np_search_maze, neighbor_nodes, (row, column + modifier), value)

                    if (row + modifier, column) == pont_to or (row, column + modifier) == pont_to:
                        path_found = True
                        break

                if path_found:
                    break

            value += 1

            if value == max_length: # path too long
                return []

            nodes = neighbor_nodes

        path_list = [pont_to]
        np_search_maze[point_from] = 0
        while pont_to != point_from:
            for modifier in [-1, +1]:
                row, column = pont_to
                if (np_search_maze[(row + modifier, column)] > 0 and np_search_maze[(row + modifier, column)] < np_search_maze[pont_to]) or (row + modifier, column) == point_from:
                    pont_to = (row + modifier, column)
                    path_list.append(pont_to)
                elif (np_search_maze[(row, column + modifier)] > 0 and np_search_maze[(row, column + modifier)] < np_search_maze[pont_to]) or (row, column + modifier) == point_from:
                    pont_to = (row, column + modifier)
                    path_list.append(pont_to)

        path_list.reverse()

        return path_list

    def _add_passed_node(self, np_search_maze, neighbor_nodes, node, value):
        row, column = node
        if row < 0 or column < 0 or row > self.rows or column > self.columns or np_search_maze[row, column] != 0:
            return

        np_search_maze[row, column] = value
        neighbor_nodes.append(node)

    def draw(self, screen, pygame):
        for column in range(0, self.columns):
            for row in range(0, self.rows):
                if self.np_maze[row, column] == WALL:
                    pygame.draw.rect(screen,
                                     WALL_COLOR,
                                     pygame.Rect(column * BOX_WIDTH + OFFSET,
                                                 row * BOX_WIDTH + OFFSET,
                                                 BOX_WIDTH,
                                                 BOX_WIDTH)
                                     )

        # exit
        pygame.draw.rect(screen,
                         EXIT_COLOR,
                         pygame.Rect((self.columns - 1) * BOX_WIDTH + OFFSET,
                                     self.exit_row * BOX_WIDTH + OFFSET,
                                     BOX_WIDTH, BOX_WIDTH)
                         )

    def get_current_state(self, tarakan, spiders, direction):

        np_state_maze = np.array(self.np_maze)
        np_state_maze[tarakan.row, tarakan.column] = TARAKAN
        np_state_maze[tarakan.tail_row, tarakan.tail_column] = TARAKAN

        if direction != (0, 0) and np_state_maze[tarakan.row + direction[0], tarakan.column + direction[1]] != TARAKAN:
            np_state_maze[tarakan.row + direction[0], tarakan.column + direction[1]] += TARAKAN

        for spider in spiders:
            if not spider.dead:
                np_state_maze[spider.row, spider.column] += SPIDER

        return int(np_state_maze.max())

    def is_line_between(self, point_from, point_to):

        from_row, from_column = point_from
        to_row, to_column = point_to

        if to_row == from_row and from_column != to_column:
            return self.np_maze[from_row, min(from_column, to_column):max(from_column, to_column)].max() == 0
        elif from_column == to_column and to_row != from_row:
            return self.np_maze[min(from_row, to_row):max(from_row, to_row), from_column].max() == 0

        return False
