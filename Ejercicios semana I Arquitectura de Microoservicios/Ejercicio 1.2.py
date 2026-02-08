
def interfaz():
    
    #defino la funcion interfaz para mostrar el menu y pedir al usuario los datos necesarios para calcular el margen de ganancia, ademas de validar que los datos ingresados sean numericos y no vacios
    print("\nBienvenido a la interfaz de usuario, por favor diga su nombre y su cargo")
    nombre = input("Ingrese su nombre: ")
    cargo = input("Ingrese su cargo: ") 
    if not nombre or not cargo:
        print("\nEl nombre y el cargo no pueden estar vacíos, por favor ingrese los datos nuevamente")
        return interfaz()
    
     #valido que el nombre y el cargo no sean vacios, si lo son, muestro un mensaje de error y vuelvo a pedir los datos, si no lo son, muestro un mensaje de acceso concedido al sistema de acuerdo al cargo del usuario   
    if nombre and cargo:
        print(f"\nAcceso concedido {nombre}, al sistema de {cargo}")
            
if __name__ == "__main__":
    interfaz()