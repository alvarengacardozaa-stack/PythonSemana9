## Ejercicio n° 7:
# Desarrollar una función que reciba un arreglo de edades y determine
# cuántas personas son mayores de edad utilizando if y un ciclo.


def contaradultos(edades):
    adultos = 0
    for edad in edades:
        if edad >= 18:
            adultos += 1
    return adultos


listaedades = [12, 22, 18, 60, 7, 28, 35]
print(f"Personas mayores de edad: {contaradultos(listaedades)}")
