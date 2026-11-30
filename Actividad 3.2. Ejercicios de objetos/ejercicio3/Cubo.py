#----------------------------------------------------------------------------
#Ejercicio 3
import math
from .CuerpoGeometrico import CuerpoGeometrico

class Cubo(CuerpoGeometrico):
    def __init__(self, lado: int = 1):

        self.lado = lado

    def __str__(self):
        return f"Cubo(Lado = {self.lado})"
    
    def volumen(self) -> int:
        return math.pow(self.lado, 3)

    def superficie(self) -> int:
        return 6 * math.pow(self.lado, 2)