def sumatorio(numero: int)->int:
    if numero<0:
        raise ValueError("El numero debe ser mayor a 0")
    sumatorio = 0
    for i in range(1, numero + 1):
        sumatorio += i
    return sumatorio