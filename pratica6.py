class Pelicula:
    def __init__(self, titulo, director, genero):
        self.titulo = titulo
        self.director = director
        self.genero = genero

    def __str__(self):
        return f"'{self.titulo}' dirigido por {self.director} - Género: {self.genero}"

catalogo = {
    "P001": Pelicula("Inception", "Christopher Nolan", "Ciencia ficción"),
    "P002": Pelicula("El Padrino", "Francis Ford Coppola", "Crimen"),
    "P003": Pelicula("La La Land", "Damien Chazelle", "Musical"),
}

# Mostrar todas las películas
for clave, pelicula in catalogo.items():
    print(f"ID: {clave} - {pelicula}")
