# eurom/criterios/frios.py
#
# Criterio ❄️ Colds: combina números del bottom 30% menos frecuente que
# además se desvían al menos 1.5σ por debajo de la media.
#
# Si no hay suficientes, se relaja el umbral σ progresivamente.
# Fallback: bottom 30% sin filtro σ.

import random

from eurom.frecuencias import calcular_umbral_sigma

def _elegir_bottom_filtrado(frecuencias, cuantos, universo, elementos_por_sorteo,
                             total_sorteos, excluir=None, sigma_inicial=1.5):
    """Elige 'cuantos' números del bottom 30% que estén por debajo de media - sigma*σ."""
    ordenados = sorted(frecuencias.items(), key=lambda x: x[1])  # ascendente
    tamaño_bottom = max(cuantos, int(len(universo) * 0.3))
    bottom = [num for num, _ in ordenados[:tamaño_bottom]]
    if excluir:
        bottom = [n for n in bottom if n not in excluir]

    for sigma in [sigma_inicial, 1.2, 1.0, 0.8, 0.5]:
        _, umbral_bajo = calcular_umbral_sigma(
            frecuencias, total_sorteos, elementos_por_sorteo, universo, sigma
        )
        candidatos = [n for n in bottom if frecuencias.get(n, 0) < umbral_bajo]
        if len(candidatos) >= cuantos:
            return random.sample(candidatos, cuantos)

    if len(bottom) >= cuantos:
        return random.sample(bottom, cuantos)

    return random.sample(list(universo), cuantos)

def generar(freq_numeros, freq_estrellas, percentiles_numeros, percentiles_estrellas,
            pares=None, ternas=None):
    numeros = sorted(_elegir_bottom_filtrado(
        freq_numeros, 5, range(1, 51),
        elementos_por_sorteo=5, total_sorteos=sum(freq_numeros.values()) // 5,
    ))
    estrellas = sorted(_elegir_bottom_filtrado(
        freq_estrellas, 2, range(1, 13),
        elementos_por_sorteo=2, total_sorteos=sum(freq_estrellas.values()) // 2,
    ))

    justificacion = []
    for n in numeros:
        justificacion.append({
            "tipo": "numero",
            "valor": n,
            "frecuencia": freq_numeros.get(n, 0),
            "percentil": percentiles_numeros.get(n, 0),
            "motivo": "motivo_colds",   # ← clave de traducción
        })
    for e in estrellas:
        justificacion.append({
            "tipo": "estrella",
            "valor": e,
            "frecuencia": freq_estrellas.get(e, 0),
            "percentil": percentiles_estrellas.get(e, 0),
            "motivo": "motivo_colds",   # ← clave de traducción
        })

    return numeros, estrellas, justificacion