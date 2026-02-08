
#importo la libreria os para limpiar la pantalla despues de cada operacion
import os

#defino la funcion limpiar_pantalla para limpiar la pantalla despues de cada operacion y mejorar la legibilidad del menu
def limpiar_pantalla():
    clear = lambda: os.system('cls' if os.name == 'nt' else 'clear')
    clear()
    
 #defino la funcion restar para restar el costo de fabricacion al precio de venta y obtener el margen de ganancia   
def restar (a, b):
    resta = a - b
    return resta

#defino la funcion interfaz para mostrar el menu y pedir al usuario los datos necesarios para calcular el margen de ganancia, ademas de validar que los datos ingresados sean numericos y no vacios
def interfaz():
    
   #bucle infinito para mostrar el menu hasta que el usuario decida salir
  while True:
      print("\nBienvenido a la interfaz de calculo de margen de ganancia")
      print("1. Calcular margen de ganancia")
      print("2. Salir")
      
      #pido al usuario que seleccione una opcion y valido que sea una opcion valida, si no lo es, vuelvo a mostrar el menu
      opcion = input("Seleccione una opcion:")
      if opcion == '2':
          print("\n Gracias por usar la interfaz.")
          break
      
      #si la opcion es 1, pido al usuario que ingrese el precio de venta y el costo de fabricacion, valido que sean valores numericos y no vacios, si no lo son, vuelvo a pedir los datos, si lo son, calculo el margen de ganancia y lo muestro al usuario, luego espero a que el usuario presione Enter para continuar y limpio la pantalla para mostrar el menu nuevamente
      elif opcion == '1':
        try:
           precio_de_venta = float(input("Ingrese el precio de venta del producto: ")) 
           costo_de_fabricación = float(input("Ingrese el costo de fabricación del producto: "))
           resultado = restar(precio_de_venta, costo_de_fabricación)
           print(f"\nEl margen de ganancia es: {resultado}") 
        except ValueError:
            print("\nIngrese valores numéricos válidos")
            continue
        input("\nPresione Enter para continuar")
        limpiar_pantalla()
#si el usuario ingresa una opcion no valida, muestro un mensaje de error y vuelvo a mostrar el menu
if __name__ == "__main__":      
   interfaz()