from models.vehiculo import Vehiculo
from models.excepciones import ExcesoVelocidadException

class Coche(Vehiculo):
    def __init__(self, marca, modelo, año, motor):
        super().__init__(velocidad=0)
        self.__marca = marca
        self.__modelo = modelo
        self.__año = año
        self.motor = motor

    def getMarca(self):
        return self.__marca
    
    def setMarca(self, marca):
        self.__marca = marca
    
    def describir(self):
        print(f"Coche: {self.__marca} {self.__modelo}, año {self.__año}")
    
    def acelerar(self):
        self.velocidad += 30
        print(f"Coche rugiendo... Velocidad actual: {self.velocidad} km/h")
    
    def incrementarVelocidad(self, incremento):
        if self.velocidad + incremento > 200:
            raise ExcesoVelocidadException("¡Peligro! El coche no puede superar los 200 km/h.")
        self.velocidad += incremento
        print(f"Velocidad aumentada a: {self.velocidad} km/hS")