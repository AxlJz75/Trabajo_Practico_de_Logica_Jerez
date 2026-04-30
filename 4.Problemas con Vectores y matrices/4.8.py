import numpy as np

n= int(input("Ingrese el tamaño del vector: "))

datos= []
for i in range(n):
    val= float(input(f"Elementos [{i}]: "))
    datos.append(val)

v1= np.array(datos)
v2= np.empty_like(v1)

v2[0] = v1[-1]
v2[1:] = v1[:-1]

print(f"Vector original: {v1}")
print(f"vector rotado: {v2}")