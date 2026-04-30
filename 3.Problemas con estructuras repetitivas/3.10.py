""" Ejercicio 3.10

    Los directivos de equis escuela requieren determinar cuál es la edad promedio de
    cada uno de los M salones y cuál es la edad promedio de toda la escuela. Realice un
    algoritmo para determinar estos promedios.
"""

m_salones= int(input("Cantidad de salones: "))
suma_total_escuela= 0
total_alumnos_escuela= 0

for i in range(1, m_salones + 1):
    n_alumnos= int(input(f"¿Cuántos alumnos hay en el salon {i}?: "))
    suma_salon= 0

    for j in range (1, n_alumnos + 1):
        edad= int(input(f"Edad del alumno {j}: "))
        suma_salon= suma_salon + edad
    
    promedio_salon= suma_salon / n_alumnos
    print(f"Promedio del salon {i}: {promedio_salon:.2f} años\n")

    suma_total_escuela= suma_total_escuela + suma_salon
    total_alumnos_escuela= total_alumnos_escuela + n_alumnos

promedio_escuela= suma_total_escuela / total_alumnos_escuela
print(f"Promedio general de la escuela: {promedio_escuela:.2f} años")