import pytest
from practica31 import convertir_acciones

# converir acciones ("NVDA", 10, "euro")= 1562,0
@pytest.mark.parametrize("compañia, numero_acciones, moneda_cambio, resultado",[
    ("NVDA", 10, "euro",1562.0),
    ("SONY", 5, "dolar",132.88),
    ("BMW", 20, "libra",964.79),
    ("NVDA", 10, "dolar", 1718.2),
    ("NVDA", 10, "libra", 1296.46),
    ("SONY", 5, "euro", 120.8),
    ("SONY", 5, "libra", 100.26),
    ("BMW", 20, "euro", 1162.4),
    ("BMW", 20, "dolar", 1278.64),
])
def test_parametic(compañia, numero_acciones, moneda_cambio, resultado):
    resultado_obtenido =convertir_acciones(compañia, numero_acciones, moneda_cambio)
    assert resultado_obtenido == resultado

@pytest.mark.parametrize("compañia, numero_acciones, moneda_cambio, error, mensaje",[
    (1, 5, "euro", TypeError,"La compañia debe ser string"),
    ("BMW", 2, 5, TypeError, "La moneda debe ser un string"),
    ("SONY", "bitcoin", "libra", TypeError, "El numero de acciones debe ser int"),

    ("NVDA", -5, "dolar", ValueError, "El numero de acciones no puede ser negativo"),
    ("APPLE", 4, "libra", ValueError, "Compañía no aceptada"),
    ("BMW", 8, "6", ValueError, "Moneda no válida")
])
def test_errores_acciones (compañia, numero_acciones, moneda_cambio, error, mensaje):
    with pytest.raises(error, match=mensaje):
        convertir_acciones(compañia, numero_acciones, moneda_cambio)