""" Ejercicio 2.21

    El banco "Bandido de peluche" desea calcular para uno de sus clientes el saldo actual,
    el pago mínimo y el pago para no generar intereses. Los datos que se conocen son: saldo
    anterior del cliente, monto de las compras que realizó y el pago que depositó en el corte
    anterior. Para calcular el pago mínimo se debe considerar 15% del saldo actual, y para no
    generar intereses corresponde 85% del saldo actual, considerando que este saldo debe incluir
    12% de los intereses cuasados por no realizar el pago mínimo y $200 por multa por el mismo motivo.
"""

saldo_anterior= float(input("Ingrese su saldo anterior: $"))
monto_compras= float(input("Monto de compras realizadas: $"))
pago_anterior= float(input("Pago depositado en el corte anterior: $"))

pago_minimo_anterior= saldo_anterior * 0.15

if pago_anterior< pago_minimo_anterior:
    intereses= saldo_anterior * 0.12
    multa= 200
else:
    intereses= 0
    multa= 0

saldo_actual= (saldo_anterior - pago_anterior) + monto_compras + intereses + multa

pago_minimo_nuevo= saldo_actual * 0.15
pago_sin_intereses= saldo_actual * 0.85

print(("-") *30)
print(f"Saldo actual: ${saldo_actual:.2f}")
print(f"Pago Mínimo: ${pago_minimo_nuevo:.2f}")
print(f"Pago para no generar intereses: ${pago_sin_intereses:.2f}")

if multa>0:
    print(f"Aviso: Se incluyeron ${multa} de multa e intereses por falta de pago,")

print(("-") *30)
    