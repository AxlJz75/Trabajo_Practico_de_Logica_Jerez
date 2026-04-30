dias= int(input("Ingrese la cantidad de días: "))
gasto_hotel= float(input("Ingrese el gasto diario del hotel: "))
gasto_comida= float(input("Ingrese el gasto diario de la comida: "))
otros_gastos= 100

total_hotel= gasto_hotel * dias
total_comida= gasto_comida * dias
total_otros_gastos= otros_gastos * dias
monto_cheque= total_hotel + total_comida + total_otros_gastos

print("Desglose del monto ")
print(f"El costo del hotel por días: ${total_hotel}")
print(f"El costo de la comida por días: ${total_comida}")
print(f"El costo de los otros gastos por días: ${total_otros_gastos}")
print(f"El monto total del cheque es: ${monto_cheque}")