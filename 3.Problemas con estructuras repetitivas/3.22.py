""" Ejercicio 3.22

    El banco "Bandido de peluche" desea calcular para cada uno de sus N clientes su saldo
    actual, su pago mínimo y su pago para no generar intereses. Además, quiere calcular el monto
    de lo que ganó por concepto interés con los clientes morosos. Los datos que se conocen de cada
    cliente son: saldo anterior, monto de las compras que realizó y pago que depositó en el corte
    anterior. Para calcular el pago mínimo se considera 15% del saldo actual y el pago para no
    generar intereses corresponde a 85% del saldo actual, considerando que el saldo actual debe incluir
    12% de los intereses causados por no realizar el pago mínimo y $200 de multa por el mismo motivo.
"""

n_clientes= int(input("¿Cuántos clientes desea procesar?: "))
ganancia_intereses_total= 0

for i in range(1, n_clientes + 1):
    print(f"\n Datos del cliente {i}")

    saldo_anterior= float(input("Saldo anterior del cliente: "))
    monto_compras= float(input("Monto de compras realizadas: "))
    pago_depositado= float(input(" Pago depositado en el corte anterior: "))

    pago_minimo_requerido= saldo_anterior * 0.15
    interes_por_mora= 0
    multa= 0

    if pago_depositado<pago_minimo_requerido:
        interes_por_mora= saldo_anterior * 0.12
        multa= 200
        ganancia_intereses_total= ganancia_intereses_total + interes_por_mora
        print("Cliente Moroso: Se aplico 12% de interés y $200 de multa.")
    else:
        print("Cliente al día: Sin cargos adicionales.")

    saldo_actual= (saldo_anterior - pago_depositado) + monto_compras + interes_por_mora + multa

    pago_minimo_nuevo= saldo_actual * 0.15
    pago_para_no_intereses= saldo_actual * 0.85

    print(f"Saldo actual: ${saldo_actual:.2f}")
    print(f"Pago mínimo sugerido: ${pago_minimo_nuevo:.2f}")
    print(f"Pago para no generar intereses(85%): ${pago_para_no_intereses:.2f}")

print("-"*45)
print(f"Resumen bancario: Ganancia por moros: ${ganancia_intereses_total:.2f}")
print("-"*45)
