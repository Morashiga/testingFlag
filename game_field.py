import random
from consts import *
class GameField:
    def __init__(self):
        self.grid = []
        for i in range(ROWS):
            row = []
            for j in range(COLS):
                row.append(0)
            self.grid.append(row)
        self.landmines = []
        self.bushes = []
        self.flag_row = ROWS - FLAGHEIGHT
        self.flag_col = COLS - FLAGWIDTH
        self.generate_bushes()
        self.generate_landmines()

    def get_grid(self):
        return self.grid
    def set_grid(self, grid):
        self.grid = grid

    def get_landmines(self):
        return self.landmines
    def set_landmines(self, landmines):
        self.landmines = landmines

    def get_bushes(self):
        return self.bushes
    def set_bushes(self, bushes):
        self.bushes = bushes

    # functions to be able to save and continue the game in the database

    def generate_bushes(self):
        flag_cells = self.get_flag_cells()
        for run in range(NUMBUSHES):
            while True:
                i = random.randint(0, ROWS - 2)
                j = random.randint(0, COLS - 2)
                if (i,j) not in flag_cells:
                    break
            self.bushes.append((i, j))

    def generate_landmines(self):
        count = 0
        while count < NUMLANDMINES:
            row = random.randint(0, ROWS - LANDMINEHEIGHT)
            col = random.randint(0, COLS - LANDMINEWIDTH)
            if not (row < 4 and col < 4) and not (row >= self.flag_row and col >= self.flag_col):
                has_mine = False
                for i in range(col, col + LANDMINEWIDTH):
                    if self.grid[row][i] == 1:
                        has_mine = True
                if has_mine == False:
                    for i in range(col, col + LANDMINEWIDTH):
                        self.grid[row][i] = 1
                    self.landmines.append((row, col))
                    count = count + 1

    def get_flag_cells(self):
        cells = []
        for i in range(self.flag_row, self.flag_row + FLAGHEIGHT):
            for j in range(self.flag_col, self.flag_col + FLAGWIDTH):
                cells.append((i, j))
        return cells

    def check_mine(self, feet_list):
        for row, col in feet_list:
            if row >= 0 and row < ROWS and col >= 0 and col < COLS:
                if self.grid[row][col] == 1:
                    return True
        return False

    def check_flag(self, body_list):
        flag_list = self.get_flag_cells()
        for cell in body_list:
            if cell in flag_list:
                return True
        return False