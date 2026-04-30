""" Ejercicio 3.15

    Realice un algoritmo que determine el sueldo semanal de N trabajadores considerando que
    se les descuenta 5% de su sueldo si ganan entre 0 y 150 pesos. Se les descuenta 7% si
    ganan más de 150 pero meno de 300, y 9% si ganan más de 300 pero menos de 450. Los datos son
    horas trabajadas, sueldo por hora y nombre de cada trabajador
"""
n_trabajadores= int(input("Número de trabajadores: "))
for i in range(1, n_trabajadores + 1):
    nombre= input(f"\nNombre del trabajador {i}: ").capitalize()
    horas= float(input(f"Horas trabajadas por {nombre}: "))
    pago_hora= float(input(f"Sueldo por hora de {nombre}: $"))

    sueldo_bruto= horas* pago_hora
    if sueldo_bruto>=0 and sueldo_bruto<=150:
        descuento= sueldo_bruto * 0.05
    elif sueldo_bruto>150 and sueldo_bruto<=300:
        descuento= sueldo_bruto * 0.07
    elif sueldo_bruto>300 and sueldo_bruto<450:
        descuento= sueldo_bruto * 0.09
    else:
        descuento= 0
    
    sueldo_neto= sueldo_bruto - descuento
    print(("-")* 30)
    print(f"~~~ Trabajador {nombre} ~~~")
    print(f"Sueldo Bruto: ${sueldo_bruto:.2f}")
    print(f"Descuento aplicado: ${descuento:.2f}")
    print(f"Sueldo neto a pagar: ${sueldo_neto:.2f}")
    print(("-")*30)