"""Ejercicio 2.19

    La secretaria de salud requiere un algoritmo que permita determinar qué tipo
    de vacuna(A, B o C) debe aplicar a una persona, considerando que si es mayor 
    de 70 años, sin importar el sexo, se le aplica la tipo C; si tiene entre 16 y 69 años,
    y si es mujer, se le aplicara la B, y si es hombre, la A; si es menor de 16 años, se le
    aplica la tipo A, sin importar el sexo 
"""

import sys


edad= int(input("Ingrese la edad: "))
sexo= input("Ingrese el sexo (Hombre o Mujer): ").capitalize()


if edad>70:
    vacuna= "C"
elif edad>= 16 and edad<=69 and sexo== "Mujer":
    vacuna= "B"
elif edad>= 16 and edad<=69 and sexo== "Hombre":
    vacuna= "A"
else:
    vacuna= "A"

if sexo== "Hombre" or sexo== "Mujer":
    print(("-") * 20)
    print(f"Edad: {edad} \nSexo: {sexo} \nVacuna: {vacuna}")
    print(("-") * 20)
else:
    print("Error")
    sys.exit