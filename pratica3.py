def calcular_promedio(notas):
    return sum(notas.values()) / len(notas) if notas else 0

calificaciones = {}

while True:
    print("\nMenú:")
    print("1. Ingresar calificaciones")
    print("2. Ver calificaciones y promedios")
    print("3. Salir")

    opcion = input("Elige una opción (1, 2, 3): ")

    if opcion == "1":
        estudiante = input("Nombre del estudiante: ").strip()
        asignatura = input("Nombre de la asignatura: ").strip()
        
        try:
            nota = float(input("Calificación (0-100): "))
            if nota < 0 or nota > 100:
                print("La calificación debe estar entre 0 y 100.")
                continue
        except ValueError:
            print("Por favor, ingresa un número válido para la calificación.")
            continue

        if estudiante not in calificaciones:
            calificaciones[estudiante] = {}

        calificaciones[estudiante][asignatura] = nota
        print(f"Calificación agregada para {estudiante} en {asignatura}.")

    elif opcion == "2":
        if not calificaciones:
            print("No hay calificaciones registradas.")
            continue

        mejor_estudiante = None
        mejor_promedio = -1

        for estudiante, notas in calificaciones.items():
            print(f"\nEstudiante: {estudiante}")
            for asignatura, nota in notas.items():
                print(f"  {asignatura}: {nota}")
            promedio = calcular_promedio(notas)
            print(f"  Promedio: {promedio:.2f}")

            if promedio > mejor_promedio:
                mejor_promedio = promedio
                mejor_estudiante = estudiante

        print(f"\nEl estudiante con mejor promedio es {mejor_estudiante} con {mejor_promedio:.2f}")

    elif opcion == "3":
        print("Saliendo del programa. ¡Hasta luego!")
        break

    else:
        print("Opción inválida. Por favor, elige 1, 2 o 3.")
