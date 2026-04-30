""" Ejercicio 3.3

    Se requiere un algoritmo para determinar, de N cantidades, cuántas son cero, cuántas son
    menores a 0, y cuántas son mayores a cero.
"""

n= int(input("¿Cuántas cantidades vas a ingresar?: "))

ceros= 0
menores= 0
mayores= 0

for i in range(n):
    num= float(input(f"Ingrese el número {i+1}: "))
    if num== 0:
        ceros= ceros + 1
    elif num< 0:
        menores= menores + 1
    else:
        mayores= mayores + 1

print(("-")*30)
print(f"Resultados: \nCeros: {ceros} \nMenores a cero: {menores} \nMayores a cero: {mayores} ")
print(("-")*30)