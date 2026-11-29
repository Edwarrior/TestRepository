from Board import *
from Config import *

class Controller():
    config = Config()
    display = None
    board = None

    def __init__(self):
        pass

    def setup(self, display, board):
        self.display = display
        self.board = board
        self.display.set_displayWidth(self.config.get_width())
        self.display.set_displayHeight(self.config.get_height())


    def get_horizontal_cell_count(self):
        return(self.config.get_cellsHorizontal())


    def get_vertical_cell_count(self):
        return(self.config.get_cellsVertical())


    def get_cell(self, x, y):
        return(self.board.get_cell(x, y))