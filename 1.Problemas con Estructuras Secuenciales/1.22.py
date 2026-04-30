""" Ejercicio 22

    El hotel "Cama Arena" requiere determinar lo que le debe cobrar a un huésped
    por su estancia en una de sus habitaciones. Realice el pseudocódigo que represente
    el algoritmo para determinar el cobro
"""
dias= int(input("Ingrese la cantidad de dias que se hospedó el huésped: "))
costo_dia= float(input("Ingrese el costo por día de hospedaje: "))
total= float(dias * costo_dia)
print(f"El total que debera pagar el huesped es: ${total:.2f}")