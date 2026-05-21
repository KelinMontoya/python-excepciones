print("=== EXCEPCIONES ESPECÍFICAS ===")

try:
    lista = [1, 2, 3]

    posicion = int(input("Ingrese una posición: "))

    print(lista[posicion])

except IndexError:
    print("Error: La posición no existe en la lista")

except ValueError:
    print("Error: Debes ingresar un número entero")

    