from direct.gui.DirectGui import (
    DirectButton,
    DirectFrame
)
import sys

class MainMenu:
    def create_main_menu(self):
        """create_main_menu créer le menu principal"""

        # création du cadre d'interface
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
        # création du bouton Paramètres
        DirectButton(
            text="PARAMÈTRES",
            scale=0.08,
            pos=(-0.5, 0, 0),
            command=self.settings
        )
        # création du bouton Quitter
        DirectButton(
            text="QUITTER",
            scale=0.08,
            pos=(-0.5, 0, 0),
            command=self.exit_game
        )
        # création du bouton Crédits
        DirectButton(
            text="CRÉDITS",
            scale=0.08,
            pos=(-0.5, 0, 0),
            command=self.credits
        )

    def start_game(self):
        """start_game démarre le jeu"""
        print("JOUER") #rediriger vers la page de selection de maps

    def settings(self):
        """settings affiche les paramètres du jeu"""
        print("PARAMÈTRES") #rediriger vers la page de paramètres

    def exit_game(self):
        """exit_game ferme le jeu"""
        print("QUITTER") #fermer le jeu
        sys.exit()

    def credits(self):
        """credits affiche les crédits du jeu"""
        print("CRÉDITS") #rediriger vers la page de crédits