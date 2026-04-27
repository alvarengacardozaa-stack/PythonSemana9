## Ejercicio n° 7:  Promedio de notas.

# Con while, permite ingresar notas hasta que el usuario escriba -1.
# Usa if para ignorar notas inválidas (menores a 0 o mayores a 10).
# Luego usa for para recorrer las notas válidas y calcular el promedio.

notas = []
while True:
    nota = float(input("Ingrese nota (-1 para calcular): "))
    if nota == -1:
        break
    if nota >= 0 and nota <= 10:
        notas.append(nota)
    else:
        print("Nota inválida.")

if notas:
    suma = 0
    for n in notas:
        suma += n
    print(f"El promedio es: {suma / len(notas)}")
