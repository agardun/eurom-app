# eurom/criterios/aleatorio.py
# Generación aleatoria pura: sin criterio estadístico.

import random

def generar(freq_numeros, freq_estrellas, percentiles_numeros, percentiles_estrellas,
            pares=None, ternas=None):
    """
    Devuelve (numeros, estrellas, justificacion).
    - numeros: lista de 5 enteros ordenados.
    - estrellas: lista de 2 enteros ordenados.
    - justificacion: lista de dicts con el detalle de cada número.
    """
    numeros = sorted(random.sample(range(1, 51), 5))
    estrellas = sorted(random.sample(range(1, 13), 2))

    justificacion = []
    for n in numeros:
        justificacion.append({
            "tipo": "numero",
            "valor": n,
            "frecuencia": freq_numeros.get(n, 0),
            "percentil": percentiles_numeros.get(n, 0),
            #"motivo": "elegido al azar, sin criterio de frecuencia",
        })
    for e in estrellas:
        justificacion.append({
            "tipo": "estrella",
            "valor": e,
            "frecuencia": freq_estrellas.get(e, 0),
            "percentil": percentiles_estrellas.get(e, 0),
            #"motivo": "elegida al azar, sin criterio de frecuencia",
        })

    return numeros, estrellas, justificacion