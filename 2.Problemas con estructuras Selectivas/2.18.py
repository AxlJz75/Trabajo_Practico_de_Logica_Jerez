""" Ejercicio 2.18

    Realice un algoritmo que permita determinar la cantidad del bono navideño que recibirá
    un empleado de una tienda. Considerando que si su antigüedad es mayor a cuatro años o su sueldo
    es menor de dos mil pesos, le correspondera 25% de su sueldo, y en caso contrario solo le corresponderá
    20% de este.
"""
sueldo= float(input("Ingrese su sueldo: $"))
antiguedad= float(input("Ingrese su antigüedad: "))
if antiguedad> 4 or sueldo<2000:
    bono= sueldo* 0.25
else:
    bono= sueldo * 0.20

print(f"El empleado recibira un bono navideño de: ${bono:.2f}")