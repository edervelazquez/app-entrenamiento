clientes = [
    {"nombre": "Pedro", "objetivo": "Fuerza"},
    {"nombre": "Luis", "objetivo": "Resistencia"},
]

for cliente in clientes:
    print(f"{cliente['nombre']}: {cliente['objetivo']}")


def calcular_volumen(peso, reps):
    return peso * reps


print(calcular_volumen(135, 10))
