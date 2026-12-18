import streamlit as st

from eurom.texts import t, emoji_criterio

def _etiqueta_percentil(p: float) -> str:
    if p >= 0.90:
        return t("etiqueta_muy_frecuente")
    if p >= 0.70:
        return t("etiqueta_frecuente")
    if p >= 0.30:
        return t("etiqueta_normal")
    if p >= 0.10:
        return t("etiqueta_poco_frecuente")
    return t("etiqueta_muy_poco_frecuente")

def _tabla_markdown(items: list, total_sorteos: int) -> str:
    """Genera una tabla Markdown compacta a partir de la lista de dicts."""
    hay_motivos = any(d.get("motivo") for d in items)

    if hay_motivos:
        lineas = [
            f"| {t('tabla_n')} | {t('tabla_frecuencia')} | {t('tabla_pct')} | {t('tabla_motivo')} |",
            "|---|---|---|---|",
        ]
    else:
        lineas = [
            f"| {t('tabla_n')} | {t('tabla_frecuencia')} | {t('tabla_pct')} |",
            "|---|---|---|",
        ]

    for d in items:                          # ← bucle
        valor = d["valor"]
        freq = d.get("frecuencia", 0)
        etq = _etiqueta_percentil(d.get("percentil", 0.5))
        pct = (freq / total_sorteos * 100) if total_sorteos else 0

        if hay_motivos:
            motivo = d.get("motivo", "")     # ← AQUÍ se define motivo
            if "afinidad" in motivo:         # ← línea 40, usa motivo
                motivo_corto = t("motivo_afinidad")
            elif "top30" in motivo or "top 30" in motivo:
                motivo_corto = t("motivo_top30")
            else:
                motivo_corto = t(motivo)
            lineas.append(
                f"| **{valor}** | {etq} ({freq}) | {pct:.1f}% | {motivo_corto} |"
            )
        else:
            lineas.append(f"| **{valor}** | {etq} ({freq}) | {pct:.1f}% |")

    return "\n".join(lineas)

def render_justificacion(justificacion: list, crit: str, total_sorteos: int):
    """Popover con la justificación. Tabla Markdown compacta."""
    with st.popover(t("popover_criterio")):
        # El criterio se muestra con su etiqueta traducida
        etiqueta_crit = f"{emoji_criterio(crit)} {t(f'crit_{crit}')}"

        st.markdown(t("criterio_label").format(crit=etiqueta_crit))

        nums = [d for d in justificacion if d.get("tipo") == "numero"]
        estrs = [d for d in justificacion if d.get("tipo") == "estrella"]

        if nums:
            st.markdown(f"**{t('numeros')}**")
            st.markdown(_tabla_markdown(nums, total_sorteos))

        if estrs:
            st.markdown(f"**{t('estrellas')}**")
            st.markdown(_tabla_markdown(estrs, total_sorteos))

        st.caption(t("caption_pct"))

        hay_motivos = any(d.get("motivo") for d in justificacion)
        if hay_motivos:
            st.caption(t("leyenda_afinidad"))
            st.caption(t("leyenda_top30"))