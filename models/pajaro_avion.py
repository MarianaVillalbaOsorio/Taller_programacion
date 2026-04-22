from models.volador import Volador

class Pajaro(Volador):
    def volar(self):
        print("El pájaro vuela batiendo sus a las.")

class Avion(Volador):
    def volar(self):
        print("El avión vuela usando turninas y combustible.")