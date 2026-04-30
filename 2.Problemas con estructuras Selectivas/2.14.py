""" Ejercicio 2.14

    Realice un algoritmo que, con base en una calificación proporcionada (0-10), indique
    con letra la calificación que le corresponde:10 es "A" ; 9 es "B" ; 8 es "C" ; 7 y 6 son "D";
    y de 5 a 0 son "F".  
"""

calificacion= int(input("Ingrese la calificación del alumno: "))

if calificacion in range (0, 11):
    if calificacion== 10:
        print(f"El alumno saco un {calificacion}, por lo tanto obtuvo una ¨A¨ ")
    elif calificacion== 9:
        print(f"El alumno saco un {calificacion}, por lo tanto obtuvo una ¨B¨ ")
    elif calificacion== 8:
        print(f"El alumno saco un {calificacion}, por lo tanto obtuvo una ¨C¨ ")
    elif calificacion== 7 or calificacion== 6:
        print(f"El alumno saco un {calificacion}, por lo tanto obtuvo una ¨D¨ ") 
    else:
        print(f"El alumno saco un {calificacion}, por lo tanto obtuvo una ¨F¨ ")
else:
    print("El numero ingresado no es valido")