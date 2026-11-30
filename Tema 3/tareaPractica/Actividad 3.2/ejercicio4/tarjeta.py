class Tarjeta:
    def __init__(self, titular: str, saldo: int = 0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad: float):
        if self.saldo - cantidad < 0:
            raise ValueError("No hay saldo suficiente")
        self.saldo -= cantidad

    def recibir_ingreso(self, cantidad: float):
        self.saldo += self.saldo

    

    