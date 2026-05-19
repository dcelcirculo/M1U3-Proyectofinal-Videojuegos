# Tienda de Videojuegos - Programa Principal

videojuegos = [ 
    {
        "codigo": "VG001",
        "nombre": "FIFA 26",
        "plataforma": "PlayStation 5",
        "precio": 250000,
        "cantidad": 10
    },
    {
        "codigo": "VG002",
        "nombre": "Zelda: Breath of the Wild",
        "plataforma": "Nintendo Switch",
        "precio": 220000,
        "cantidad": 5
    },
    {
        "codigo": "VG003",
        "nombre": "Forza Horizon 5",
        "plataforma": "Xbox Series X",
        "precio": 210000,
        "cantidad": 8

    }
]

inventario = [
    {"codigo": "VG001", "nombre": "FIFA 26", "plataforma": "PlayStation 5", "precio": 250000, "cantidad": 10},
    {"codigo": "VG002", "nombre": "Zelda: Breath of the Wild", "plataforma": "Nintendo Switch", "precio": 220000, "cantidad": 5},
    {"codigo": "VG003", "nombre": "Forza Horizon 5", "plataforma": "Xbox Series X", "precio": 210000, "cantidad": 8}
]

#Funciones
# menu
def menu():
    return """
    ===== TIENDA DE VIDEOJUEGOS =====
    1. Agregar videojuego
    2. Mostrar inventario
    3. Busquedas (Varias opciones)
    4. Actualizar precio
    5. Registrar venta
    6. Mostrar estadísticas
    7. Eliminar videojuego
    8. Salir
    """

# Submenu para busquedas:
def submenu_busqueda():
    return """
    === SUBMENÚ DE BÚSQUEDA ===
    1. Buscar por código
    2. Buscar por plataforma
    3. Buscar por rango de precios
    4. Volver al menú principal
    """

# Agregar videojuego
def agregar_videojuego():
    videojuego = {
        "codigo": input("Ingrese el código del videojuego (Ejemplo: VJ001): ").strip().upper(),
        "nombre": input("Ingrese el nombre del videojuego: ").strip(),
        "plataforma": input("Ingrese la plataforma del videojuego: ").strip(),
        "precio": float(input("Ingrese el precio del videojuego: ")),
        "cantidad": int(input("Ingrese la cantidad en stock del videojuego: "))
    }

    # Validaciones
    if not videojuego["codigo"]:
        print("El código no puede estar vacío. Por favor, intente nuevamente.")
        return
    elif any(v["codigo"] == videojuego["codigo"] for v in inventario):
        print("El código ya existe en el inventario. Por favor, ingrese un código único.")
        return
    elif not videojuego["nombre"]:
        print("El nombre no puede estar vacío. Por favor, intente nuevamente.")
        return
    elif not videojuego["plataforma"]:
        print("La plataforma no puede estar vacía. Por favor, intente nuevamente.")
        return
    elif videojuego["precio"] < 0:
        print("El precio no puede ser negativo. Por favor, ingrese un precio válido.")
        return
    elif not videojuego["cantidad"]:
        print("El stock inicial no puede estar vacío. Por favor, ingrese una cantidad válida.")
        return
    elif videojuego["cantidad"] < 0:
        print("El stock inicial no puede ser negativo. Por favor, ingrese una cantidad válida.")
        return
    
    
    # Agregar videojuego al inventario
    inventario.append(videojuego)

    # Muestra mensaje de éxito y detalles del videojuego agregado   
    print("")
    print("Agregando videojuego...")
    print("")
    print("Videojuego agregado exitosamente.")
    mostrar_juego(videojuego)

# Mostrar inventario
def mostrar_inventario():
    if not inventario:
        print("El inventario está vacío.")
        return

    for videojuego in inventario:
        mostrar_juego(videojuego)

# Funciones de búsqueda del submenu busquedas:       
def buscar_por_codigo():
    while True:
        codigo = input("Ingrese el código del videojuego: ").strip().upper()

        if not codigo:
            print("El código no puede estar vacío. Intente nuevamente.\n")
            continue

        videojuego = next(filter(lambda v: v["codigo"] == codigo, inventario), None)
        if videojuego is None:
            print("Videojuego no encontrado. Intente nuevamente.\n")
            continue

        return videojuego

