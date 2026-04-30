import numpy as np
n= int(input("Tamaño de la matriz cuadrada: "))
m=n

matriz= np.random.randint(1, 10, (m , n))

suma_diagonal= np.trace(matriz)

print(f"Matriz:\n {matriz}")
print(f"Suma de la diagonal principal: {suma_diagonal}")