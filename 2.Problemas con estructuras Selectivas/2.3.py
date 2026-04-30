"""Ejercicio 2.3

    El 14 de febrero una persona desea comprarle un regalo al ser querido que más
    aprecia en ese momento. Su dilema radica en que regalo puede hacerle. 
"""

presupuesto= float(input("Ingrese su presupuesto: $"))
if  presupuesto < 11:
    regalo= "Tarjeta"
elif presupuesto >= 11.00 and presupuesto < 101.00:
    regalo= "Chocolates"
elif presupuesto >= 101.00 and presupuesto < 251.00:
    regalo= "Flores"
else:
    regalo= "Anillo"

print(f"Con ${presupuesto} puedes comprar: {regalo}")