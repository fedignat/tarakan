import random
import numpy as np
from PIL import Image

BOX_SIZE = 20
SIZE = 30
FLOOR_COLOR = (38, 81, 90)

floor_bricks = []

def another_brick_in_the_floor():

    brick_array = np.full((BOX_SIZE, BOX_SIZE, 3), FLOOR_COLOR, dtype=np.uint8)

    for row in range(0, BOX_SIZE):
        for column in range(0, BOX_SIZE):
            diff = random.randint(-30, 30)
            apply = random.randint(1, 5)

            if apply >= 2:
                brick_array[row][column][0] += diff
                brick_array[row][column][1] += diff
                brick_array[row][column][2] += diff

    return brick_array


for _ in range(0, 10):
    floor_bricks.append(another_brick_in_the_floor())

floor_array = np.zeros((SIZE * BOX_SIZE + SIZE + 1, SIZE * BOX_SIZE + SIZE + 1, 3), dtype=np.uint8)

for row in range(0, SIZE):
    for column in range(0, SIZE):
        row_offset = row * BOX_SIZE + row
        column_offset = column * BOX_SIZE + column

        floor_array[row_offset:row_offset+BOX_SIZE,column_offset:column_offset+BOX_SIZE] += floor_bricks[random.randint(0, len(floor_bricks) - 1)]


image = Image.fromarray(floor_array)
image.save("floor.png")