
class Car:

    def __init__(self, name : int, speed : int, color : str):
        self.name = name
        self.speed = speed
        self.color = color

    def move(self):
        print(f"{self.name} se déplace à {self.speed} km/h")

    def stop(self):
        print(f"{self.name} s'arrête")

    def turn(self, direction):
        print(f"{self.name} tourne à {direction}")

    def honk(self):
        print(f"{self.name} fait le feu rouge")

    def brake(self):
        print(f"{self.name} freine")