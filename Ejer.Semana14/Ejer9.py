## Ejercicio n° 9:
# Elaborar una función que reciba un arreglo de números y
# devuelva la suma total, pero solo sumando los números pares.


def sumapares(arreglo):
    suma = 0
    for n in arreglo:
        if n % 2 == 0:
            suma += n
    return suma


numerosvarios = [4, 12, 7, 22, 16, 6, 13]
print(f"La suma de los pares es: {sumapares(numerosvarios)}")
