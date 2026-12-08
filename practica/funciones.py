def calcular_volumen(peso, reps):
    return peso * reps


def estimar_rm(peso, reps):
    return peso * (1 + reps / 30)


series = int(input("Numero de series: "))
registro = []

for i in range(series):
    peso = float(input(f"Serie {i + 1} peso en LBS: "))
    reps = int(input(f"Serie {i + 1} Reps: "))

    registro.append({"peso": peso, "reps": reps})

for serie in registro:
    volumen_serie = calcular_volumen(serie["peso"], serie["reps"])

    if serie["reps"] <= 10:
        rm = estimar_rm(serie["peso"], serie["reps"])

        print(
            f"{serie ['peso']} LBS X {serie ['reps']} REPS | VOLUMEN: {volumen_serie} | 1RM: {rm:.1f}"
        )

    else:
        print(
            f"{serie ['peso']} LBS X {serie ['reps']} REPS | VOLUMEN: {volumen_serie}"
        )
