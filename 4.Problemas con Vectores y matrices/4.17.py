import numpy as np

num_choferes= 5
dias_semana= 6
nombres= []
horas_trabajadas= np.zeros((num_choferes , dias_semana))
sueldo_hora= np.zeros(num_choferes)

for i in range(num_choferes):
    nombres.append(input(f"\nNombre del Chofer {i+1}: "))
    sueldo_hora[i]= float(input(f"Sueldo por hora de {nombres[i]}: $"))
    for j in range(dias_semana):
        horas_trabajadas[i, j] = float(input(f"Horas día {j+1}: "))

total_horas_semanal= np.sum(horas_trabajadas, axis=1)
sueldo_semanal= total_horas_semanal * sueldo_hora
total_empresa= np.sum(sueldo_semanal)
indice_mas_lunes= np.argmax(horas_trabajadas[:, 0])

print("~~~ Reporte Semanal ~~~")
for i in range (num_choferes):
    print(f"{nombres[i]}: {total_horas_semanal[i]}hrs trabajadas | Sueldo: ${sueldo_semanal[i]}")

print("-"* 30)
print(f"Pago total de la empresa: ${total_empresa}")
print(f"El chofer con más horas el lunes es: {nombres[indice_mas_lunes]}")