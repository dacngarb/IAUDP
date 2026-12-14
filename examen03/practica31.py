def convertir_acciones(compania: str, numero_acciones: int, moneda_cambio: str)-> float:

    if not isinstance(compania, str):
        raise TypeError("La compañia debe ser string")
    
    if not isinstance(numero_acciones, int) or isinstance(numero_acciones, bool):
        raise TypeError("El numero de acciones debe ser int")
    
    if not isinstance(moneda_cambio, str):
        raise TypeError("La moneda debe ser un string")
    
    compania = compania.upper()
    moneda_cambio = moneda_cambio.lower()

    if  numero_acciones < 0:
        raise ValueError("El numero de acciones no puede ser negativo")

    if compania not in ["NVDA", "SONY", "BMW"]:
        raise ValueError("Compañía no aceptada")

    if moneda_cambio not in ["euro", "dolar", "libra"]:
        raise ValueError("Moneda no válida")

    
    
    

    valor_accion = 0.0

    if compania == "NVDA":
        valor_accion = 156.20
    elif compania == "SONY":
        valor_accion = 24.16
    elif compania == "BMW":
        valor_accion = 58.12
        
    valor_total_euros = valor_accion * numero_acciones


    valor_final = 0.0

    if moneda_cambio == "euro":
        valor_final = valor_total_euros
    elif moneda_cambio == "dolar":
        tipo_cambio = 1.10
        valor_final = valor_total_euros * tipo_cambio
    elif moneda_cambio == "libra":
        tipo_cambio = 0.83
        valor_final = valor_total_euros * tipo_cambio

    return round(valor_final, 2)

print(convertir_acciones("NVDA", 10, "euro"))
print(convertir_acciones("SONY", 5, "dolar"))
print(convertir_acciones("BMW", 20, "libra"))