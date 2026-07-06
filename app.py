import modulo
 
 
def leer_opcion():
    """Solicita una opción del menú y valida que sea un entero entre 1 y 7."""
    try:
        opcion = int(input("Seleccione una opción: "))
        if opcion < 1 or opcion > 7:
            print("Debe seleccionar una opción válida")
            return None
        return opcion
    except ValueError:
        print("Debe seleccionar una opción válida")
        return None
 
 
def leer_entero(mensaje):
    """Solicita un entero al usuario, manejando la excepción de conversión.
    Retorna el entero o None si la entrada no es válida."""
    try:
        return int(input(mensaje))
    except ValueError:
        print("Debe ingresar un número entero válido")
        return None
 
 
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por categoría")
    print("2. Buscar productos por rango de precio")
    print("3. Actualizar precio")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Mostrar productos")
    print("7. Salir")
    print("===================================")
 
 
def opcion_stock_categoria(productos, inventario):
    categoria = input("Ingrese la categoría: ")
    modulo.stock_categoria(categoria, productos, inventario)
 
 
def opcion_buscar_precio(productos, inventario):
    precio_min = leer_entero("Ingrese precio mínimo: ")
    if precio_min is None:
        return
    precio_max = leer_entero("Ingrese precio máximo: ")
    if precio_max is None:
        return
    if precio_min > precio_max:
        print("El precio mínimo no puede ser mayor que el precio máximo")
        return
    modulo.buscar_precio(precio_min, precio_max, productos, inventario)
 
 
def opcion_actualizar_precio(productos):
    continuar = "s"
    while continuar.lower() == "s":
        codigo = input("Ingrese el código del producto: ")
        if not modulo.buscar_codigo(codigo, productos):
            print("Código inexistente")
        else:
            nuevo_precio = leer_entero("Ingrese el nuevo precio: ")
            if nuevo_precio is None or nuevo_precio <= 0:
                print("El precio debe ser un entero mayor que cero")
            else:
                modulo.actualizar_precio(codigo, nuevo_precio, productos)
                print("Precio actualizado correctamente")
        continuar = input("¿Desea actualizar otro precio? (s/n): ")
 
 
def opcion_agregar_producto(productos, inventario):
    codigo = input("Ingrese el código del producto: ")
    while not modulo.validar_codigo(codigo, productos):
        print("Código inválido o ya existente. Intente nuevamente.")
        codigo = input("Ingrese el código del producto: ")
 
    nombre = input("Ingrese el nombre del producto: ")
    while not modulo.validar_nombre(nombre):
        print("El nombre no puede estar vacío. Intente nuevamente.")
        nombre = input("Ingrese el nombre del producto: ")
 
    categoria = input("Ingrese la categoría del producto: ")
    while not modulo.validar_categoria(categoria):
        print("La categoría no puede estar vacía. Intente nuevamente.")
        categoria = input("Ingrese la categoría del producto: ")
 
    precio = leer_entero("Ingrese el precio del producto: ")
    while precio is None or not modulo.validar_precio(precio):
        print("El precio debe ser un entero mayor que cero.")
        precio = leer_entero("Ingrese el precio del producto: ")
 
    disponible = input("¿Producto disponible? (s/n): ")
    while not modulo.validar_disponible(disponible):
        print("Debe ingresar 's' o 'n'.")
        disponible = input("¿Producto disponible? (s/n): ")
 
    stock = leer_entero("Ingrese el stock: ")
    while stock is None or not modulo.validar_stock(stock):
        print("El stock debe ser un entero mayor o igual a cero.")
        stock = leer_entero("Ingrese el stock: ")
 
    vendidos = leer_entero("Ingrese la cantidad vendida: ")
    while vendidos is None or not modulo.validar_vendidos(vendidos):
        print("La cantidad vendida debe ser un entero mayor o igual a cero.")
        vendidos = leer_entero("Ingrese la cantidad vendida: ")
 
    agregado = modulo.agregar_producto(codigo, nombre, categoria, precio,
                                        disponible, stock, vendidos,
                                        productos, inventario)
    if agregado:
        print("Producto agregado correctamente")
    else:
        print("El código ya existe")
 
 
def opcion_eliminar_producto(productos, inventario):
    codigo = input("Ingrese el código del producto a eliminar: ")
    if modulo.eliminar_producto(codigo, productos, inventario):
        print("Producto eliminado correctamente")
    else:
        print("Código inexistente")
 
 
def main():
    # Los diccionarios se crean únicamente aquí y se envían como
    # parámetros a todas las funciones que los necesiten.
    productos = {
        "P101": ["Cuaderno", "Papelería", 2490, True],
        "P102": ["Lápiz", "Papelería", 590, True],
        "P103": ["Botella", "Accesorios", 6990, False],
        "P104": ["Mochila", "Accesorios", 24990, True],
    }
 
    inventario = {
        "P101": [30, 15],
        "P102": [120, 50],
        "P103": [0, 10],
        "P104": [8, 25],
    }
 
    while True:
        mostrar_menu()
        opcion = leer_opcion()
 
        if opcion is None:
            continue
        elif opcion == 1:
            opcion_stock_categoria(productos, inventario)
        elif opcion == 2:
            opcion_buscar_precio(productos, inventario)
        elif opcion == 3:
            opcion_actualizar_precio(productos)
        elif opcion == 4:
            opcion_agregar_producto(productos, inventario)
        elif opcion == 5:
            opcion_eliminar_producto(productos, inventario)
        elif opcion == 6:
            modulo.mostrar_productos(productos, inventario)
        elif opcion == 7:
            print("¡Hasta luego!")
            break
 
 
if __name__ == "__main__":
    main()