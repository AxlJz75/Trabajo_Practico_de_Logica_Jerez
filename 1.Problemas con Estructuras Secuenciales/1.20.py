""" Ejercicio 20

    Realice un pseudocódigo que represente el algoritmo para determinar
    aproximadamente cuantos meses,semanas, días y horas ha vivido una persona
"""

edad=int(input("Ingrese la edad de la persona: "))
meses= edad * 12
semanas= edad * 52
dias= edad * 365
horas= dias * 24

print("~~~~Usted a vivido aproximadamente~~~~")
print(f". {meses} meses")
print(f". {semanas} semanas")
print(f". {dias} dias")
print(f". {horas} horas")