""" Ejercicio 2.5

    Se tiene el nombre y la edad de tres personas.Se desea saber el nombre y la
    edad de la persona de menor edad.Realice un pseudocódigo.
"""
print("~~~Ingrese el nombre y la edad de las 3 personas~~~")
nombre1= input("Nombre: ").capitalize()
edad1= int(input("Edad: "))
print("~~~~~~~~~~~~~~~~~~~~~")
nombre2= input("Nombre: ").capitalize()
edad2= int(input("Edad: "))
print("~~~~~~~~~~~~~~~~~~~~~")
nombre3= input("Nombre: ").capitalize()
edad3= int(input("Edad: "))
print("~~~~~~~~~~~~~~~~~~~~~")

if edad1<edad2 and edad1<edad3:
    persona_menor= nombre1
    edad_menor= edad1
elif edad2<edad1 and edad2<edad3:
    persona_menor=nombre2
    edad_menor= edad2
else:
    persona_menor=nombre3
    edad_menor= edad3

print(f"La persona más joven es: {persona_menor} con {edad_menor} años") 