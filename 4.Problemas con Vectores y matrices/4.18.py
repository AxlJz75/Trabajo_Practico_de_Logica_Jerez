import numpy as np

matriz = np.zeros((6, 8))
print("Ingrese los datos de la matriz 6x8 (Incluir un numero negativo):")
for i in range(6):
    for j in range(8):
        matriz [i, j] = float(input(f"Posición [{i}][{j}]: "))

filas, columnas= np.where(matriz<0)

if len(filas)> 0:
    print(f"\nElemento negativo encontrado: Fila {filas[0]}, Columna {columnas[0]}")
else:
    print("\nNo se ingresaron números negativos.")
