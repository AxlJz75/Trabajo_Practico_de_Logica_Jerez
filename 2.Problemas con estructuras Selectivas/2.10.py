""" Ejercicio 2.10

    Represente un algoritmo para determinar a qué lugar podrá ir de vacaciones una persona,
    considerando que la línea de autobuses "La tortuga" cobra por kilómetro recorrido. Se
    debe considerar el costo del pasaje tanto de ida como de vuelta; los datos que se conocen
    y que son fijos son:
    Mexico,750km; P.V 800Km; Acapulco 1200km, y Cancún, 1800km. También se debe considerar la
    posibilidad de tener que quedarse en casa.  
"""
import sys

print("~~~~~~ Linea de autobuses La Tortuga ~~~~~~")
precio= float(input("Ingrese el precio por kilometro recorrido: $"))
print("Destinos: \n1: México 750km \n2: P.V 800Km \n3: Acapulco 1200Km \n4: Cancún 1800km \n5: Cancelar viaje ")
opcion= input("Seleccione el destino (1/5): ")
match opcion:
    case "1":
        destino= "México"
        km= 750
        boleto= (precio * km) * 2
    case "2":
        destino= "P.V"
        km= 800
        boleto= (precio * km) * 2
    case "3":
        destino= "Acapulco"
        km= 1200
        boleto= (precio * km) * 2
    case "4":
        destino= "Cancún"
        km= 1800
        boleto= (precio*km) * 2
    case "5":
        print("-"*30)
        print("El cliente decidió cancelar el viaje")
        print("-"*30)
    case _:
        print("-"*30)
        print("El valor ingresado no es valido")
        print("-"*30)

if opcion== "1" or opcion== "2" or opcion== "3" or opcion== "4":
    print("-" *30)
    print("~~~ Ticket ~~~")
    print(f"Destino: {destino}")
    print(f"Distancia: {km} kilometros")
    print(f"Boleto de ida y vuelta: ${boleto:.2f}")
    print("-" * 30)
else:
    sys.exit()