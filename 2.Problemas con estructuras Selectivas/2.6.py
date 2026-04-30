""" Ejercicio 2.6

    Realice el pseudocódigo que muestre el algoritmo para determinar el costo y
    el descuento que tendra un artículo. Considere que si su precio es mayor o igual
    a $200 se le aplica un descuento de 15%, y si su precio es mayor a $100 pero menor a $200,
    el descuento es de 12%, y si es menor a $100, solo 10%. 
"""
precio= float(input("ingrese el precio del artículo: $ "))
if precio>=200:
    descuento= "15%"
    total= precio - (precio * 0.15)
elif precio>100 and precio<200:
    descuento= "12%"
    total= precio - (precio * 0.12)
else:
    descuento= "10%"
    total= precio - (precio * 0.10)

print(f"El precio del articulo es: ${precio}, aplica un descuento del {descuento}")
print(f"~~~ Total a pagar: ${total:.2f} ~~~")    