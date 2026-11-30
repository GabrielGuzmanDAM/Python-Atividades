#----------------------------------------------------------------------------
#Ejercicio 4

from .Tarjeta import Tarjeta

class TarjetaCredito(Tarjeta):
    def __init__(self, titular: str , limite_credito: int , saldo: int = 0 , deuda_acumulada: int = 0):

        super().__init__(titular, saldo)
        
        self.limite_credito = limite_credito
        self.deuda_acumulada = deuda_acumulada

    def __str__(self):
        return f"Titular: {self.titular} | Saldo: {self.saldo} | Deuda: {self.deuda_acumulada} | Límite: {self.limite_credito}"
    
    def posponer_pago(self, cantidad: float):
        if self.deuda_acumulada + cantidad > self.limite_credito:
            raise ValueError("No puedes superar el limite de credito")
        
        self.deuda_acumulada = self.deuda_acumulada + cantidad

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise ValueError("No tienes saldo suficiente para pagar las deudas")

        self.saldo = self.saldo - self.deuda_acumulada
        self.deuda_acumulada = 0