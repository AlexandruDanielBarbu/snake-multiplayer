import pygame
from settings import MAP_SIZE
from settings import GRID_CELL_SIZE, GRID_CELL_PADDING
from settings import WALL, SNAKE, FRUIT
from settings import OFFSET_X, OFFSET_Y

wall_list = [
    (0, 2), (1, 2), (2, 2),
    (1, 5), (2, 6),
    (0, 9),
    (7, 3), (7, 4), (7, 5),
    (9, 4)
]

# Actual snake map is bigger because of the borders
GRID_SIZE = MAP_SIZE + 2

class Grid():
    def __init__(self):
        # Initialise grid
        self.grid = [['#' if i == 0 or j == 0 or i == GRID_SIZE - 1 or j == GRID_SIZE - 1 else ' ' for i in range(0,GRID_SIZE)] for j in range(0, GRID_SIZE)]

        # Populate grid with walls
        for (row, col) in wall_list:
            self.grid[row + 1][col + 1] = '#'

    def __repr__(self):
        output = ''

        for row in self.grid:
            for char in row:
                output += char
            output += '\n'
        return output

    def set_cell(self, row, col, symbol):
        # If not overwriting a wall then ok
        if self.grid[row][col] != '#':
           self.grid[row][col] = symbol

    def draw_self(self, screen):
        for row in range(0, GRID_SIZE):
            for col in range(0, GRID_SIZE):
                sprite_pos_x = col * GRID_CELL_SIZE + GRID_CELL_PADDING + OFFSET_X
                sprite_pos_y = row * GRID_CELL_SIZE + GRID_CELL_PADDING + OFFSET_Y

                if self.grid[row][col] == '#':
                    pygame.draw.rect(screen, WALL, (sprite_pos_x, sprite_pos_y, GRID_CELL_SIZE - 2 * GRID_CELL_PADDING, GRID_CELL_SIZE - 2 * GRID_CELL_PADDING))
                elif self.grid[row][col] == 'x' or self.grid[row][col] == '@':
                    pygame.draw.rect(screen, SNAKE, (sprite_pos_x, sprite_pos_y, GRID_CELL_SIZE - 2 * GRID_CELL_PADDING, GRID_CELL_SIZE - 2 * GRID_CELL_PADDING))
                elif self.grid[row][col] == 'o':
                    pygame.draw.rect(screen, FRUIT, (sprite_pos_x, sprite_pos_y, GRID_CELL_SIZE - 2 * GRID_CELL_PADDING, GRID_CELL_SIZE - 2 * GRID_CELL_PADDING))

# Testing Grid class
# snake_map = Grid()
# print(snake_map)