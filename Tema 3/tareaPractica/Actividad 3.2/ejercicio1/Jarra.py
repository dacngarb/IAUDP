class Jarra:
    def __init__(self, capacidad: int, contenido: int = 0):
        if capacidad <= 0:
            raise ValueError("La capacidad no puede ser igual o menor a 0")
        
        if contenido < 0:
            raise ValueError("El contenido es menor q 0")
        
        if contenido > capacidad:
            contenido = capacidad

        self.capacidad = capacidad
        self.contenido = contenido

    def llenar(self):
        self.contenido += self.capacidad

    def vaciar(self):
        self.contenido -= self.capacidad

    def servir(self, cantidad: int):
        if cantidad > self.contenido:
            raise ValueError("La cantidad solicitada es superior al conenido")
        self.contenido -= cantidad

    def llenar_desde(self, otra):
        espacio = self.capacidad - self.contenido
        cantidad = min(espacio, otra.contenido)

        self.contenido += cantidad
        otra.contenido -= cantidad

    def __str__(self):
        return f"Jarra [capacidad = {self.capacidad} | contenido = {self.contenido}]"

jarra1 = Jarra(500)
jarra2 = Jarra(1000)
jarra1.llenar()
jarra2.llenar()
jarra2.vaciar()
jarra1.servir(200)
jarra2.llenar_desde(jarra1)
print(jarra1)
print(jarra2)

        