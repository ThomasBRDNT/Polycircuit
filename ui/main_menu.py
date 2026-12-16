from direct.gui.DirectGui import (
    DirectButton,
    DirectFrame
)
import sys

from game_loader import GameLoader

class MainMenu():
    def __init__(self, game):
        self.game = game

    def create_main_menu(self):
        """create_main_menu créer le menu principal, les boutons et l'interface"""

        # création du cadre d'interface
        self.frame =DirectFrame(
            frameColor=(0.1, 0.1, 0.1, 1),
            frameSize=(-1, 1, -1, 1),   
            pos=(0, 0, 0)
        )
    
        # création du bouton Jouer
        self.jouer = DirectButton(
            text="JOUER",
            scale=0.08,
            pos=(-0.5, 0, 0.2),
            command=self.start_game
        )
        # création du bouton Paramètres
        self.parametres = DirectButton(
            text="PARAMÈTRES",
            scale=0.08,
            pos=(-0.5, 0, 0),
            command=self.settings
        )
        # création du bouton Quitter
        self.quitter = DirectButton(
            text="QUITTER",
            scale=0.08,
            pos=(-0.5, 0, -0.2),
            command=self.exit_game
        )
        # création du bouton Crédits
        self.credits = DirectButton(
            text="CRÉDITS",
            scale=0.08,
            pos=(-0.5, 0, -0.4),
            command=self.credits
        )

    def start_game(self):
        """
        start_game démarre le jeu
        cache l'interface principale
        charge la classe GameLoader
        """
        print("JOUER") #rediriger vers la page de selection de maps
        self.frame.hide()
        self.jouer.hide()
        self.parametres.hide()
        self.quitter.hide()
        self.credits.hide()

        GameLoader(self.game)
        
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