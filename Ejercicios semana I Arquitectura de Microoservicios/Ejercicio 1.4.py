import math

def potencia (a, b):
    resultado = math.pow (a, b)
    return resultado
#defino la funcion potencia para calcular el resultado de elevar un numero a otro, utilizando la funcion pow de la libreria math, y luego retorno el resultado

def division (a, b):
    if b == 0:
        return "Error: no se puede dividir por cero"
    resultado = a / b
    return resultado
#defino la funcion division para calcular el resultado de dividir un numero entre otro, validando que el divisor no sea cero para evitar errores, y luego retorno el resultado

def multiplicacion (a, b):
    resultado = a * b
    return resultado    
#defino la funcion multiplicacion para calcular el resultado de multiplicar dos numeros, y luego retorno el resultado

def suma(a, b):
    resultado = a + b
    return resultado    
#defino la funcion suma para calcular el resultado de sumar dos numeros, y luego retorno el resultado

def resta (a, b):
    resultado = a - b
    return resultado
#defino la funcion resta para calcular el resultado de restar un numero a otro, y luego retorno el resultado

def principal():
        num1, num2, num3 = 10.0, 2.0, 4.0
        print("\n--- Resultados de Operaciones Aritméticas ---")
        print(f"Si potenciamos{num1} elevado a {num2} obtenemos:  {potencia(num1, num2)}")
        print(f"Si dividimos {num1} entre {num1} obtenemos:      {division(num1, num1)}")
        print(f"Multiplicamos {num1} por {num3} obtenemos: {multiplicacion(num1, num3)}")
        print(f"Si sumammos {num1} mas {num2} obtenemos:          {suma(num1, num2)}")
        print(f"Si restamos {num1} menos {num3} obtenemos:         {resta(num1, num3)}")
#defino la funcion principal para ejecutar las operaciones aritmeticas utilizando los numeros definidos, y luego imprimo los resultados de cada operacion utilizando las funciones definidas anteriormente, mostrando un mensaje descriptivo para cada resultado
       
        resultado = num1 ** num2 + (num2 / (num3 * num2)) - (num1 - num1)
#calculo el resultado de la operacion aritmetica utilizando los numeros definidos y las operaciones de potencia, division, multiplicacion, suma y resta, siguiendo el orden de las operaciones, y luego imprimo el resultado final con un mensaje descriptivo        
        
        print(f"Si multiplicamos el resultado de la potencia por el resultado de la division y luego le restamos el resultado de la resta, obtenemos: {resultado}")

if __name__ == "__main__":
        principal()