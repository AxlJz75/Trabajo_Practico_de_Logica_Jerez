""" Ejercicio 3.19

    El gerente de una compañía automotriz desea determinar el impuesto que va a pagar por cada
    uno de los automóviles que posee, además del total que va a pagar por cada categoría y por
    todos los vehículos, basándose en la siguiente clasificación.
    *Los vehículos con clave 1 pagan 10% de su valor.
    *Los vehículos con clave 2 pagan 7% de su valor.
    Los vehículos con clave 3 pagan 5% de su valor. 
"""

n_autos= int(input("¿Cuántos autos posee la compañia?: "))
total_clave1= 0
total_clave2= 0
total_clave3=0

for i in range(1, n_autos + 1):
    print(f"\nAuto #{i}")
    costo= float(input("Costo del vehículo: $"))
    clave= int(input("Clave del auto (1, 2 o 3): "))

    if clave== 1:
        impuesto= costo * 0.10
        total_clave1 = total_clave1 + impuesto
    elif clave== 2:
        impuesto= costo * 0.07
        total_clave2 = total_clave2 + impuesto
    elif clave== 3:
        impuesto= costo * 0.05
        total_clave3 = total_clave3 + impuesto
    else:
        impuesto= 0
        print("Clave no válida. Impuesto calculado como $0.")
    
    total_general= total_clave1 + total_clave2 + total_clave3
    print(f"Impuesto por este auto: ${impuesto:.2f}")

print("Resumen total de Impuestos")
print("-"*30)
print(f"Total categoria 1: ${total_clave1:.2f}")
print(f"Total categoria 2: ${total_clave2:.2f}")
print(f"Total categoria 3: ${total_clave3:.2f}")
print("-"*30)
print(f"Total a pagar por todos los vehiculos: ${total_general}")
print("-"*30)