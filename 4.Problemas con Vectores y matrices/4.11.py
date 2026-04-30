import numpy as np

def llenar_matriz(nombre, n):
    print(f"\nLlenando {nombre} ({n} x {n}):")
    m= np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            m[i, j]= float(input(f"Posición [{i}][{j}]: "))
    return m
dim= 12 #Cambiar para reducir el tamaño de la matriz
m1= llenar_matriz("Matriz A", dim)
m2= llenar_matriz("Matriz B", dim)

if np.array_equal(np.diag(m1), np.diag(m2)):
    print("\nLas diagonales principales son iguales.")
else:
    print("\nLas diagonales principales son diferentes.")