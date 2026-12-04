from Board import *
from Config import *

class Controller():
    config = Config()
    display = None
    board = None
    stepping = False
    tickSpeed_ms = 0

    def __init__(self):
        pass

    
    def setup(self, display, board):
        self.display = display
        self.board = board
        self.display.set_displayWidth(self.config.get_width())
        self.display.set_displayHeight(self.config.get_height())
        self.stepping = self.config.get_stepping()
        self.tickSpeed_ms = self.config.get_tickSpeed_ms()
        self.board.set_horizontal_cell_count(self.get_horizontal_cell_count())
        self.board.set_vertical_cell_count(self.get_vertical_cell_count())

    def step(self):
        if (self.stepping == True):
            self.board.step()

    def milliseconds_to_seconds(self, milliseconds):
        return(milliseconds/1000)
        
    def get_horizontal_cell_count(self):
        return(self.config.get_cellsHorizontal())

    def get_vertical_cell_count(self):
        return(self.config.get_cellsVertical())

    def get_cell(self, x, y):
        return(self.board.get_cell(x, y))

    def get_tickSpeed_ms(self):
        return(self.tickSpeed_ms)