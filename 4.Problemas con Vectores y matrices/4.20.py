import numpy as np

matriz= np.zeros((5, 5))
print("~~~ Ejercicio 4.20: Producto de la Diagonal ~~~")

for i in range(5):
    for j in range(5):
        matriz[i, j] = float(input(f"Ingrese valor para la posición [{i}][{j}]: "))

diagonal=np.diag(matriz)
producto_total= np.prod(diagonal)
print("\nMatriz")
print(matriz)

print("-"* 30)
print(f"Los elementos de la diagonal son: {diagonal}")
print(f"El resultado de multiplicar la diagonal es: {producto_total}")