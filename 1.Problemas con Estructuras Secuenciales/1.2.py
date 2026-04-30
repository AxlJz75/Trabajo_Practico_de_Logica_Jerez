""" Ejercicio 1.2
    
    Una empresa importadora desea determinar cuántos dólares puede
    adquirir con X cantidad de dinero (Peso Argentino). Realice un
    diagrama de flujo y pseudocódigo que representen el algoritmmo
    para tal fin.
"""

pesos = float(input("Ingrese la cantidad de pesos argentinos: "))
valor_cambio = float(input("Ingrese el valor del dolar actual: "))
dolares = pesos / valor_cambio
print(f"Puede adquirir: {dolares:.2f} dólares")