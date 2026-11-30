#----------------------------------------------------------------------------
#Ejercicio 2
class Punto:
    def __init__(self, coordenadaX: int = 0, coordenadaY: int = 0):
        if coordenadaX < -100 or coordenadaX > 100:
            raise ValueError("La cordenada X tiene que estar entre -100 y 100")
        elif coordenadaY < -100 or coordenadaY > 100:
            raise ValueError("La cordenada Y tiene que estar entre -100 y 100")

        self.coordenadaX = coordenadaX
        self.coordenadaY = coordenadaY

    def __str__(self):
        return f"X: {self.coordenadaX} | Y: {self.coordenadaY}"

    def __eq__(self, otro: "Punto"):
        return self.coordenadaX == otro.coordenadaX and self.coordenadaY == otro.coordenadaY