def validar_codigo(codigo, productos):
    """Valida que el código no esté vacío/solo espacios y que no exista
    previamente en el diccionario productos (comparación case-insensitive)."""
    if codigo is None or codigo.strip() == "":
        return False
    for llave in productos:
        if llave.lower() == codigo.lower():
            return False
    return True
 
 
def validar_nombre(nombre):
    if nombre is None or nombre.strip() == "":
        return False
    return True
 
 
def validar_categoria(categoria):
    if categoria is None or categoria.strip() == "":
        return False
    return True
 
 
def validar_precio(precio):
    return isinstance(precio, int) and precio > 0
 
 
def validar_disponible(opcion):
    if opcion is None:
        return False
    return opcion.strip().lower() in ("s", "n")
 
 
def validar_stock(stock):
    return isinstance(stock, int) and stock >= 0
 
 
def validar_vendidos(vendidos):
    return isinstance(vendidos, int) and vendidos >= 0
 
 
# ---------------------------------------------------------------------
# Utilidad interna: obtener la llave "real" almacenada a partir de un
# código ingresado por el usuario (comparación case-insensitive)
# ---------------------------------------------------------------------
 
def _llave_real(codigo, diccionario):
    for llave in diccionario:
        if llave.lower() == codigo.lower():
            return llave
    return None
 
 
# ---------------------------------------------------------------------
# Opción 3 — Actualizar precio
# ---------------------------------------------------------------------
 
def buscar_codigo(codigo, productos):
    """Retorna True si el código existe en productos (case-insensitive)."""
    return _llave_real(codigo, productos) is not None
 
 
def actualizar_precio(codigo, nuevo_precio, productos):
    """Actualiza el precio del producto si el código existe.
    Retorna True/False."""
    llave = _llave_real(codigo, productos)
    if llave is None:
        return False
    productos[llave][2] = nuevo_precio
    return True
 
 
# ---------------------------------------------------------------------
# Opción 4 — Agregar producto
# ---------------------------------------------------------------------
 
def agregar_producto(codigo, nombre, categoria, precio, disponible,
                      stock, vendidos, productos, inventario):
    """Agrega un nuevo producto a ambos diccionarios.
    Retorna True si fue agregado, False si el código ya existe."""
    if not validar_codigo(codigo, productos):
        return False
 
    disponible_bool = disponible.strip().lower() == "s"
    productos[codigo] = [nombre, categoria, precio, disponible_bool]
    inventario[codigo] = [stock, vendidos]
    return True
 
 
# ---------------------------------------------------------------------
# Opción 5 — Eliminar producto
# ---------------------------------------------------------------------
 
def eliminar_producto(codigo, productos, inventario):
    """Elimina el producto de ambos diccionarios. Retorna True/False."""
    llave = _llave_real(codigo, productos)
    if llave is None:
        return False
    del productos[llave]
    if llave in inventario:
        del inventario[llave]
    return True
 
 
# ---------------------------------------------------------------------
# Opción 1 — Stock por categoría
# ---------------------------------------------------------------------
 
def stock_categoria(categoria, productos, inventario):
    """Calcula y muestra en pantalla el stock total de una categoría
    (búsqueda case-insensitive). No retorna valores."""
    total = 0
    encontrado = False
    for codigo, datos in productos.items():
        if datos[1].lower() == categoria.lower():
            encontrado = True
            total += inventario[codigo][0]
 
    if encontrado:
        print(f"\nStock total para la categoría '{categoria}': {total}")
    else:
        print(f"\nNo se encontraron productos en la categoría '{categoria}'.")
 
 
# ---------------------------------------------------------------------
# Opción 2 — Buscar por rango de precio
# ---------------------------------------------------------------------
 
def buscar_precio(precio_min, precio_max, productos, inventario):
    """Muestra en pantalla los productos con stock > 0 cuyo precio esté
    entre precio_min y precio_max, ordenados alfabéticamente por nombre,
    en formato Nombre--Código."""
    resultados = []
    for codigo, datos in productos.items():
        nombre, precio = datos[0], datos[2]
        stock = inventario[codigo][0]
        if precio_min <= precio <= precio_max and stock > 0:
            resultados.append((nombre, codigo))
 
    if not resultados:
        print("\nNo se encontraron productos en ese rango de precio con stock disponible.")
        return
 
    resultados.sort(key=lambda item: item[0].lower())
    print()
    for nombre, codigo in resultados:
        print(f"{nombre}--{codigo}")
 
 
# ---------------------------------------------------------------------
# Opción 6 — Mostrar productos
# ---------------------------------------------------------------------
 
def mostrar_productos(productos, inventario):
    """Muestra en pantalla el detalle completo de todos los productos."""
    if not productos:
        print("\nNo hay productos registrados.")
        return
 
    print()
    for codigo, datos in productos.items():
        nombre, categoria, precio, disponible = datos
        stock, vendidos = inventario[codigo]
        print(f"CODIGO: {codigo}")
        print("--------------------------")
        print(f"Nombre: {nombre}")
        print(f"Categoría: {categoria}")
        print(f"Precio: ${precio}")
        print(f"Disponible: {disponible}")
        print(f"Stock: {stock}")
        print(f"Vendidos: {vendidos}")
        print("--------------------------")