""" Ejercicio 11

La compañiade luz y sombras (CLS) requiere determinar el pago que debe realizar
una persona por el consume de energia eléctrica, la cual se mide en kilowatts (KW).
Realice el pseudocódigo que represente el algoritmo que permita determinar ese pago.
"""

cantidad= float(input("Ingrese la cantidad de kilowatts consumidos: "))
costo_kw= float(input("Ingrese el precio por kilowatt consumido: "))

total= cantidad*costo_kw
print(f"El total a pagar es: ${total}")