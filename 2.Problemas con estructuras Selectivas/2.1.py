""" Ejercicio 2.1

    Realice un algoritmo para determinar si una persona puede votar con
    base en su edad en las proximas elecciones.
"""

edad= int(input("Ingrese su edad: "))

if edad>=16:
    print("~~~Puede votar en las proximas elecciones~~~")
else:
    print("~~~No puede votar en las proximas elecciones~~~")