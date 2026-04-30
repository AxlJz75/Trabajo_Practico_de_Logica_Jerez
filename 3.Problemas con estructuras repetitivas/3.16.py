""" Ejercicio 3.16

    Realice un algoritmo donde, dado un grupo de números naturales positivos, calcule
    e imprima el cubo de estos numeros
"""
continuar= "si"
while continuar== "si":
    numero= int(input("Ingrese un numero: "))
    if numero>=0:
        cubo= numero**3
        print(f"El cubo de {numero} es: {cubo}\n")
    else:
        print("No es un numero positivo\n")
    continuar= input("¿Desea calcular el cubo de otro número? (si / no): ").lower()