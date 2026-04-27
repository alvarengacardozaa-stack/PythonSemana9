## Ejercicio n° 5: Validación de contraseña.

# Con while, pide una contraseña hasta que sea correcta.
# Usa if para verificar si coincide.
# Después, usa for para mostrar cuántos intentos fallidos hubo.

correcta = "321"
intentos_fallidos = []

while True:
    password = input("Ingrese la contraseña: ")
    if password == correcta:
        print("Acceso concedido.")
        break
    else:
        intentos_fallidos.append("Error")

print(f"Fallos Totales:")
for i in range(len(intentos_fallidos)):
    print(f"Intento fallido {i + 1}")
