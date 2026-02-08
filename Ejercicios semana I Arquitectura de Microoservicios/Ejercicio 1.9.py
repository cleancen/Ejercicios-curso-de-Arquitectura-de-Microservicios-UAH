#defino la funcion vocales para pedir al usuario una palabra e identificar si contiene vocales
def vocales(): 
    palabra = input("Ingrese una palabra: ")
    vocales_encontradas = [letra for letra in palabra if letra.lower() in 'aeiou']
    if vocales_encontradas:
        print ("Aprobado")
    if not vocales_encontradas:
        print ("Negativo")

if __name__ == "__main__":
    vocales()