temperaturas = []

print("Registro de temperaturas diarias para 7 días:")

for dia in range(1, 8):
    while True:
        try:
            temp = float(input(f"Temperatura del día {dia}: "))
            temperaturas.append(temp)
            break
        except ValueError:
            print("Por favor, ingresa un número válido para la temperatura.")

# Cálculos
media = sum(temperaturas) / len(temperaturas)
maxima = max(temperaturas)
minima = min(temperaturas)

print(f"\nTemperatura media de la semana: {media:.2f}")
print(f"Temperatura más alta de la semana: {maxima}")
print(f"Temperatura más baja de la semana: {minima}")
