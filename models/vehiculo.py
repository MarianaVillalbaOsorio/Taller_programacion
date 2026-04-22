class Vehiculo:
    def __init__(self, velocidad=0):
        self.velocidad = velocidad

    def acelerar(self):
        self.velocidad += 10
        print(f"Vehículo acelerando... Velocidad: {self.velocidad} km/h")