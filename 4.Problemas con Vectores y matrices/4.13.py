import numpy as np

n=100

print("~~~ Sistema de Calificaciones ~~~")
opcion=input("¿Desea ingresar 100 notas manualmente? (s/n): ").lower()

if opcion== 's':
    calificaciones= np.array([float(input(f"Nota estudiante {i+1}: "))for i in range(n)])
else:
    print("Generando 100 notas aleatorias")
    calificaciones= np.random.uniform(0, 10, size=n)

promedio=np.mean(calificaciones)

estudiantes_arriba= np.count_nonzero(calificaciones> promedio)

print("\nResultados:")
print(f"Promedio del grupo: {promedio:.2f}")
print(f"Estudiantes con calificación arriba del promedio: {estudiantes_arriba}")