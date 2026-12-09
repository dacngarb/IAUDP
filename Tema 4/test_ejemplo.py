from librerias import *
import pytest

def test_sumatorio_de_tres():
    #1. Arrage(Preparar)
    entrada = 3
    resultado_esperado = 6
    #2. Act (actuar)
    resultado_obtenido = sumatorio(entrada)
    #3. Assert(comprobar)
    assert resultado_obtenido == resultado_esperado

def test_sumatorio_de_cero():
    entrada = 0
    resultado_esperado = 0
    resultado_obtenido = sumatorio(entrada)
    assert resultado_obtenido == resultado_esperado

def test_sumatorio_de_menos_uno():
    with pytest.raises(ValueError, match="El numero debe ser mayor a 0"):
        sumatorio(-1)
"""
Vamos a realizar test para:
1. Casos normales (o happy cases) = Cuando se usa con normalidad una funcion
2. Casos limite = Cuando la funcion funciona correctamente, pero está al borde del error
3. Casos de error = cuando la funcion lanza una excepcion
"""