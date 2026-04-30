""" Ejercicio 2.13

    Los alumnos de una escuela desean realizar un viaje de estudios, pero requieren
    determinar cuánto les costará el pasaje, considerando que las tarifas del autobús
    son las siguientes: si son más de 100 alumnos, el costo es de $20; si son entre
    50 y 100, $35; entre 20 y 49, $40, y si son menos de 20 alumnos, $70 por cada uno.
    Realice el algoritmo para determinar el costo del pasaje de cada alumno.
"""

estudiantes= int(input("Ingrese la cantidad de estudiantes: "))
if estudiantes>100:
    costo_pasaje= estudiantes * 20
elif estudiantes>=50 and estudiantes<=100:
    costo_pasaje= estudiantes * 35
elif estudiantes>= 20 and estudiantes<=49:
    costo_pasaje= estudiantes * 40
else:
    costo_pasaje= estudiantes * 70

print(f"El costo del pasaje para {estudiantes} estudiantes será de: ${costo_pasaje}")