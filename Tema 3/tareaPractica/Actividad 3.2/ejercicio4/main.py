from tarjeta import Tarjeta
from tarjetaCredito import TarjetaCredito

tarjeta = Tarjeta("Juan", 100)
print(tarjeta)
tarjeta.pagar(30)
print("Saldo:", tarjeta.saldo)
tarjeta.recibir_ingreso(50)
print("Saldo:", tarjeta.saldo)
credito = TarjetaCredito("Pedro", 500, 300)
print("\nTarjeta de crédito")
credito.posponer_pago(150)
print("Deuda:", credito.deuda_acumulada)
credito.pagar_deudas()
print("Saldo:", credito.saldo)
print("Deuda:", credito.deuda_acumulada)