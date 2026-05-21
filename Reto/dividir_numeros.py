print("=== RETO: MANEJO DE EXCEPCIONES ===")


def dividir_numeros():

    try:
        # Solicitar números
        num1 = input("Ingrese el primer número: ")
        num2 = input("Ingrese el segundo número: ")

        # Convertir a enteros
        num1 = int(num1)
        num2 = int(num2)

        # Realizar división
        resultado = num1 / num2

    except ValueError:
        print("Error: Debes introducir un número válido")

    except ZeroDivisionError:
        print("Error: No es posible dividir entre cero")

    else:
        print(f"Resultado de la división: {resultado}")

    finally:
        print("Operación finalizada")


# Llamada a la función
dividir_numeros()
