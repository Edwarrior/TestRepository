from configparser import *


class Config():
    stepping = False
    tickSpeed_ms = 0
    cellsVertical = 0
    cellsHorizontal = 0
    ui = False
    height = 0
    width = 0

    def __init__(self):
        parser = ConfigParser()
        parser.read('config.ini')

        self.stepping = parser['DEFAULT'].getboolean('stepping')
        print(self.stepping)

        self.tickSpeed_ms = int(parser['DEFAULT']['tickspeedms'])
        self.cellsVertical = int(parser['DEFAULT']['cellsvertical'])
        self.cellsHorizontal = int(parser['DEFAULT']['cellshorizontal'])

        if ('ui' in parser):
            self.ui = True
            self.height = int(parser['ui']['height'])
            self.width = int(parser['ui']['width'])

    def get_stepping(self):
        return self.stepping
    
    def get_tickSpeed_ms(self):
        return self.tickSpeed_ms
    
    def get_cellsVertical(self):
        return self.cellsVertical
    
    def get_cellsHorizontal(self):
        return self.cellsHorizontal

    def get_ui(self):
        return self.ui

    def get_height(self):
        return self.height
    
    def get_width(self):
        return self.width

    