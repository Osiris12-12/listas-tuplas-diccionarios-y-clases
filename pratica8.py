class Tarea:
    def __init__(self, nombre, prioridad):
        self.nombre = nombre
        self.prioridad = prioridad
        self.estado = "Pendiente"

    def marcar_completada(self):
        self.estado = "Completada"

    def __str__(self):
        return f"Tarea: {self.nombre} | Prioridad: {self.prioridad} | Estado: {self.estado}"


tareas = {}

def mostrar_tareas():
    if not tareas:
        print("No hay tareas registradas.")
    else:
        print("\nListado de tareas:")
        for clave, tarea in tareas.items():
            print(f"{clave}: {tarea}")

while True:
    print("\nMenú:")
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Marcar tarea como completada")
    print("4. Salir")

    opcion = input("Elige una opción (1, 2, 3, 4): ")

    if opcion == "1":
        clave = input("Ingresa un identificador único para la tarea: ").strip()
        if clave in tareas:
            print("Esa clave ya existe. Usa otro identificador.")
            continue
        nombre = input("Nombre de la tarea: ").strip()
        prioridad = input("Prioridad (Alta, Media, Baja): ").strip().capitalize()
        if prioridad not in ["Alta", "Media", "Baja"]:
            print("Prioridad no válida. Usa Alta, Media o Baja.")
            continue
        tareas[clave] = Tarea(nombre, prioridad)
        print(f"Tarea '{nombre}' agregada con clave '{clave}'.")

    elif opcion == "2":
        mostrar_tareas()

    elif opcion == "3":
        if not tareas:
            print("No hay tareas para marcar.")
            continue
        clave = input("Ingresa la clave de la tarea a marcar como completada: ").strip()
        if clave in tareas:
            tareas[clave].marcar_completada()
            print(f"Tarea '{clave}' marcada como completada.")
        else:
            print("Clave no encontrada.")

    elif opcion == "4":
        print("Saliendo del programa. ¡Hasta luego!")
        break

    else:
        print("Opción inválida. Por favor, elige 1, 2, 3 o 4.")
