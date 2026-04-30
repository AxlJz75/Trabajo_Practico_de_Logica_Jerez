""" Ejercicio 3.5

    Se requiere un algoritmo para determinar cuánto ahorrará en pesos una persona diariamente, y
    en un año, si ahorra $3 el primero de enero, $9 el dos de enero, $27 el 3 de enero y asi
    sucesivamente todo el año.   
"""
ahorro_dia= 3
total= 0

for i in range(1, 366):
    print(f"Dia {i}: {ahorro_dia} ")
    total= total + ahorro_dia
    ahorro_dia= ahorro_dia * 3

    ahorro_pesos= total/100

print(f"Total ahorrado: ${ahorro_pesos:,.2f}")
