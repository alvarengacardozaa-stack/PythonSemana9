## Ejercicio n° 8:
# Crear un programa que almacene 5 productos en un arreglo y mediante
# una función busque un producto específico ingresado por el usuario.


def buscarproducto(lista, objetivo):
    encontrado = False
    for p in lista:
        if p.lower() == objetivo.lower():
            encontrado = True
            break
    return encontrado


productos = ["Nintendo", "Mouse", "Ram", "Monitor", "Play 2"]
busqueda = input("Producto a buscar: ")

if buscarproducto(productos, busqueda):
    print("Producto encontrado en el inventario.")
else:
    print("El producto no existe.")
