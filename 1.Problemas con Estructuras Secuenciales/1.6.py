""" Ejercicio 1.6

    Se requiere determinar la hipotenusa de un triángulo rectángulo
    ¿Como seria el pseudocódigo que represente el algoritmo para obtenerla?
    Recuerde que por Pítagoras se tiene que: C2= A2+B2
"""

import math


a= float(input("Ingrese el cateto A: "))
b= float(input("Ingrese el cateto B: "))

c= math.sqrt(a**2 + b**2)   #math.sqrt sirve para calcular la raiz cuadrada y (doble asterisco) potencia
print(f"La hipotenusa es: {c:.2f}")