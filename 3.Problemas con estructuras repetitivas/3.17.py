""" Ejercicio 3.17

    Realice un algoritmo para obtener la tabla de multiplicar de un entero K comenzado desde 1
"""
k= int(input("¿De qué número desea ver la tabla de multiplicar?: "))
print(f"\n~~~ Tabla del {k} ~~~")
print("-"* 30)
for i in range(1, 11):
    resultado= k * i
    print(f"{k} x {i} = {resultado} ")