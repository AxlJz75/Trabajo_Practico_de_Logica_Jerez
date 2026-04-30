""" Ejercicio 3.20

    Realice un algoritmo para obtener el seno de un ángulo
"""

import math

continuar= "si"
while continuar == "si":
    print("\nCalculo de Seno")
    entrada= input("Ingrese el ángulo en grados: ")

    grados= float(entrada)
    radianes= math.radians(grados)
    resultado= math.sin(radianes)

    print(f"El seno de {grados}° es: {resultado:.4f}")
    continuar= input("Desea ingresar otro ángulo: (si / no): ")