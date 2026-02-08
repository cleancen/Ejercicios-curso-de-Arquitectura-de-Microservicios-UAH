def interfaz():
    #defino la funcion interfaz para mostrar el menu y pedir al usuario los datos necesarios para asignar un servidor segun su ID
    
    print ("\nBienvenido a la interfaz de asignacion de servidores, por favor ingrese el ID para ser asignado a un servidor")
    ID = input("Ingrese el ID: ")
    if int(ID) % 2 == 0:
        print("\n servidor A" )
    elif int(ID) % 2 != 0:
        print("\n servidor B")
   #si el ID es par, asigno el servidor A, si es impar, asigno el servidor B      
if __name__ == "__main__":
    interfaz()