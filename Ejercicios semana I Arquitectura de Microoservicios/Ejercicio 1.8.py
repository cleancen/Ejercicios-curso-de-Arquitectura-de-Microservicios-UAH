#defino el dataset con las temperaturas en grados Celsius
set_de_datos = [10.0, 20.4, 15.6, 8.2, 12.5]

#imprimo el dataset original en grados Celsius
print("\n Dataset original:", set_de_datos)

#utilizo una lista por comprension para convertir cada temperatura de Celsius a Fahrenheit utilizando la formula F = C * 1.8 + 32
list_comprehension = [c * 1.8 + 32 for c in set_de_datos]
fahrenheit = list_comprehension
print("\n Dataset en Fahrenheit:", fahrenheit)