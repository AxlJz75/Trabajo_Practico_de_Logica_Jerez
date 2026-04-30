""" Ejercicio 2.20
        Realice un algoritmo para resolver el siguiente problema: Una fábrica de pantalones
    desea calcular cuál es el precio final de venta y cuánto ganará por los N pantalones
    que produzca con el corte de alguno de sus modelos, para esto se cuenta con la
    siguiente información:
        A. Tiene dos modelos A y B, tallas 30,32 y 36 para ambos modelos.
        B. Para el modelo A se utiliza 1.50m de tela , y para el B 1.80.
        C. Al modelo A se le carga 80% del costo de la tela, por mano de obra. 
        Al modelo B se le carga 95% del costo de la tela, por el mismo concepto.
        D. A las tallas 32 y 36 se les carga 4% del costo generado por mano de obra
        y tela sin importar el modelo.
        E. Cuando se reliza el corte para fabricar una prenda sólo se hace de un solo
        modelo y una sola talla.
        F. Finalmente, a la suma de estos costos se les carga 30%, que representa
        la ganancia extra de la tienda. 
"""

modelo= str(input("Ingrese el modelo (A o B): ")).upper
talla= int(input("Ingrese la talla (30,32 o 36): "))
n_pantalones= int(input("Cantidad de pantalones a producir: "))
costo_tela_metro= float(input("Precio del metro de tela: $"))    

#B: Metros por modelo
if modelo== "A":
    metros_usados= 1.50
    mano_obra_porcentaje= 0.80
else:
    metros_usados= 1.80
    mano_obra_porcentaje= 0.95

#C: Calculo de tela y mano de obra 
costo_tela_total= metros_usados * costo_tela_metro
costo_mano_obra= costo_tela_total * mano_obra_porcentaje
subtotal= costo_tela_total + costo_mano_obra

#D: Cargo por talla(32 y 36 tienen 4% extra)
if talla == 32 or talla == 36:
    cargo_talla= subtotal * 0.04
else:
    cargo_talla= 0

costo_produccion_unidad= subtotal + cargo_talla 

#F: Ganancia de la tienda (30%)
ganancia_unidad= costo_produccion_unidad * 0.30
precio_final_unidad= costo_produccion_unidad * ganancia_unidad

#resultados totales
ganancia_total= ganancia_unidad * n_pantalones
venta_total= precio_final_unidad * n_pantalones

print(("-" * 30))
print(f"Precio de venta por pantalon: ${precio_final_unidad:.2f}")
print(f"Venta total por {n_pantalones} pantalones: ${venta_total:.2f}")
print(f"Ganancia extra para la tienda: ${ganancia_total:.2f}")
print(f"Ganancia total: {venta_total + ganancia_total:.2f}")
print(("-" * 30))