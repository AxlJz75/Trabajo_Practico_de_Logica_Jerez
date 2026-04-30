""" Ejercicio 10

    La CONAGUA requiere determinar el pago que debe realizar una persona
    por el total de metros cúbicos que consume de agua.Realice el pseudocódigo
    que representen el algoritmo que permita determinar ese pago.
"""

m3_agua= float(input("Ingrese la cantidad de metros cubicos de agua que consume: "))
precio_por_m3= float(input("Ingrese el precio por metros cubicos: "))

total= m3_agua * precio_por_m3
print(f"El total a pagar es: ${total}")
