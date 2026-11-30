from tarjeta import Tarjeta

class TarjetaCredito(Tarjeta):
    def __init__(self, titular: str, limite_credito, saldo: int = 0, deuda_acumulada: int = 0):
        super().__init__(titular, saldo)
        self.limite_credito = limite_credito
        self.deuda_acumulada = deuda_acumulada


    def posponer_pago(self, cantidad: float):
        if cantidad > self.limite_credito:
            raise ValueError("No puede superar el limite de credito")
        self.deuda_acumulada += cantidad

    def pagar_deudas(self):
        if self.saldo == 0:
            raise ValueError("No puede pagar las deudas con saldo 0")
        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0
