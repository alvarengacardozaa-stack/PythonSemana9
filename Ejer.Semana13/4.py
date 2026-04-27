## Ejercicio n° 4: Suma de números impares.

# Con while, pide números hasta que se ingrese 0.
# Usa if para sumar solo los números impares.
# Luego usa for para imprimir cada número impar ingresado.

impares = []
suma = 0

while True:
    n = int(input("Ingrese un número (0 para finalizar): "))
    if n == 0:
        break

    if n % 2 != 0:
        suma += n
        impares.append(n)

print(f"\nLa suma total de los impares es: {suma}")

print("Lista de números impares:")
for num in impares:
    print(num)
