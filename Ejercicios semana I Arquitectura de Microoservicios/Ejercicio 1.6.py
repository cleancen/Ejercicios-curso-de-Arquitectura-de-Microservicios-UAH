from re import match
from unittest import case
#defino la funcion sumar para calcular la suma de dos numeros y retornar el resultado
def sumar (a, b):
    resultado = a + b
    return resultado

#defino la funcion multiplicar para calcular la multiplicacion de dos numeros y retornar el resultado
def multiplicar (a, b):
    resultado = a * b
    return resultado


#defino la funcion interfaz para mostrar el menu y pedir al usuario los datos necesarios para calcular el costo total del traslado segun el vehiculo seleccionado y la distancia a recorrer, ademas de validar que los datos ingresados sean correctos
def interfaz ():
    print("\nBienvenido a la interfaz de calculo de traslados, vehiculos disponibles: Pickup, gandola y mudanza")
    vehiculo = input("Ingrese el tipo de vehiculo que desea usar: ")

#pido al usuario que ingrese la distancia a recorrer y valido que sea un numero positivo, si no lo es, muestro un mensaje de error y salgo de la funcion 
    try:
        distancia = float(input("Ingrese la distancia a recorrer en km: "))
        if distancia < 0:
            print("\nIngrese una distancia válida")
            return
    except ValueError:
        print("\nPor favor ingrese un número válido para la distancia.")
        return
    #segun el vehiculo seleccionado, asigno el precio base correspondiente, si el vehiculo no es valido, muestro un mensaje de error y salgo de la funcion
    match vehiculo.lower():
        case "pickup":
            precio_base = 6.00
        case "gandola":
            precio_base = 7.00
        case "mudanza":
            precio_base = 10.00
            pass
        case _:
            print("\nVehiculo no disponible, por favor ingrese un vehiculo válido")
   
   #calculo la tarifa por distancia y el total a pagar utilizando las funciones sumar y multiplicar definidas anteriormente 
    tarifakm = 1.50
    tarifa_base = multiplicar(distancia, tarifakm)
    total = sumar(precio_base, tarifa_base)
    
    #imprimo el reporte con los datos del servicio y el total a pagar
    print("\n--- Reporte  ---")
    print("servicio asignado: ", vehiculo)
    print("distancia a recorrer: ", distancia, "km")
    print("tarifa base: $", precio_base)
    print("costo por distancia: $", tarifa_base, "a $1.50/km")
    print("---------------------------------")
    print("total a pagar: $", f"{total:.2f}")
    print("---------------------------------")
    
if __name__ == "__main__":
    interfaz()