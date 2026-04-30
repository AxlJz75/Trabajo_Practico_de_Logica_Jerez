""" Ejercicio 19
    Realice un pseudocódigo que represente el algoritmo para
    determinar el promedio que obtendrá un alumno considerando
    que realiza tres exámenes, de los cuales el primero y el segundo
    tienen una pondereación de 25% , mientras que el tercero de 50%. 
"""
nota1= float(input("Ingrese la nota del primer examen: "))
nota2= float(input("Ingrese la nota del primer examen: "))
nota3= float(input("Ingrese la nota del primer examen: "))

promedio= (nota1 * 0.25) + (nota2 * 0.25) + (nota3 * 0.50)
print(f"El promedio final del alumno es: {promedio:.2f}")