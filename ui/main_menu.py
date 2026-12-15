from direct.gui.DirectGui import (
    DirectButton,
    DirectFrame
)
import sys

class MainMenu:
    def create_main_menu(self):
        """create_main_menu créer le menu principal"""

        # création du ccadre d'interface
        DirectFrame(
            frameColor=(0.1, 0.1, 0.1, 1),
            frameSize=(-0.5, 0.5, -0.3, 0.3),   
            pos=(0, 0, 0)
        )
    
        # création du bouton Jouer
        DirectButton(
            text="JOUER",
            scale=0.08,
            pos=(-0.5, 0, 0),
            command=self.start_game
        )

    def start_game(self):
        """start_game démarre le jeu"""
        print("JOUER")

    def settings(self):
        """settings affiche les paramètres du jeu"""
        print("PARAMÈTRES")

    def exit_game(self):
        """exit_game ferme le jeu"""
        print("QUITTER")
        sys.exit()

    def credits(self):
        """credits affiche les crédits du jeu"""
        print("CRÉDITS")