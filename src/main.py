import time
import sys

import pygame

from maze import Maze
from bugs import Spider, Tarakan
from constants import *
from state import State
from engine import Engine

state = State()

maze = None
tarakan = None
spiders = []
start_time = 0


# Переход на новый уровень
def level_up(level):
    global maze
    global tarakan
    global spiders
    global start_time

    if not state.init_level(level):
        return False

    maze = Maze(state.maze_image)
    tarakan = Tarakan((maze.enter_row, 1))
    spiders = []

    for _ in range(0, state.spiders):
        spiders.append(Spider(maze.random_free_point(True)))

    start_time = time.time()

    return True

# Начало с первого уровня
level_up(1)
game_over = False

# Инициализация pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(CAPTION)
clock = pygame.time.Clock()
font = pygame.font.Font(None, 24)

while True:

    clock.tick(10)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if game_over:
        continue

    # Черный экран
    screen.fill(FLOOR_COLOR)

    # Направление движения
    direction = Engine.get_direction(pygame)

    # Передвижение пауков
    Engine.perform_spiders(maze, spiders, tarakan, direction)

    # Передвижение таракана
    Engine.perform_tarakan(maze, spiders, tarakan, direction)

    # Текущее состояние в лабиринте
    maze_state = maze.get_current_state(tarakan, spiders, direction)

    # Отрисовка объектов

    maze.draw(screen, pygame)

    for spider in spiders:
        spider.draw(screen, pygame)

    tarakan.draw(screen, pygame)

    # Боковая панель

    text_column = OFFSET + (maze.columns + 1) * BOX_WIDTH
    text_row = lambda row: OFFSET + row * BOX_WIDTH

    text = font.render(f"Уровень:  {state.level}", True, EXIT_COLOR)
    screen.blit(text, (text_column, text_row(0)))

    text = font.render(f"Жизни:     {state.lives}", True, HEAD_COLOR)
    screen.blit(text, (text_column, text_row(2)))

    text = font.render(f"Пауки:       {len(spiders)}", True, SPIDER_COLOR)
    screen.blit(text, (text_column, text_row(4)))

    time_to_end = int(state.seconds - (time.time() - start_time))
    text = font.render(f"Время:       {time_to_end // 3600:02d}:{(time_to_end % 3600) // 60:02d}:{time_to_end % 60:02d}", True, TIME_COLOR)
    screen.blit(text, (text_column, text_row(6)))

    # Проверка на состояния завершения уровня\игры

    if maze_state == REACH_EXIT:
        screen.fill(EXIT_COLOR)
        pygame.display.flip()
        time.sleep(1)
        game_over = not level_up(state.level + 1)
    elif maze_state == FAIL or time_to_end <= 0:
        if state.lives == 1:
            screen.fill(FLOOR_COLOR)
            game_over = True
        else:
            state.lives -= 1
            start_time = time.time()
            tarakan = Tarakan((maze.enter_row, 1))
            screen.fill(SPIDER_COLOR if maze_state == FAIL else TIME_COLOR)
            pygame.display.flip()
            time.sleep(1)

    # Обновление экрана
    pygame.display.flip()
