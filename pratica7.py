
agenda = {}

while True:
    print("\nMenú:")
    print("1. Registrar nombre y teléfono")
    print("2. Buscar teléfonos por nombre")
    print("3. Salir")

    opcion = input("Elige una opción (1, 2, 3): ")

    if opcion == "1":
        nombre = input("Ingresa el nombre: ").strip()
        telefono = input("Ingresa el teléfono: ").strip()

        if nombre in agenda:
            agenda[nombre].append(telefono)
        else:
            agenda[nombre] = [telefono]

        print(f"Teléfono agregado para {nombre}.")

    elif opcion == "2":
        nombre_buscar = input("Ingresa el nombre a buscar: ").strip()

        if nombre_buscar in agenda:
            print(f"Números asociados a {nombre_buscar}:")
            for tel in agenda[nombre_buscar]:
                print(f" - {tel}")
        else:
            print(f"No se encontraron números para el nombre '{nombre_buscar}'.")

    elif opcion == "3":
        print("Saliendo del programa. ¡Hasta luego!")
        break

    else:
        print("Opción inválida. Por favor, elige 1, 2 o 3.")
