## Ejercicio n° 5.

# Solicita dos números y una operación (+, -, *, /)
# y realiza el cálculo usando if, elif y else.

nunero1 = float(input("Primer número: "))
nuemro2 = float(input("Segundo número: "))
operacion = input("¿Qué operación quieres? (+, -, *, /): ")

if operacion == "+":
    print("Resultado:", nunero1 + nuemro2)
elif operacion == "-":
    print("Resultado:", nunero1 - nuemro2)
elif operacion == "*":
    print("Resultado:", nunero1 * nuemro2)
elif operacion == "/":
    print("Resultado:", nunero1 / nuemro2)
