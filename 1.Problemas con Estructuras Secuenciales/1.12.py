""" Ejercicio 12

    Realice un pseudocódigo que represente el algoritmo para determinar cuánto
    pagará finalmente una persona por un articulo equis, considereando que tiene
    un descuento de 20%, y debe pagar 15% de iva (debe mostrar el precio con
    descuento y el precio final)
"""

precio_articulo= float(input("Ingrese el precio del articulo: "))
descuento= precio_articulo*0.20
precio_descuento= precio_articulo-descuento
precio_Iva= precio_descuento*1.15

print(f"El precio con descuento es: ${precio_descuento}")
print(f"El precio final es: ${precio_Iva}")