import sys
from direct.showbase.ShowBase import ShowBase
from direct.gui.DirectGui import (
    DirectButton,
    DirectFrame,
    DirectLabel
)
from panda3d.core import TextNode
from ui.main_menu import MainMenu

class Game(ShowBase):

    def __init__(self):
        """__init__ initialise la classe Game"""
        super().__init__()
        
        # création du menu principal
        self.main_menu = MainMenu(self)
        self.main_menu.create_main_menu()



if __name__ == "__main__":
    game = Game()
    game.run()