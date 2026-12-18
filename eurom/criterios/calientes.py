# eurom/criterios/calientes.py
#
# Criterio 🔥 Hots: combina números del top 30% más frecuente (con filtro
# 1.5σ) con un par/terna de alta afinidad estadística (sin filtro de
# frecuencia: el par/terna se considera en conjunto).
#
# Si no hay pares/ternas disponibles, Hots genera solo con el top 30% + 1.5σ.

import random

from eurom import patrones
from eurom.frecuencias import calcular_umbral_sigma

def _elegir_top_filtrado(frecuencias, cuantos, universo, elementos_por_sorteo,
                          total_sorteos, excluir=None, sigma_inicial=1.5):
    """Elige 'cuantos' números del top 30% que superen el umbral media + sigma*σ.
    Si no hay suficientes, relaja sigma progresivamente."""
    ordenados = sorted(frecuencias.items(), key=lambda x: x[1], reverse=True)
    tamaño_top = max(cuantos, int(len(universo) * 0.3))
    top = [num for num, _ in ordenados[:tamaño_top]]
    if excluir:
        top = [n for n in top if n not in excluir]

    for sigma in [sigma_inicial, 1.2, 1.0, 0.8, 0.5]:
        umbral_alto, _ = calcular_umbral_sigma(
            frecuencias, total_sorteos, elementos_por_sorteo, universo, sigma
        )
        candidatos = [n for n in top if frecuencias.get(n, 0) > umbral_alto]
        if len(candidatos) >= cuantos:
            return random.sample(candidatos, cuantos)

    if len(top) >= cuantos:
        return random.sample(top, cuantos)

    return random.sample(list(universo), cuantos)

def generar(freq_numeros, freq_estrellas, percentiles_numeros, percentiles_estrellas,
            pares=None, ternas=None):
    # --- Calcular umbral ---
    total_sorteos = sum(freq_numeros.values()) // 5

    # --- Elegir par/terna SIN filtro de frecuencia (Opción B) ---
    tipo, tupla = patrones.elegir_patron_aleatorio(pares or [], ternas or [])

    fijados = list(tupla) if tupla else []
    cuantos_restantes = 5 - len(fijados)

    # --- Completar con el top 30% + 1.5σ ---
    if cuantos_restantes > 0:
        resto = _elegir_top_filtrado(
            freq_numeros, cuantos_restantes, range(1, 51),
            elementos_por_sorteo=5, total_sorteos=total_sorteos,
            excluir=set(fijados),
        )
        numeros = sorted(fijados + resto)
    else:
        numeros = sorted(fijados)

    # --- Estrellas: top 30% + 1.5σ ---
    estrellas = sorted(_elegir_top_filtrado(
        freq_estrellas, 2, range(1, 13),
        elementos_por_sorteo=2, total_sorteos=sum(freq_estrellas.values()) // 2,
    ))

    # --- Justificación (con claves de traducción) ---
    justificacion = []
    for n in numeros:
        motivo = (
            "motivo_alta_afinidad"
            if n in fijados
            else "motivo_top30_num"
        )
        justificacion.append({
            "tipo": "numero",
            "valor": n,
            "frecuencia": freq_numeros.get(n, 0),
            "percentil": percentiles_numeros.get(n, 0),
            "motivo": motivo,
        })
    for e in estrellas:
        justificacion.append({
            "tipo": "estrella",
            "valor": e,
            "frecuencia": freq_estrellas.get(e, 0),
            "percentil": percentiles_estrellas.get(e, 0),
            "motivo": "motivo_top30_estrella",
        })

    return numeros, estrellas, justificacion