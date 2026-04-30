""" Ejerciocio 2.2

    Realice un algoritmo para determinar el sueldo semanal de un trabajador con base en las
    horas trabajadas y el pago por hora, considerando que despues de las 40 horas cada hora
    se considera como excedente y se paga el doble.
"""
horas_trabajadas= int(input("Ingrese las horas trabajadas: "))
pago_hora= float(input("Ingrese el pago por horas trabajadas: "))

if horas_trabajadas<=40:
    print("~~No hizo horas extras~~")
    sueldo= horas_trabajadas * pago_hora
else:
    print("~~Hizo horas extras~~")
    horas_extra= horas_trabajadas - 40
    sueldo= (40 * pago_hora) + (horas_extra * pago_hora) * 2

print(f"El sueldo semanal es: ${sueldo:.2f}")