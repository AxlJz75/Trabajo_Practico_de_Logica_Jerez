""" Ejercicio 21

    Se requiere un algoritmo para determinar el costo que tendrá realizar
    una llamada telefónica con base en el tiempo que dura la llamada y en el costo por minuto.
    Represente la solución mediante el pseudocódigo
"""

minutos_llamada= float(input("Ingrese la duración de la llamada en minutos: "))
costo_minuto= float(input("Ingrese el costo por minuto de llamada: "))
costo_total= float(minutos_llamada * costo_minuto)
print(f"El costo de la llmada es: ${costo_total:.2f}")