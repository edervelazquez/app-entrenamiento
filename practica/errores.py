def pedir_numero(mensaje):

    while True:
        try:

            return float(input(mensaje))
        except ValueError:
            print("escribe un numero, por ejemplo: 135")


peso = pedir_numero("Peso en lbs: ")
print(f"Registrado: {peso}")
