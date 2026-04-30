import numpy as np
R= int(input("Número de renglones (filas): "))
C= int(input("Número de columnas: "))
matriz = np.zeros((R, C))

for i in range(R):
    for j in range(C):
        matriz[i, j]= float(input(f"Valor [{i}][{j}]: "))

vector_filas= np.sum(matriz, axis=1) #axis=1 suma filas
vector_columnas= np.sum(matriz, axis=0) #axis=0 suma columnas

print("\n Suma de cada renglón:", vector_filas)
print("\n Suma de cada columna:", vector_columnas)