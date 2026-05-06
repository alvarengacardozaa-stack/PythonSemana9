## Ejercicio n° 3:
# Crear una función que reciba un arreglo de notas y devuelva el promedio.
# Además, usando if, indicar si el grupo aprueba o reprueba.


def evaluargrupo(notas):
    promedio = sum(notas) / len(notas)
    if promedio >= 6.0:  # Suponiendo nota mínima de 6.0
        estado = "Aprobado"
    else:
        estado = "Reprobado"
    return promedio, estado


notasDegrupo = [7.9, 6.0, 8.0, 5.2, 9.8, 4.0, 6.3, 5.9, 3.6, 8.7]
promedios, estados = evaluargrupo(notasDegrupo)
print(f"Promedio: {promedios:.2f} - El grupo está: {estados}")
