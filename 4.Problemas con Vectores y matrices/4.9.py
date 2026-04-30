import numpy as np

filas, columnas= 15, 12
matriz= np.random.randint(-10, 50, (filas, columnas))
print(matriz)

menor= np.min(matriz)

suma_filas= np.sum(matriz [0:5,])

sub_matriz= matriz[:, 4:9]
negativos= np.count_nonzero(sub_matriz<0)

print(f"Menor elemento: {menor}")
print(f"Suma primeras 5 filas: {suma_filas}")
print(f"Negativos en columnas 5 a 9: {negativos} ")