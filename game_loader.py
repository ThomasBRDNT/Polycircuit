"""
game_loader.py est le fichier qui permet de charger une partie.
Il permet de charger l'interface de jeu, la carte, les voitures, le timer, le HUD, ...
"""

from backend.car import Car
from direct.showbase.DirectObject import DirectObject



class GameLoader(DirectObject):
    def __init__(self):
        """__init__ charge la scène du jeu, code importé de la documentation de Panda3D puis re modifié"""
        # Load the environment model.
        self.accept("load_game", self.load_car)
    
    def load_car(self):
        # chargement de la voiture
        self.car = base.loader.loadModel("./assets/cars/car_test/source/car_glb.glb")
        self.car.reparentTo(base.render)
        self.car.setScale(0.25, 0.25, 0.25)
        self.car.setPos(-8, 42, 0)
