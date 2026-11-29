from Display import *
from Controller import *
from Board import *



controller = Controller()
display = Display()
board = Board()

controller.setup(display, board)
display.setup(controller)

display.start()