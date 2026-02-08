#defino la funcion interfaz para mostrar el menu y pedir al usuario los datos necesarios para procesar un pago segun el metodo seleccionado, ademas de validar que los datos ingresados sean correctos
def interfaz():
    print("Bienvenido al procesador de pagos, por favor eliga el que desea usar")
    print("1. Tarjeta")
    print("2. Pago movil")
    if not (opcion := input("Seleccione una opcion: ")) in ['1', '2']:
        print("\nOpcion no valida, por favor seleccione una opcion valida")
        return
    
  #segun la opcion seleccionada, pido los datos necesarios para procesar el pago y valido que sean correctos
    opcion = input("Seleccione una opcion: ")
    if opcion == '1':
        print("\nHa seleccionado el metodo de pago con tarjeta")
        print("Por favor ingrese los siguientes datos para procesar su pago")
        numero_tarjeta = input("ingrese los digitos correspondientes: ")
        if len(numero_tarjeta) != 16 or not numero_tarjeta.isdigit():
            print("\nIngrese un numero de tarjeta valido")
            return
        else: 
            print("\nPago procesado exitosamente con tarjeta")
    elif opcion == '2':
        print("\nHa seleccionado el metodo de pago movil")
        print("Por favor ingrese los siguientes datos para procesar su pago")
        numero_pago = input("ingrese los digitos correspondientes: ")
        if len(numero_pago) != 8 or not numero_pago.isdigit():
            print("\nIngrese un numero de telefono valido")
            return
        else:
            print("\nPago procesado exitosamente por pago movil")

if __name__ == "__main__":
    interfaz()