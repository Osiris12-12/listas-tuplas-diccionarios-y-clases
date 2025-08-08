ventas = []

print("Registro de ventas diarias. Escribe 'fin' para terminar.")

while True:
    dia = input("Ingresa el día: ").strip()
    if dia.lower() == 'fin':
        break

    try:
        monto = float(input("Ingresa el monto de la venta: "))
        if monto < 0:
            print("El monto no puede ser negativo.")
            continue
    except ValueError:
        print("Por favor, ingresa un monto válido.")
        continue

    ventas.append((dia, monto))
    print(f"Venta registrada: ({dia}, {monto})")

if not ventas:
    print("No se registraron ventas.")
else:
    total_ventas = sum(monto for _, monto in ventas)
    dia_mayor_venta, mayor_monto = max(ventas, key=lambda x: x[1])

    print(f"\nTotal de ventas: {total_ventas:.2f}")
    print(f"Día con mayor venta: {dia_mayor_venta} con ${mayor_monto:.2f}")
