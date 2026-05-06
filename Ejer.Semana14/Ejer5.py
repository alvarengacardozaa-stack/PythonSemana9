## Ejercicio n° 5:
# Diseñar una función que reciba un arreglo de números y retorne un nuevo
# arreglo solo con los números positivos usando un bucle y condicionales.


def solopositivos(arreglo):
    positivos = []
    for n in arreglo:
        if n > 0:
            positivos.append(n)
    return positivos


print(solopositivos([-17, 12, -8, 4, 0, 25, -73, -50, 81, 43]))
