""" Ejercicio 1.7

    La compañia de autobuses "La curva loca" requiere determinar el costo
    que tendrá el boleto de un viaje sencillo, esto basado en los kilómetros
    por recorrer y en el costo por kilómetro. Realice el pseudocódigo que
    representen el algoritmo para tal fin 
"""

km_a_recorrer= float(input("Ingrese los kilómetros a recorrer: "))
costo_por_kilometro= float(input("ingrese el costo por kilómetro: "))

boleto= km_a_recorrer* costo_por_kilometro
print(f"El costo total del boleto es: ${boleto:.2f}")