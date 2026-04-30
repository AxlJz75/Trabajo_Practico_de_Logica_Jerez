import numpy as np

F, C= 12, 19 #Cambiar para reducir el tamaño de la matriz
matriz= np.zeros((F, C))

print("Ingrese los valores de la matriz:")
for i in range(F):
    for j in range(C):
        matriz[i, j]= float(input(f"Valor en [{i}][{j}]: "))

matriz[matriz<0]= 0

print("Matriz Procesada (Sin negativos):")
print(matriz)