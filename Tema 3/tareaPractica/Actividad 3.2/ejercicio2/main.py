from Punto import Punto
from Segmento import Segmento

p1 = Punto(3, 4)
p2 = Punto(3, -3)
segmento = Segmento(p1, p2)
print(segmento)
print("Longitud:", segmento.longitud())