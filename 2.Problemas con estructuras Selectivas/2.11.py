""" Ejercicio 11

    Se les dará un bono por antigüedad a los empleados de una tienda. Si tienen un año,
    se les dará $100;si tienen 2 años, $200, y así suscesivamente hasta los 5 años. Para
    los que tengan más de 5 años, el bono será de $1000. Realice un algoritmo que permita
    determinar el bono que recibirá un trabajador. 
"""

antiguedad=int(input("Ingrese los años de antigüedad: "))

if antiguedad== int("1"):
    bono= 100
elif antiguedad== int("2"):
    bono= 200
elif antiguedad== int("3"):
    bono= 300
elif antiguedad== int("4"):
    bono= 400
elif antiguedad== int("5"):
    bono= 500
else:
    bono= 1000

if antiguedad>=1:
    print(f"Al empleado le corresponde un bono de: ${bono}")
else:
    print("No se le otorgara el bono")