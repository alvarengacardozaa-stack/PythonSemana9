## Ejercicio n° 1:
# Crear una función que reciba una lista de números y retorne la cantidad
# de números pares e impares utilizando un bucle y estructuras condicionales.


def contarparesimpares(lista):
    pares = 0
    impares = 0
    for num in lista:
        if num % 2 == 0:
            pares += 1
        else:
            impares += 1
    return pares, impares


numeros = [14, 7, 5, 22, 33, 6, 8, 77, 54, 36, 49, 83, 38]
p, i = contarparesimpares(numeros)
print(f"Pares: {p}, Impares: {i}")
