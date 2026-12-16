import pytest
from jarra import Jarra

def test_contructor_jarra_normal():
    jarra = Jarra(500, 300)
    assert jarra.contenido == 300 and jarra.capacidad == 500

def test_contructor_jarra_defecto():
    jarra = Jarra(500)
    assert jarra.contenido == 0 and jarra.capacidad == 500

def test_contructor_jarra_error_capacidad():
    with pytest.raises(ValueError, match="La capacidad no puede ser igual o menor a 0"):
        Jarra(0)
        
def test_contructor_jarra_error_contenido():
    with pytest.raises(ValueError, match="El contenido es menor q 0"):
        Jarra(500, -1)

@pytest.mark.parametrize("capacidad, contenido_inicial, contenido_final",[
    (1000,0,1000),
    (2000,1000,2000),
    (1500,1500,1500)
])
def test_llenar_jarra(capacidad,contenido_inicial,contenido_final):
    jarra = Jarra(capacidad,contenido_inicial)
    jarra.llenar()
    assert jarra.contenido == contenido_final

@pytest.mark.parametrize("capacidad, contenido_inicial, contenido_final",[
    (1000,0,0),
    (2000,1000,0),
    (1500,1500,0)
])
def test_vaciar_jarra(capacidad,contenido_inicial,contenido_final):
    jarra = Jarra(capacidad,contenido_inicial)
    jarra.vaciar()
    assert jarra.contenido == contenido_final

@pytest.mark.parametrize("capacidad, contenido_inicial, cantidad_servida, contenido_final",[
    (1000,500,300,200),
    (1000,500,500,0),
    (1000,500,0,500)
])
def test_servir_jarra(capacidad,contenido_inicial,cantidad_servida,contenido_final):
    jarra = Jarra(capacidad,contenido_inicial)
    jarra.servir(cantidad_servida)
    assert jarra.contenido == contenido_final

@pytest.mark.parametrize("capacidad_1, contenido_inicial_1, capacidad_2, contenido_inicial_2, contenido_final_1, contenido_final_2",[
    (1000,500,500,250,750,0),
    (500,250,1000,500,500,250)
])
def test_llenar_jarra_desde(capacidad_1, contenido_inicial_1, capacidad_2, contenido_inicial_2, contenido_final_1, contenido_final_2):
    jarra1 = Jarra(capacidad_1,contenido_inicial_1)
    jarra2 = Jarra(capacidad_2, contenido_inicial_2)
    jarra1.llenar_desde(jarra2)
    assert jarra1.contenido == contenido_final_1 and jarra2.contenido == contenido_final_2