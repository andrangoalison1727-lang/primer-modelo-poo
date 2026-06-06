class Gato:
    def __init__(self, nombre, edad, color, raza):
        self.nombre = nombre
        self.edad = edad
        self.color = color
        self.raza = raza
    def emitir_sonido(self):
        print ("Miauuu Miauu")
    def moverse(self):
        print ("El gato camina y salta agilmente")
    def comer(self):
        print ("El gato come su alimento")
    def dormir(self):
        print ("El gato duerme")

mi_gato1 = Gato("Clara", 6, "negro","Bombay")
mi_gato1.emitir_sonido()

mi_gato2 = Gato ("Gema", 5, "Marron", "Abisinio")
mi_gato2.comer()

mi_gato3 = Gato ("Lilo", 3, "Blanco", "Peterbald")
mi_gato3.moverse()

mi_gato4 = Gato ("Salem", 1, "Naranja", "Siberiano")
mi_gato4.dormir()