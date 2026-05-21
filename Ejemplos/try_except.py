print("=== EJEMPLO TRY Y EXCEPT ===")

try:
    numero = int(input("Ingrese un número entero: "))
    print(f"El número ingresado es: {numero}")

except ValueError:
    print("Error: Debes ingresar un número válido")
    