import streamlit as st

from eurom.secciones import separador_verde
from eurom.texts import t, t_format

def render(sorteos):
    # --- Inicializar idioma (si no existe) ---
    if "idioma" not in st.session_state:
        st.session_state["idioma"] = "es"
    if "selector_idioma" not in st.session_state:
        st.session_state["selector_idioma"] = st.session_state["idioma"]            

    # --- Degradado a todo el ancho ---
    separador_verde(True)

    # --- Título + selector de idioma ---
    col_titulo, col_idioma = st.columns([3.5, 0.65], vertical_alignment="top")

    with col_titulo:
        st.title(t("titulo"))

        idioma = st.session_state.get("idioma", "es")
        st.markdown(
            f"<div lang='{idioma}' style='font-size:0.85rem; color:#666; text-align:center;'>"
            f"{t('descripcion_app')}"
            f"</div>",
            unsafe_allow_html=True,
        )        
    
    with col_idioma:

        st.markdown("<div style='padding-top:28px;'></div>", unsafe_allow_html=True)
        idioma = st.selectbox(
            "🌐",
            options=["es", "en", "fr"],
            format_func=lambda x: {"es": "🇪🇸 ES", "en": "🇬🇧 EN", "fr": "🇫🇷 FR"}[x],
            index=["es", "en", "fr"].index(st.session_state["idioma"]),  # ← index fijo
            key="selector_idioma_fijo",  # ← key FIJA (no dinámica)
            label_visibility="collapsed",
        )

        if idioma != st.session_state["idioma"]:
            st.session_state["idioma"] = idioma
            st.session_state["aviso_mostrado"] = False
            for k in list(st.session_state.keys()):
                if k.startswith("crit_"):
                    del st.session_state[k]
            st.rerun()

    # --- Desplegable con la info ---
    with st.expander(t("info_desplegable"), expanded=False):
        if sorteos:
            fechas = [s["fecha"] for s in sorteos]
            fecha_min = min(fechas)
            fecha_max = max(fechas)
            total = len(sorteos)

            st.markdown(
                f"**{t('historico_label')}:** "
                + t_format("historico_formato", total=total, fecha_min=fecha_min, fecha_max=fecha_max)
            )

            separador_verde()

            st.markdown(f"**{t('como_se_calculan')}**")
            st.markdown(
                t("criterios_explicacion") + "\n\n"
                f"- {t('hots_desc')}\n"
                f"- {t('colds_desc')}\n"
                f"- {t('equilibrado_desc')}\n"
                f"- {t('aleatorio_desc')}"
            )

            separador_verde()

            st.caption(t("no_afiliado"))
        else:
            st.markdown(t("no_hay_sorteos"))

    separador_verde()

    # --- Inicialización de n_combs ---
    if "n_combs" not in st.session_state:
        st.session_state["n_combs"] = 2

    # --- Fila: "Criterios de generación" + slider ---
    col_titulo, col_stepper = st.columns([2.5, 2], vertical_alignment="center")
    with col_titulo:
        st.subheader(t("criterios_generacion"))
    with col_stepper:
        n_combs = st.slider(
            t("n_combs_label"),
            1, 6,
            st.session_state.get("n_combs", 2),
            help=t("n_combs_help"),
            key="slider_n_combs",
        )

        if n_combs != st.session_state.get("n_combs", 2):
            st.session_state["n_combs"] = n_combs
            st.session_state.pop("combinaciones", None)
            st.session_state.pop("criterios_generados", None)
            st.rerun()