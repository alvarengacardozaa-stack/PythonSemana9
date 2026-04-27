## Ejercicio n° 9: Juego de adivinar número.

# Genera un número secreto.
# Con while, permite intentos hasta acertar.
# Usa if para dar pistas (mayor o menor).
# Luego usa for para mostrar todos los intentos realizados.

import random

secreto = random.randint(1, 25)
intentos = []

while True:
    jugada = int(input("Adivina el número (1-25): "))
    intentos.append(jugada)

    if jugada == secreto:
        print("¡Ganaste!")
        break
    elif jugada < secreto:
        print("Es mayor.")
    else:
        print("Es menor.")

print("Tus intentos fueron:")
for i in intentos:
    print(i)
