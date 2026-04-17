## Ejercicio n° 2.

# Solicita la edad de una persona y muestra si es menor de edad,
# mayor de edad o adulto mayor (60 o más).

edad = int(input("¿Cuántos años tienes? "))

if edad < 18:
    print("Eres menor de edad")
elif edad >= 60:
    print("Eres un adulto mayor")
else:
    print("Eres mayor de edad")
