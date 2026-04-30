""" Ejercicio 2.7

        El presidente de la república ha decidido estimular a todos los estudiantes de una
    universidad mediante la asignación de becas mensuales, para esto se tomarán en consideración
    los siguientes criterios:
        Para alumnos mayores de 18 años con promedio mayor o igual a 9, la beca será de $2000.00;
    con promedio mayor o igual a 7.5 , de $1000.00; para los promedios menores de 7.5 pero mayores
    o iguales a 6.0 ,de $500.00; a los demás se les enviará una carta de invitación invitándolos a que
    estudien más en el próximo ciclo escolar.
        A los alumnos de 18 años o menores de esta edad, con promedios mayores o iguales a 9, se les dará
    $3000.00; con promedios menores a 9 pero mayores o iguales a 8, $2000; para los alumnos con promedios
    menores a 8 pero mayores o iguales a 6, se les dará $100.00, y a los alumnos que tengan promedios
    menores a 6 se les enviará una carta de invitación.

"""
edad= int(input("Ingrese la edad del estudiante: "))
promedio= float(input("ingrese el promedio del estudiante: "))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

#Grupo mayores de 18 años
if edad>18:
    if promedio >= 9:
        beca= 2000.00
    elif promedio>= 7.5:
        beca= 1000.00
    elif promedio < 7.5 and promedio >= 6:
        beca= 500.00
    else:
        beca= 0
else: #Estudiante de 18 años o menos
    if promedio>=9:
        beca= 3000.00
    elif promedio<9 and promedio>=8:
        beca= 2000.00
    elif promedio<8 and promedio >=6:
        beca= 100.00
    else:
        beca= 0

if beca>0:
    print(f"Felicidades, tu beca es de: ${beca}")
else:
    print("Lo sentimos, tu promedio no cumple con el requisito para solicitar la beca.\nTe invitamos a esforzarte más para el próximo ciclo escolar.")