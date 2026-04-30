""" Ejercicio 13

    Realice un pseudocódigo que represente el algoritmo para determinar cuánto
    dinero ahorra una persona en un año si considera que cada semana ahorra 15%
    de su sueldo(Considere cuatro semanas por mes y que no cambia el sueldo)
"""

sueldo_semanal= float(input("Ingrese el sueldo: "))
ahorro_semanal= sueldo_semanal * 0.15
ahorro_total= (ahorro_semanal*4) * 12
print(f"El ahorro por semana sera: ${ahorro_semanal}")
print(f"El ahorro total por un año sera: ${ahorro_total}")
