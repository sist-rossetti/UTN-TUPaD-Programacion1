nombre = ""
while True:
    nombre = input("Ingrese su nombre: ")
    if nombre.isalpha() and len(nombre) > 0:
        break
    else:
        print("Error: ingrese solo letras.")
        
# Productos
while True:
    cantidad_str = input("Ingrese cantidad de productos: ")
    if cantidad_str.isdigit():
        # Entra como texto desde el input, entonces si es número lo paso a int.
        cantidad = int(cantidad_str)
        #Me aseguro de que no esté vacío
        if cantidad > 0:
            break
        else:
            print("Error: ingrese un número mayor que 0.")
    else:
        print("Error: ingrese un número válido.")
print(f"Cantidad guardada: {cantidad}")


# Sumamos descuentos
con_descuento = 0
sin_descuento = 0

# Listas para guardar precios y descuentos
precios = []
descuentos = []

#Pedir precios
for i in range(cantidad):
    numero_producto = i + 1 # Recorro los productos y sumo en cada vurlta

    # Pide los precios
    while True:
        precio_str = input(f"Ingrese el precio del producto {numero_producto}: ")
        if precio_str.isdigit():
            precio = int(precio_str) #paso de float a entero si aplica.
            break 
        else:
            print("Error: ingrese un número válido.")
    print(f"Precio guardado: {precio}")
    precios.append(precio)
    
# Pregunta si hay descuentos
for i in range(cantidad):
    numero_producto = i + 1

    while True:
        descuento = input(f"Producto {numero_producto} - Descuento (S/N): ")
        # Lower convierte todo a minúscula para que cualquier opción sea correcta en mayúscula o minúscula.
        descuento = descuento.lower()
        if descuento == "s" or descuento == "n":
            break
        else:
            print("Error: ingrese 's' o 'n'.")
    
    descuentos.append(descuento)

# Guarda descuentos
for i in range(cantidad):
    numero_producto = i + 1
    precio = precios[i]
    descuento = descuentos[i]
    
    sin_descuento += precio
    # Aplica el descuento del 10% a los productos con "s"
    if descuento == "s":
        descuento_valor = precio * 0.10
        precio_final = precio - descuento_valor
    else:
        precio_final = precio

    con_descuento += precio_final
    
# Calculo el ahorro total
ahorro = sin_descuento - con_descuento
promedio = con_descuento / cantidad

# Mostramos los resultados
print("\n=== RESUMEN DE COMPRA ===")
print(f"\nCliente: {nombre}")
print(f"Cantidad de productos: {cantidad}\n")
# Muestra cada producto con su precio y descuento
for i in range(cantidad):
    numero_producto = i + 1
    print(f"Producto {numero_producto} - Precio: {precios[i]} Descuento (S/N): {descuentos[i]}")

print(f"\nTotal sin descuentos: ${sin_descuento}")
print(f"Total con descuentos: ${con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")