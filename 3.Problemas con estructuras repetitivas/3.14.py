""" Ejercicio 3.14

    Realice un algoritmo para leer las calificaciones de N alumnos y determine el número 
    de aprobados y desaprobados:

"""
aprobados= 0
desaprobados= 0
alumno= 0
continuar= "si"

print("~~~ Calificaciones de los Alumnos ~~~")
while continuar== "si":
    calificacion= float(input(f"Ingrese la calificacion del alumno {alumno + 1}: "))
    alumno= alumno +1
    if calificacion>=6 and calificacion<=10:
        print("Aprobado\n")
        aprobados= aprobados + 1
    elif calificacion<6 and calificacion>=0:
        print("Desaprobado\n")
        desaprobados= desaprobados + 1
    else:
        print("Error no se contara")

    continuar= input("Desea agregar otro alumno: (si / no): ").lower()

print(("-")*30)
print(f"Alumnos Aprobados: {aprobados}")
print(f"Alumnos Desaprobados: {desaprobados}")