def buscar_por_plataforma():
    while True:
        plataforma = input("Ingrese la plataforma del videojuego: ")

        if not plataforma:
            print("La plataforma no puede estar vacía. Intente nuevamente.\n")
            continue

        videojuego = next(filter(lambda v: v["plataforma"] == plataforma, inventario), None)
        if videojuego is None:
            print("Videojuego no encontrado. Intente nuevamente.\n")
            continue

        return videojuego
    
def buscar_por_rango_precios():
    
    while True:
        rango_precios = []
        precio_min = float(input("Ingrese el precio mínimo del videojuego: "))
        precio_max = float(input("Ingrese el precio máximo del videojuego: "))
        if precio_max < 0 or precio_min < 0 or precio_min > precio_max:
            print("Revise una de las siguientes opciones para continuar:\n- Los precios no pueden ser negativos.\n- El precio mínimo no puede ser mayor que el precio máximo.\n\nIntente nuevamente.\n")
            continue
        for videojuego in inventario:
            if videojuego["precio"] <= precio_max and videojuego["precio"] >= precio_min:
                rango_precios.append(videojuego)
        if rango_precios:
            print("\n=== Videojuegos encontrados en el rango ===")
            for videojuego in rango_precios:
                mostrar_juego(videojuego)
            return
        print("No existen videojuegos en ese rango de precios. Intente nuevamente.\n")
        continue

def mostrar_juego(videojuego):
    print("")
    print(f"Código: {videojuego['codigo']},\nNombre: {videojuego['nombre']},\nPlataforma: {videojuego['plataforma']},\nPrecio: {videojuego['precio']},\nCantidad: {videojuego['cantidad']}\n")

def actualizar_precio():
    videojuego = buscar_por_codigo()

    # Imprimir el valor actual del videojuego antes de solicitar el nuevo precio
    print(f"Precio actual del videojuego: {videojuego['precio']}")
    nuevo_precio = float(input("Ingrese el nuevo precio del videojuego: \n"))
    if nuevo_precio < 0:
        print("El precio no puede ser negativo. Por favor, ingrese un precio válido.")
        return
    videojuego["precio"] = nuevo_precio
    print("Precio actualizado exitosamente.")
    mostrar_juego(videojuego)
    
def registrar_venta():
    videojuego = buscar_por_codigo()
    cantidad_vendida = int(input("Ingrese la cantidad vendida del videojuego: \n"))
    if cantidad_vendida < 0 or cantidad_vendida > videojuego["cantidad"]:
        print("Cantidad vendida no válida. Por favor, ingrese una cantidad válida.\n")
        return
    videojuego["cantidad"] -= cantidad_vendida
    total_venta = cantidad_vendida * videojuego["precio"]
    descuento = 0
    if total_venta >= 500000:
        print("¡Venta exitosa! Ha obtenido un descuento del 10% por su compra.")
        descuento = total_venta * 0.10
        total_venta = total_venta - descuento
    
    print("="*10)
    print("FACTURA DE VENTA")
    print("="*10)
    mostrar_juego(videojuego)
    print("="*10)
    print(f"Cantidad vendida: {cantidad_vendida}")
    if descuento > 0:
        print(f"Valor del descuento: {descuento}")
    print(f"Total de la venta: {total_venta}\n")
    print("="*10)
    print("Gracias por su compra. ¡Disfrute su videojuego!")
    print(" ")
    print("Venta registrada exitosamente.")

