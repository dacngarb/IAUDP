from cubo import Cubo
from cilindro import Cilindro

cilindro = Cilindro(2,4)
cubo = Cubo(3)
print("Superficie del cubo:", cubo.superficie(),
      "| Volumen del cubo:", cubo.volumen())
print("Superficie del cilindro:", cilindro.superficie(),
      "| Volumen del cilindro:", cilindro.volumen())
print(cilindro)
print(cubo)