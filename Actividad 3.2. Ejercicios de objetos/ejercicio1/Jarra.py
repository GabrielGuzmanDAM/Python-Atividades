#----------------------------------------------------------------------------
#Ejercicio 1
class Jarra:
    def __init__(self, capacidad: int, contenido = 0):
        if capacidad < 1:
            raise ValueError("La capacidad no puede ser negativo")
        elif contenido < 0:
            raise ValueError("El contenedor no puede ser negativo")
        elif contenido > capacidad:
            contenido = capacidad
        
        self.capacidad = capacidad
        self.contenido = contenido

    def llenar(self):
        self.contenido = self.capacidad

    def vaciar(self):
        self.contenido = 0

    def llenar_desde(self, jarra: Jarra):
        cantidad = min(jarra.contenido, self.capacidad - self.contenido)
        self.contenido += cantidad
        jarra.contenido -= cantidad
    
    def servir(self, cantidad: int):
        self.contenido -= cantidad
        if self.contenido < 0:
            raise ValueError("No hay suficiente capasidad en la jarra")

    def __str__(self):
        return f"Capacidad: {self.capacidad} | Contenido: {self.contenido}"