def mostrar_estadisticas():
    if not inventario:
        print("El inventario está vacío. No hay estadísticas para mostrar.")
        return
    
    total_videojuegos = len(inventario)
    total_stock = sum(videojuegos["cantidad"] for videojuegos in inventario)
    valor_total_inventario = sum(videojuegos["precio"] * videojuegos["cantidad"] for videojuegos in inventario)
    
    # Calculo del videojuego mas costoso
    videojuego_mas_costoso = max(inventario, key=lambda v: v["precio"])

    # Videojuego con mayor cantidad disponible
    mayor_stock = max(inventario, key=lambda s: s["cantidad"])

    # Promedio de precios de todos los juegos
    promedio_precios = sum(videojuegos["precio"] for videojuegos in inventario) / len(inventario)
    
    # Impresion de estadisticas
    print("=== ESTADÍSTICAS DEL INVENTARIO ===")
    print(" ")
    print(f"- Total de videojuegos registrados: {total_videojuegos}")
    print(" ")
    print(f"- Total de inventario: {total_stock}")
    print(" ")
    print(f"- Valor total del inventario: {valor_total_inventario}")
    print(" ")
    print(f"- Videojuego más costoso:\n")
    mostrar_juego(videojuego_mas_costoso)
    print(" ")
    print(f"- Videojuego con mayor cantidad disponible: \n")
    mostrar_juego(mayor_stock)
    print(" ")
    print(f"- Promedio de precios de todos los juegos: {promedio_precios:.2f}")

def eliminar_videojuego():
    videojuego = buscar_por_codigo()
    print("")
    print("=== DETALLES DEL VIDEOJUEGO A ELIMINAR ===")
    print(" ")
    mostrar_juego(videojuego)
    confirmacion = input("¿Está seguro que desea eliminar este videojuego? (S/N): ").strip().lower()
    if confirmacion != "s":
        print("Eliminación cancelada.")
        return
    inventario.remove(videojuego)
    print("Videojuego eliminado exitosamente.\n")
    print("Actualizando inventario...\n")
    print("Inventario actualizado:\n")
    mostrar_inventario()


opcion = ""
while True:
    print(menu())

    opcion = input(f"Seleccione una opción (1-8): \n")

    # Opción 1: Agregar videojuego
    if opcion == "1":
        print("")
        print(f"=== Opción seleccionada: {opcion}. Agregar videojuego ===")
        print("")
        agregar_videojuego()

    # Opción 2: Mostrar inventario    
    elif opcion == "2":
       print("")
       print(f"=== Opción seleccionada: {opcion}. Mostrar inventario ===")
       print("")
       mostrar_inventario()
    
    # Opción 3: Buscar videojuego
    elif opcion == "3":
        print("")
        print(f"=== Opción seleccionada: {opcion}. Buscar videojuego ===")
        print("")
        print(submenu_busqueda())
        print("")
        subopcion = input("Seleccione una opción (1-4): ").strip()
        if subopcion == "1":
            videojuego = buscar_por_codigo()
            mostrar_juego(videojuego)
        elif subopcion == "2":
            videojuego = buscar_por_plataforma()
            mostrar_juego(videojuego)
        elif subopcion == "3":
            buscar_por_rango_precios()
            continue
        elif subopcion == "4":
            continue
        else:
            print("Opción no válida. Volviendo al menú principal.")
            continue
        # mostrar_juego(videojuego)

    # Opción 4: Actualizar precio    
    elif opcion == "4":
        print("")
        print(f"=== Opción seleccionada: {opcion}. Actualizar precio ===")
        print("")
        actualizar_precio()

   # Opción 5: Registrar venta
    elif opcion == "5":
        print("")
        print(f"=== Opción seleccionada: {opcion}. Registrar venta ===")
        print("")
        registrar_venta()

    # Opción 6: Mostrar estadísticas
    elif opcion == "6":
        print("")
        print(f"=== Opción seleccionada: {opcion}. Mostrar estadísticas ===")
        print("")
        mostrar_estadisticas()

    # Opción 7: Eliminar videojuego   
    elif opcion == "7":
        print("")
        print(f"=== Opción seleccionada: {opcion}. Eliminar videojuego ===")
        print("")
        eliminar_videojuego()

    # Opción 8: Salir    
    elif opcion == "8":
        print("")
        print(f"=== Opción seleccionada: {opcion}. Salir ===")
        print("")
          
        print("Gracias por utilizar nuestros servicios. Saliendo del programa...")
        break
    else:
        print("Opción no válida, por favor seleccione una opción entre 1 y 8.")

    continuar = input("¿Desea continuar? (S/N): ").strip().lower()

    if continuar == "n":
        print("Gracias por utilizar nuestros servicios. Saliendo del programa...")
        break
    elif continuar not in ("s", "n"):
        print("Respuesta no válida. Escriba 'S' o 'N'.")
        continue