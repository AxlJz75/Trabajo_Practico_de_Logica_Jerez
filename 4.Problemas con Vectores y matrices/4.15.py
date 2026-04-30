import numpy as np

filas, columnas= 5, 6
matriz= np.zeros((filas, columnas))

print(f"~~~ Analisis de Matriz {filas} x {columnas} ~~~")

for i in range(filas):
    for j in range(columnas):
        matriz[i, j] = float(input(f"Ingrese valor para [{i}][{j}]: "))

total_negativos= np.count_nonzero(matriz<0)
diagonal=np.diagonal(matriz)
ceros_en_diagonal= np.count_nonzero(diagonal==0)

print("\n" +"="*30 )
print("Matriz ingresada:")
print(matriz)
print("-"*30)
print(f"Cantidad de elementos negativos: {total_negativos}")
print(f"Cantidad de ceros en la diagonal principal: {ceros_en_diagonal}")