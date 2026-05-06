## Ejercicio n° 10:
# Diseñar un programa que permita ingresar 6 números en un arreglo y mediante
# una función ordenarlos de menor a mayor usando ciclos e instrucciones condicionales.


def ordenarlista(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                # Intercambio
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


entrada = []
for i in range(6):
    numeros = int(input(f"Ingrese número {i+1}: "))
    entrada.append(numeros)

print(f"Lista ordenada: {ordenarlista(entrada)}")
