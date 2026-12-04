# Code incomplete, just testing for the moment
from tkinter import *
from Controller import *
from Cell import *

class Display():
    setup = False
    controller = None
    displayWidth = 0
    displayHeight = 0
    cellWidth = 0
    cellHeight = 0
    canvas = None
        
    def __init__(self):
        pass

    def setup(self, controller):
        self.controller = controller

        self.setup = True

    def start(self):
        root = Tk()
        root.title("The Game of Life")

        self.canvas = Canvas(root, width=self.displayWidth, height=self.displayHeight)
        self.canvas.pack()

        self.set_cell_height()
        self.set_cell_width()
        self.shrink_cell_to_square()
        
        self.draw_loop(root)

        root.mainloop()


    def set_cell_height(self):
        self.cellHeight = self.displayHeight // self.get_vertical_cell_count()

    def set_cell_width(self):
        self.cellWidth = self.displayWidth // self.get_horizontal_cell_count()

    def shrink_cell_to_square(self):
        if (self.cellHeight < self.cellWidth):
            self.cellWidth = self.cellHeight
        if (self.cellHeight > self.cellWidth):
            self.cellHeight = self.cellWidth

    def draw_loop(self, root):
        self.controller.step()
        self.draw_cells()
        root.after(self.controller.get_tickSpeed_ms(), self.draw_loop, root)

    def draw_cells(self):
        for i in range(self.get_vertical_cell_count()):
            for j in range(self.get_horizontal_cell_count()):
                self.draw_cell(cellHorizontal=j, cellVertical=i)

    def draw_cell(self, cellHorizontal, cellVertical):
        width = self.cellWidth
        height = self.cellHeight
        cell = self.controller.get_cell(x=cellHorizontal, y=cellVertical)
        colour = self.cell_to_colour(cell)

        self.canvas.create_rectangle(width*cellHorizontal,height*cellVertical,width*(cellHorizontal+1),height*(cellVertical+1), fill=colour)

    def cell_to_colour(self, cell):
        colour = "Error"
        if(cell == Cell.DEAD):
            colour = "grey"
        if(cell == Cell.ALIVE):
            colour = "yellow"
        return(colour)


    def set_displayWidth(self, displayWidth):
        self.displayWidth = displayWidth
        
    def set_displayHeight(self, displayHeight):
        self.displayHeight = displayHeight

    def get_horizontal_cell_count(self):
        return(self.controller.get_horizontal_cell_count())

    def get_vertical_cell_count(self):
        return(self.controller.get_vertical_cell_count())

        