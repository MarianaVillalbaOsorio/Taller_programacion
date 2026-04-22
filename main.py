from models.motor import Motor
from models.coche import Coche
from models.bicicleta import Bicicleta
from models.excepciones import ExcesoVelocidadException
from models.perro_gato import Perro, Gato
from models.pajaro_avion import Pajaro, Avion

mi_motor = Motor(150, "Gasolina")
mi_carro = Coche("Mazda", "3", 2024, mi_motor)
mi_bici = Bicicleta("Montaña")
lista_vehiculos = [mi_carro, mi_bici]

print("--- Ejecutando Polimorfismo ---")
for v in lista_vehiculos:
    v.acelerar()
try:
    print("\n--- Probando Excepción ---")
    mi_carro.incrementarVelocidad(250)
except ExcesoVelocidadException as e:
    print(f"ERROR DETECTADO: {e}")

print("\n--- Ejercicio 7: Animales ---")
lista_animales = [Perro(), Gato()]
for animal in lista_animales:
    animal.hacerSonido()
print("\n--- Ejercicio 8: Voladores ---")
objetos_voladores = [Pajaro(), Avion()]
for v in objetos_voladores:
    v.volar()
mi_motor = Motor(150, "Gasolina")
mi_carro = Coche("Mazda", "3", 2024, mi_motor)