import random

SNAKE_HEAD_SYMBOL = 'x'
SNAKE_BODY_SYMBOL = '@'

from settings import MAP_SIZE
class Snake():
    def __init__(self):
        # By convention the first cell in th ebody is the head.
        spawn_row = random.randint(1, MAP_SIZE)
        spawn_col = 1
        self.body = [(spawn_row, spawn_col)]

    def __repr__(self):
        return self.body

    def grow(self):
        # New appendix is stored at (0, 0) for now
        self.body.append((0,0))

    # By convention direction is (row+, col+)
    # direction cannot be (0,0)
    def move(self, direction):
        isFirst = True

        old_pos = self.body[0]

        for body_part in self.body:
            if not isFirst:
                tmp = body_part
                body_part = old_pos
                old_pos = tmp
            else:
                isFirst = False

                old_pos = body_part
                body_part += direction

    # Returns true if colliding with self or walls
    def check_collisions(self, grid):
        (r, c) = self.body[0]

        if grid[r][c] == '#' or \
            grid[r][c] == '@':
            return True

        return False

    def check_fruit_collisiion(self, grid):
        (r, c) = self.body[0]

        if grid[r][c] == 'o':
            return True

        return False

    # Grid is now the Grid class
    def draw_self(self, grid):
        isFirst = True

        for (r, c) in self.body:
            if not isFirst:
                grid.set_cell(r, c, SNAKE_BODY_SYMBOL)
            else:
                isFirst = False

                grid.set_cell(r, c, SNAKE_HEAD_SYMBOL)

