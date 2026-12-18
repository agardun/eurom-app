# eurom/db.py
# Conexión a Supabase y lectura de sorteos.

import os
from dotenv import load_dotenv
from supabase import create_client

# Cargamos el .env una sola vez al importar el módulo (solo afecta a local).
load_dotenv()

def _get_secreto(nombre: str) -> str:
    """
    Lee un secreto de st.secrets (Streamlit Cloud) o de os.getenv (.env local).
    - En local: st.secrets no existe -> cae a os.getenv.
    - En Streamlit Cloud: st.secrets existe -> lo usa.
    """
    try:
        import streamlit as st
        return st.secrets[nombre]
    except (KeyError, FileNotFoundError, ImportError):
        return os.getenv(nombre, "")

def get_supabase():
    """Crea y devuelve un cliente de Supabase (solo lectura)."""
    url = _get_secreto("SUPABASE_URL")
    key = _get_secreto("SUPABASE_PUBLISHABLE_KEY")
    if not url or not key:
        raise RuntimeError(
            "Faltan SUPABASE_URL o SUPABASE_PUBLISHABLE_KEY "
            "(en .env local o en st.secrets de Streamlit Cloud)"
        )
    return create_client(url, key)

def leer_todos_los_sorteos(supabase, tamaño_bloque=1000):
    """
    Lee todos los sorteos de Supabase con paginación robusta.
    Avanza según lo que devuelve el servidor, no según lo pedido,
    para funcionar con cualquier 'Max rows' configurado en Supabase.
    """
    todos = []
    inicio = 0
    while True:
        respuesta = (
            supabase.table("sorteos")
            .select("*")
            .order("fecha")
            .range(inicio, inicio + tamaño_bloque - 1)
            .execute()
        )
        if not respuesta.data:
            break
        todos.extend(respuesta.data)
        inicio += len(respuesta.data)
    return todos

def leer_ultimos_sorteos(supabase, n):
    """Lee los últimos N sorteos (orden descendente por fecha)."""
    respuesta = (
        supabase.table("sorteos")
        .select("*")
        .order("fecha", desc=True)
        .limit(n)
        .execute()
    )
    return respuesta.data

def leer_sorteos_entre_fechas(supabase, fecha_desde, fecha_hasta):
    """
    Lee los sorteos entre dos fechas (ambas inclusive).
    Devuelve lista de dicts con fecha, combinacion, estrellas, ordenados desc.
    """
    respuesta = (
        supabase.table("sorteos")
        .select("fecha, combinacion, estrellas")
        .gte("fecha", fecha_desde.isoformat())
        .lte("fecha", fecha_hasta.isoformat())
        .order("fecha", desc=True)
        .execute()
    )
    return respuesta.data