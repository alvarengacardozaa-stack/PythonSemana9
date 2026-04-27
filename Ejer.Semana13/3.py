## Ejercicio n° 3: Tabla de multiplicar filtrada.

# Pide un número.
# Con for, genera su tabla del 1 al 10.
# Usa if para mostrar solo resultados mayores a 20.
# Repite con while hasta que el usuario escriba -1.

while True:
    tabla = int(input("¿Qué tabla desea ver? (-1 para salir): "))
    if tabla == -1:
        break

    print(f"Resultados mayores a 20 de la tabla del {tabla}:")
    for i in range(1, 11):
        resultado = tabla * i
        if resultado > 20:
            print(f"{tabla} x {i} = {resultado}")
