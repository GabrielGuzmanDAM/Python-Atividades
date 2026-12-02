from abc import ABC, abstractmethod

#Empleado: Clase abstracta que es el padre de todos las de mas clases empleado.
class Empleado(ABC):
    
    def __init__(self, id_ampleado: int, nombre: str , salario_base: float = 0):
        
        self.id_ampleado = id_ampleado
        self.nombre = nombre
        self.salario_base = salario_base

    #calcular_salario: metodo abstracto para calcular el dalario de cualquier empleado.
    @abstractmethod
    def calcular_salario(self) -> float:
        pass

    #calcular_salario: metodo abstracto para mostrar el rol de cualquier empleado.
    @abstractmethod
    def obtener_rol(self) -> str:
        pass

    def __str__(self):
            return f"[{self.id_ampleado}] {self.nombre} | Rol: {self.obtener_rol()} | Salario: {self.salario_base}"
    
    def __eq__(self, otro: "Empleado"):
            return self.salario_base > otro.salario_base

#EmpleadoTiempoCompleto: Clase que ereda de Empleados y engloba a los empleados a tiempo completo de la empresa.
class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, id_ampleado: int, nombre: str , salario_base: float = 0 , bono_fijo: float = 100):

        super().__init__(id_ampleado, nombre, salario_base)
        
        self.bono_fijo = bono_fijo

    def calcular_salario(self) -> float:
        return self.salario_base + self.bono_fijo

    def obtener_rol(self) -> str:
        return "Tiempo Completo"

#EmpleadoTiempoCompleto: Clase que ereda de Empleados y engloba a los empleados a medio tiempo de la empresa.
class EmpleadoTiempoParcial(Empleado):
    def __init__(self, id_ampleado: int, nombre: str , horas: int , salario_hora: float):

        super().__init__(id_ampleado, nombre)
        
        self.horas = horas
        self.salario_hora = salario_hora

    def calcular_salario(self) -> float:
        return self.horas * self.salario_hora

    def obtener_rol(self) -> str:
        return "Tiempo Parcial"

#EmpleadoTiempoCompleto: Clase que ereda de Empleados y engloba a los gerentes de la empresa.
class Gerente(Empleado):
    def __init__(self, id_ampleado: int, nombre: str , salario_base: float = 0 , empleados_acargo: int = 0 , comision_por_empleado: float = 0):

        super().__init__(id_ampleado, nombre, salario_base)
        
        self.empleados_acargo = empleados_acargo
        self.comision_por_empleado = comision_por_empleado

    def calcular_salario(self) -> float:
        return self.salario_base + (self.empleados_acargo * self.comision_por_empleado) 

    def obtener_rol(self) -> str:
        return "Gerente"

if __name__ == "__main__":

    print("-------------------")
    print("Empleados")
    print("-------------------")

    empleado1 = EmpleadoTiempoCompleto(1, "Pikachu", 1000, 200)
    empleado2 = EmpleadoTiempoParcial(2, "Charizard", 40, 7.5)
    empleado3 = Gerente(3, "Bulbasaur", 1500, 10, 50)

    print("Empleado 1:" , empleado1)
    print("Empleado 2:" , empleado2)
    print("Empleado 3:" , empleado3)

    print("-------------------")
    print("Salarios")
    print("-------------------")

    print("Empleado 1 salario total:" , empleado1.calcular_salario())
    print("Empleado 2 salario total:" , empleado2.calcular_salario())
    print("Empleado 3 salario total:" , empleado3.calcular_salario())
