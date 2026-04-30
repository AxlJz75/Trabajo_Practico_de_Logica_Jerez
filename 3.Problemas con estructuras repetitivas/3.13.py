""" Ejercicio 3.13

    Un vendedor ha realizado N ventas y desea saber cuántas fueron por 10.000 o menos.
    cuantas fueron por más de 10.000 pero por menos de 20000, y cuánto fue el monto de
    las ventas de cada una y el monto global.
"""
n_ventas= int(input("Ingrese el número de ventas realizadas: "))

ventas_menores= 0
ventas_medias= 0
monto_global= 0

for i in range(1, n_ventas + 1):
    monto= float(input(f"Monto de venta{i}: $"))
    monto_global = monto_global + monto

    if monto<=10000:
        ventas_menores= ventas_menores + 1
    elif monto>10000 and monto<20000:
        ventas_medias= ventas_medias + 1

print(("-"*30))
print(f"Ventas de $10.000 o menos: {ventas_menores}")
print(f"Ventas entre $10.000 y $20.000: {ventas_medias}")
print(f"Monto global: ${monto_global:.2f}")