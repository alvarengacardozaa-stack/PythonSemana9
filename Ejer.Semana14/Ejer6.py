## Ejercicio n° 6:
# Crear un programa que genere 10 números aleatorios, los guarde en
# un arreglo y mediante una función indique cuántos son mayores a 50.

import random


def contarmayores50(lista):
    contador = 0
    for n in lista:
        if n > 50:
            contador += 1
    return contador


aleatorios = [random.randint(1, 100) for _ in range(10)]
print(f"Lista: {aleatorios}")
print(f"Cantidad de números mayores a 50: {contarmayores50(aleatorios)}")
