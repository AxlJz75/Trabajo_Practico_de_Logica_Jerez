import numpy as np

matriz= np.zeros((5, 5))

print("~~~Conteo de pares e impares ~~~")

for i in range (5):
    for j in range(5):
        matriz[i, j]= int(input(f"Ingrese número entero para [{i}][{j}]: "))

es_par= (matriz % 2 == 0)
conteo_pares= np.count_nonzero(es_par)

es_impar= (matriz % 2 != 0)
conteo_impares= np.count_nonzero(es_impar)

print("-"* 30)
print(f"Total de números pares encontrados: {conteo_pares}")
print(f"Total de números impares encontrados: {conteo_impares}")
