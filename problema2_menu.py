
# PROBLEMA 2: PROMOCIONES EN UN MENU DE RESTAURANTE

# Matriz con los productos del restaurante
productos = [
    ["Hamburguesa", "Comidas", 18000],
    ["Pizza personal", "Comidas", 22000],
    ["Gaseosa", "Bebidas", 12000],
    ["Jugo natural", "Bebidas", 8000],
    ["Ensalada", "Saludable", 15000],
    ["Limonada", "Bebidas", 14000]
]

# Datos de la promocion
categoria_objetivo = "Bebidas"
umbral = 10000
porcentaje_descuento = 0.15


# Funcion para calcular el precio final
def calcular_precio_final(categoria, precio_base):

    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * porcentaje_descuento
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# Mostrar el informe de promociones
print("==============================================")
print("          MENU DEL RESTAURANTE")
print("==============================================")
print("Categoria con promocion:", categoria_objetivo)
print("Descuento aplicado: 15%")
print(f"Precio minimo: ${umbral:,.2f}")
print("----------------------------------------------")

# Recorrer la matriz de productos
for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Calcular el precio final
    precio_final = calcular_precio_final(categoria, precio_base)

    # Mostrar informacion del producto
    print("Producto:", nombre)
    print("Categoria:", categoria)
    print(f"Precio base: ${precio_base:,.2f}")
    print(f"Precio final: ${precio_final:,.2f}")

    # Verificar si se aplico la promocion
    if precio_final < precio_base:
        print("Promocion aplicada: Si")
    else:
        print("Promocion aplicada: No")

    print("----------------------------------------------")

print("Fin del informe.")
print("==============================================")

