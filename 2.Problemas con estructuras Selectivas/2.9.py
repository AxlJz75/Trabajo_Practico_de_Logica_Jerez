""" Ejercicio 2.9

    Una compañia de seguros para autos ofrece dos tipos de póliza: Cobertura
    amplia (A) y daños a terceros (B). Para el plan A, la cuota base es de $1200,y
    para el B, de $950. A ambos planes se les carga 10% del costo si la persona que
    conduce tiene por hábito beber alcohol, 5% si utiliza lentes , 5% si padece alguna
    enfermedad -Como deficiencia cardiaca o diabetes-, y si tiene más de 40 años, se le
    carga 20%, de lo contrario sólo 10%. Todos estos cargos se realizan sobre el costo base.
    Realice el algoritmo que permita determinar cuánto le cuesta a una persona contratar una póliza.   
"""
import sys

print("~~~ Sistema de cotización de Pólizas ~~~")
tipo_poliza= input("Tipo de póliza (A / B): ").upper()
if tipo_poliza == "A" or tipo_poliza == "B":
    edad= int(input("Edad del conductor: "))
    alcohol= input("¿Bebe alcohol frecuentemente? (si / no ): ").lower()
    lentes= input("¿Usa lentes al conducir? (si / no): ").lower()
    enfermedad= input("¿Padece deficiencia cardiaca o diabetes? (si / no): ").lower()
else:
    print("El valor ingresado no es valido")
    sys.exit()  #Sirve para forzar la ejecución del algoritmo
#Cuota base
if tipo_poliza == "A":
    costo_base= 1200
else:
    costo_base= 950

#Cargos adicionales
porcentaje_total= 0
if alcohol== "si":
    porcentaje_total= porcentaje_total + 0.10
if lentes== "si":
    porcentaje_total= porcentaje_total + 0.05
if enfermedad== "si":
    porcentaje_total= porcentaje_total + 0.05

if edad>40:
    porcentaje_total= porcentaje_total + 0.20
else:
    porcentaje_total= porcentaje_total + 0.10

monto_adicional=costo_base * porcentaje_total
total= costo_base + monto_adicional

print("-" *30)
print("RESUMEN DE CUENTA")
print(f"Costo base plan {tipo_poliza}: ${costo_base}")
print(f"Cargos extra: {porcentaje_total*100:.0f}% \nMonto adicional: ${monto_adicional:.2f}")
print(f"Total a pagar: ${total}")
print("-" *30)