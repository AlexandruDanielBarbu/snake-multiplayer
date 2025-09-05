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

    def grow(self, last_coord):
        # Append snake body part to last known coordinates
        self.body.append(last_coord)

    # By convention direction is (row+, col+)
    # direction cannot be (0,0)
    def move(self, direction, grid):
        # Calculate the new head position
        (r, c) = self.body[0]
        new_head_pos = (r + direction[0], c + direction[1])

        # Clear last snake body part in the map
        (l_r, l_c) = self.body[-1]
        grid[l_r][l_c] = ' '

        # Rebuild the snake's body with the new head and the rest of the body (excluding the old tail)
        self.body = [new_head_pos] + self.body[:-1]

        # Return the deleted snake end to use in future grows
        return (l_r, l_c)

    # Returns true if colliding with self or walls
    def check_collisions(self, grid):
        r, c = self.body[0]

        # Check wall collision
        if grid[r][c] == '#':
            return True

        # Check self collision using coordinates
        head = self.body[0]
        for i in range(1, len(self.body)):
            if self.body[i] == head:
                return True
        return False

    # Check fruit collision using coordinates
    def check_fruit_collisiion(self, fruit_coordinates):
        if self.body[0] == fruit_coordinates:
            return True

        return False

    # Grid is now the Grid class
    def draw_self(self, grid):
        isFirst = True

        for r, c in self.body:
            if not isFirst:
                grid.set_cell(r, c, SNAKE_BODY_SYMBOL)
            else:
                isFirst = False

                grid.set_cell(r, c, SNAKE_HEAD_SYMBOL)

