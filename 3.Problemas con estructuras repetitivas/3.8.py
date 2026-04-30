""" Ejercicio 3.8

    Realice un algoritmo para determinar cuánto pagará una persona que adquiere N artículos,
    los cuales están de promoción. Considere que si su precio es mayor o igual a $200 se le
    aplica un descuento de 15%, y si su precio es mayor a $100 pero menor a $200, el descuento
    es de 12%; de lo contrario, solo se le aplica 10%. Se debe saber cuál es el costo y el descuento
    que tendrá cada uno de los articulos y finalmente cuánto se pagará por todos los articulos obtenidos.
"""
n="si"
articulo= "si"
total= 0
cantidad= 0
print("~~~ Articulos en Promoción ~~~")
while articulo=="si":
    producto= float(input(f"Ingrese el precio del articulo {cantidad + 1}: $"))
    if producto>=200:
        cantidad= cantidad + 1
        descuento= "15%"
        precio_descuento= producto - (producto * 0.15)
        print(f"Precio: ${producto} \nDescuento: {descuento} \nDescuento aplicado: ${precio_descuento}")
        total= total + precio_descuento
    elif producto>100 and producto<200:
        cantidad= cantidad + 1
        descuento= "12%"
        precio_descuento= producto - (producto * 0.12)
        print(f"Precio: ${producto} \nDescuento: {descuento} \total: ${precio_descuento}")
        total= total + precio_descuento
    else:
        cantidad= cantidad + 1
        descuento= "10%" 
        precio_descuento = producto - (producto * 0.10)
        print(f"Precio: ${producto} \nDescuento: {descuento} \ntotal: ${precio_descuento}")
        total= total + precio_descuento

    articulo= input("\nDesea ingresar otro Articulo (si / no): ") 

print(("-")* 30)
print("~~~ Ticket ~~~")
print(f"Articulos: {cantidad} \nTotal: ${total:.2f}")