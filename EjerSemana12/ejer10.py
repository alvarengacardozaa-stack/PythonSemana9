## Ejercicio 10:

# Pide usuario y contraseña. Si ambos coinciden con valores predefinidos,
# muestra "Acceso permitido", de lo contrario "Acceso denegado".

# Valores guardados

USUARIO_REAL = "Pat"
CLAVE_REAL = "016002"

user = input("Usuario: ")
password = input("Contraseña: ")

if user == USUARIO_REAL and password == CLAVE_REAL:
    print("Acceso permitido")
else:
    print("Acceso denegado")
