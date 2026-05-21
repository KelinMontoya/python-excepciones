print("=== VALIDACIÓN CON RAISE ===")

try:
    edad = int(input("Ingrese su edad: "))

    if edad < 0:
        raise ValueError("La edad no puede ser negativa")

    print(f"Edad registrada: {edad}")

except ValueError as error:
    print(f"Error: {error}")
    