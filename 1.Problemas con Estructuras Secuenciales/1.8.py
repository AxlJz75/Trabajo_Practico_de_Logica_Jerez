""" Ejercicio 1.8

    Se requiere determinar el tiempo que tarda una persona en llegar
    de una ciudad a otra en bicicleta, considerando que lleva una velocidad
    constante. Realice el pseudocódigo que representen el algoritmo para tal fin. 
"""

distancia= float(input("ingrese la distancia recorrida (km): "))
velocidad= float(input("Ingrese la velocidad (km/h): "))

tiempo= distancia/velocidad
print(f"El tiempo que tardara en llegar de una ciudad a otra es: {tiempo:.2f}hs")