from practica31 import *
import pytest

def test_convertir_NVDAEuro():
    resultado = convertir_acciones("NVDA", 10, "euro")
    assert resultado ==  1562.0

def test_convertir_NVDADolar():
    resultado = convertir_acciones("NVDA", 10, "dolar")
    assert resultado ==  1718.2

def test_convertir_NVDALibra():
    resultado = convertir_acciones("NVDA", 10, "libra")
    assert resultado ==  1296.46

def test_convertir_SONYEuro():
    resultado = convertir_acciones("SONY", 5, "euro")
    assert resultado ==  120.8

def test_convertir_SONYDolar():
    resultado = convertir_acciones("SONY", 5, "dolar")
    assert resultado ==  132.88

def test_convertir_SONYLibra():
    resultado = convertir_acciones("SONY", 5, "libra")
    assert resultado ==  100.26

def test_convertir_BMWEuro():
    resultado = convertir_acciones("BMW", 20, "euro")
    assert resultado ==  1162.4

def test_convertir_BMWDolar():
    resultado = convertir_acciones("BMW", 20, "dolar")
    assert resultado ==  1278.64

def test_convertir_BMWLibra():
    resultado = convertir_acciones("BMW", 20, "libra")
    assert resultado ==  964.79