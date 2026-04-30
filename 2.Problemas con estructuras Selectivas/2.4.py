""" Ejercicio 2.4

    El dueño de un estacionamiento requiere un pseudocódigo que le permita
    determinar cuánto debe cobrar por el uso del estacionamiento a sus clientes.
    Las tarifas que se tienen son las siguientes
        Las dos primeras horas a $5.00 c/u
        Las siguientes tres a $4.00 c/u
        Las cinco siguientes a $3.00 c/u
        Despues de diez horas el costo por cada una es de $2.00 
"""
horas= int(input("Ingrese la cantidad de horas: "))
total= 0

if horas <= 2:
    total= horas * 5
elif horas<=5:
    total= (2 * 5) + (horas-2) *4
elif horas<=10:
    total=(2 * 5) + (3 * 4) + (horas-5) * 3
else:
    total= (2 * 5) + (3 * 4) + (5 * 3) + (horas - 10) * 2

print(f"El total a pagar es: ${total:.2f}")