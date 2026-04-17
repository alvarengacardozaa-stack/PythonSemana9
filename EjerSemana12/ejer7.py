## Ejercicio n° 7.

# Solicita el monto de una compra y aplica:
# Más de 100: 20% de descuento
# Entre 50 y 100: 10% de descuento
# Menos de 50: sin descuento

tuCompra = float(input("¿Cuánto gastaste? "))

if tuCompra > 100:
    total = tuCompra * 0.80  # 20% de descuento
    print("¡Tienes 20% de descuento :o! Pagas:", total)
elif tuCompra >= 50:
    total = tuCompra * 0.90  # 10% de descuento
    print("Tienes 10% de descuento :). Pagas:", total)
else:
    print("Sin descuento >:(. Pagas: ", tuCompra)

# Aqui solo se benefician a los que compranmás.
