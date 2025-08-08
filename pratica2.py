
votos = {}

print("Encuesta: ¿Cuál es tu fruta favorita?")
print("Escribe 'fin' para terminar la encuesta.")

while True:
    fruta = input("Ingresa tu fruta favorita: ").strip().lower()
    if fruta == "fin":
        break
    if fruta == "":
        print("Por favor, ingresa un nombre válido.")
        continue

    votos[fruta] = votos.get(fruta, 0) + 1
    print(f"Fruta '{fruta}' registrada.")

if not votos:
    print("No se registraron respuestas.")
else:
    print("\nResultados de la encuesta:")
    for fruta, cantidad in votos.items():
        print(f"{fruta.capitalize()}: {cantidad} voto{'s' if cantidad != 1 else ''}")
