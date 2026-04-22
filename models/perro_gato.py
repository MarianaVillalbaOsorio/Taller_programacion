from models.animal import Animal

class Perro(Animal):
    def hacerSonido(self):
        print("El pero dice: ¡Guau guau!")
class Gato(Animal):
    def hacerSonido(self):
        print("El gato dice: ¡Miau miau")