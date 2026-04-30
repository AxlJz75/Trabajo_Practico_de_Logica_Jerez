""" 
    Ejercicio 4.1 con a) ciclo"repite" y b) ciclo "desde"  
"""
#Parte a (Ciclo repite) While
print("~~~ Parte a ~~~")

M= int(input("filas: "))
N= int(input("Columnas: "))
matriz= []
i= 0

while i< M:
    fila= []
    j= 0
    while j < N:
        fila.append(int(input("valor: ")))
        j += 1
    matriz.append(fila)
    i+=1

print("\nTranspuesta")

i=0
while i < N:
    j= 0
    while j< M:
        print(matriz[j][i], end=" ")
        j+=1
    print()
    i += 1

#Parte b (Ciclo desde) for
print("-"*30)
print("~~~ Parte b ~~~")
M= int(input("Filas: "))
N= int(input("Columnas: "))

matriz= []

for i in range(M):
    fila= []
    for J in range(N):
        fila.append(int(input("Valor: ")))
    matriz.append(fila)
print("\nTranspuesta")

for i in range(N):
    for j in range(M):
        print(matriz[j][i], end=" ")
    print()
