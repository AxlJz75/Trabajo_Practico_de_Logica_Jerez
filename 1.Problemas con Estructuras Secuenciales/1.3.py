""" Ejercicio 1.3

    Una empresa que contrata personal requiere determinar la edad de
    las personas que solicitan trabajo, pero cuando se les realiza la
    entrevista sólo se les pregunta el año en que nacieron. Realice el
    diagrama de flujo y pseudocódigo que representen el algoritmo para
    solucionar este problema  
"""

import datetime
año_nacimiento= int(input("Ingrese el año de nacimiento:"))
año_actual= datetime.date.today().year  #datetime.date.today().year sirve para determinar el año actual
edad= año_actual - año_nacimiento
print(f"La edad de la persona es: {edad} años")