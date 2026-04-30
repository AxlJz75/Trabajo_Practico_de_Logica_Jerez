import numpy as np

n=10
vec_fila= np.zeros(n)
vec_columna= np.zeros(n)

print("~~~ Producto de Vectores ~~~")
for i in range(n):
    vec_fila[i]= float(input(f"Fila | Elemento {i+1}: "))
for i in range(n):
    vec_columna[i]= float(input(f"Columna | Elemento {i+1}: "))

resultado= np.dot(vec_fila, vec_columna)

print(f"El resultado del producto es: {resultado}")