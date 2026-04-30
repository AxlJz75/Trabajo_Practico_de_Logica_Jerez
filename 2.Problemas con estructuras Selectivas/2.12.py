""" Ejercicio 2.12 
    
    Realice un algoritmo que permita determinar el sueldo semanal de un trabajador
    con base en las horas trabajadas y el pago por hora, considerando que a partir de
    la hora numero 41 y hasta la 45, cada hora se le paga doble, dela 46 a la 50, el triple
    y que trabajar más de 50 horas no esta permitido.
"""
import sys


horas_trabajadas= float(input("Ingrese las horas trabajadas: "))

if horas_trabajadas<50:
    pago_hora= float(input("Ingrese el pago por hora trabajada: $"))
    if horas_trabajadas<41:
        sueldo_semanal= horas_trabajadas * pago_hora
    elif horas_trabajadas>=41 and horas_trabajadas<=45:
                        #Horas normales    +    Horas excedentes dobles
        sueldo_semanal= (40 * pago_hora) + ((horas_trabajadas - 40) * (pago_hora * 2))
    else: #Horas mayores a 45
                        #Horas normales  +  Horas excedentes dobles +  Horas excedentes triples
        sueldo_semanal= (40 * pago_hora) + ((5 * pago_hora) *2 ) + ((horas_trabajadas - 45)* (pago_hora*3))
else:
    print("Error: No se permite trabajar mas de 50 horas")
    sys.exit()


print(f"El sueldo semanal es: ${sueldo_semanal:.2f}")