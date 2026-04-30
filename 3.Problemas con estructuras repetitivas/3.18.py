""" Ejercicio 3.18

    En 1961, una persona vendió las tierras de su abuelo al gobierno por la cantidad de $1500. Suponga
    que esta persona ha colocado el dinero en una cuenta de ahorros que paga 15% anual. ¿Cuánto vale
    ahora su inversion? P(1+i)n
"""
principal= 1500
tasa= 0.15
año_inicial= 1961
año_actual= 2026
n_años= año_actual - año_inicial

valor_final= principal * (1 + tasa)**n_años
print("-"*30)
print(f"Inversion inicial (1961): ${principal}")
print(f"Años transcurridos: {n_años}")
print(f"Valor de la inversión en: {año_actual}: ${valor_final:.2f}") 