## Ejercicio n° 1.

# Pide un número al usuario e indica si es positivo,
# negativo o cero usando if, elif y else.

numero = float(input("Escribe un número: "))

if numero > 0:
    print("Es positivo")
elif numero < 0:
    print("Es negativo")
else:
    print("El numero es cero")
