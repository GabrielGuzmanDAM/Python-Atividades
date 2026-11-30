from ejercicio1 import Jarra

from ejercicio2 import Punto , Segmento

from ejercicio3 import Cubo , Cilindro

from ejercicio4 import TarjetaCredito

if __name__ == "__main__":

    print("-------------------")
    print("EJERCICIO 1")
    print("-------------------")
    # Crear dos jarras
    jarra1 = Jarra(500)
    jarra2 = Jarra(1000)

    print("Estado inicial:")
    print("-------------------")

    print("Jarra 1:" , jarra1)
    print("Jarra 2" , jarra2)

    # Llenar una jarra
    jarra1.llenar()
    jarra2.llenar()
    print("\nDespués de llenar la jarra 1 y 2:")
    print("-------------------")

    print(jarra1)
    print(jarra2)

    # Vaciar una jarra
    jarra2.vaciar()
    print("\nDespués de vaciar la jarra 2:")
    print("-------------------")

    print(jarra2)

    # Servir agua
    jarra1.servir(200)
    print("\nDespués de servir 200 litros:")
    print("-------------------")

    print(jarra1)

    # Pasar agua de una jarra a otra
    jarra2.llenar_desde(jarra1)
    print("\nDespués de llenar jarra 1 desde jarra 2:")
    print("-------------------")

    print(f"Jarra 1: {jarra1}")
    print(f"Jarra 2: {jarra2}")

    #---------------------------------------------------

    print("\n-------------------")
    print("EJERCICIO 2")
    print("-------------------")

    # Creamos los pontos
    puntoA = Punto(3,4)
    puntoB = Punto(3,-3)

    segmento = Segmento(puntoA,puntoB)
    
    print("Segmento")
    print("-------------------")
    print(segmento)
    
    longitud = segmento.longitud()
    
    print("-------------------")
    print("La longitud es: " , longitud)

    #---------------------------------------------------

    print("\n-------------------")
    print("EJERCICIO 3")
    print("-------------------")

    # Creamos los pontos
    cilindro = Cilindro(2,4)
    cubo = Cubo(3)
    
    print("Cilindro")
    print("-------------------")
    print(cilindro)

    superficieCilindro = cilindro.superficie()   
    volumenCilindro = cilindro.volumen()    
    print("-------------------")
    print(f"La superficie es: {superficieCilindro:.2f}")
    print(f"El volumen es: {volumenCilindro:.2f}")
    
    print("\nCubo")
    print("-------------------")
    print(cubo)
    
    superficieCubo = cubo.superficie()   
    volumenCubo = cubo.volumen()    
    print("-------------------")
    print("La superficie es: " , superficieCubo)
    print("El volumen es: " , volumenCubo)

    #---------------------------------------------------

    print("\n-------------------")
    print("EJERCICIO 4")
    print("-------------------")

    # Crear una tarjeta de crédito
    tarjeta1 = TarjetaCredito("Carlos", 1000)

    # Mostrar información inicial
    print("----- INFORMACIÓN INICIAL -----")
    print(tarjeta1)

    # Añadir saldo a la tarjeta
    tarjeta1.recibir_ingreso(500)

    print("\n----- DESPUÉS DE INGRESAR DINERO -----")
    print(tarjeta1)

    # Pagar una cantidad con el saldo disponible
    tarjeta1.pagar(150)

    print("\n----- DESPUÉS DE REALIZAR UN PAGO -----")
    print(tarjeta1)

    # Posponer un pago (aumenta la deuda)
    tarjeta1.posponer_pago(300)

    print("\n----- DESPUÉS DE POSPONER UN PAGO -----")
    print(tarjeta1)

    # Pagar todas las deudas acumuladas
    tarjeta1.pagar_deudas()

    print("\n----- DESPUÉS DE PAGAR LAS DEUDAS -----")
    print(tarjeta1)

