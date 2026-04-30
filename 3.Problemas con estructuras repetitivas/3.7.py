"""
    Ejercicio 4.2 con a) ciclo"repite" y b) ciclo "desde"
"""

#Parte a (Ciclo repite) While

M= int(input("Filas Matriz A: "))
N= int(input("Columnas Matriz A: "))
P= int(input("Filas Matriz B: "))
Q= int(input("Columnas Matriz B: "))

if N!= P:
    print("No se pueden multiplicar las matrices")
else:
    A=[]
    i= 0
    while i<M:
        fila=[]
        j=0
        while j<N:
            valor= int(input(f"A[{i}][{j}]: "))
            fila.append(valor)
            j+=1
        A.append(fila)
        i+= 1
    
    B=[]
    i= 0
    while i<P:
        fila=[]
        j=0
        while j<Q:
            valor= int(input(f"B[{i}][{j}]: "))
            fila.append(valor)
            j+=1
        B.append(fila)
        i+= 1
    print("\nResultado:")

    i= 0
    while i<M:
        j=0
        while j<Q:
            suma= 0
            k= 0
            while k<N:
                suma= suma + A[i][k] * B[k][j]
                k+=1
            print(suma,end= " ")
            j+=1
        print()
        i+= 1

print("-"*30)
#Parte b (Ciclo desde) for

M= int(input("Filas Matriz A: "))
N= int(input("Columnas Matriz A: "))
P= int(input("Filas Matriz B: "))
Q= int(input("Columnas Matriz B: "))

if N!=P:
    print("No se pueden multiplicar las matrices")
else:
    A=[]

    for i in range(M):
        fila=[]
        for j in range(N):
            valor= int(input(f"A[{i}][{j}]: "))
            fila.append(valor)
        A.append(fila)
    
    B=[]

    for i in range(P):
        fila=[]
        for j in range(Q):
            valor= int(input(f"B[{i}][{j}]: "))
            fila.append(valor)
        B.append(fila)

    print("\nResultado:")

    for i in range(M):
        for j in range(Q):
            suma=0
            for k in range(N):
                suma= suma + A[i][k] * B[k][j]
            print(suma,end=" ")
        print()