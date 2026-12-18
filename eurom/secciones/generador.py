import streamlit as st

from eurom.criterios import CRITERIOS, DESCRIPCIONES
from eurom.secciones.comb_display import render_justificacion
from eurom.texts import t, emoji_criterio

def _etiqueta_criterio(crit: str) -> str:
    return f"{emoji_criterio(crit)} {t(f'crit_{crit}')}"

def _emoji_criterio(crit: str) -> str:
    return emoji_criterio(crit)

def _render_selectores(n_combs: int) -> list[str]:
    criterios = []
    for i in range(n_combs):
        col_badge, col_sel, col_info = st.columns([0.4, 1.3, 3.3], vertical_alignment="center")

        with col_badge:
            st.markdown(
                f"<div style='display:flex;align-items:center;"
                f"justify-content:center;padding:0 0 14px 10px;'>"
                f"<span style='display:inline-flex;align-items:center;"
                f"justify-content:center;width:26px;height:26px;"
                f"min-width:26px;min-height:26px;flex-shrink:0;"
                f"box-sizing:border-box;border-radius:50%;"
                f"background:#2C5F8A;color:#fff;font-weight:bold;"
                f"font-size:11px;'>C{i+1}</span>"
                f"</div>",
                unsafe_allow_html=True,
            )

        with col_sel:
            crit = st.selectbox(
                t("criterio_n").format(n=i+1),
                list(CRITERIOS.keys()),
                format_func=_etiqueta_criterio,
                key=f"crit_{i}_{st.session_state['idioma']}",  # ← key con idioma
                label_visibility="collapsed",
            )
            criterios.append(crit)
        with col_info:
            st.caption(f"ℹ️ {t(DESCRIPCIONES[crit])}")  # descripción traducida
    return criterios

def _render_boton(n_combs: int) -> bool:
    """Pinta el botón Generar centrado. Devuelve True si se ha pulsado."""
    st.markdown(
        """
        <style>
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
        </style>
        """,
        unsafe_allow_html=True,
    )
    texto = t("generar_1") if n_combs == 1 else t("generar_n")
    col_izq, col_btn, col_der = st.columns([1, 1.5, 1])
    with col_btn:
        return st.button(
            texto,
            use_container_width=True,
            type="secondary",
            key="btn_generar",
        )

def _invalidar_si_cambian(criterios: list[str]) -> None:
    """Borra combinaciones guardadas si los criterios han cambiado."""
    criterios_actuales = tuple(criterios)
    if (
        "criterios_generados" in st.session_state
        and st.session_state["criterios_generados"] != criterios_actuales
    ):
        st.session_state.pop("combinaciones", None)
        st.session_state.pop("criterios_generados", None)

def _generar(criterios, freq_nums, freq_estrs, perc_nums, perc_estrs,
             pares, ternas) -> None:
    """Genera N combinaciones y las guarda en session_state."""
    combinaciones = []
    for crit in criterios:
        resultado = CRITERIOS[crit](
            freq_nums, freq_estrs, perc_nums, perc_estrs,
            pares=pares, ternas=ternas,
        )
        numeros, estrellas, justificacion = resultado[0], resultado[1], resultado[2]
        combinaciones.append((numeros, estrellas, justificacion))
    st.session_state["combinaciones"] = combinaciones
    st.session_state["criterios_generados"] = tuple(criterios)

def _render_combinaciones(criterios: list[str], total_sorteos: int) -> None:
    """Pinta las combinaciones guardadas: badge + tarjetas + justificación."""
    if "combinaciones" not in st.session_state:
        return
    
    col_indent, col_main = st.columns([0.3, 3.7])
    with col_main:
        for i, (comb, crit) in enumerate(
            zip(st.session_state["combinaciones"], criterios), start=1
        ):
            numeros, estrellas, justificacion = comb

            col_fila, col_just = st.columns([3, 1], vertical_alignment="center")
            with col_fila:
                emoji = _emoji_criterio(crit)  # "🔥", "❄️", etc.
                html = "<div style='display:flex;align-items:center;gap:10px;'>"
                html += (
                    f"<span style='display:inline-flex;align-items:center;"
                    f"justify-content:center;width:26px;height:26px;"
                    f"min-width:26px;min-height:26px;flex-shrink:0;"
                    f"box-sizing:border-box;border-radius:50%;"
                    f"background:#2C5F8A;color:#fff;font-weight:bold;"
                    f"font-size:11px;'>C{i}</span>"
                )
                html += f"<span style='font-size:18px;'>{emoji}</span>"
                html += "<div style='width:10px;'></div>"
                for n in numeros:
                    html += (
                        f"<div class='tarjeta-eurom' style='width:48px;height:62px;"
                        f"background:#E8F0FE;border:1px solid #2C5F8A;border-radius:8px;"
                        f"display:flex;flex-direction:column;align-items:center;"
                        f"justify-content:center;box-shadow:0 1px 2px rgba(0,0,0,0.12);"
                        f"font-weight:bold;color:#2C5F8A;font-size:18px;'>"
                        f"<span style='font-size:10px;color:#2C5F8A;'>🔢</span>{n}</div>"
                    )
                for e in estrellas:
                    html += (
                        f"<div class='tarjeta-eurom' style='width:48px;height:62px;"
                        f"background:#FFF3CD;border:1px solid #FFC107;border-radius:8px;"
                        f"display:flex;flex-direction:column;align-items:center;"
                        f"justify-content:center;box-shadow:0 1px 2px rgba(0,0,0,0.12);"
                        f"font-weight:bold;color:#7A5C00;font-size:18px;'>"
                        f"<span style='font-size:10px;color:#FFC107;'>⭐</span>{e}</div>"
                    )
                html += "</div>"
                st.markdown(html, unsafe_allow_html=True)
            with col_just:
                st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
                render_justificacion(justificacion, crit, total_sorteos)
                
    st.markdown("<div style='height:24px;'></div>", unsafe_allow_html=True)

def render(sorteos, freq_nums, freq_estrs, perc_nums, perc_estrs):
    """Orquestador de la sección del generador."""
    n_combs = st.session_state["n_combs"]
    total_sorteos = len(sorteos)

    # --- Precalcular patrones (una vez por sesión) ---
    if "pares_frecuentes" not in st.session_state:
        from eurom import patrones
        st.session_state["pares_frecuentes"] = patrones.calcular_pares_frecuentes(sorteos)
        st.session_state["ternas_frecuentes"] = patrones.calcular_ternas_frecuentes(sorteos)

    criterios = _render_selectores(n_combs)
    generar_click = _render_boton(n_combs)

    _invalidar_si_cambian(criterios)

    if generar_click:
        _generar(
            criterios, freq_nums, freq_estrs, perc_nums, perc_estrs,
            st.session_state["pares_frecuentes"],
            st.session_state["ternas_frecuentes"],
        )

    _render_combinaciones(criterios, total_sorteos)