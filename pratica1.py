
asistencia = {}

while True:
    print("\nMenú:")
    print("1. Registrar asistencia de un día")
    print("2. Mostrar resumen de asistencias")
    print("3. Salir")

    opcion = input("Elige una opción (1, 2, 3): ")

    if opcion == "1":
        print("Ingrese los nombres de los estudiantes que asistieron hoy.")
        print("Escribe 'fin' para terminar el registro de hoy.")
        while True:
            nombre = input("Nombre del estudiante (o 'fin' para terminar): ").strip()
            if nombre.lower() == 'fin':
                break
            if nombre:
                asistencia[nombre] = asistencia.get(nombre, 0) + 1
                print(f"Asistencia registrada para {nombre}.")
            else:
                print("Por favor, ingresa un nombre válido.")

    elif opcion == "2":
        if not asistencia:
            print("No se ha registrado asistencia aún.")
        else:
            print("\nResumen de asistencias:")
            for estudiante, veces in asistencia.items():
                print(f"{estudiante}: {veces} vez{'es' if veces != 1 else ''}")

    elif opcion == "3":
        print("Saliendo del programa. ¡Hasta luego!")
        break

    else:
        print("Opción inválida. Por favor, elige 1, 2 o 3.")
