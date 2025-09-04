FRUIT_SYMBOL = 'o'

class Fruit():
    def __init__(self, row, col):
        self.row = row
        self.col = col

    def draw_self(self, grid):
        grid.set_cell(self.row, self.col, 'o')

    def delete_self(self, grid):
        grid.set_cell(self.row, self.col, ' ')
