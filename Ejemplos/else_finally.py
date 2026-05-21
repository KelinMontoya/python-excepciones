print("=== EJEMPLO ELSE Y FINALLY ===")

try:
    numero = int(input("Ingrese un número: "))
    resultado = 10 / numero

except ZeroDivisionError:
    print("Error: No se puede dividir entre cero")

except ValueError:
    print("Error: Debe ingresar un número válido")

else:
    print(f"Resultado de la división: {resultado}")

finally:
    print("Operación finalizada")
    