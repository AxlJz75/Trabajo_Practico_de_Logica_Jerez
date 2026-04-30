""" Ejercicio 1.4

    Un estacionamiento requiere determinar el cobro que debe aplicar a las
    personas que lo utilizan. Considere que el cobro es con base en las horas
    que lo disponen y que las fracciones de hora se toman como completas.Realice
    el pseudocódigo que  representen el algoritmo que permita determinar el cobro. 
"""

import math


horas= float(input("Ingrese cuantas horas estuvo estacionado: "))
costo_hora= float(input("Ingrese el costo por hora: "))

horas_a_cobrar= math.ceil(horas)    #math.ceil sirve para redondear
total= horas_a_cobrar * costo_hora

print(f"Horas cobradas: {horas_a_cobrar}, Total a pagar: ${total}")