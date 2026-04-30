""" Ejercicio 2.8

        Cierta empresa proporciona un bono mensual a sus trabajadores, el cual puede
    ser por su antiguedad o bien por el monto de su sueldo (el que sea mayor), de
    la siguiente forma:
        Cuando la antigüedad es mayor a 2 años pero menor a 5, se otorga 20% de su sueldo;
    cuando es de 5 años o más, 30%. Ahora bien, el bono por concepto de sueldo, si éste es
    menor a $1000, se da 25% de este, cuando éste es mayor a $1000, pero menor o igual a $3500,
    se otorga 15% de su sueldo, para más de $3500, 10%. realice el algoritmo correspondiente para
    calcular los dos tipos de bono, asignando el mayor, y representelo en un pseudocódigo.
"""
antiguedad= int(input("Ingrese la antigüedad: "))
sueldo= float(input("Ingrese su sueldo: $ "))
#Bono por antiguedad
if antiguedad>2 and antiguedad<5:
    bono_antiguedad= sueldo * 0.20
elif antiguedad >=5:
    bono_antiguedad= sueldo* 0.30
else:
    bono_antiguedad= 0
#Bono por sueldo
if sueldo <= 1000:
    bono_sueldo= sueldo * 0.25
elif sueldo>1000 and sueldo <=3500:
    bono_sueldo= sueldo* 0.15
else:
    bono_sueldo= sueldo * 0.10

bono_final=max(bono_antiguedad , bono_sueldo)
print(f"Bono asignado: ${bono_final:.2f}")