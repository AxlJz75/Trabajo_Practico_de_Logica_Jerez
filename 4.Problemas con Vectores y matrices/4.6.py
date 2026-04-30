import numpy as np

nombres= np.empty(10, dtype=object)
edades= np.empty(10,dtype= int)

for i in range(10):
    print(f"Datos del alumno {i+1}: ")
    nombres [i]= input("Nombre: ").upper()
    edades [i]= int(input("Edad: "))
indice_mayor= np.argmax(edades)

print("-"*30)
print(f"El alumno con la edad mayor es: {nombres[indice_mayor]}")
print(f"Tiene {edades[indice_mayor]} años")
print("-"*30)

print(nombres)
print(edades)
