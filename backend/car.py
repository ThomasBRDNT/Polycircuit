from direct.showbase.DirectObject import DirectObject
from direct.showbase.ShowBaseGlobal import globalClock
class Car(DirectObject):

    def __init__(self, name : str, color : str, car_type : str):
        """
        __init__ initialise la classe Car
        
        Args:
            name (str): Le nom de la voiture
            color (str): La couleur de la voiture
            car_type (str): le lien vers le modèle 3d de la voiture
        """
        self.__name = name
        self.__color = color
        self.__car_type = base.loader.loadModel(car_type)

        # Récupération des inputs de l'utilisateur
        self.accept("z", self.move_forward)
        self.accept("s", self.move_backward)
        self.accept("q", self.move_left)
        self.accept("d", self.move_right)
        self.accept("space", self.brake)


    def get_name(self) -> str:
        return self.__name
    
    def get_color(self) -> str:
        return self.__color
    
    def get_car_type(self) -> str:
        return self.__car_type
    
    def set_name(self, name : str):
        self.__name = name
    
    def set_color(self, color : str):
        self.__color = color
    
    def set_car_type(self, car_type : str):
        self.__car_type = base.loader.loadModel(car_type)

    def move_forward(self):
        print("z")
        dt = globalClock.getDt()
        self.__car_type.setY(self.__car_type.getY() + 10 * dt)
        


    def move_backward(self):
        print("s")

    def move_left(self):
        print("q")
        
    def move_right(self):
        print("d")

    def brake(self):
        print("space")
