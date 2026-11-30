class Punto:
    def __init__(self, coordenadaX: int, coordenadaY: int):
        if coordenadaX > 100 or coordenadaX < -100:
            raise ValueError("coordenadaX no puede exceder de 100 o -100")
        if coordenadaY > 100 or coordenadaY < -100:
            raise ValueError("coordenadaY no puede exceder de 100 o -100")
        
        self.coordenadaX = coordenadaX
        self.coordenadaY = coordenadaY

    def __str__(self):
        return f"Punto({self.coordenadaX}, {self.coordenadaY})"

    def __eq__(self, otro):
        return (self.coordenadaX == otro.coordenadaX and
                self.coordenadaY == otro.coordenadaY)