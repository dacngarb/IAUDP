class Cubo:
    def __init__(self, lado: int = 1):
        self.lado = lado
    
    def __str__(self):
        return f"Cubo(Lado = {self.lado})"
    
    def volumen(self)->int:
        volumen = self.lado ** 3
        return volumen
    
    def superficie(self)->int:
        superficie = 6 * self.lado ** 2
        return superficie
    