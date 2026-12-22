# eurom/secciones/footer.py

import streamlit as st

from eurom.texts import t, t_format
from eurom.secciones import separador_verde
from datetime import datetime


def render():
    separador_verde()

    st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

    year = datetime.now().year
    idioma = st.session_state.get("idioma", "es")

    # Línea 1: copyright y contacto (siempre, en los 3 idiomas)
    st.markdown(
        (
            "<div style='text-align:center; font-size:0.85rem; line-height:1.6;'>"
            "<p style='margin:0; color:#666;'>"
            f"{t_format('copyright', year=year)} · "
            f"<a href='mailto:euromappcontacto@gmail.com' style='color:#2C5F8A;'>{t('contacto')}</a>"
            "</p>"
            "</div>"
        ),
        unsafe_allow_html=True,
    )

    # Línea 2: enlace a La Primitiva (solo si el idioma es ES)
    if idioma == "es":
        st.markdown(
            (
                "<div style='text-align:center; font-size:0.85rem; line-height:1.6;'>"
                "<p style='margin:4px 0 0 0; color:#666;'>"
                "🍀 "
                "<a href='https://la-primitiva-generador.streamlit.app' "
                "style='color:#2C5F8A;' target='_blank'>La Primitiva</a>"
                "</p>"
                "</div>"
            ),
            unsafe_allow_html=True,
        )