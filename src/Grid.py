from settings import MAP_SIZE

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

    # def draw_self(self, screen, hider, seeker, crate):
    #     for row in range(1, GRID_SIZE - 1):
    #         for col in range(1, GRID_SIZE - 1):
    #             sprite_pos_x = col * (TILE_PADDING + TILE_SIZE + TILE_PADDING) + TILE_PADDING
    #             sprite_pos_y = row * (TILE_PADDING + TILE_SIZE + TILE_PADDING) + TILE_PADDING

    #             if self.grid[row][col] == 'H':
    #                 screen.blit(hider.image, (sprite_pos_x, sprite_pos_y))
    #             elif self.grid[row][col] == 'S':
    #                 screen.blit(seeker.image, (sprite_pos_x, sprite_pos_y))
    #             elif self.grid[row][col] == 'W':
    #                 screen.blit(crate, (sprite_pos_x, sprite_pos_y))
    #             else:
    #                 pygame.draw.rect(screen, DARK_GREEN, (col * (TILE_PADDING + TILE_SIZE + TILE_PADDING) + TILE_PADDING, row * (TILE_PADDING + TILE_SIZE + TILE_PADDING) + TILE_PADDING, TILE_SIZE, TILE_SIZE))

# Testing Grid class
snake_map = Grid()

print(snake_map)