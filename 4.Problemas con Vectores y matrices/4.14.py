import numpy as np
n=100
print("~~~ Calculo de Magnitud de un Vector ~~~")
opcion= input("¿Desea ingresar 100 elementos manualmente? (s/n): ").lower()

if opcion== 's':
    elementos= np.array([float(input(f"Elemento {i+1}: ")) for i in range(n)])
    print(elementos)
else:
    print("Generando Vector Aleatorio")
    elementos= np.random.randint(1, 10, size=n)
    print(elementos)

magnitud=np.linalg.norm(elementos)

print(f"\nEl vector tiene una magnitud de: {magnitud:.4f}")