from Punto import Punto
import math


class Segmento:
    def __init__(self, puntoA=None, puntoB=None):

        if puntoA is None:
            puntoA = Punto(0, 0)

        if puntoB is None:
            puntoB = Punto(1, 1)

        self.puntoA = puntoA
        self.puntoB = puntoB

    def __str__(self):
        return f"Segmento[{self.puntoA}, {self.puntoB}]"

    def longitud(self):
        x1 = self.puntoA.coordenadaX
        y1 = self.puntoA.coordenadaY

        x2 = self.puntoB.coordenadaX
        y2 = self.puntoB.coordenadaY

        return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

    def __eq__(self, otro):
        return (self.puntoA == otro.puntoA and
                self.puntoB == otro.puntoB)