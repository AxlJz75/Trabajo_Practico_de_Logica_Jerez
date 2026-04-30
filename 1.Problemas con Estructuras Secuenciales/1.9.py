""" Ejercicio 9

    Se requiere determinar el costo que tendrá realizar una llamada
    telefónica con base en el tiempo que dura la llamada y en el costo
    por minuto. Realice el pseudocódigo que represente el algoritmo para tal fin.
"""

tiempo= float(input("Ingrese el la duración de la llamada (minutos): "))
costo_minuto= float(input("Ingrese el costo por minuto de llamada: "))

total= tiempo * costo_minuto
print(f"El costo total de la llamada es: ${total}")