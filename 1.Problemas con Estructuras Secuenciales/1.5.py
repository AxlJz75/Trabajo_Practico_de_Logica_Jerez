""" Ejercicio 1.5

    Pinturas "La brocha gorda" requiere determinar cuánto cobrar
    por trabajos de pintura. Considere que se cobrapor m2. Realice
    el pseudocódigo que representen el algoritmo que le permita ir
    generando presupuestos para cada cliente. 
"""

metros_cuadrados= float(input("Ingrese la cantidad de metros cuadrados a pintar: "))
precio_por_m2= float(input("ingrese el costo por metro cuadrado: "))

presupuesto= metros_cuadrados * precio_por_m2
print(f"El presupuesto para el cliente es: ${presupuesto}")