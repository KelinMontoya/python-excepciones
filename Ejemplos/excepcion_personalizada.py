print("=== EXCEPCIÓN PERSONALIZADA ===")

class EdadInvalidaError(Exception):
    pass

try:
    edad = int(input("Ingrese su edad: "))

    if edad < 18:
        raise EdadInvalidaError("Debes ser mayor de edad")

    print("Acceso permitido")

except EdadInvalidaError as error:
    print(f"Error personalizado: {error}")

except ValueError:
    print("Error: Debes ingresar un número válido")
    