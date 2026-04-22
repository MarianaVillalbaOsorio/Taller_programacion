from models.vehiculo import Vehiculo

class Bicicleta(Vehiculo):
    def __init__(self, tipo):
        super().__init__(velocidad=0)
        self.tipo = tipo

    def pedalear(self):
        print(f"Pedaleando la bicicleta de tipo {self.tipo}")

    def acelerar(self):
        self.velocidad += 5
        print(f"Pedaleando mas rápido... Velocidad actual: {self.velocidad} km/h")