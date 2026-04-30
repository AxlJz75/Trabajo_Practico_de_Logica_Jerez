""" Ejercicio 3.21

    Realice un algoritmo para determinar qué cantidad de dinero hay en un monedero. Considerando
    que se tienen monedas de diez,cinco y un peso y billetes de diez veinte y cincuenta pesos.
"""
denominaciones= [50, 20, 10, 5, 1]
total_monedero= 0

print("~~~ Contador de Dinero ~~~")

for valor in denominaciones:
    tipo= "billetes" if valor>=20 else "monedas"

    cantidad=int(input(f"¿Cuántos {tipo} de ${valor} tienes?: "))

    total_monedero= total_monedero + (cantidad*valor)

print(f"El total acumulado es: ${total_monedero}")