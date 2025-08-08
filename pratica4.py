
inventario = {}

while True:
    print("\nMenú de Inventario:")
    print("1. Agregar producto")
    print("2. Consultar productos")
    print("3. Actualizar stock")
    print("4. Salir")

    opcion = input("Elige una opción (1, 2, 3, 4): ")

    if opcion == "1":
        nombre = input("Nombre del producto: ").strip()
        try:
            cantidad = int(input("Cantidad inicial: "))
            if cantidad < 0:
                print("La cantidad no puede ser negativa.")
                continue
            precio = float(input("Precio del producto: "))
            if precio < 0:
                print("El precio no puede ser negativo.")
                continue
        except ValueError:
            print("Por favor, ingresa valores numéricos válidos.")
            continue

        if nombre in inventario:
            print(f"El producto '{nombre}' ya existe. Usa la opción de actualizar stock.")
        else:
            inventario[nombre] = {"cantidad": cantidad, "precio": precio}
            print(f"Producto '{nombre}' agregado al inventario.")

    elif opcion == "2":
        if not inventario:
            print("El inventario está vacío.")
        else:
            print("\nProductos en inventario:")
            for producto, datos in inventario.items():
                print(f"- {producto}: Cantidad = {datos['cantidad']}, Precio = ${datos['precio']:.2f}")

    elif opcion == "3":
        nombre = input("Nombre del producto a actualizar: ").strip()
        if nombre in inventario:
            try:
                nueva_cantidad = int(input("Nueva cantidad: "))
                if nueva_cantidad < 0:
                    print("La cantidad no puede ser negativa.")
                    continue
                inventario[nombre]["cantidad"] = nueva_cantidad
                print(f"Cantidad actualizada para '{nombre}'.")
            except ValueError:
                print("Por favor, ingresa un número válido para la cantidad.")
        else:
            print(f"El producto '{nombre}' no existe en el inventario.")

    elif opcion == "4":
        print("Saliendo del programa. ¡Hasta luego!")
        break

    else:
        print("Opción inválida. Por favor, elige 1, 2, 3 o 4.")
