## Ejercicio n° 10: Suma acumulativa con límite.

# Con while, pide números hasta que la suma supere 100.
# Usa if para ignorar números negativos.
# Luego usa for para mostrar todos los números válidos ingresados.

numeros_validos = []
suma = 0

while suma <= 100:
    n = int(input(f"Suma actual {suma}. Ingrese número: "))
    if n >= 0:
        suma += n
        numeros_validos.append(n)
    else:
        print("Negativo ignorado.")

print("Números que formaron la suma:")
for n in numeros_validos:
    print(n)
