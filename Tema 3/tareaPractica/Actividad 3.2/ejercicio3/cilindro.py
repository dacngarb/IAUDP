from CuerpoGeometrico import CuerpoGeometrico
import math


class Cilindro(CuerpoGeometrico):

    def __init__(self, radio=1, altura=1):
        self.radio = radio
        self.altura = altura

    def __str__(self):
        return f"Cilindro(Radio = {self.radio}, Altura = {self.altura})"

    def volumen(self):
        return math.pi * (self.radio ** 2) * self.altura

    def superficie(self):
        return 2 * math.pi * self.radio * (self.radio + self.altura)