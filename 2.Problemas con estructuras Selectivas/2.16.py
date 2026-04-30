"""Ejercicio 2.16

    El secretario de educación ha decidido otorgar un bono por desempeño a todos
    los profesores con base en la puntuacion siguiente:
    Puntos                  Premio
    0-100   ----------> 1 salario
    101-150 ----------> 2 salarios minimos
    151 o mas --------> 3 salarios minimos
"""

salario_minimo= float(input("Ingrese el salario minimo actual: $"))
puntos= int(input("Ingrese la puntuación del profesor: "))

if puntos >= 0 and puntos<= 100:
    bono= salario_minimo
elif puntos >= 101 and puntos <=150:
    bono= salario_minimo * 2
elif puntos>= 151:
    bono= salario_minimo * 3
else:
    bono= 0

print(f"El monto por desempeño es de: ${bono}")