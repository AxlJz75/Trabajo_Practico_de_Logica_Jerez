import numpy as np

n= int(input("Ingrese el tamaño de la matriz cuadrada (N x N): "))
matriz= np.zeros((n, n))

print(f"Ingrese los elementos de la matriz {n} x {n}:")
for i in range(n):
    for j in range(n):
        matriz[i, j]= float(input(f"Elemento [{i}][{j}]: "))

es_diagonal= True

for i in range(n):
    for j in range(n):
        if i!= j and matriz[i, j] !=0:
            es_diagonal= False
            break
    if  not es_diagonal:
        break

print("\nMatriz ingresada:")
print(matriz)
print("-"*30)

if es_diagonal:
    print("La matriz es de tipo diagonal.")
else:
    print("La matriz No es de tipo diagonal(tiene elementos fuera de la diagonal que no son cero)")