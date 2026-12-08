def calcular_volumen(peso, reps):
    return peso * reps


clientes = [
    {"nombre": "Juan", "objetivo": "Resistencia"},
    {"nombre": "Enrique", "objetivo": "Fuerza"},
]

for cliente in clientes:
    print(f"{cliente['nombre']}: {cliente['objetivo']}")

print(calcular_volumen(135, 10))
