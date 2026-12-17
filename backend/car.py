
class Car:

    def __init__(self, name : str, speed : int, color : str, car_type : str):
        """
        __init__ initialise la classe Car
        
        Args:
            name (str): Le nom de la voiture
            speed (int): La vitesse de la voiture
            color (str): La couleur de la voiture
            car_type (str): le lien vers le modèle 3d de la voiture
        """
        self.__name = name
        self.__speed = speed
        self.__color = color
        self.__car_type = car_type

    def move_forward(self):
        pass

    def move_backward(self):
        pass

    def move_left(self):
        pass

    def move_right(self):
        pass

    def stop(self):
        pass

    def turn(self, direction):
        pass

    def honk(self):
        pass

    def brake(self):
        pass