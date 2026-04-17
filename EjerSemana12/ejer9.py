## Ejercicio n° 9.

# Solicita un año y determina si es bisiesto.

year = int(input("Dime un año: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Es bisiesto")
else:
    print("No es bisiesto")
