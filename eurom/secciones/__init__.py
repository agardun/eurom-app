# eurom/criterios/__init__.py
# Registro de criterios de generación disponibles.
import streamlit as st

def separador_verde(degradado: bool = False):

    if degradado:
        st.markdown(
            "<div style='width: 100%; height: 20px; "
            "background: linear-gradient(180deg, "
            "#66BB6A 0%, #72C176 10%, #7EC782 20%, #8ACD8E 30%, #96D39A 40%, "
            "#A2D9A6 50%, #AEDFB2 60%, #BAE5BE 70%, #C6EBCA 80%, #D2F1D6 90%, #D2F1D6 100%); "
            "clip-path: polygon(0 0, 100% 0, 85% 100%, 0 100%);'>"
            "</div>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"<hr style='margin: 0; border: none; border-top: 1px solid #66BB6A;'>",
            unsafe_allow_html=True)