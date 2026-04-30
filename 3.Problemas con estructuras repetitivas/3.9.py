""" Ejercicio 3.9

    Un cliente de un banco deposita equis cantidad de pesos cada mes en una cuenta de ahorros.
    La cuenta percibe un interes fijo durante un año de 10% anual. Realice un algoritmo para
    determinar el total de la inversión final de cada año en los proximos n años
"""

n_años= int(input("A cuantos años desea proyectar su inversión: "))
deposito_mensual= float(input("Cuánto dinero depositara en un mes: $"))
ahorro_total=0
interes_anual= 0.10

print("~~~~~ Resultados de la inversion ~~~~~")
for año in range(1, n_años + 1):
    ahorro_del_año= deposito_mensual * 12
    ahorro_total= ahorro_total + ahorro_del_año

    interes_ganado= ahorro_total * interes_anual
    ahorro_total= ahorro_total + interes_ganado
    print(f"Año: {año} | ${ahorro_total:,.2f}")

print(("-")*30)
print(f"Total acumulado depues de {n_años} años: ${ahorro_total:,.2f}")