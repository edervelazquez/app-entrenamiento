##Inciso a, b, c
cliente = {"nombre": "Eder", "edad": 26, "objetivo": "resistencia"}


print(
    f"Cliente:{cliente['nombre']}, {cliente['edad']} años, objetivo: {cliente['objetivo']}"
)

cliente["objetivo"] = "Fuerza"

print(
    f"Cliente:{cliente['nombre']}, {cliente['edad']} años, objetivo: {cliente['objetivo']}"
)
##Inciso d lista de clientes

clientes = [
    {"nombre": "Eder", "edad": 26, "objetivo": "resistencia"},
    {"nombre": "Juan", "edad": 29, "objetivo": "fuerza"},
    {"nombre": "Javier", "edad": 35, "objetivo": "hipertrofia"},
]

for cliente in clientes:
    print(cliente["nombre"])
