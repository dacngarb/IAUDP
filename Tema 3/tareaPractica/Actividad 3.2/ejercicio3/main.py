from cubo import Cubo
from cilindro import Cilindro


cubo = Cubo(3)

print(cubo)
print("Volumen:", cubo.volumen())
print("Superficie:", cubo.superficie())
cilindro = Cilindro(2, 5)
print(cilindro)
print("Volumen:", cilindro.volumen())
print("Superficie:", cilindro.superficie())