from Cell import *

class Board():
    horizontal_cell_count = 0
    vertical_cell_count = 0
    cells = 0
    steps = 0

    def __init__(self):
        pass

    def setup(self):
        self.cells = [[0 for x in range(self.horizontal_cell_count)] for y in range(self.vertical_cell_count)] 
        for i in range(self.horizontal_cell_count):
            for j in range(self.vertical_cell_count):
                self.cells[i][j] = Cell.DEAD


    def get_cells(self):
        return(self.cells)   # should return the current 2D array of cells

    def get_cell(self, x, y):
        return(self.cells[x][y])  # This needs changing to return the cell at the specified location in the array.


    def step(self):
        self.steps += 1
        # step() is called continuously by the controller. The logic for the game of life could go here.
        

        if (self.steps % 2 == 0):   # this is just test code to show the example of how to set alive and dead cells. Remove this code when you want to add the actual logic
            self.cells[2][3] = Cell.ALIVE
        else:
            self.cells[2][3] = Cell.DEAD


        return()

    def set_horizontal_cell_count(self, horizontal_cell_count):
        self.horizontal_cell_count = horizontal_cell_count

    def set_vertical_cell_count(self, vertical_cell_count):
        self.vertical_cell_count = vertical_cell_count