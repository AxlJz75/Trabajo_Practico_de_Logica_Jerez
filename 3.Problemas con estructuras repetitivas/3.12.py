""" Ejercicio 3.12

    Se desea saber el total de una caja registradora de un almacén,se conoce el número
    de billetes y monedas, asi como su valor.Realice una algoritmo para determinar el total    
"""

n_denominaciones= int(input("Cuántas denominaciones distintas hay (Billetes y monedas): "))
total_caja= 0

for i in range(1, n_denominaciones + 1):
    valor= float(input(f"Valor de la denominación #{i} (ej. $100, $20, $0,50): $"))
    cantidad= int(input("¿Cuántas unidades hay de esa denominación?: "))
    total_caja= total_caja + (valor * cantidad)

print(("-")*30)
print(f"El total de dinero en la caja es: ${total_caja:.2f}")