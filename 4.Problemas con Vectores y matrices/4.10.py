import numpy as np

def leer_vector(nombre, tam):
    print(f"\n Datos del {nombre}")
    datos = []

    for i in range(tam):
        v = float(input(f"Elemento {i+1}: "))
        datos.append(v)
    return np.array(datos)
N= 100
vec1 = leer_vector("Vector 1", N)
vec2 = leer_vector("Vector 2", N)

vec_resultado= vec1 + vec2

print("\nResultado de la suma:")
print(vec_resultado)