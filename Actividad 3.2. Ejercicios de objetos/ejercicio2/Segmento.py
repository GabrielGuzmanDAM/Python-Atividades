#----------------------------------------------------------------------------
#Ejercicio 2
from .Punto import Punto
import math

class Segmento:
    def __init__(self, puntoA: Punto = {0,0}, puntoB: Punto = {1,1}):

        self.puntoA = puntoA
        self.puntoB = puntoB

    def __str__(self):
        return f"PuntaA: {self.puntoA} | PuntoB: {self.puntoB}"

    def longitud(self):
        return math.sqrt(math.pow(self.puntoB.coordenadaX - self.puntoA.coordenadaX, 2) + math.pow(self.puntoB.coordenadaY - self.puntoA.coordenadaY, 2))

    def __eq__(self, otro: "Segmento"):
        return self.puntoA == otro.puntoA and self.puntoB == otro.puntoB