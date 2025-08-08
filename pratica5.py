class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio

    def __str__(self):
        return f"'{self.titulo}' de {self.autor} ({self.anio})"

# Crear lista de libros
biblioteca = [
    Libro("Cien años de soledad", "Gabriel García Márquez", 1967),
    Libro("1984", "George Orwell", 1949),
    Libro("Don Quijote de la Mancha", "Miguel de Cervantes", 1605),
    Libro("El amor en los tiempos del cólera", "Gabriel García Márquez", 1985),
    Libro("Fahrenheit 451", "Ray Bradbury", 1953)
]

def buscar_por_autor(autor):
    resultados = [libro for libro in biblioteca if libro.autor.lower() == autor.lower()]
    if resultados:
        print(f"Libros de {autor}:")
        for libro in resultados:
            print(libro)
    else:
        print(f"No se encontraron libros del autor '{autor}'.")

def buscar_por_anio(anio):
    resultados = [libro for libro in biblioteca if libro.anio == anio]
    if resultados:
        print(f"Libros del año {anio}:")
        for libro in resultados:
            print(libro)
    else:
        print(f"No se encontraron libros del año {anio}.")

# Ejemplo de uso interactivo
while True:
    print("\nMenú de búsqueda:")
    print("1. Buscar por autor")
    print("2. Buscar por año")
    print("3. Salir")

    opcion = input("Elige una opción (1, 2, 3): ")

    if opcion == "1":
        autor = input("Ingresa el nombre del autor: ")
        buscar_por_autor(autor)

    elif opcion == "2":
        try:
            anio = int(input("Ingresa el año: "))
            buscar_por_anio(anio)
        except ValueError:
            print("Por favor, ingresa un año válido.")

    elif opcion == "3":
        print("Saliendo del programa. ¡Hasta luego!")
        break

    else:
        print("Opción inválida. Por favor, elige 1, 2 o 3.")
