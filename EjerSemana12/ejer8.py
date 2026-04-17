## Ejercicio n° 8.
# Pide tres lados de un triángulo y determina si
# es equilátero, isósceles o escaleno.

a = input("Lado 1: ")
b = input("Lado 2: ")
c = input("Lado 3: ")

if a == b == c:
    print("Es Equilátero (todos iguales)")
elif a == b or b == c or a == c:
    print("Es Isósceles (dos iguales)")
else:
    print("Es Escaleno (todos diferentes)")
