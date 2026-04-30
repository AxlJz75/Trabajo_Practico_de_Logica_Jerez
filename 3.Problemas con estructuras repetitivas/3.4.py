""" Ejercicio 3.4

    Una compañía fabrica focos de colores(Verdes, blancos y rojos). Se Desea contabilizar
    de un lote de N focos, el número de focos de cada color que hay en una existencia. Desarrolle
    un algoritmo para determinar esto.
"""

n= int(input("Ingrese la cantidad de focos: "))
f_verde= 0
f_blanco= 0
f_rojo= 0

for i in range(1, n+1):
    foco= input(f"Color de foco {i} (verde, blanco o rojo): ").lower()
    if foco== "verde":
        f_verde= f_verde + 1
    elif foco== "blanco":
        f_blanco= f_blanco +1
    elif foco== "rojo":
        f_rojo= f_rojo + 1
    else:
        print("*No hay focos de ese color*")

print(("-") *30)
print("Resultados:")
print(f"Focos Verdes: {f_verde} \nFocos Blancos: {f_blanco} \nFocos Rojos: {f_rojo}")