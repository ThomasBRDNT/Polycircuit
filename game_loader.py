"""
game_loader.py est le fichier qui permet de charger une partie.
Il permet de charger l'interface de jeu, la carte, les voitures, le timer, le HUD, ...
"""

from backend.car import Car


class GameLoader:
    def __init__(self, base):
        """__init__ charge la scène du jeu, code importé de la documentation de Panda3D puis re modifié"""
        # Load the environment model.
        
        """
       self.scene = base.loader.loadModel("models/environment")
        # Reparent the model to render.
        self.scene.reparentTo(base.render)
        # Apply scale and position transforms on the model.
        self.scene.setScale(0.25, 0.25, 0.25)
        self.scene.setPos(-8, 42, 0)"""

        #initialisation de la voiture
        self.car = base.loader.loadModel("./assets/cars/car_test/source/car_glb.glb")
        self.car.reparentTo(base.render)
        self.car.setScale(0.25, 0.25, 0.25)
        self.car.setPos(-8, 42, 0)
        #texture = base.loader.loadTexture("./assets/cars/car_test/textures/")
        #self.car.setTexture(texture, 1)
    
