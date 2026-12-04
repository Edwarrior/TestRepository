from Display import *
from Controller import *
from Board import *



controller = Controller()
display = Display()
board = Board()

controller.setup(display, board)
board.setup()
display.setup(controller)

display.start()