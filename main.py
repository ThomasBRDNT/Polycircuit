import sys
from direct.showbase.ShowBase import ShowBase, messenger
from direct.gui.DirectGui import (
    DirectButton,
    DirectFrame,
    DirectLabel
)
from panda3d.core import TextNode
from game_loader import GameLoader
from ui.main_menu import MainMenu

class Game(ShowBase):

    def __init__(self):
        """__init__ initialise la classe Game, chargement des différentes classes pour l'initialisation des evenements"""
        super().__init__()
        
        
        self.accept("escape", self.on_escape)
        self.main_menu = MainMenu()
        self.game_loader = GameLoader()

        # création du menu principal
        self.load_main_menu()

    def load_main_menu(self):
        """envoi de l'evenement de chargement du menu principal"""
        messenger.send("create_main_menu", [self.render2d])

    def on_escape(self):
        """Lorsque on appuie sur echappe en cours de partie, on retourne au menu principal"""
        
        messenger.send("show_main_menu")


if __name__ == "__main__":
    game = Game()
    game.run()