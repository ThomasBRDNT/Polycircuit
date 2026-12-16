"""
game_loader.py est le fichier qui permet de charger une partie.
Il permet de charger l'interface de jeu, la carte, les voitures, le timer, le HUD, ...
"""

class GameLoader:
    def __init__(self, base):
        """__init__ charge la scène du jeu, code importé de la documentation de Panda3D puis re modifié"""
        # Load the environment model.
        self.scene = base.loader.loadModel("models/environment")
        # Reparent the model to render.
        self.scene.reparentTo(base.render)
        # Apply scale and position transforms on the model.
        self.scene.setScale(0.25, 0.25, 0.25)
        self.scene.setPos(-8, 42, 0)

