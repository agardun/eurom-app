# eurom/frecuencias.py
# Cálculo de frecuencias de números y estrellas sobre el histórico.

from collections import Counter

def calcular_frecuencias(sorteos):
    """
    Recibe la lista de sorteos (cada uno con 'combinacion' y 'estrellas')
    y devuelve dos diccionarios: frecuencia de números y de estrellas.
    """
    contador_numeros = Counter()
    contador_estrellas = Counter()

    for s in sorteos:
        contador_numeros.update(s["combinacion"])
        contador_estrellas.update(s["estrellas"])

    return dict(contador_numeros), dict(contador_estrellas)

def calcular_percentiles(frecuencias):
    """
    Dado un diccionario {numero: frecuencia}, devuelve otro
    {numero: percentil} donde el percentil va de 0 a 100.
    El percentil indica qué porcentaje de números tienen una
    frecuencia menor o igual.
    """
    if not frecuencias:
        return {}

    valores = sorted(frecuencias.values())
    total = len(valores)
    percentiles = {}

    for numero, freq in frecuencias.items():
        # Cuántos valores son <= que esta frecuencia
        menores_o_iguales = sum(1 for v in valores if v <= freq)
        percentiles[numero] = round(menores_o_iguales / total, 4)

    return percentiles

import math

import math


def calcular_umbral_sigma(frecuencias, total_sorteos, elementos_por_sorteo, universo, sigma=1.5):
    """
    Calcula el umbral de frecuencia (media ± sigma*σ) para filtrar números.

    Devuelve (umbral_alto, umbral_bajo):
      - umbral_alto: frecuencia > media + sigma*σ (para Hots)
      - umbral_bajo: frecuencia < media - sigma*σ (para Colds)
    """
    if total_sorteos == 0:
        return 0, 0

    p = elementos_por_sorteo / len(universo)   # ← len(universo)
    media = total_sorteos * p
    sigma_teorica = math.sqrt(total_sorteos * p * (1 - p))

    umbral_alto = media + sigma * sigma_teorica
    umbral_bajo = media - sigma * sigma_teorica
    return umbral_alto, umbral_bajo