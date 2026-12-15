def calcular_volumen(peso, reps):
    return peso * reps


clientes = [
    {"nombre": "Joan", "objetivo": "Fuerza"},
    {"nombre": "Damian", "objetivo": "Hipertrofia"},
]

for cliente in clientes:
    print(f"{cliente ['nombre']}: {cliente['objetivo']}")


print(calcular_volumen(135, 10))
