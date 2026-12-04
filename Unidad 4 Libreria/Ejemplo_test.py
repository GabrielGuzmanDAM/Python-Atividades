import pytest

from ejemplo import suma


#casos que deben de ser probados
# casos "feliz" = 
# casos "limite" =
# Errores =



def test_suma_feliz():
    #1. preparación de datos
    a = 2
    b = 3
    #2. ejecución de la función
    resultado = suma(a, b)
    #3. verificación de resultados
    assert resultado == 5

def test_suma_limite():
    #1. preparación de datos
    a = 0
    b = 0
    #2. ejecución de la función
    resultado = suma(a, b)
    #3. verificación de resultados
    assert resultado == 0

def test_suma_error():
    #1. preparación de datos
    a = "a"
    b = "b"
    #2. ejecución de la función
    with pytest.raises(TypeError):
        suma(a, b)
    
