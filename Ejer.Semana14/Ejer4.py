## Ejercicio n° 4:
# Elaborar un programa que llene un arreglo con 8 números ingresados
# por el usuario y, mediante una función, determine cuál es el número mayor.


def obtenermayor(lista):
    mayor = lista[0]
    for numero in lista:
        if numero > mayor:
            mayor = numero
    return mayor


datos = []
for i in range(8):
    n = int(input(f"Ingrese número {i+1}: "))
    datos.append(n)

print(f"El número mayor es: {obtenermayor(datos)}")
