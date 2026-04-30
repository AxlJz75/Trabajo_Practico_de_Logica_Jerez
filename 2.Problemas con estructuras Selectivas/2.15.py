""" Ejercicio 2.15

    Realice un algoritmo que, con base en un número proporcionado (1-7), indique el día de la semana
    que le corresponde (L-D).
"""

import sys


num= int(input("Ingrese un numero (1 al 7): "))

if num in range(1, 8):
    if num== 1:
        dia= "lunes"
    elif num== 2:
        dia= "Martes"
    elif num== 3:
        dia= "Miercoles"
    elif num== 4:
        dia= "Jueves"
    elif num== 5:
        dia= "Viernes"
    elif num== 6:
        dia= "Sabado"
    else:
        dia= "Domingo"
else:
    print("El numero ingresado no es valido")
    sys.exit()

print(f"El numero {num} corresponde al día {dia}.")