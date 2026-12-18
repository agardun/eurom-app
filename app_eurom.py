# app_eurom.py
# App Streamlit de EUROM: orquestador que llama a las secciones.

import streamlit as st
import time
from eurom.db          import get_supabase, leer_todos_los_sorteos
from eurom.frecuencias import calcular_frecuencias, calcular_percentiles
from eurom.secciones   import separador_verde, cabecera, generador, consulta, footer
from eurom.texts       import t

# --- Configuración de página ---
st.set_page_config(
    page_title="EUROM | Generador de Combinaciones Euromillones",
    page_icon="🍀",
)

st.markdown(
    """
    <style>
    div[data-testid="stSelectbox"] div[data-baseweb="select"] {
        font-size: 0.85rem !important;
    }
    button[kind="secondary"] {
        background-color: #E8F5E9 !important;
        border-color: #81C784 !important;
        color: #1A3A5C !important;
        font-weight: 600;
    }
    button[kind="secondary"]:hover {
        background-color: #81C784 !important;
        border-color: #66BB6A !important;
    }
    header[data-testid="stHeader"] {
        display: none !important;
    }
    div[data-testid="manage-app-button"] {
        display: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Conexión y datos (cacheados) ---
@st.cache_resource
def _supabase():
    return get_supabase()

@st.cache_data(ttl=3600)
def _sorteos():
    return leer_todos_los_sorteos(_supabase())

@st.cache_data(ttl=3600)
def _frecuencias(sorteos):
    freq_nums, freq_estrellas = calcular_frecuencias(sorteos)
    perc_nums = calcular_percentiles(freq_nums)
    perc_estrellas = calcular_percentiles(freq_estrellas)
    return freq_nums, freq_estrellas, perc_nums, perc_estrellas

supabase = _supabase()
sorteos = _sorteos()
freq_nums, freq_estrellas, perc_nums, perc_estrellas = _frecuencias(sorteos)

# --- Secciones ---
cabecera.render(sorteos)

separador_verde()

generador.render(sorteos, freq_nums, freq_estrellas, perc_nums, perc_estrellas)

separador_verde()

consulta.render(supabase)

footer.render()

# --- Aviso de juego responsable (al final, con overlay) ---
if not st.session_state.get("aviso_mostrado", False):
    st.markdown(
        f"""
        <div style='position:fixed; top:0; left:0; width:100%; height:100%;
        background:rgba(0,0,0,0.6); z-index:9999; display:flex;
        align-items:center; justify-content:center;'>
            <div style='background:#FFE0B2; padding:32px 48px; border-radius:12px;
            border:4px solid #C62828; font-size:1.1rem; font-weight:bold; color:#E65100; text-align:center;
            max-width:500px; box-shadow:0 4px 20px rgba(0,0,0,0.3);'>
                🍀 {t('aviso_responsable')}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    time.sleep(5)
    st.session_state["aviso_mostrado"] = True
    st.rerun()