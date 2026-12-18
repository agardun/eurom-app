# eurom/criterios/equilibrado.py
# Generación mezclando calientes y fríos.

import random

def generar(freq_numeros, freq_estrellas, percentiles_numeros, percentiles_estrellas,
            pares=None, ternas=None):
    # Para números: 3 calientes + 2 fríos
    nums_ordenados = sorted(freq_numeros.items(), key=lambda x: x[1], reverse=True)
    top_nums = [n for n, _ in nums_ordenados[:15]]
    bottom_nums = [n for n, _ in nums_ordenados[-15:]]

    numeros = random.sample(top_nums, 3) + random.sample(bottom_nums, 2)
    numeros = sorted(numeros)

    # Para estrellas: 1 caliente + 1 fría
    est_ordenadas = sorted(freq_estrellas.items(), key=lambda x: x[1], reverse=True)
    top_est = [e for e, _ in est_ordenadas[:4]]
    bottom_est = [e for e, _ in est_ordenadas[-4:]]

    estrellas = random.sample(top_est, 1) + random.sample(bottom_est, 1)
    estrellas = sorted(estrellas)

    justificacion = []
    for n in numeros:
        #motivo = (
        #    "caliente (top 15)"
        #    if n in top_nums
        #    else "frío (bottom 15)"
        #)
        justificacion.append({
            "tipo": "numero",
            "valor": n,
            "frecuencia": freq_numeros.get(n, 0),
            "percentil": percentiles_numeros.get(n, 0),
        #    "motivo": motivo,
        })
    for e in estrellas:
        #motivo = (
        #    "caliente (top 4)"
        #    if e in top_est
        #    else "fría (bottom 4)"
        #)
        justificacion.append({
            "tipo": "estrella",
            "valor": e,
            "frecuencia": freq_estrellas.get(e, 0),
            "percentil": percentiles_estrellas.get(e, 0),
        #    "motivo": motivo,
        })

    return numeros, estrellas, justificacion