""" Ejercicio 2.17

        Realice un algoritmo que permita determinar que paquete se puede comprar una
    persona con el dinero que recibirá en diciembre, considerando lo siguiente
        *Paquete A: Si recibe $50,000 o más se comprará una televisión, un modular, tres pares
    de zapatos, cinco camisas y cinco pantalones.
        *Paquete B: Si recibe menos de $50,000 pero mas (o igual) de $20,000, se comprará una
    grabadora, tres pares de zapatos, cinco camisas y cinco pantalones.
        *Paquete C: Si recibe menos de $20,000 pero más (o igual) de $10,000 , se comprará dos
    pares de zapatos, tres camisas y tres pantalones.
        *paquete D: Si recibe menos de $10,000 ,se tendrá que conformar con un par de zapatos,
    dos camisas y dos pantalones.   
"""

dinero= float(input("Ingrese el dinero que recibirá en diciembre: "))

if dinero >= 50000:
    paquete= "Paquete A: Television, modular, tres pares de zapatos, cinco camisas y cinco pantalones."
elif dinero < 50000 and dinero >=20000:
    paquete= "Paquete B: Grabadora, tres pares de zapatos, cinco camisas y cinco pantalones."
elif dinero < 20000 and dinero >= 10000:
    paquete= "Paquete C: Dos pares de zapatos, tres camisas y tres pantalones."
else:
    paquete= "Paquete D: Par de zapatos, dos camisas y dos pantalones."

print(f"Usted puede comprar el {paquete}")