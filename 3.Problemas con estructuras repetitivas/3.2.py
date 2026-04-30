""" Ejercicio 3.2
    "El náufrago satisfecho" ofrece hamburguesas sencillas (S), dobles (D) y triples (T),
    las cuales tienen un costo de $20, $25 y $28 respectivamente. La empresa acepta tarjetas
    de crédito con un cargo de 5% sobre la compra. Suponiendo que los clientes adquieren
    N hamburguesas, las cuales pueden ser de diferentes tipo, realice un algoritmo para determinar
    cuánto deben pagar.
"""
import sys

n= int(input("Ingrese la cantidad de hamburguesas que desea comprar: "))
total_compra= 0

for i in range(1, n + 1):
    print(f"~~~ Hamburguesa #{i} ~~~")
    print("S = Sencilla($20) | D= Doble ($25) | T= Triple ($28)")
    tipo= input("Seleccione el tipo: ").upper()

    if tipo== "S":
        total_compra= total_compra + 20
    elif tipo== "D":
        total_compra= total_compra + 25
    elif tipo== "T": 
        total_compra= total_compra + 28
    else:
        print("Tipo no válido: se contará como $0.")

tarjeta= input("\nDesea pagar con tarjeta(si / no): ").lower()
if tarjeta== "si":
    porcentaje= "5%"
    cargo= total_compra * 0.05
    total_final= total_compra + cargo
elif tarjeta== "no":
    porcentaje="0%"
    cargo= 0
    total_final=total_compra
else:
    print("Error al procesar el pago:")
    sys.exit()
    
print(("-"* 30))
print(f"Subtotal: ${total_compra}")
print(f"Cargo por tarjeta {porcentaje}: ${cargo:.2f}")
print(f"Total a pagar: ${total_final:.2f}")
print(("-")* 30)