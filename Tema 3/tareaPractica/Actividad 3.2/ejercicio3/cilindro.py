import math
class Cilindro:
    def __init__(self, radio: int = 1, altura: int = 1):
        self.radio = radio
        self.altura = altura

    def __str__(self):
        return f"Cilindro(Radio = {self.radio}, Altura = {self.altura})"

    def volumen(self)-> float:
        volumen = math.pi * self.radio ** 2 * self.altura
        return volumen

    def superficie(self)-> float:
        areaLateral = 2 * math.pi * self.radio * self.altura
        areaBases = 2 * math.pi * self.radio**2
        superficie = areaLateral + areaBases
        return superficie

    
        
        
        