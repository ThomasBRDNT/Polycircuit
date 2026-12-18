from direct.gui.DirectGui import (
    DirectButton,
    DirectFrame,
    DirectLabel
)
from panda3d.core import TransparencyAttrib

import sys

from direct.showbase.DirectObject import DirectObject
from direct.showbase.ShowBase import messenger

from game_loader import GameLoader

BG_IMG = "assets/ui/fondMainMenu.jpeg"
LOGO_IMG = "assets/ui/logoPoly.png"
BTN_MAIN_IMG = "assets/ui/mainButtonJouer.png"
BTN_SECONDARY_IMG = "assets/ui/secondaryButton.png"

class MainMenu(DirectObject):
    def __init__(self):
        self.accept("create_main_menu", self.create_main_menu)
        self.accept("show_main_menu", self.show_main_menu)

        self.etat_partie = 0

        # création du bouton Jouer
        self.jouer = DirectButton(
            text="JOUER",
            scale=0.08,
            pos=(-0.5, 0, 0.2),
            command=self.start_game,
            image=BTN_MAIN_IMG,
            image_scale=(6.8, 1, 3.8),
            frameSize=(-4.4, 4.4, -0.9, 0.9),
        )

        # création du bouton Reprendre
        self.reprendre = DirectButton(
            text="REPRENDRE",
            scale=0.08,
            pos=(-0.5, 0, 0.2),
            command=self.start_game,
            image=BTN_MAIN_IMG,
            image_scale=(6.8, 1, 3.8),
            frameSize=(-4.4, 4.4, -0.9, 0.9),
        )

        # création du bouton Paramètres
        self.parametres = DirectButton(
            text="PARAMÈTRES",
            scale=0.08,
            pos=(-0.5, 0, 0),
            command=self.settings,
            image=BTN_SECONDARY_IMG,
            image_scale=(6.8, 1, 3.8),
            frameSize=(-4.4, 4.4, -0.9, 0.9),
        )

        # création du bouton Crédits
        self.credits_button = DirectButton(
            text="CRÉDITS",
            scale=0.08,
            pos=(-0.5, 0, -0.2),
            command=self.credits,
            image=BTN_SECONDARY_IMG,
            image_scale=(6.8, 1, 3.8),
            frameSize=(-4.4, 4.4, -0.9, 0.9),
        )

        # création du bouton Quitter
        self.quitter = DirectButton(
            text="QUITTER",
            scale=0.08,
            pos=(-0.5, 0, -0.4),
            command=self.exit_game,
            image=BTN_SECONDARY_IMG,
            image_scale=(6.8, 1, 3.8),
            frameSize=(-4.4, 4.4, -0.9, 0.9),
        )

        for btn in (self.jouer, self.reprendre, self.parametres, self.credits_button, self.quitter):
            btn["frameColor"] = (0, 0, 0, 0)
            btn["relief"] = None
            btn.setTransparency(TransparencyAttrib.MAlpha)
            btn.hide()

    def create_main_menu(self, render2d):
        """create_main_menu créer le menu principal, les boutons et l'interface"""

        # création du cadre d'interface
        self.frame =DirectFrame(
            parent=render2d,
            image=BG_IMG,
            image_scale=(1, 1, 1),
            frameColor=(0,0,0,0),
            frameSize=(-1, 1, -1, 1),
            pos=(0, 0, 0)
        )

        
        self.title = DirectLabel(
            parent=self.frame,
            image=LOGO_IMG,
            image_scale=(0.95, 1, 0.53),  
            frameColor=(0, 0, 0, 0),
            pos=(0, 0, 0.65),
        )
        self.title.setTransparency(TransparencyAttrib.MAlpha)

        self.jouer.show()
        self.parametres.show()
        self.credits_button.show()
        self.quitter.show()
        print("main_menu chargé")
    

    def start_game(self):
        """
        start_game démarre le jeu
        cache l'interface principale
        charge la classe GameLoader
        """
        print("JOUER") #rediriger vers la page de selection de maps
        self.hide_main_menu()
        self.etat_partie = 2 #Etat de la partie à 2 = en cours ( 1 =pause et 0 = Pas en partie)
        messenger.send("load_game")
        
    def hide_main_menu(self):
        """hide_main_menu cache l'interface principale"""
        self.frame.hide()
        self.jouer.hide()
        self.reprendre.hide()
        self.parametres.hide()
        self.credits_button.hide()
        self.quitter.hide()

    def show_main_menu(self):
        """show_main_menu affiche l'interface principale"""
        match self.etat_partie:
            case 2 :
                self.etat_partie = 1 #Passe la partie à l'état pause
                self.reprendre.show()
                self.parametres.show()
                self.credits_button.show()
                self.quitter.show()
            case 1 : 
                self.hide_main_menu()
            case 0 :
                self.jouer.show()
                self.parametres.show()
                self.credits_button.show()
                self.quitter.show()

            
        

    def settings(self):
        """settings affiche les paramètres du jeu"""
        print("PARAMÈTRES") #rediriger vers la page de paramètres


    def credits(self):
        """credits affiche les crédits du jeu"""
        print("CRÉDITS") #rediriger vers la page de crédits

    def exit_game(self):
        """
        exit_game ferme le jeu
        """
        sys.exit()