""" Ejercicio 3.1

    Un profesor tiene un salario inicial de $1500, y recibe un incremento de 10% anual
    durante 6 años. ¿Cuál es su salario al cabo de 6 años? ¿Qué salario ha recibido en cada
    uno de los 6 años?
"""
salario= 1500
incremento= 0.10
total_acumulado=0
print(("-")*30)
print("Salario inicial: $1500")
for año in range(1, 7):
    salario= salario + (salario * incremento)
    print(f"Año: {año}: ${salario:.2f} ")
    total_acumulado= total_acumulado + salario
print(f"Salario tras 6 años: ${total_acumulado:.2f}")
print(("-")*30)