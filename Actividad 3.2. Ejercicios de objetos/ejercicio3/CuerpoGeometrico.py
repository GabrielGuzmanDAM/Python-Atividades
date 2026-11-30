#----------------------------------------------------------------------------
#Ejercicio 3
from abc import ABC, abstractmethod

class CuerpoGeometrico(ABC):
    @abstractmethod
    def superficie(self) -> float:
        pass

    @abstractmethod
    def volumen(self) -> float:
        pass